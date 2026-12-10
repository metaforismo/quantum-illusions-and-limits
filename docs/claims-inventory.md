# Claims Inventory — "Illusioni e Limiti Quantistici"

Structured ground-truth map of the source research log (`paper.txt`, plain-text
extraction of a 51-page Gemini research dialogue, 8247 lines) about classical
shortcuts to Shor's algorithm on secp256k1 (and twin CM curves).

**Scope note.** The log gives detailed write-ups for Waves 12–22 and only summary
references to Waves 1–11. Two distinct responses are both labeled "Wave 22"; they
are inventoried as **Wave 22-A** and **Wave 22-B**. Wave 12 labels its tests 1, 3,
4 (no Test 2) while the prose says "4 test"; Wave 17 labels its tests 1, 3, 4, 5
(no Test 2) while the prose says "5 test". Nothing here is judged — only
transcribed. Superscripts are systematically flattened by the PDF extraction (see
§15 Extraction caveats).

---

## 1. Header summary table

| Wave | Headline claim | # labeled theorems | # tests reported | Number range of tests |
|---|---|---|---|---|
| 12 | Rationality of Kum(E×E)/μ3 and linearization of the Shor numerator; exact Regev/HNP–LLL noise threshold | 1 (unnumbered "Teorema geometrico nuovo") | 3 shown (prose says 4) | labeled 1, 3, 4 |
| 13 | 1-bit Radon sieve (query ≈ Pollard Rho) + 4 cross-domain theorems; Stickelberger one-line criterion | 4 | 5 | 1–5 |
| 14 | Magic–Deligne impossibility (Wigner / Clifford+T) + non-abelian affine expander Z/nZ ⋊ ⟨2,−3⟩ | 3 | 5 | 1–5 |
| 15 | Exact bridge Gowers U3 ↔ Magic M2; magic-death noise threshold (re-answers Turn 1) | 3 | 5 | 1–5 |
| 16 | Shor = deterministic Minkowski-injectivity / Λd collision detector (no statistics) | 4 | 5 | 1–5 |
| 17 | Local Shor in Fn[ϵ]/(ϵ³) (no C, no ζn, no Fpm); Stange 2D elliptic net | 1 | 5 claimed (4 labeled) | labeled 1, 3, 4, 5 |
| 18 | Maschke M−1 isomorphism / baricenter shift; live 256-bit key from 149 one-bit queries | 5 | 5 | 1–5 |
| 19 | secp256k1 real is an exact amicable pair (2-cycle, Pasta-like); Artin–Wedderburn μ6 quotient | 3 | 5 | 1–5 |
| 20 | 512-bit self-dual endomorphism Ω512; Kitaev 1-register volume-law wall | 2 | 5 | 1–5 |
| 21 | Cubic 2-descent spinors in Fp³; pure-Clifford Simon (NAF); O(log p) anomalous solver in Fp | 3 | 5 | 1–5 |
| 22-A | Zeta–Frobenius coboundary kill to infinite p-adic precision; GLk(Fp) wall | 1 | 5 | 1–5 |
| 22-B | Zeta cocycle H(P) ≡ 0; NAF–Simon versus Sparse-LPN tradeoff | 2 (22.1 reused, 22.2 new) | 5 | 1–5 |

Totals across these 12 wave blocks: **numbered theorems 30**, plus **1 unnumbered
theorem (Wave 12)** = **31 theorem-labeled items**; **tests described 57** (Wave
12 shows 3 of a claimed 4; Wave 17 shows 4 of a claimed 5). The log's own
cumulative counter reaches **99 parallel tests** after Wave 22 (its counter also
includes Waves 1–11).

---

## 2. Waves 1–11 (summary references only)

Every earlier-wave result explicitly named anywhere in the text, with the numbers
given. No detailed write-ups exist for these waves in this log.

| Wave | Result explicitly named | Quantitative content given |
|---|---|---|
| 1 | Frobenius exact on secp256k1 | π = c + dω ∈ Z[ω] with N(π) = p, N(1 − π) = n (Wave 15 PASS list, "W1") |
| 3 | Dualità Gauss–Deligne & Jacobi–Kummer | "riscrittura classica esatta di Shor con SNR costante per singola frequenza" (Wave 12 map §3) |
| 4 | Ponte di Mellin–Kummer | exact classical rewrite of Shor with constant SNR per single frequency (Wave 12 map) |
| 4 | Teorema Entropia–Deligne (blocks MPS tensor networks) | S_{a|b} = 2 log₂n − O(1), χ_eff = Θ(√n) (Wave 14 recap); also attributed "Wave 4 & 11" |
| 4 | Semaev f4 7-term collapse | f4(e₂,w,U) = 0 verified 10/10 quadruples (Wave 15 PASS list, "W4") |
| 4 | Rational degree-3 endomorphism | [−3] = [2λ + 1] (Wave 15 PASS list, "W4") |
| 4 | Wave-4 Parabolic (u, t) 4-summation form | 3 polynomials, degree max 3 (used as benchmark in Wave 14 Test 5) |
| 5 | y-Semaev CM-quotient | g3(y₁,y₂,y₃) = 0 over 9 CM orbits (Wave 15 PASS list, "W5") |
| 5 | Degree-7 endomorphism | [2 + 3ω] = θ − ϕ2 (Wave 15 PASS list, "W5") |
| 7 | Division-free gauge-invariant oracles | χ₂(N) = χ₂(x_sum) and χ₃(N(y)) = χ₃(y_sum) (Wave 15 PASS list, "W7") |
| 8 | Fermat–Hesse cubic addition law | rank exactly 2 on Fp² = Fp(√−21); compresses Regev's 4D tensor to TT-rank (4, 2, 4) (Wave 12 map §3; Wave 15 PASS list "W8") |
| 8–9 | Cubic Fermat–Hesse immersion on Fp² | "abbatte i ranghi proiettivi di Shor a rango 2 e comprime il tensore 4D di Regev al TT-rank costante (4, 2, 4)" (Wave 12 map §3, item 3) |
| 9 | Torus–Semaev 4-term + one-line collinear law | y₁y₂ + y₂y₃ + y₃y₁ − 21 = 3β_a x₁x₂x₃ (Wave 15 PASS list, "W9") |
| 10 | Parameter-free 6-to-1 dynamics | f_{−3}(η) and f₂(η) (Wave 15 PASS list, "W10"); signature f_{−3}(η) = 1 − 27η²(1 − η) with I4 invariant (superscripts garbled) |
| 10 | Symmetric 4-point invariant | I4 = (σ₃(y) − 21σ₁(y))/3 (all 3 couplings) (Wave 15 PASS list, "W10") |
| 11 | Miraggio di von Neumann (unbalanced 1-bit) | exact proof (to 10⁻¹⁶) that SU(2)/U(3)/USp(4) cohomological rigidity maximizes Shor's internal entanglement (Wave 12 map §2, item 2) |
| 11 | Degree-of-immersion wall broken (Test 2) | small immersion degree m < 10 "rotto in 0.27 ms" (Wave 14 recap; Wave 15 recap) |
| 11 | Carry-free Fp^k extension (Weil descent, Test 3) | resolved live with 9 variables over F133 (Wave 14 recap; Wave 15 recap) |
| 11 | Entropia–Deligne (with Wave 4) | the unbalanced 1-bit also falls into the von Neumann mirage (Wave 14 recap) |

Other structure names from the summaries (no numbers): "12 strutture matematiche";
"Semaev f3/f4/g3/h3/T3"; "surfaces de Kummer"; "Fermat–Hesse di rango 2".

---

## 3. Wave 12

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema geometrico nuovo (unnumbered): "Razionalità di Kum(E × E)/μ3 e Linearizzazione del Numeratore di Shor" | Kum(E×E)/μ3 is birational to P², and the Shor numerator N(P₁,P₂) collapses to a linear expression in s | Kummer surface: w² = (x₁³+b)(x₂³+b), w = y₁y₂. Quotient by CM diagonal μ₃ via invariants t = x₁/x₂, u = x₃². Surface equation (genus 0 conic per t): w² = (t³u+b)(u+b) = t³u² + b(t³+1)u + b², with rational point (u,w) = (0,b). Slicing with line w = su + b (s = (y₁y₂ − b)/x₃²) gives explicit birational parametrization: u(t,s) = x₃² = b·(t³ + 1 − 2s)/(s² − t³); w(t,s) = y₁y₂ = −b·(s − 1)(s − t³)/(s² − t³). Numerator N(P₁,P₂) = 2b + (t²+t)u − 2w factors as N(P₁,P₂) = b·(2s − t² − t)(2s − t³ − 1)/(s² − t³), and dividing by u = x₃² and D = (1 − t)²x₂² collapses the secp256k1 addition law to x(P₁+P₂)/x₂ = (t²+t−2s)/(1−t)². Both identities verified **exact 50/50** on real 256-bit secp256k1. |

### (b) Tests

**Test 1 — Exact Regev / Hidden Number Problem noise threshold via LLL (panel 1).**
Prime order at 28 bits (`n = 268 435 399`, key `d = 123 456 789`); exact LLL solver
(Kannan embedding, dimension m + 2); samples v_i ≡ d·u_i + e_i (mod n) with
|e_i| ≤ ϵn.

| Samples m (lattice dim) | Max noise | Min precision required (bit/sample) | Recovery rate at threshold |
|---|---|---|---|
| 2 (dim 4) | < 2⁻¹⁶ | ≥ 16.0 bit | 0% at 2⁻⁸ |
| 4 (dim 6) | 0.0039 (2⁻⁸) | 8.0 bit | 75% at 2⁻⁸ |
| 6 (dim 8) | 0.0156 (2⁻⁶) | 6.0 bit | 100% at 2⁻⁶ |
| 8 (dim 10) | 0.0312 (2⁻⁵) | 5.0 bit | 100% at 2⁻⁵ |
| 10 (dim 12) | 0.0625 (2⁻⁴) | 4.0 bit | 75% at 2⁻⁴, 100% at 2⁻⁵ |

Conclusion numbers: LLL needs phase bias ≳ 2–4 real bits/sample (ϵ ≤ 0.0625); the
Deligne wall caps any low-degree classical oracle on secp256k1 at spectral bias
≤ 3/√n ≈ 2⁻¹²⁶·⁴ (ϵ ≈ 0.5 − 2⁻¹²⁶·⁴) — "mancano oltre 122 bit" of signal/noise.

**Test 3 — Cross-domain analogy #1: Compressed Sensing (OMP) on 2D Shor (panel 2).**
p = 43, n = 31 (N = n² = 961, k = n − 1 = 30); signal s(a,b) ultra-sparse
(sparsity 1/n) along line v ≡ du (mod n); OMP from M random queries of
x(aG + bQ):

| Random queries M (M/n) | Fraction of grid n² | Frequencies on Shor line | Key d recovery |
|---|---|---|---|
| 20 (0.65n) | 2.1% | 1.2 / 20 | 33.3% |
| 40 (1.29n) | 4.2% | 4.8 / 20 | 100.0% |
| 60 (1.94n) | 6.2% | 16.0 / 20 | 100.0% |
| 80 (2.58n) | 8.3% | 20.0 / 20 | 100.0% |

Conclusion: Candès–Tao–Donoho guarantees exact recovery from M = O(k log N); sharp
transition at M ≈ 1.3n; but k = n nonzero frequencies ⇒ cost O(n log n), worse than
Pollard Rho O(√n).

**Test 4 — Cross-domain analogy #2: Bivariate Coppersmith / LLL on Semaev f3 (panel 3).**
24-bit prime (`p = 16 777 259`); Howgrave–Graham 9×9 lattice; small roots
x₁, x₂ < p^β of f₃(x₁,x₂,x_Q) ≡ 0 (mod p):
- β = 0.10 (X = 5): **100% success** (LLL finds the exact polynomial over Z).
- β ≥ 0.15 (X ≥ 12): **0% success**.
- Bivariate Coppersmith wall: β ≈ 1/8–1/4; existence of a relation P₁+P₂ = −Q with
  x₁,x₂ < p^β needs (p^β)² ≥ p ⇔ β ≥ 0.50. The two regimes never overlap on Fp.

(Test 2 is not described in the text; prose claims "4 test".)

---

## 4. Wave 13

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 13.1 (Tomografia a Raggi X) — 1-bit Radon sieve; query vs time separation | The 2D Shor map is constant along one of n Radon directions, so 1-bit queries certify slopes but cost Θ(n ln n) in time | s(a,b) = LSB(x((a+db)G)) ∈ {0,1} constant along one of n directions. Discordant pairs (s_i ≠ s_j, b_i ≠ b_j) deterministically exclude slope d_ij = −(a_i − a_j)(b_i − b_j)⁻¹ (mod n). ≈ M²/4 discordant pairs; coupon-collector survivors: **E[survivors] = 1 + (n − 1)e^{−M²/(4n)}** ⇒ M_1-bit = Θ(√(n ln n)). 1-bit query cost ≈ Pollard Rho (√(n ln n) versus √n); time cost processing M²/4 pairs is O(n ln n). |
| Teorema 13.2 (Dinamica Algebrica & Stickelberger) — 100% unique preimages + cycle multiplier | f_{−3} is a pure permutation on secp256k1 (0 cocycles), a 3-ary forest on the twist; the discriminant is always a non-square ⇒ exactly 1 Fp root in 100% of points | f_{−3}(η) = 1 − 27η²(1 − η) parameter-free map (superscripts garbled; see caveats). Inverse cubic 27η′³ − 27η′² + (1 − 1/η′) = 0; discriminant simplifies to Δ(η′) = 27⁻¹(1 − 1/η′)²(3 + 1/η′)³ = (−3b)·(3⁴·4 y′³/x′³). Since b = 7 non-square and −3 square, Δ is always a non-square in Fp ⇒ by Stickelberger exactly 1 root in Fp (+2 conjugate in Fp²). Identity (1) membership criterion without b = 7: Legendre (3(η−1)(3η+1) / (−27η(3η−2)) | p) = −1, verified **50/50** on real 256-bit secp256k1 and **2102/2102** on p = 12409; critical points of f′(η) = .../(27η³ − 27η² + 1)² are η = 0 (3-torsion) and η = 2/3 (6-torsion, mapped into the fixed 2-torsion point η = −1/3). Identity (2) cycle-multiplier reciprocity: along a giant cycle of length L where [−3]^L ≡ ±λ^a (mod n), ∏_{i=0}^{L−1} f′_{−3}(η_i) ≡ (2β+1)^L / (±β^a) (mod p); verified on p = 907 (L = 161, observed 798 = predicted 798) and p = 12409 (L = 1051, observed 11863 = predicted 11863). |
| Teorema 13.3 (Teoria dei Codici Algebrici) — direct read of α_d² mod p via Welch–Berlekamp | The leading-coefficient ratio of the Welch–Berlekamp decoder reveals α_d² mod p, recovering ±d from 2N+3 black-box pairs for small Eisenstein-norm keys | x(P) ↦ x(dP) = B(x)/A(x) of degree N = N(α_d); at infinity x([α_d]P) ∼ α_d^{−2}x(P). Decoder (A(x_i)y_i − B(x_i) = 0) ratio: **a_{N−1}/b_N ≡ α_d² ≡ (c₁ + c₂β)² (mod p)**. Recovers ±d from 2N+3 black-box pairs (P_i, dP_i). |
| Teorema 13.4 (Teoria dei Grafi) — Alon–Roichman obstruction on the Schreier graph ⟨f₂, f_{−3}⟩ | The two parameter-free maps generate a connected 4-regular graph on E(Fp)/μ6, but because [2] and [−3] commute it cannot be an expander | 4-regular connected graph on E(Fp)/μ6; abelian subgroup of (Z/nZ)×/μ6 ⇒ by Alon–Roichman the diameter scales as Θ(√M) and the spectral gap 4 − |λ₂| collapses as O(1/√M) → 0. |

### (b) Tests

**Test 1 — 1-bit Radon sieve on n = 313 and n = 967 (panel 1).** 1 bit/query =
LSB(x(aG+bQ)); survivors follow 1 + (n − 1)e^{−M²/(4n)}:

| M/√(n ln n) | n = 313: M | survivors (theory) | recovery | n = 967: M | survivors (theory) | recovery |
|---|---|---|---|---|---|---|
| 0.6 | 25 | 193.0 (190.4) | 0% | 49 | 519.8 (520.3) | 0% |
| 1.4 | 59 | 22.3 (20.4) | 0% | 114 | 36.5 (34.6) | 0% |
| 2.1 | 89 | 2.20 (1.56) | 30.0% | 171 | 1.62 (1.50) | 50.0% |
| 2.4 | 102 | 1.00 (1.08) | 100.0% | 196 | 1.12 (1.05) | 87.5% |
| 2.8 | 119 | 1.00 (1.00) | 100.0% | 228 | 1.00 (1.00) | 100.0% |

**Test 2 — Spectral theory of the 4-regular Schreier graph ⟨f₂, f_{−3}⟩ and cubic preimages.**
- p = 907, n = 967 (161 nodes): connected, diameter 20 (mean 10.48), |λ₂| = 3.962
  (gap 0.038 versus Ramanujan bound 2·3^{1/2} = 3.464); cubic preimages of f_{−3}:
  100.0% at 1 root, 0.0% at 3 roots.
- p = 12409, n = 12613 (2102 nodes): connected, diameter 43 (≈ √2102 = 45.8),
  |λ₂| = 3.996 (gap 0.004 → 0); cubic preimages 100.0% / 0.0%.
- Stickelberger on P¹(Fp): p = 12409, **2102/2102** secp256k1 points have
  (3(η−1)(3η+1)/p) = −1 (with the other 2 cubic twists: total 6204 points with 1
  root, versus 6203 points with +1 of the 3 twists having 0/3 roots).

**Test 3 — Statistical physics / spin glasses: 2D energy landscape on Eisenstein torus (panel 2).**
p = 907, n = 967; radial profile E(d+δ) versus 2D distance ‖δ‖_{Z[ω]}; Simulated
Annealing budget 200 steps ≪ 967, 40 restarts, 4 potentials:
- Ideal funnel control (dist/22): SA finds the key in **100.0%** of cases.
- Four real secp256k1 potentials (Coord |x−x_Q|/p, Genus-2 −C_Q/n, Dynamical
  |η−η_Q|/p, Tropical −v₂(|x−x_Q|)): all show a pure "golf-course" landscape
  (vertical jump 0.0→1.0 already at ‖δ‖ = 1, zero funnel); SA collapses to random
  search (**0%–10%**).
- Rigorous control on apparent +4.2σ: autocorrelation of the Genus-2 −C_Q/n bulk at
  shift +1 gave **+0.135** on p = 907; immediate check on p = 349 gave the opposite
  sign (**−0.102, −1.8σ**); since C_Q(−s) = C_Q(s) is even, the true standard
  deviation is **2/n = 0.0455** (not 1/√n), so +0.135 drops to **2.96σ**, inside the
  max expected over 483 independent shifts (≈ 3.5σ).

**Test 4 — Convex versus algebraic Matrix Completion of the rank-2 Hesse matrix W (panel 3).**
40×40 matrix (1600 entries) containing a hidden collision W_{17,bhit} ≡ 0 (mod 907):
- Algebraic CUR rank-2 completion on Fp: from only **156/1600 entries (9.75%)**
  reconstructs the whole matrix with error exactly 0 and detects the hidden
  collision (**True**).
- Candès–Recht SVT on R (panel 3): on W_Z (full, rank 2): at 40% error drops to
  **0.0034**, at 60% to **0.00000**; on W mod p (reduced): error stays stuck at
  **0.57–0.95** even observing 80% of the matrix.

**Test 5 — Live Welch–Berlekamp / Eisenstein–Padé attack (p = 349, n = 313).**
6 secret keys with increasing Eisenstein norm, giving only black-box pairs (P_i, dP_i):

| Secret key (Norm N = N(α_d)) | 2N+3 | Nullity | α_d² mod 349 | recovered ±d | Exact |
|---|---|---|---|---|---|
| −3 (N = 3) | 9 | 1 | 346 | [116, 197] | Yes |
| 2 + 3λ (N = 7) | 17 | 1 | 12 | [18, 295] | Yes |
| 3 + 4λ (N = 13) | 29 | 1 | 271 | [80, 233] | Yes |
| 3 + 5λ (N = 19) | 41 | 1 | 245 | [134, 179] | Yes |
| 5 + 6λ (N = 31) | 65 | 1 | 125 | [37, 276] | Yes |
| Generic d = 109 (N = 52) | 107 | 1 | 106 | [109, 204] | Yes |

**6/6 keys recovered 100%** reading a_{N−1}/b_N ≡ α_d² (mod p). The attack is
polynomial in N(α_d); it fails on a generic 256-bit key only because
N(α_d) ≈ n/4 ∼ 2²⁵⁴.

---

## 5. Wave 14

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 14.1 — Clifford invariance of Shor's Magic and USp(4) phase law in the 2D space | Shor's 1-bit state equals a Clifford transform of |ψs⟩⊗|+n⟩, so its Mana/M2 equal the single-qudit values; a USp(4) cohomological wall bounds all non-trivial cells | |Ψ_Shor⟩ = CNOT†_d(|ψs⟩⊗|+n⟩), where CNOT_d: |a,b⟩ ↦ |a+db,b⟩ is pure Clifford (magic zero), |ψs⟩ = (1/√n)∑ s(kG)|k⟩. By Clifford invariance, the Gross Wigner Mana M = log₂‖W‖₁ and Stabilizer Rényi Entropy M2 = −log₂((1/n)∑|⟨ψ|D_{q,p}|ψ⟩|⁴) of the 2-qudit state equal the single-qudit's (verified on all 7⁴ = 2401 two-qudit Pauli operators on a non-stabilizer state: error **2.22e-16** on Mana, **1.33e-15** on M2). Inversion symmetry P ↦ −P gives e^{iπpq/n}A(q,p) ∈ R everywhere, shifting kurtosis from M4 = 2 (M2 ≈ log₂n − 1.585) to M4 = 3 (M2 ≈ log₂n − 2.000). USp(4) wall: for q ≠ 0 the Kummer sheaf L_{χ2}(x(P)x(P+qG)) has 4 simple zeros and 2 unramified double poles (S_w = 0 ⇒ dim H¹_c = 4); by Deligne on all n²−1 cells (q,p) ≠ (0,0): **|A_{χ2}(q,p)| ≤ 4√p/n**, **|W_{χ2}(q,p)| ≤ 4√p/n²** (with W(0,0) = 1/n). |
| Teorema 14.2 — Exact analytic lower bounds on Magic and Wigner simulation cost for 256-bit secp256k1 | For every prime p, the Deligne wall plus Parseval plus Hölder/Cauchy–Schwarz force exponential Magic and Wigner cost | **M2(|Ψ_Shor(χ2)⟩) ≥ log₂n − log₂(1 + 16p/n) ≈ log₂n − 4.09 bit**; **M(|Ψ_Shor(χ2)⟩) ≥ log₂(1/n + (n−1)/4√p) ≈ log₂n − 2.00 bit**. On real 256-bit secp256k1 (n ≈ 2²⁵⁶): **M2 ≥ 251.9 bit** (of a theoretical max 255.0 bit) and **M ≥ 126.0 bit**, forcing the Wigner quasi-probability sampler (Pashayan–Wallman–Bartlett) a classical cost ∝ 2^{2M} ≥ 2²⁵² — worse than Pollard Rho. |
| Teorema 14.3 — Non-abelian expansion of the affine graph Z/nZ ⋊ ⟨2, −3⟩ | Adding the additive translation T_G breaks commutativity, collapsing the diameter from Θ(√n) to O(log n) with a non-vanishing spectral gap | Commutator [T_G, M_θ](P) = P + (1 − θ⁻¹)G generates the non-abelian affine group Z/nZ ⋊ ⟨2, θ⟩; the diameter falls from Θ(√n) to **O(log n)** and the spectral gap stays away from zero (Bourgain–Gamburd phenomenon). |

### (b) Tests

**Test 1 — Scaling of Wigner Mana and Stabilizer Rényi Magic M2 on 4 scales (n = 31 → 967) (panel 1).**

| Oracle | n = 31 (M, M2) | n = 313 (M, M2) | n = 967 (M, M2) | Fit M(n) | Fit M2(n) |
|---|---|---|---|---|---|
| Stabilizer ω_n^k | 0.000, 0.000 | 0.000, 0.000 | 0.000, 0.000 | 0 exact | 0 exact |
| Fourier-sparse control | 1.758, 1.573 | 2.395, 1.585 | 2.626, 1.585 | 0.174 log₂n + 0.93 | 0.002 log₂n + 1.57 |
| χ2(x) | 2.205, 3.366 | 3.803, 6.277 | 4.618, 7.926 | 0.489 log₂n − 0.25 | 0.931 log₂n − 1.38 |
| LSB(x) | 2.163, 3.237 | 3.814, 6.287 | 4.633, 7.925 | 0.498 log₂n − 0.31 | 0.947 log₂n − 1.52 |
| χ3(y) [1-trit CM] | 2.056, 2.652 | 3.821, 6.321 | 4.633, 7.924 | 0.518 log₂n − 0.48 | 1.051 log₂n − 2.43 |
| LSB(η) [6-a-1] | 2.023, 2.552 | 3.822, 6.327 | 4.630, 7.911 | — | — |
| Random ±1 (non-even) | 2.134, 3.315 | 3.821, 6.710 | 4.631, 8.325 | (1/2)log₂n − 0.33 | log₂n − 1.585 |

Precision note: n = 967, log₂967 = 9.917; 9.917 − 2.000 = **7.917** versus observed
**7.926 / 7.925 / 7.924 / 7.911** on the four even secp256k1 oracles; 9.917 − 1.585 =
**8.332** versus observed **8.325** for the non-even random vector. (Headline says 4
scales n = 31, 79, 313, 967; only the n = 31, 313, 967 columns are legible — see
caveats.)

**Test 2 — 2D Heisenberg–Weyl phase space USp(4) and analytic lower-bound check (n = 967) (panel 2).**
Over all 934,122 bulk points (q,p) with q ≠ 0:

| Distribution | p/n | M4 | M6 | q99.9 | max n‖A‖ | Deligne wall 4 |
|---|---|---|---|---|---|---|
| χ2(x) [rank-4 sheaf] | 1.000 | 2.979 | 13.66 | 3.082 | 3.543 | 3.874 (respected!) |
| (second row, label garbled) | 0.942 | 2.656 | 11.63 | 3.009 | 3.577 | 3.874 |
| χ3(y) [rank-6 sheaf] | 1.000 | 2.985 | — | 3.260 | 4.347 | exceeds 4 |
| LSB(x) [real gaussian] | 1.000 | 2.982 | 14.79 | 3.290 | 4.663 | exceeds 4 |
| Real gaussian ‖N(0,1)‖ | 1.001 | 3.002 | 14.86 | 3.282 | 4.572 | no wall |
| Teoria Haar USp(4) | (row values partly garbled — see caveats) | | | | | |

Excluding the origin W_{χ2}(0,0) = 1/967 = 0.001034, the Wigner max respects the
USp(4) wall (**max |W|·n^{1.5} = 3.543 < 3.874**), certifying the analytic lower
bounds: Mana CS-LB = **3.133 b** ≤ 4.618 b and M2 Hölder-LB = **6.159 b** ≤ 7.926 b.

**Test 3 — Non-abelian affine Schreier graph versus abelian graph (n = 79 → 3469, 44× growth).**

| Order n (log₂n) | Affine non-abelian diameter | Mean dist. | ‖λ2‖ (Ramanujan = 4.472) | Spectral gap | t_mix | Abelian diameter |
|---|---|---|---|---|---|---|
| 79 (6.30) | 5 | 2.79 | 4.726 | 1.274 | 26 | 5 |
| 313 (8.29) | 7 | 3.84 | 5.001 | 0.999 | 39 | 12 |
| 967 (9.92) | 8 | 4.77 | 5.141 | 0.859 | 47 | 22 |
| 3469 (11.76) | 10 | 5.87 | 5.354 | 0.646 | 69 | 48 |

Conclusion: the non-abelian step collapses the diameter **48 → 10 (≈ 0.85 log₂n)**
and keeps a strong mixing gap (explains the Pollard Rho birthday collision in
O(log n) steps while destroying any local long-range structure).

**Test 4 — Koopman/EDMD linearization (D = 81 Fourier dictionary) (panel 3).**
- Positive control (integrable circle rotation, N = 2102): **80/80** non-trivial
  eigenvalues exactly on the unit circle (max|μ| = 1.0000, med = 1.0000).
- Dynamical map f_{−3}(η) of secp256k1 (N = 2102): **0/80** near the unit circle;
  spectrum collapses into a tiny disk (max|μ| = 0.2095, med = 0.1342).
- Duplication map f₂(η) (N = 2102): **0/80** (max|μ| = 0.1970, med = 0.1366).
- Additive translation T_G (N = 12611): **0/80** (max|μ| = 0.1566, med = 0.0618 —
  all eigenvalues on the real axis by parity of x).

**Test 5 — Gröbner benchmark: rational Kummer (t, s) versus parabolic (u, t) (F101).**
- Wave-4 Parabolic (u, t) (symmetric constraints): **11.01 ms**, 3 polynomials, max
  degree 3 (most compact 4-summation formulation).
- Wave-4 f4 direct 7-term on linear constraints (x₁,x₂,x₃): **220.39 ms**, 3
  polynomials, max degree 12.
- Wave-12 Kummer (t, s, x₂): **676.56 ms**, 10 polynomials, max degree 4 (removing
  the denominator (1 − t)⁴ introduces spurious branches at t = 1).

---

## 6. Wave 15

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 15.1 — Magic death threshold of Shor under noise (closes Turn 1) | Under global depolarizing noise the noisy Shor Wigner function is affine in fidelity; the critical fidelity below which Wigner Mana dies is ≈ 1/(1+4√n) | ρ_γ = F|ψs⟩⟨ψs| + ((1−F)/n)I, F = 1 − γ; W_γ(q,p) = F·W₀(q,p) + (1−F)/n². By Veitch–Ferrie–Gross–Emerson, once W_γ ≥ 0 everywhere (Wigner Mana M(ρ_γ) = 0), the noisy chip is 100% classically simulable in poly time. Applying the Wave-14 USp(4) wall (|W₀| ≤ 4√p/n²): exact critical fidelity **F_crit = 1/(1 + n²|W_min|) ≈ 1/(1 + 4√n)**. Coincidence on real 256-bit secp256k1 (G ≈ 10⁸ logical gates, F = e^{−G·ε_gate}): Shor loses quantum advantage versus Pollard Rho (F < 2⁻¹²⁸) at **ε_gate = 8.87 × 10⁻⁷**; Wigner Mana zeroes identically (F ≤ 1/(4√n) ≈ 2⁻¹³⁰, strictly classical circuit) at **ε_gate = 9.01 × 10⁻⁷**. Current NISQ (ε_gate ∼ 10⁻³) lies three orders of magnitude inside the classical zero-negativity zone. |
| Teorema 15.2 — Exact bridge Additive Combinatorics ⟺ Quantum Magic ⟺ Deligne (U3 ↔ M2) | The Gowers U3 uniformity norm of the oracle equals 2^{−M2/8} of the Shor state; Magic–Deligne becomes a Gowers U3 uniformity theorem | Gowers U3 of s: Z/nZ → T: **‖s‖⁸_{U3} = E_q‖Δ_q s‖⁴_{U2} = (1/n)∑_{q,p}|A_s(q,p)|⁴**, and the last member is identically 2^{−M2(|Ψ_Shor(s)⟩)}. Hence the exact universal identity **‖s‖_{U3} = 2^{−(1/8)M2(|Ψ_Shor(s)⟩)}** ⇔ M2 = −8 log₂‖s‖_{U3}. Consequence: **‖χ2∘x‖_{U3} ≤ ((1 + 16p/n)/n)^{1/8} ≈ 1.425 n^{−1/8}**, excluding any correlation with stabilizer or quadratic-chirp states. |
| Teorema 15.3 — Conservation law of the Sign Problem under importance reweighting | Any positive importance reweighting cannot reduce the Monte-Carlo sign cost below n | In Shor's path integral A(u, du) = (1/n)∑ s(kG)e^{−2πiuk/n}, the mean sign ⟨sgn⟩(u) = |s(u)|/n with exact rms **⟨sgn⟩_rms = 1/√n** (MC cost ∼ ⟨sgn⟩⁻² = n). Under any positive importance reweighting q(k) ≥ 0 (∑q = 1), the apparent gain in ⟨sgn⟩ is exactly offset by the effective sample size **ESS = (n∑q²)⁻¹**: the product **E_u[⟨sgn⟩²_q]·ESS = 1/n** stays rigorously invariant. |

### (b) Tests

**Test 1 — Magic death of Shor under depolarizing noise and phase-jitter (panel 1; scales n = 31 → 967).**

| Scale n | Oracle | Pure Mana (bit) | n²‖W_min‖ | Critical fidelity F_crit (Mana = 0) | F_crit·√n |
|---|---|---|---|---|---|
| 31 | χ2(x) | 2.205 | 11.19 (2.01√n) | 0.08201 | 0.457 |
| 79 | χ2(x) | 2.801 | 31.38 (3.53√n) | 0.03088 | 0.274 |
| 313 | χ2(x) | 3.803 | 64.13 (3.62√n) | 0.01535 | 0.272 |
| 967 | χ2(x) | 4.618 | 105.37 (3.39√n) | 0.00940 | 0.292 |
| 967 | LSB(x) | 4.633 | 145.00 (4.66√n) | 0.00685 | 0.213 |

F_crit·√n pins to the Deligne constant ≈ 1/4. Under local Gaussian phase-jitter on
n = 313 (ρ_jk = ψ_jψ̄_k·e^{−σ²d(j,k)/2}), the Mana falls from **3.803 b (σ = 0)** to
**1.473 b (σ = 0.15)**, **0.101 b (σ = 1.0)**, and dies exactly at **0.000 b (σ = 2.0)**.

**Test 2 — Shor Sign Problem over 3 orders of magnitude and reweighting invariance (panel 2).**
- Exact 1/√n law up to n = 12 613: for χ2(x) and LSB(x), rms⟨sgn⟩ matches 1/√n to 5
  decimals — n = 313: **0.05646 vs 0.05652**; n = 967: **0.03217 vs 0.03216**;
  n = 12613: **0.00890 vs 0.00890** — versus **0.6366** (= 2/π constant) of the
  Fourier-sparse control.
- Positive reweighting on n = 967 (expected MC cost = 967):

| Importance reweighting scheme | ⟨sgn⟩_rms | ESS | Effective MC cost |
|---|---|---|---|
| Uniform standard | 0.03217 | 1.000 | 966.1 |
| Small-x bias: e^{−3x/p} | 0.04166 | 0.595 | 968.8 |
| Polynomial bias: (x/p)² | 0.04191 | 0.589 | 966.1 |
| Mod-p sinusoid: 1 + 0.9 sin(2πx/p) | 0.03873 | 0.690 | 966.6 |

**Test 3 — Gowers U2, U3, U4 norms and full quadratic-chirp spectrum (panel 3; n = 79, p = 97).**

| Sequence (n = 79, p = 97) | Gowers U2 (linear) | Gowers U3 (quadratic) | Gowers U4 (cubic) | Magic M2 (bit) |
|---|---|---|---|---|
| Quadratic chirp ω_n^{k²} | 0.3354 | 1.0000 | 1.0000 | 0.000 |
| Cubic chirp ω_n^{k³} | 0.3983 | 0.6311 | 1.0000 | 5.313 |
| Fourier-sparse control | 0.7599 | 0.8718 | 0.9256 | 1.583 |
| χ2(x) [secp256k1] | 0.3944 | 0.6881 | 0.8424 | 4.315 |
| LSB(x) [secp256k1] | 0.4387 | 0.6836 | 0.8385 | 4.389 |
| χ3(y) [secp256k1] | 0.3823 | 0.6859 | 0.8280 | 4.352 |
| Random ±1 | 0.3790 | 0.6626 | 0.8292 | 4.750 |

The bridge ‖s‖_{U3} = 2^{−M2/8} was verified to **< 1e-13** on all 7 sequences for
n = 31 and n = 79. Full quadratic-chirp / metaplectic spectrum (312 × 313 = 97 656
quadratic phases on n = 313): the quadratic control explodes to **max = 17.692
(= √313)**, while χ2(x) (M4 = 1.996, max = 3.804) and LSB(x) (M4 = 1.994, max =
3.132) are indistinguishable from complex gaussian noise (null E[max] = 3.474).

**Test 4 — Tropical geometry and global lift on an ℓ-adic Tate curve.**
- Newton polytopes: Torus–Semaev T3(e₁,e₂,e₃) = e₁³ + e₂³ − 3e₁e₂e₃ − 3e₁e₂ is a
  single 3D simplex of exact normalized volume **3.0**; y-Semaev g3 has **6
  monomials** (degree 3); the 7-term f4(e₂,w,U) has **7 monomials** (degree 4).
- Explicit global lift E~/Q of secp256k1 (p = 12409) through G = (1, 2692) with split
  multiplicative reduction at ℓ = 23: **v₂₃(Δ) = 10, v₂₃(c₄) = 0, Néron component
  group Φ₂₃ ≅ Z/10Z**. Imposing the Tate condition costs height **log H = 4.18 log p**
  — the same obstruction as the archimedean Xedni height.

**Test 5 — Final live verification on real 256-bit secp256k1 (12/12 PASS in 401.2 ms)** (p = 2²⁵⁶ − 2³² − 977):
- [PASS] W1: Frobenius exact π = c + dω ∈ Z[ω] with N(π) = p, N(1 − π) = n.
- [PASS] W4: 7-term Semaev collapse f4(e₂,w,U) = 0 (10/10 quadruples).
- [PASS] W4: explicit rational degree-3 endomorphism [−3] = [2λ + 1].
- [PASS] W5: y-Semaev CM-quotient g3(y₁,y₂,y₃) = 0 (9 CM orbits).
- [PASS] W5: degree-7 endomorphism [2 + 3ω] = θ − ϕ2.
- [PASS] W7: division-free gauge-invariant oracles χ2(N) = χ2(x_sum) and χ3(N(y)) = χ3(y_sum).
- [PASS] W8: Fermat–Hesse cubic addition law of exact rank 2 on Fp² = Fp(√−21).
- [PASS] W9: one-line collinear identity y₁y₂ + y₂y₃ + y₃y₁ − 21 = 3β_a x₁x₂x₃.
- [PASS] W10: parameter-free 6-to-1 dynamics f_{−3}(η) and f₂(η).
- [PASS] W10: symmetric 4-point invariant I4 = (σ₃(y) − 21σ₁(y))/3 (all 3 couplings).
- [PASS] W12: linear addition law on the rational Kummer surface Kum(E×E)/μ3.
- [PASS] W13: Stickelberger membership criterion without b = 7: (3(η−1)(3η+1)/p) = −1.

---

## 7. Wave 16

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 16.1 — Minkowski injectivity of Shor | Below the lattice's shortest-vector L∞ norm the map (a,b) ↦ aG+bQ is injective, so Shor's constructive interference is literally zero (no collisions) | Λd = {(a,b): a + db ≡ 0 (mod n)}; M_Mink(d) := min_{(a₀,b₀)∈Λd∖{0}} max(|a₀|,|b₀|) ≤ √n. Exact Parseval identities: **E_line(M) = (1/n)∑_{u=0}^{n−1}|Z_M(u,du)|² = ∑ N_M(k)² = M² + C(M)** and **E_off(M) = (1/(n(n−1)))∑_{v≠du}|Z_M(u,v)|² = M² − C(M)/(n(n−1))**, with N_M(k) = #{(a,b)∈[0,M)²: a+db≡k mod n} and C(M) = ∑ N_M(k)(N_M(k)−1). For every M ≤ M_Mink(d): N_M(k) ∈ {0,1}, C(M) ≡ 0, E_line = E_off = M². At M = M_Mink(d)+1 the first colliding pairs appear and E_line/M² makes a sharp deterministic elbow. (E_line identity verified exact against the 2D-FFT to 3.55e-15 for n = 31 and 1.42e-14 for n = 79.) |
| Teorema 16.2 — Integrable systems: elliptic divisibility sequences / Somos-4 | The division polynomials W_k = ψ_k(G) form the τ-function of the bilinear Hirota/Somos-4 integrable system, with an exact conserved QRT Hamiltonian | **W_{k+2}W_{k−2} = W₂²W_{k+1}W_{k−1} − W₃W_k²** for k = 1…n−1, with conserved QRT Hamiltonian **H_QRT(k) := u_k u_{k+1} + W₂²(1/u_k + 1/u_{k+1}) − W₃/(u_k u_{k+1}) = 6x(G)² (mod p)**, where u_k = W_{k−1}W_{k+1}/W_k² = x(G) − x(kG), collapsing to a b=7-independent closed form. Exact quasi-periodicity W_{rn+k} = a(G)^r b(G)^{rk²}W_k (computable in O(log n)); under G ↦ Q = dG: **b(Q) ≡ b(G)^{d²}ψ_d(G)^{−2n} (mod p)**; eliminating ψ_d needs n²A + 2nB = 0, leaving (a(G)²b(G)^{−n})^{A d²/2}, but on every curve with gcd(n, p−1) = 1, **a(G)²b(G)^{−n} ≡ 1 (mod p)** (trivial self-pairing of Tate e_n(G,G)² = 1 in F_p*). Ward bilinear identity: the symmetric product of Shor **W_{a+db}W_{a−db} = W_{a+1}W_{a−1}W_{db}² − W_a²W_{db+1}W_{db−1}** has exact rank 2 on Fp up to 2²⁵⁶ and vanishes if and only if a ≡ ±db (mod n). |
| Teorema 16.3 — Bivariate algebraic Radon in Fp[T]/(Tⁿ − 1) | Bringing the rank-2 Hesse matrix into the formal ring Fp[T₁,T₂]/(T₁ⁿ−1, T₂ⁿ−1), the slope substitution gives a polynomial that vanishes if and only if k ≡ ±d | With A(T) = ∑(x(aG)³ + 28)T^a and A2(T) = ∑x(aG)²T^a, the substitution T₂ = Tᵏ gives **W(T,Tᵏ) = 36(A(T)·A2(T^{kd}) − A2(T)·A(T^{kd}))⁻¹ (mod Tⁿ−1)** which vanishes identically if and only if k ≡ ±d (mod n), without complex numbers or modular carries. |
| Teorema 16.4 — Projective geometry: Brill–Noether and Frobenius elliptic Cauchy determinants | Two determinant formulations of linear degree avoid the 2^{m−2} blow-up of Semaev polynomials | (1) Brill–Noether: **det(L(mO)) = 0** (m×m matrix, rows [1, x_i, y_i, x_i², x_i y_i, …]) iff P₁+⋯+P_m = O — degree only ⌊m/2⌋ in x_i, linear in y_i. (2) Frobenius elliptic Cauchy matrix (1882) via EDS: for every r ≥ 2, **det(W_{u_i+v_j+s}/(W_{u_i+v_j}W_s))_{1≤i,j≤r} ≡ 0 (mod p) ⇔ ∑_{i=1}^r u_i + ∑_{j=1}^r v_j + s ≡ 0 (mod n)**. |

### (b) Tests

**Test 1 — EDS / Somos-4 anatomy and live verification on real 256-bit secp256k1** (binary ladder O(log n) in 147.2 ms):
- a(G)²b(G)^{−n} ≡ 1 (mod p_real): **True**
- reflection law W_{n−1} ≡ −a(G)b(G)^{−1}: **True**
- key transformation law b(Q) ≡ b(G)^{d²}ψ_d(G)^{−2n} (d = 1 234 567): **True**

Twin curves (visible cells; table alignment partly garbled — see caveats):

| Curve (p, n) | Somos-4 | H_QRT = 6x_G² | ord_p(b) | BM on 6n terms (W) | Hankel rank W,W2 | Ward rank W_{a+db}W_{a−db} |
|---|---|---|---|---|---|---|
| (43, 31) | True | 24 = 24 (1 val.) | 29/29, 29/29 | 2/29 | 21 | 94 (saturates 3n) |
| (97, 79) | True | 6 = 6 (1 val.) | 3 | 234 (= 3(n−1)) | 2/50 | 50/50 |
| (349, 313) | True | 24 = 24 (1 val.) | — | 2/50 | — | — |

Mechanism: the Somos-4 recurrence is quadratic, not linear. On (97, 79), where b has
order 3 (full period 3n = 237), Berlekamp–Massey on 6n samples gives exactly
**234 = 3(n − 1)**: bilinear integrability keeps the Hankel rank full and blocks any
linear compression of W_k.

**Test 2 and Test 5 — Minkowski elbow and step-by-step Shor turn-on (panels 1 and 2).**
- Exact identity E_line(M) = M² + C(M) matches the 2D-FFT to **3.55e-15 (n = 31)** and
  **1.42e-14 (n = 79)**.
- Step tracking around M_Mink = 8 for n = 79, d = 29 (shortest vector (−8, 3)):

| Window M (M² pts) | Unique pts | Collisions | C(M) | E_line/M² | Rank x(P) (SNR) | Rank 1-bit LSB (SNR) | Rank 1-bit χ2(x) (SNR) |
|---|---|---|---|---|---|---|---|
| 6 (36) | 36 | 0 | 0 | 1.00000 | 44 (−0.03) | 45 (+0.02) | 66 (+0.05) |
| 8 (= M_Mink) | 41 | 0 | 0 | 1.00000 | 41 (+0.13) | 44 (−0.00) | 47 (−0.03) |
| 9 (= M_Mink+1) | 71 | 20 | 10 | 1.24691 | 4 (+2.48) | 5 (+1.50) | 4 (+1.54) |
| 16 (256) | 76 | 32 | — | 1.48000 | 1 (+3.15) | 1 (+3.08) | 1 (+3.36) |
| ~32 (1024) | 79 | 600 | — | 3.34375 | 1 (+9.98) | 1 (+9.13) | 1 (+14.50) |
| ~79 | 79 | 12276 | — | — | 1 (+28.09) | 1 (+27.08) | 1 (+44.04!) |

(The exact column/row mapping of this table is garbled in the extraction; the numbers
above are the legible values.) Key conclusion: once collisions turn on (M > M_Mink),
the 1-bit oracle χ2(x) beats the full coordinate x(P) in SNR by nearly a factor 1.6
(**+44.04 vs +28.09**), because SU(2) rigidity trims the background tails off the
secret line.

**Test 3 — Symbolic generating function X(T) in F97[T]/(T⁷⁹ − 1) (panel 3).**
- Algebraic Radon W(T,Tᵏ) (panel 3): vanishes exclusively on k ∈ {29, 50} = {±d}
  (nnz = 0), while all other 76 slopes stay full (min nnz = 78/79).
- Algebraic equations and holonomic ODE: no polynomial relation in {T^i X(T)^j}_{i,j≤4}
  (rank 25/25) and no linear ODE in {T^i (T d/dT)^j X(T)}_{i,j≤4} (rank 25/25).
- Frobenius orbit {X(T^p)}: exact rank progression **[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
  12, 13, 13, 13]** — the minimum degree of the unique exact symbolic equation satisfied
  by X(T) is literally the immersion degree m = ord₇₉(97) = **13** (and ≥ 2²³² on real
  secp256k1).

**Test 4 — Brill–Noether determinant and Frobenius elliptic Cauchy matrix.**
- Real 256-bit (secp256k1): Brill–Noether det(L(mO)) = 0 ⇔ ∑P_i = O verified exact for
  m = 3, 4, 5, 6 (True on all four).
- Frobenius elliptic Cauchy on p = 97: det(W_{u_i+v_j+s}/(W_{u_i+v_j}W_s)) = 0 verified
  **14/14 (r = 2), 13/13 (r = 3), 9/9 (r = 4)**.
- Brill–Noether does not beat Semaev in the Gröbner solver (F101): reducing the
  summation degree from 2^{m−2} to ⌊m/2⌋ adds m−1 cubic equations y_i² = x_i³ + 7
  (**1403.9 ms, 14 polynomials**) versus the **969.7 ms** of the univariate f4 of degree
  12; eliminating y_i regenerates the same 2^{m−2} Semaev sign branches.

---

## 8. Wave 17

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 17.1 — Local Shor without C, without ζn, without Fpm | In characteristic n the cyclotomic ring collapses to a single local factor, and discrete moments read the key in one modular division | Changing the coefficient ring from Fp to characteristic n: **Fn[T]/(Tⁿ − 1) = Fn[T]/((T − 1)ⁿ)**. Lifting the values of any observable Φ(P) as integers reduced mod n and defining F_G(T) = ∑_{k=1}^{n−1}Φ(kG)T^k ∈ Fn[T]/((T−1)ⁿ), one has exactly **F_Q(T) = F_G(T^d) (mod (T − 1)ⁿ)**. Setting T = 1 + ϵ (ϵ^e = 0), the chain rule in the local jet of order j produces discrete moments **M_j(Φ;P) := ∑_{k=1}^{n−1} k^j Φ(kP) (mod n)** extracting the key in a single modular division: **d^j ≡ M_j(Φ;G)/M_j(Φ;Q) (mod n)** for any j ≥ 1 with M_j(Φ;G) ≢ 0 (mod n). CM selection rule (μ3): since y(λP) = y(P) exactly, the index change k ↦ λk forces M_j(y;G) ≡ λ^j M_j(y;G) (mod n), so M_j(Φ;G) ≡ 0 (mod n) for every j ≢ 0 (mod 3) for any CM-invariant observable (y, 1-bit sign(y), x + 28, η); the first non-zero jet of y / sign(y) is j = 3 (extracting d³ mod n). Breaking CM invariance with the odd observable xy mod p — or the odd 1-bit oracle ϕ1b(P) = LSB(x)·sign(y) ∈ {−1,+1} — makes the j = 1 jet non-zero and recovers exactly d in one ratio. Applying the local jet to the Wave-16 Hesse Radon polynomial in Fn[ϵ]/(ϵ³): coefficient **[ϵ²]W(1+ϵ, (1+ϵ)^{d²}) ≡ a₀u₂(k²d^{−2} − 1) (mod n)** vanishes only at k ≡ ±d (mod n). |

### (b) Tests

**Test 1 — Local Shor in Fn[ϵ]/(ϵ³) versus Fp[ϵ]/(ϵ²) (panels 1 and 2).**

| Curve (p, n) | Key d | d from x/x | d³ from y | Fp[ϵ]: sign(y) | Fp[ϵ]: ratio | Fn[ϵ]: xy | Fn[ϵ]: 1-bit LSB(x)sgn(y) | Unique Hesse-jet zeros |
|---|---|---|---|---|---|---|---|---|
| (97, 79) | 29 | 29 | 29 | True / True | True / True | [29, 50] | 15 (False) | 73 |
| (349, 313) | 73 | 73 | 73 | True / True | True / True | [73, 240] | 295 (False) | 211 |
| (547, 547) anom. | 211 | 211 | 211 | ZERO (CM!) / True | True / True | [211, 336] | 211 (True) | 137 |
| (907, 967) | 137 | 137 | 137 | True / True | True / True | [137, 830] | 114 (False) | — |

Mechanism facts:
- On non-anomalous curves (n ≠ p) the Fp[ϵ]/(ϵ²) ratio fails completely (**15 ≠ 29,
  295 ≠ 73, 114 ≠ 137**) because of the exponent carry ⌊md^{−1}/n⌋; on the anomalous
  curve (n = p = 547), Fn = Fp coincide and the mod-p ratio recovers exactly
  **211 = 211**.
- On p = 547, β = 40 and λ = 506 ≡ β² (mod 547) live in the same field, creating an
  exact μ3 duality: k²x(kG) transforms by λ²β = β³ ≠ 1 ⇒ **M₂(x) ≡ 0 (mod 547)**
  identically, while M₁(xy) and M₂(x²) survive.
- p-adic Smart–Semaev log φ(P) = t([p]P₀)/p mod p: on the canonical Deuring self-lift
  y² = x³ + 7 (mod 547²) the canonical-lift exception fires, **φ_canon(G) = 0
  identically**; deforming to the non-canonical lift y² = x³ + 547x + 7 (mod 547²),
  φ(Q)/φ(G) recovers **211 in O(log p)** and 12 different generators confirm intrinsic
  constants **M₁(xy;G_i)φ(G_i) ≡ 155, M₂(x²;G_i)φ(G_i)² ≡ 335, M₃(y;G_i)φ(G_i)³ ≡ 484
  (mod 547)**.
- The Fn[ϵ]/(ϵ²) formula still does not break secp256k1 (n ≠ p): the partial-sum cliff
  (panel 2, n = 313, d = 73) shows S_M(G)/S_M(Q) mod n oscillating chaotically up to
  M = n−2 and snapping to the true d = 73 only at the very last term M = n−1.
  Computing M₁(G) mod n in O(log n) is equivalent to possessing an algebraic
  homomorphism φ: E(Fp) → (Fn, +) computable in O(log n) (exists via Hensel for n = p,
  does not exist in Zp for n ≠ p).

**Test 2 (labeled "Punto (b)") — Stange 2D elliptic net W(a,b) for (G, Q).**
- Closed form for Q = dG: **W(a,b) ≡ ψ_{a+db}(G)·ψ_d(G)^{ab−b}·ψ_{d+1}(G)^{−ab}
  (mod p)**. It satisfies the 3-term Hirota recurrence identically (**20/20** on (97,79)
  and on the anomalous (547,547)) and vanishes exactly on the secret Shor lattice:
  W(a,b) = 0 ⇔ a + db ≡ 0 (mod n).
- Sorpresa #3 — exact 2D multiplier identity: the 2D quasi-periodicity multipliers
  (β₁, β₂, β₃) under the shifts (a,b) ↦ (a+n,b), (a,b+n) satisfy **β₁ = b(G), β₃ =
  b(Q), β₂² ≡ b(G+Q)/(b(G)b(Q)) (mod p)** ⇒ **β₁β₃/β₂² ≡ b(G)²b(Q)²/b(G+Q) (mod p)**.
  Verified exact on (97,79), (547,547) and real 256-bit secp256k1; gives non-trivial
  values (**35** on p = 97, **301** on p = 547, a 256-bit integer on real secp256k1).
  Consequently the Weil cross-ratio β₂/β₂′ = 1 is trivial and (β₁,β₂,β₃) are fully
  expressed via b(G), b(Q), b(G+Q), sealing ψ_d(G) inside the power −2n. Additionally
  the 2D matrix W(a,b) has full rank **30/30** on Fp, while the symmetric product
  W(a,b)W(a,−b) collapses to rank exactly **2/30**.

**Test 3 — New geometric viewpoint: Xedni on function fields E/Fp(t).**
- Positive control on F907(t): rational elliptic surface y² = x³ + tx + B(t) (deg Δ = 6)
  specialising to secp256k1 at t = 0 with section P₁(t) = (x_G + t, y_G + t); the doubled
  section [2]P₁(t) at t = 0 returns exactly [2]G (**True**).
- Explicit lift of 2 generic points (G, Q) on F97(t): using the CM cube root β
  (u₂ = βu₁ ⇒ u₂³ = u₁³), lifted (G, Q) in closed form on **30/30** cubic elliptic
  surfaces y² = x³ + a₁tx + (7 + b₁t + b₂t² + b₃t³) specialising to secp256k1 at t = 0.
  Result: **0 global Mordell–Weil relations**. Mechanism: lifting two independent points
  forces generic rank ≥ 2 on the Shioda–Tate lattice; imposing rank 1 via singular fibre
  has a solution only if (G,Q) already satisfy a small-height relation on Fp.

**Test 4 — Radiography of all 6 sextic twists of real 256-bit secp256k1 and Cheon check (panel 3).**
Sextic generator g = 3 mod p_real; checking [n_j]P_j = O on each real curve
y² = x³ + 7·3^j (mod p_real):

| Twist j (b = 7·3^j) | Small factors (< 200k) | Max cofactor (bit) | Prime? | Note |
|---|---|---|---|---|
| j = 0 | {} | 256 bit | Yes | real secp256k1 |
| j = 1 | 2²·3 | 253 bit | No | sextic twist |
| j = 2 | 109903 | 188 bit | Yes | cubic twist |
| j = 3 | 3²·13²·3319·22639 | 220 bit | Yes | quadratic twist |
| j = 4 | 2²·7²·10903 | 180 bit | No | cubic twist |
| j = 5 | 3·199·18979 | 233 bit | No | sextic twist |

Also **n_real + 1 = 2·13·83·45751·P₂₁₁** has a 211-bit prime factor (no Cheon weakness
on n ± 1), and all 6 twists have cofactors ≥ 180 bit: none of the real secp256k1 twists
is smooth or anomalous.

**Test 5 — Point (c): purely algebraic ECDLP solver in Pollard–Strassen style (zero hash table, zero randomness).**
Using only polynomial algebra in Fp[X] in the 6-to-1 coordinate η(P) = x³/(x³ + 28),
with P_baby(X) = ∏_{j=0}^{B}(X − η(jG)) and P_giant(X) = ∏_i(X − η(Q − i(2B+1)G)) via a
subproduct tree and computing gcd_{Fp[X]}(P_baby, P_giant):
- n = 313 (p = 349): deg P_baby = **14**, deg P_giant = **13**, coefficient density
  **100.0%**, deg gcd = **3**, key recovered **d = 73 in 1.06 ms**.
- n = 967 (p = 907): deg P_baby = **23**, deg P_giant = **23**, coefficient density
  **100.0%**, deg gcd = **4**, key recovered **d = 137 in 1.38 ms**.

The 100.0% density shows the exact mechanical limit of point (c): the baby-step
polynomial P_baby(X) admits no sparse representation of degree below O(√n).

---

## 9. Wave 18

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 18.1 — Maschke M_{−1} isomorphism and baricenter-shift theorem | On V = Fn^{E(Fp)∖{O}} the multiplicative group (Z/nZ)× of order n−1 (invertible in Fn) splits V into n−1 one-dimensional eigenspaces; the weight-+1 projection is an exact group isomorphism | G_mult = (Z/nZ)× has order n−1 ≡ −1 (mod n), invertible in Fn, so by Maschke V = ⊕_j V_j with V_j = {f: f(rP) = r^j f(P)}. The weight-+1 projection (V₁, generated by dlog_G) is **M_{−1}(Φ;P) := ∑_{k=1}^{n−1} k^{−1}Φ(kP) (mod n)**, which for any Φ with M_{−1}(Φ;G) ≠ 0 (even one bit) is an exact group isomorphism E(Fp) ≅ (Fn, +): **M_{−1}(P+Q) ≡ M_{−1}(P) + M_{−1}(Q) (mod n)**. Baricenter-shift theorem (cancels M₁(G)): for any asymmetric subset F ⊂ E(Fp) with |F| ≢ 0 (mod n), **d ≡ (1/|F|)∑_k k(I_F(kG) − I_F(Q+kG)) (mod n)**. |
| Teorema 18.2 — Exact 2-rectangle tiling of Z[ω]/(1 − π) and bilinear-covariance obstruction | Given the reduced Gauss basis, the lattice region is a disjoint union of two axis-aligned rectangles tiling Z/nZ, but the Hesse bilinear form is non-covariant under G ↦ Q | Basis v₁ = (u₁,w₁), v₂ = (−u₂,w₂) of Λ = {(a,b): a+bλ ≡ 0 (mod n)} with u₁w₂ + u₂w₁ = n; the region is R₁ = [0,u₁)×[0,w₂), R₂ = [u₁,u₁+u₂)×[0,w₁), tiling all n elements of Z/nZ bijectively via (a,b) ↦ (a+bλ) mod n with sides O(√n) (also on real secp256k1: [2¹²⁹×2¹²⁸] ⊔ [2¹²⁶×2¹²⁶]). On R₁⊔R₂ any separable rank-2 bilinear form like W_Hesse(aG,bλG) sums in O(√n) by splitting into 1D sums; but W_Hesse(aQ,bλQ) depends on the pair (aQ,bλQ), not on the sum (a+bλ)Q. Under G ↦ Q = dG the coordinates (a,b) mix non-covariantly, breaking the ratio M₁(G)/M₁(Q) = d. |
| Teorema 18.3 — Subgroup–coset tower S_H and multiplicative Pohlig–Hellman obstruction | The partial sum over a subgroup H projects Φ onto the coset eigenspaces; if d ∈ H it recovers d, but concatenating subgroups needs CDH | For every subgroup H ≤ Fn* of order m | (n−1), **S_H(Φ;P) := ∑_{h∈H} h^{−1}Φ(hP) (mod n)** is computed in O(|H|) ops, projecting Φ onto ⊕_{j≡1 (mod m)} V_j: if d ∈ H then **S_H(Φ;Q) ≡ d·S_H(Φ;G) (mod n)** (instant recovery in O(|H|)); if d ∉ H, dH lives in a distinct coset of Fn*/H with independent value, and concatenating subgroups Pohlig–Hellman style would require computing [d^m]G from (G,[d]G) — exactly CDH. |
| Teorema 18.4 — Symmetry obstruction on ψn(x) and Galois operator σ_d = M_{−3}^{e_d} | The kernel polynomial h_G(x) = gcd(ψn, x^p − x) lives in Fp[x³] and is identical for G and Q; the key lives entirely in a Galois automorphism | h_G(x) = ∏_{k=1}^{(n−1)/2}(x − x(kG)) ∈ Fp[x] satisfies **h_G(x) = gcd(ψn(x), x^p − x) ∈ Fp[x³]** (only powers of x³ by CM μ3 symmetry, and its Newton sums p_r = ∑x(kG)^r mod p vanish identically for every r ≢ 0 (mod 3)). Because h_G depends only on the unordered set {x(kG)} it is identical for G and Q = dG; the key d lives entirely in the Galois automorphism σ_d of A = Fp[x]/(h_G(x)), equal to the exact power **σ_d = M_{−3}^{e_d}** of the rational operator [−3]. |
| Teorema 18.5 — Kronecker–Hankel duality in Fn and zero algebraic entropy (QRT) | Over the full moment sequence the Hankel/Berlekamp–Massey rank equals |supp(Φ)|, and the minimal polynomial's roots are the discrete logs | With the full moment sequence **m_j(G) = ∑_{k=1}^{n−1} k^j Φ(kG) (mod n)** (and m_j(Q) ≡ d^{−j}m_j(G) (mod n)), the generating function **M_G(Z) = ∑_{k=1}^{n−1} Φ(kG)/(1 − kZ)** has Hankel/Berlekamp–Massey rank exactly **|supp(Φ)|** (and (n−1)/2 on the odd moments m_{2r+1} for odd functions). The roots of the Berlekamp–Massey minimal polynomial are literally the discrete logs {k_P: P ∈ supp(Φ)}. |

### (b) Tests

**Test 1 — Maschke M_{−1}, baricenter, 2-rectangle tiling and coset tower (panel 1).**
- M_{−1}(P+Q) ≡ M_{−1}(P) + M_{−1}(Q) (mod 313): verified **50/50** for Φ = xy mod p
  and **50/50** for the 1-bit oracle LSB(x)·sign(y).
- Baricenter-shift theorem (asymmetric 1-bit subset |F| = 79): recovers exactly
  **d = 73 (True)**.
- 2-rectangle tiling (panel 1):

| Curve | Tiling R₁⊔R₂ | Exact area | R₁⊔R₂ (secp256k1) | Bilinear ratio O(√n) (W_Hesse) | M₁ 2D = n exact |
|---|---|---|---|---|---|
| (97, 79) (d = 29) | [24×3] ⊔ [7×1] | 79 | Yes | 66 (False: non-covariant) | — |
| (349, 313) (d = 73) | [99×3] ⊔ [16×1] | 313 | Yes | 20 (False) | — |
| (907, 967) (d = 137) | [34×27] ⊔ [7×7] | 967 | Yes | 778 (False) | — |
| real secp256k1 256b | [129b×128b] ⊔ [126b×126b] | n_real (True) | — | — | — |

- Coset tower S_H(xy;P) on n = 313 (312 = 2³·3·13): for all subgroups |H| ∈ {4, 6, 8,
  12, 13, 24, 26}, when d ∈ H the ratio S_H(Q)/S_H(G) recovers exactly d (**True on
  7/7**); for d = 73 ∉ H it fails **7/7** by coset separation.

**Test 2 — Kernel polynomial h_G(x) = gcd(ψn, x^p − x), Newton sums and Galois operator.**
- Bug caught and corrected in the ψ_{2m} recurrence (a surplus 1/2 factor, already
  absorbed in ψ₂ = 2y), flagged by assert False. After the fix:
- On (p = 43, n = 31) (deg ψ₃₁ = 480, deg h_G = 15): gcd_{F43}(ψ₃₁(x), x⁴³ − x) == h_G(x):
  **True exact** (simple roots, remainder 0); explicit **h_G(x) on F43:
  x¹⁵ + 14x¹² − 8x⁹ + 8x⁶ + 21x³ − 8** (only powers of x³).
- Newton sums on (97, 79): p_r = 0 for all r ≢ 0 (mod 3) (p₁ = p₂ = p₄ = p₅ = p₇ = p₈ =
  0), non-zero only for r = [3, 6, 9, 12, 15] (**p₃ = 46, p₆ = 48, p₉ = 20**).
- Operator identity on F97[x]/(h_G): σ₂₉ == M_{−3}^{22} verified as an exact 39×39
  matrix equality (**EXACT = True**).

**Test 3 — Kronecker–Hankel duality on the moment sequence {m_j(G)} in F79 (panel 3).**
- Scaling law **m_j(Q) ≡ d^{−j}m_j(G) (mod 79)**: verified on all **78/78** moments.
- Exact discrete-log recovery via Berlekamp–Massey:

| Observable Φ on n = 79 | Exact ‖supp(Φ)‖ | BM rank | Roots of C(Z) = exact DLOG of all points? |
|---|---|---|---|
| Sparse indicator R = 4 | 4 | 4 | Yes (4/4 exact) |
| Sparse indicator R = 8 | 8 | 8 | Yes (8/8 exact) |
| Sparse indicator R = 16 | 16 | 16 | Yes (16/16 exact) |
| 1-bit odd ϕ1b (subsequence m_{2r+1}) | 39 pairs | 39/39 | (all even moments = 0, full rank on k²) |

**Test 4 — Zero QRT algebraic entropy and discovery of the amicable pair (907, 967) (panel 2).**
- Rational symbolic degrees (panel 2): the QRT Somos-4 map of secp256k1 grows only
  quadratically (**[1, 1, 3, 5, 7, 11, 17, 23]**, algebraic entropy **h_alg = 0** by
  singularity confinement), while a +1 perturbation to the denominator explodes
  exponentially (**[1, 1, 3, 6, 12, 24]**, **h_alg = ln 2**).
- Dual curve E(Fn): y² = x³ + 7 (mod n): on the twin pair (p = 907, n = 967) an exact
  Silverman–Stange amicable pair was found live: **#E(F907) = 967** and **#E(F967) =
  907** (traces **t(E/F907) = −59, t(E/F967) = +61**, length-2 cycle of the elliptic
  aliquot sequence). On real secp256k1, **n_real ≡ 7 (mod 9)** and **(7/n_real) = −1**
  exactly like p_real.

**Test 5 — Live recovery of a 256-bit secret key on real secp256k1 with only 149 one-bit queries.**
Testing Teorema 18.3 directly on real secp256k1 for a full 256-bit secret key
`d = g₁₄₉⁴² ∈ H₁₄₉ ≤ F_{n_real}*`: using only the bit ϕ1b(P) = LSB(x)·sign(y) ∈ {−1,+1}
and the single formula **S_{H149}(ϕ1b;Q)/S_{H149}(ϕ1b;G) (mod n_real)**, the exact 256-bit
key was recovered **100% in 6.66 s with only 149 one-bit queries** (and in **1.34 ms with
13 queries** for H₁₃ on n = 313). Mechanism: on real secp256k1 the largest smooth subgroup
of F_{n_real}* has order **2⁶·3·149·631 ≈ 1.8 × 10⁷** (versus the 232-bit cofactor C₂₃₂).

---

## 10. Wave 19

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 19.1 — Amicable auto-duality and exact CM reciprocity of real secp256k1 | The dual curve E_dual: y² = x³ + 7 (mod n_real) has order exactly p_real, forming a length-2 (Pasta-like) amicable cycle with exact CM-parameter swap and perfect quadratic/cubic reciprocity | (1) Exact length-2 cycle (Silverman–Stange amicable pair) simultaneously: **#E(F_{p_real}) = n_real** and **#E(F_{n_real}) = p_real** (verified 10/10 independent points: [p_real − 1]P = −P and [p_real]P = O on y² = x³ + 7 mod n_real), with traces **t_p + t_n = 2** (the property of curve cycles used in recursive ZK-SNARKs, like Pasta / Pallas–Vesta). (2) Exact CM-parameter exchange (β, λ): on E(F_{n_real}) the geometric endomorphism (x,y) ↦ (λ_real·x mod n_real, y) coincides exactly with scalar multiplication **[β_real]P** (True at 256 bit); the two parameters (β,λ) literally swap roles through the CRT ring Z[ω]/(π_p(1 − π_p)) ≅ Fp × Fn. (3) Perfect quadratic and cubic reciprocity: **(p_real/n_real) = (n_real/p_real) = +1**, and **p_real^{(n_real−1)/3} ≡ 1 (mod n_real), n_real^{(p_real−1)/3} ≡ 1 (mod p_real)**. Consequence: 3 does not divide the immersion degree m_real = ord_{n_real}(p_real) and its 2-adic valuation drops to **v₂(m_real) = 5 < 6**. |
| Teorema 19.2 (Dualità Proiettiva) — Halving via polar conic and 8-point Cayley–Bacharach linear addition | A polar conic of the public key meets the curve exactly at Q and at −[2⁻¹]G; and 8 points determine a unique cubic whose Vieta step extracts the 9th base point with no elliptic addition | (1) Polar conic of the Fermat–Hesse cubic U³ + V³ = (36/α)W³: the polar conic of Q = (U₀:V₀:W₀) has diagonal Hessian matrix **P_Q: U₀U² + V₀V² − (α/36)W₀W² = 0**. Its intersection P_Q ∩ C is Q (multiplicity 2) plus points R with 2R + Q = O; since secp256k1 has odd prime order, the only Fp-rational point distinct from Q on P_Q ∩ C is exactly **R = [−d/2]G** (verified exact on p = 907 and on real 256-bit secp256k1). (2) 8-point Cayley–Bacharach linear addition (zero elliptic additions!): 8 points P₁,…,P₈ determine a unique f(x,y) = A(x) + yB(x) ∈ L(9O) (deg A ≤ 4, deg B ≤ 3) by solving a single 8×9 linear system over Fp. Eliminating y via A(x)² − (x³+7)B(x)² = 0 (degree 9), Vieta gives the 9th base point **P₉ = −(P₁+⋯+P₈)** in one line: **x(P₉) ≡ (a₄² − 2b₃b₂)/b₃² − ∑_{i=1}^8 x(P_i) (mod p)**, **y(P₉) ≡ −A(x₉)/B(x₉) (mod p)**. Verified exact live on real 256-bit secp256k1 in 0.71 ms. |
| Teorema 19.3 (Teoria delle Rappresentazioni) — Artin–Wedderburn decomposition of Fp[E(Fp) ⋊ μ6] | In the non-abelian semidirect product, the non-DC part of the group algebra splits into M₆(F_{p^{m6}}) blocks where the field degree shrinks from m to m/gcd(m,6) | In the non-abelian semidirect product E(Fp) ⋊ μ6, the non-DC part of the group algebra decomposes into matrix blocks M₆(F_{p^{m6}}) with **m₆ = ord_n(p⁶) = m/gcd(m, 6)**. The Frobenius orbit of the 6-to-1 generating function η(T) = ∑ η(kG)T^k ∈ Fp[T]/(Tⁿ − 1) has exact rank m₆ (not m). |

### (b) Tests

**Test 1 — Amicable reciprocity on (907, 967) and on real secp256k1.**
- Real 256-bit secp256k1: associato j = 0, **amicable = True**, t_p + t_dual = 2,
  **#E(F_{n_real}) = p_real** (256-bit prime, 10/10 points verified), exact CM swap
  λ_r ↔ β_r.
- Amicable pair (907, 967): t_p + t_n = 2, CRT order **p·n = 877 069**; since
  ∑_{k=1}^{n−1}x(kG) ≡ 0 (mod p) and #E(Fn) = p, the cross sum ∑_{k=1}^{n−1}[x(kG)]G_dual
  vanishes identically in E(Fn). Mechanical limit: even in an exact amicable pair the two
  group structures live in orthogonal factors of the direct product Fp × Fn with no
  algebraic cross-homomorphism.

**Test 2 — Live Cheon algorithm (with auxiliary input [dʳ]G) (panel 1; all exact = True).**

| Curve (p, n) | Barrier √n | Divisor r | (n−1) | Cheon live (ops) | Theory n/r + √r | Speedup on √n |
|---|---|---|---|---|---|---|
| (349, 313) | 17.7 | 13 | 13 | 8.5 | 1.36× | |
| (907, 967) | 31.1 | 23 | 20 | 11.3 | 1.55× | |
| (12409, 12613) | 112.3 | 1051 | 46 | 35.9 | 2.44× | |

(Column association of the two rightmost columns is garbled; raw values above are from
the source.) Exact profile on real 256-bit secp256k1: with max smooth divisors **r− =
2⁶·3·149·631 ≈ 2²⁴·¹** (on n−1) and **r+ = 2·13·83·45751 ≈ 2²⁶·⁶** (on n+1), given an
auxiliary oracle [d^r]G, Cheon would reduce secp256k1 security from 128 bit to **115.95
bit** (via n−1) or **114.72 bit** (via n+1). Without [d^r]G, computing even [d²]G from
(G,[d]G) is exactly CDH.

**Test 3 — Live projective duality and Cayley–Bacharach at 256 bit.**
- Polar conic P_Q ∩ C: verified **(True, True, True)** (vanishes on Q and on [−d/2]G, not
  on [−d/2]G + G) both on p = 907 and on real 256-bit secp256k1.
- 8-point Cayley–Bacharach linear addition: recovers exactly −(P₁+⋯+P₈) on real 256-bit
  secp256k1 in **0.71 ms** without a single elliptic addition.

**Test 4 — Bit-per-bit anatomy of Shor on 10 qubit (n = 31) and 14 qubit (n = 67): a visual effect unmasked by hand (panel 2).**
All 9 bipartite cuts of Shor's 10-qubit chain on n = 31 across 6 qubit orderings:

| Qubit ordering (oracle χ2(x)) | n = 31 (10q): S_max (χ_eff, rank) | n = 67 (14q): S_max (χ_eff, rank) | ΔS observed (versus log₂(67/31) = 1.112 b) |
|---|---|---|---|
| MSB-block (a | b) | 4.091 b (17.04, rk = 31) | 5.483 b (44.72, rk = 67) | +1.392 b |
| Interleaved MSB | 3.766 b (13.60, rk = 27) | 4.609 b (24.40, rk = 41) | +0.843 b |
| Interleaved LSB | 3.532 b (11.57, rk = 23) | 4.040 b (16.45, rk = 30) | +0.508 b! |
| Gray Interleaved | 3.481 b (11.17, rk = 21) | 4.881 b (29.46, rk = 45) | +1.399 b |

Mechanical analysis: on n = 31 = 2⁵ − 1 (no padding waste) the central Interleaved LSB
cut splits the low bits (a_lo ∈ [0,8), b_lo ∈ [0,4)) from the high bits (a_hi ∈ [0,4),
b_hi ∈ [0,8)); a + db (mod n) splits as L(a_lo,b_lo) + R(a_hi,b_hi) (mod n), and for
internal collisions of the 4×8 sub-lattice the number of distinct R values falls to the
occupancy factor **(1 − 1/e)n ≈ 0.632n (23 instead of 31)**, reducing entropy by a
constant **−log₂(1 − 1/e) ≈ 0.66 bit**. On n = 67 the extra drop (rk = 30 instead of 67,
ΔS = +0.508 b) is a power-of-2 edge effect: 67 is just above 2⁶ = 64, so the 7th bit
a₆,b₆ is 1 only on 3/67 indices and the high bits (a_hi,b_hi) have only 4×8 = 32 active
pairs instead of 67. On a prime near 2⁷ − 1 the rank returns to ≈ 0.632n: Interleaved LSB
is the strictly optimal qubit ordering for simulating Shor via MPS (**saves ∼ 37%** on
Schmidt rank versus a|b) but always scales as Θ(√n).

**Test 5 — Non-abelian Artin–Wedderburn decomposition (panel 3).**
- Exact check of the Frobenius-orbit rank of η(T) equal to m₆ = m/gcd(m,6):
  - (43, 31): m = 30 → m₆ = 5 (rank 5, 1 block M₆(F_{43⁵}));
  - (97, 79): m = 13 → m₆ = 13 (rank 13, 1 block M₆(F_{97¹³}));
  - (349, 313): m = 26 → m₆ = 13 (rank 13, 4 blocks M₆(F_{349¹³}));
  - (907, 967): m = 966 → m₆ = 161 (1 block M₆(F_{907¹⁶¹})).
- Real 256-bit secp256k1: since 3 ∤ m_real (from the cubic reciprocity in Test 1) and
  v₂(m_real) = 5, gcd(m_real, 6) = 2: passing to the non-abelian quotient E/μ6 halves the
  immersion-field degree by exactly a factor 2 (leaving it still ≥ 2²³¹).

---

## 11. Wave 20

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 20.1 — Self-dual endomorphism Ω512 on E(Z/(p_real·n_real)Z) | The CRT combination of the two exchanged CM parameters is a single 512-bit integer satisfying the CM relation and acting on points by scalar multiplication | On the exact amicable pair (with (β,λ) swapping between the two curves), the CRT combination modulo M = p_real·n_real (512 bit): **Ω512 := CRT(β_real mod p_real, λ_real mod n_real) ∈ Z/(p_real·n_real)Z** satisfies simultaneously **Ω512² + Ω512 + 1 ≡ 0 (mod p_real·n_real)**, and on every point (x,y) ∈ E(Z/(p_real·n_real)Z) the geometric action on coordinates coincides with scalar multiplication by the same integer: **(Ω512·x mod p_real·n_real, y) = [Ω512](x, y)**. Also the real generator G_x of secp256k1 satisfies **(G_x³ + 7 / n_real) = +1**, so G_x defines a rational point on both curves of the cycle, generating the shared canonical point **G_shared = (G_x, CRT(G_y, y_dual(G_x))) ∈ E(Z/(p_real·n_real)Z)**. |
| Teorema 20.2 — Kitaev reduction to a single qubit in |b⟩ and volume-law wall of the single register |ψs⟩ | Replacing the 256-qubit |b⟩ register with one qubit leaves the key phase intact (χ_{a|b} = 2), yet the base register |ψs⟩ alone is already maximally entangled through its central bit | With b ∈ {0,1} (a single controlled addition +Q): **|Ψ_{k=1}⟩ = (1/√2)(|ψs⟩|0⟩ + X^{−d}|ψs⟩|1⟩)**, |ψs⟩ = (1/√n)∑_{a=0}^{n−1}s(aG)|a⟩. (1) Entanglement between a and b reduced to 1 bit (**χ_{a|b} = 2**), yet applying QFTa to |a⟩ alone leaves |b⟩ in (1/√2)(|0⟩ + e^{2πiud/n}|1⟩) for every u ≠ 0 (verified on n = 127 over all 126 frequencies: max error **|f₁/f₀ − e^{2πiud/n}| = 7.02 × 10⁻¹⁴**). Turning on bits b₀,…,b₆ one at a time doubles the a–b rank exactly at each single controlled gate: **1 → 2 → 4 → 8 → 16 → 32 → 64 → 127**. (2) The single register |ψs⟩ alone (not even touching Q or b) is already maximally entangled through its own central bit a_hi|a_lo (verified over 3 orders of magnitude, 5 to 14 qubit). |

### (b) Tests

**Test 1 and Test 5 (Idea A) — Self-dual 512-bit geometry and Double-Hensel obstruction.**
- Live 512-bit check (secp256k1 ↔ secq256k1): (Ω512·x, y) = [Ω512](x,y) verified on
  **5/5 CRT independent points (in 17 ms)**, and the mixed torsion projections
  [n_real]G_shared and [p_real]G_shared annihilate exactly and selectively one single
  factor ((True, True)).
- Double-Hensel on 907·967 modulo p²n²: lifting (G_crt, Q_crt) modulo p²n² both on the
  canonical model (a = 0) and the non-canonical model (a = pn), multiplying by N = pn
  annihilates both formal factors at once (**[pn]P ≡ O (mod p²n²): True**). But projecting
  to the single factor [n]P mod p², the formal-group coordinate t_p is not a homomorphism
  (t_p(2G) ≠ 2·t_p(G) in both models, and **t_p(Q)/t_p(G) gives 91 or 151 instead of
  137**). Mechanism: in the single factor Z/p²Z the group order is n ≠ p, so t_p only
  measures the arbitrary Hensel-lift discrepancy.
- Hesse rank 2 on the composite ring Z/(pn)Z and simultaneous Xedni (Test 5): the Hesse
  matrix **W_{a,b} = 36((x_a³+28)x_b² − x_a²(x_b³+28))** keeps rank exactly 2 also on the
  composite ring Z/(907·967)Z (exact CUR reconstruction True on the whole 25×25 from only
  2 rows + 2 columns), and its zero divisors extract the factors selectively: collision
  only mod p ⇒ **gcd(W, pn) = 907**, only mod n ⇒ **967**, simultaneous ⇒ **877 069**.
  Lifting simultaneously over Q modulo p·n (52 shared consecutive pairs) doubles the
  Xedni height penalty: from **2.41 log p** (single mod p) to **4.31 log p**.

**Test 2 (Idea B) — Mersenne-31/Mersenne-127 zero-padding exhaustive search, d = 1 versus d = 53 (panel 1).**
- All 126 bipartitions 5|5 on n = 31 (no sampling, 100% exact search): for χ2(x) the
  entropy of ALL 126 possible partitions of the 10 qubits falls in the narrow interval
  **[3.429, 4.091] bit** (rk = 23..31; for LSB(x): global min 3.472 b, rk = 25). No hidden
  qubit permutation compresses the entanglement.
- Mersenne-127 (14 qubit, zero padding):

| Secret key on Mersenne n = 127 | MSB-block (a \| b) | Interleaved MSB | Interleaved LSB | Gray Interleaved |
|---|---|---|---|---|
| d = 1 (pure binary adder a + b) | 6.410 b (rk = 127) | 3.898 b (rk = 38) | 3.898 b (rk = 38) | — |
| d = 2 (shifted adder a + 2b) | 6.410 b (rk = 127) | 4.661 b (rk = 51) | 3.829 b (rk = 38) | — |
| d = λ (CM endomorphism) | 6.410 b (rk = 127) | 5.816 b (rk = 96) | 6.076 b (rk = 118) | — |
| d = 53 (generic key, χ2) | 6.410 b (rk = 127) | 5.917 b (rk = 108) | 5.989 b (rk = 111) | 5.587 b (rk = 76) |
| d = 53 (generic key, LSB(x)) | 6.115 b (rk = 127) | 5.691 b (rk = 108) | 5.770 b (rk = 112) | — |

Mechanism: for d = 1 the high and low bits of a, b couple only through 1 local carry bit,
and the right partial sums (16a_hi + 8b_hi) mod 127 take only **30 distinct values**
(rk = 38, almost 4× smaller than 127). For generic d (= 53), multiplying b by d mixes all
bits of b into all positions of a: right occupation rises to **101 distinct values**, and
Interleaved LSB jumps from 3.532 b (n = 31) to **5.989 b (n = 127, ΔS = +2.457 bit >
log₂(127/31) = 2.034 bit)**, confirming the n = 67 drop (Wave 19) was a padding effect and
Interleaved LSB stays volume-law Θ(n).

**Test 3 (Idea B) — Binary Tree Tensor Network (TTN) and 2D PEPS scale on Mersenne-127 (panel 2).**

| State on Mersenne n = 127 (14 qubit) | Level 1 (max 4) | Level 2 (max 16) | TTN root (max 64) | 2D PEPS vertical-cut ranks |
|---|---|---|---|---|
| Generic d = 53 (secp M-127) | 2.00 b (rk = 4) | 3.97 b (rk = 16) | 5.68 b (rk = 64) | [4, 16, 64, 64, 16, 4] (100% SATURATED!) |
| Trivial adder d = 1 | 1.53 b (rk = 4) | 2.68 b (rk = 12) | 3.46 b (rk = 28) | [4, 12, 28, 28, 12, 4] |
| Fourier-sparse control (d = 53) | 1.60 b (rk = 4) | 2.09 b (rk = 16) | 2.27 b (rk = 64) | S = [0.79, 1.72, 2.23, 2.27, 1.99, 1.07] b |

On the generic key, neither the Binary TTN nor the 2D PEPS saves a single bond-dimension
state: every single tree level hits the theoretical maximum (4/4, 16/16, 64/64).

**Test 4 (Idea B / Kitaev) — 1-register |Ψ_{k=1}⟩ volume-law wall (panel 3).**
- Cannot simulate |Ψ_{k=1}⟩ classically despite χ_{a|b} = 2, because the single register
  |ψs⟩ alone is already maximally entangled through its central bit:

| Single register |ψs⟩ (n, qubit) | Central cut | Max non-zero rank | χ2(x): S_mid (rank) | LSB(x): S_mid (rank) | Sparse control |
|---|---|---|---|---|---|
| n = 31 (5 qubit) | 2\|3 | 4 | 1.40 b (4/4) | 1.84 b (4/4) | 0.15 b (rk = 2) |
| n = 127 (7 qubit) | 3\|4 | 8 | 2.77 b (8/8) | 2.61 b (8/8) | 0.06 b (rk = 2) |
| n = 967 (10 qubit) | 5\|5 | 31 | 4.22 b (31/31) | 4.24 b (31/31) | 0.41 b (rk = 4) |
| n = 12 613 (14 qubit) | 7\|7 | 99 | 6.08 b (99/99!) | 6.08 b (99/99!) | 0.13 b (rk = 4) |

Fit over 3 orders of magnitude: **S_mid(|ψs⟩) = 0.53 log₂n − 1.09** for χ2(x) and
**0.50 log₂n − 0.73** for LSB(x), with **100.0% of non-zero rows linearly independent
(99/99 on n = 12 613!)**, versus 0.06–0.41 b for the Fourier-sparse control.

---

## 12. Wave 21

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 21.1 — Halving isomorphism, exact trilinear law and second rank-2 Shor matrix | The canonical cubic spinor u(P) ∈ Fp³ encodes the halved point and obeys an ambiguity-free trilinear group law | On real secp256k1, −7 is a non-cube mod p, so the 2-torsion points (x³ + 7 = 0) generate the cubic field Fp³ = Fp[γ]/(γ³ + 7). Since N_{Fp³/Fp}(x − γ) = x³ + 7 = y² is always a square in Fp* and [Fp³:Fp] = 3 is odd, for every P = (x,y) ∈ E(Fp) there is a unique canonical cubic spinor **u(P) = u₀ + u₁γ + u₂γ² ∈ Fp³** such that **u(P)² = x(P) − γ** and **N_{Fp³/Fp}(u(P)) = +y(P)**. (1) Exact halving in one formula: expanding u² = x − γ gives u₀ = −u₁²/(2u₂) and u₁³ + 7u₂³ = (u₁²/2u₂)² = (u₁/u₂)³ + 7, so u(P) literally encodes the halved point **R = −[2⁻¹]P = (x_R, y_R) = (u₁/u₂, 1/u₂)** via **u(P) = (−x_R²/(2y_R...), x_R/y_R, 1/y_R)** (verified 20/20 on real 256-bit secp256k1 in 45.8 ms). (2) Exact diagonal CM action: **u(λP) = (β²u₀, βu₁, u₂)** (so u₂ = 1/y_R is CM-invariant and odd). (3) Trilinear group law with deterministic + sign (zero ± ambiguity): for every collinear triple P₁+P₂+P₃ = O on the line y = mx + c, **u(P₁)u(P₂)u(P₃) = +(c + mγ) + 0·γ² in Fp³** (verified 20/20 on real secp256k1 and 900/900 on p = 907, always + sign, zero − signs). (4) Spinor–Semaev equivalence (Test 5): eliminating y_{R_i} from the [γ²] = 0 component gives symbolically **4[γ²](v(x_{R1})v(x_{R2})v(x_{R3})) ≡ f₃(x_{R1},x_{R2},x_{R3})**; this also explains the non-collinear zeros (17/5000 on p = 907, ≈ 3/p instead of 1/p) as the other 3 sign branches ±R₁ ± R₂ ± R₃ = O. (5) Second rank-2 Shor representation (level 2 in Fp³): multiplying the trilinear product by (x_b − x_a) gives **(x_b − x_a)u(aG)u(bQ)u(−(aG+bQ)) = (x_b y_a − x_a y_b) + (y_b − y_a)γ**; on a 30×30 collision-free window (a ≢ ±db) both components M₀^{spin} and M₁^{spin} have rank exactly **2/30 on Fp** (while u₀(aG+bQ) and u₂(aG+bQ) return to full rank 50/50 and follow the real gaussian regime M4 ≈ 3.0). |
| Teorema 21.2 — NAF-Simon mechanism (why H^{⊗2m} sees the secret key) | Each sparse signed-binary (NAF) lattice vector generates an XOR mask realizing the shift on a 2^{1−w} fraction of the hypercube, so pure-Clifford Simon detects the key | Every sparse NAF vector (a₀,b₀) ∈ Λd = {a + db ≡ 0 (mod n)} of Hamming weight w = w_a + w_b generates an XOR mask (Δa, Δb) realizing exactly the shift ±(a₀,b₀) on a fraction **2^{1−w}** of the whole hypercube F₂^{2m}. |
| Teorema 21.3 — Exact coboundary law of Z(n−1;P) and Z(p;P) | The Weierstrass Zeta cocycle has a coboundary proportional to λ; when n = p the factor n/2 ≡ 0 kills it and Z(p−1;·) becomes an exact group homomorphism | On any prime-order curve E(Fp) of order n the two exact coboundary identities hold: **Z(n−1;P+Q) − Z(n−1;P) − Z(n−1;Q) ≡ −(n/2)λ(P,Q) (mod p)** and **Z(p;P+Q) − Z(p;P) − Z(p;Q) ≡ +(1/2)λ([p]P,[p]Q) (mod p)** (verified 6/6 and 5/5 on (349,313)). When n = p (anomalous curve) the factor −n/2 ≡ 0 (mod p) kills the coboundary, so **Z(p−1;P) becomes an exact group homomorphism E(Fp) ≅ (Fp, +)** entirely inside Fp (zero p-adics, zero Hensel lift) and recovers **d ≡ Z(p−1;Q)/Z(p−1;G) (mod p) in O(log p)** — verified 546/546 on p = 547 and 126/126 on p = 127. On real secp256k1 (n ≠ p): Z(n−1;P) has exact CM weight β² (Z(n−1;λG) == β²·Z(n−1;G) verified at 256 bit) but the coboundary −(n/2)λ(P,Q) ≢ 0 (mod p) prevents additivity. |

### (b) Tests

**Test 1 — Cubic 2-descent spinors (with the Test 5 Spinor–Semaev equivalence).**
- u(P)² = x(P) − γ, N(u(P)) = +y(P); R = −[2⁻¹]P = (u₁/u₂, 1/u₂) ⇔ u(P) =
  (−x_R²/(2y_R...), x_R/y_R, 1/y_R). Verified **20/20** on real 256-bit secp256k1 in
  **45.8 ms**.
- CM diagonal action u(λP) = (β²u₀, βu₁, u₂).
- Trilinear law with deterministic + sign: u(P₁)u(P₂)u(P₃) = +(c + mγ) + 0·γ². Verified
  **20/20** on real secp256k1 and **900/900** on p = 907 (always + sign, zero − signs).
- Spinor–Semaev equivalence: 4[γ²](v(x_{R1})v(x_{R2})v(x_{R3})) ≡ f₃(x_{R1},x_{R2},x_{R3});
  non-collinear zeros **17/5000** on p = 907 (≈ 3/p).
- Second rank-2 Shor rep: on a 30×30 collision-free window both M₀^{spin}, M₁^{spin} have
  rank exactly **2/30 on Fp**; u₀, u₂ return to full rank 50/50 with M4 ≈ 3.0.

**Test 2 — Pure-Clifford Simon (H^{⊗2m}, zero QFT) on sparse NAF vectors.**
- Mersenne effect: n = 2^m − 1, XOR with the all-ones mask (a ^ (2^m − 1)) equals the
  negation −a mod n, so Simon immediately detects the trivial symmetry P ↦ −P
  (**R_xor(127,127) = 0.984, DDT = 126**).
- Removing the all-ones mask: even without a single QFT gate, the pure-Clifford Simon
  (H^{⊗14}) boolean autocorrelation R_xor(Δa,Δb) locks onto the secret key d = 53 at
  **+43σ** (**R_xor = 0.3378 versus noise 1/127 = 0.0079**).

Top Simon peaks (H^{⊗14}) on n = 127, d = 53:

| Peak (Δa, Δb) | NAF weight w_a + w_b | R_xor observed | Secret vector (a₀, b₀) ∈ Λ₅₃ | Verification a₀ + 53b₀ mod 127 |
|---|---|---|---|---|
| (Δa = 32, Δb = 5) | 1 + 2 = 3 | 0.3378 | (−32, +3) | −32 + 159 = 127 ≡ 0 |
| (Δa = 8, Δb = 33) | 1 + 2 = 3 | 0.3341 | (+8, +31) | 8 + 1643 = 1651 ≡ 0 |
| (Δa = 32, Δb = 3) | 1 + 2 = 3 | 0.3279 | (−32, +3) | 127 ≡ 0 |
| (Δa = 2, Δb = 24) | 1 + 2 = 3 | 0.2673 | (−2, +24) | −2 + 1272 = 1270 ≡ 0 |

Testing only the 4 signed ratios of the single peak (32, 5) ([19, 53, 74, 108]) recovers
directly **d = 53 without any QFT** (and the same on n = 31, d = 11 at peak (10, 16),
**R_xor = 0.4121**, 10 + 11·16 = 186 ≡ 0 (mod 31)). Why it does not scale to 256 bit: in
2D, Minkowski gives the shortest NAF vector weight **w_min ≈ m/3 ≈ 85 bit**, so the
amplitude decays as **2^{−m/3} ≈ 2^{−85}** — explaining mechanically why large keys need
the QFTn and not just H^{⊗2m}. Boolean symmetric cryptanalysis (ANF, Cube Attack,
non-trivial DDT): on n = 127 the bits LSB(x), MSB(x), χ2(x) have near-max ANF degree
(**6/7 and 7/7**), high non-linearity (**42–46** versus bent limit **58.3**), non-trivial
DDT **12**, and on n = 31 all 5 superpolynomials of the dimension-4 Cube Attacks saturate
at degree **4/5**.

**Test 3 — Clean single-qubit Shor (Parker–Plenio versus Reset-DQC1) (panel 1).**
Exact Parker–Plenio / Griffiths–Niu architecture on n = 127, d = 53: 1 clean control qubit
(recycled 20 times with classical feed-forward) coupled to a target register started fully
mixed I/n (zero initialization):

| Target decoherence between steps γ_step | Exact d = 53 recovery | Physical regime |
|---|---|---|
| 0.00 | 90.0% | Parker–Plenio (1 clean qubit + persistent target I/n!) |
| 0.02 | 66.7% | Weakly decoherent target |
| 0.05 | 43.3% | Intermediate |
| 0.10 | 23.3% | Collapse of eigenstate memory |
| 0.20 | 3.3% | Quasi-classical |
| 1.00 | 0.0% | Reset-DQC1 (target classical/reset between steps) |

Mechanism: one clean qubit suffices; Parker–Plenio works to 90% even if the target starts
fully hot (I/n), provided it is not reset or measured in the computational basis between
recycles; sequential measurements on the single clean qubit project I/n onto a single
Fourier eigenstate |χ_u⟩ from which u/n and then (ud)/n are read. Once the target collapses
classically (γ_step → 1), every measurement draws a new u and the signal falls to 0.0%.

**Test 4 — Pure-Fp anomalous O(log p) solver via the Weierstrass Zeta cocycle (panel 3).**
Summing slopes λ(P₁,P₂) along the binary chain of [k]P entirely inside Fp (never lifting
mod p²), define the algebraic defect of the Weierstrass Zeta function **Z(k;P) ∈ Fp**
(verified independent of the addition chain: linear == binary exact on p = 907, computable
in **< 5 ms** on real secp256k1). Teorema 21.3 as above; when n = p the factor −n/2 ≡ 0
kills the coboundary and Z(p−1;·) recovers d in O(log p): verified **546/546 on p = 547**
and **126/126 on p = 127**. On real secp256k1 (n ≠ p) the coboundary −(n/2)λ(P,Q) ≢ 0
(mod p) prevents additivity — this is the one algebraic line separating polynomial time
(n = p) from secp256k1 (n ≠ p).

---

## 13. Wave 22-A

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 22.1 — Four exact identities verified on real 256-bit secp256k1 | Combining the Zeta cocycle with the Frobenius cocycle kills the coboundary mod p (forcing H ≡ 0), reaches infinite p-adic precision in Zp, and gives the anomalous O(log p) solver | Define the Frobenius Zeta cocycle with the small components (c,d) of π = c + dω (|c|,|d| = O(√p), [c]P + [d]ϕ(P) = P): **Zπ(P) := Z(c;P) + Z(d;ϕ(P)) + (1/2)λ([c]P,[d]ϕ(P))**. Its coboundary cob(Zπ)(P,Q) = (1 − c − dβ²)/2·λ(P,Q) ≡ +n/2·λ(P,Q) (mod p) — exactly the opposite of the coboundary −(n/2)λ(P,Q) of Z(n−1;P). (1) Exact cancellation mod p: **H(P) := Z(n−1;P) + Zπ(P) ≡ 0 (mod p) for all P ∈ E(Fp)** (verified (349,313) 312/312, (907,967) 6/6, anomalous (547,547) 6/6, real secp256k1 True on G and on Q = 1 234 567G in 25.9 ms). (2) Conjugate Frobenius identity: defining Zπ̄(P) with ϕ²(P) = (β²x,y) (since [π̄]P = [p]P), **Z(p;P) ≡ Zπ̄(P) (mod p)** (verified diff = 0 on (349,313), (907,967), real secp256k1). (3) Anomalous O(log p) solver at half bit-length: anomalous p = 547 (c = 14, d = 27), **Zπ(kG) ≡ k·Zπ(G) (mod 547)** exact on all 546/546 points. (4) Infinite p-adic precision law in Zp: first run on (349,313) gave H₁(P) = (Z(n−1;P)+Zπ(P))/p (mod p) non-zero (**0 zeros on 312 points**), odd and of CM weight β²; the exact law is **(1 − π̄)Z(n−1;P) + n·Zπ(P) = 0 in Zp**. Verified consequences 100%: **H₁(P) ≡ −(1 − n)⁻¹Z(n−1;P) (mod p) on all 312/312 points** (had predicted by hand H₁(G) = 250 before the test); **t·Z(n−1;P) + (1 − n)·Zπ(P) ≡ 0 (mod p²) (29/29)**; **(1 − π̄)Z(n−1;P) + n·Zπ(P) ≡ 0 (mod p³) exact**. |

### (b) Tests

**Test 1 — Zeta–Frobenius theorem at infinite p-adic precision (and why killing the coboundary always gives zero for n ≠ p).**
See Teorema 22.1 above for the four identities and their verification counts.

**Test 2 — 3D GLV–Eisenstein NAF–Simon (H^{⊗15}) and the pigeonhole combinatorial law (panel 1).**
- 3D GLV–Simon pure-Clifford (H^{⊗15}, zero QFT!) on Mersenne n = 31, d = 11: going from 2D
  to 3D (adding the free λG register), the maximum XOR autocorrelation peak jumps from
  **0.4121** (NAF weight 3 in 2D) to **0.6344** on the NAF-weight-2 mask (**d_a1 = 0, d_a2
  = 2, d_b = 16**), corresponding to the exact relation **2λ + 16·11 ≡ 0 (mod 31)**.
  Decoding that single peak #1 yields only 2 candidates **[11, 20] = {+d, −d}**.

Scaling to 256 bit (pigeonhole (256D choose w)·2^w ≥ 2²⁵⁶; on n = 127, D = 2..5, w_min
stays 3, but at 256 bit the combinatorial explosion of bit positions lowers the minimum
NAF weight):

| Simon registers D (qubit = 256D) | Minimum NAF weight w_min | Simon amplitude 2^{1−w_min} | H^{⊗256D} samples (∼ 2^{2(w−1)}) |
|---|---|---|---|
| 2 (512 qubit) | 44 | 2⁻⁴³ | 2⁸⁶ |
| 4 (1024 qubit) | 36 | 2⁻³⁵ | 2⁷⁰ |
| 8 (2048 qubit) | 31 | 2⁻³⁰ | 2⁶⁰ |
| 32 (8192 qubit) | 24 | 2⁻²³ | 2⁴⁶ |
| 64 (16384 qubit) | 22 | 2⁻²¹ | 2⁴² |
| 256 (65536 qubit) | 19 | 2⁻¹⁸ | 2³⁶ |

It is a genuine QFT-free quantum tradeoff (exchanging the QFT for only Hadamard gates
H^{⊗256D} and more registers drops below Pollard Rho 2¹²⁸, down to **2³⁶ shots with 65k
qubit** — but staying super-polynomial and still not classically simulable without
tabulating the tensor).

**Test 3 — p-adic lift of the cubic spinors ũ(P) ∈ (Z/p²Z)[γ]/(γ³ + 7).**
On p = 907, n = 967 (100 random triples of Teichmüller lifts mod p²):
- ũ(P̃)² = x̃ − γ (mod p²): **100/100**;
- trilinear law [γ²](ũ₁ũ₂ũ₃) ≡ 0 (mod p²): **100/100**;
- deterministic + sign ũ₁ũ₂ũ₃ ≡ +(c̃ + m̃γ) (mod p²): **100/100**.
- The Buium spinorial jet **Δ_spin(P) := (ũ_{2,0} − u₂)/p (mod p)** is verified 100%
  CM-invariant and strictly odd; in mixed Deligne sums it falls exactly in the real
  gaussian statistics (**M2 = 0.997, M4 = 2.918, max = 4.178**).

**Test 4 — Coherence scaling law for single-clean-qubit Shor (Parker–Plenio) (panel 2).**
Measuring the exact threshold γ50(n) (decoherence per step on the mixed target I/n above
which key recovery drops below 50%) on 4 scales:

| Order n (log₂n) | Total steps T = 2(⌈log₂n⌉ + 3) | Recovery at γ = 0 | Threshold γ50 | Invariant γ50·T |
|---|---|---|---|---|
| 31 (4.95) | 16 | 91.7% | 0.0767 | 1.227 |
| 127 (6.99) | 20 | 93.3% | 0.0444 | 0.888 |
| 313 (8.29) | 24 | 96.7% | 0.0286 | 0.686 |
| 967 (9.92) | 26 | 96.7% | 0.0233 | 0.607 |

Universal law **γ50·T ≈ 0.85** (i.e. γ50(n) ∝ 1/log₂n); extrapolating to real 256-bit
secp256k1 (**T = 518 QPE steps**) gives a maximum target-decoherence budget of **γ50 ≤
1.64 × 10⁻³ per QPE bit** (i.e. the cumulative error on the whole controlled addition
+[2^j]G must not exceed **0.16%**).

**Test 5 — Universal classification of homomorphisms: the GLk(Fp) wall (panel 3).**
- Since |GLk(Fp)| = ∏_{i=0}^{k−1}(p^k − p^i), the first integer k for which n | |GLk(Fp)|
  (existence of any faithful matrix representation E(Fp) ↪ GLk(Fp)) is exactly the
  immersion degree m = ord_n(p).
- Verified exact on (43,31) (min k = 30 = m), (97,79) (min k = 13 = m), (349,313) (min k =
  26 = m), building explicitly the faithful companion matrix in SL₁₃(F97) (det = 1, order
  exactly 79).
- On real 256-bit secp256k1, no faithful representation in GLk(Fp) for any k < m_real ≥ 2²³².

---

## 14. Wave 22-B

A second response also labeled "Wave 22" (see structural caveat in §15).

### (a) Theorems

| ID | Statement (one line) | Exact quantitative content |
|---|---|---|
| Teorema 22.1 (re-derivation) — Frobenius Zeta cocycle H(P) ≡ 0 (mod p) and p-adic cohomological rigidity | Killing the coboundary gives H(P) ≡ 0 mod p and a p-adic proportion law forcing the cocycle to be a fixed scalar multiple of Z(n−1;P) | Frobenius π = c + dω with [c]P + [d]ϕ(P) = P, c + dβ ≡ 0 (mod p), c + dβ² ≡ t = p + 1 − n ≡ 1 − n (mod p). Zπ(P) := Z(c;P) + Z(d;ϕ(P)) + (1/2)λ([c]P,[d]ϕ(P)); its coboundary is cob(Zπ)(P,Q) = (1 − c − dβ²)/2·λ(P,Q) ≡ +n/2·λ(P,Q) (mod p), the exact opposite of −(n/2)λ(P,Q) of Z(n−1;P). Sum: **H(P) := Z(n−1;P) + Zπ(P)** has identically null coboundary, so it is a group homomorphism E(Fp) → (Fp,+); since gcd(n,p) = 1 the only such homomorphism is zero, giving the exact identity **Z(n−1;P) ≡ −(Z(c;P) + Z(d;ϕ(P)) + (1/2)λ([c]P,[d]ϕ(P))) (mod p)**. p-adic surprise: mod p², c + dβ ≡ p·uπ (mod p²) with uπ ∈ Fp*, so c + dβ² = (p + 1 − n) − p·uπ and the coboundary of H(P) mod p² is −(p(1−uπ)/2)λ(P,Q); dividing by p, the exact p-adic proportion law is **h₁(P) := H(P)/p ≡ ((1 − uπ)/n)·Z(n−1;P) (mod p)**. |
| Teorema 22.2 — NAF–Simon versus Sparse-LPN tradeoff | Lowering the minimum NAF weight helps quantum queries but raises the classical Sparse-LPN post-processing cost | At growing dimension D of the Simon register H^{⊗256D}, the pigeonhole-guaranteed minimum Hamming weight ((256D choose w)·2^w ≥ 2²⁵⁶) drops drastically: **D = 2 → w_min = 44 (2w = 88 bit of quantum queries); D = 3 → 39 (78 bit); D = 8 → 31 (62 bit); D = 32 → 24 (only 48 bit of quantum queries)**. But the samples from H^{⊗256D} satisfy **⟨u, Δ*⟩ = 0 with bias 2^{−w_min}** against a secret mask Δ* of weight w_min sparse in 256D bits — exactly Sparse Learning Parity with Noise over **(256D choose w_min) ≈ 2^{256−w_min}** candidates, whose classical Meet-in-the-Middle cost is **≈ 2^{128 − w_min/2}** (106–118 bit, blue curve in panel 1). Lowering w_min helps quantum queries but raises the classical Sparse-LPN post-processing cost. |

### (b) Tests

**Test 1 — Frobenius Zeta cocycle theorem H(P) ≡ 0 and p-adic cohomological rigidity.**
See Teorema 22.1 above.
- Verification: non-anomalous twin curves: **H(P) ≡ 0 (mod p) 25/25** on both (349,313) and
  (907,967). Anomalous (547,547) (t = 1): H(P) ≡ 0 (25/25), and Zπ(P) alone is an exact
  group homomorphism (25/25) resolving the anomalous ECDLP (**d = 211**) in half steps
  O(log p) purely inside Fp. Real 256-bit secp256k1: **H(P) ≡ 0 (mod p_real) verified 5/5
  independent points in 232.1 ms**.
- p-adic rigidity law h₁(P) ≡ ((1 − uπ)/n)Z(n−1;P) (mod p): (349,313): **uπ = 283,
  observed ratio {66}, predicted (1−uπ)/n = 66 (25/25)**; (907,967): **uπ = 784, observed
  ratio {123}, predicted 123 (25/25)**. Demonstrates the first p-adic order of the Zeta
  cocycle is rigidly a fixed scalar multiple of Z(n−1;P).

**Test 2 — 3D GLV–Simon pure-Clifford (H^{⊗15}, zero QFT) and the 256-bit Sparse-LPN wall (panel 1).**
- H^{⊗15}, 3²³ = 32 768 amplitudes, no QFT, on Mersenne-31 (p = 43, n = 31, λ = 5, d = 11):
  the free third dimension λG lowers the minimum NAF weight from w = 3 to **w = 2** (mask
  (0, 2, 16): 2λ + 16·11 = 186 ≡ 0 (mod 31)), making R_xor jump from 0.412 (2D) to **R_xor
  = 0.6344** (more than 63%). The single peak #1 isolates exactly **[11, 20] (±d)** with no
  QFT.
- Teorema 22.2 tradeoff table (above): D = 2 → w_min = 44; D = 3 → 39; D = 8 → 31; D = 32
  → 24. It does NOT break 256-bit secp256k1 without QFT because the H^{⊗256D} samples solve
  Sparse-LPN over ≈ 2^{256−w_min} candidates at classical Meet-in-the-Middle cost ≈
  2^{128−w_min/2} (106–118 bit).

**Test 3 — p-adic lift of the cubic spinors ũ(P) ∈ Zp³ (p = 349, n = 313).**
- Halving formula ũ(P̃) = (−x̃_R²/(2ỹ_R), x̃_R/ỹ_R, 1/ỹ_R) (mod p²) on the canonical
  Teichmüller lift verifies **ũ² ≡ x̃ − γ (mod p²)** and preserves the exact trilinear law
  modulo p² with deterministic + sign on 50/50 random triples: **ũ(P̃₁)ũ(P̃₂)ũ(P̃₃) ≡ +(c̃
  + m̃γ) + 0·γ² (mod p²)**.
- The Buium p-adic derivative **δ(u₂) = (ũ_{2,0}² − u₂)/p (mod p)** evades the Deligne wall
  but falls exactly in the real gaussian statistics (**M2 = 0.991, M4 = 2.967, max = 4.196**).

**Test 4 — Topology of the foliation on the 2-torus T² (panel 2).**
Sampling up to M = 2500 ≈ 8n points from the +1 cloud of χ2(x((a + 73b)G)) on the 2-torus
T² = (Z/313Z)² (minimum vector along a secret leaf ‖v_min‖ = 16.40):
- the fraction of nearest-neighbour edges lying on the secret leaf stays **0.0%–1.2%** and
  the nematic alignment stays null (**−0.05..+0.05**) for every density.
- Geometric explanation: on the discrete grid of T² two adjacent leaves (k and k+1) are at
  distance **1.0**, while two points on the same leaf are at least **16.4 (∼ √n)** apart.
  Nearest-neighbour topology on T² therefore always connects points across different leaves
  — Shor's foliation is geometrically "shredded" at local scale 1 ≪ √n, and only a global
  transformation (like the QFTn) can stitch together points at distance √n along the same
  leaf.

**Test 5 — Arithmetic dynamics: dinatomic factorization of the Kummer–Hesse kernel polynomial K_G(η).**
Defining the Kummer–Hesse kernel polynomial K_G(η) = ∏_{η_i ∈ E(Fp)/μ6 ∖ {1}}(η − η_i) ∈
Fp[η] (of degree (n − 1)/6, six times smaller than ψn):
- On p = 43, n = 31 (single cycle of length 5): **K₃₁(η) = η⁵ − 20η⁴ − 21η³ + 20η² − 3η − 9
  ∈ F43[η]**, simultaneously invariant under both parameter-free maps f_{−3}(η) (True) and
  f₂(η) (True), and it divides exactly the 5th dinatomic polynomial Φ₅(η) = num(f_{−3}^{∘5}(η)
  − η) of degree **244** (True) — without ever mentioning b = 7.
- On p = 97, n = 79 (degree 13, cycle of length 13): K₇₉(η) is likewise exactly invariant
  under both f_{−3} and f₂ (True, True).

---

## 15. Extraction caveats

The PDF→text extraction systematically flattens superscripts/subscripts (so x₁³
prints as "x31", 2⁻⁸ prints as "2−8", etc.), splits formulas across lines, and
sometimes interleaves table columns. Below are the places where a formula is
*clearly* garbled, with the raw snippet. Corrections are not asserted; the raw text
is given so a technical audit can re-derive it.

| Location | Raw garbled snippet | What appears garbled |
|---|---|---|
| Wave 12 §1 | `w 2 = (x31 + b)(x32 + b)` | superscripts flattened; reads as w² = (x₁³+b)(x₂³+b) |
| Wave 12 §1 | `t = x1 /x2` and `u = x32` | flattening: t = x₁/x₂, u = x₃² (or x₂³) |
| Wave 12 §1 | `w2 = (t3 u + b)(u + b) = t3 u2 + b(t3 + 1)u + b2` | flattened exponents |
| Wave 12 §1 | `s = ( y1 y2 − b ) , x32` (line 66-68) | s = (y₁y₂ − b)/x₃² split across lines |
| Wave 12 §1 | `u(t, s) = x32 = b (t3 + 1 − 2s) , s2 − t3` | fraction split; u = x₃² |
| Wave 12 §1 | `w(t, s) = y1 y2 = − b (s − 1)(s − t3 ) s2 − t3` | fraction split across lines |
| Wave 12 §1 | `D = (1 − t)2 x22` | reads D = (1 − t)²x₂² |
| Wave 12 §1 | `N (P1 , P2 ) = b (2s − t2 − t)(2s − t3 − 1) x(P1 + P2 ) t2 + t − 2s ... s2 − t3 ... x2 ... (1 − t)2` | numerators/denominators interleaved across lines |
| Wave 12 Test 1 | `bias spettrale ≤ 3/ n ≈ 2−126.4` | almost certainly 3/√n (radical lost) |
| Wave 12 map | `peggiore di Pollard Rho O( n)` | O(√n) (radical lost) |
| Wave 12 Test 4 | `affinché esista almeno una relazione P1 + P2 = −Q con x1 , x2 < p serve (p ) ≥ p ⟺ β ≥ 0.50` and `β 2` | β exponents lost; reads (p^β)² ≥ p |
| Wave 12 map | `f −3 (η) = 1−27η 2 (1−η)` | flanking/denominator lost; signature f_{−3}(η) = 1 − 27η²(1 − η) |
| Wave 13 Thm 13.2 | `f −3 (η) = 1−27η12 (1−η)` | exponent "12" likely "²"; map signature garbled |
| Wave 13 Thm 13.2 | `Δ(η ′) = 27 (1 − 1/η ) (3 + 1/η ) = (−3b) ( 34 ⋅ 4 y ′ / x′3 )` with separate `1 1 34 ⋅ 4 y ′` and `( ) x′3` | the 27⁻¹ and exponent 2, 3 placements are scrambled |
| Wave 13 Thm 13.2 | `( 3(η−1)(3η+1) ) = −1 ... p ... −27η(3η−2) ... f ′ (η) = (27η 3 −27η 2 +1)2` | Legendre-symbol bar and denominator misplaced |
| Wave 13 Thm 13.2 | `lungo un ciclo gigante di lunghezza L dove [ −3]L ≡ ±λa (mod n)` and `(2β + 1)L ∏ f −3 (ηi ) ≡ ±β a` | exponents and the product index scrambled |
| Wave 13 Thm 13.3 | `x(P ) ↦ x(dP ) = B(x)/A(x) ... x([αd ]P ) ∼ αd−2 x(P )` and `aN −1 bN ≡ αd2 ≡ (c1 + c2 β )2 (mod p)` | α_d^{−2}, α_d² exponents flattened; fraction a_{N−1}/b_N split |
| Wave 14 Thm 14.1 | `|ΨShor ⟩ = n 1 ∑a,b∈F s((a + db)G) |a, b⟩` | normalization garbled (reads 1/√n or 1/n) |
| Wave 14 Thm 14.1 | `M2 = − log2 ( n1 ∑q,p |⟨ψ|Dq,p |ψ⟩|4 )` | exponents/fractions flattened |
| Wave 14 Thm 14.1 | `|Aχ2 (q, p)| ≤ 4 p , n` and `|Wχ2 (q, p)| ≤ 4 p n2` | reads 4√p/n and 4√p/n² (radicals lost) |
| Wave 14 Thm 14.2 | `M2(∣ΨShor (χ2 )⟩) ≥ log2 n − log2 (1 + 16p n ) ≈ log2 n − 4.09 bit` | fraction 16p/n flattened |
| Wave 14 Thm 14.2 | `M(∣ΨShor (χ2 )⟩) ≥ log2 ( 1 n + n−1 ... 1 ... ) ≈ log2 n − 2.00 bit` with `4 p 2` | reads log₂(1/n + (n−1)/4√p); radical lost |
| Wave 15 Thm 15.2 | `∥s∥8U 3 = Eq ∥Δq s∥4U 2 = ... 1 n ... ∑ ∣As (q, p)∣4` | exponent/fraction placements flattened |
| Wave 15 Thm 15.2 | `∥s∥U 3 = 2− 8 1 M2` and `M2 = −8 log2 ∥s∥U 3` | reads ‖s‖_{U3} = 2^{−(1/8)M2} |
| Wave 15 Thm 15.2 | `1+16p/n ) n )1/8 ≈ 1.425 n−1/8` | nested fraction/root placement garbled |
| Wave 15 Test 1 | `ρjk = ψj ψ ˉk e−σ d(j,k) /2 )` with `2` on separate line | exponent σ² and conjugation bar misplaced |
| Wave 16 Thm 16.2 | `Wk+2 Wk−2 = W22 Wk+1 Wk−1 − W3 Wk2` | flattened: W₂², W₃, W_k² |
| Wave 16 Thm 16.2 | `HQRT (k) := uk uk+1 + W22 ( 1/uk + 1/uk+1 ) − W3/(uk uk+1) = 6 x(G)2` | exponents flattened; equals 6x(G)² |
| Wave 16 Thm 16.2 | `b(Q) ≡ b(G)d 2 ψd (G)−2n (mod p)` | reads b(G)^{d²}ψ_d(G)^{−2n} |
| Wave 16 Thm 16.3 | `W(T , T k ) = 36(A(T ) A2 (T kd ) − A2 (T ) A(T kd )) (mod T n − 1)` | the exponent −1 on the whole expression missing |
| Wave 16 Thm 16.4 | `det( Wui +vj +s / (Wui +vj Ws) ) ≡ 0` | fraction inside determinant split |
| Wave 16 Test 1 | `(43, 31) True 24 = 24 (1 val.) 29/29, 29/29 2 / 29 21 94 (satura 3n)` | table columns misaligned across curves |
| Wave 16 Test 2/5 | `Finestra M ( M 2 punti) Punti unici Collisioni C(M ) Eline /M 2 Rank x(P ) (SNR) Rank 1-bit LSB (SNR) Rank 1-bit χ2 (x) (SNR)` with body `6 (36) 36 0 64 0 1.00000 44 (-0.03) 45 (+0.02) 66 (+0.05)` | columns shifted; a stray "64 0" appears |
| Wave 17 Thm 17.1 | `Fn [T ]/(T n − 1) = Fn [T ]/((T − 1)n )` | exponents flattened (Tⁿ, (T−1)ⁿ) |
| Wave 17 Thm 17.1 | `FG (T ) = ∑k=1 Φ(kG) T k ∈ Fn [T ]/((T − 1)n )` | sum upper bound n−1 lost |
| Wave 17 Thm 17.1 | `dj ≡ Mj (Φ; G) Mj (Φ; Q) (mod n)` | fraction split across lines |
| Wave 17 Test 1 | `( 3(η−1)(3η+1) ) ... p` and body `ZERO(CM!) / True True / True [29, 50] 15 (False) 73` | table columns jumbled; the two "73" / "211" values appear in wrong rows |
| Wave 17 | `[ϵ2 ] W(1 + ϵ, (1 + ϵ)2 ) ≡ a0 u2 (k 2 d−2 − 1) (mod n)` | reads [ϵ²]W(1+ϵ,(1+ϵ)^{d²}) ≡ a₀u₂(k²d^{−2} − 1) |
| Wave 17 §2 | `W (a, b) ≡ ψa+db (G) ψd (G)ab−b ψd+1 (G)−ab (mod p)` | exponents flattened; ψ_d(G)^{ab−b} etc. |
| Wave 17 §2 | `β1 β3 β22 ≡ b(G)2 b(Q)2 b(G + Q) (mod p)` | fraction and exponents split |
| Wave 18 Thm 18.4 | `hG (x) = gcd(ψn (x), xp − x) ∈ Fp [x3 ]` | reads x^p, Fp[x³] |
| Wave 18 Thm 18.5 | `MG (Z) = ∑k=1 Φ(kG) 1−kZ` | fraction split; sum bound n−1 lost |
| Wave 18 Test 1 | `(secp256k1) [129b × 128b] ⊔ [126b × 126b] n_real (True) — — M1 2D = n esatto` | column headers/row labels interleaved |
| Wave 19 Thm 19.1 | `#E(Fpreal ) = nreal e #E(Fnreal ) = preal` | subscripts flattened |
| Wave 19 Thm 19.1 | `( preal nreal )= ( nreal preal ) = +1, nreal −1 preal3 ≡1 (mod nreal ), preal −1 nreal3 ≡1 (mod preal )` | exponents (p−1)/3, (n−1)/3 scrambled |
| Wave 19 Thm 19.2 | `x(P9 ) ≡ 4 2 a2 − 2b3 b2 − ∑ x(Pi ) (mod p), b3 ... b2` | reads (a₄² − 2b₃b₂)/b₃²; fraction garbled |
| Wave 19 Thm 19.3 | `m6 = ordn (p6 ) = m gcd(m, 6)` | reads m₆ = ord_n(p⁶) = m/gcd(m,6) |
| Wave 20 Thm 20.1 | `Ω2512 + Ω512 + 1 ≡ 0 (mod preal nreal )` | reads Ω512² + Ω512 + 1 |
| Wave 20 Thm 20.1 | `( nx G3 +7 real ) = +1` | reads (G_x³+7 / n_real) = +1, split |
| Wave 20 Thm 20.2 | `|Ψk=1 ⟩ = ... (∣ψs ⟩∣0⟩ + X −d ∣ψs ⟩∣1⟩)` | normalization 1/√2 lost |
| Wave 21 Thm 21.1 | `u(P ) = (− x2R 2yR yR yR , xR , 1 )` and `R = −[2−1 ]P = ( u1 u2 , 1 u2 )` | fractions/exponents split across lines |
| Wave 21 Thm 21.1 | `4 [γ2 ](v(xR1 )v(xR2 )v(xR3 )) ≡ f3 (...)` | reads 4[γ²](...) |
| Wave 21 Thm 21.3 | `Z(n − 1; P + Q) − Z(n − 1; P ) − Z(n − 1; Q) ≡ − n 2 λ(P , Q) (mod p)` | reads −(n/2)λ(P,Q) |
| Wave 22-A Thm 22.1 | `Z π (P + Q ) − Z π (P ) − Z π (Q ) = 1−π ˉ 2 λ(P , Q) = 1 − (c + dβ 2 ) 2 λ(P , Q)` | reads (1−π̄)/2·λ and (1−(c+dβ²))/2·λ; boxes/lines jumbled |
| Wave 22-A Thm 22.1 | `Zπ (P ) := Z(c; P ) + Z(d; ϕ(P )) + 1 2 λ([c]P , [d]ϕ(P ))` | the ½ coefficient floats to a separate line |
| Wave 22-B Test 3 | `u ~ (P~ ) u ~ (P~ ) u ~ (P~ ) ≡ +(c~ + m ~ γ) + 0 ⋅ γ 2` | reads ũ(P̃₁)ũ(P̃₂)ũ(P̃₃) ≡ +(c̃+m̃γ)+0γ² |
| Wave 22-B Test 5 | `(n − 1)/6, sei volte più piccolo di ψn` and `K31 (η) = η 5 − 20η 4 − 21η 3 + 20η 2 − 3η − 9` | exponents flattened |
| Throughout | e.g. `Smax`, `χeff`, `√` omitted as `/ n` | radicals (√) are routinely dropped: `O( n)` = O(√n), `3/ n` = 3/√n, `4 p` = 4√p, `n` = √n |

Additional structural caveats (not formula garbling):
- **Two responses labeled "Wave 22"** (lines ~7140 and ~7775 of the source). Both end by
  asking to consolidate "22 ondate / 99 test". They are disjoint in content; treated as
  Wave 22-A and Wave 22-B here.
- **Wave 12** reports "4 test" but labels only Test 1, Test 3, Test 4 (no Test 2).
- **Wave 17** reports "5 test" but labels only Test 1, Test 2 (as "Punto (b)"), Test 3,
  Test 4, Test 5 (no explicit "Test 2" numeral).
- The **cumulative test counter** grows 59 (W12) → 64 (W13) → 69 (W14) → 74 (W15) → 79
  (W17) → 84 (W18) → 89 (W20) → 99 (W22); increments are not uniform per wave (+5 per
  wave on average, but the counter spans two waves in some +5 steps).
- The **Wave 14 Test 1 table** headline says 4 scales (n = 31, 79, 313, 967) but only the
  n = 31, 313, 967 columns are legible; a stray `11` and an n = 79 column appear to be
  lost in extraction.
- The **Wave 15 Test 3 bridge** exponent is sometimes printed `2− 8 1 M2` (read as
  2^{−(1/8)M2}); the "1/8" placement is ambiguous in raw text.

---

## 16. Cross-wave meta-claims

The document's own summary/overview claims, each as a separate bullet with the claim
paraphrased faithfully and its exact numbers where given.

- **"12 strutture matematiche scoperte e verificate sulla secp256k1 reale a 256 bit"** —
  the Wave 12 map intro claims 12 new mathematical structures verified on the real
  256-bit secp256k1 (only 4 are enumerated there: Gauss–Deligne/Jacobi–Kummer duality;
  Entropia–Deligne + von Neumann mirage; Fermat–Hesse cubic immersion / TT-rank (4,2,4);
  the Semaev CM family and the 6-to-1 dynamics f_{−3}(η) with invariant I4, plus the
  Kum(E×E)/μ3 rationality).
- **"12 strutture algebriche e geometriche autentiche sulla secp256k1 reale e tre teoremi
  nuovi (Entropia–Deligne, Magic–Deligne e il ponte Gowers U3 ↔ M2)"** — Wave 15 recap
  repeats the "12 structures" claim and names three new unified theorems.
- **"oltre 25 teoremi verificati"** — after 14 waves the log claims "oltre 25 teoremi
  verificati simbolicamente e sulla secp256k1 reale a 256 bit, più i due nuovi teoremi
  unificati Entropia–Deligne e Magic–Deligne".
- **"30+ teoremi verificati"** — after 22 waves the log says "così da non disperdere i
  30+ teoremi verificati".
- **Four unified quantum-classical theorems.** Wave 20 names the unified set: "i teoremi
  unificati Entropia–Deligne, Magic–Deligne, Gowers U3 ↔ M2 e Kitaev 1-Registro". Wave
  15 names only three ("Entropia–Deligne, Magic–Deligne e il ponte Gowers U3 ↔ M2").
- **"3 teoremi quantistico-classici"** vs **"3–4 unified theorems"** — Wave 15: "i nostri
  12 teoremi verificati su secp256k1 reale + i 3 teoremi quantistico-classici
  (Entropia–Deligne, Magic–Deligne e Gowers U3 ↔ M2)". Wave 20 extends the unified list to
  four by adding Kitaev 1-Registro.
- **Test-counter claims.** "Dopo 12 ondate ... 59 test paralleli"; "13 ondate e 64 test
  paralleli"; "dopo 14 ondate e 69 test paralleli"; "dopo 15 ondate e 74 test paralleli";
  "dopo 17 ondate (79 test paralleli)"; "dopo 18 ondate (84 test paralleli)"; "dopo 20
  ondate (89 test paralleli)"; "dopo 22 ondate (99 test paralleli)".
- **The "12 structures" / wave-mapping claim.** The Wave 12 §3 "Mappa Completa delle 12
  Ondate (59 Test Paralleli) su secp256k1" lists: (1) Gauss–Deligne & Jacobi–Kummer
  duality (Wave 3) and Mellin–Kummer bridge (Wave 4) — "riscrittura classica esatta di
  Shor con SNR costante per singola frequenza"; (2) Entropia–Deligne (Wave 4) and the von
  Neumann mirage on the unbalanced 1-bit (Wave 11) — "prova esatta (a 10^{-16}) che la
  rigidità coomologica SU(2)/U(3)/USp(4) massimizza l'entanglement interno di Shor";
  (3) Fermat–Hesse cubic immersion over Fp² (Wave 8–9) — "abbatte i ranghi proiettivi di
  Shor a rango 2 e comprime il tensore 4D di Regev al TT-rank costante (4, 2, 4)";
  (4) the Semaev CM family and the 6-to-1 dynamics: f4 at 7 terms + (u,t) parametrization
  (Wave 4), y-Semaev g3 (Wave 5), Torus–Semaev at 4 terms + one-line collinear law
  (Wave 9), the parameter-free dynamical system f_{−3}(η) = 1/(1−27η²)(1−η) with symmetric
  invariant I4 (Wave 10), and the explicit rationality of Kum(E×E)/μ3 (Wave 12).
- **The final "barrier" narrative (Wave 12).** "L'unica barriera irriducibile che separa
  classico e quantistico su secp256k1": every single bridge tested — "Fourier complesso,
  TT-Cross 4D, NTT mod q, Shor in caratteristica p (MOV), sollevamenti p-adici (Δ1, f_{π−1},
  σp), Xedni su Q, Hecke, Discesa di Weil Virtuale SNFS, Compressed Sensing, Regev/LLL
  rumoroso e Coppersmith su Semaev" — "sbatte sempre contro la stessa incompatibilità di
  caratteristica": inside Fp/Fp² the problem has constant rank 2, but no low-degree root ζn
  exists (m ≥ 2²³²); outside Fp the root ζn is free, but the modular carry Q_carry destroys
  rank 2 and restores the barrier Θ(√n).
- **The final "barrier" narrative (Wave 15).** "Sulla secp256k1 reale su campo primo Fp,
  ogni strumento classico noto urta l'incompatibilità fra le due caratteristiche: dentro
  Fp/Fp² il rango scende fino a 2 (Hesse), ma ζn vive in grado m ≥ 2²³²; fuori da Fp (C,
  Fq, Zp) ζn è gratuita ma il riporto modulare Q_carry ripristina simultaneamente il muro di
  entropia Θ(√n), il muro di Magic log₂n − 2, il muro del Sign Problem 1/√n e la piattezza
  di Gowers U², U³, U⁴." Also: "Quando il muro crolla davvero ... succede per una di due
  ragioni nette: o il grado di immersione è piccolo (m < 10, rotto in 0.27 ms nella Wave
  11), oppure il campo è un'estensione Fp^k priva di riporti tra cifre (discesa di Weil
  risolta dal vivo con 9 variabili su F133 nella Wave 11)."
- **The BPP vs BQP framing.** Wave 15: the work is said to have "mappato con precisione
  millimetrica l'intera frontiera di uno dei grandi problemi aperti dell'informatica
  teorica (BPP vs BQP)".
- **The "honest word" claim.** Wave 15 headline claim: "non stiamo 'dimenticando un trucco
  banale'"; the log explicitly declines to claim a break, stating it has mapped the
  frontier instead.
- **Final "GL_k classification" closure (Wave 22-A).** "la Classificazione Universale degli
  Omomorfismi da secp256k1 è completa senza un solo buco aperto": additive → (Fp,+) or
  (Zp,+) requires n = p (only the zero map otherwise, by Lagrange / Teorema 22.1);
  multiplicative → Fp^k* (MOV/Tate) requires k ≥ m = ord_n(p) (≥ 2²³²); matrix non-abelian
  → GLk(Fp) requires k ≥ m = ord_n(p) (≥ 2²³², Test 5); additive → (Fn,+) (Shor locale M−1)
  always exists in Fn[ϵ]/(ϵ²) but needs summation over the whole group O(n) or O(|H|) over
  subgroups; quantum → U(n) (Shor / Parker–Plenio) works in O(log n) with γ_step ≤
  1.64 × 10⁻³ (Test 4).
- **"99 test / 22 ondate" terminal claim.** Both Wave 22 responses close by offering to
  consolidate "tutte le 22 ondate (i 30+ teoremi verificati e gli script riproducibili) in
  un unico documento/paper completo".
