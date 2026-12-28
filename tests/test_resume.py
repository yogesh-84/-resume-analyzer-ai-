import unittest
from io import BytesIO
from src.extraction import clean_text, read_resume_pdf
from src.matching import extract_skills, compare
from src.advice import validate_advice
from src.report import report_pdf

class ResumeTests(unittest.TestCase):
    def test_matching_and_coverage(self):
        result = compare("Python, Linux and Docker.", "Python and SQL and Linux.")
        self.assertEqual(result.matched, ("Linux", "Python"))
        self.assertEqual(result.missing, ("SQL",))
        self.assertEqual(result.additional, ("Docker",))
        self.assertEqual(result.coverage, 67)
    def test_boundary_and_alias(self):
        self.assertNotIn("Java", extract_skills("JavaScript and ReactJS"))
        self.assertIn("React", extract_skills("ReactJS"))
        self.assertIn("C++", extract_skills("Built C++ applications"))
    def test_no_recognized_requirements(self):
        self.assertIsNone(compare("Python", "An unspecified role").coverage)
    def test_invalid_input(self):
        for text in (" ", "x"*80001):
            with self.assertRaises(ValueError):
                clean_text(text, "resume")
        with self.assertRaises(ValueError):
            read_resume_pdf(b"not pdf")
    def test_validated_advice(self):
        raw = '{"summary":"Learning plan","next_steps":["Build a project"],"project_ideas":["A lab"],"resume_tips":["Use evidence"]}'
        self.assertEqual(validate_advice(raw)["summary"], "Learning plan")
        with self.assertRaises(ValueError):
            validate_advice('{"summary":"x","next_steps":null}')
    def test_pdf_roundtrip_and_export(self):
        from reportlab.pdfgen import canvas
        from pypdf import PdfReader
        buffer = BytesIO()
        c = canvas.Canvas(buffer)
        c.drawString(50, 750, "Python and Docker")
        c.save()
        self.assertIn("Python", read_resume_pdf(buffer.getvalue()))
        result = compare("Python Docker", "Python SQL")
        pdf = report_pdf(result)
        self.assertTrue(pdf.startswith(b"%PDF-"))
        page = PdfReader(BytesIO(pdf)).pages[0].extract_text()
        self.assertIn("50%", page)
        self.assertIn("SQL", page)

if __name__ == "__main__":
    unittest.main()
