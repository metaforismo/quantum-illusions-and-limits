/-
Copyright (c) 2026 Francesco Giannicola and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
-/
import Mathlib

/-!
# Soundness of the 1-bit sieve (Wave 13)

The source log's "1-bit Radon sieve" for the discrete logarithm on a cyclic
group of prime order `n` works as follows.  Queries are pairs
`(a, b) ∈ (Z/n)²`; each query returns one bit

`s(a, b) = χ(a + d b)`,

where `d` is the secret key and `χ : Z/n → Bool` is any bit-valued
observable of the group element `(a + d b) G` (e.g. `χ(k) = LSB(x(kG))`).

The engine of the sieve is the following one-line certificate: if two
queries `(a, b)`, `(a', b')` are *discordant* (`b ≠ b'` and
`s(a, b) ≠ s(a', b')`), then the slope

`d' = -(a - a') / (b - b')`

of the line through the two query points is **provably not** the secret key.
Indeed, if `d'` were the key, the two points `a + d b` and `a' + d b'` would
coincide, hence the bits would be equal.

This file proves, for an arbitrary field `F`:

* `certificate_sound` — the certificate is sound;
* `excludedSet_sound` — every key excluded by a family of queries is not the
  secret key;
* `key_mem_survivors` — the secret key always survives the sieve.

The *efficiency* side (how many queries are needed before the survivor set
collapses to `{d}`) is a counting/statistics statement verified numerically
in `python/qil/radon.py`; it is not proved here, and the audit explicitly
records that the log's threshold constant is optimistic.
-/

namespace QuantumIllusions

open Finset

/-- A query in the 2D box of the sieve: the coefficients `(a, b)` of the
group element `a G + b Q`. -/
structure Query (F : Type*) where
  a : F
  b : F
deriving DecidableEq

section Sieve

variable {F : Type*} [Field F] [DecidableEq F]

/-- `Certifies χ d slope q q'` : the query pair `(q, q')` is discordant under
the true key `d` and pins down the candidate slope `slope` of the line through
the two query points. -/
def Certifies (χ : F → Bool) (d slope : F) (q q' : Query F) : Prop :=
  q.b - q'.b ≠ 0 ∧
  χ (q.a + d * q.b) ≠ χ (q'.a + d * q'.b) ∧
  slope * (q.b - q'.b) = -(q.a - q'.a)

/-- The slope of the line through two query points. -/
noncomputable def slopeOf (q q' : Query F) : F :=
  -(q.a - q'.a) / (q.b - q'.b)

/-- **Certificate soundness.**  A discordant pair excludes its slope: the
secret key cannot be that slope. -/
theorem certificate_sound {χ : F → Bool} {d slope : F} {q q' : Query F}
    (h : Certifies χ d slope q q') : slope ≠ d := by
  obtain ⟨hb, hdisc, hslope⟩ := h
  intro hsd
  have hmul : d * (q.b - q'.b) = -(q.a - q'.a) := by
    rw [← hsd]
    exact hslope
  have hsame : q.a + d * q.b = q'.a + d * q'.b := by
    linear_combination hmul
  exact absurd (congrArg χ hsame) hdisc

/-- The slope of a discordant pair, in closed form, is excluded. -/
theorem discordant_slope_excluded {χ : F → Bool} {d : F} {q q' : Query F}
    (hb : q.b - q'.b ≠ 0) (hdisc : χ (q.a + d * q.b) ≠ χ (q'.a + d * q'.b)) :
    slopeOf q q' ≠ d := by
  refine certificate_sound ⟨hb, hdisc, ?_⟩
  rw [slopeOf]
  field_simp [hb]

/-- The ordered pairs of queries that are discordant under the true key. -/
noncomputable def discordantPairs (χ : F → Bool) (d : F) (qs : Finset (Query F)) :
    Finset (Query F × Query F) :=
  (qs ×ˢ qs).filter fun p =>
    p.1.b - p.2.b ≠ 0 ∧ χ (p.1.a + d * p.1.b) ≠ χ (p.2.a + d * p.2.b)

/-- The set of candidate keys certified impossible by a family of queries. -/
noncomputable def excludedSet (χ : F → Bool) (d : F) (qs : Finset (Query F)) :
    Finset F :=
  (discordantPairs χ d qs).image fun p => slopeOf p.1 p.2

/-- **Exclusion soundness.**  Nothing in the excluded set is the secret key:
every certificate produced by the sieve is a valid refutation. -/
theorem excludedSet_sound (χ : F → Bool) (d : F) (qs : Finset (Query F)) :
    ∀ slope ∈ excludedSet χ d qs, slope ≠ d := by
  intro slope hmem
  rw [excludedSet] at hmem
  obtain ⟨p, hp, rfl⟩ := Finset.mem_image.mp hmem
  rw [discordantPairs] at hp
  simp only [Finset.mem_filter, Finset.mem_product] at hp
  exact discordant_slope_excluded hp.2.1 hp.2.2

/-- The survivor set: candidates not excluded by the certificates. -/
noncomputable def survivors [Fintype F] (χ : F → Bool) (d : F)
    (qs : Finset (Query F)) : Finset F :=
  Finset.univ.filter fun s => s ∉ excludedSet χ d qs

/-- **The secret key always survives.**  The sieve never discards the truth. -/
theorem key_mem_survivors [Fintype F] (χ : F → Bool) (d : F)
    (qs : Finset (Query F)) : d ∈ survivors χ d qs := by
  simp only [survivors, Finset.mem_filter, Finset.mem_univ, true_and]
  intro h
  exact excludedSet_sound χ d qs d h rfl

end Sieve

end QuantumIllusions
