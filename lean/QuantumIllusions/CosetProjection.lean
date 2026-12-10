/-
Copyright (c) 2026 Francesco Giannicola and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
-/
import Mathlib

/-!
# The coset tower and the centroid shift (Wave 18)

This file formalizes the second wave of algebraic "Shor variants" in the source
research log: the *coset tower* and the *centroid-shift* identity.

## The coset projection

Let `n` be prime and let `H ≤ (ZMod n)ˣ` be a subgroup of the unit group.  For an
observable `χ : ZMod n → ZMod n` define the *coset sum*

`cosetSum H χ d = Σ_{h ∈ H} h⁻¹ · χ (h · d)`.

The core claim (`cosetSum_rescale`) is that for every unit `k ∈ H`,

`cosetSum H χ k = k · cosetSum H χ 1`.

Proof: `h ↦ k⁻¹ h` is a permutation of `H`, and the substitution turns
`h⁻¹ χ (h k)` into `h⁻¹ k χ (h) = k · (h⁻¹ χ h)`, the factor `k` pulling out of
the sum.  Here `cosetSum H χ d` evaluates `χ` at `↑h * d` (the *right* argument
is the coset representative), the convention used throughout this file and
matching `python/qil/moments.py`.  The unit `k` is written as `coeH H k`, the
value of the subgroup element under the coercion `↥H →* ZMod n`; this is
definitionally the composite coercion `(↑k : (ZMod n)ˣ) : ZMod n`.

## The honest caveat (why this is not an attack)

`cosetSum_rescale` holds *only* for `k ∈ H`.  For a unit `k' ∉ H` **no
rescaling identity holds**: generically `cosetSum H χ k' ≠ k' · cosetSum H χ 1`,
and the ratio does **not** depend only on the coset of `k'` — it varies across a
coset and depends on `χ` (falsified explicitly in adversarial review round 1:
for `n = 313`, `|H| = 4`, the four members of one coset give ratios
`{45, 127, 186, 268}`).  This is verified numerically in `python/qil/moments.py`
(`verify_coset_projection`, key `outside_H_mismatch_strict`).  As a consequence
the coset projection does not let one read off a generic key: only keys lying in
a chosen subgroup `H` admit the rescaling.  For secp256k1 the largest smooth
subgroup considered by the log has order `2^6 · 3 · 149 · 631 ≈ 1.8 × 10^7`,
i.e. a proportion `≈ 1.8 × 10^7 / (n - 1)` of `(ZMod n)ˣ`; a generic key lands
there with exponentially small probability.  The law is a genuine equivalence
but an empty attack surface.

## The centroid shift

The same computation written with indicator functions is the *centroid-shift*
identity (`centroid_shift`): the centroid of an asymmetric subset `F` of
`ZMod n` equals the centroid of its shift `F - d` plus `d · |F|`.  The standing
hypotheses of the log (`0 ∉ F`, no antipodal pair `k, -k` both in `F`, and
`|F| ≠ 0` in `ZMod n`) are carried as hypotheses even though the reindexing
identity itself is unconditional.
-/

namespace QuantumIllusions

open Finset

variable {n : ℕ} [Fact n.Prime]

/-- The residue of a subgroup element, packaged as a monoid homomorphism
`↥H →* ZMod n` (the subgroup inclusion followed by the unit coercion).  It is
definitionally the composite coercion `(↑x : (ZMod n)ˣ) : ZMod n`. -/
def coeH (H : Subgroup (ZMod n)ˣ) : H →* ZMod n :=
  (Units.coeHom (ZMod n)).comp H.subtype

/-- The *coset sum* of an observable `χ` at scalar `d`, over a subgroup
`H ≤ (ZMod n)ˣ`:

`cosetSum H χ d = Σ_{h ∈ H} h⁻¹ · χ (h · d)`.

The observable is evaluated at `↑h * d`, i.e. the coset representative `d` sits
on the *right*. -/
noncomputable def cosetSum (H : Subgroup (ZMod n)ˣ) (χ : ZMod n → ZMod n)
    (d : ZMod n) : ZMod n := by
  classical
  exact ∑ h : H, coeH H (h⁻¹) * χ (coeH H h * d)

/-- **Coset-projection rescaling law (Wave 18).**

For a prime `n`, a subgroup `H ≤ (ZMod n)ˣ`, an observable `χ`, and every unit
`k ∈ H`, the coset sum rescales by the unit itself:

`cosetSum H χ k = k · cosetSum H χ 1`.

The hypothesis `k ∈ H` is essential: for `k ∉ H` no rescaling identity holds
(generically the ratio differs from `k`, and it is not a function of the coset
of `k` alone — see the module docstring). -/
theorem cosetSum_rescale (H : Subgroup (ZMod n)ˣ) (χ : ZMod n → ZMod n)
    (k : H) :
    cosetSum H χ ((k : (ZMod n)ˣ) : ZMod n) =
      ((k : (ZMod n)ˣ) : ZMod n) * cosetSum H χ 1 := by
  classical
  change cosetSum H χ (coeH H k) = coeH H k * cosetSum H χ 1
  unfold cosetSum
  rw [mul_sum]
  let e : H ≃ H :=
    { toFun := fun h => k⁻¹ * h
      invFun := fun h => k * h
      left_inv := fun h => by group
      right_inv := fun h => by group }
  rw [← Equiv.sum_comp e
    (fun h : H => coeH H (h⁻¹) * χ (coeH H h * coeH H k))]
  refine sum_congr rfl ?_
  intro h _
  simp only [mul_one]
  change coeH H ((k⁻¹ * h)⁻¹) * χ (coeH H (k⁻¹ * h) * coeH H k) =
    coeH H k * (coeH H (h⁻¹) * χ (coeH H h))
  have harg : coeH H (k⁻¹ * h) * coeH H k = coeH H h := by
    rw [← map_mul]
    congr 1
    rw [mul_assoc, mul_comm h k, ← mul_assoc, inv_mul_cancel, one_mul]
  have hcoef : coeH H ((k⁻¹ * h)⁻¹) = coeH H k * coeH H (h⁻¹) := by
    rw [← map_mul]
    congr 1
    rw [mul_inv_rev, inv_inv, mul_comm]
  rw [hcoef, harg]
  ring

/-- Helper: the shifted indicator sum over all of `ZMod n` is the shifted
centroid, `Σ_k k · [k + d ∈ F] = Σ_{j ∈ F} (j - d)`. -/
theorem sum_ite_shift (F : Finset (ZMod n)) (d : ZMod n) :
    (∑ k : ZMod n, k * (if k + d ∈ F then (1 : ZMod n) else 0)) =
      ∑ j ∈ F, (j - d) := by
  have hcongr : ∀ k : ZMod n, k * (if k + d ∈ F then (1 : ZMod n) else 0)
      = (if k + d ∈ F then k else 0) := by
    intro k
    by_cases h : k + d ∈ F <;> simp [h]
  simp only [hcongr]
  rw [← Finset.sum_filter]
  have himg : Finset.univ.filter (fun k : ZMod n => k + d ∈ F) =
      F.image (fun j => j - d) := by
    ext k
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
    constructor
    · intro hk
      exact ⟨k + d, hk, by simp⟩
    · rintro ⟨j, hj, hjk⟩
      rw [← hjk]
      simpa using hj
  rw [himg, Finset.sum_image]
  intro a _ b _ hab
  exact sub_left_inj.mp hab

/-- **Centroid-shift identity (Wave 18).**

For an asymmetric subset `F ⊆ ZMod n` (`0 ∉ F`, no antipodal pair `k, -k`) of
nonzero cardinality, and any shift `d`, the centroid of `F` equals the centroid
of the shifted set plus `d · |F|`:

`Σ_{j ∈ F} j = Σ_k k · [k + d ∈ F] + d · |F|`.

Equivalently `d = (centroid F - centroid (F - d)) / |F|`, the log's key-recovery
formula.  The reindexing identity behind it is unconditional; the asymmetry and
nonzero-count hypotheses are the standing hypotheses of the log. -/
theorem centroid_shift (F : Finset (ZMod n)) (d : ZMod n)
    (h0 : 0 ∉ F) (hasymm : ∀ k ∈ F, -k ∉ F) (hcard : (F.card : ZMod n) ≠ 0) :
    (∑ j ∈ F, j) =
      (∑ k : ZMod n, k * (if k + d ∈ F then (1 : ZMod n) else 0))
        + d * (F.card : ZMod n) := by
  have _setup : (0 ∉ F) ∧ (∀ k ∈ F, -k ∉ F) ∧ (F.card : ZMod n) ≠ 0 :=
    ⟨h0, hasymm, hcard⟩
  rw [sum_ite_shift, Finset.sum_sub_distrib]
  have hconst : (∑ j ∈ F, d) = d * (F.card : ZMod n) := by
    rw [Finset.sum_const, nsmul_eq_mul, mul_comm]
  rw [hconst]
  ring

end QuantumIllusions
