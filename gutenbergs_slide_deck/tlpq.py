"""Atomic Tool 3: TLPQ rank-knee detector and selectable preset dial engine.

Applies the same TLPQ (Target Loss Per Quantized Kilobyte) crossover
framework across slide ranks so users inspect exact byte-size, fit-time,
and held-out NLL trade-offs and choose their own preset dial.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence


@dataclass(frozen=True)
class TlpqKneePoint:
    """Single measured operating point on a slide rank-vs-size curve."""

    rank: int
    preset_dial: str
    mean_card_int4_kb: float
    mean_fit_s: float
    mean_own_nll_gain: float
    gain_per_10kb: float


@dataclass(frozen=True)
class PresetDial:
    """User-selectable operating preset returned by the TLPQ knee engine."""

    name: str
    rank: int
    card_int4_kb: float
    expected_nll_gain: float
    gain_per_10kb: float
    rationale: str


def _parse_points(
    rows: Sequence[Mapping[str, object]],
) -> list[TlpqKneePoint]:
    """Validate and sort raw TLPQ knee records by ascending rank."""
    if not rows:
        raise ValueError("TLPQ knee trace must be non-empty.")
    pts = []
    for row in rows:
        kb = float(row["mean_card_int4_kb"])
        gain = float(row["mean_own_nll_gain"])
        g10 = float(
            row.get(
                "gain_per_10kb",
                gain / max(kb / 10.0, 1e-9),
            )
        )
        pts.append(
            TlpqKneePoint(
                rank=int(row["rank"]),
                preset_dial=str(row["preset_dial"]),
                mean_card_int4_kb=kb,
                mean_fit_s=float(row.get("mean_fit_s", 0.0)),
                mean_own_nll_gain=gain,
                gain_per_10kb=round(g10, 6),
            )
        )
    pts.sort(key=lambda p: p.rank)
    return pts


def detect_tlpq_knee(
    rows: Sequence[Mapping[str, object]],
) -> dict[str, object]:
    """Compute marginal gain-per-KB deltas and Pareto knee recommendations."""
    pts = _parse_points(rows)
    best_eff = max(pts, key=lambda p: p.gain_per_10kb)
    best_gain = max(pts, key=lambda p: p.mean_own_nll_gain)
    smallest = min(pts, key=lambda p: p.mean_card_int4_kb)

    marginals: list[dict[str, object]] = []
    for prev, curr in zip(pts, pts[1:]):
        dkb = curr.mean_card_int4_kb - prev.mean_card_int4_kb
        dgain = curr.mean_own_nll_gain - prev.mean_own_nll_gain
        mg10 = (dgain / (dkb / 10.0)) if dkb > 0.0 else 0.0
        marginals.append(
            {
                "from_rank": prev.rank,
                "to_rank": curr.rank,
                "delta_kb": round(dkb, 3),
                "delta_nll_gain": round(dgain, 5),
                "marginal_gain_per_10kb": round(mg10, 5),
            }
        )

    presets = {
        "compact": PresetDial(
            name=smallest.preset_dial,
            rank=smallest.rank,
            card_int4_kb=smallest.mean_card_int4_kb,
            expected_nll_gain=smallest.mean_own_nll_gain,
            gain_per_10kb=smallest.gain_per_10kb,
            rationale="Minimum INT4 footprint for edge or pocket storage.",
        ),
        "efficiency_knee": PresetDial(
            name=best_eff.preset_dial,
            rank=best_eff.rank,
            card_int4_kb=best_eff.mean_card_int4_kb,
            expected_nll_gain=best_eff.mean_own_nll_gain,
            gain_per_10kb=best_eff.gain_per_10kb,
            rationale="Highest measured NLL gain per 10 KB of INT4 payload.",
        ),
        "max_fidelity": PresetDial(
            name=best_gain.preset_dial,
            rank=best_gain.rank,
            card_int4_kb=best_gain.mean_card_int4_kb,
            expected_nll_gain=best_gain.mean_own_nll_gain,
            gain_per_10kb=best_gain.gain_per_10kb,
            rationale="Maximum held-out NLL lift within measured rank grid.",
        ),
    }
    return {
        "n_points": len(pts),
        "points": [p.__dict__ for p in pts],
        "marginals": marginals,
        "presets": {k: v.__dict__ for k, v in presets.items()},
    }


def select_preset_dial(
    rows: Sequence[Mapping[str, object]],
    max_kb: float | None = None,
    mode: str = "efficiency_knee",
) -> PresetDial:
    """Select the user's preferred operating dial under optional KB cap."""
    pts = _parse_points(rows)
    if max_kb is not None:
        eligible = [p for p in pts if p.mean_card_int4_kb <= float(max_kb)]
        if not eligible:
            raise ValueError(
                f"No slide rank fits within max_kb={max_kb} "
                f"(smallest={pts[0].mean_card_int4_kb} KB)."
            )
    else:
        eligible = pts

    if mode == "compact":
        chosen = min(eligible, key=lambda p: p.mean_card_int4_kb)
        reason = "Lowest INT4 footprint matching budget."
    elif mode == "max_fidelity":
        chosen = max(eligible, key=lambda p: p.mean_own_nll_gain)
        reason = "Highest held-out NLL gain matching budget."
    elif mode == "efficiency_knee":
        chosen = max(eligible, key=lambda p: p.gain_per_10kb)
        reason = "Peak NLL gain per 10 KB matching budget."
    else:
        raise ValueError(
            "mode must be one of: compact, efficiency_knee, max_fidelity."
        )

    return PresetDial(
        name=chosen.preset_dial,
        rank=chosen.rank,
        card_int4_kb=chosen.mean_card_int4_kb,
        expected_nll_gain=chosen.mean_own_nll_gain,
        gain_per_10kb=chosen.gain_per_10kb,
        rationale=reason,
    )
