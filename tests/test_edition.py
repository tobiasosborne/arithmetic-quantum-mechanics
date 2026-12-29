"""Structural checks need only the standard library. Rebuild if fmd is present."""

import shutil
import unittest
import xml.etree.ElementTree as ET

from notes import render
from scripts.check_links import destinations
from scripts.check_workflow import CARD


class EditionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = render.SOURCE.read_text(encoding="utf-8")
        cls.edition = render.EDITION.read_text(encoding="utf-8")

    def test_offline_edition_and_all_card_links(self):
        render.validate(self.source, self.edition)
        root = ET.fromstring(self.edition)
        external = [a.get("href") for a in root.iter("a") if not a.get("href").startswith("#")]
        self.assertEqual(external, destinations(self.source))
        self.assertTrue({"../" + name for name in CARD.values()} <= set(external))
        self.assertGreaterEqual(len(root.findall('.//{*}math[@display="block"]')), 2)

    @unittest.skipUnless(shutil.which("fmd"), "fmd is optional for snapshot validation")
    def test_reproducible_edition(self):
        self.assertEqual(render.build(self.source), self.edition)

    def test_stale_source(self):
        with self.assertRaisesRegex(ValueError, "source changed"):
            render.validate(self.source + "\nNew text.\n", self.edition)

    def test_reject_broken_editions(self):
        for before, after in (
            ("</main>", '<script src="https://example.org/script.js"></script></main>'),
            ("</main>", '<img src="diagram.png" /></main>'),
            ("</main>", '<a href="#missing">Missing</a></main>'),
            ("</main>", '<p id="start">Duplicate</p></main>'),
            ("</math>", "<merror /></math>"),
            ("</math>", "</math-invalid>"),
            ("</main>", '<span class="math">unparsed</span></main>'),
            ("</main>", '<p>$unparsed$</p></main>'),
            ('<nav aria-label="Contents">', '<section>'),
            ('href="#recover-the-maps"', 'href="#start"'),
            ('id="recover-the-maps">Recover the maps', 'id="recover-the-maps">Stale'),
        ):
            with self.subTest(after=after):
                self.assertIn(before, self.edition)
                with self.assertRaises(ValueError):
                    render.validate(self.source, self.edition.replace(before, after, 1))
