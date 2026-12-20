"""Atomic Tool 1: Pre-1925 public-domain corpus harvester and estate guard.

Enforces two hard boundaries before any text enters a public slide deck:
1. Strict pre-1925 US Public Domain cutoff (zero in-copyright estates such
   as Alan Watts d.1973 or Timothy Leary d.1996).
2. Deterministic 60/40 disjoint fit/eval splitting with SHA-256 provenance.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import re
from typing import Any

MAX_PUBLIC_DOMAIN_PUB_YEAR = 1924

EXCLUDED_IN_COPYRIGHT_ESTATES: tuple[str, ...] = (
    "alan watts",
    "timothy leary",
)

ANCHOR_WORDS: tuple[str, ...] = (
    "joy",
    "sorrow",
    "fear",
    "truth",
    "time",
    "pain",
    "mind",
    "light",
    "love",
    "nature",
)


@dataclass(frozen=True)
class PublicDomainBook:
    """Metadata record for a single pre-1925 US Public Domain source."""

    key: str
    region: str
    gutenberg_id: int
    label: str
    pub_or_death_year: int


BOOKS: tuple[PublicDomainBook, ...] = (
    PublicDomainBook(
        "africa_augustine", "Africa", 3296,
        "St. Augustine (d.430) Confessions", 430,
    ),
    PublicDomainBook(
        "africa_equiano", "Africa", 15399,
        "Olaudah Equiano (d.1797) Narrative", 1797,
    ),
    PublicDomainBook(
        "africa_douglass", "Africa", 202,
        "Frederick Douglass (d.1895) My Bondage", 1895,
    ),
    PublicDomainBook(
        "africa_dubois", "Africa", 408,
        "W.E.B. Du Bois (1903 PD) Souls of Black Folk", 1903,
    ),
    PublicDomainBook(
        "asia_confucius", "Asia-East", 3330,
        "Confucius Analects (Legge 1893 PD)", 1893,
    ),
    PublicDomainBook(
        "asia_laozi", "Asia-East", 216,
        "Laozi Tao Te Ching (Legge 1891 PD)", 1891,
    ),
    PublicDomainBook(
        "asia_nitobe", "Asia-East", 12096,
        "Inazo Nitobe (1900 PD) Bushido", 1900,
    ),
    PublicDomainBook(
        "asia_okakura", "Asia-East", 769,
        "Kakuzo Okakura (1906 PD) Book of Tea", 1906,
    ),
    PublicDomainBook(
        "india_tagore", "India", 22217,
        "Rabindranath Tagore (1913 PD) Sadhana", 1913,
    ),
    PublicDomainBook(
        "india_vivekananda", "India", 27481,
        "Swami Vivekananda (d.1902) Yoga", 1902,
    ),
    PublicDomainBook(
        "india_upanishads", "India", 3283,
        "Upanishads (Max Muller 1879 PD)", 1879,
    ),
    PublicDomainBook(
        "mideast_gibran", "Middle-East", 58585,
        "Kahlil Gibran (1923 PD) The Prophet", 1923,
    ),
    PublicDomainBook(
        "mideast_khayyam", "Middle-East", 246,
        "Omar Khayyam (d.1131) Rubaiyat", 1131,
    ),
    PublicDomainBook(
        "russia_dostoevsky", "Russia", 28054,
        "Fyodor Dostoevsky (d.1881) Brothers Karamazov", 1881,
    ),
    PublicDomainBook(
        "russia_tolstoy", "Russia", 2600,
        "Leo Tolstoy (d.1910) War and Peace", 1910,
    ),
    PublicDomainBook(
        "russia_chekhov", "Russia", 13415,
        "Anton Chekhov (d.1904) Stories", 1904,
    ),
    PublicDomainBook(
        "island_liliuokalani", "Islands", 60559,
        "Queen Liliuokalani (1898 PD) Hawaii's Story", 1898,
    ),
    PublicDomainBook(
        "island_rizal", "Islands", 6737,
        "Jose Rizal (d.1896) Social Cancer", 1896,
    ),
    PublicDomainBook(
        "island_snorri", "Islands", 18947,
        "Snorri Sturluson (d.1241) Prose Edda", 1241,
    ),
    PublicDomainBook(
        "island_darwin", "Islands", 1227,
        "Charles Darwin (d.1882) Expression of Emotions", 1882,
    ),
    PublicDomainBook(
        "europe_aquinas", "Europe", 17611,
        "St. Thomas Aquinas (d.1274) Summa P1", 1274,
    ),
    PublicDomainBook(
        "europe_voltaire", "Europe", 18569,
        "Voltaire (d.1778) Philosophical Dictionary", 1778,
    ),
    PublicDomainBook(
        "europe_marcus", "Europe", 2680,
        "Marcus Aurelius (d.180) Meditations", 180,
    ),
    PublicDomainBook(
        "europe_nietzsche", "Europe", 4363,
        "Friedrich Nietzsche (d.1900) Beyond Good & Evil", 1900,
    ),
    PublicDomainBook(
        "europe_cervantes", "Europe", 996,
        "Miguel de Cervantes (d.1616) Don Quixote", 1616,
    ),
    PublicDomainBook(
        "americas_james", "Americas", 621,
        "William James (d.1910) Varieties of Religious Exp", 1910,
    ),
    PublicDomainBook(
        "americas_thoreau", "Americas", 205,
        "Henry David Thoreau (d.1862) Walden", 1862,
    ),
)

CROSS12_KEYS: tuple[str, ...] = (
    "africa_augustine",
    "africa_equiano",
    "asia_confucius",
    "asia_nitobe",
    "india_tagore",
    "mideast_gibran",
    "russia_dostoevsky",
    "island_liliuokalani",
    "island_rizal",
    "island_darwin",
    "europe_aquinas",
    "europe_voltaire",
)


def verify_public_domain_entry(
    label: str,
    pub_or_death_year: int,
) -> tuple[bool, str]:
    """Fail-closed check enforcing pre-1925 US Public Domain eligibility."""
    low = label.lower()
    for blocked in EXCLUDED_IN_COPYRIGHT_ESTATES:
        if blocked in low:
            return False, f"blocked_in_copyright_estate:{blocked}"
    if pub_or_death_year > MAX_PUBLIC_DOMAIN_PUB_YEAR:
        return (
            False,
            f"year_after_cutoff:{pub_or_death_year}"
            f">{MAX_PUBLIC_DOMAIN_PUB_YEAR}",
        )
    return True, "ok_pre_1925_pd"


def strip_gutenberg(raw: str) -> str:
    """Remove Project Gutenberg header and footer boilerplate."""
    s_pat = r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG.*?\*\*\*"
    e_pat = r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG.*?\*\*\*"
    s_m = re.search(s_pat, raw, re.I)
    e_m = re.search(e_pat, raw, re.I)
    start = s_m.end() if s_m else 0
    end = e_m.start() if e_m else len(raw)
    return re.sub(r"\r\n?", "\n", raw[start:end]).strip()


def harvest_author(
    body: str,
    key: str,
    region: str,
    label: str,
    max_fit_per_word: int = 8,
    max_eval_per_word: int = 6,
) -> dict[str, Any]:
    """Build deterministic 60/40 disjoint anchors and passage blocks."""
    cut = int(len(body) * 0.60)
    fit_txt, eval_txt = body[:cut], body[cut:]

    def _harvest(
        chunk: str,
        max_per_w: int,
        max_gen: int,
    ) -> tuple[list[dict[str, str]], list[str]]:
        flat = re.sub(r"\s+", " ", chunk).strip()
        sents = re.split(r"(?<=[.!?])\s+", flat)
        buckets: dict[str, list[dict[str, str]]] = {
            w: [] for w in ANCHOR_WORDS
        }
        gen: list[str] = []
        for sent in sents:
            if len(sent) < 60 or len(sent) > 360:
                continue
            alpha = sum(c.isalpha() for c in sent)
            if alpha < 40:
                continue
            if sum(c.isupper() for c in sent) / max(alpha, 1) > 0.28:
                continue
            low = sent.lower()
            picked = None
            for word in ANCHOR_WORDS:
                if len(buckets[word]) < max_per_w and re.search(
                    rf"\b{word}\b", low
                ):
                    picked = word
                    break
            if picked is not None:
                buckets[picked].append({"word": picked, "text": sent})
            elif len(gen) < max_gen:
                gen.append(sent)
        out: list[dict[str, str]] = []
        for word in ANCHOR_WORDS:
            out.extend(buckets[word])
        return out, gen

    fit_anc, fit_gen = _harvest(fit_txt, max_fit_per_word, 64)
    eval_anc, eval_gen = _harvest(eval_txt, max_eval_per_word, 40)

    def _pack_blocks(sents: list[str], n_blk: int) -> list[str]:
        blocks: list[str] = []
        buf: list[str] = []
        total_chars = 0
        for sent in sents:
            buf.append(sent)
            total_chars += len(sent) + 1
            if total_chars >= 440:
                blocks.append(" ".join(buf))
                buf = []
                total_chars = 0
                if len(blocks) >= n_blk:
                    break
        if buf and len(blocks) < n_blk:
            blocks.append(" ".join(buf))
        return blocks

    return {
        "key": key,
        "region": region,
        "label": label,
        "body_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
        "fit_anchors": fit_anc,
        "eval_anchors": eval_anc,
        "fit_blocks": _pack_blocks(fit_gen, 16),
        "eval_blocks": _pack_blocks(eval_gen, 12),
    }
