"""Deterministic offline unit tests for Gutenberg's Slide Deck."""

from __future__ import annotations

import ast
import contextlib
import hashlib
import io
import json
import pathlib
import re
import unittest

from gutenbergs_slide_deck import (
    BOOKS,
    CROSS12_KEYS,
    SlideDeckWalker,
    build_monkey_graph,
    build_multi_prior_atlas,
    detect_tlpq_knee,
    enforce_active_intervention_policy,
    harvest_author,
    pack_int4_symmetric,
    select_preset_dial,
    shannon_effective_rank,
    strip_gutenberg,
    unpack_int4_symmetric,
    verify_public_domain_entry,
)
from gutenbergs_slide_deck.cli import main as cli_main

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "evidence"


class TestPublicDomainGuard(unittest.TestCase):
    """Verify strict pre-1925 US Public Domain eligibility and blocks."""

    def test_all_27_books_pass_pre_1925_pd(self) -> None:
        """Confirm every bundled catalog voice passes pre-1925 PD checks."""
        self.assertEqual(len(BOOKS), 27)
        self.assertEqual(len(CROSS12_KEYS), 12)
        keys = {b.key for b in BOOKS}
        self.assertEqual(len(keys), 27)
        for k in CROSS12_KEYS:
            self.assertIn(k, keys)
        for book in BOOKS:
            ok, reason = verify_public_domain_entry(
                book.label, book.pub_or_death_year
            )
            self.assertTrue(ok, msg=f"{book.key} failed: {reason}")

    def test_in_copyright_estates_fail_closed(self) -> None:
        """Confirm living or post-1924 estates are strictly rejected."""
        ok_w, r_w = verify_public_domain_entry("Alan Watts (d.1973)", 1973)
        ok_l, r_l = verify_public_domain_entry("Timothy Leary (d.1996)", 1996)
        ok_y, r_y = verify_public_domain_entry("Later Work (1955)", 1955)
        self.assertFalse(ok_w)
        self.assertIn("blocked_in_copyright_estate", r_w)
        self.assertFalse(ok_l)
        self.assertIn("blocked_in_copyright_estate", r_l)
        self.assertFalse(ok_y)
        self.assertIn("year_after_cutoff", r_y)

    def test_strip_and_harvest_disjoint_split(self) -> None:
        """Verify Gutenberg stripping and deterministic 60/40 harvesting."""
        sample_sent = (
            "In silence we contemplate joy and truth beyond every passing "
            "shadow of fear in the quiet morning light."
        )
        raw = (
            "Header text\n"
            "*** START OF THE PROJECT GUTENBERG EBOOK TEST ***\n"
            + (" ".join([sample_sent] * 40))
            + "\n*** END OF THE PROJECT GUTENBERG EBOOK TEST ***\nFooter"
        )
        body = strip_gutenberg(raw)
        self.assertNotIn("Header text", body)
        self.assertNotIn("Footer", body)
        rec = harvest_author(body, "test_key", "TestRegion", "Test Label")
        self.assertGreater(len(rec["fit_anchors"]), 0)
        self.assertGreater(len(rec["eval_anchors"]), 0)
        self.assertEqual(len(rec["body_sha256"]), 64)


class TestMultiPriorAndWalker(unittest.TestCase):
    """Verify multi-prior geometry, INT4 slide packing, and Monkey Graph."""

    def setUp(self) -> None:
        """Load the sealed 27-author 32D coordinate map from evidence/."""
        coords_path = EVIDENCE / "global27_sparse_prior_coords_32d.json"
        self.coords_payload = json.loads(
            coords_path.read_text(encoding="utf-8")
        )
        self.atlas = build_multi_prior_atlas(self.coords_payload)
        self.walker = SlideDeckWalker(self.atlas)

    def test_multiple_priors_exist_and_compose(self) -> None:
        """Confirm global plus 8 regional priors and custom blending work."""
        priors = self.atlas.list_priors()
        self.assertIn("global", priors)
        self.assertEqual(len(priors), 9)
        blend = self.atlas.compose_custom_prior(
            {"region:Africa": 0.5, "region:Asia-East": 0.5}
        )
        self.assertEqual(len(blend), len(self.atlas.global_prior))
        nbrs = self.atlas.nearest_authors(blend, top_k=5)
        self.assertEqual(len(nbrs), 5)

    def test_int4_pack_unpack_and_tamper_rejection(self) -> None:
        """Verify grouped symmetric INT4 round-trip accuracy and SHA guard."""
        slide = self.walker.pack_author_slide(
            "africa_augustine", prior_name="region:Africa", rank=2
        )
        restored = unpack_int4_symmetric(slide.packed_payload)
        orig = self.atlas.residual_from_prior(
            "africa_augustine", prior_name="region:Africa"
        )
        self.assertEqual(len(restored), len(orig))
        gsize = int(slide.packed_payload["group_size"])
        scales = [float(s) for s in slide.packed_payload["scales"]]
        for idx, (a, b) in enumerate(zip(orig, restored)):
            bound = 0.5 * scales[idx // gsize] + 1e-9
            self.assertLessEqual(abs(a - b), bound)

        tampered = dict(slide.packed_payload)
        tampered["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            unpack_int4_symmetric(tampered)

    def test_slide_interpolation_and_monkey_graph(self) -> None:
        """Verify geodesic interpolation and Monkey Graph schema."""
        mid = self.walker.slide_interpolate(
            "africa_augustine", "asia_confucius", alpha=0.5, top_k=4
        )
        self.assertEqual(len(mid["nearest_slides"]), 4)
        graph = build_monkey_graph(self.atlas, top_k_edges=3)
        self.assertEqual(graph["n_slides"], 27)
        self.assertEqual(graph["n_priors"], 9)
        self.assertFalse(graph["certifies_zero_unknowns"])
        repo_names = {r["repo"] for r in graph["sister_repos"]}
        self.assertIn("Atlas3DSS/platos-toolkit", repo_names)

    def test_shannon_effective_rank(self) -> None:
        """Verify Shannon effective rank on isotropic vs rank-1 spectra."""
        self.assertAlmostEqual(
            shannon_effective_rank([1.0, 1.0, 1.0, 1.0]), 4.0, places=5
        )
        self.assertAlmostEqual(
            shannon_effective_rank([5.0, 0.0, 0.0]), 1.0, places=5
        )


class TestTlpqKneeAndEvidence(unittest.TestCase):
    """Verify TLPQ knee selection, sealed results, CLI, and repo hygiene."""

    def setUp(self) -> None:
        """Load the sealed 27-global live-silicon results JSON."""
        res_path = (
            EVIDENCE / "pvft_gutenbergs_slide_deck_27global_01_results.json"
        )
        self.res = json.loads(res_path.read_text(encoding="utf-8"))

    def test_tlpq_knee_and_budget_selection(self) -> None:
        """Verify TLPQ knee trace detects presets and honors KB caps."""
        rows = self.res["tlpq_rank_knee"]
        report = detect_tlpq_knee(rows)
        self.assertEqual(report["n_points"], 3)
        compact = select_preset_dial(rows, mode="compact")
        self.assertEqual(compact.rank, 1)
        capped = select_preset_dial(rows, max_kb=100.0, mode="max_fidelity")
        self.assertLessEqual(capped.card_int4_kb, 100.0)
        with self.assertRaises(ValueError):
            select_preset_dial(rows, max_kb=1.0)

    def test_cli_subcommands_exit_zero(self) -> None:
        """Confirm all offline CLI subcommands exit cleanly with code 0."""
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(cli_main(["audit-pd"]), 0)
            self.assertEqual(cli_main(["priors"]), 0)
            self.assertEqual(
                cli_main(["knee", "--mode", "efficiency_knee"]), 0
            )
            self.assertEqual(
                cli_main(
                    ["walk", "--author", "africa_augustine", "--top-k", "3"]
                ),
                0,
            )
            self.assertEqual(cli_main(["graph", "--top-k", "2"]), 0)

    def test_active_intervention_policy_and_sealed_addendum(self) -> None:
        """Verify <=4B Toggle-OFF=0.0 fail-closed guard and sealed addendum."""
        ok = enforce_active_intervention_policy(
            params_b=4.0, toggle_off_max_abs_diff=0.0
        )
        self.assertTrue(ok["allowed"])
        self.assertFalse(ok["certifies_zero_unknowns"])
        with self.assertRaises(ValueError):
            enforce_active_intervention_policy(
                params_b=7.6, toggle_off_max_abs_diff=0.0
            )
        with self.assertRaises(ValueError):
            enforce_active_intervention_policy(
                params_b=3.0, toggle_off_max_abs_diff=None
            )
        with self.assertRaises(ValueError):
            enforce_active_intervention_policy(
                params_b=3.0, toggle_off_max_abs_diff=1e-6
            )

        addendum_path = ROOT / "EVIDENCE_PROVENANCE_ADDENDUM.json"
        addendum = json.loads(addendum_path.read_text(encoding="utf-8"))
        self.assertFalse(addendum["certifies_zero_unknowns"])
        for entry in (
            addendum["active_intervention_policy"]["archived_exceeds_4b_entries"]
            + addendum["immutable_host_string_provenance"]
            + addendum["terminology_addendum"]
        ):
            fp = ROOT / entry["file"]
            actual = hashlib.sha256(fp.read_bytes()).hexdigest()
            self.assertEqual(actual, entry["sha256"], msg=entry["file"])

    def test_repo_hygiene_and_pep257(self) -> None:
        """Verify zero local paths, zero dial slang, and docstrings."""
        banned_path = "/home/" + "orwel"
        banned_re = re.compile(
            "Freak" + "azoid|\\bVi" + "k\\b|\\bMu" + "rp\\b"
        )
        for py_path in sorted(ROOT.rglob("*.py")):
            src = py_path.read_text(encoding="utf-8")
            self.assertNotIn(banned_path, src, msg=str(py_path))
            self.assertIsNone(banned_re.search(src), msg=str(py_path))
            tree = ast.parse(src, filename=str(py_path))
            self.assertIsNotNone(ast.get_docstring(tree), msg=str(py_path))
            for node in ast.walk(tree):
                if isinstance(
                    node,
                    (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef),
                ):
                    if not node.name.startswith("_"):
                        self.assertIsNotNone(
                            ast.get_docstring(node),
                            msg=f"{py_path}:{node.lineno}:{node.name}",
                        )


if __name__ == "__main__":
    unittest.main()
