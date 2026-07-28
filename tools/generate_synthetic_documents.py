#!/usr/bin/env python3
"""Generate ignored synthetic CV and cover-letter sources for local validation.

The generator reads private contact values internally and never prints them. The
outputs match existing ignore rules and are test artifacts only.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FIXTURE = ROOT / "tests/fixtures/synthetic_fullstack_intern_hcmc.md"
DEFAULT_CONTACT = ROOT / "documents/private/contact.md"
DEFAULT_CV = ROOT / "cv/main_synthetic_fullstack_intern_test.tex"
DEFAULT_COVER = ROOT / "cover_letters/cover_synthetic_fullstack_intern_test.tex"

VISIBLE_MARKER = "SYNTHETIC TEST ARTIFACT - NOT A REAL VACANCY OR APPLICATION"


def latex_escape(value: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in value)


def parse_private_contact(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    phone_match = re.search(r"(?im)^\s*-\s*\*\*Phone:\*\*\s*(.+?)\s*$", text)
    email_match = re.search(r"(?im)^\s*-\s*\*\*Email:\*\*\s*(.+?)\s*$", text)
    if not phone_match or not email_match:
        raise ValueError("private contact file must contain bold Phone and Email fields")
    phone = phone_match.group(1).strip()
    email = email_match.group(1).strip()
    if not re.fullmatch(r"(?i)[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", email):
        raise ValueError("private Email field is not a valid email address")
    if len(re.sub(r"\D", "", phone)) < 8:
        raise ValueError("private Phone field does not contain enough digits")
    return phone, email


def assert_synthetic_fixture(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    required = (
        "SYNTHETIC TEST DATA",
        "NOT A REAL OPEN VACANCY",
        "Mekong Demo Labs (fictional)",
        "Full-stack Developer Intern",
    )
    missing = [marker for marker in required if marker not in text]
    if missing:
        raise ValueError("fixture is not safely synthetic: " + ", ".join(missing))
    return text


def build_cv(master_text: str, phone: str, email: str) -> str:
    cv = master_text.replace(
        "[PRIVATE PHONE - documents/private/contact.md]", latex_escape(phone)
    ).replace(
        "[PRIVATE EMAIL - documents/private/contact.md]", latex_escape(email)
    )
    cv = cv.replace(
        "pdftitle={Nguyen Hoang Long - CV}",
        "pdftitle={Synthetic CareerPilot CV Test - Not an Application}",
    )
    banner = rf"""
\begin{{center}}
\small\textbf{{\color{{red}}{VISIBLE_MARKER}}}
\end{{center}}
\vspace{{-7pt}}
"""
    cv = cv.replace(r"\makecvtitle", "\\makecvtitle\n" + banner, 1)
    cv = cv.replace(
        r"\small{Information Technology student with hands-on full-stack project experience using Vue.js, Node.js, Express.js, REST APIs, JWT authentication, and MySQL. Built responsive interfaces and relational application features, and debugged issues across frontend, backend, routing, API, rendering, and database layers. Seeking a part-time Full-stack or Web Developer internship in Ho Chi Minh City, hybrid, or remote; available 3--4 days per week from August 2026.}",
        r"\small{Current Information Technology student, expected to graduate in 2027, with verified full-stack project evidence in Vue.js, Node.js, Express.js, REST APIs, JWT authentication, and MySQL. Built responsive interfaces and relational features for FoodStory and debugged frontend, backend, API, routing, rendering, and database issues. Available 3--4 days per week from August 2026 for an onsite Ho Chi Minh City, hybrid, or remote Full-stack Developer internship.}",
        1,
    )
    return cv


def build_cover(phone: str, email: str) -> str:
    safe_phone = latex_escape(phone)
    safe_email = latex_escape(email)
    return rf"""%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% {VISIBLE_MARKER}
% Generated from the checked-in synthetic fixture. Never submit this document.
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

\documentclass[]{{cover}}
\usepackage{{fancyhdr}}

\pagestyle{{fancy}}
\fancyhf{{}}
\rfoot{{Page \thepage \hspace{{0pt}}}}
\thispagestyle{{empty}}
\renewcommand{{\headrulewidth}}{{0pt}}

\begin{{document}}

\namesection{{}}{{\Huge{{Nguyen Hoang Long}}}}{{%
  \href{{mailto:{safe_email}}}{{{safe_email}}} | {safe_phone} |
  \urlstyle{{same}}\href{{https://linkedin.com/in/long-nguyen-7135b73a4}}{{LinkedIn}}
}}

\begin{{center}}
\small\textbf{{\color{{red}}{VISIBLE_MARKER}}}
\end{{center}}

\currentdate{{27 July 2026}}
\lettercontent{{Dear fictional Mekong Demo Labs test team,}}

\lettercontent{{This document validates CareerPilot against a synthetic Full-stack Developer Intern fixture. It is not a real application. As a current Information Technology student expected to graduate in 2027, I would target an internship that combines frontend, backend, API, and relational-database work.}}

\lettercontent{{My verified FoodStory student-project evidence aligns with the fixture in these areas:}}

{{\raggedright\fontspec[Path = OpenFonts/fonts/raleway/]{{Raleway-Medium}}\fontsize{{11pt}}{{13pt}}\selectfont
\begin{{itemize}}
    \item \textbf{{Frontend:}} Built responsive Vue.js interfaces with reusable components, routing, search, filtering, and pagination.
    \item \textbf{{Backend and data:}} Designed REST API structures with Node.js and Express.js, JWT authentication, and relational MySQL data.
    \item \textbf{{Engineering practice:}} Debugged database, routing, API, rendering, and integration issues, and contributed to testing and documentation in student project teams.
\end{{itemize}}\par}}
\vspace{{6pt}}

\lettercontent{{The synthetic fixture highlights mentorship, code review, pull requests, testing, and CI/CD exposure. Those are learning opportunities I would value; I do not present them as experience I already have. My confirmed availability is 3--4 working days per week from August 2026 for Ho Chi Minh City onsite, hybrid, or remote work.}}

\lettercontent{{This test artifact will not be submitted, emailed, uploaded, or sent.}}

\begin{{flushright}}
\closing{{Kind regards,}}
\signature{{Nguyen Hoang Long}}
\end{{flushright}}
\end{{document}}
"""


def generate(
    *,
    master_cv: Path,
    fixture: Path,
    contact: Path,
    cv_output: Path,
    cover_output: Path,
) -> tuple[Path, Path]:
    assert_synthetic_fixture(fixture)
    phone, email = parse_private_contact(contact)
    master_text = master_cv.read_text(encoding="utf-8")
    cv_output.parent.mkdir(parents=True, exist_ok=True)
    cover_output.parent.mkdir(parents=True, exist_ok=True)
    cv_output.write_text(build_cv(master_text, phone, email), encoding="utf-8")
    cover_output.write_text(build_cover(phone, email), encoding="utf-8")
    return cv_output, cover_output


def ensure_ignored(paths: tuple[Path, ...]) -> None:
    for path in paths:
        result = subprocess.run(
            ["git", "check-ignore", "-q", "--", str(path)],
            cwd=ROOT,
            check=False,
        )
        if result.returncode != 0:
            raise ValueError(f"refusing to use non-ignored output path: {path}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, default=DEFAULT_FIXTURE)
    parser.add_argument("--contact", type=Path, default=DEFAULT_CONTACT)
    parser.add_argument("--cv-output", type=Path, default=DEFAULT_CV)
    parser.add_argument("--cover-output", type=Path, default=DEFAULT_COVER)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        ensure_ignored((args.contact, args.cv_output, args.cover_output))
        outputs = generate(
            master_cv=ROOT / "cv/main_example.tex",
            fixture=args.fixture,
            contact=args.contact,
            cv_output=args.cv_output,
            cover_output=args.cover_output,
        )
    except (OSError, ValueError) as exc:
        print(f"generate_synthetic_documents: {exc}", file=sys.stderr)
        return 1
    for path in outputs:
        print(f"Generated ignored synthetic source: {path.relative_to(ROOT)}")
    print("Private contact values were read internally and were not printed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
