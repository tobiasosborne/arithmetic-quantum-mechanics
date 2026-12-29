"""Exercise the published declarations and invalid edits without changing a ledger."""

from pathlib import Path
import subprocess
import sys
import unittest

from scripts import check_contracts as checker


ROOT = Path(__file__).resolve().parents[1]
INTERFACE = ROOT / "research/INTERFACES.md"


class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = INTERFACE.read_text(encoding="utf-8")
        cls.graph = checker.parse_contracts(cls.text)

    def test_published_graph_and_ledgers(self):
        graph, closure = checker.check(ROOT)
        self.assertEqual(len(graph), 20)
        self.assertEqual(closure["J.programme@1"], graph.keys() - {"J.programme@1"})
        self.assertEqual(closure["J.cut@1"], {
            "P02.rings@1", "P03.geometry@1", "P05.absolute@1",
            "P06.motives@1", "P07.graded@1", "P08.purity@1",
        })
        self.assertNotIn("P13.transfer@1", closure["J.norm@1"])

    def reject(self, old, new, error):
        self.assertIn(old, self.text)
        with self.assertRaisesRegex(ValueError, error):
            checker.assumptions(checker.parse_contracts(self.text.replace(old, new, 1)))

    def test_provider_and_version_integrity(self):
        first = "P01.duality@1 : Law -> Duality | -"
        self.reject(first, first + "\n" + first, "duplicate provider")
        self.reject(first + "\n", "", "missing or unexpected providers")
        self.reject(first, first.replace("->", "<-"), "invalid contract declaration")
        self.reject("| P02.rings@1 : RingModel", "| P02.rings@2 : RingModel", "unknown input")
        self.reject("| P02.rings@1 : RingModel", "| P02.rings@1 : Law", "expects P02")
        self.reject("| P02.rings@1 : RingModel", "| P02.rings@1", "invalid or repeated input")

    def test_cycles_and_forbidden_feedback(self):
        self.reject("RingModel | -", "RingModel | P03.geometry@1 : Geometry",
                    "circular assumptions.*P02.*P03|circular assumptions.*P03.*P02")
        self.reject("Pairing | -", "Pairing | P08.purity@1 : Pairing", "circular assumptions")
        self.reject("Duality | -", "Duality | J.space@1 : Reconstruction", "cannot require")
        self.reject("Pairing | -", "Pairing | P06.motives@1 : Motive", "independently")
        self.reject("Transfer | -", "Transfer | P12.analytic@1 : NormModel", "P13 must not")
        # A proposed import via P05 would contaminate J.cut two steps later.
        self.reject("Apparatus | -", "Apparatus | P13.transfer@1 : Transfer",
                    "J.cut must be independent")
        self.reject("NormModel | ", "NormModel | P13.transfer@1 : Transfer, ",
                    "independent of transfer")

    def test_incomplete_assembly(self):
        self.reject("J.physics@1 : OperationalTest, ", "", "J.programme missing upstream")
        self.reject("P08.purity@1 : Pairing\n", "P13.transfer@1 : Transfer\n",
                    "independent of transfer")

    def test_import_fields_match_producers(self):
        fields = checker.projections(self.text, self.graph)
        self.assertEqual(fields["P12", "P11.reciprocity@1"], "Matching.local")
        for bad in ("Law.local", "Matching", "Matching."):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "projection"):
                checker.projections(self.text.replace("Matching.local", bad), self.graph)

    def test_integration_record_drift(self):
        text = (ROOT / "research/contracts/joins.md").read_text(encoding="utf-8")
        for old, new in (("## J.cut@1", "## J.cut@2"), ("**PositiveComplex.**", "**Complex.**"),
                         ("**Test.**", "**Notes.**"), ("## J.programme@1", "## J.cut@1")):
            with self.subTest(old=old), self.assertRaises(ValueError):
                checker.check_joins(text.replace(old, new, 1), self.graph)

    def test_card_drift(self):
        card = (ROOT / "research/phases/06-motives/README.md").read_text(encoding="utf-8")
        contract = self.graph["P06.motives@1"]
        for old, new, error in [
            ("P06.motives@1", "P06.motives@2", "incompatible Export"),
            ("CutLaw -> Motive", "Motive -> CutLaw", "incompatible Export"),
            ("P03.geometry@1 : Geometry", "P03.geometry@1 : Law", "incompatible Assume"),
            ("**Inputs.** CutLaw", "**Inputs.** Law", "Inputs must describe CutLaw"),
            ("**Output.** Motive", "**Output.** Complex", "Output must describe Motive"),
            ("J.cut@1", "J.space@1", "incompatible Later joins"),
            ("06-motives/astra/", "07-graded/astra/", "wrong card identity"),
            ("**Composition.**", "Composition", "missing Composition"),
        ]:
            with self.subTest(old=old), self.assertRaisesRegex(ValueError, error):
                checker.check_card(card.replace(old, new, 1), contract, self.graph)

    def test_local_references(self):
        for link in ("missing.md", "#missing-anchor", "../%2e%2e/outside.md"):
            with self.subTest(link=link), self.assertRaises(ValueError):
                checker.check_links(ROOT, INTERFACE, f"[test]({link})")
        checker.check_links(ROOT, INTERFACE, "[ordinary](#contract-graph) `[example](missing.md)`")

    def test_cli_reports_indirect_imports(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "scripts/check_contracts.py"), "--assumptions", "P12"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
        self.assertIn("P12.analytic@1", result.stdout)
        self.assertRegex(result.stdout, r"Additional .*P02.rings@1.*P03.geometry@1")
        self.assertIn("P09 uses RingModel.quotients from P02.rings@1", result.stdout)
        self.assertNotIn("P13.transfer", result.stdout)
