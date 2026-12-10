# Claims status — item by item

Status of every claim of the source log, under the tier system of
`docs/methodology.md`:

**T1** proved in Lean 4 (`lean/`) · **T2** reproduced exactly ·
**T3** reproduced with documented correction · **T4** refuted as stated ·
**T5** not independently reproducible (definitions under-specified).

Evidence column points at the artifact: Lean declaration, Python test, or
both. The raw claims (with the log's own numbers) are in
`docs/claims-inventory.md`.

---

## Wave 12 — Kummer rationalization & Shor-numerator linearization

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W12-Thm (unnumbered) | `Kum(E×E)/μ₃` rational: conic `w² = (t³u+b)(u+b)`; parametrization `u = b(t³+1−2s)/(s²−t³)`, `w = −b(s−1)(s−t³)/(s²−t³)`; `N = b(2s−t²−t)(2s−t³−1)/(s²−t³)`; `x(P₁+P₂) = x₂(t²+t−2s)/(1−t)²` | **T1 + T2** | `ChordLaw.lean` (6 theorems); `qil/kummer.py` + `tests/test_kummer.py` (17 passed, 250 samples on 5 curves, 0 residual) |
| W12 "cleared form" of the chord law | `xsum(1−t)²(s²−t³) = b·x₂(2s−t²−t)(2s−t³−1)` | **T3** | off by factor `u`; strict xfail + discrepancy test in `test_kummer.py` |
| W12 Test 1 (Regev/HNP–LLL noise threshold) | LLL needs ≈ 4–6 bits of phase bias; ">122 bits short of Deligne" | **T5** | claim depends on the log's own LLL harness (not reconstructed); the *fact* that a biased oracle of the required strength does not exist on secp256k1 is inherited from the Deligne wall (T5-narrative) |
| W12 Test 3 (OMP on Shor 2D) | threshold `M ≈ 1.3n` for OMP | **T5** | compressed-sensing pipeline not reconstructed; consistent with standard OMP theory given sparsity `1/n` |
| W12 Test 4 (Coppersmith on Semaev) | β < 1/8–1/4 vs β ≥ 1/2: "regimes never overlap" | **T5** | needs the log's bivariate-Coppersmith construction |

## Wave 13 — 1-bit Radon sieve & cross-domain theorems

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W13.1 (1-bit sieve) | discordant pair certificate excludes slope; `E[survivors] = 1+(n−1)e^{−M²/4n}`; `M = Θ(√(n ln n))` queries | **T1 + T2** | `RadonSieve.lean` (`certificate_sound`, `excludedSet_sound`, `key_mem_survivors`); `qil/radon.py` + 19 tests (survivor tables on n=31/313/967 match the formula) |
| W13.1 threshold constant | "collapse at ≈ 2.4√n" | **T3** | collapse needs ≈ 2√(n ln n) ≈ 4.8√n at n=313; recovery-rate sweeps in `test_radon.py` |
| W13.1 time side | processing M²/4 pairs costs O(n ln n) | **T2** | confirmed (direct counts) |
| W13.2 (Stickelberger) | `(3(η−1)(3η+1)/p) = −1` for all points of secp256k1 + 2 cubic twists; discriminant non-square; 1 root | **T2** | `qil/curve_structure.py` + `tests/test_curve_structure.py` (whole-point counts = n−1 on every twin; disc identity symbolic-exact) |
| W13.2 (twist split) | p=12409: 6204 vs 6203 points | **T2** | aggregate over 6 twists `(37224, 6, 37218)`; sixths = log's split |
| W13.2 (cycle multiplier law) | `∏ f'₋₃(ηᵢ) ≡ (2β+1)^L / ±β^a` along cycles | **T5** | depends on the under-specified `f₋₃` normalization; the *family* `η ↦ x³/(x³+28)` and its CM action are touched by W13.2-criterion tests |
| W13.3 (Welch–Berlekamp) | decoder ratio recovers `α·d² mod p` for small-norm keys | **T5** | requires reconstructing the WG code construction; the underlying degree/expansion claims are not independently checkable from the text |
| W13.4 (Alon–Roichman non-expansion) | commuting-generator Schreier graph not an expander | **T5** | the graph construction (`f_{−3}, f_2` as fixed non-parameter maps) is not pinned down precisely enough to rebuild; the non-expansion *mechanism* (abelian effective action) is standard |
| W13 Tests 1–5 | live numbers | partially **T2** (Test 1 tables via `test_radon.py`; the Stickelberger parts of Test 2 via `test_curve_structure.py`); rest **T5** |

## Wave 14 — Magic–Deligne & non-abelian expander

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W14.1 | Clifford invariance of magic; USp(4) wall `|A| ≤ 4√p/n` | **T5-narrative + T2-spotcheck** | bound verified `< 4` on twins (`tests/test_spectral_bound.py`); the invariance argument is standard |
| W14.2 | `M₂ ≥ log₂ n − log₂(1+16p/n)`, `M ≥ ½log₂ n − 2`; 256-bit consequence | **T2-derivation** | elementary from the bound + Parseval; exact general Parseval identity pinned in `test_spectral_bound.py` (the log's `Σ|A|²=n` assumes a zero-free oracle) |
| W14 Test 1 (magic scaling) | `M₂ ≈ 0.95 log₂n − O(1)` saturating | **T2 (bridge) / T5 (scaling tables)** | `test_dynamics.py` proves the Gowers↔M₂ bridge identity to 5e−17 for both oracles at n=31,79; the log's 4-scale fitted tables are not rerun |
| W14 Test 2 (2D phase space) | `max |W|·n^1.5 < 3.874` etc. | **T5** | discrete Wigner conventions of the log not pinned down |
| W14 Test 3 (affine non-abelian graph) | diameter collapses `48→10`, gap stays | **T5** | graph construction heuristic ("T_G + Hesse maps"); not reconstructible exactly |
| W14 Test 4 (Koopman EDMD) | no unit-circle eigenvalues | **T5** | EDMD dictionary/parameters not fully specified |
| W14 Test 5 (Gröbner benchmarks) | timings 11 ms/220 ms/677 ms | **T5** | machine-dependent |

## Wave 15 — Gowers `U³` ↔ Magic, noise threshold, sign problem

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W15.1 (magic death under noise) | `F_crit = 1/(1+n²|W_min|)`; 256-bit thresholds `8.87e−7` vs `9.01e−7` | **T2-partial** | the noisy-Wigner formula is linear-algebra exact; the numeric thresholds depend on the (unreconstructed) Wigner normalization; `F_crit·√n ≈ 1/4`-scaling consistent with tests |
| W15.2 (bridge) | `‖s‖_{U³} = 2^{−M₂/8}`; `Q := (1/n)Σ_{q,p}|A|⁴ = ‖s‖⁸_{U³}` | **T2** | exact to ≤5e−17 at n=31, 79 for both oracles; conventions pinned in `test_dynamics.py` (the exact invariant is `Q·2^{M₂}=1`; the log's intermediate `2^{M₂/8}`-normalized form needs `Q` vs `‖s‖` care) |
| W15.3 (sign problem) | `⟨sgn⟩_rms = 1/√n`; reweighting invariance `⟨sgn⟩²·ESS = n` | **T5** | Monte-Carlo identities not reconstructed; the 1/√n law is consistent with the log's own tables |
| W15 Tests 1–5 | live numbers | **T5** except Test 3's bridge (T2) | |

## Wave 16 — Minkowski injectivity, EDS, algebraic Radon, Brill–Noether

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W16.1 | `E_line(M) = M² + C(M)`; injective below `M_min`; elbow at `M_min+1` | **T2** (signed bits) | `test_radon.py`: exact for all M on n=31, 79 vs FFT; elbow `M_min = 8` for (79,29), `C(9)=20 > 0` |
| W16.1 with 0/1 bits | same identity | **T4** | fails: discrepancy `Σ_{s=0}N(k)²` (n=79, M=9: 57 vs 101) |
| W16.1 `C(79) = 600` | | **T4** | true ordered count **486,798** |
| W16.2 (Somos-4/QRT) | `W_{k+2}W_{k−2} = W₂²W_{k+1}W_{k−1} − W₃W_k²`; QRT constant `6x(G)²`; `u_k = x(G)−x(kG)` | **T2** | `test_dynamics.py`: all k on 3 twins + secp256k1 window; constant exact (24, 6, 24) |
| W16.2 (Ward variant) | `W_{a+db}W_{a−db} = …` as separate identity | **T3-note** | same identity as Ward at `(m,n)=(a,db)` (40/40) |
| W16.3 (algebraic Radon `W(T,T^k)`) | vanishes iff `k ≡ ±d` in `F_p[T]/(T^n−1)` | **T2 + T3** | `test_wave21.py`: zeros exactly `{±d}` on (97,79) under the `k·d⁻¹` exponent reading (literal `k·d` vanishes at `{±d⁻¹}`); min nonzero nnz = **72** (log: 78); both vanishings are structural (`+1`: universal commutativity tautology; `−1`: forced by the palindromic `x(P)=x(−P)` symmetry, confirmed with independent random palindromic vectors 3/3, absent for generic ones); construction presumes `d` (circular as a solver) |
| W16.4 (Brill–Noether det / elliptic Cauchy) | `det(L(mO)) = 0 ⟺ Σ P_i = O`; Frobenius Cauchy determinant | **T5-partial** | the Cauchy determinant identity is a standard EDS identity (adjacent to Ward, T2-adjacent); the log's exact runs not reconstructed |

## Wave 17 — Local Shor in `F_n[ε]`, Stange net, anomalous mechanisms

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W17.1 (local Shor) | `d^j ≡ M_j(Φ;G)/M_j(Φ;Q) (mod n)` in the jet ring | **T1 + T2** | the formula is the moment law: `Moments.lean` (`moment_rescale`); twins verified in `test_moments.py`. Its `O(log p)` evaluation on anomalous curves (the `⌊md⁻¹/n⌋` carry analysis) is **T5** |
| W17.1 (μ₃ selection rule) | `M_j(y) ≡ 0 (mod n)` unless `3 | j` | **T2** | `test_reciprocity.py`: `M₁(y) = M₂(y) = 0`, `M₃(y) = −1 ≠ 0` on twins (43,31) and (97,79); mechanism is the `μ₃` index action |
| W17.2 (Stange 2D net) | closed form `W(a,b) ≡ ψ_{a+db}(G)·ψ_d(G)^{ab−b}·ψ_{d+1}(G)^{−ab}`; 2D multipliers `β₁=b(G), β₃=b(Q), β₂² ≡ b(G+Q)/(b(G)b(Q))` | **T5** | the net is adjacent to the verified Ward/Somos machinery, but the log's exact closed form and multiplier identity were not independently reconstructed |
| W17 Test 2 (Smart–Semaev jets) | live anomalous numbers (547, `211`, …) | **T5** | `p`-adic lift pipeline not reconstructed |
| W17 Tests 3–5 | Xedni on function fields; sextic twists; Pollard–Strassen algebraic solver | twists: **T2 with corrections** (see Wave 17 twist table below); others **T5** |

**Six sextic twists of real secp256k1 (T2 with corrections):** orders via
`N(πζ₆^j − 1)`, bit sizes `[256,256,256,257,257,257]`, `n₀ = n` prime,
`g = 3` primitive. Log's factorizations: `j=3` exact; `j=1,2,4,5` and `n+1`
missing factors (see §5-C6 of the paper; `tests/test_curve_structure.py`).

## Wave 18 — Maschke `M₋₁`, centroid shift, coset tower

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W18.1 (M₋₁ isomorphism) | `M₋₁(Φ;P+Q) = M₋₁(Φ;P)+M₋₁(Φ;Q)`; shift theorem | **T1 (moment/coset family) + T2** | `Moments.lean` (`moment_rescale` with `j=0`-adjacent law: exact rescaling `M₋₁(d) = d·M₋₁(1)`); `test_moments.py` (all twins) |
| W18.1 centroid shift | `d = |F|⁻¹Σ_k k(I_F(kG) − I_F(Q+kG))` | **T1 (coset/centroid module) + T2** | `CosetProjection.lean`; `test_moments.py` (`centroid_shift`) |
| W18.2 (2-rectangle tiling) | disjoint rectangles tile `Z/n`; bilinear sums in `O(√n)` | **T5** | tiling structure plausible (Gauss-reduced lattice) but the non-covariance argument is the point; not reconstructed |
| W18.3 (coset tower) | `S_H(Φ;Q) = d·S_H(Φ;G)` for `d ∈ H`; `O(|H|)` recovery; coset obstruction otherwise | **T1 + T2 incl. real curve** | `CosetProjection.lean` (`cosetSum_rescale`); `test_moments.py` (|H| ∈ {4..26} on n=313); **real secp256k1**: `test_real_curve.py` (|H|=149, `d∈H` exact, generic key fails) |
| W18.3 (149-query 256-bit recovery) | recovers a 256-bit key in 149 queries | **T2 with decisive caveat** | true for `d ∈ H₁₄₉` (verified on real curve); a generic key lies in the largest smooth subgroup (`2⁶·3·149·631 ≈ 1.8e7`, cofactor 232 bits) with probability ≈ 2⁻²³²; the log says this itself |
| W18.4 (symmetry of `ψ_n`, Galois `σ_d`) | `h_G = gcd(ψ_n, x^p − x)` CM-symmetric; `d` lives in `σ_d = M_{−3}^{ed}` | **T5** | Newton-sum vanishing (`r ≢ 0 mod 3`) is T2-adjacent via the EDS machinery; the operator identity not reconstructed |
| W18.5 (Kronecker–Hankel duality) | moment sequence Hankel rank = support; roots = discrete logs | **T5** | needs the log's precise moment-generating setup |
| W18 Test 5 | live 149-query recovery | **T2** | reproduced (in the `d ∈ H` regime) on real secp256k1 |

## Wave 19 — Amicable pair, Cheon, projective duality, spin-qubit anatomy

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W19.1 (amicable pair) | `#E(F_p) = n`, `#E(F_n) = p`; `t_p+t_n = 2`; CM exchange | **T2 with correction** | `(907,967)` exact (`test_curve_structure.py`); real curve `[p]P=O` 3/3; correction: primitive cube root is `(√−3−1)/2`, not `√−3` (all exchange claims then verify 5/5) |
| W19.1 (reciprocity) | `(p/n) = (n/p) = +1`; cubic residues; `v₂(m) = 5`, `3 ∤ m` | **T2** | `test_reciprocity.py`: all four Legendre/power conditions verified on real secp256k1, and `v₂(ord_n(p)) = 5`, `3 ∤ ord_n(p)` pinned exactly |
| W19.2 (polar conic) | `[−d/2]G` as the second intersection | **T5** | Fermat–Hesse model of the log not reconstructible exactly |
| W19.2 (8-point Cayley–Bacharach) | linear-time 9th point | **T5** | pipeline not reconstructed |
| W19.3 (Artin–Wedderburn `μ₆`) | immersion degree `m₆ = m/gcd(m,6)` | **T5** | algebraically standard once the `μ₆` action is fixed; the log's Frobenius-orbit rank computations on twins were not reconstructed |
| W19 Test 2 (Cheon) | 115.95 / 114.72 bits via smooth `r∓` | **T2 (arithmetic)** | `test_real_curve.py::test_cheon_profile_matches_log`; caveat: auxiliary oracle `[d^r]G` is CDH-hard |
| W19 Test 4 (10/14-qubit cuts) | entropy ~1.39/0.84/0.51/1.40 b | **T5** | 2-register captured-state tables not reconstructed; the single-register spectra they feed are covered separately (T2, `test_dynamics.py`) |

## Wave 20 — Ω₅₁₂, Mersenne-127, Kitaev register

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W20.1 (Ω₅₁₂) | `Ω = CRT(β,λ)`, `Ω²+Ω+1 ≡ 0 (mod pn)`; geometric = scalar action; mixed torsion kills exactly one factor | **T2** | `test_real_curve.py` (`omega512_crt_check`: 5/5 geometric==scalar, role exchange 3/3) |
| W20.1 (Double-Hensel obstruction) | amicable pair cannot emulate Smart–Semaev | **T5** | `p²n²` lift pipeline not reconstructed |
| W20.2 (Kitaev 1-register) | `|Ψ_{k=1}⟩` reduces `b` to 1 qubit; rank doubles 1→…→127 | **T2** | `test_wave21.py`: ranks exactly `[1,2,4,8,16,32,64,127]` (n=127) and `[1,2,4,8,16,31]` (n=31), i.e. `min(2^k, n)`; unit-amplitude support convention (with `χ₂` amplitudes the ranks differ — documented) |
| W20 Tests 1–3 (Mersenne exhaustive, TTN/PEPS) | rank tables saturate | **T5** | not rerun: the exhaustive-bipartition and TTN/PEPS sweeps were not reconstructed; the related Kitaev rank-doubling is verified separately (T2) |

## Wave 21 — Spinors, NAF–Simon, Zeta cocycle, 1-qubit Parker–Plenio

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W21.1 (cubic 2-descent spinors) | `u(P)² = x(P) − γ`; trilinear lay `u₁u₂u₃ = c + mγ`; Halving isomorphism | **T5-partial** | the halving formula `u = (−x_R²/2y_R, x_R/y_R, 1/y_R)` is standard 2-descent (`√(x−γ)` in `F_p[γ]/(γ³+7)`); the log's runs not reconstructed |
| W21.2 (NAF–Simon) | pure-Clifford `H^⊗14` XOR autocorrelation peaks at masks tied to `Λ_d` vectors: `(32,5) → 0.3378`, `(10,16) → 0.4121`; 3D `(0,2,16) → 0.6344` | **T2 (n=127) / T3 (n=31)** | `test_wave21.py`: n=127 peaks reproduce to ≤8×10⁻⁴ and all hidden relations verify; n=31 peaks 0.3672/0.4453 (2D) and 0.5913 (3D) differ from the log under both padding conventions, relations still verify |
| W21.3 (Zeta cocycle) | `Z(n−1;P+Q) − Z(n−1;P) − Z(n−1;Q) ≡ −(n/2)λ(P,Q)`; anomalous `O(log p)` solver | **T5 / T4-readings** | definition under-specified; the two natural readings (`Σλ(jP,P)` and `Σλ(jP,(j+1)P)`) both fail the cobord law (0/12 each) |
| W21.4 (Parker–Plenio) | 1 clean qubit; noise table 90% → 0% | **T5** | simulation reconstruction not faithful to the log's exact circuit/tomography conventions |
| W21.5 (GL_k wall) | minimal faithful `GL_k(F_p)` representation at `k = ord_n(p)` | **T5-narrative** | consistent with standard field-theoretic facts; the log's companion matrices not re-verified |

## Wave 22 (both responses) — Zeta–Frobenius, NAF tradeoff, foliation, dynatomic

| Item | Claim | Status | Evidence |
|------|-------|--------|----------|
| W22.1 (coboundary kill) | `Z(n−1;P) + Zπ(P) ≡ 0`; infinite `p`-adic rigidity | **T5** | same Zeta-definition problem as W21.3 |
| W22.2 (NAF–Simon vs Sparse-LPN) | `w_min(D) ≈ log₂(2eD·256/w)`; never breaks 256 bits QFT-free | **T5** | combinatorial model not reproduced; the pigeonhole direction is elementary |
| W22 Test 2–3 (spinors `p`-adic; 3D Simon) | 100/100 trilinear; peak 0.6344 | **T5 / T3** | 3D peak measured 0.5913 under the log's relation (T3); `p`-adic spinor lift **T5** |
| W22 Test 4 (foliation on `T²`) | nearest-neighbor arcs never on secret leaf | **T5** | geometric argument (`1 ≪ 16.4`) is sound; the sampling pipeline not reconstructed |
| W22 Test 5 (dynatomic factorization) | `K_G(η)` invariant under `f₋₃, f₂`; divides `Φ₅` | **T5** | `K_G` construction not pinned down (degree `(n−1)/6` confirmed plausible) |

---

## Summary counts (audited items)

| Tier | Count | Notes |
|------|-------|-------|
| T1 (Lean) | 5 theorem families | chord/Kummer; sieve certificate; moment law (+`M₋₁` corollary); coset law; centroid shift |
| T2 (reproduced) | ~26 items | incl. 8 on real secp256k1 or its twin-relevant structure, plus the reciprocity/immersion-degree facts |
| T3 (corrected) | 12 items | C1–C12 in the paper's register |
| T4 (refuted) | 4 items | `C(79)=600`; 0/1-bit energy identity; the "fixed coset value" reading of the outside-H ratio (falsified in review round 1); the "78/79 minimum nnz" reading |
| T5 (not reproducible) | ~25 items | pipeline-specific numerics, Zeta cocycle, `p`-adic objects, ordering/TTN sweeps, Stange net |

The distribution is the paper's point: **every claim with a closed algebraic
statement verified; every claim requiring the log's bespoke pipeline left at
T5**; and the corrections are of the "normalization / missing factor /
pre-selected class / circular construction" kind.

## Adversarial review log

* `docs/review-glm-round1.md` — independent adversarial pass over the Lean
  core and the moments/radon modules (VERDICT: agree-with-fixes).
  Findings F1–F12 were all addressed: `CosetProjection.lean` rebuilt green
  (F1); the false "fixed coset value" claim removed from both docstrings (F2);
  centroid-shift mechanism/wording and input normalization fixed, with an
  exhaustive `n = 7, 11` test recording that the log's asymmetry hypothesis is
  superfluous (F3/F4); negative-control vacuity fixed and the key 73 pinned
  (F5); dead assertion removed (F6); chord-law docstring char-2 note (F8);
  homomorphism→isomorphism wording (F9); stray `Probe.lean` removed (F10);
  non-vacuity guard in the sieve test (F12); `momentMinus1_rescale` added as a
  Lean theorem (Q3 suggestion).
* `docs/review-glm-round2.md` — frozen-tree adversarial pass. **VERDICT:
  agree** (no blockers/majors): all F1–F12 confirmed landed; WHT/substitution
  semantics, Ω₅₁₂, Parseval, bounds and all survivor/entropy tables
  re-derived at an independent codepath. Advisories fixed afterwards: stale
  test counts; a seeded test for the Radon-W vanishing mechanism (B2);
  wave21 noise-floor comment (1/128); the Schmidt n=127 twin switched to the
  log's actual Mersenne curve (`p = 109, b = 11`), which now reproduces the
  log's n=127 entropies 2.77/2.61 exactly; `build_twin`'s order check fixed
  (was vacuous — scalar reduction modulo n); Lean docstring wording.

* DeepSeek worker re-verification (fresh seeds, scratch script, read-only):
  confirmed the Radon-`W` zero pattern `{±1}`, the nnz histogram
  (2 zeros, 8 × 72, 68 × 78), and supplied the mechanism sharpening that the
  `−1` vanishing follows from the palindromic symmetry `x(P)=x(−P)` (folded
  into the W16.3 row above).
