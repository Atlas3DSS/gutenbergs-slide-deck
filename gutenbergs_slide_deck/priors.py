"""Atomic Tool 2: Multi-prior sparse subspace builder.

Never constructs a single mandatory global prior. Instead, builds a library
of selectable sparse priors (global reference, per-region priors, and user
composed custom blends) and scores each prior honestly against dense local
per-human Bullion projections.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Mapping, Sequence


def _mean_vector(vectors: Sequence[Sequence[float]]) -> list[float]:
    """Compute elementwise arithmetic mean across non-empty vectors."""
    if not vectors:
        raise ValueError("Cannot compute mean of empty vector sequence.")
    dim = len(vectors[0])
    acc = [0.0] * dim
    for vec in vectors:
        if len(vec) != dim:
            raise ValueError("Mismatched vector dimensions.")
        for i, val in enumerate(vec):
            acc[i] += float(val)
    n = float(len(vectors))
    return [v / n for v in acc]


def _l2_sq(a: Sequence[float], b: Sequence[float]) -> float:
    """Compute squared Euclidean distance between equal-length vectors."""
    if len(a) != len(b):
        raise ValueError("Mismatched vector dimensions.")
    return sum((float(x) - float(y)) ** 2 for x, y in zip(a, b))


def _cosine(a: Sequence[float], b: Sequence[float]) -> float:
    """Compute cosine similarity between two equal-length vectors."""
    if len(a) != len(b):
        raise ValueError("Mismatched vector dimensions.")
    dot = sum(float(x) * float(y) for x, y in zip(a, b))
    na = math.sqrt(sum(float(x) * float(x) for x in a))
    nb = math.sqrt(sum(float(y) * float(y) for y in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (na * nb)


def shannon_effective_rank(singular_values: Sequence[float]) -> float:
    """Compute Roy & Vetterli (2007) Shannon effective rank exp(H(p))."""
    sq = [float(s) ** 2 for s in singular_values if float(s) > 0.0]
    total = sum(sq)
    if total <= 0.0:
        return 0.0
    entropy = 0.0
    for val in sq:
        prob = val / total
        entropy -= prob * math.log(prob)
    return math.exp(entropy)


@dataclass(frozen=True)
class MultiPriorAtlas:
    """Collection of selectable global, regional, and local sparse priors."""

    global_prior: list[float]
    regional_priors: dict[str, list[float]]
    author_coords: dict[str, list[float]]
    author_regions: dict[str, str]
    author_labels: dict[str, str]

    def list_priors(self) -> list[str]:
        """Return names of all selectable sparse priors in sorted order."""
        return ["global"] + [
            f"region:{reg}" for reg in sorted(self.regional_priors)
        ]

    def get_prior(self, prior_name: str) -> list[float]:
        """Retrieve a named global or regional sparse prior vector."""
        if prior_name == "global":
            return list(self.global_prior)
        if prior_name.startswith("region:"):
            reg = prior_name.split(":", 1)[1]
            if reg in self.regional_priors:
                return list(self.regional_priors[reg])
        if prior_name in self.regional_priors:
            return list(self.regional_priors[prior_name])
        raise KeyError(f"Unknown prior: {prior_name}")

    def compose_custom_prior(
        self,
        weights: Mapping[str, float],
    ) -> list[float]:
        """Blend named priors or author slides via normalized weights."""
        if not weights:
            raise ValueError("weights must be non-empty.")
        total_w = sum(abs(float(w)) for w in weights.values())
        if total_w <= 0.0:
            raise ValueError("Sum of absolute weights must be positive.")
        dim = len(self.global_prior)
        out = [0.0] * dim
        for name, weight in weights.items():
            if name in self.author_coords:
                vec = self.author_coords[name]
            else:
                vec = self.get_prior(name)
            scaled = float(weight) / total_w
            for i, val in enumerate(vec):
                out[i] += scaled * val
        return out

    def residual_from_prior(
        self,
        author_key: str,
        prior_name: str = "global",
    ) -> list[float]:
        """Compute an author's dense residual relative to any chosen prior."""
        if author_key not in self.author_coords:
            raise KeyError(f"Unknown author: {author_key}")
        base = self.get_prior(prior_name)
        coord = self.author_coords[author_key]
        return [c - b for c, b in zip(coord, base)]

    def nearest_authors(
        self,
        query_vec: Sequence[float],
        top_k: int = 5,
    ) -> list[dict[str, object]]:
        """Rank author slides by cosine similarity to a query coordinate."""
        scored = []
        for key, vec in self.author_coords.items():
            scored.append(
                {
                    "key": key,
                    "region": self.author_regions[key],
                    "label": self.author_labels[key],
                    "cosine": round(_cosine(query_vec, vec), 5),
                    "l2_sq": round(_l2_sq(query_vec, vec), 5),
                }
            )
        scored.sort(key=lambda row: float(row["cosine"]), reverse=True)
        return scored[: max(1, top_k)]

    def audit_multi_prior_advantage(self) -> dict[str, object]:
        """Measure regional leave-one-out MSE vs single flat global prior."""
        reg_wins = 0
        mse_global = []
        mse_regional = []
        for key, vec in self.author_coords.items():
            reg = self.author_regions[key]
            peers = [
                v
                for other, v in self.author_coords.items()
                if other != key and self.author_regions[other] == reg
            ]
            other_all = [
                v for other, v in self.author_coords.items() if other != key
            ]
            g_loo = _mean_vector(other_all)
            r_loo = _mean_vector(peers) if peers else g_loo
            d_g = _l2_sq(vec, g_loo) / len(vec)
            d_r = _l2_sq(vec, r_loo) / len(vec)
            mse_global.append(d_g)
            mse_regional.append(d_r)
            if d_r < d_g:
                reg_wins += 1
        return {
            "n_authors": len(self.author_coords),
            "n_regional_priors": len(self.regional_priors),
            "regional_loo_wins_over_global": reg_wins,
            "mean_mse_global_loo": round(
                sum(mse_global) / max(len(mse_global), 1), 6
            ),
            "mean_mse_regional_loo": round(
                sum(mse_regional) / max(len(mse_regional), 1), 6
            ),
        }


def build_multi_prior_atlas(payload: Mapping[str, object]) -> MultiPriorAtlas:
    """Construct a MultiPriorAtlas from exported 32D coordinate JSON."""
    raw_authors = payload.get("authors")
    if not isinstance(raw_authors, Mapping) or not raw_authors:
        raise ValueError("Payload must contain a non-empty 'authors' map.")
    author_coords: dict[str, list[float]] = {}
    author_regions: dict[str, str] = {}
    author_labels: dict[str, str] = {}
    by_region: dict[str, list[list[float]]] = {}
    for key, rec in raw_authors.items():
        if not isinstance(rec, Mapping):
            raise ValueError(f"Invalid author entry for {key}.")
        raw_coord = rec.get("fit_coord_32d", rec.get("coord_32d"))
        if raw_coord is None:
            raise ValueError(f"Missing 32D coordinate vector for {key}.")
        coord = [float(x) for x in raw_coord]
        reg = str(rec["region"])
        label = str(rec.get("label", key))
        author_coords[str(key)] = coord
        author_regions[str(key)] = reg
        author_labels[str(key)] = label
        by_region.setdefault(reg, []).append(coord)

    global_prior = _mean_vector(list(author_coords.values()))
    regional_priors = {
        reg: _mean_vector(vecs) for reg, vecs in sorted(by_region.items())
    }
    return MultiPriorAtlas(
        global_prior=global_prior,
        regional_priors=regional_priors,
        author_coords=author_coords,
        author_regions=author_regions,
        author_labels=author_labels,
    )
