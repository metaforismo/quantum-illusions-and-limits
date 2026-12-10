# Quantum Illusions and Limits - verification harness
#
# Targets:
#   make setup    - create the Python virtualenv and install dependencies
#   make test     - run the full Python verification suite (pytest)
#   make lean     - build the Lean 4 formalization (mathlib cached)
#   make verify   - run everything: Python suite + Lean build + report
#   make clean    - remove build artifacts

PY      := python/.venv/bin/python
PYTEST  := python/.venv/bin/python -m pytest
LEAN    := lean

.PHONY: setup test lean verify paper clean

setup:
	python3 -m venv python/.venv
	python/.venv/bin/pip install -r python/requirements.txt

test:
	cd python && .venv/bin/python -m pytest tests -q

lean:
	cd lean && lake exe cache get >/dev/null 2>&1 || true
	cd lean && lake build

verify: test lean
	@echo "All verification targets completed."

# Requires pandoc + a LaTeX engine (xelatex/pdflatex) for the PDF.
paper:
	-pandoc paper/quantum-illusions-and-limits.md \
		--pdf-engine=xelatex -o paper/quantum-illusions-and-limits.pdf \
		|| echo "pandoc + xelatex required to build the PDF (Markdown renders on GitHub)"

clean:
	rm -rf python/.venv python/.pytest_cache
	rm -rf lean/.lake/build
