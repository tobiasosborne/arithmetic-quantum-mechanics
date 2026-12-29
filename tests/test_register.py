"""Register invariants, review evidence and isolation from other writers."""

import hashlib
import unittest
from unittest.mock import patch

from scripts import check_workflow as workflow


class RegisterTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if (workflow.ROOT / ".git").exists():
            export = workflow.committed("HEAD")
            cls.root, cls.commit = cls.enterClassContext(export)
        else:
            cls.root, cls.commit = workflow.ROOT, None
        cls.files = workflow.documents(cls.root)
        cls.register = cls.files[workflow.REGISTER].decode()

    def test_published_snapshot(self):
        result = workflow.check(self.root, commit=self.commit, index=True)
        self.assertIn("13 targets", result)
        self.assertIn("No verdict inferred", result)
        for ledger in workflow.LEDGER.values():
            self.assertIn(ledger, result)

    def test_contract_rules_follow_trusted_revision_only(self):
        with patch.object(workflow.check_contracts, "check") as local, \
                patch.object(workflow.subprocess, "run") as process:
            workflow.check_programme(self.root, None)
            local.assert_called_once_with(self.root)
            process.assert_not_called()
            process.return_value.returncode = 0
            workflow.check_programme(self.root, "1" * 40)
            self.assertEqual(process.call_args.kwargs["cwd"], self.root)
            self.assertIn("scripts/check_contracts.py", process.call_args.args[0])
            process.return_value.returncode = 1
            process.return_value.stderr = "bad pinned contract"
            with self.assertRaisesRegex(ValueError, "bad pinned contract"):
                workflow.check_programme(self.root, "1" * 40)

    def test_partial_and_complete(self):
        with patch.object(workflow, "MODULES", workflow.MODULES | {"proposal/next.md"}):
            self.assertIn("Pending modules", workflow.check(self.root))
            with self.assertRaisesRegex(ValueError, "missing programme modules"):
                workflow.check(self.root, complete=True)

    def test_detached_duplicate_or_truncated_row(self):
        row = next(r for r in self.register.splitlines() if r.startswith("| P01 |"))
        for bad in (row + "\n" + row, "\n" + row, row[:-1], row.replace(" Open ", " ")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                workflow.tables(self.register.replace(row, bad, 1))

    def test_targets_and_conditional_imports(self):
        for old, new, error in (
            ("| P13 |", "| P14 |", "P01 through P13"),
            ("| Open |", "| Reviewed |", "remain Open"),
            ("01-foundations/astra/", "02-rings/astra/", "own card"),
            ("`P02.rings@1`", "`P02.rings@2`", "conditional imports"),
        ):
            with self.subTest(old=old), self.assertRaisesRegex(ValueError, error):
                targets, _ = workflow.tables(self.register.replace(old, new, 1))
                workflow.check_targets(targets, self.files)

    def test_archive_identity_is_checked_before_export(self):
        with patch.object(workflow, "git", side_effect=[b"a" * 40, b"changed"]):
            with self.assertRaisesRegex(ValueError, "immutable archive"):
                with workflow.committed("HEAD"):
                    self.fail("unexpected export")


class ReviewTest(unittest.TestCase):
    def setUp(self):
        self.proof = "research/phases/01-foundations/astra/lemma.md"
        self.report = "research/phases/01-foundations/reviews/verdict.md"
        proof = b"# P01.1\nFixture only.\n"
        self.pin = "1" * 40
        self.verdict = f"""# Review fixture
- Claim ID · P01.1
- Claim · Fixture
- Proof location · {self.proof}#p011
- Author model · GPT-6.3 Astra
- Reviewer model · Independent fixture 1
- Reviewed commit · {self.pin}
- Proof SHA-256 · {hashlib.sha256(proof).hexdigest()}
- Scope · Finite sets
- Depends on · none
- Verdict · Accept
- Signed · Test fixture
- Date · 2026-12-29
"""
        self.files = {
            workflow.LEDGER["P01"]: b"# P01\nP01.1 and P01.2",
            self.proof: proof,
            self.report: self.verdict.encode(),
        }
        self.proof_link = "[proof](phases/01-foundations/astra/lemma.md#p011)"
        self.review_link = "[review](phases/01-foundations/reviews/verdict.md)"
        self.claim = ["Fixture", "Finite sets", "none", "Reviewed",
                      self.proof_link + " " + self.review_link]

    def test_signed_review_and_pinned_proof(self):
        with patch.object(workflow, "git", side_effect=[b"", self.files[self.proof]]) as command:
            workflow.check_claims({"P01.1": self.claim}, self.files, "2" * 40)
            command.assert_called_with("show", f"{self.pin}:{self.proof}")
        with patch.object(workflow, "git", side_effect=[b"", b"earlier text"]):
            with self.assertRaisesRegex(ValueError, "proof differs"):
                workflow.check_claims({"P01.1": self.claim}, self.files, "2" * 40)

    def test_missing_stale_or_self_review(self):
        for old, new, error in (
            ("P01.1", "P01.2", "Claim ID"),
            ("Fixture", "Broader statement", "Claim"),
            ("#p011", "#p012", "Proof location"),
            ("Finite sets", "All sets", "Scope"),
            ("none", "P02.1", "Depends on"),
            ("Accept", "Revise", "Verdict"),
            ("Test fixture", "", "Signed"),
            ("Independent fixture 1", "GPT 6.3 Astra (second session)", "different model"),
            (self.pin, "HEAD", "full reviewed commit"),
            ("2026-12-29", "2026-12-40", "day"),
            ("# Review fixture", "- Signed · Another", "repeated review field"),
        ):
            with self.subTest(old=old), self.assertRaisesRegex(ValueError, error):
                files = {**self.files, self.report: self.verdict.replace(old, new).encode()}
                workflow.check_claims({"P01.1": self.claim}, files)

    def test_no_promotion_without_exact_evidence(self):
        for name in (self.report, self.proof, workflow.LEDGER["P01"]):
            with self.subTest(name=name), self.assertRaises(ValueError):
                workflow.check_claims({"P01.1": self.claim}, {k: v for k, v in self.files.items() if k != name})
        self.files[self.proof] += b"updated"
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            workflow.check_claims({"P01.1": self.claim}, self.files)
        self.claim[-1] = self.proof_link
        with self.assertRaisesRegex(ValueError, "independent review"):
            workflow.check_claims({"P01.1": self.claim}, self.files)
        self.claim[3] = "Proposed"
        workflow.check_claims({"P01.1": self.claim}, self.files)

    def test_dependency_graph(self):
        first = ["First", "Finite sets", "P01.2", "Open", "ledger"]
        second = ["Second", "Finite sets", "P01.1", "Open", "ledger"]
        with self.assertRaisesRegex(ValueError, "unknown dependency"):
            workflow.check_claims({"P01.1": first}, self.files)
        with self.assertRaisesRegex(ValueError, "circular proof dependencies"):
            workflow.check_claims({"P01.1": first, "P01.2": second}, self.files)
        self.claim[2] = "P01.2"
        with self.assertRaisesRegex(ValueError, "unreviewed theorem dependency"):
            workflow.check_claims({"P01.1": self.claim, "P01.2": second}, self.files)
