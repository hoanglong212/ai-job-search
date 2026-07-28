import tempfile
import unittest
from pathlib import Path

from tools.generate_synthetic_documents import VISIBLE_MARKER, generate

REPO_ROOT = Path(__file__).resolve().parent.parent


class SyntheticDocumentGeneratorTests(unittest.TestCase):
    def test_generates_clearly_synthetic_sources_with_local_contact(self):
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            contact = temp / "contact.md"
            contact.write_text(
                "- **Phone:** +00 1234 5678\n"
                "- **Email:** synthetic@example.invalid\n",
                encoding="utf-8",
            )
            cv = temp / "main_test.tex"
            cover = temp / "cover_test.tex"
            generate(
                master_cv=REPO_ROOT / "cv/main_example.tex",
                fixture=REPO_ROOT
                / "tests/fixtures/synthetic_fullstack_intern_hcmc.md",
                contact=contact,
                cv_output=cv,
                cover_output=cover,
            )

            cv_text = cv.read_text(encoding="utf-8")
            cover_text = cover.read_text(encoding="utf-8")
            for text in (cv_text, cover_text):
                self.assertIn(VISIBLE_MARKER, text)
                self.assertIn("synthetic@example.invalid", text)
                self.assertIn("+00 1234 5678", text)
                self.assertNotIn("[PRIVATE EMAIL", text)
                self.assertNotIn("[PRIVATE PHONE", text)

            self.assertIn("expected to graduate in 2027", cv_text)
            self.assertIn("3--4 days per week from August 2026", cv_text)
            self.assertIn("Mekong Demo Labs test team", cover_text)
            self.assertIn("will not be submitted, emailed, uploaded, or sent", cover_text)

    def test_rejects_non_synthetic_fixture(self):
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            contact = temp / "contact.md"
            contact.write_text(
                "- **Phone:** +00 1234 5678\n"
                "- **Email:** synthetic@example.invalid\n",
                encoding="utf-8",
            )
            fixture = temp / "real-looking.md"
            fixture.write_text("A full stack role without safety markers.", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "not safely synthetic"):
                generate(
                    master_cv=REPO_ROOT / "cv/main_example.tex",
                    fixture=fixture,
                    contact=contact,
                    cv_output=temp / "cv.tex",
                    cover_output=temp / "cover.tex",
                )


if __name__ == "__main__":
    unittest.main()
