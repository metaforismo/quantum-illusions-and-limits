/-
Copyright (c) 2026 Francesco Giannicola and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
-/
import Mathlib

/-!
# Moment-sum laws on `ZMod n` (Waves 17-18)

This file formalizes the exact rescaling law behind the whole family of
"algebraic Shor variants" in the source log: for a cyclic group of prime
order `n`, any observable `χ : ZMod n → ZMod n` of the scalar index, and any
nonzero key `d`,

`Mⱼ(χ; d) = (d ^ j)⁻¹ * Mⱼ(χ; 1)`  where  `Mⱼ(χ; d) = Σ_k k ^ j * χ (k * d)`

(the substitution `k ↦ k d` is a bijection of `ZMod n`).  The case `j = 0`
is the "M₋₁" law of the log: `P ↦ Σ_k k⁻¹ χ (k · s(P))` is additive in the
scalar (formalized as `momentMinus1_rescale`).  The centroid-shift identity
of the same wave is a *translation* reindex of the summation variable,
formalized separately in `CosetProjection.lean`: it shares the Ω(n)
evaluation wall but not the dilation mechanism.

Consequence (made explicit in the audit): the *evaluation* of `Mⱼ` costs
`n` oracle calls; the algebra never removes the `Ω(n)` wall.
-/

namespace QuantumIllusions

open Finset

variable {n : ℕ} [Fact n.Prime]

/-- The weight-`j` moment of an observable `χ` read along the multiples of
the key `d`: `Mⱼ(χ; d) = Σ_{k ∈ ZMod n} k ^ j * χ (k * d)`. -/
noncomputable def moment (j : ℕ) (χ : ZMod n → ZMod n) (d : ZMod n) : ZMod n :=
  ∑ k : ZMod n, k ^ j * χ (k * d)

/-- The permutation `k ↦ k * d` of `ZMod n` for nonzero `d`. -/
noncomputable def mulPerm (d : ZMod n) (hd : d ≠ 0) : ZMod n ≃ ZMod n where
  toFun k := k * d
  invFun k := k * d⁻¹
  left_inv k := by simp [mul_assoc, mul_inv_cancel₀ hd]
  right_inv k := by simp [mul_assoc, inv_mul_cancel₀ hd]

/-- **Moment rescaling law.** -/
theorem moment_rescale (j : ℕ) (d : ZMod n) (hd : d ≠ 0)
    (χ : ZMod n → ZMod n) :
    moment j χ d = (d ^ j)⁻¹ * moment j χ 1 := by
  have h₁ : ∑ k : ZMod n, (k * d) ^ j * χ (k * d) =
      ∑ h : ZMod n, h ^ j * χ h :=
    Equiv.sum_comp (mulPerm d hd) fun h => h ^ j * χ h
  have h₂ : ∑ k : ZMod n, (k * d) ^ j * χ (k * d) =
      d ^ j * ∑ k : ZMod n, k ^ j * χ (k * d) := by
    rw [mul_sum]
    apply sum_congr rfl
    intro k _
    rw [mul_pow]
    ring
  have hmain : d ^ j * moment j χ d = moment j χ 1 := by
    rw [h₂] at h₁
    simpa only [moment, mul_one] using h₁
  calc moment j χ d
      = ((d ^ j)⁻¹ * d ^ j) * moment j χ d := by
        rw [inv_mul_cancel₀ (pow_ne_zero j hd), one_mul]
    _ = (d ^ j)⁻¹ * (d ^ j * moment j χ d) := by ring
    _ = (d ^ j)⁻¹ * moment j χ 1 := by rw [hmain]

/-- The `M₋₁` moment: `M₋₁(χ; d) = Σ_k k⁻¹ · χ (k · d)`. -/
noncomputable def momentMinus1 (χ : ZMod n → ZMod n) (d : ZMod n) : ZMod n :=
  ∑ k : ZMod n, k⁻¹ * χ (k * d)

/-- **The `M₋₁` rescaling law** (the `j = -1` companion of `moment_rescale`,
obtained from its `j = 0` case applied to the observable `k ↦ k⁻¹ · χ k`):

`M₋₁(χ; d) = d · M₋₁(χ; 1)`.

This is the exact content of the log's "Maschke `M₋₁` isomorphism" (Wave 18);
as with all moment laws, evaluating it costs `n` oracle calls. -/
theorem momentMinus1_rescale (χ : ZMod n → ZMod n) (d : ZMod n) (hd : d ≠ 0) :
    momentMinus1 χ d = d * momentMinus1 χ 1 := by
  have h := moment_rescale (n := n) 0 d hd (fun k => k⁻¹ * χ k)
  simp only [moment, pow_zero, inv_one, one_mul, mul_one] at h
  have hstep : ∀ k : ZMod n, d * ((k * d)⁻¹ * χ (k * d)) = k⁻¹ * χ (k * d) := by
    intro k
    calc d * ((k * d)⁻¹ * χ (k * d))
        = d * ((d⁻¹ * k⁻¹) * χ (k * d)) := by rw [mul_inv_rev]
      _ = (d * (d⁻¹ * k⁻¹)) * χ (k * d) := by rw [← mul_assoc]
      _ = ((d * d⁻¹) * k⁻¹) * χ (k * d) := by rw [← mul_assoc]
      _ = (1 * k⁻¹) * χ (k * d) := by rw [mul_inv_cancel₀ hd]
      _ = k⁻¹ * χ (k * d) := by rw [one_mul]
  calc momentMinus1 χ d
      = ∑ k : ZMod n, k⁻¹ * χ (k * d) := rfl
    _ = d * ∑ k : ZMod n, (k * d)⁻¹ * χ (k * d) := by
        rw [Finset.mul_sum]
        exact sum_congr rfl fun k _ => (hstep k).symm
    _ = d * momentMinus1 χ 1 := by
        rw [h]
        simp [momentMinus1]

end QuantumIllusions
