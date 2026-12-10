/-
Copyright (c) 2026 Francesco Giannicola and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
-/
import Mathlib

/-!
# The chord law on `y² = x³ + b` and the linearization of Shor's numerator

This file formalizes the algebraic core of "Wave 12" of the source research
log: on a short-Weierstrass curve `y² = x³ + b`, the `x`-coordinate of the
group sum of two points is, in the Kummer quotient coordinates

* `t = x₁ / x₂`
* `u = x₂³`
* `s = (y₁ y₂ - b) / x₂³`   (i.e. `w = y₁ y₂ = s u + b`)

given by the *linear* expression

`x(P₁ + P₂) = x₂ * (t² + t - 2 s) / (1 - t)²`,

and the Shor numerator `N = 2b + (t² + t)u - 2w` factorizes as

`N = b (2s - t² - t) (2s - t³ - 1) / (s² - t³)`.

Both are the exact identities verified numerically on real secp256k1 in
`python/qil/kummer.py` (see also `python/tests/test_kummer.py`); here they are
proved symbolically as polynomial and field identities over an arbitrary
field.  The corollary is the classical rationalization of the Kummer surface
`Kum(E × E)` modulo the diagonal `μ₃`-action.
-/

namespace QuantumIllusions

section ChordLaw

variable {K : Type*} [Field K]

/-- **Chord-law linearization (division-free form).**
For two points `(x₁, y₁)`, `(x₂, y₂)` of `y² = x³ + b` with `x₁ = t x₂` and
`y₁ y₂ = s x₂³ + b`, the numerator of the chord-law `x`-coordinate of the sum
equal `(t² + t - 2s) x₂³`:

`(y₁ - y₂)² - (x₁ - x₂)² (x₁ + x₂) = (t² + t - 2s) x₂³`.

This is a pure polynomial identity, valid over every commutative ring (all
characteristics; the proof is a formal integer-polynomial combination of the
three hypotheses).  The `[Field K]` variable serves the division-form
corollaries below; the *elliptic-curve group-law* reading of the formulas
additionally needs characteristic ≠ 2, 3, which is not used at this algebraic
level. -/
theorem chord_law_polynomial (b x₁ x₂ y₁ y₂ t s : K)
    (h₁ : y₁ ^ 2 = x₁ ^ 3 + b) (h₂ : y₂ ^ 2 = x₂ ^ 3 + b)
    (ht : x₁ = t * x₂) (hs : y₁ * y₂ = s * x₂ ^ 3 + b) :
    (y₁ - y₂) ^ 2 - (x₁ - x₂) ^ 2 * (x₁ + x₂)
      = (t ^ 2 + t - 2 * s) * x₂ ^ 3 := by
  subst ht
  linear_combination h₁ + h₂ - 2 * hs

/-- **Chord-law linearization (field form).**
The `x`-coordinate of `P₁ + P₂` computed by the chord law equals
`x₂ (t² + t - 2s) / (1 - t)²`. -/
theorem chord_law (b x₁ x₂ y₁ y₂ t s : K)
    (h₁ : y₁ ^ 2 = x₁ ^ 3 + b) (h₂ : y₂ ^ 2 = x₂ ^ 3 + b)
    (ht : x₁ = t * x₂) (hs : y₁ * y₂ = s * x₂ ^ 3 + b)
    (hx₂ : x₂ ≠ 0) (ht1 : 1 - t ≠ 0) :
    ((y₁ - y₂) / (x₁ - x₂)) ^ 2 - x₁ - x₂
      = x₂ * (t ^ 2 + t - 2 * s) / (1 - t) ^ 2 := by
  have htne : t ≠ 1 := by
    intro h
    exact ht1 (by rw [h]; ring)
  have hx12 : x₁ - x₂ ≠ 0 := by
    rw [ht]
    have : t * x₂ - x₂ = (t - 1) * x₂ := by ring
    rw [this]
    exact mul_ne_zero (sub_ne_zero.mpr htne) hx₂
  subst ht
  have key := chord_law_polynomial b (t * x₂) x₂ y₁ y₂ t s h₁ h₂ rfl hs
  field_simp
  linear_combination (t - 1) ^ 2 * key

/-- **Kummer conic.** With `t = x₁/x₂`, `u = x₂³` and `w = y₁ y₂`, the pair
`(u, w)` lies on the conic `w² = (t³ u + b)(u + b)`: the affine model of the
Kummer surface `Kum(E × E)` in the quotient coordinates. -/
theorem kummer_conic (b x₁ x₂ y₁ y₂ t : K)
    (h₁ : y₁ ^ 2 = x₁ ^ 3 + b) (h₂ : y₂ ^ 2 = x₂ ^ 3 + b) (ht : x₁ = t * x₂) :
    (y₁ * y₂) ^ 2 = (t ^ 3 * x₂ ^ 3 + b) * (x₂ ^ 3 + b) := by
  have : (y₁ * y₂) ^ 2 = y₁ ^ 2 * y₂ ^ 2 := by ring
  rw [this, h₁, h₂, ht]
  ring

/-- **Rational parametrization of the conic** (the `μ₃`-quotient `Kum(E×E)/μ₃`
is rational).  Substituting `w = s u + b` into the conic and solving for `u`
produces
`u = b (t³ + 1 - 2s)/(s² - t³)`, `w = -b (s - 1)(s - t³)/(s² - t³)`,
and these satisfy both the line equation and the conic. -/
theorem kummer_parametrization (b t s : K) (hD : s ^ 2 - t ^ 3 ≠ 0) :
    let u := b * (t ^ 3 + 1 - 2 * s) / (s ^ 2 - t ^ 3)
    let w := -b * (s - 1) * (s - t ^ 3) / (s ^ 2 - t ^ 3)
    w = s * u + b ∧ w ^ 2 = (t ^ 3 * u + b) * (u + b) := by
  dsimp only
  constructor
  · field_simp
    ring
  · field_simp
    ring

/-- **Shor-numerator factorization.**  With `u`, `w` as in
`kummer_parametrization`, the Shor numerator
`N = 2b + (t² + t)u - 2w` factors completely over the `(t, s)` coordinates:
`N = b (2s - t² - t)(2s - t³ - 1)/(s² - t³)`. -/
theorem shor_numerator_factorization (b t s : K) (hD : s ^ 2 - t ^ 3 ≠ 0) :
    let u := b * (t ^ 3 + 1 - 2 * s) / (s ^ 2 - t ^ 3)
    let w := -b * (s - 1) * (s - t ^ 3) / (s ^ 2 - t ^ 3)
    2 * b + (t ^ 2 + t) * u - 2 * w
      = b * (2 * s - t ^ 2 - t) * (2 * s - t ^ 3 - 1) / (s ^ 2 - t ^ 3) := by
  dsimp only
  field_simp
  ring

/-- **Shor numerator, one-line form.**  The numerator is literally
`(t² + t - 2s) u` once `w = s u + b` is imposed: the "linearization" of the
log, in its most elementary shape. -/
theorem shor_numerator_linear (b t u w s : K) (hs : w = s * u + b) :
    2 * b + (t ^ 2 + t) * u - 2 * w = (t ^ 2 + t - 2 * s) * u := by
  rw [hs]
  ring

end ChordLaw

end QuantumIllusions
