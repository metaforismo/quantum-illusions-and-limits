# Adversarial review — round 2 (GLM)

Reviewer: independent senior reviewer (adversarial pass, round 2).
Scope: (A) verification that every round-1 finding F1–F12 actually landed;
(B) adversarial audit of everything added or changed since round 1 —
`wave21.py`/`test_wave21.py`, `real_curve.py`/`test_real_curve.py`,
`test_spectral_bound.py`, `test_ec.py`, `moments.py` (updated),
`CosetProjection.lean` (final), `Moments.lean` (`momentMinus1_rescale`),
`reciprocity.py`/`test_reciprocity.py` (landed **during** this review),
`paper/quantum-illusions-and-limits.md`, `docs/claims-status.md`, `README.md`.
Date: 2026-12-10. Repo state at end of review: commit `d613947`, clean tree.
Reviewed state: `d613947` + everything that landed mid-review (see note below).

**Moving-target note.** The review handoff said the tree was final, but a
concurrent worker kept committing: `qil/reciprocity.py` +
`tests/test_reciprocity.py` (02:39–02:40, 3 new tests), commit `27d6a57`
(status-audit + reciprocity tests), `ac97cb3` (test count 131 → 134),
`d613947` (Radon-W mechanism sharpening, 02:56). The suite therefore grew
from **131 passed + 1 xfailed** (my first run, 02:38) to **134 passed +
1 strict-xfailed** (135 collected) by the end. All numbers below refer to the
final state; the churn itself produced findings B1 and B4.

---

## Part A — did the round-1 fixes land?

| # | Round-1 finding | Status | Evidence |
|---|-----------------|--------|----------|
| F1 | `CosetProjection.lean` does not build; not importable; T1 claims false | **LANDED** | `cd lean && lake build` → "Build completed successfully", exit 0. Root `QuantumIllusions.lean` imports `CosetProjection`. `grep -rn sorry lean/QuantumIllusions/` → empty. `lake env lean` with `#print axioms` on `cosetSum_rescale`, `centroid_shift`, `sum_ite_shift`, `moment_rescale`, `momentMinus1_rescale`, `cosetSum` → all `[propext, Classical.choice, Quot.sound]` — kernel-verified, no `sorryAx`. |
| F2 | False "fixed coset value" claim in two docstrings | **LANDED** | `grep -rn "fixed coset value"` hits only the refuted-claims register (claims-status.md:151, T4 row), the round-1 log, and this file. `CosetProjection.lean:32-40` now states the opposite and cites the round-1 counterexample (`{45,127,186,268}`); `moments.py:216-221` (docstring) likewise. |
| F3 | Centroid-shift mechanism mischaracterized (translation ≠ dilation) | **LANDED** (with residual NIT, see B5) | `moments.py:5-8` now distinguishes "dilation k → k·d" from "translation k → k − d"; `centroid_shift` docstring (`:161`) names the translation mechanism and cites the brute-force evidence; the superfluous-asymmetry point is recorded (`:165-167`). Residual: the two *Lean* docstrings retain the old conflation (B5). |
| F4 | Silent out-of-range `F`; backwards `≠ 0` guard | **LANDED** | `moments.py:169` reduces at entry (`Fset = {k % n for k in F}`); the `and (k+d)%n != 0` guard is gone (`:175`); the assert is now `m > 0 and m % n != 0` (`:171`). The `k = 0` exclusion from the loop is harmless (that term contributes 0). Exhaustive test present (`test_centroid_shift_exhaustive_small`, all nonempty `F ⊆ Z/n`, all `d`, n = 7, 11) and passing. |
| F5 | Vacuous strict-flag path; unpinned d = 73; misleading key names | **LANDED** | `moments.py:241` asserts candidates non-empty; `:237-240` pins `d = 73` for `n = 313`; keys renamed to `outside_H_mismatch_exists` / `outside_H_mismatch_strict` (`:245-246`), matching the name now cited in `CosetProjection.lean:40`. Runtime check: `ord(73) mod 313 = 104`, so 73 ∉ H for every tested m ∈ {4,…,26} and the pin genuinely fires (candidate lists length 26). |
| F6 | Dead tautological assert in tests | **LANDED** | `grep -rn "or True" python/tests/` → empty. |
| F7 | Self-description (T1 counts) outpaces buildable artifact | **LANDED** | Build is green (F1), so "chord/Kummer; sieve certificate; moment law (+M₋₁ corollary); coset law; centroid shift" (claims-status.md:148) is now true; README:70-73 is true; `momentMinus1_rescale` exists as a theorem. New staleness introduced by the mid-review churn: paper §8 line 530 still says "131 tests" (B1). |
| F8 | ChordLaw docstring weaker than the proved statement | **LANDED** | `ChordLaw.lean:44-49` now: "pure polynomial identity, valid over every commutative ring (all characteristics …)", char ≠ 2,3 confined to the *curve-level* reading, exactly as round 1 requested. |
| F9 | Homomorphism vs isomorphism wording | **LANDED** | `moments.py:19-20`: "an *isomorphism onto* (Z/n, +) exactly when M₋₁(φ; G) != 0". Consistent with the new `momentMinus1_rescale` docstring (Moments.lean:71-77). |
| F10 | Stray `Probe.lean` | **LANDED** | Absent from `lean/QuantumIllusions/` (only the four imported modules). |
| F11 | (advisory) Lean/Python convention mismatch undocumented | **LANDED** | `moments.py:30-33` records the ZMod-vs-[1,n) convention pair, exactly as suggested. |
| F12 | No non-vacuity assert for discordant pairs | **LANDED** | `test_radon.py:104-106`: `assert discordant > 0` per (n, m) inside the positive-direction test, with the F12 provenance comment. |

**Part A verdict: all twelve landed.** F1 is the one that mattered and it is
fully resolved (green build, clean imports, standard axioms only).

---

## Part B — adversarial review of the new/changed content

### What I actually ran (verification log)

1. `lake build` (exit 0) and `#print axioms` on all seven public declarations
   of `CosetProjection.lean`/`Moments.lean` — see F1 row.
2. Full pytest suite twice: **131 passed + 1 xfailed** at 02:38;
   **134 passed + 1 xfailed** (135 collected) after `test_reciprocity.py`
   landed. The xfail is `@pytest.mark.xfail(strict=True)`
   (`test_kummer.py:114-120`) and genuinely fails as designed. Collected per
   file: curve_structure 34, wave21 22, radon 19, kummer 18, moments 15,
   dynamics 12, ec 6, real_curve 4, reciprocity 3, spectral_bound 2.
3. **Independent WHT check:** hand-computed XOR autocorrelation of a 2×2
   array vs `signed_xor_autocorrelation` — all 4 masks exact
   (library = hand dict-sum to 1e-12; the mask flip gives −1, i.e.
   perfect anticorrelation, as it must for a split grid).
4. **Independent `_subst` semantics:** dict-based `v(T^s)` (coefficient of
   `T^{i·s}` is `v[i]`) vs `wave21._subst` — identical on a hand example
   matching the docstring's semantics.
5. **Fully independent Radon re-derivation** (own double-and-add scalar mult,
   own dict-based cyclotomic arithmetic, no `qil` code in the path): on
   (97, 79), d = 29 the zeros of `W_k` are exactly **{29, 50}** under the
   `s = k·d⁻¹` exponent and exactly **{30, 49} = {±d⁻¹}** (`d⁻¹ = 30`) under
   the literal `s = k·d` — matching both `test_wave21.py` tests and the
   paper's C11. nnz histogram over the other 76 slopes: min **72**,
   68 × 78 + 8 × 72 — matches `test_radon_nnz_stats`.
6. **s = ±1 universality, exact numbers:** with 3 random coefficient-vector
   pairs (seeded 4242), s = +1 gives identically zero W (3/3 — commutativity
   tautology, universal); s = −1 gives **78/79 nonzero coefficients per
   control (3/3 fail)** on (97,79) and **30/31 (3/3 fail)** on (43,31);
   the actual curve vectors give **0 nonzero coefficients** at s = −1 on
   both twins. The new *palindromic* reading (commit `d613947`) also
   verifies: 3 random palindromic (A, A2) pairs → 0 nonzeros at s = −1
   (3/3), while the same vectors at s = 17 have 77/79 nonzeros. I further
   confirm the mechanism: `A[i] = A[−i]` (from `x(−P) = x(P)`) makes
   `subst(·, −1) = ·`, so the s = −1 case collapses to the s = +1
   commutativity case. The paper's sharpened claim is **true**, but it is
   not pinned as a seeded test (B2).
7. **Kitaev ranks, independently rebuilt** (own matrix construction, numpy
   `matrix_rank`): `[1,2,4,8,16,32,64,127]` for n = 127; `rank = min(2^k, n)`
   holds for every k, both structurally (each column j has its single pivot
   row `a(j) = −jd mod n`) and numerically. χ₂-amplitude convention
   (support × legendre bit) gives `[0,1,1,3,6,16,27,54]` — different, exactly
   as `test_kitaev_chi_amplitude_can_lower_rank` pins; the log's numbers
   hold only in the support convention. Caveat real and documented.
8. **real secp256k1:** `omega512_crt_check` re-run on a fresh seed
   (987654321): geometric = scalar 5/5, role exchange 3/3. Falsification
   probes: replacing the mod-p component β by λ (wrong ring) → geometric
   check fails 5/5 (the test would catch a wrong sign/ring); using scalar
   β+1 in the role exchange → fails 3/3; `coset_law_real(m=150)` raises
   `ValueError: m must divide n-1` (non-divisor rejected, not silently
   accepted); 2G x-coordinate cross-checked against the BIP340 spec value.
   `cheon_profile`: 115.95 / 114.72 exact; `2⁶·3·149·631 = 18,051,648`
   divides `n−1`, `2·13·83·45751` divides `n+1` (independent checks).
9. **Spectral bound:** Parseval identity re-derived and confirmed on
   independent small computations (n = 11, 3 random ±1 oracles:
   Σ|A|² = (Σ s²)²/n to 1e-9; general proof: Σ_q Σ_p |A|² = (1/n)(Σ s²)²
   by row-Parseval + shift-relabel). Bound values with the shipped 0/1
   convention: `n·max|A|/√p` = **1.4614, 1.3725, 3.0281, 3.0460** — the
   paper's {1.46, 1.37, 3.03, 3.05} is exact; tests assert 0.5 < r < 4,
   i.e. genuinely non-vacuous (true values 1.37–3.05). χ₂ mass is exactly
   n−1 (single zero at k = 0), so `(n−1)²/n` is the right Parseval value
   — the test's correction of the log's `n` is right.
10. **Paper-vs-code spot checks** — ten rows below, all verified by rerun
    or independent computation.
11. Reciprocity battery (the mid-review addition): `M₃(y) = 30 ≡ −1 (mod 31)`
    and `78 ≡ −1 (mod 79)` — claims-status W17.1's "M₃(y) = −1" is exact;
    M₁ = M₂ = 0. Legendre/cubic-residue and immersion-degree logic
    (`v₂(ord_n(p)) = 5` via the (n−1)/2, (n−1)/4 pair) hand-checked —
    correct logic, deterministic tests.
12. Schmidt/entropy study independently rerun: ranks {31: 4, 127: 8,
    967: 31, 12613: 99}; midpoint entropies 4.2233/4.2427 (n=967) and
    6.0760/6.0756 (n=12613) — exactly the paper's numbers; χ₂ linear fit
    `0.5336·log₂ n − 1.1443`, R² = 0.999100 — **exactly** the paper's
    numbers. (My first attempt used the wrong curve for n = 127 — the
    Schmidt twin is `(p, n) = (127, 127)`, `b = 7`, see B6 — and produced
    garbage; with the correct curve everything reproduces to the digit.)
13. Gowers/M₂ bridge: three independent computations agree to 2.8e-17 /
    6.9e-18 (n = 31/79, both oracles; max observed spread 4.16e-17 — the
    paper's "≤ 5×10⁻¹⁷" is honest); Q(χ₂, n = 31) = 0.07939180592536609 —
    the paper's "0.079391805925…" is exact.
14. Sieve survivor table (paper §3.2): every one of the 8 "observed" rows
    reproduces exactly under the suite's canonical seed `2024 + M`
    (14, 205, 23, 1, 512, 29, 1, 1) and the predicted column is the
    formula `1 + (n−1)e^{−M²/4n}` evaluated to the printed digit.

### Findings

**B1 [MINOR] — stale test count in the reproducibility appendix.**
Where: `paper/quantum-illusions-and-limits.md:530` ("`make test` (≈10 s,
131 tests + 1 expected-xfail…)"). Evidence: the suite now collects 135
(134 passed + 1 strict xfail) after `test_reciprocity.py` landed; the
concurrent count-sync commit (`ac97cb3`) fixed README:32, the abstract
(line 22) and §1.2 (line 70) to "134" but missed §8 line 530. While there:
§3.3 says "`python/qil/moments.py`, 14 tests" but `test_moments.py`
collects 15 (the exhaustive centroid test added for F3/F4 is the 15th).
Fix: line 530 → "134 tests + 1 expected-xfail"; §3.3 → 15 (or recount all
per-module numbers in one pass, e.g. by a tiny docs-from-pytest script, so
this never drifts again).

**B2 [MINOR] — control experiments asserted in the paper (and status table)
are not pinned as tests.**
Where: `paper/quantum-illusions-and-limits.md:413-427` ("verified both on
curve data and on independent random palindromic vectors (3/3 each, both
twins), and absent for generic non-palindromic vectors (3/3 controls)");
`docs/claims-status.md` W16.3 row (same claim). Evidence: grepping the test
suite for any random/palindromic control of the Radon-W construction finds
none; `test_radon_vanishment_is_trivial_substitution` pins only the
curve-side iff on (97,79). I verified the claim **true** independently
(s = +1: 3/3 random pairs vanish; s = −1: random pairs have 78/79 resp.
30/31 nonzero coefficients on the two twins; palindromic pairs vanish
3/3; curve vectors vanish, 0 nonzeros) — so this is a contract gap, not a
mathematical error: §2.3's defense is "every result … a seeded test the
reader can rerun", and these two sentences are currently re-runnable only
from the worker's (gone) scratch script. Fix: a small seeded test in
`test_wave21.py` — for seeds 20261209, 1, 2: (i) random (A, A2) vanish at
s = 1; (ii) random (A, A2) non-vanish at s = −1; (iii) palindromic (A, A2)
vanish at s = −1; on both (97,79) and (43,31).

**B3 [NIT] — wave21.py noise-floor docstring slip.**
Where: `python/qil/wave21.py:18-20` — "noise floor is 1/√N (= 1/127 for
the 14-qubit register N = 2^14)". 1/√(2^14) = **1/128**, not 1/127; 1/127
would be the floor of the 127² *active* (unpadded) cells, which is a
different (also defensible) convention — but as written the parenthetical
is a numeric error. The test is correct
(`test_n127_noise_floor:139-140`, σ = 1/√(2^14) = 1/128) and the paper's
"1/√N ≈ 0.0079" is correct. Fix the parenthetical to "= 1/128 (or 1/127
for the n² = 127² active cells)".

**B4 [NIT] — typo `Tᵀ¹` for `T⁻¹` in the newest commit.**
Where: `paper/quantum-illusions-and-limits.md:422` ("and `Tᵀ¹` acts as the
identity on palindromic vectors"). The claim is correct (substitution
`T ↦ T⁻¹` fixes palindromic vectors); the glyph is wrong (T-transpose-1
should be T⁻¹). Introduced by commit `d613947` (02:56), i.e. it landed
*after* the round-1 pass without a fresh doc read. Fix the character.

**B5 [NIT] — residual round-1-F3 conflation in the two Lean docstrings.**
Where: `lean/QuantumIllusions/Moments.lean:18-20` ("…and the centroid-shift
identity is the *same statement* written with indicator functions") and
`lean/QuantumIllusions/CosetProjection.lean:50` ("The same computation
written with indicator functions…"). Round 1 established (and `moments.py`
now correctly records) that the centroid shift is index *translation*
while the moment/coset laws are index *dilation* — same genre, different
involution, so "same statement/computation" remains the conflation F3
flagged. The `CosetProjection.lean` centroid section itself is careful
("the reindexing identity behind it is unconditional", correct Lean
statement with the log's hypotheses carried), so this is prose-only.
Fix: one sentence in each docstring ("same genre — a reindexing bijection —
but the involution is translation k ↦ k−d, not dilation").

**B6 [NIT] — the n = 127 Schmidt twin is unreconstructible from the paper.**
Where: `paper/quantum-illusions-and-limits.md` §3.7 table (n = 127 row,
"5 qubits… rank 8") vs §2.4's twin table, which lists
p ∈ {43, 97, 349, 907, 547, 12409, secp256k1} and does **not** contain the
actual curve used, `(p, n, b) = (127, 127, 7)` (`dynamics.py:72-78`,
`SCHMIDT_TWINS`). It is also *not* the (109, 127, b = 11) curve that
§3.8 uses for the same "n = 127" — two different curves both appear under
the label "n = 127". Evidence: rerunning the rank-8 row with the §3.8
curve gives rank 0 (I did, by mistake, which is the point). Fix: add
127 | 127 (self-twin, b = 7) to the §2.4 table or annotate the §3.7 table
with p = b = 127, and add a footnote distinguishing it from the
(109, 11) Mersenne twin of §3.8.

**B7 [NIT] — runtime claims disagree about the same test.**
Where: `paper/…md:256` ("verified, ~2.8 s") vs
`python/tests/test_real_curve.py:3` and `python/qil/real_curve.py:16-17`
("~6 s; 300 scalar multiplications"). Machine-dependent, but the two
numbers describe the same check with a 2× spread. Pick one (and note it is
machine-dependent).

### Positive notes (what I could not falsify, and tried)

- The falsification probes all behave: wrong-ring Ω component → 0/5;
  wrong scalar in the role exchange → 0/3; m ∤ n−1 → ValueError; the
  strict-xfail is genuinely failing-at-the-garbled-claim; the `outside_H`
  strict check now includes d = 73 and passes with it. The suite is
  *falsifiable*, which is the whole point of the repo.
- Genuinely independent re-implementations (cyclotomic arithmetic, scalar
  multiplication, XOR autocorrelation, rank matrices, window collision
  counts) reproduced every shipped number I attacked, including the
  four-digit NAF constants, both zero sets, the nnz histogram, C(9) = 20,
  C(10) = 48, C(79) = 486,798 = 78·79², the survivor table, and the
  entropy fit to four decimal places on slope, intercept, and R².
- The W16.3 mechanism sharpening that landed mid-review (`d613947`) is
  mathematically correct — I confirmed the palindromic argument, the
  3/3 palindromic controls, and the curve case on both twins — and it is
  an improvement on the round-1 phrasing ("curve-specific") that I would
  otherwise have dinged it for.

---

## Paper-vs-code spot-check table

| # | Paper statement | Location | Code/test evidence | Match |
|---|----------------|----------|--------------------|-------|
| 1 | n=127 NAF peaks 0.3374 / 0.3335 / 0.3276 / 0.2681 (log's 0.3378/0.3341/0.3279/0.2673 to ≤8e-4) | §3.8 | brute-force XOR correlation: R(32,5) = 0.33740234375; tests pin all four + |Δ| ≤ 1e-3 | ✓ |
| 2 | Kitaev ranks [1,2,4,8,16,32,64,127] = min(2^k, n); χ₂-convention differs | §3.8 | independent matrix: unit [1..127], χ [0,1,1,3,6,16,27,54]; test pins both | ✓ |
| 3 | C(9) = 20; C(79) = 486,798 (not 600) | §3.2/C5 | independent window counts: 20, 48, 486,798 = 78·79²; test_radon.py:249-251 | ✓ |
| 4 | Stickelberger split 6204/6203 | §3.6 | test_curve_structure.py:128-131 (aggregate 37,224/6/37,218; /6) | ✓ |
| 5 | Cheon 115.95 / 114.72 bits | §3.3 | cheon_profile + independent recompute; divisibility checks pass | ✓ |
| 6 | min nonzero nnz = 72 (not 78); histogram 68×78, 8×72, 2×0 | §3.8/C11 | independent cyclotomic arithmetic: min 72, 68/8 | ✓ |
| 7 | 2⁶·3·149·631 ≈ 1.8×10⁷ divides n−1; cofactor ≈ 2²³² bits | §3.3 | 18,051,648 ✓ divides n−1; (n−1)/rm has 231.9 bits; test asserts ≥ 200 | ✓ |
| 8 | "131 seeded tests" | abstract/§1.2/§8 | suite is now 134 passed + 1 strict xfail (135 collected); README/abstract/§1.2 fixed mid-review, §8 line 530 still stale | ✗ (B1) |
| 9 | QRT invariant constant exactly 6x(G)² (twins + secp window) | §3.4 | test_dynamics.py:110, :113 pin 6x(G)²; passing | ✓ |
| 10 | Schmidt ranks 4/8/31/99; entropies 4.2233/4.2427, 6.0760/6.0756; fit 0.5336·log₂n − 1.1443, R² 0.9991 | §3.7 | independent rerun on SCHMIDT_TWINS: every digit reproduces | ✓ |

(Bonus rows, all ✓: Q = 0.079391805925… at n=31/χ₂ exact; three-way Gowers
agreement ≤ 4.2e-17 ≤ 5e-17; spectral ratios {1.46, 1.37, 3.03, 3.05}
exact; Ω²+Ω+1 ≡ 0 mod pn with geometric = scalar 5/5 on fresh seeds;
B4 twist-factor corrections present in `test_curve_structure.py`;
W17.1's "M₃(y) = −1" is exact (30 mod 31, 78 mod 79).)

---

## VERDICT: agree

No blockers, no majors. Every round-1 finding F1–F12 landed — the blocker
(CosetProjection not building) is resolved with clean `#print axioms`, the
false "fixed coset value" claim is gone from code and its refutation is
codified in tests, and the F4/F5/F12 hardening made the negative-control
paths non-vacuous. Of everything added since round 1, every number I
attacked survived an independent re-derivation at a different codepath:
wave21's four-digit peaks and both Radon zero sets, the Kitaev rank
sequences in both conventions, the real-curve Ω₅₁₂/CRT and Cheon numbers,
the Parseval identity, the spectral bound ratios, the survivor table, and
the entropy fit to four decimals. The falsification probes I ran (wrong
ring, wrong scalar, non-divisor order, garbled claim) all fail exactly as
the suite's design says they should — the tests are genuine, not
confirmation-ware.

Advisory (non-blocking): B1 and B2 should be fixed before the next tagged
release — B1 is a one-line count fix the mid-review commits nearly
completed, and B2 is a ten-line seeded test that would turn §3.8's
palindromic-control sentence into the rerunnable artifact the repo's own
§2.3 promises. B3–B7 are cosmetic.

One process remark, recorded for the log: this round was again raced by a
concurrent writer (three commits, 02:39–02:56, including a new module that
shifted the suite count). The final state is self-consistent except for
the §8 appendix line (B1) and the `d613947` typo (B4) — freeze the tree
and re-run a *docs-only* pass before publishing.
