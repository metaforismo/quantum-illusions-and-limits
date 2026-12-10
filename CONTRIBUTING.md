# Contributing

Thanks for your interest in `quantum-illusions-and-limits`. This repository is
an audit: a technical paper plus reproducible verification code (Python) and a
Lean 4 formalization of the algebraic core. Contributions are welcome under
the rules below.

## Ground rules

1. **Every claim must be checkable.** Any new result must come with one of:
   an exact proof (Lean, in `lean/`), a symbolic derivation (sympy, in
   `python/qil`), or a deterministic numerical verification (seeded, in
   `python/tests`). No "it seems to hold".
2. **Determinism.** All randomness in tests is seeded. A test suite run twice
   must produce identical output. Do not use wall-clock time or unseeded
   randomness.
3. **No secrets, no private data.** The repository is public.
4. **Fidelity to the source log.** When an entry concerns "the log" (the
   source research dialogue inventoried in `docs/claims-inventory.md`), quote
   its numbers exactly and mark discrepancies explicitly rather than silently
   "fixing" them.
5. **Style.**
   - Python: standard library first; `sympy`/`numpy` where needed; type
     hints on public functions; docstrings on modules and public functions.
   - Lean: mathlib style (`namespace`, docstrings `/-- ... -/` on all public
     declarations, no `sorry`, no new axioms).
   - Markdown: English, one sentence per line is *not* required; keep tables
     aligned.

## Workflow

1. Fork, create a branch.
2. Run the full suite before committing:
   ```sh
   make test     # python tests
   make lean     # Lean build
   ```
3. Add or update the relevant row in `docs/claims-status.md` if your change
   affects a claim's status.
4. Open a pull request describing: what claim changed, the exact command that
   verifies it, and observed-vs-expected numbers.

## Reporting errors in the audit

If you find that one of our verifications is wrong (a test that passes for the
wrong reason, a Lean statement weaker than its docstring, an incorrectly
transcribed number), please open an issue with: the file, the line, the
observed behavior, and the smallest reproducer. Independent re-derivations are
especially welcome.
