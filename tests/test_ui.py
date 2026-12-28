"""Exercise local comparison via the Streamlit interface without a key."""
from pathlib import Path
from unittest import TestCase, skipUnless
from importlib.util import find_spec

@skipUnless(find_spec("streamlit"), "Streamlit is not installed")
class StreamlitSmokeTests(TestCase):
    def test_local_comparison_without_api_key(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"))
        app.run(timeout=20)
        self.assertFalse(app.exception, str(app.exception))
        app.text_area[0].set_value("Python, Linux and Docker")
        app.text_area[1].set_value("Python, Linux and SQL")
        next(button for button in app.button if button.label == "Compare skills").click().run(timeout=20)
        self.assertFalse(app.exception, str(app.exception))
        self.assertEqual(next(m.value for m in app.metric if m.label == "Keyword coverage"), "67%")
