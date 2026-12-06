import builtins
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import generate  # noqa: E402


class Main(unittest.TestCase):
    def run_in(self, folder, answers):
        cwd = os.getcwd()
        os.chdir(folder)
        try:
            with mock.patch.object(builtins, "input", side_effect=answers), mock.patch("builtins.print"):
                generate.main()
        finally:
            os.chdir(cwd)

    def test_writes_a_new_page(self):
        with tempfile.TemporaryDirectory() as d:
            self.run_in(d, [""] * 8)  # every default
            self.assertIn("Tidepool", (Path(d) / "index.html").read_text(encoding="utf-8"))

    def test_keeps_an_existing_page_unless_told_to_replace_it(self):
        with tempfile.TemporaryDirectory() as d:
            page = Path(d) / "index.html"
            page.write_text("my site", encoding="utf-8")
            self.run_in(d, [""] * 8 + [""])  # defaults, then Enter at the replace question
            self.assertEqual(page.read_text(encoding="utf-8"), "my site")
            self.run_in(d, [""] * 8 + ["y"])
            self.assertIn("Tidepool", page.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
