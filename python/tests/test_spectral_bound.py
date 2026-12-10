"""Empirical check of the log's Deligne-type spectral bound on twin curves.

Wave 14 of the log asserts (from a Weil-II / USp(4) argument, not proved here)
that for the ambiguity function

    A_s(q, p) = (1/n) * sum_k s(k+q) s(k) * exp(2*pi*i*p*k/n)

one has |A_s(q, p)| <= 4*sqrt(p)/n for all (q, p) != (0, 0).  The constant 4
is the heuristic part of the log's "Deligne wall"; the *consequence*
(M2 >= log2 n - O(1)) is elementary given the bound.  On the twins we can and
do check the bound itself numerically for two oracles.
"""

import numpy as np

from qil.ec import Curve, curve_order_naive
from qil.fp import legendre

TWINS = [(43, 31, 7), (97, 79, 7)]


def max_scaled_ambiguity(p: int, n: int, b: int, oracle: str) -> float:
    c = Curve(p, b)
    assert curve_order_naive(p, b) == n
    c.n = n
    for Q in c.points():
        if c.mul(n, Q) is None:
            c.G = Q
            break
    xs = [c.mul(k, c.G).x if k else 0 for k in range(n)]
    if oracle == "chi2":
        s = np.array([legendre(x, p) for x in xs], dtype=float)
    else:
        s = np.array([x & 1 for x in xs], dtype=float)
    A = np.zeros((n, n), dtype=complex)
    for q in range(n):
        A[q] = np.fft.fft(s[(np.arange(n) + q) % n] * s) / n
    A[0, 0] = 0.0  # exclude the trivial cell
    return float(n * np.abs(A).max() / np.sqrt(p))


def test_deligne_type_bound_on_twins():
    for p, n, b in TWINS:
        for oracle in ("chi2", "lsb"):
            ratio = max_scaled_ambiguity(p, n, b, oracle)
            assert ratio <= 4.0, f"bound exceeded: p={p} {oracle}: {ratio}"
            # the bound is tight-ish (not vacuous), record it in the message
            assert ratio > 0.5, f"suspiciously small: p={p} {oracle}: {ratio}"


def test_parseval_identity():
    """Parseval: sum_{q,p} |A|^2 = (sum_k |s(k)|^2)^2 / n.

    For unimodular oracles (no zeros) this equals n exactly; for chi2 with its
    single zero at k = 0 it equals (n-1)^2/n.  The log's printed normalization
    ("sum |A|^2 = n") is only correct in the unimodular case.
    """
    p, n, b = 97, 79, 7
    c = Curve(p, b)
    c.n = n
    for Q in c.points():
        if c.mul(n, Q) is None:
            c.G = Q
            break
    xs = [c.mul(k, c.G).x if k else 0 for k in range(n)]
    for name, s, mass in (
        ("chi2", np.array([legendre(x, p) for x in xs], dtype=float), n - 1),
        ("lsb", np.array([1.0 if x % 2 == 0 else -1.0 for x in xs], dtype=float), n),
    ):
        A = np.zeros((n, n), dtype=complex)
        for q in range(n):
            A[q] = np.fft.fft(s[(np.arange(n) + q) % n] * s) / n
        total = float(np.sum(np.abs(A) ** 2))
        assert abs(total - mass * mass / n) < 1e-6, name
