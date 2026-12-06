import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import generate  # noqa: E402


class ParseAccent(unittest.TestCase):
    def test_hex_with_or_without_hash(self):
        self.assertEqual(generate.parse_accent("#c9a84c"), "#c9a84c")
        self.assertEqual(generate.parse_accent("c9a84c"), "#c9a84c")
        self.assertEqual(generate.parse_accent(" fa0 "), "#fa0")

    def test_not_a_hex_colour(self):
        for text in ["blue", "#12345", "#ggg", "", "#c9a84c; color: red"]:
            self.assertIsNone(generate.parse_accent(text), text)


class Generate(unittest.TestCase):
    def page(self, **fields):
        args = dict(name="Tidepool", tagline="Field notes", props=["A: a", "B: b", "C: c"],
                    cta="Join", accent="#4f8ef7", emoji="✦")
        args.update(fields)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "index.html"
            generate.generate(output_path=out, **args)
            return out.read_text(encoding="utf-8")

    def test_typed_text_shows_as_typed(self):
        page = self.page(name="Salt & Pepper", tagline="Notes for R&D <teams> that ship fast",
                         props=["Fast: under 5 <ms>", "B", "C"], cta="Join <now>")
        self.assertNotIn("<teams>", page)
        for escaped in ["Salt &amp; Pepper", "R&amp;D &lt;teams&gt;", "under 5 &lt;ms&gt;", "Join &lt;now&gt;"]:
            self.assertIn(escaped, page)

    def test_apostrophes_stay_readable(self):
        self.assertIn("when you're back", self.page(props=["Offline: sync when you're back", "B", "C"]))


if __name__ == "__main__":
    unittest.main()
