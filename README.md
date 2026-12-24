# Gutenberg's Slide Deck

## L0

In the pilot, all ten single-word samples stopped by depth four. At `N_fit=385`, 104 of 130 language and concept pairs reached depth five. Our fixed ceiling failed. We thank [Reid](https://github.com/conorreid/symposion) for a cross-language comparison and [Sapkovych](https://github.com/Nominy/platos-key-donors) for a corpus-only control. How much separation remains when a translator changes?


<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit first ([ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)):** Built on 27 strictly pre-1925 US Public Domain works from Project Gutenberg, Roy & Vetterli (2007) effective rank, low-rank adaptation (Hu et al. 2021), and frozen open-weight `Qwen3.5-4B`.

## Reading the corpus

Compare *joy* across authors, then hold out a passage. Each writer supplies a different number of observations. Report that count beside the number of splits.

1. **Harvest & Guard (`corpus.py`):** Check the supplied year and blocked names, then split fit and evaluation material 60/40. The check cannot establish rights or consent.
2. **Build Multiple Sparse Priors (`priors.py`):** Construct global, 8-region (`Africa`, `Americas`, `Asia-East`, `Europe`, `India`, `Islands`, `Middle-East`, `Russia`), and custom user-weighted sparse priors, and measure exact residual distances against a single flat mean.
3. **Trace the TLPQ Rank Knee & Preset Dials (`tlpq.py`):** Inspect measured rank-vs-size-vs-loss curves (`r=1, 2, 4`) and choose an operating preset dial (`POCKET_R1`, `BALANCED_KNEE_R2`, `HIGH_FIDELITY_R4`) or custom KB budget.
4. **Pack, Walk & Link (`slides.py`, `cli.py`):** Pack grouped symmetric INT4 Bullion residuals with SHA-256 verification, walk nearest neighbors or slide smoothly between any two historical voices, and emit a Monkey Graph linking back to [`Atlas3DSS/platos-toolkit`](https://github.com/Atlas3DSS/platos-toolkit) and sister repositories.

### Opt-In Integration Hooks

Every module, CLI subcommand, and sealed JSON evidence file in this repository runs offline and standalone with zero vendor lock-in:

- **Standalone local verification:** Run `python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v` and `sha256sum -c SHA256SUMS.txt`.
- **Optional local inference (`atlas-ingine`):** Users pairing compact INT4 `o_proj` Bullion slides with native C++/CUDA serving can inspect [`Atlas3DSS/atlas-ingine`](https://github.com/Atlas3DSS/atlas-ingine); optional and independent of this toolkit.
- **Optional multimodal & verification ecosystem (`omni` / Plato family):** Connects cleanly to [`Atlas3DSS/atlas-verified-ledger`](https://github.com/Atlas3DSS/atlas-verified-ledger), [`Atlas3DSS/atlas-decision-966`](https://github.com/Atlas3DSS/atlas-decision-966), [`Atlas3DSS/atlas-omni-wallet`](https://github.com/Atlas3DSS/atlas-omni-wallet), [`Atlas3DSS/quotient-manifold-bridges`](https://github.com/Atlas3DSS/quotient-manifold-bridges) (formal prose-stripped mathematical sub-thesis), [`Atlas3DSS/platos-toolkit`](https://github.com/Atlas3DSS/platos-toolkit), [`Atlas3DSS/gutenbergs-manifold`](https://github.com/Atlas3DSS/gutenbergs-manifold), [`Atlas3DSS/monkey-fleas`](https://github.com/Atlas3DSS/monkey-fleas), [`Atlas3DSS/atlas-microfiche-fleas`](https://github.com/Atlas3DSS/atlas-microfiche-fleas), [`Atlas3DSS/enclosure-bullshit-tunnel`](https://github.com/Atlas3DSS/enclosure-bullshit-tunnel), and [`Atlas3DSS/atlas-stack-bench`](https://github.com/Atlas3DSS/atlas-stack-bench).

## Live-Silicon Falsification Results (`PVFT-GUTENBERGS-SLIDE-DECK-27GLOBAL-01`)

Frozen pre-registration ([PREREG_GUTENBERGS_SLIDE_DECK_27GLOBAL_01.json](evidence/PREREG_GUTENBERGS_SLIDE_DECK_27GLOBAL_01.json), `prereg_sha256=dd2e74ac37cb`) executed on Tesla V100-PCIE-32GB (`Qwen3.5-4B` FP16, `551.8s`, receipt `att-998711ef`, full vault in [pvft_gutenbergs_slide_deck_27global_01_results.json](evidence/pvft_gutenbergs_slide_deck_27global_01_results.json)). Both surviving gates and honest partial/failed pre-registered gates are reported verbatim:

| Gate | Verdict | Measured Result (Frozen `Qwen3.5-4B`, 27 Pre-1925 Humans, 8 Regions) |
|---|---|---|
| **GSD2: 12x12 Cross-Continental INT4 Bullion Diagonal** | **PASS** | **`12/12` (`100%`) diagonal wins** at `92.03 KB` INT4 (`r=2`); mean own NLL gain `+0.01759` vs mean off-diagonal `-0.34629` (`0.364` nat diagonal moat); pairwise card cosine `mean=0.0412` (`[0.0203, 0.0743]`, near-orthogonal across continents) |
| **GSD3: Multi-Dimensional Fractionalized Subspace** | **PASS** | Across `234` author x word cells on 10 shared experiential words, **PC1 explains only `7.59%`** of variance (`top-8 sum = 33.76%`) and **Shannon effective rank = `93.05`** (far above 1-D scalar collapse) |
| **GSD1: 27-Way Single-Token Anchor Linear Probe** | **FLOP** *(honest calibration)* | 1-D scalar dict = `4.50%` (chance `3.70%`) vs `16D=18.37%`, **`64D=26.63%`** (`5.92x` over 1-D, `perm_p=0.002`), **`128D=31.13%`** (`6.92x`), 8-region `64D=42.79%`. Statistically strong `6x-7x` non-1D signal, honestly below strict `>=55%` pre-registered linear-probe cap (full `12/12` separation required `o_proj` Bullion slides) |
| **GSD4: Multi-Prior MSE Over Single Flat Global Mean** | **FLOP** *(honest partial)* | Mean held-out MSE dropped monotonically (`global=0.99208 -> 8 regional=0.98223 -> 27 local=0.97596`), with local slides beating global on `18/27` (`66.7%`) and regional on `16/27` (`59.3%`), below strict `>=22/27` (`81.5%`) pre-registered gate |

### Measured TLPQ Rank Knee (`4` Cross-Continental Anchors, Frozen `Qwen3.5-4B`)

| Preset Dial | Rank `r` | INT4 Card Size | Mean Fit Time | Mean Own NLL Gain | Efficiency (`gain / 10 KB`) |
|---|---|---|---|---|---|
| `POCKET_R1` | `1` | `66.02 KB` | `9.47 s` | `+0.03182` | `0.00482` |
| `BALANCED_KNEE_R2` | `2` | `92.03 KB` | `9.21 s` | `+0.04440` | `0.00482` |
| `HIGH_FIDELITY_R4` | `4` | `144.06 KB` | `9.25 s` | `+0.07249` | `0.00503` |

*Honest overfitting nogood:* Under unregularized 36-step `lr=2.5e-3` AdamW at `r=2`, `6/12` longer-form voices improved held-out NLL directly (Confucius `-0.2884` vs `+0.3318` off-diag, Gibran `-0.1697` vs `+0.2362`, Aquinas `-0.0254`, Queen Liliuokalani `-0.0213`, Augustine `-0.0194`, Rizal `-0.0156`), while `6/12` shorter-block voices slightly overshot base NLL (`+0.016` to `+0.111`) even while remaining the `#1` diagonal winner across all 12 continents. Per-author early stopping or lower learning rate is required for short corpora.

### Follow-Up Regularized Anti-Vulcan & `<= 4` Fuzz-Horizon Audit (`PVFT-FOUR-SPLIT-FUZZ-HORIZON-01`)

Frozen pre-registration ([PREREG_FOUR_SPLIT_FUZZ_HORIZON_01.json](evidence/PREREG_FOUR_SPLIT_FUZZ_HORIZON_01.json), `prereg_sha256=e21f71c2d87b`, Tesla V100-PCIE-32GB, `Qwen3.5-4B` FP16, `407.01s`, receipt `att-4dafad4d`, full vault in [pvft_four_split_fuzz_horizon_01_results.json](evidence/pvft_four_split_fuzz_horizon_01_results.json)):

- **`FS3` Per-Word Subspace Fractionalization Horizon (`PASS`):** Recursive deterministic PCA-bisection (`d = 0..6`) tested independently inside each of the 10 shared experiential word subspaces hit the 95th-percentile 200-permutation fuzz wall at **`d <= 4` on `10/10` (`100%`) words** (`median = 3.0`, `max = 4`: `joy=1, sorrow=2, fear=4, truth=3, time=3, pain=2, mind=3, light=3, love=3, nature=3`; `0/10` survived `d >= 5`, and `sorrow`/`time` degraded worse than `d=0` at `d=6`).
- **`FS4` Anti-Vulcan Regularized 12x12 Bullion Slides (`PASS`, Triple `12/12` Sweep):** Fixing the unregularized 36-step overfit with `20`-step `lr=1.0e-3`, `weight_decay=0.05` `r=2` INT4 slides (`92.03 KB`) achieved **`12/12` wins over frozen base** (`mean_own_nll_gain = +0.14962` nats), **`12/12` wins over the averaged flat slide** (`+0.14962` vs `+0.09093`), and **`12/12` diagonal wins** (`21.7x` stronger own-voice gain than `+0.00690` mean off-diagonal transfer).
- **`FS1`/`FS2` Pooled comparison (`FLOP` on pooled `<=4` cap):** Pooling all 10 words (`log2(10) = 3.32` bits of coarse word identity) shifted the pooled fuzz wall to `d=6` (`d=7` failed `ok=False`), consistent with the estimate `log2(M) + d_subspace`; human flat maps anchored at `d*` beat both `d=0` and `d=7` (`0.75254` vs `0.96240 / 0.75312`), while pooled NMI rose to `d=7` (`0.3282`).

### 100K x 13-Language Scale-Up (`PVFT-FOUR-SPLIT-100K-13LANG-01`)

Frozen pre-registration ([PREREG_FOUR_SPLIT_100K_13LANG_01.json](evidence/PREREG_FOUR_SPLIT_100K_13LANG_01.json), `prereg_sha256=4288d2f49bec`, RTX PRO 6000 Blackwell, `Qwen3.5-4B` BF16, `99,493` native-script Wikipedia `CC-BY-SA-4.0` contexts across 13 languages spanning 10 families & 8 scripts, `377.47s`, receipt `att-9086272b`, full vault in [pvft_four_split_100k_13lang_01_results.json](evidence/pvft_four_split_100k_13lang_01_results.json)):

- Only L3 passed. L1, L2 and L4 failed. A working estimate, `log2(N_fit / n_fuzz)` with roughly 12 to 15 samples per leaf, describes part of the variation. Try holding the word and language fixed and varying the number of passages.
  - `N_fit = 150` (`27`-book pilot): `log2(150/12) = 3.6` -> `10/10` single-word subspaces hit fuzz at `d <= 4` (`median = 3.0`).
  - `N_fit = 385` (`L1`, `130` `(lang x concept)` cells): `log2(385/12) = 5.0` -> sharp spike on `d=4..5` (`19` at `d=4`, **`104` at `d=5`**, `7` at `d=6`, `0` at `d=7`; `en` and `zh` knees `4.0`, 11 other languages `5.0`).
  - `N_fit = 3,850` (`L3` **PASS**, `13` languages across ten families): `12/13` languages (`en, ar, hi, ru, ja, ko, tr, sw, fi, vi, el, id`) hit identical `d_fuzz = 8` & `cell_med = 5.0` (`zh = 7 / 4.0`), with multi-dimensional Shannon effective rank `87.0` (`sw`) to `410.9` (`zh`, median `237.3`) across all 10 families & 8 scripts.
  - `N_fit = 49,731` (`L4`, `99,493` pooled): Peak marginal gain (`+0.04040`) with a small generalization gap (`-0.00006`) occurs right at `d = 4` (`16` leaves); starting at `d = 5`, the `2^d / N` overfit gap turns positive (`+0.00113`) and grows up to `+0.03555` (`~1:1` overfit-to-gain) at `d = 10`.

### Six models across three labs, 36/36 Multi-Arch Anti-Vulcan, & `2.125 KB` Local-Tangent Cross-Family Teleport

Four follow-up pre-registered studies (bundled in [`evidence/`](evidence/) and formalized mathematically in [`Atlas3DSS/quotient-manifold-bridges`](https://github.com/Atlas3DSS/quotient-manifold-bridges)):

1. **6-Model / 5-Architecture / 3-Lab 13-Language Comparison (`PVFT-MULTISCALE-13LANG-FUZZ-UNIVERSALITY-01`, `att-d13c0520`, [prereg](evidence/PREREG_MULTISCALE_13LANG_FUZZ_UNIVERSALITY_01.json), [vault](evidence/pvft_multiscale_13lang_fuzz_universality_01_results.json)):** On exact SHA-256-pinned `51,962` Wikipedia sentences across 13 languages (10 families, 8 scripts), **all `6/6` models** (`Qwen3.5-0.8B`, `Llama-3-3B`, `Qwen3.5-4B`, `Qwen2.5-7B`, `Gemma-4-E4B`, `Qwen3-8B`) passed single-cell scaling (`U1`) and 13-language invariance (`U2`), peaked in global marginal gain at **exact `d = 4`**, and gave fitted leaf counts of `12.5` or `25.0`. U3 failed on Qwen3.5-0.8B and Gemma-4-E4B.
2. **Multi-Arch Anti-Vulcan Replication (`PVFT-ANTIVULCAN-MULTIARCH-01`, `att-7faaebf2`, [prereg](evidence/PREREG_ANTIVULCAN_MULTIARCH_01.json), [vault](evidence/pvft_antivulcan_multiarch_01_results.json)):** Within the active `<= 4B` scope, replicated `FS3` (`10/10 <= 4`, `median = 3.0`) and `FS4` (`12/12` base, `12/12` vs averaged flat slide, `12/12` diagonal) on Meta `Llama-3-3B` (`96.03 KB` INT4: `+0.06856` own vs `+0.03699` avg vs `+0.02155` off), combining with `Qwen3.5-4B` for `20/20` single-word horizons `<= 4` (`med = 3.0`) and `24/24` active `<= 4B` diagonal wins. *(Archived pre-`<=4B`-cap historical entry, preserved read-only without deletion and carrying no active deployment or `Toggle-OFF = 0.0` claim: `Qwen2.5-7B` `7.6B`, `112.03 KB` INT4 `+0.07909` own vs `+0.04857` avg vs `+0.03816` off; see [EVIDENCE_PROVENANCE_ADDENDUM.json](EVIDENCE_PROVENANCE_ADDENDUM.json).)*
3. **Honest Global Cross-Family Collar Falsification (`PVFT-CROSS-FAMILY-COLLAR-MOLT-BOLT-01`, `att-cd293667`, `0/4` `FLOP`, [prereg](evidence/PREREG_CROSS_FAMILY_COLLAR_MOLT_BOLT_01.json), [vault](evidence/pvft_cross_family_collar_molt_bolt_01_results.json)):** Qwen3.5-4B to Llama-3-3B mean Wikipedia cosine was `0.43764`. For the INT4 author task, `r=128` (`357 KB`) dropped to `66.7%`, `r=512` (`1.41 MB`) reached `83.3%`, and blind `15%`-norm residual injection before `Llama-3-3B` `lm_head` beat frozen base `0/12`.
4. **`2.125 KB` Local-Tangent `O(k)` Procrustes Cross-Family Teleport (`PVFT-LOCAL-TANGENT-BULLION-TELEPORT-01`, `att-6ff712f3`, `2/3 PASS`, [prereg](evidence/PREREG_LOCAL_TANGENT_BULLION_TELEPORT_01.json), [vault](evidence/pvft_local_tangent_bullion_teleport_01_results.json)):** Calibrated strictly on 15 disjoint authors and evaluated zero-shot on 12 unseen global authors across all 12 directed pairs among `Qwen3.5-0.8B <-> Llama-3-3B <-> Qwen3.5-4B <-> Qwen2.5-7B`: `k=32` (`0.562 KB` INT4 core) hit `93.06%`; **`k=64` (`2.125 KB` INT4 core) hit `97.92%` (`141/144`, `12/12` both ways `q4<->l3`, `max_int4_drop = 0`)**. The core size omits both bases. LT3 failed at `k=16` with two lost wins. The [separate GH3 study](https://github.com/Atlas3DSS/local-tangent-procrustes-hub) reached only `65.28%` after changing the words.

## Engineering Specification & Reproducibility

### Target System & Hardware

- **Offline library, CLI, and test suite:** POSIX, Linux, or macOS with Python `3.10+` (verified on Python `3.12`), CPU-only, zero GPU, zero network access, zero third-party packages ([pyproject.toml](pyproject.toml), [requirements.txt](requirements.txt)).
- **Optional live-silicon GPU refit:** Any CUDA GPU with `>= 16 GiB` VRAM, PyTorch `>= 2.4`, Transformers `>= 4.46`, and frozen `<= 4B` open weights (e.g., `Qwen/Qwen3.5-4B` loaded from `$MODEL_DIR/Qwen3.5-4B` or Hugging Face Hub; tested on Tesla V100-PCIE-32GB FP16 with `torch.backends.cudnn.enabled = False` on `cc < 8` to avoid SM70 FP16 depthwise `F.conv1d` engine errors).

### Sealed Vault Provenance & Active Intervention Policy

- **Immutable `0444` sealed vaults:** Every JSON file under [`evidence/`](evidence/) is stored read-only (`0444`) and left byte-identical so all `prereg_sha256` pins and `SHA256SUMS.txt` hashes remain verifiable. Three frozen historical pre-registrations contain original machine mount/hostname labels from capture time (`PREREG_FOUR_SPLIT_100K_13LANG_01.json:5`, `PREREG_GUTENBERGS_SLIDE_DECK_27GLOBAL_01.json:12`, `PREREG_MULTISCALE_13LANG_FUZZ_UNIVERSALITY_01.json:6`), and `PREREG_LOCAL_TANGENT_BULLION_TELEPORT_01.json:6` contains the informal word `"breakthrough"`; canonical portable identifiers (`Qwen/Qwen3.5-4B`, `$MODEL_DIR`, `Tesla V100-PCIE-32GB`) and neutral factual phrasing are recorded in [EVIDENCE_PROVENANCE_ADDENDUM.json](EVIDENCE_PROVENANCE_ADDENDUM.json) without altering immutable bytes.
- **Strict `<= 4B` & `Toggle-OFF = 0.0` policy guard:** Active `o_proj` INT4 Bullion slide interventions are strictly limited to `<= 4B` models with verified `Toggle-OFF = 0.0` reversibility, enforced fail-closed by `enforce_active_intervention_policy()` in [gutenbergs_slide_deck/slides.py](gutenbergs_slide_deck/slides.py). The `7.6B` `qwen25_7b` arm inside the frozen `PREREG_ANTIVULCAN_MULTIARCH_01.json` and `pvft_antivulcan_multiarch_01_results.json` vaults is quarantined as an archived pre-`<=4B`-cap historical measurement with no active deployment or `Toggle-OFF = 0.0` claim.

### Data Provenance & Known Limitations

- [corpus.py](gutenbergs_slide_deck/corpus.py) lists 27 works. `verify_public_domain_entry` checks the label against a blocklist and a supplied publication or death year against the cutoff. The full books are external.
- Non-English classics in the 27-book literary catalog are read through pre-1925 public-domain English translations (e.g., Legge 1891/1893, Max Muller 1879), so those 27-book coordinates reflect both source tradition and translator register. Native-script editions for the 27-book literary catalog remain future work (while the follow-up `100K` and `6`-model universality studies above already evaluate native-script `CC-BY-SA-4.0` Wikipedia sentences across 13 languages, 10 families, and 8 scripts).
- Single-token linear probing (`GSD1`) captures a `6x-7x` multi-dimensional signal over 1-D scalars (`p=0.002`) but does not linearly separate 27 authors above 55%; sequence-level `o_proj` Bullion slides (`GSD2`) provide the full `12/12` separation.

### Step-by-Step How to Install & Reproduce

1. Clone the repository and verify sealed checksums (`29` hashed files; `30` tracked total):

   ```bash
   git clone https://github.com/Atlas3DSS/gutenbergs-slide-deck.git
   cd gutenbergs-slide-deck
   sha256sum --strict -c SHA256SUMS.txt
   ```

2. Run the complete `10`-test offline unit test suite (zero third-party dependencies):

   ```bash
   python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
   ```

3. Use each atomic CLI tool offline against the sealed 27-voice coordinates and TLPQ knee:

   ```bash
   python3 -B -m gutenbergs_slide_deck.cli audit-pd
   python3 -B -m gutenbergs_slide_deck.cli priors
   python3 -B -m gutenbergs_slide_deck.cli knee --mode efficiency_knee
   python3 -B -m gutenbergs_slide_deck.cli walk --author africa_augustine --top-k 5
   python3 -B -m gutenbergs_slide_deck.cli walk --author africa_augustine --to asia_confucius --alpha 0.5
   python3 -B -m gutenbergs_slide_deck.cli graph --top-k 3
   ```

## Technical Reference

- [gutenbergs_slide_deck/corpus.py](gutenbergs_slide_deck/corpus.py): Pre-1925 Public Domain catalog, estate blocklist, Gutenberg stripper, deterministic 60/40 harvester.
- [gutenbergs_slide_deck/priors.py](gutenbergs_slide_deck/priors.py): Multi-prior sparse atlas (`global` + 8 regional priors + user blends), leave-one-out MSE audit, Shannon effective rank.
- [gutenbergs_slide_deck/tlpq.py](gutenbergs_slide_deck/tlpq.py): TLPQ rank-knee analyzer and budget-aware preset dial selector (`compact`, `efficiency_knee`, `max_fidelity`).
- [gutenbergs_slide_deck/slides.py](gutenbergs_slide_deck/slides.py): Grouped symmetric INT4 Bullion packer/unpacker with SHA-256 tamper guard, slide walker, geodesic interpolator, and Monkey Graph builder.
- [gutenbergs_slide_deck/cli.py](gutenbergs_slide_deck/cli.py): Offline CLI entry point (`audit-pd`, `priors`, `knee`, `walk`, `graph`).
- [evidence/](evidence/): `7` frozen pre-registrations (`PREREG_*.json`), `7` live-silicon result vaults (`pvft_*_results.json`), and [`global27_sparse_prior_coords_32d.json`](evidence/global27_sparse_prior_coords_32d.json) (`15` read-only `0444` JSON files total, `7/7` `prereg_sha256` pins verified; provenance and historical `>4B` quarantine documented in [EVIDENCE_PROVENANCE_ADDENDUM.json](EVIDENCE_PROVENANCE_ADDENDUM.json)).

## What We Cannot Say

GSD1 missed its `55%` threshold. GSD4 missed `22/27` wins. GSD2 and GSD3 cannot separate translator style from source language. The archived `7.6B` `qwen25_7b` entry in `pvft_antivulcan_multiarch_01_results.json` exceeds the active `<= 4B` intervention cap and carries no active `Toggle-OFF = 0.0` deployment claim.

- `certifies_zero_unknowns: false`
