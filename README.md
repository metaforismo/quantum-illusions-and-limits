# Quantum Illusions and Limits

**An audit and Lean 4 formalization of claimed classical shortcuts to Shor's
algorithm on `secp256k1`.**

This repository takes a machine-generated research log — 22 "waves" of claimed
algebraic and geometric attacks on the elliptic-curve discrete logarithm
problem (ECDLP) on Bitcoin's curve `secp256k1` — and does three things:

1. **Inventories it faithfully** (`docs/claims-inventory.md`): every theorem and
   test, with the exact numbers as claimed.
2. **Separates exact mathematics from narrative**: each claim is proved (Lean
   4), reproduced (sympy / exact numerics), corrected, refuted, or marked
   unverifiable, per a fixed methodology (`docs/methodology.md`,
   `docs/claims-status.md`).
3. **Formalizes the algebraic survivor**: the identities that *are* exact are
   proved in Lean 4 with mathlib (`lean/`), and everything is reproducible
   with seeded tests (`python/`).

The audit's headline: the log's surviving content is a family of exact,
elementary "rescaling" identities on the scalar index (`k ↦ k·d`) — and that
same mechanism is *why* every variant costs `Ω(n)` work. No classical Shor
variant is found; the algebra is real, the shortcut is not.

## Repository layout

```
paper/          the technical paper (audit + formalization + status tables)
docs/           claims-inventory.md, claims-status.md, methodology.md
python/         deterministic verification suite (exact arithmetic, sympy, numpy)
  qil/          library: ec, fp, kummer, radon, moments, curve_structure, dynamics
  tests/        pytest suites (134 tests, all seeded, all passing)
lean/           Lean 4 + mathlib formalization of the algebraic core
  QuantumIllusions/
    ChordLaw.lean       chord law on y²=x³+b and the Shor-numerator linearization
    RadonSieve.lean     soundness of the 1-bit sieve certificates
    Moments.lean        the moment rescaling law M_j(x;d) = (d^j)⁻¹·M_j(x;1)
    CosetProjection.lean coset-projection law (Wave 18)
```

## Quickstart

```sh
make setup    # create python/.venv and install sympy/numpy/pytest
make test     # run the full verification suite
make lean     # fetch mathlib cache and build the Lean formalization
```

Or manually:

```sh
cd python && .venv/bin/python -m pytest tests -q
cd lean && lake exe cache get && lake build
```

## Verification tiers

Every claim is classified (details in `docs/methodology.md`):

| Tier | Meaning | Where |
|------|---------|-------|
| T1 | Exact identity, **proved in Lean 4** | `lean/QuantumIllusions/*.lean` |
| T2 | Reproduced exactly (symbolic/exact numerics) | `python/tests/` |
| T3 | Reproduced **with documented corrections** | `docs/claims-status.md` |
| T4 | Refuted as stated (counterexample recorded) | `docs/claims-status.md` |
| T5 | Not independently reproducible (under-specified in source) | `docs/claims-status.md` |

## Highlights of the audit

* **Proved (T1).** The chord-law linearization `x(P₁+P₂) = x₂(t²+t−2s)/(1−t)²`,
  the conic model `w² = (t³u+b)(u+b)` of `Kum(E×E)/μ₃` and the factorization of
  Shor's numerator; soundness of the 1-bit sieve certificate; the moment
  rescaling law and the coset-projection law — all in Lean, no `sorry`.
* **Reproduced (T2).** Somos-4 / QRT / Ward identities for division polynomials
  (constants exact); the Gowers `U³` ↔ magic `M₂` bridge (with the correct
  normalization pinned); Stickelberger's criterion on all twins, including the
  exact `6204/6203` twist split; the amicable pair `#E(F_p) = n, #E(F_n) = p`
  of real `secp256k1` and the 512-bit self-dual `Ω² + Ω + 1 ≡ 0`; Schmidt-rank
  volume law (4/8/31/99).
* **Corrected (T3).** Several numeric claims in the log (e.g. the CS-style
  energy normalization and the `C(79) = 600` collision count; twist-order
  factorizations missing factors; a garbled "cleared form" of the chord law off
  by a factor `u`). Every correction has a test.
* **The walls.** Five independently formulated barriers in the log (tensor
  entropy, Wigner magic, Gowers uniformity, Minkowski injectivity of the
  `(a,b) ↦ aG+bQ` map, and evaluation of scalar-indexed sums) are, at the level
  of this audit, the *same* `Ω(n)` evaluation wall in different costumes.

## Paper

`paper/quantum-illusions-and-limits.md` — the full technical write-up with
proof sketches, tables, corrections, and the reproducibility appendix.

## Provenance and disclaimer

The source document is a third-party, AI-generated research dialogue (not
included in this repository; it is inventoried in `docs/claims-inventory.md`).
This repository makes **no claim about the actual security of `secp256k1`**
beyond auditing the specific claims in that log. Nothing here is a cryptographic
attack; the finding is the opposite: the audited shortcuts fail, each for an
explicitly identifiable reason.

## Contributing

See `CONTRIBUTING.md`. New claims need proofs or seeded tests; reviewer
re-derivations are especially welcome.

## License

Code: [MIT](LICENSE). Paper and docs: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Citation

See `CITATION.cff`.
