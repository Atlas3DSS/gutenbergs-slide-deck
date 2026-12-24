"""Gutenberg's Slide Deck: multi-prior flat maps and Bullion slide tools.

Provides atomic, standalone modules for harvesting strictly pre-1925 US
Public Domain corpora, constructing multiple regional and local sparse
priors (never a single mandatory global prior), tracing TLPQ rank-size-loss
knees with selectable preset dials, packing symmetric INT4 Bullion slides,
and walking the resulting Monkey Graph across sister repositories.
"""

from .corpus import (
    ANCHOR_WORDS,
    BOOKS,
    CROSS12_KEYS,
    EXCLUDED_IN_COPYRIGHT_ESTATES,
    harvest_author,
    strip_gutenberg,
    verify_public_domain_entry,
)
from .priors import (
    MultiPriorAtlas,
    build_multi_prior_atlas,
    shannon_effective_rank,
)
from .slides import (
    MAX_ACTIVE_INTERVENTION_PARAMS_B,
    MONKEY_GRAPH_SISTER_REPOS,
    BullionSlide,
    SlideDeckWalker,
    build_monkey_graph,
    enforce_active_intervention_policy,
    pack_int4_symmetric,
    unpack_int4_symmetric,
)
from .tlpq import (
    PresetDial,
    TlpqKneePoint,
    detect_tlpq_knee,
    select_preset_dial,
)

__all__ = [
    "ANCHOR_WORDS",
    "BOOKS",
    "CROSS12_KEYS",
    "EXCLUDED_IN_COPYRIGHT_ESTATES",
    "BullionSlide",
    "MAX_ACTIVE_INTERVENTION_PARAMS_B",
    "MONKEY_GRAPH_SISTER_REPOS",
    "MultiPriorAtlas",
    "PresetDial",
    "SlideDeckWalker",
    "TlpqKneePoint",
    "build_monkey_graph",
    "build_multi_prior_atlas",
    "detect_tlpq_knee",
    "enforce_active_intervention_policy",
    "harvest_author",
    "pack_int4_symmetric",
    "select_preset_dial",
    "shannon_effective_rank",
    "strip_gutenberg",
    "unpack_int4_symmetric",
    "verify_public_domain_entry",
]
