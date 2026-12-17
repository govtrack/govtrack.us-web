"""Libertarian votes use the same letter box as D, I, and R."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class LibertarianPartyStyleTests(unittest.TestCase):
    def test_vote_template_renders_l_like_the_other_party_letters(self):
        template = (ROOT / "templates" / "vote" / "vote_details.html").read_text(
            encoding="utf-8"
        )
        self.assertIn('voter.party|slice:"0:1" in "DIRL"', template)

    def test_party_l_is_a_yellow_box(self):
        css = (ROOT / "static" / "css" / "all.css").read_text(encoding="utf-8")
        start = css.index(".partycolor_D")
        party_css = css[start : css.index(".vote_positive", start)]
        self.assertIn(".party_L", party_css)
        self.assertRegex(
            party_css,
            r"\.color_L\s*,\s*\.party_L\s*\{[^}]*background-color:\s*#FED105",
        )
        self.assertRegex(party_css, r"\.party_L\s*\{[^}]*color:\s*black")
        historical = next(
            line for line in css.splitlines() if line.strip().startswith(".color_A")
        )
        self.assertNotIn(".color_L", historical)


if __name__ == "__main__":
    unittest.main()
