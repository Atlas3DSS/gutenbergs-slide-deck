"""Atomic Tool 4: INT4 Bullion slide packer, walker, and Monkey Graph linker.

Handles bit-exact symmetric INT4 quantization/unpacking of low-rank slide
matrices, interactive walking across multiple sparse priors and human slides,
and Monkey-Graph linkage back to Plato's Toolkit and sister repositories.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
from typing import Mapping, Sequence

from .priors import MultiPriorAtlas, _cosine

MONKEY_GRAPH_SISTER_REPOS: tuple[dict[str, str], ...] = (
    {
        "repo": "Atlas3DSS/platos-toolkit",
        "edge": "hub_parent",
        "role": "Atomic geometry, acoustic, routing, and literature hub.",
    },
    {
        "repo": "Atlas3DSS/gutenbergs-manifold",
        "edge": "tokenizer_sibling",
        "role": "Lossless manifold-aware tokenization with open priors.",
    },
    {
        "repo": "Atlas3DSS/monkey-fleas",
        "edge": "adapter_sibling",
        "role": "Low-rank INT4/rANS o_proj Microfiche Fleas and VL hooks.",
    },
    {
        "repo": "Atlas3DSS/atlas-microfiche-fleas",
        "edge": "multimodal_sibling",
        "role": "Multimodal DiT/ViT/audio Microfiche Flea tradeoff ledger.",
    },
    {
        "repo": "Atlas3DSS/enclosure-bullshit-tunnel",
        "edge": "epistemic_sibling",
        "role": "Scale-invariant DPI / flat-map collapse falsifier + Lean 4.",
    },
    {
        "repo": "Atlas3DSS/atlas-stack-bench",
        "edge": "eval_consumer",
        "role": "Deterministic zero-LLM-judge Kaggle benchmark suite.",
    },
    {
        "repo": "Atlas3DSS/quotient-manifold-bridges",
        "edge": "math_subthesis",
        "role": "Prose-stripped mathematical sub-thesis: 5 coupled classical conservation inequalities and 9 attack vectors.",
    },
)


MAX_ACTIVE_INTERVENTION_PARAMS_B: float = 4.0


def enforce_active_intervention_policy(
    params_b: float,
    toggle_off_max_abs_diff: float | None = None,
    max_active_params_b: float = MAX_ACTIVE_INTERVENTION_PARAMS_B,
) -> dict[str, object]:
    """Fail closed on >4B active interventions or missing Toggle-OFF=0.0 parity."""
    if params_b <= 0.0:
        raise ValueError("params_b must be strictly positive.")
    if params_b > max_active_params_b:
        raise ValueError(
            f"Active intervention blocked: {params_b}B exceeds "
            f"<= {max_active_params_b}B policy cap."
        )
    if toggle_off_max_abs_diff is None:
        raise ValueError(
            "Active intervention blocked: Toggle-OFF=0.0 parity measurement is required."
        )
    if float(toggle_off_max_abs_diff) != 0.0:
        raise ValueError(
            f"Active intervention blocked: Toggle-OFF max_abs_diff="
            f"{toggle_off_max_abs_diff} != 0.0."
        )
    return {
        "allowed": True,
        "params_b": float(params_b),
        "max_active_params_b": float(max_active_params_b),
        "toggle_off_max_abs_diff": 0.0,
        "certifies_zero_unknowns": False,
    }


def pack_int4_symmetric(
    values: Sequence[float],
    group_size: int = 64,
) -> dict[str, object]:
    """Pack a flat float vector into grouped symmetric INT4 nibbles [-7, 7]."""
    if group_size <= 0 or group_size % 2 != 0:
        raise ValueError("group_size must be a positive even integer.")
    n = len(values)
    if n == 0:
        raise ValueError("values must be non-empty.")

    scales: list[float] = []
    q_vals: list[int] = []
    for start in range(0, n, group_size):
        chunk = [float(x) for x in values[start : start + group_size]]
        amax = max(abs(x) for x in chunk)
        scale = (amax / 7.0) if amax > 0.0 else 1.0
        scales.append(scale)
        for x in chunk:
            q = int(round(x / scale))
            q = max(-7, min(7, q))
            q_vals.append(q)

    packed = bytearray()
    for i in range(0, len(q_vals), 2):
        lo = q_vals[i] + 8
        hi = (q_vals[i + 1] + 8) if (i + 1 < len(q_vals)) else 8
        packed.append(((hi & 0x0F) << 4) | (lo & 0x0F))

    payload_bytes = bytes(packed)
    return {
        "length": n,
        "group_size": group_size,
        "scales": scales,
        "packed_hex": payload_bytes.hex(),
        "packed_bytes": len(payload_bytes) + 2 * len(scales),
        "sha256": hashlib.sha256(payload_bytes).hexdigest(),
    }


def unpack_int4_symmetric(packed_obj: Mapping[str, object]) -> list[float]:
    """Unpack a grouped symmetric INT4 payload back to float values."""
    length = int(packed_obj["length"])
    group_size = int(packed_obj["group_size"])
    scales = [float(s) for s in packed_obj["scales"]]
    raw = bytes.fromhex(str(packed_obj["packed_hex"]))
    expected_sha = str(packed_obj["sha256"])
    actual_sha = hashlib.sha256(raw).hexdigest()
    if actual_sha != expected_sha:
        raise ValueError("INT4 slide SHA-256 verification failed.")

    q_vals: list[int] = []
    for byte in raw:
        lo = (byte & 0x0F) - 8
        hi = ((byte >> 4) & 0x0F) - 8
        q_vals.append(lo)
        if len(q_vals) < length:
            q_vals.append(hi)
    q_vals = q_vals[:length]

    out: list[float] = []
    for idx, q in enumerate(q_vals):
        scale = scales[idx // group_size]
        out.append(float(q) * scale)
    return out


@dataclass(frozen=True)
class BullionSlide:
    """Self-verifying INT4 slide container for one dense projection."""

    key: str
    region: str
    label: str
    rank: int
    prior_name: str
    packed_payload: dict[str, object]

    def to_json(self) -> str:
        """Serialize the slide deterministically to formatted JSON."""
        return json.dumps(self.__dict__, indent=2, sort_keys=True) + "\n"


class SlideDeckWalker:
    """Interactive walker for stepping or sliding across priors and humans."""

    def __init__(self, atlas: MultiPriorAtlas) -> None:
        """Bind walker to a loaded MultiPriorAtlas."""
        self.atlas = atlas

    def walk_neighbors(
        self,
        author_key: str,
        top_k: int = 5,
    ) -> list[dict[str, object]]:
        """Find nearest human slides to a chosen anchor human slide."""
        if author_key not in self.atlas.author_coords:
            raise KeyError(f"Unknown author: {author_key}")
        vec = self.atlas.author_coords[author_key]
        rows = self.atlas.nearest_authors(vec, top_k=top_k + 1)
        return [r for r in rows if r["key"] != author_key][:top_k]

    def slide_interpolate(
        self,
        source_key: str,
        target_key: str,
        alpha: float = 0.5,
        top_k: int = 5,
    ) -> dict[str, object]:
        """Slide smoothly along the geodesic chord between two human slides."""
        if not 0.0 <= alpha <= 1.0:
            raise ValueError("alpha must lie in [0.0, 1.0].")
        v0 = self.atlas.author_coords[source_key]
        v1 = self.atlas.author_coords[target_key]
        blend = [(1.0 - alpha) * a + alpha * b for a, b in zip(v0, v1)]
        return {
            "source": source_key,
            "target": target_key,
            "alpha": alpha,
            "endpoint_cosine": round(_cosine(v0, v1), 5),
            "nearest_slides": self.atlas.nearest_authors(blend, top_k=top_k),
        }

    def pack_author_slide(
        self,
        author_key: str,
        prior_name: str = "global",
        rank: int = 2,
    ) -> BullionSlide:
        """Pack an author's dense residual relative to a chosen prior."""
        resid = self.atlas.residual_from_prior(
            author_key, prior_name=prior_name
        )
        packed = pack_int4_symmetric(resid, group_size=8)
        return BullionSlide(
            key=author_key,
            region=self.atlas.author_regions[author_key],
            label=self.atlas.author_labels[author_key],
            rank=rank,
            prior_name=prior_name,
            packed_payload=packed,
        )


def build_monkey_graph(
    atlas: MultiPriorAtlas,
    top_k_edges: int = 3,
) -> dict[str, object]:
    """Export a walkable Monkey Graph linking repos, priors, and slides."""
    walker = SlideDeckWalker(atlas)
    prior_nodes = [
        {"id": p, "kind": "sparse_prior"} for p in atlas.list_priors()
    ]
    slide_nodes = [
        {
            "id": f"slide:{key}",
            "kind": "bullion_slide",
            "region": atlas.author_regions[key],
            "label": atlas.author_labels[key],
        }
        for key in sorted(atlas.author_coords)
    ]
    edges: list[dict[str, object]] = []
    for key in sorted(atlas.author_coords):
        reg = atlas.author_regions[key]
        edges.append(
            {
                "from": f"region:{reg}",
                "to": f"slide:{key}",
                "kind": "regional_prior_member",
            }
        )
        for nbr in walker.walk_neighbors(key, top_k=top_k_edges):
            edges.append(
                {
                    "from": f"slide:{key}",
                    "to": f"slide:{nbr['key']}",
                    "kind": "subspace_neighbor",
                    "cosine": nbr["cosine"],
                }
            )
    return {
        "schema": "gutenbergs_slide_deck_monkey_graph/v1",
        "sister_repos": list(MONKEY_GRAPH_SISTER_REPOS),
        "priors": prior_nodes,
        "slides": slide_nodes,
        "edges": edges,
        "n_priors": len(prior_nodes),
        "n_slides": len(slide_nodes),
        "n_edges": len(edges),
        "certifies_zero_unknowns": False,
        "norm_check": round(
            math.sqrt(sum(x * x for x in atlas.global_prior)), 6
        ),
    }
