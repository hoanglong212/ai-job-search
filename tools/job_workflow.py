#!/usr/bin/env python3
"""Deterministic manual-import dry run for the personalized CareerPilot workflow.

This is a small validation harness for the existing Markdown/agent workflow, not
a replacement application. It accepts a pasted job description, evaluates the
canonical hard gates, calculates the documented weighted triage score, and emits
an application recommendation. The ``dry-run`` command never persists data.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILE_PATH = ROOT / ".claude/skills/job-application-assistant/01-candidate-profile.md"
FRAMEWORK_PATH = ROOT / ".claude/skills/job-application-assistant/04-job-evaluation.md"
DEFAULT_STATE_DIR = ROOT / "job_scraper"

MONTHS = {
    name: number
    for number, name in enumerate(
        (
            "january",
            "february",
            "march",
            "april",
            "may",
            "june",
            "july",
            "august",
            "september",
            "october",
            "november",
            "december",
        ),
        start=1,
    )
}


@dataclass(frozen=True)
class CanonicalContext:
    profile: str
    framework: str
    strong_skills: tuple[str, ...]


def load_context(root: Path = ROOT) -> CanonicalContext:
    """Load the tracked profile/framework rather than duplicating candidate facts."""
    profile_path = root / PROFILE_PATH.relative_to(ROOT)
    framework_path = root / FRAMEWORK_PATH.relative_to(ROOT)
    profile = profile_path.read_text(encoding="utf-8")
    framework = framework_path.read_text(encoding="utf-8")

    required_markers = (
        "Full-stack Developer Intern",
        "3-4 working days per week",
        "August 2026",
        "Ho Chi Minh City",
        "expected graduation 2027",
    )
    missing = [marker for marker in required_markers if marker not in profile + framework]
    if missing:
        raise ValueError(
            "Canonical profile/framework is missing required runtime markers: "
            + ", ".join(missing)
        )

    match = re.search(
        r"Strong areas:\s*(.*?)(?:\n\s*Moderate/adjacent areas:)",
        framework,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if not match:
        raise ValueError("Could not parse strong skills from the canonical framework")
    skills: list[str] = []
    for line in match.group(1).splitlines():
        if not line.lstrip().startswith("-"):
            continue
        skills.extend(part.strip() for part in line.lstrip("- ").split(",") if part.strip())
    return CanonicalContext(profile=profile, framework=framework, strong_skills=tuple(skills))


def read_input(path: Path | None, text: str | None) -> str:
    if path is not None:
        content = path.read_text(encoding="utf-8")
    elif text is not None:
        content = text
    else:
        raise ValueError("Provide --file or --text")
    if len(content.split()) < 40:
        raise ValueError("A full job description is required; the supplied text is too short")
    return content.strip() + "\n"


def parse_metadata(text: str) -> dict[str, str | None]:
    fields = {
        "company": None,
        "role": None,
        "location": None,
        "work_mode": None,
        "schedule": None,
        "start": None,
        "eligibility": None,
        "source": "manual",
    }
    aliases = {
        "company": "company",
        "role": "role",
        "title": "role",
        "location": "location",
        "work mode": "work_mode",
        "schedule": "schedule",
        "start": "start",
        "start date": "start",
        "eligibility": "eligibility",
    }
    pattern = re.compile(r"^\s*(?:[-*]\s*)?([A-Za-z ]+):\s*(.+?)\s*$")
    for line in text.splitlines()[:80]:
        match = pattern.match(line)
        if not match:
            continue
        key = aliases.get(match.group(1).strip().lower())
        if key and fields[key] is None:
            fields[key] = match.group(2).strip()
    return fields


def gate(result: str, evidence: str) -> dict[str, str]:
    return {"result": result, "evidence": evidence}


def evaluate_gates(text: str, metadata: dict[str, str | None]) -> dict[str, dict[str, str]]:
    lower = text.lower()

    degree_fail = re.search(
        r"(completed (?:bachelor'?s )?degree required|graduates only|must have graduated)",
        lower,
    )
    student_pass = re.search(
        r"(current students?|students? (?:are )?(?:eligible|welcome)|interns?|freshers?|"
        r"graduat(?:e|ing) in 2027)",
        lower,
    )
    if degree_fail:
        student = gate("FAIL", degree_fail.group(0))
    elif student_pass:
        student = gate("PASS", student_pass.group(0))
    else:
        student = gate("FLAG", "Student/fresher eligibility is not explicit")

    fixed_five = re.search(
        r"(five fixed (?:working )?days|5 fixed (?:working )?days|"
        r"monday\s*(?:-|to)\s*friday.*(?:required|mandatory)|"
        r"full[- ]time.*no (?:schedule )?flexibility)",
        lower,
    )
    schedule_pass = re.search(
        r"(3\s*[-–]\s*4 (?:working )?days|three\s*(?:-|to)\s*four (?:working )?days|"
        r"part[- ]time)",
        lower,
    )
    if fixed_five:
        schedule = gate("FAIL", fixed_five.group(0))
    elif schedule_pass:
        schedule = gate("PASS", schedule_pass.group(0))
    else:
        schedule = gate("FLAG", "3-4 day schedule is not explicit")

    start_text = metadata.get("start") or text
    date_match = re.search(
        r"\b(" + "|".join(MONTHS) + r")\s+(20\d{2})\b",
        start_text,
        flags=re.IGNORECASE,
    )
    flexible = bool(re.search(r"(negotiable|flexible|can be discussed)", lower))
    if date_match:
        start_value = (int(date_match.group(2)), MONTHS[date_match.group(1).lower()])
        if start_value < (2026, 8):
            start = gate(
                "FLAG" if flexible else "FAIL",
                f"Posting start is {date_match.group(0)}"
                + (" and is described as flexible" if flexible else ""),
            )
        else:
            start = gate("PASS", f"Posting start is {date_match.group(0)}")
    else:
        start = gate("FLAG", "Start date is not explicit")

    location_text = " ".join(
        str(value or "") for value in (metadata.get("location"), metadata.get("work_mode"))
    ).lower()
    combined_location = f"{location_text} {lower}"
    relocation_fail = re.search(
        r"(mandatory|required) relocation (?:to )?(?!ho chi minh|hcmc)[a-z ]+",
        combined_location,
    )
    hcmc = re.search(r"(ho chi minh|hcmc|hồ chí minh)", combined_location)
    remote_vietnam = re.search(r"remote(?: from| within)? vietnam", combined_location)
    if relocation_fail:
        location = gate("FAIL", relocation_fail.group(0))
    elif hcmc or remote_vietnam:
        location = gate("PASS", (hcmc or remote_vietnam).group(0))
    else:
        location = gate("FLAG", "HCMC/hybrid/remote-from-Vietnam fit is not explicit")

    irrelevant = re.search(r"(pure data entry|sales[- ]only|administrative internship)", lower)
    engineering = re.search(
        r"(full[- ]?stack|web developer|software engineer|backend|frontend|"
        r"rest api|database|software development)",
        lower,
    )
    if irrelevant and not engineering:
        relevance = gate("FAIL", irrelevant.group(0))
    elif engineering:
        relevance = gate("PASS", engineering.group(0))
    else:
        relevance = gate("FLAG", "Relevant software-engineering work is unclear")

    no_learning = re.search(
        r"(no mentor(?:ing|ship)?|no code review|work independently without technical feedback)",
        lower,
    )
    learning = re.search(
        r"(mentor(?:ing|ship|ed)?|code review|pull requests?|structured onboarding|"
        r"senior (?:developer|engineer)|engineering team|ci/cd)",
        lower,
    )
    if no_learning:
        mentorship = gate("FAIL", no_learning.group(0))
    elif learning:
        mentorship = gate("PASS", learning.group(0))
    else:
        mentorship = gate("FLAG", "Mentorship and engineering feedback are unknown")

    return {
        "student_fresher_eligibility": student,
        "schedule_3_to_4_days": schedule,
        "start_august_2026": start,
        "location_work_mode": location,
        "relevant_engineering_work": relevance,
        "mentorship_learning_environment": mentorship,
    }


def _term_present(term: str, lower: str) -> bool:
    aliases = {
        "vue.js/vue 3": ("vue",),
        "responsive ui": ("responsive",),
        "rest apis": ("rest api",),
        "mysql": ("mysql",),
        "sql": ("sql",),
    }
    return any(alias in lower for alias in aliases.get(term.lower(), (term.lower(),)))


def score_job(
    text: str,
    metadata: dict[str, str | None],
    gates: dict[str, dict[str, str]],
    context: CanonicalContext,
) -> dict[str, object]:
    lower = text.lower()
    matched_skills = [skill for skill in context.strong_skills if _term_present(skill, lower)]
    technical = min(96, 35 + 6 * len(matched_skills))

    if len(matched_skills) >= 6:
        project_evidence = 90
    elif len(matched_skills) >= 3:
        project_evidence = 72
    elif re.search(r"(web|software|frontend|backend)", lower):
        project_evidence = 55
    else:
        project_evidence = 30

    eligibility_results = [
        gates[name]["result"]
        for name in (
            "student_fresher_eligibility",
            "schedule_3_to_4_days",
            "start_august_2026",
        )
    ]
    eligibility_values = {"PASS": 100, "FLAG": 55, "FAIL": 0}
    eligibility = round(
        sum(eligibility_values[result] for result in eligibility_results)
        / len(eligibility_results)
    )

    learning_terms = (
        "mentor",
        "code review",
        "pull request",
        "onboarding",
        "engineering team",
        "testing",
        "ci/cd",
        "increasing responsibility",
        "conversion",
    )
    learning_count = sum(term in lower for term in learning_terms)
    learning_environment = min(96, 35 + 12 * learning_count)
    if gates["mentorship_learning_environment"]["result"] == "FAIL":
        learning_environment = 0

    role = str(metadata.get("role") or "").lower()
    role_text = f"{role} {lower[:500]}"
    if re.search(r"(full[- ]?stack|web developer)", role_text):
        career = 96
    elif "software engineer" in role_text:
        career = 88
    elif "backend" in role_text:
        career = 82
    elif "frontend" in role_text:
        career = 78
    elif re.search(r"(ai|machine learning)", role_text):
        career = 65
    else:
        career = 45

    if "english" in lower:
        communication = 90
    elif re.search(r"(documentation|presentation|team collaboration|communicat)", lower):
        communication = 78
    else:
        communication = 65

    dimensions = {
        "technical": technical,
        "project_evidence": project_evidence,
        "intern_fresher_eligibility": eligibility,
        "learning_environment": learning_environment,
        "career_alignment": career,
        "english_communication": communication,
    }
    overall = round(
        technical * 0.25
        + project_evidence * 0.25
        + eligibility * 0.15
        + learning_environment * 0.15
        + career * 0.10
        + communication * 0.10
    )
    if overall >= 75:
        verdict = "Strong Fit"
    elif overall >= 60:
        verdict = "Good Fit"
    elif overall >= 45:
        verdict = "Moderate Fit"
    elif overall >= 30:
        verdict = "Weak Fit"
    else:
        verdict = "Poor Fit"

    failed = [name for name, value in gates.items() if value["result"] == "FAIL"]
    flagged = [name for name, value in gates.items() if value["result"] == "FLAG"]
    if failed:
        recommendation = "skip"
    elif flagged:
        recommendation = "apply after clarification" if overall >= 60 else "clarify before deciding"
    elif overall >= 60:
        recommendation = "apply"
    elif overall >= 45:
        recommendation = "consider only for clear learning value"
    else:
        recommendation = "skip"

    strengths: list[str] = []
    if all(
        gates[name]["result"] == "PASS"
        for name in (
            "student_fresher_eligibility",
            "schedule_3_to_4_days",
            "start_august_2026",
            "location_work_mode",
        )
    ):
        strengths.append("Eligibility, schedule, start date, and location all match the tracked profile")
    if len(matched_skills) >= 3:
        strengths.append(
            "Posting stack overlaps verified profile evidence: "
            + ", ".join(matched_skills[:6])
        )
    if gates["mentorship_learning_environment"]["result"] == "PASS":
        strengths.append("Posting includes explicit mentorship or engineering-feedback evidence")

    gaps: list[str] = []
    if "react" in lower:
        gaps.append("React is not a verified primary skill")
    if "typescript" in lower:
        gaps.append("TypeScript is not a verified primary skill")
    gaps.extend(
        gates[name]["evidence"] for name in flagged if gates[name]["evidence"] not in gaps
    )

    return {
        "dimensions": dimensions,
        "matched_skills": matched_skills,
        "overall": overall,
        "verdict": verdict,
        "hard_gate_failures": failed,
        "flags": flagged,
        "strengths": strengths,
        "gaps_or_unknowns": gaps,
        "recommendation": recommendation,
    }


def make_record(
    text: str,
    metadata: dict[str, str | None],
    source_url: str | None,
) -> dict[str, object]:
    fingerprint = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
    company = metadata.get("company") or "unknown-company"
    role = metadata.get("role") or "unknown-role"
    slug_source = f"{company}-{role}".lower()
    slug = re.sub(r"[^a-z0-9]+", "-", slug_source).strip("-")[:70] or "manual-job"
    return {
        "key": f"manual:{slug}:{fingerprint}",
        "fingerprint": fingerprint,
        "title": metadata.get("role"),
        "company": metadata.get("company"),
        "location": metadata.get("location"),
        "work_mode": metadata.get("work_mode"),
        "url": source_url,
        "source": "manual",
        "portal": None,
        "status": "new",
        "first_seen": date.today().isoformat(),
    }


def persist_import(
    text: str,
    record: dict[str, object],
    state_dir: Path,
) -> tuple[Path, Path]:
    state_dir.mkdir(parents=True, exist_ok=True)
    slug = str(record["key"]).split(":")[1]
    raw_path = state_dir / f"manual_{slug}_{record['fingerprint']}.md"
    raw_path.write_text(text, encoding="utf-8")

    seen_path = state_dir / "seen_jobs.json"
    if seen_path.exists():
        state = json.loads(seen_path.read_text(encoding="utf-8"))
    else:
        state = {"seen": {}}
    if not isinstance(state, dict) or not isinstance(state.get("seen"), dict):
        raise ValueError(f"{seen_path} does not contain the expected seen-jobs schema")

    stored = dict(record)
    stored["posting_path"] = raw_path.as_posix()
    state["seen"][str(record["key"])] = stored
    seen_path.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return raw_path, seen_path


def run_pipeline(
    text: str,
    *,
    source_url: str | None = None,
    persist: bool = False,
    state_dir: Path = DEFAULT_STATE_DIR,
) -> dict[str, object]:
    context = load_context()
    metadata = parse_metadata(text)
    record = make_record(text, metadata, source_url)
    gates = evaluate_gates(text, metadata)
    ranking = score_job(text, metadata, gates, context)
    output: dict[str, object] = {
        "mode": "manual-import",
        "persisted": persist,
        "source_url_required": False,
        "record": record,
        "gates": gates,
        "ranking": {"rank": 1, **ranking},
        "application": {
            "recommendation": ranking["recommendation"],
            "documents_created": False,
            "application_sent": False,
        },
        "canonical_sources": [
            PROFILE_PATH.relative_to(ROOT).as_posix(),
            FRAMEWORK_PATH.relative_to(ROOT).as_posix(),
        ],
    }
    if persist:
        raw_path, seen_path = persist_import(text, record, state_dir)
        output["local_state"] = {
            "posting_path": raw_path.as_posix(),
            "seen_jobs_path": seen_path.as_posix(),
        }
    return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("dry-run", "import"):
        sub = subparsers.add_parser(command)
        source = sub.add_mutually_exclusive_group(required=True)
        source.add_argument("--file", type=Path, help="UTF-8 job-description file")
        source.add_argument("--text", help="Pasted full job-description text")
        sub.add_argument("--url", help="Optional source URL; never fetched by this tool")
        sub.add_argument(
            "--state-dir",
            type=Path,
            default=DEFAULT_STATE_DIR,
            help="Local state directory used by import",
        )
        sub.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        text = read_input(args.file, args.text)
        result = run_pipeline(
            text,
            source_url=args.url,
            persist=args.command == "import",
            state_dir=args.state_dir,
        )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"job_workflow: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        ranking = result["ranking"]
        print(
            f"{result['record']['title'] or 'Unknown role'} at "
            f"{result['record']['company'] or 'Unknown company'}: "
            f"{ranking['overall']}/100 {ranking['verdict']} — "
            f"{ranking['recommendation']}"
        )
        print("Dry run only: no application documents created or sent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
