#!/usr/bin/env python3
"""Verify that a generated PDF has the expected pages and extractable text."""

import argparse
import re
import subprocess
import sys
from pathlib import Path


class VerificationError(Exception):
    """Raised when a generated PDF does not satisfy its checks."""


def run_tool(command):
    try:
        return subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        ).stdout
    except FileNotFoundError as exc:
        raise VerificationError(
            f"required command '{command[0]}' was not found; install poppler-utils"
        ) from exc
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or "").strip() or (exc.stdout or "").strip()
        detail = detail or "command failed"
        raise VerificationError(f"{command[0]} could not read the PDF: {detail}") from exc


def parse_page_count(pdfinfo_output):
    match = re.search(r"^Pages:\s+(\d+)\s*$", pdfinfo_output, re.MULTILINE)
    if not match:
        raise VerificationError("pdfinfo output did not contain a page count")
    return int(match.group(1))


def normalize_text(text):
    return " ".join(text.split())


def read_private_contact(path):
    text = Path(path).read_text(encoding="utf-8")
    phone_match = re.search(r"(?im)^\s*-\s*\*\*Phone:\*\*\s*(.+?)\s*$", text)
    email_match = re.search(r"(?im)^\s*-\s*\*\*Email:\*\*\s*(.+?)\s*$", text)
    if not phone_match or not email_match:
        raise VerificationError(
            "private contact file must contain bold Phone and Email fields"
        )
    return phone_match.group(1).strip(), email_match.group(1).strip()


def verify_pdf(
    pdf_path,
    expected_pages=None,
    min_chars=1,
    required_text=(),
    private_contact_file=None,
    ats_readable=False,
):
    pdf_path = Path(pdf_path)
    if not pdf_path.is_file():
        raise VerificationError(f"PDF does not exist: {pdf_path}")

    if expected_pages is not None:
        actual_pages = parse_page_count(run_tool(["pdfinfo", str(pdf_path)]))
        if actual_pages != expected_pages:
            raise VerificationError(
                f"expected {expected_pages} page(s), found {actual_pages}"
            )

    extracted_text = normalize_text(
        run_tool(["pdftotext", "-layout", str(pdf_path), "-"])
    )
    if len(extracted_text) < min_chars:
        raise VerificationError(
            f"text layer has {len(extracted_text)} character(s); expected at least {min_chars}"
        )

    for required in required_text:
        if normalize_text(required) not in extracted_text:
            raise VerificationError(f"text layer is missing required text: {required!r}")

    if ats_readable:
        if re.search(r"\(cid:\d+\)", extracted_text):
            raise VerificationError("text layer contains unmapped (cid:NNN) glyphs")
        if "\ufffd" in extracted_text:
            raise VerificationError("text layer contains Unicode replacement characters")

    if private_contact_file is not None:
        phone, email = read_private_contact(private_contact_file)
        if normalize_text(phone) not in extracted_text:
            raise VerificationError("text layer is missing the private phone value")
        if normalize_text(email) not in extracted_text:
            raise VerificationError("text layer is missing the private email value")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Verify a PDF's page count and ATS-readable text layer."
    )
    parser.add_argument("pdf", type=Path, help="PDF file to verify")
    parser.add_argument("--pages", type=int, help="required exact page count")
    parser.add_argument(
        "--min-chars",
        type=int,
        default=1,
        help="minimum non-whitespace text-layer characters (default: 1)",
    )
    parser.add_argument(
        "--contains",
        action="append",
        default=[],
        help="text that must appear after whitespace normalization; repeatable",
    )
    parser.add_argument(
        "--private-contact-file",
        type=Path,
        help="verify private phone/email internally without printing their values",
    )
    parser.add_argument(
        "--ats-readable",
        action="store_true",
        help="reject unmapped glyph markers and Unicode replacement characters",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        verify_pdf(
            args.pdf,
            args.pages,
            args.min_chars,
            args.contains,
            args.private_contact_file,
            args.ats_readable,
        )
    except VerificationError as exc:
        print(f"Error: {args.pdf}: {exc}", file=sys.stderr)
        return 1
    print(f"Verified {args.pdf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
