# Methodology

This repository audits a machine-generated research log (the "source log", a
51-page Gemini dialogue titled *"Illusioni e Limiti Quantistici"*, December
2026). The log reports 22 "waves" of attempts to find a classical shortcut to
Shor's algorithm on `secp256k1`, with ~99 claimed tests. Our job is not to
extend the hunt but to **separate the exact algebraic content from the
narrative**, prove what is provable, reproduce what is reproducible, and
record precisely what is wrong, under-specified, or overstated.

## What we do with each claim

Every claim in the log falls into exactly one of these treatment classes.
The classification for each wave is in `docs/claims-status.md`; the raw
inventory (with all numbers as stated by the log) is in
`docs/claims-inventory.md`.

| Tier | Treatment | Evidence required |
|------|-----------|-------------------|
| **T1 - Formalized** | Exact algebraic identities restated precisely and proved in Lean 4 (`lean/`) | `lake build` passes, no `sorry` |
| **T2 - Reproduced** | Symbolic or exact numeric verification of the claim as stated (after resolving extraction garbling), on twin curves and/or real `secp256k1` | `pytest` test; numbers match the log |
| **T3 - Reproduced with corrections** | The claim holds in a corrected form; the discrepancy is documented (off-by-factor, normalization, sign convention, missing factor) | test pinning both the corrected identity and the discrepancy |
| **T4 - Refuted** | The claim as stated is false under its natural reading; the smallest counterexample is recorded | failing-direction test or explicit counterexample |
| **T5 - Not reproduced** | The claim cannot be checked because the text does not pin down its definitions (garbled formulas, under-specified algorithms) | natural readings implemented and reported as failing or inapplicable |

## Garbled-formula policy

The source is a PDF whose mathematical typesetting does not survive text
extraction (superscripts flattened, radicals dropped, fractions split across
lines, table columns interleaved). `docs/claims-inventory.md` records every
garbled snippet verbatim. When we verify a claim we first reconstruct a
faithful clean statement; the reconstruction is always written down next to
the claim (in code docstrings and in the paper), and when a reconstruction is
ambiguous, all natural readings are tested and all outcomes are reported.

We never silently "fix" a claim. A claim that holds only after a correction is
marked T3 with the exact discrepancy; a claim that fails all natural readings
is T4/T5.

## Determinism and seeds

* All random sampling uses explicit seeds (`random.Random(SEED)` /
  `numpy.random.default_rng(SEED)`), recorded in code.
* All field arithmetic is exact (Python big integers; no floating point in
  any identity that must hold exactly). Floating point is used only for
  statistics and FFT energies, with tolerances stated in the tests.
* The twin curves used throughout: `y² = x³ + 7` over `F_p` for
  `p ∈ {43, 97, 349, 907, 12409}` (group orders `n = 31, 79, 313, 967,
  12613`, all prime), the anomalous twin `p = n = 547`, the Mersenne twin
  `y² = x³ + 11` over `F_109` (`n = 127`), and real `secp256k1`
  (`p = 2²⁵⁶ − 2³² − 977`, `n` the standard prime order).
* Tests must pass twice in a row with byte-identical output.

## Environment

* Python ≥ 3.11 (tested on 3.11-3.14) with `sympy`, `numpy`, `pytest`
  (see `python/requirements.txt`).
* Lean 4 (`leanprover/lean4:v4.37.0-rc2`, pinned in `lean/lean-toolchain`)
  with mathlib (pinned in `lean/lake-manifest.json`).
* No other system dependencies; CI runs both suites on GitHub Actions.

## Provenance and honesty about tooling

The source log itself is AI-generated; it also claims extensive machine-checked
verification of its own. This audit was likewise produced with AI assistance
(assistant-written code, independent worker agents reproducing claims from
scratch, and a separate reviewer agent for adversarial checks) — but every
*result* in this repository is a deterministic artifact: a Lean proof checked
by the kernel, a sympy identity, or a seeded test you can run yourself. Judge
the artifacts, not the tooling.
