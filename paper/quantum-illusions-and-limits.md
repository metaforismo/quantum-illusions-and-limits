# Quantum Illusions and Limits

**An audit and Lean formalization of claimed classical shortcuts to Shor's
algorithm on secp256k1**

Francesco Giannicola¹ · *with AI-assisted tooling (see §2.3)*

¹ independent researcher · `github.com/metaforismo/quantum-illusions-and-limits`

---

## Abstract

We audit a 51-page machine-generated research log ("*Illusioni e Limiti
Quantistici*", 2026) that claims, across 22 "waves" and ~99 tests, a catalogue
of algebraic and geometric attacks on the elliptic-curve discrete logarithm
problem (ECDLP) on secp256k1 — equivalently, classical substitutes for Shor's
algorithm. We (i) build a complete, number-faithful inventory of every claimed
theorem and test; (ii) classify every claim under a fixed five-tier treatment
(proved in Lean 4 / reproduced / corrected / refuted / not reproducible);
(iii) formalize the exact algebraic core in Lean 4 with mathlib, with no
`sorry`; and (iv) publish a deterministic verification suite (135 seeded
tests in pure Python, sympy, and numpy) reproducing the claims on secp256k1's
CM twins and, where meaningful, on the real 256-bit curve.

The audit finds that the log's *surviving* mathematics is genuine but
elementary: a single index-rescaling mechanism (`k ↦ k·d`) generates all of the
log's "linearizations of Shor" — moment sums, coset projections, centroid
shifts — and every one of them costs `Ω(n)` oracle evaluations to evaluate.
We formalize this mechanism exactly (Lean), reproduce the log's EDS/QRT/Ward,
Gowers↔magic, Stickelberger, amicable-pair, Ω₅₁₂ and volume-law results to the
digit, correct a series of normalization and factorization errors in the log,
and refute one of its headline numerical claims (`C(79) = 600`). The log's own
final assessment — that no classical shortcut was found — is confirmed; what
the log actually produced is a precise map of *five equivalent walls*, which we
state in one place.

---

## 1. Introduction

### 1.1 Context

Shor's algorithm solves the ECDLP on an elliptic curve `E(F_p) = ⟨G⟩` of prime
order `n` in quantum polynomial time. Whether any *classical* algorithm can do
so is the `BPP` vs `BQP` question, believed (and empirically supported) to
have a negative answer for generic curves such as secp256k1. The source log
undertakes a systematic, cross-domain hunt for a classical variant — importing
tools from compressed sensing, lattice reduction, algebraic coding, spin
glasses, tensor networks, quantum magic, additive combinatorics, tropical
geometry and `p`-adic cohomology — and reports, with what its author presents
as exact machine verification, dozens of "structures" and several "impossibility
theorems".

Logs of this kind are hard to use: formulas are garbled by PDF extraction,
claims mix exact identities with asymptotics and heuristics, and "verified
50/50" can mean anything from a kernel-checked proof to a lucky sample. This
paper is an audit: it converts the log into checkable artifacts and reports
what is true, what is imprecise, and what is false.

### 1.2 Contributions

1. **Inventory** (`docs/claims-inventory.md`): 12 wave blocks (Waves 12–22,
   two labeled "22"), 31 theorem-labeled items, 57 described tests with all
   numbers captured verbatim; 58 rows of extraction caveats.
2. **Formal core in Lean 4** (`lean/`): the chord-law linearization and the
   rationality of `Kum(E×E)/μ₃` (Thm 3.1), the 1-bit sieve certificate
   soundness (Thm 3.2), the moment rescaling law and coset projection law
   (Thm 3.3) — all proved without `sorry`, pinned toolchain, mathlib.
3. **Reproduction suite** (`python/`, 135 tests): EDS/Somos-4/QRT/Ward
   identities; the Gowers `U³` ↔ magic `M₂` bridge with conventions pinned;
   Stickelberger's criterion including the exact twist split; the six sextic
   twist orders with corrected factorizations; the amicable pair and Ω₅₁₂ on
   real secp256k1; Schmidt-rank volume law; sieve statistics and the
   Minkowski energy identities (with corrected normalizations).
4. **Corrections and refutations** (§5): every discrepancy between the log's
   numbers and ours, with the minimal reproducer.
5. **The five walls** (§6): a unified statement of what the log demonstrates.

---

## 2. Source material and audit method

### 2.1 The source log

The source is a third-party AI-generated dialogue, provided to us as a PDF and
extracted to plain text (8,247 lines). It covers Waves 12–22 in detail and
refers to Waves 1–11 only in summaries. Its cumulative test counter claims 99
tests after Wave 22; we inventory 57 described tests inside the detailed
waves, plus 18 named earlier results. The log's own closing paragraphs are
explicit that no shortcut was found.

### 2.2 Treatment tiers

Every claim receives exactly one treatment:

| Tier | Meaning | Evidence |
|------|---------|----------|
| **T1** | Exact identity, restated precisely, **proved in Lean 4** | `lake build`, zero `sorry` |
| **T2** | Reproduced exactly (sympy identity or exact/seeded numerics) | test in `python/tests/`; numbers match the log |
| **T3** | Reproduced after a documented correction (normalization, sign, missing factor) | test pins the correction and the discrepancy |
| **T4** | Refuted as stated; minimal counterexample recorded | failing-direction test / explicit value |
| **T5** | Not independently reproducible: definitions under-specified by the source | natural readings implemented and reported |

The full per-item map is `docs/claims-status.md`.

### 2.3 Extraction garbling and the honesty of tooling

PDF text extraction systematically flattens superscripts, drops radicals and
splits fractions. `docs/claims-inventory.md` records every garble. When a
claim is verified, we first state a clean reconstruction; ambiguous statements
are tested under all natural readings and all outcomes are reported. We never
silently repair a claim, and a "repaired" formula is marked T3 with the exact
discrepancy (for example, the log's "cleared form" of the chord-law identity
is off by a factor `u = x₂³`, see §5).

Like the source, this audit is AI-assisted: workers produced the reproduction
code and the Lean modules, and a separate reviewer model adversarially checked
the formal core before publication. The mitigation is not claimed neutrality
but determinism: every result here is a Lean proof, a sympy identity, or a
seeded test the reader can rerun.

### 2.4 Twin curves

Throughout, "twins" are the CM curves `y² = x³ + 7` over `F_p` with prime
group order `n`:

| p | 43 | 97 | 349 | 907 | 547 | 12,409 | secp256k1 |
|---|---|----|-----|-----|-----|--------|-----------|
| n | 31 | 79 | 313 | 967 | 547 (anomalous) | 12,613 | 2²⁵⁶−2³²−977 |

plus the log's Mersenne twin `y² = x³ + 11` over `F₁₀₉` (`n = 127`), used by
the NAF–Simon and Schmidt batteries.

All orders were re-derived by direct point counting; primality by
deterministic Miller–Rabin (`qil.fp.is_prime`).

---

## 3. The verified core

### 3.1 Theorem 3.1 — Chord law and the rationality of `Kum(E×E)/μ₃` (T1, Lean)

Let `E: y² = x³ + b` over a field `K` (char ≠ 2), let `P_i = (x_i, y_i) ∈ E`,
and put

```
t = x₁/x₂,      u = x₂³,      w = y₁y₂,      w = s·u + b   (so s = (y₁y₂−b)/x₂³).
```

The log's Wave-12 theorem claims two things: the Kummer surface equation in
quotient coordinates, and that the chord law for `x(P₁+P₂)` becomes *linear*
in `s`. Both are exactly right, and we prove them in
`lean/QuantumIllusions/ChordLaw.lean` over an arbitrary field:

1. **Conic** (`kummer_conic`): `(y₁y₂)² = (t³·x₂³ + b)(x₂³ + b)` — the affine
   model of `Kum(E×E)` under the diagonal involution.
2. **Chord-law linearization** (`chord_law`, `chord_law_polynomial`):
   ```
   ((y₁−y₂)/(x₁−x₂))² − x₁ − x₂  =  x₂·(t² + t − 2s)/(1−t)²,
   ```
   proved division-free as `(y₁−y₂)² − (x₁−x₂)²(x₁+x₂) = (t²+t−2s)·x₂³`.
3. **Parametrization** (`kummer_parametrization`): with
   `u = b(t³+1−2s)/(s²−t³)` and `w = −b(s−1)(s−t³)/(s²−t³)`, both `w = su+b`
   and the conic hold — so `Kum(E×E)/μ₃` is rational (birational to `P²`).
4. **Shor-numerator factorization** (`shor_numerator_factorization`):
   the Shor numerator `N = 2b + (t²+t)u − 2w` satisfies
   ```
   N = b·(2s − t² − t)·(2s − t³ − 1)/(s² − t³),
   ```
   and trivially (`shor_numerator_linear`) `N = (t²+t−2s)u` — the one-line
   "linearization" the log is excited about. The excitement is legitimate
   algebra; it carries no complexity benefit, because `s` itself is only
   computable from the two full points.

**Independent numeric reproduction** (`python/qil/kummer.py`, T2): sympy
residuals are 0 for all four identities as rational functions; on 50 random
point pairs each for `p ∈ {43, 349, 907, 12409}` and real secp256k1 the exact
modular residuals are 0 (degenerate samples `x₁ = x₂`, `s² = t³` are skipped
and counted: 2 and 4 skips respectively only at `p = 43`). The log's
"cleared" form of identity 2 omits the factor `u` (T3, see §5).

### 3.2 Theorem 3.2 — The 1-bit sieve and its certificate (T1, Lean; T2, numerics)

The log's Wave-13 "Radon 1-bit sieve" queries pairs `(a,b) ∈ (Z/n)²` and reads
one bit `s(a,b) = χ(a + d·b)` for a bit-valued observable `χ` of the group
element `(a + d·b)G` (e.g. `LSB(x(·))`). The engine is a certificate:

> **Certificate.** If two queries are discordant (`b ≠ b'` and
> `s(a,b) ≠ s(a',b')`), then the slope `d' = −(a−a')/(b−b')` is *not* the key.

Proof: if `d'` were the key, then `a + d b = a' + d b'`, so the bits would
coincide. This is formalized in `lean/QuantumIllusions/RadonSieve.lean` for an
arbitrary field: `certificate_sound`, the excluded-set soundness
`excludedSet_sound` (every excluded key is genuinely not the secret), and
`key_mem_survivors` (the true key survives the sieve).

**Statistics** (`python/qil/radon.py`, 19 tests). Each discordant pair excludes
one slope, so after `M` random queries the expected number of survivors is

```
E[survivors] ≈ 1 + (n − 1)·exp(−M²/(4n)).
```

Observed vs predicted (one seed shown; full tables in the test file):

| n | M = 0.65√n·… | observed | predicted |
|---|--------------|----------|-----------|
| 31 | 10 | 14 | 14.4 |
| 313 | 25 | 205 | 190.4 |
| 313 | 59 | 23 | 20.4 |
| 313 | 89 | 1 | 1.6 |
| 967 | 49 | 512 | 520.3 |
| 967 | 114 | 29 | 34.6 |
| 967 | 171–228 | 1 | 1.5–1.0 |

Recovery rates (10 seeds each) reach 100% at `M ≈ 228` for `n = 967`, matching
the log's pattern. The log's asymptotic claim `M = Θ(√(n ln n))` is right; its
constant is not: the survivor set collapses to `{d}` when
`M ≈ 2√(n ln n) ≈ 4.8√n` for `n = 313`, not at `2.4√n` (T3). The query count
is asymptotically no better than Pollard rho (`√n` vs `√(n ln n)`), and the
processing time is `Θ(M²) = Θ(n ln n)` — the log states this; we confirm it.

**Minkowski injectivity (Wave 16).** For the window `[0,M)²`, the number of
collisions `C(M)` of the map `(a,b) ↦ (a+db)G` satisfies, for signed `±1`
bits, `E_line(M) = M² + C(M)` exactly (verified for all `M ≤ n` on n = 31, 79
against a numpy-FFT evaluation of the 2D Shor transform; 3.5×10⁻¹⁵ relative).
The "elbow" is real: `C(M) ≡ 0` for `M ≤ M_min` where `M_min` is the `L∞` norm
of the shortest vector of `Λ_d` (`M_min = 8` for `n = 79, d = 29`, achieved by
`(−8,3)`), and `C(9) = 20 > 0`. Corrections: with `0/1` bits the identity
holds only in the signed convention (T3); the log's `C(79) = 600` is wrong —
the true value is `486,798` ordered pairs (T4); and the Parseval
normalizations printed in the log are off by factors of `n` (T3).

### 3.3 Theorem 3.3 — The rescaling laws: moments and cosets (T1, Lean)

Everything the log discovers in Waves 16–18 is one mechanism: the substitution
`k ↦ k·d` is a bijection of `Z/n`. For `n` prime, any `χ : Z/n → Z/n` and
`d ≠ 0`, define `M_j(χ; d) = Σ_{k ∈ Z/n} k^j χ(k·d)`. Then

```
M_j(χ; d) = (d^j)^{−1} · M_j(χ; 1)          (j ≥ 0)     — moment_rescale (Lean)
M_{−1}(χ; d) = d · M_{−1}(χ; 1)                          (the "M₋₁ isomorphism")
S_H(χ; d) = d · S_H(χ; 1)   for d ∈ H ≤ (Z/n)^×           — coset projection (Lean)
Σ_F k − Σ_{k: k+d ∈ F} k = d·|F|                         — centroid shift (Lean)
```

where `S_H(χ; d) = Σ_{h ∈ H} h⁻¹ χ(h·d)`. The moment law is proved in
`Moments.lean`; the coset law and centroid identity in `CosetProjection.lean`.

**Consequences, verified numerically** (`python/qil/moments.py`, 15 tests +
`python/qil/real_curve.py`):

* Wave-17's "local Shor" formula `d ≡ M₁(Φ;G)/M₁(Φ;Q) (mod n)` is a trivial
  corollary and holds on all twins — and is useless without a way to evaluate
  `M₁` in `o(n)`.
* Wave-18's coset law is real: on **real secp256k1**, with `|H| = 149`, the
  1-bit observable `LSB(x)·sign(y)`, and `d` chosen *inside* `H`, the ratio
  `S_H(Q)/S_H(G)` returns `d` exactly (verified, ~2.8 s for the positive path,
≈ 6 s including the generic-key control); for a generic key
  the ratio is a 255-bit non-`d` value. The logarithmic-factor caveat the log
  itself flags is decisive: the largest smooth subgroup of `F_n^×` has order
  `2⁶·3·149·631 ≈ 1.8·10⁷` against a 232-bit cofactor, so a generic 256-bit
  key lies in it with probability `≈ 2⁻²³²`. The "149-query 256-bit key
  recovery" is therefore a demonstration on a *pre-selected* key class (T2
  with this caveat; the log eventually says the same).
* The centroid-shift identity `d = |F|⁻¹(Σ_{k∈F}k − Σ_{k: k+d∈F}k)` is exact
  for asymmetric `F` (T1, and T2 on twins); it too costs `Θ(n)` point
  additions.
* Cheon-profile arithmetic (Wave 19): the induced levels `128 − ½log₂ r∓`
  for `r− = 2⁶·3·149·631`, `r+ = 2·13·83·45751` are exactly the log's
  115.95/114.72 bits (T2) — but require an auxiliary oracle `[d^r]G` whose
  computation is CDH-hard (T2, caveat).

### 3.4 EDS, Somos-4, QRT, Ward (T2)

Wave 16/22 claim the division polynomials `W_k = ψ_k(G)` form an elliptic
divisibility sequence controlled by a Somos-4 recurrence with an exact QRT
invariant. Verified (`python/qil/dynamics.py`, 12 tests) for all `k`:

* `W_{k+2}W_{k−2} = W₂²W_{k+1}W_{k−1} − W₃W_k²` — 31/31, 79/79, 313/313 on
  twins, 58/58 (window) on real secp256k1. No constant needed.
* `u_k := W_{k−1}W_{k+1}/W_k² = x(G) − x(kG)` — exact everywhere
  (28/28, 76/76, 310/310, 58/58).
* QRT: `u_k u_{k+1} + W₂²(1/u_k + 1/u_{k+1}) − W₃/(u_k u_{k+1}) = 6·x(G)²`
  with the constant *exactly* `6x(G)²` (24, 6, 24, and a single value on
  secp256k1) — the log's "independent of b = 7" form confirmed.
* Ward: `W_{m+n}W_{m−n} = W_{m+1}W_{m−1}W_n² − W_{n+1}W_{n−1}W_m²` — 40/40
  per twin; the log's `Wa+db Wa−db` variant is the same identity at
  `(m,n) = (a, db)` (not a distinct theorem; T3-note).

The edifying part is what the log already concluded: these are integrable
identities of *bilinear* type (Somos-4 is quadratic), so they cannot compress
the sequence linearly — Berlekamp–Massey complexity stays at the support size.
Our suite confirms the sampled identities, not the narrative; the narrative
matches the log's own conclusion.

### 3.5 Gowers `U³` ↔ magic `M₂`: an exact bridge (T2)

Wave 15 claims the stabilizer-Rényi magic of the Shor state equals a Gowers
uniformity norm of the oracle. With `A(q,p) = (1/n)Σ_k s(k+q)s(k)ω^{pk}` and
`Q := (1/n)Σ_{q,p} |A(q,p)|⁴` over the `n²` phase-space cells, the identity

```
‖s‖_{U³}⁸  =  Q  =  2^{−M₂}         (i.e. ‖s‖_{U³} = 2^{−M₂/8})
```

holds to machine precision for both oracles (`χ₂(x)` Legendre and `LSB(x)`) at
`n = 31` and `n = 79` (three independent computations agree to ≤ 5×10⁻¹⁷;
explicitly, `Q = 0.079391805925…` for `χ₂` at `n = 31`, matching the direct
8-fold cube sum). The convention that makes the log's claim exactly true is
pinned in the test file: `M₂ := −log₂ Q`, sum over `n²` displacement operators,
normalization `1/n` (T2 with convention T3-precision). This identity is the
one genuinely "cross-domain" statement in the log that survives in exact form;
it is a two-line consequence of the standard Fourier formula for `U³` norms,
and the log's added value is recognizing it.

The companion "Deligne wall" (`A` bounded by `4√p/n`) is the heuristic part.
On the twins we verified the bound itself: `n·max|A|/√p ∈ {1.46, 1.37, 3.03,
3.05} < 4` for `(χ₂, LSB)` on `n = 31, 79`, and the exact Parseval identity
`Σ_{q,p}|A|² = (Σ_k|s(k)|²)²/n` (equal to `n` for zero-free oracles; the
log's printed `n` silently assumes this — with `χ₂`'s zero at `k = 0` the
value is `(n−1)²/n`). The bound's *consequence* — `M₂ ≥ log₂ n − O(1)`,
killing Clifford+T simulation — is elementary given the bound; the bound
itself (a Weil-II statement for the log's Kummer-line sheaf) is not reproved
here (T5-narrative).

### 3.6 Curve structure: Stickelberger, twists, amicable duality, Ω₅₁₂ (T2, with corrections)

**Stickelberger criterion.** With `η(P) = x(P)³/(x(P)³+28)`, the log claims
`Legendre(3(η−1)(3η+1); p) = −1` for every point of secp256k1 and its two
cubic twists — equivalently, the cubic `27x³−27x²+(1−1/η′)` has exactly one
`F_p`-root, with discriminant `disc = 27³·(1−1/η′)(3+1/η′) = 19683·d(4−d)`
(`d = 1−1/η′`), always a non-square. Verified **exactly** on every twin for
every affine point (counts `= n−1` each; 0 skips); the discriminant identity
is symbolic-exact (sympy). The twist battery reproduces the log's structure:
among the six sextic twists `y² = x³ + 7g^j`, exactly `j ∈ {0,2,4}` are
all-`−1` (1-root class, including secp256k1) and `j ∈ {1,3,5}` all-`+1`
(0-or-3-root class); on `p = 12,409` the aggregate `(−1, 0, +1)` counts over
all six twists are `(37,224 / 6 / 37,218)`, whose sixths are the log's
`6204/6203` split (T2, exact).

**Six sextic twist orders.** Using `π = c + dω` in `Z[ω]` and integer norms,
the six orders `n_j = N(π·ζ₆^j − 1)` have bit sizes
`[256,256,256,257,257,257]`; `n₀ = n` is prime; `g = 3` is a primitive root
mod `p`. The log's factorizations are mostly right but **incomplete** (T3):
`j=1`: besides `2²·3` there is a factor `20,412,485,227` (the log's "largest
253-bit" part is composite); `j=2`: missing `12,977,017 · 383,229,727`;
`j=4`: missing `10,833,080,827 · 5,290,657`; `j=5`: largest part composite
(233-bit cofactor); `n+1` additionally has a factor `509,879` (log:
`2·13·83·45751·P₂₁₁`). `j=3` matches exactly.

**Amicable pair (Wave 19).** For real secp256k1, `#E(F_n) = p` verified by
`[p]P = O` on random lifts (3/3); on the twin pair `(907, 967)` the full cycle
is exact: `t_p = −59`, `t_n = +61`, `t_p + t_n = 2`, `[907]G₂ = O`,
`[906]G₂ = −G₂`. **Correction (T3):** the log's identification of the CM
parameter with `√−3` is literal-wrong: `√−3` satisfies `x² + 3 = 0`, while the
endomorphism scalar is the primitive cube root `β = (√−3 − 1)/2`. With the
correction, the claims verify precisely: `(x,y) ↦ (βx, y)` equals `[λ]` on
`E(F_p)` (5/5), the role exchange holds on `E(F_n)` (`[β]Q = (λx, y)`, 3/3),
and `Ω₅₁₂ = CRT(β mod p, λ mod n)` satisfies `Ω² + Ω + 1 ≡ 0 (mod pn)` with
the geometric/scalar identity `(Ω·x, y) = [Ω](x,y)` on CRT point pairs (5/5).

### 3.7 Volume-law evidence (T2)

The log's "Kitaev 1-register" claim: the single-register state
`|ψ_s⟩ = n^{−1/2} Σ_a s(aG)|a⟩` alone already saturates the entanglement
volume law. Verified (numpy SVD, exact ranks):

| n | qubits | middle cut | rank | log claim |
|---|--------|-----------|------|-----------|
| 31 | 5 | 2\|3 | 4 | 4 ✓ |
| 127 | 7 | 3\|4 | 8 | 8 ✓ |
| 967 | 10 | 5\|5 | 31 | 31 ✓ |
| 12,613 | 14 | 7\|7 | 99 | 99 ✓ |

with midpoint entropies matching the log's numbers at *three* scales
(n = 127 on the log's Mersenne curve `y² = x³ + 11` over `F₁₀₉`:
2.7675/2.6068 vs "2.77/2.61"; n = 967: 4.2233/4.2427 vs "4.22/4.24";
n = 12,613: 6.0760/6.0756 vs "6.08/6.08") and linear fits
`S ≈ 0.5·log₂ n − 1` reproduced from the four scales
(`χ₂`: `0.5264·log₂n − 1.0405`, R² = 0.9970; LSB: `0.4979·log₂n − 0.7247`,
R² = 0.9969). The structural reason is exact
and boring — rank `= min(2^{⌊m/2⌋}, ⌈n/2^{⌈m/2⌉}⌉)` — which is precisely the
log's point: for `n ~ 2²⁵⁶` this is full volume-law growth.

### 3.8 The Wave 16/20/21 battery: NAF–Simon, the Kitaev register, and the algebraic Radon (T2/T3)

Three further claims from Waves 16–21 were reconstructed and tested
(`python/qil/wave21.py`, `python/tests/test_wave21.py`, 22 tests).

**NAF–Simon (Waves 21–22).** For `n = 127` (`p = 109`, `b = 11`), `d = 53`,
take the Boolean array `f(a,b) = χ₂(x((a+db)G))` over the `2⁷ × 2⁷` hypercube
(zero-padding off the `[0,n)²` corner — the convention that reproduces the
log's noise floor `1/√N ≈ 0.0079`), and the signed XOR autocorrelation `R`
computed by fast Walsh–Hadamard transform. The four peak masks reported by the
log reproduce to ≤ 8×10⁻⁴: `(32,5)`: 0.3374 (log 0.3378); `(8,33)`: 0.3335
(0.3341); `(32,3)`: 0.3276 (0.3279); `(2,24)`: 0.2681 (0.2673); the hidden
relations `a₀ + 53·b₀ ≡ 0 (mod 127)` verify for all four; the masks are the
NAF forms of the short `Λ_d` vectors (all-ones mask: 0.9736 vs log 0.984).
On `n = 31` the structure holds (relation `10 + 11·16 ≡ 0 (mod 31)`) but the
peak *constants* do not reproduce under either padding convention (2D:
0.3672/0.4453 vs log 0.4121; 3D GLV, λ = 5: 0.5913 vs log 0.6344, relation
`2λ + 16·11 ≡ 0` verified, single-peak decode leaves `{±d}`). So `n = 127` is
T2 and the `n = 31` rows are T3. As the log itself notes, the amplitude cost
is governed by the NAF weight (`≈ m/3` bits of query) — no shortcut.

**Kitaev 1-register rank doubling (Wave 20.2).** Exact (T2): with the
unit-amplitude support convention, the bipartite rank between the `a`-register
and the low `k` bits of `b` is `[1,2,4,8,16,32,64,127]` for `n = 127` and
`[1,2,4,8,16,31]` for `n = 31`, i.e. `min(2^k, n)` — structurally exact.
(Using `χ₂` amplitudes instead of unit support zeroes whole columns and
changes the ranks; the log's numbers hold in the support convention.)

**Algebraic Radon `W(T, Tᵏ)` (Wave 16.3).** Under substitution semantics for
`Tᵏ` in `F_p[T]/(Tⁿ−1)`, the expression
`W_k = 36·(A·A₂(T^{k·d⁻¹}) − A₂·A(T^{k·d⁻¹}))` with
`A = Σ(x³+28)T^a`, `A₂ = Σx²T^a` vanishes **exactly** for `k ∈ {±d}` on the
twin `(97,79)` — the log's claim, with two corrections (T3): the exponent must
be read `k·d⁻¹` (the literal reading `k·d` vanishes at `{±d⁻¹}` instead), and
the minimum nonzero coefficient count over the other slopes is **72**, not
78/79 (histogram over the 78 slopes: 68 × nnz=78, 8 × nnz=72, 2 × nnz=0).
A structural note found while testing (sharpened by an independent re-run of
the worker that produced this battery): **both** vanishing points are forced
by symmetries unrelated to the key. The `k·d⁻¹ = +1` vanishing is a formal
tautology — commutativity kills the expression for *any* coefficient vectors.
The `k·d⁻¹ = −1` vanishing is forced by the reflection symmetry
`x(P) = x(−P)`, which makes the curve sequences **palindromic**
(`A[i] = A[−i]`), and `T ↦ T^{n−1}` acts as the identity on palindromic vectors;
verified both on curve data and on independent random palindromic vectors
(3/3 each, both twins), and *absent* for generic non-palindromic vectors
(3/3 controls). And as a *solver* the construction bakes `d` into the
exponent (with `s = k`, the vanishing set is `{±1}` and carries no key at
all). So the "no-complex-numbers Shor" of Wave 16 is precise algebra around a
test whose vanishing set is fixed by symmetry — not an algorithm.

---

## 4. Cross-cutting synthesis: the five walls

The log's own final section lists "one irreducible barrier"; in our audit the
walls factor into five, and they are equivalent statements of one fact.

1. **Evaluation wall.** Every "algebraic Shor" identity (moment sums, coset
   projections, centroid shifts, local jets, Radon sieves) recovers `d` from a
   sum over `Ω(n)` oracle values. The identities are exact (T1); the sum is
   the cost. No manipulation in the log ever evaluates such a sum in `o(n)`
   without already possessing a homomorphism `E(F_p) → (F_n, +)` — which is
   precisely what the discrete log is.
2. **Tensor wall (volume law).** Schmidt ranks grow as `Θ(n)` under every
   qubit ordering; energy identities are exact; the sub-`n` "Interleaved LSB"
   savings reported in Wave 19 are a padding artifact (disproved by the
   `2^k−1` Mersenne cases, consistent with the log's later Wave 20 correction).
3. **Magic wall.** `U³` norms and `M₂` are the same quantity (T1-adjacent,
   T2 exact); bounded `max|A|` (empirically ≤ `4√p/n` on twins) gives
   `M₂ ≥ log₂ n − O(1)`, and no Clifford+T / Wigner-sampling shortcut exists
   below that floor.
4. **Collision wall (Minkowski).** The map `(a,b) ↦ aG + bQ` is injective
   below the shortest-vector norm `M_min ≈ √n`; no collision-based
   distinguisher and hence no Shor-like interference is available with fewer
   than `Θ(√n)` points — equal to Pollard rho, which is the best known
   classical bound.
5. **Characteristic wall.** Everything linearizing inside `F_p/F_p²` (ranges
   2; Fermat–Hesse) hits the missing `n`-th root of unity: the immersion
   degree is `m = ord_n(p) ≥ 2³²` on secp256k1 (the log's GL_k and MOV
   computations, consistent with the standard literature). Everything
   linearizing outside (`C`, `p`-adics, function fields) pays the carry/height
   back to `Θ(√n)` or worse.

Meta-theorem (informal). *The five walls are one wall*: all of them measure
the cost of producing a single collision, or evaluating a single scalar-indexed
average, over a set of size `N` with no exploitable small structure; the
`BPP`/`BQP` separation on generic curves is exactly the absence of such
structure. The log's 22 waves are, in this audit's reading, a sustained and
mostly correct demonstration of this absence, wrapped around a handful of
genuinely pretty exact identities.

---

## 5. Corrections and refutations (T3/T4 register)

| # | Wave | Claim as stated (short) | Status | Corrected / observed |
|---|------|-------------------------|--------|----------------------|
| C1 | 12 | "Cleared" chord-law form `xsum·(1−t)²(s²−t³) = b·x₂·(2s−t²−t)(2s−t³−1)` | T3 | missing factor `u = x₂³`; corrected form in `kummer.py` docstring + xfail test |
| C2 | 13 | Threshold "`M ≈ 2.4√n` recovers `d`" | T3 | survivor collapse needs `M ≈ 2√(n ln n) ≈ 4.8√n` at `n = 313`; recovery data agree with the log's own table |
| C3 | 16 | `Eline(M) = Σ_k N(k)²` for the *0/1* bit oracle | T4 | exact only for signed `±1` bits; `0/1` breaks it by `Σ_{s=0}N(k)²` (e.g. n=79,M=9: 57 vs 101) |
| C4 | 16 | Parseval normalizations (`Σ_{u,v}|Z|² = n·M²`; `E_off` formula) | T3 | unnormalized `Σ|Z|² = n²M²`; `E_off` off by factor `n` |
| C5 | 16 | `C(79) = 600` | **T4** | true ordered count `486,798` (unordered 243,399); log's number is wrong |
| C6 | 17 | Sextic-twist factorizations ("largest 253/188/180/233 bit", `n+1`) | T3 | missing factors `20412485227`; `12977017·383229727`; `10833080827·5290657`; `509879`; several "largest" parts composite |
| C7 | 19/20 | "`√−3` is the primitive cube root" | T3 | `β = (√−3 − 1)/2`; with this fix all CM-exchange claims verify on real secp256k1 |
| C8 | 20 | Interleaved-LSB MPS savings `(1−1/e)` as genuine | T5 | not independently rerun; the log's own Wave-20 Mersenne self-correction and our rank formula `min(2^{⌊m/2⌋}, …)` (T2) support the "no ordering shortcut" reading |
| C9 | 21/22 | Zeta-cocycle cobord identities (`Z(n−1;P)`, `Zπ`) | **T5** | definition not pinned by the text; two natural readings (`Σ λ(jP,P)`, `Σ λ(jP,(j+1)P)`) both fail the stated cobord law (0/12 each) |
| C10 | 14/15 | "Entropia–Deligne / Magic–Deligne theorems" | T5-narrative | the derivations are elementary *given* the `|A| ≤ 4√p/n` input; the input is Weil-II heuristics we could only spot-check on twins (`< 4`, verified) |
| C11 | 16.3 | algebraic Radon `W(T,T^{k·d})`; "min nnz = 78/79" | T3 | exponent must be read `k·d⁻¹` (literal reading vanishes at `{±d⁻¹}`); min nonzero nnz = **72**; the construction presumes `d` (circular as a solver) |
| C12 | 21-22 | n=31 NAF–Simon peaks `0.4121` (2D), `0.6344` (3D) | T3 | 0.3672/0.4453 (2D, two padding conventions), 0.5913 (3D); the n=127 table reproduces to ≤8×10⁻⁴ |

Numerical highlights we *do* confirm exactly (T2), for balance: the
`U³ ↔ M₂` bridge (machine precision), the Stickelberger aggregate split
(6204/6203), the QRT constant `6x(G)²`, `t_p + t_n = 2`, `Ω²+Ω+1 ≡ 0`, the
`149`-query coset recovery on real secp256k1 (for `d ∈ H`), Schmidt ranks
`4/8/31/99`, and the sieve survivor formula `1+(n−1)e^{−M²/4n}` on three
scales.

---

## 6. Related work

The log's surviving identities touch standard mathematics; pointers:
Shor [1]; Pollard rho; Smart [2], Satoh–Araki [3], Semaev [4] for anomalous
curves; Weil II/Deligne for exponential sums; Gowers norms and Green–Tao–Ziegler
for `U³`; Gross [5] for odd-dimensional Wigner functions and the
Veitch–Ferrie–Gross–Emerson simulation theorem [6]; MPS/tensor-network
simulation of Shor states (e.g. [7]); Ward/Hone on elliptic divisibility
sequences and Somos-4; Stange's elliptic nets; GLV [8] for the CM
endomorphism; Pasta/Pallas–Vesta cycles [9] for the amicable-pair pattern;
Cheon [10]; Regev/LLL for the HNP lineage; Candès–Tao for compressed sensing;
Welch–Berlekamp; Coppersmith. The audit needs no further machinery.

## 7. Limitations

* This is an audit of claims, not a security proof for secp256k1. The five
  walls are consistent with the standard belief `ECDLP ∉ BPP`, but no
  statement here proves that belief.
* Several log items are T5: the Zeta cocycle (definition under-specified), the
  exact Parker–Plenio success percentages, the nilpotent-jet `F_n[ε]` solver
  (its *core* formula is the moment law we prove; its `O(log p)` anomalous
  evaluation is Smart–Semaev-adjacent and not reconstructed), and the
  asymptotic barrier narratives (T5-narrative).
* Wave 1–11 material exists only as summaries in the source; those items are
  inventoried but not audited beyond their summary statements.
* Fitting note: this audit is itself partly AI-produced (§2.3); the defenses
  are determinism, seeds, kernel checking, and an adversarial reviewer pass
  (`docs/review-glm-round1.md`).

## 8. Reproducibility appendix

* **Commands.** `make test` (≈10 s, 135 tests + 1 expected-xfail, Python 3.11+),
  `cd lean && lake exe cache get && lake build` (Lean 4.37.0-rc2 + mathlib).
* **Seeds.** All sampling seeds are literals in the test files
  (`20261209`, `2024+M`, `7`, per-curve constants); tests are deterministic.
* **Artifacts.** Lean: `ChordLaw.lean`, `RadonSieve.lean`, `Moments.lean`,
  `CosetProjection.lean` (definitions and proofs; no `sorry`). Python:
  `qil/{fp,ec,kummer,radon,moments,curve_structure,dynamics,real_curve}.py`
  with one test file per module; `docs/claims-inventory.md` and
  `docs/claims-status.md` for the item-by-item map.
* **Machinery.** Pure Python big-int arithmetic for all exact identities;
  sympy for symbolic residuals; numpy FFT/SVD for spectral and entropy
  quantities; no other dependencies.

## References

[1] P. Shor, *Polynomial-time algorithms for prime factorization and discrete
logarithms on a quantum computer*, SIAM J. Comput. 26 (1997).
[2] N. Smart, *The discrete logarithm problem on elliptic curves of trace one*,
J. Cryptology 12 (1999).
[3] T. Satoh, K. Araki, *Fermat quotients and the polynomial time discrete log
algorithm for anomalous elliptic curves*, Comment. Math. Univ. St. Pauli 47 (1998).
[4] I. Semaev, *Summation polynomials and the discrete logarithm problem on
elliptic curves*, ePrint 2004/031.
[5] D. Gross, *Hudson's theorem for finite-dimensional quantum systems*,
J. Math. Phys. 47 (2006).
[6] V. Veitch, C. Ferrie, D. Gross, J. Emerson, *Negative quasi-probability as
a resource for quantum computation*, New J. Phys. 14 (2012).
[7] See e.g. the MPS-simulation literature on Shor states (2010–2024).
[8] R. Gallant, R. Lambert, S. Vanstone, *Faster point multiplication on
elliptic curves with efficient endomorphisms*, CRYPTO 2001.
[9] D. Hopwood, *Pasta curves: 2-adic and 3-adic cycle-friendly primes*
(Pallas/Vesta), Zcash improvement proposal; ePrint 2020/1244.
[10] J. H. Cheon, *Discrete logarithm problems with auxiliary inputs*,
J. Cryptology 23 (2010).
