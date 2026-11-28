import unittest
from html.parser import HTMLParser
from pathlib import Path

HTML_FILE = Path(__file__).parents[1] / "EDUFLEX.HTML"

class PortalParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.forms = 0
        self.scripts = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "form":
            self.forms += 1
        if tag == "script":
            self.scripts += 1

class PortalSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HTML_FILE.read_text(encoding="utf-8")
        cls.parser = PortalParser()
        cls.parser.feed(cls.html)

    def test_required_ui_elements_exist(self):
        for element_id in ("role", "leaveForm", "records", "studentPanel", "reviewPanel"):
            with self.subTest(element_id=element_id):
                self.assertIn(element_id, self.parser.ids)

    def test_application_form_and_script_exist(self):
        self.assertGreaterEqual(self.parser.forms, 1)
        self.assertGreaterEqual(self.parser.scripts, 1)

    def test_local_demo_is_not_hardcoded_with_old_shared_logins(self):
        self.assertNotIn("SIGC@123", self.html)
        self.assertNotIn("SIGC@HOD", self.html)
        self.assertNotIn("MCA202512", self.html)

if __name__ == "__main__":
    unittest.main()
