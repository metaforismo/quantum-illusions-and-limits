# Adversarial review — round 1 (GLM)

Reviewer: independent senior reviewer (adversarial pass).
Scope: `lean/QuantumIllusions/{ChordLaw,RadonSieve,Moments}.lean`,
`python/qil/{ec,fp,moments,radon}.py`, `python/tests/{test_moments,test_radon}.py`,
plus `CosetProjection.lean` and `kummer.py`/`test_kummer.py` where cross-referenced.
Date: 2026-12-10. Tree state: uncommitted working tree (no commits on `main`);
concurrent agents were adding `tests/test_real_curve.py` and
`tests/test_spectral_bound.py` during review (the latter currently fails; out of
my listed scope, flagged below for completeness).

## Verification log (what I actually ran)

1. `lake build` (lean/): **FAILS** — `QuantumIllusions.CosetProjection` does not
   elaborate (details in F1). `ChordLaw`, `Moments`, `RadonSieve` build clean.
2. `#print axioms` via `lake env lean` on every theorem/def of the three
   building files: all depend only on `[propext, Classical.choice, Quot.sound]`
   — no `sorryAx`, no hidden axioms. Kernel-verified.
3. `pytest tests/test_moments.py tests/test_radon.py tests/test_kummer.py`:
   **50 passed, 1 xfailed** (the xfail is the strict-xfail garbled-claim test —
   the assertion inside genuinely fails, as it must).
4. Exhaustive brute force of the centroid-shift identity, n = 7 and n = 11,
   **all** nonempty F ⊆ [1, n), all d ∈ [1, n): **10 608/10 608 pass**,
   including symmetric F and d ∈ F. 600 random asymmetric (n, d, F) against the
   shipped `centroid_shift`: all return d.
5. Falsification experiment for the "fixed coset value" docstring claim (F2):
   n = 313, |H| = 4, χ = 5·δ_g + 9·δ_g′ (g ∈ H, g′ ∈ coset 2H): the four
   elements of one coset [2, 50, 263, 311] give ratios
   S_H(χ;c)/S_H(χ;1) = {45, 127, 186, 268} — four distinct values in one coset.
6. Hand derivations (pencil, no tools): `chord_law_polynomial`,
   `shor_numerator_factorization` (all ten monomials of the cross-multiplied
   identity match), the translation form of `centroid_shift`
   (s1 − s2 ≡ m·d unconditionally), and M₋₁(χ;d) = d·M₋₁(χ;1) via the index
   substitution m = kd.
7. Discordant-pair counts for every (n, m) used by the sieve-soundness test:
   minimum 6 (n = 31, m = 5) — the certificate loops are not vacuous.

---

## Findings

### F1 [BLOCKER] — `CosetProjection.lean` does not build; its "T1" claims are unfulfilled
- **Where:** `lean/QuantumIllusions/CosetProjection.lean:70` (`cosetSum`),
  `:83` (`cosetSum_rescale`), `:111` (`sum_ite_shift`), and downstream
  `:130` (`centroid_shift`).
- **Evidence:** `lake build` fails with: `failed to synthesize instance Fintype
  ↥H` (70:4, 91:8); type mismatches `↥H` vs `ZMod n` for `↑(h⁻¹)`, `↑h`,
  `↑k` (70:11, 70:23, 83:17, 83:32, 92:19, 92:42, 92:57) — the single `↑`
  goes to `(ZMod n)ˣ`, not through it to `ZMod n`; unsolved goal at 83:65 with
  a literal `sorry`-shaped hole where the sum over `↥H` could not elaborate;
  and `rw [← Equiv.sum_comp (Equiv.addRight d) …]` finds no occurrence of the
  pattern (111:6). No olean for this module exists; the other three modules
  have oleans (i.e., they predate the last edit of this file at 01:16).
- **Consequence:** `make lean`/`make verify` and CI fail. README.md:70-73
  claims "the moment rescaling law and the coset-projection law — all in Lean,
  no `sorry`" — false as of now. `docs/methodology.md:20-21` defines T1 by
  "`lake build` passes, no `sorry`" — the coset-projection law (Wave 18) and
  the Lean-stated centroid-shift identity do **not** hold T1 status. CHANGELOG
  ("coset projection law") same issue.
- **Fix:** (a) make the double coercion explicit
  `((h⁻¹ : (ZMod n)ˣ) : ZMod n)` (or coerce via
  `((h⁻¹ : (ZMod n)ˣ) : ZMod n)` systematically / a local `simp` lemma
  `Subgroup.val` ↑∘↑); (b) supply the missing instance
  (`haveI := Subgroup.fintype …` / `[Fintype ↥H]` — `Units (ZMod n)` is a
  Fintype group, so the subgroup is one classically); (c) replace the failed
  `rw` in `sum_ite_shift` — the reindex along `Equiv.addRight d` maps
  `h ↦ h + d`, so the `ite` guard must be rewritten to `if h ∈ F` by
  `add_sub_cancel_right`, e.g. prove it by `simp [Equiv.sum_comp, add_sub_cancel]`
  applied in the forward direction, or use `Finset.sum_congr` after mapping.
  Then rebuild; only after that may README/CHANGELOG assert T1 for it.

### F2 [MAJOR] — The "fixed coset value" claim is mathematically false (stated in two docstrings)
- **Where:** `lean/QuantumIllusions/CosetProjection.lean:32-37` (module
  docstring: "For a unit `k' ∉ H` the ratio … is a *fixed coset value* — the
  image of `k'` in the quotient `(ZMod n)ˣ ⧸ H`") and
  `python/qil/moments.py:199-201` (`verify_coset_projection` docstring echoes
  it). Also the docstring cites the test key
  `width_ratio_not_d_H_strict`, but the real key is
  `width_ratio_not_d_outside_H_strict` (`moments.py:223`) — trivial, fix while
  there.
- **Evidence:** the ratio S_H(χ;k′)/S_H(χ;1) is neither constant on a coset nor
  a well-defined "image in the quotient" (the quotient `(ZMod n)ˣ/H` has order
  (n−1)/m and no distinguished element to identify a field value with).
  Counterexample run (n = 313, |H| = 4): with χ = 5·δ_g + 9·δ_g′, the four
  members of the single coset [2, 50, 263, 311] produce ratios
  {45, 127, 186, 268} — all distinct. With χ = δ_g (g ∈ H) the same ratio is 0
  for every k′ ∉ H — also not any "image" of a coset. There is no identity
  making the ratio a function of the coset; it depends on χ's restriction to
  the coset k′H (derivation: for a point mass δ_g,
  S_H(δ_g; k′) = c·k′g⁻¹·[g(k′)⁻¹ ∈ H] and 0 otherwise — already coset-scoped
  but χ-dependent).
- **Fix:** state only what is proved and tested: "for `k ∉ H` **no rescaling
  identity holds**: generically S_H(χ;k) ≠ k·S_H(χ;1), and the ratio depends on
  χ, not only on the coset of `k`." The genuinely proved facts are
  `cosetSum_rescale` (k ∈ H ⟹ equality) and the numerical mismatch checks.

### F3 [MINOR] — `moments.py` mischaracterizes the centroid-shift mechanism and understates its own generality
- **Where:** `python/qil/moments.py:3-5` ("they all share one mechanism:
  rescaling the summation index k → k·d⁻¹") vs `:20-25` (centroid-shift "is the
  same mechanism written with indicator functions"); `:145-152`
  (`centroid_shift` docstring presents asymmetry as a requirement
  "F: scalar indices of an asymmetric subset", assert at `:152` "F must be
  asymmetric"). `lean/QuantumIllusions/Moments.lean:17-20` also says the
  centroid identity is "the same statement" as the M₋₁/j=0 law.
- **Evidence:** (a) the centroid shift's reindex is a **translation**
  k ↦ k − d, not the dilation k ↦ k·d⁻¹ that powers the Mⱼ laws — the same
  *genre* (exact bijection of the summation index, Ω(n) to evaluate), a
  different mechanism; (b) the identity `|F|⁻¹(Σ_F k − Σ_{k:(k+d)∈F} k) = d`
  holds for **every** nonempty F ⊆ [1, n) — verified exhaustively for n = 7
  and n = 11 (10 608 cases, 0 failures), which includes symmetric F and F ∋ d.
  The Lean `CosetProjection.lean:49-52` docstring already admits this
  ("the reindexing identity behind it is unconditional"); the Python
  presentation does not.
- **Fix:** reword: the asymmetry (and 0 ∉ F) are the *log's* standing
  hypotheses, kept for faithfulness, not mathematical requirements; the
  mechanism is index translation; the audit's own brute force shows the
  hypothesis is superfluous. Optionally add a small test asserting the formula
  also holds for a symmetric F, recording exactly that audit finding.

### F4 [MINOR] — `centroid_shift` silently assumes F ⊆ [0, n); the `≠ 0` guard is backwards
- **Where:** `python/qil/moments.py:145-159`.
- **Evidence:** s1 sums raw entries (`:154`), and s2's membership test
  `(k + d) % n in Fset` (`:157`) compares residues against raw entries, so an
  out-of-range entry (negative, ≥ n, or a reducible duplicate) silently never
  matches and the formula corrupts (e.g. F = [320] with n = 313 yields garbage,
  no error). The asymmetry assert (`:152`) *does* reduce (`k % n`), so the
  function's own checks are inconsistent about the domain. Additionally, the
  guard `and (k + d) % n != 0` (`:157`) is redundant for F ⊆ [1, n) — and for
  the one case it is meant to protect (0 ∈ F, allowed if the assert were
  removed) it *breaks* the identity: the j = 0 conic term k = (0−d) mod n is
  exactly the contribution that makes 0 ∈ F work (hand check, n = 7, F = {0,1},
  d = 3: guarded gives 5 ≠ 3, unguarded gives 3 = d).
- **Fix:** reduce at entry (`F = sorted({k % n for k in F})`) or assert
  `0 ≤ k < n`; drop or justify the `≠ 0` guard in a comment (it only matters
  for 0 ∈ F, where it is wrong).

### F5 [MINOR] — `verify_coset_projection`'s negative checks: a vacuous-pass path and a missed pin
- **Where:** `python/qil/moments.py:217-223`.
- **Evidence:** (a) if `candidates` were empty (H = (Z/n)ˣ, m = n − 1),
  `mismatches >= len(candidates) - 2` is `0 ≥ -2` = True — the "strict" flag
  passes with zero evidence; `mismatches > 0` would correctly fail, but the
  strict companion cannot rescue it. Not triggered by the current tests
  (|H| ≤ 26 ≪ 312, candidates always exactly 25), but the audit-API is
  vacuity-susceptible; (b) the log's own negative claim ("for d = 73 ∉ H it
  fails 7/7", claims-inventory §9 Test 1) is not pinned: candidates are the
  first 25 integers ≥ 2 outside H, which do not include d = 73.
- **Fix:** assert `candidates` non-empty; add d = 73 (the audit's key for
  n = 313) to the candidate list so the log's exact claim is checked verbatim;
  consider renaming the `width_ratio_*` keys to something descriptive
  (`outside_H_mismatch_exists`, `outside_H_mismatch_strict`).

### F6 [MINOR] — Dead assertion in `test_moments.py`
- **Where:** `python/tests/test_moments.py:58`:
  `assert lhsm == (d * lhs1) % n or True  # not a claim; kept for debugging`.
- **Evidence:** `X or True` is a tautology; the line can never fail. In a
  suite whose purpose is precision, a tautological `assert` is a trap for
  future readers (and the relation it names is not a law of the algebra).
- **Fix:** delete the line (the comment does not excuse it).

### F7 [MINOR] — Repo self-description outpaces the buildable artifact
- **Where:** `README.md:64-66`, `docs/methodology.md:20-21`, and — as of the
  end of this review — `docs/claims-status.md` (landed by the concurrent
  agent at 01:54) and `paper/quantum-illusions-and-limits.md` (01:52):
  claims-status.md's summary counts T1 as "4 theorem families … moment law;
  **coset+centroid**".
- **Evidence:** the tier definition (methodology.md:20-21) requires
  "`lake build` passes, no `sorry`" — `lake build` **fails** on exactly the
  coset+centroid file (F1), so the T1 count is currently wrong in the same
  way in README *and* the newly-landed status table and paper. (When my
  review started, `docs/claims-status.md` and the paper did not exist at all;
  they were being written concurrently.)
- **Fix:** make `lake build` green (preferred, F1) or downgrade
  `CosetProjection`'s entries to "T1 (pending build fix)" in README,
  claims-status.md, and the paper, in the same edit.

### F8 [NIT] — `ChordLaw.lean` docstring is *weaker* than the proven statement
- **Where:** `ChordLaw.lean:11` ("characteristic ≠ 2"),
  `:47-49` ("valid in every characteristic different from 2 (in fact in every
  commutative ring…)").
- **Evidence:** the identities are ℤ-polynomial consequences of the
  hypotheses (`linear_combination h₁ + h₂ − 2*hs` is a formal identity), so
  they are kernel-true in **every** field, including characteristics 2 and 3;
  the `[Field K]` variable does not carry a characteristic restriction. Only
  the *elliptic-curve reading* (smooth curve, group law) needs char ∉ {2,3},
  and that reading is not formalized here at all. The parenthetical admits
  commutative-ring generality that the section variable doesn't deliver.
- **Fix:** say "polynomial identities, valid over any field (any
  characteristic); the curve-level reading applies in char ≠ 2, 3" or upgrade
  `chord_law_polynomial` to `CommRing K` for a one-word gain of generality.

### F9 [NIT] — Homomorphism vs isomorphism wording
- **Where:** `python/qil/moments.py:16-17` ("a group homomorphism … whenever
  M₋₁(φ; G) != 0").
- **Evidence:** P ↦ M₋₁(φ;P) is a homomorphism for *every* φ; the condition
  M₋₁(G) ≠ 0 is what makes it injective (hence an isomorphism, |E| = n = |Z/n|),
  which is the log's actual claim.
- **Fix:** "…an *isomorphism onto (Z/n, +)* exactly when M₋₁(φ;G) ≠ 0."

### F10 [NIT] — Stray scratch file `Probe.lean`
- **Where:** `lean/QuantumIllusions/Probe.lean` (unimported `#check` scratch),
  not present in README's layout list.
- **Fix:** delete it or move under a `scripts/`-style target excluded from
  `lake build` root imports.

### F11 [NIT] — Lean/Python candidate conventions differ (record only; sound in both)
- **Where:** `RadonSieve.lean:113-115` (survivors over all of F, including 0)
  vs `radon.py:134` (candidates in [1, n)); `Moments.lean:34-35` (sums over all
  k : ZMod n, including k = 0) vs `moments.py:55-63` (k ∈ [1, n)).
- **Evidence:** both conventions satisfy the respective laws (the kernel checks
  the full-ZMod n versions; my derivations verify the [1, n) versions; Python
  tests pass). d = 0 is never a legitimate secret key, so the difference is
  immaterial to soundness.
- **Fix (optional):** one docstring sentence stating the convention pair.

### F12 [NIT] — Sieve test suite: brittleness-style checks, no explicit non-vacuity assertion
- **Where:** `python/tests/test_radon.py:94-101` (per-pair certificate loop),
  `:173-209` (hardcoded 10-seed recovery-rate table).
- **Evidence:** I verified every (n, m) case has discordant pairs (min 6 at
  n=31, m=5), so the loops are currently non-vacuous, but nothing asserts it;
  at m = 5 on n = 31 the no-discordance probability is ~1e-2 per seed, so a
  future edit could silently hollow the test. The hardcoded
  recovery-rate table pins exact observed rates — a change-detector by design;
  acceptable for a reproducibility suite, worth a comment saying so.
- **Fix:** assert `discordant_pair_count > 0` in
  `test_sieve_never_excludes_true_key…` (the positive direction
  `test_certificate_negative_direction` already does the equivalent at m = 40).

### Positive-verification note (out of my listed scope, for completeness)
The full pytest run is currently **red** because of one failure in
`tests/test_spectral_bound.py::test_parseval_identity` — a file added by a
concurrent agent at 01:44, not reviewed here. Every test in the files I was
asked to review passes; the strict-xfail is genuinely failing-as-designed.

---

## Answers to the specific questions

**Q1 — ChordLaw.lean.** All five theorems are correctly stated and
kernel-verified (sorry-free axioms). `chord_law` is the correct linearization:
I re-derived that LHS − RHS collapses to h₁ + h₂ − 2·hs after `subst ht`
(polynomial identity), and that division by (x₁ − x₂)² = (t − 1)²x₂² converts
`chord_law_polynomial` into the stated field form. Hypotheses are exactly
right: given `ht`, `hx₂ ∧ ht1 ⟺ x₁ ≠ x₂` (shown in-file at :70-74), which is
both what the LHS division and the RHS denominator (1 − t)² need — no missing
nonzero condition, no extra strength (hx₂ is implied by x₁ ≠ x₂ but is the
natural pairing with ht1; keeping both is fine). `hs` is a *definition* of s,
not a restriction, since s always exists when x₂ ≠ 0. `shor_numerator_factorization`:
the implicit requirement s² ≠ t³ **is** present (`hD`, :110) and is genuinely
needed (u, w are undefined without it); I verified the cross-multiplied
identity by hand — all ten monomials match. Cross-check vs numerics: the
(∈H-squared) statement uses parametrized u, w; `kummer.py:29-35` correctly
documents the bridge (on the conic, u = u′ whenever s² ≠ t³, u ≠ 0), and the
numeric (A3) test cross-multiplies with the *actual* u, w — consistent.
`kummer_conic` misses nothing: it is a one-line polynomial consequence of
h₁, h₂, ht; no division, no nonzero hypotheses needed. Finding F8 (char-2
docstring) is the only defect in this file.

**Q2 — RadonSieve.lean.** The certificate direction is **correct**: `Certifies`
concludes `slope ≠ d` (certificate_sound :71-72), exactly the right direction —
a discordant pair certifies the slope is *not* the key, and I verified the proof
by hand (slope = d ⟹ a + db = a′ + db′ ⟹ χ-vales equal, contradiction) and the
sign convention matches the Python (`d_ij = −(a_i − a_j)(b_i − b_j)⁻¹`,
radon.py:131; same normalization as Lean's `slope * (q.b − q'.b) = −(q.a − q'.a)`).
`excludedSet_sound` is the strongest true version: it quantifies over **every**
excluded slope (no stricter universal statement is true). `slopeOf` divides by
q.b − q′.b; in a Mathlib field a/0 = 0 so it is total but meaningless at
q.b = q′.b — and it is **never** used there: `discordantPairs` filters
`p.1.b − p.2.b ≠ 0` (:94) and `discordant_slope_excluded` assumes `hb`
(:84). The module docstring does **not** overclaim: it explicitly puts the
efficiency side outside what is proved (:36-39). This module passes adversarial
review unconditionally (kernel-verified, matching numerics).

**Q3 — Moments.lean.** `moment_rescale` is correct for **all** j : ℕ including
j = 0: the j = 0 instance is M₀(χ;d) = (d⁰)⁻¹M₀(χ;1) = M₀(χ;1) — the
"χ-mass dilation invariance", non-trivial and true by the same bijection; it
does not degenerate into anything false (proof handles j = 0 via
`pow_ne_zero 0 hd` = 1 ≠ 0; kernel-checked). Constants are right:
(d^j)⁻¹ = d⁻ʲ in the field (ZMod n, n prime), matching Python's
`pow(inv_mod(d,n), j, n)` — and matching the log's m_j(Q) = d⁻ʲ m_j(G)
(inventory Wave 18, Test 3). Hypotheses: j ≥ 0 is guaranteed *by type* (j : ℕ,
no hypothesis needed); **d ≠ 0 is genuinely required and present** — without
it, the statement is false for both j ≥ 1 (0ʲ⁻¹-scaled RHS = 0 ≠ LHS) and j = 0
(S_{k}χ(0) = 0 ≠ M₀(χ;1) in general). n prime is needed for ZMod n to be a
field ([Fact n.Prime] present), and `mulPerm` only uses field facts
(`mul_inv_cancel₀`/`inv_mul_cancel₀`), so "unit vs nonunit" is a non-issue: in
ZMod n with n prime every nonzero element is a unit; the proof never needs
more than d·d⁻¹ = 1. `Equiv.sum_comp` usage is a legitimate bijection
reindex of a finite sum. The docstring's j = 0 ⇒ "M₋₁ law" remark is correct
but only as a corollary: applying the j = 0 case to χ(m) := m⁻¹φ(m) gives
d⁻¹M₋₁(φ;d) = M₋₁(φ;1), i.e. M₋₁(φ;d) = d·M₋₁(φ;1) after multiplying by d
(hand-verified, matches the Python j = −1 law). NIT: that corollary is not
stated as a theorem in-file; adding `moment_minus1` would close the
docstring-formalization gap.

**Q4 — Python moments.** `coset_sum`'s rescaling holds for d ∈ H and fails
generically outside: verified by hand (substitution g = hk gives
S_H(χ;k) = k·Σg⁻¹χ(g) iff k ∈ H), by the passing tests, and by my point-mass
probe (rescale law: True for all d ∈ H |H| = 4, n = 313). The positive check
(`d_in = H[len//2] ∈ H`) is genuine (d_in ≠ 1 for all m tested). The negative
"width_ratio" logic is *mostly* coherent but has the two weaknesses of F5
(vacuous-pass path for the strict flag when candidates is empty; the log's
d = 73 negative case not pinned) plus the false "fixed coset value" prose (F2).
The claim "for a d′ outside H the ratio is a fixed coset value" is refuted
decisively (ratios {45, 127, 186, 268} across one coset).
`centroid_shift`'s algebra: **correct** — the identity
d = |F|⁻¹(Σ_F k − Σ_{k:(k+d)∈F} k) is an exact translation reindex valid for
any nonempty F ⊆ [0, n); exhaustive brute force n = 7/11 (10 608 cases,
including F = {1,2,4} with all d, symmetric F, and d ∈ F) shows zero failures,
including asymmetric and symmetric sets; the asymmetry/guard details are
findings F3/F4 but do not affect the tested path. `verify_coset_projection`
cannot pass vacuously in its *positive* and `not_d_outside_H` checks (a vacuous
CEmpty result would fail them), only the strict variant can (F5).

**Q5 — T1 faithfulness.**
- **Faithful as of now:** ChordLaw.lean (all five theorems — statements match
  docstrings, hypotheses minimal, kernel-verified sorry-free); RadonSieve.lean
  (all four theorems, certificate-direction and exclusion-soundness exactly
  right); Moments.lean (`moment_rescale`, `mulPerm`).
- **Not faithful:** CosetProjection.lean does not compile (F1), so the
  coset-projection law and the Lean-stated centroid-shift identity are **not**
  T1 despite README/CHANGELOG claims; its module docstring additionally states
  a false mathematical claim (F2) echoed in moments.py.

---

## VERDICT: agree-with-fixes

The mathematical core under review is sound where the kernel has checked it —
I could not falsify any built Lean theorem, and the Python-verified numbers I
sampled (|H| set, |F| = 79/d = 73, 2⁶·3·149·631, twins p ↦ n, C(79) = 78·79²)
all match the inventory and the tests. The audit's negative findings (RadonSieve
exclusion direction, signed-vs-literal energy encoding) are correct. The
blocking defect is the unbuilt coset-projection/centroid file that the README
already advertises as proved.

**Required fixes:**
- F1: make `lake build` green (fix the three errors in `CosetProjection.lean`),
  or downgrade README/CHANGELOG/methodology T1 claims for the coset-projection
  and centroid-shift identities. `make verify` must succeed before this
  repository can claim T1 for Wave 18's coset tower.
- F2: delete/correct the false "fixed coset value" sentence in both
  `CosetProjection.lean` (module docstring) and `moments.py`
  (`verify_coset_projection` docstring); align the cited test-key name.

**Optional improvements (advisory):**
- F3/F4: reword the centroid-shift mechanism (translation, not dilation),
  note the asymmetry hypothesis is superfluous (with the brute-force test as
  evidence), and validate/reduce the input domain of `centroid_shift`.
- F5: assert `candidates` non-empty; pin the log's d = 73 negative case.
- F6: remove the dead `assert … or True` line.
- F7: sync the T1 tier counts in README / `docs/claims-status.md` / paper with
  what actually builds (either fix F1 or downgrade coset+centroid to pending
  in the three documents, consistently).
- F8/F9: char-2 docstring precision; homomorphism→isomorphism wording.
- F10: remove the stray `Probe.lean`.
- F12: assert non-vacuity of discordant pairs in the sieve-soundness test.
- Add `moment_minus1` as an explicit Lean corollary so the j = 0/M₋₁ docstring
  remark in moments.py and Moments.lean is a theorem, not prose.
