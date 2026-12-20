"""Unified CLI exposing each atomic tool in Gutenberg's Slide Deck."""

from __future__ import annotations

import argparse
import json
import pathlib
from typing import Sequence

from .corpus import BOOKS, verify_public_domain_entry
from .priors import build_multi_prior_atlas
from .slides import SlideDeckWalker, build_monkey_graph
from .tlpq import detect_tlpq_knee, select_preset_dial


def _default_evidence_dir() -> pathlib.Path:
    """Resolve the bundled evidence directory relative to the package root."""
    return pathlib.Path(__file__).resolve().parent.parent / "evidence"


def _load_json(path: pathlib.Path) -> dict[str, object]:
    """Read and parse a UTF-8 JSON object from disk."""
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: Sequence[str] | None = None) -> int:
    """Dispatch CLI subcommands for priors, knee dials, walking, and audit."""
    parser = argparse.ArgumentParser(
        prog="gutenbergs-slide-deck",
        description="Atomic multi-prior Bullion slide deck & TLPQ tools.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_priors = sub.add_parser(
        "priors", help="List multiple sparse priors and audit regional MSE."
    )
    p_priors.add_argument(
        "--coords",
        type=pathlib.Path,
        default=_default_evidence_dir()
        / "global27_sparse_prior_coords_32d.json",
    )

    p_knee = sub.add_parser(
        "knee", help="Trace TLPQ rank knee and select a preset dial."
    )
    p_knee.add_argument(
        "--results",
        type=pathlib.Path,
        default=_default_evidence_dir()
        / "pvft_gutenbergs_slide_deck_27global_01_results.json",
    )
    p_knee.add_argument(
        "--mode",
        choices=("compact", "efficiency_knee", "max_fidelity"),
        default="efficiency_knee",
    )
    p_knee.add_argument("--max-kb", type=float, default=None)

    p_walk = sub.add_parser(
        "walk", help="Walk neighbors or slide smoothly between two humans."
    )
    p_walk.add_argument("--author", required=True)
    p_walk.add_argument("--to", default=None)
    p_walk.add_argument("--alpha", type=float, default=0.5)
    p_walk.add_argument("--top-k", type=int, default=5)
    p_walk.add_argument(
        "--coords",
        type=pathlib.Path,
        default=_default_evidence_dir()
        / "global27_sparse_prior_coords_32d.json",
    )

    p_graph = sub.add_parser(
        "graph", help="Emit the walkable Monkey Graph JSON across repos."
    )
    p_graph.add_argument("--top-k", type=int, default=3)
    p_graph.add_argument(
        "--coords",
        type=pathlib.Path,
        default=_default_evidence_dir()
        / "global27_sparse_prior_coords_32d.json",
    )

    sub.add_parser(
        "audit-pd", help="Verify every cataloged voice passes pre-1925 PD."
    )

    args = parser.parse_args(argv)
    if args.cmd == "audit-pd":
        rows = []
        all_ok = True
        for book in BOOKS:
            ok, reason = verify_public_domain_entry(
                book.label, book.pub_or_death_year
            )
            all_ok = all_ok and ok
            rows.append(
                {
                    "key": book.key,
                    "region": book.region,
                    "year": book.pub_or_death_year,
                    "ok": ok,
                    "reason": reason,
                }
            )
        payload = {"all_ok": all_ok, "count": len(rows), "books": rows}
        print(json.dumps(payload, indent=2))
        return 0 if all_ok else 1

    if args.cmd == "priors":
        atlas = build_multi_prior_atlas(_load_json(args.coords))
        out = {
            "selectable_priors": atlas.list_priors(),
            "audit": atlas.audit_multi_prior_advantage(),
        }
        print(json.dumps(out, indent=2))
        return 0

    if args.cmd == "knee":
        res = _load_json(args.results)
        rows = res["tlpq_rank_knee"]
        report = detect_tlpq_knee(rows)
        chosen = select_preset_dial(
            rows, max_kb=args.max_kb, mode=args.mode
        )
        print(
            json.dumps(
                {"selected_dial": chosen.__dict__, "knee_report": report},
                indent=2,
            )
        )
        return 0

    if args.cmd == "walk":
        atlas = build_multi_prior_atlas(_load_json(args.coords))
        walker = SlideDeckWalker(atlas)
        if args.to:
            out = walker.slide_interpolate(
                args.author, args.to, alpha=args.alpha, top_k=args.top_k
            )
        else:
            out = {
                "author": args.author,
                "neighbors": walker.walk_neighbors(
                    args.author, top_k=args.top_k
                ),
            }
        print(json.dumps(out, indent=2))
        return 0

    if args.cmd == "graph":
        atlas = build_multi_prior_atlas(_load_json(args.coords))
        graph = build_monkey_graph(atlas, top_k_edges=args.top_k)
        print(json.dumps(graph, indent=2))
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
