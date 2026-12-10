# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Initial public release of the audit repository:
  - `docs/claims-inventory.md`: full inventory of the source log (Waves 12-22,
    31 labeled theorems, 57 tests with exact numbers).
  - `python/`: deterministic verification suite (pure-Python EC arithmetic,
    sympy symbolic checks, numpy numerics) across the wave claims.
  - `lean/`: Lean 4 + mathlib formalization of the algebraic core
    (chord-law/Shor-numerator linearization, 1-bit sieve certificate
    soundness, moment rescaling law, coset projection law).
  - `paper/`: the technical paper (audit + formalization + status table).
  - CI: Python test matrix (3.11-3.13) and Lean build with mathlib cache.
