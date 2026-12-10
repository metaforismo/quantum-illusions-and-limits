"""Audit of the claimed "1-bit Radon sieve" for ECDLP and the claimed
"Minkowski-injectivity" energy identity for Shor's 2-D Fourier box.

Setup
-----
``E : y^2 = x^3 + 7`` over ``F_p`` with prime group order ``n`` and generator
``G``.  The secret key is ``d in [1, n)``.  The 1-bit oracle is

    s(a, b) = LSB( x( (a + d*b) * G ) )        (a, b) in [0, n) x [0, n),

i.e. the least-significant bit of the integer x-coordinate of ``(a + d b)G``.
``s`` is constant along the *secret line* ``a + d b = const (mod n)`` because
``(a + d b)G`` only depends on ``a + d b (mod n)``.

Findings (see the docstrings for exact statements)
--------------------------------------------------
(A) Sieve/certificate soundness **holds**:  for any discordant pair
    (``b_i != b_j`` and ``s_i != s_j``) the slope
    ``d_ij = -(a_i - a_j) (b_i - b_j)^{-1} (mod n)`` is never ``d``, so ``d``
    survives every sieve.

(B) The claimed **exact** identity ``E_line(M) == M^2 + C(M)`` is *true* only
    under the **signed** oracle encoding ``s in {+1, -1}`` (bit -> (-1)^bit);
    under the literal 0/1 encoding it is *false*, the exact value being
    ``E_line == sum_{k : s_k = 1} N(k)^2``.  The claimed total-energy value
    ``n*M^2`` and the claimed ``E_off`` formula are off by powers of ``n`` from
    the unnormalised-DFT identities (see :func:`box_energies`).

Normalisation
-------------
``Z`` is the *unnormalised* 2-D DFT used by :func:`numpy.fft.fft2`:

    Z(u, v) = sum_{a<M} sum_{b<M} s(a, b) * exp(-2*pi*i*(a*u + b*v)/n).

For the signed encoding Parseval reads ``sum_{u,v} |Z(u,v)|^2 == n^2 M^2`` and
``(1/n) * sum_{u,v} |Z(u,v)|^2 == n M^2``.
"""

from __future__ import annotations

import math
from typing import List, Tuple

import numpy as np

from .ec import Curve

__all__ = [
    "make_oracle",
    "sieve_survivors",
    "predicted_survivors",
    "shortest_secret_vector",
    "bit_table",
    "box_energies",
    "parseval_total_energy",
    "energy_identities",
]


# --------------------------------------------------------------------------- #
#  Oracle                                                                      #
# --------------------------------------------------------------------------- #
def make_oracle(curve: Curve, d: int):
    """Return the 1-bit oracle ``s(a, b) = LSB(x((a + d*b)G))`` in ``{0, 1}``.

    The bit of the point at infinity (``a + d*b == 0 mod n``) is defined as 0;
    the x-coordinate of ``O`` does not exist, and fixing the convention keeps
    the oracle total on ``[0, n)^2``.
    """
    n = curve.n
    G = curve.G

    def s(a: int, b: int) -> int:
        k = (int(a) + int(d) * int(b)) % n
        if k == 0:
            return 0
        P = curve.mul(k, G)
        if P is None:  # pragma: no cover - defensive, k == 0 handled above
            return 0
        return P.x & 1

    return s


def bit_table(curve: Curve) -> np.ndarray:
    """Precompute ``t[k] = LSB(x(kG)) in {0,1}`` for ``k in [0, n)``, ``t[0]=0``."""
    n = curve.n
    t = np.zeros(n, dtype=np.int64)
    for k in range(1, n):
        P = curve.mul(k, curve.G)
        if P is not None:
            t[k] = P.x & 1
    return t


# --------------------------------------------------------------------------- #
#  Sieve                                                                       #
# --------------------------------------------------------------------------- #
def _draw_queries(n: int, m: int, rng) -> List[Tuple[int, int]]:
    """Draw ``m`` queries uniformly from ``[0, n) x [0, n)``."""
    if hasattr(rng, "integers"):  # numpy.random.Generator
        arr = rng.integers(0, n, size=(m, 2))
        return [(int(a), int(b)) for a, b in arr]
    return [(rng.randrange(n), rng.randrange(n)) for _ in range(m)]  # random.Random


def sieve_survivors(curve: Curve, d: int, m: int, rng):
    """Run the 1-bit sieve with ``m`` queries drawn from ``rng``.

    Returns ``(survivors, excluded_count)``: ``survivors`` is the sorted list of
    candidate keys in ``[1, n)`` that are *not* a certified slope, and
    ``excluded_count`` is the number of distinct certified slopes.

    A slope is certified only from a *discordant* pair (``b_i != b_j`` and
    ``s_i != s_j``); when ``b_i == b_j`` no finite slope exists.  Soundness
    guarantees ``d`` is always among ``survivors``.
    """
    n = curve.n
    s = make_oracle(curve, d)
    queries = _draw_queries(n, m, rng)
    bits = [s(a, b) for (a, b) in queries]

    excluded: set[int] = set()
    for i in range(m):
        ai, bi = queries[i]
        si = bits[i]
        for j in range(i + 1, m):
            aj, bj = queries[j]
            if bi == bj or si == bits[j]:
                continue
            dij = (-(ai - aj) * pow((bi - bj) % n, -1, n)) % n
            excluded.add(dij)

    survivors = [k for k in range(1, n) if k not in excluded]
    return survivors, len(excluded)


def predicted_survivors(n: int, m: int) -> float:
    """Heuristic survivor count ``1 + (n - 1) * exp(-m^2 / (4 n))``."""
    return 1.0 + (n - 1) * math.exp(-(m * m) / (4.0 * n))


# --------------------------------------------------------------------------- #
#  Minkowski box                                                               #
# --------------------------------------------------------------------------- #
def shortest_secret_vector(curve: Curve, d: int):
    """Shortest nonzero integer vector ``(a0, b0)`` with ``a0 + d*b0 == 0 (mod n)``.

    Returns ``(vmin, (a0, b0))`` where ``vmin = min max(|a0|, |b0|)`` over all
    nonzero lattice vectors.  Computed exactly by scanning ``b0`` in
    ``1 .. n//2`` (``b0 = 0`` only yields ``(|n|, 0)``) and taking the
    representative ``a0 in (-n/2, n/2]`` of ``-d*b0 (mod n)``.
    """
    n = curve.n
    best = None
    arg = None
    for b0 in range(1, n // 2 + 1):
        a0 = (-d * b0) % n
        if a0 > n // 2:
            a0 -= n
        v = max(abs(a0), abs(b0))
        if best is None or v < best:
            best = v
            arg = (a0, b0)
    return best, arg


def _box_array(curve: Curve, d: int, m: int, signed: bool):
    """Return ``(idx, counts, z)``: residue grid, visit counts, complex box array."""
    n = curve.n
    t = bit_table(curve)
    if signed:
        vals = 1 - 2 * t  # bit 0 -> +1, bit 1 -> -1
    else:
        vals = t.astype(float)

    idx = (np.arange(m)[:, None] + d * np.arange(m)[None, :]) % n
    counts = np.bincount(idx.ravel(), minlength=n).astype(np.int64)
    z = np.zeros((n, n), dtype=complex)
    z[:m, :m] = vals[idx]
    return idx, counts, z


def box_energies(curve: Curve, d: int, m: int, signed: bool = True):
    """Collision count and line/off-line Fourier energies of the ``M x M`` box.

    Returns ``(C_M, E_line, E_off)`` with the *unnormalised* 2-D DFT ``Z``:

    * ``C_M = sum_k N(k)^2 - M^2``  (ordered pairs on the same group element,
      ``N(k)`` counting the cells landing on residue ``k = a + d b (mod n)``);
    * ``E_line = (1/n) * sum_u |Z(u, d*u mod n)|^2``;
    * ``E_off  = (1/(n*(n-1))) * sum_u sum_{v != d*u} |Z(u, v)|^2``.

    Exact identities:

    * ``signed=True``  (bit -> +/-1):  ``E_line == M^2 + C_M``  exactly, and
      ``sum_{u,v}|Z|^2 == n^2 M^2``.
    * ``signed=False`` (literal 0/1 bits):  ``E_line == sum_{k : t_k = 1} N(k)^2``,
      so the claimed ``E_line == M^2 + C_M`` is false; the discrepancy is
      ``sum_{k : t_k = 0} N(k)^2``.
    """
    n = curve.n
    idx, counts, z = _box_array(curve, d, m, signed)

    c_m = int(np.sum(counts * counts)) - m * m

    Z = np.fft.fft2(z)  # unnormalised
    u = np.arange(n)
    line = Z[u, (d * u) % n]
    line_power = float(np.sum(np.abs(line) ** 2))
    total_power = float(np.sum(np.abs(Z) ** 2))

    e_line = line_power / n
    e_off = (total_power - line_power) / (n * (n - 1))
    return c_m, e_line, e_off


def parseval_total_energy(curve: Curve, d: int, m: int, signed: bool = True):
    """Return ``(sum_{u,v}|Z|^2, exact_reference)`` for the box.

    The reference is the Parseval value ``n^2 * sum_{a,b} s(a,b)^2``:
    ``n^2 M^2`` for ``signed=True`` and ``n^2 * (# of 1-bits)`` for the 0/1
    encoding.  (The log's claimed total ``n * M^2`` is the unnormalised sum
    divided by ``n``, i.e. ``(1/n) sum_{u,v}|Z|^2``.)
    """
    n = curve.n
    _, _, z = _box_array(curve, d, m, signed)
    Z = np.fft.fft2(z)
    total = float(np.sum(np.abs(Z) ** 2))
    ref = float(n * n * np.sum(np.abs(z) ** 2))
    return total, ref


def energy_identities(curve: Curve, d: int, m: int, signed: bool = True):
    """Return exact (integer) pieces used to state the energy identities.

    ``(C_M, line_power, total_power, sum_t_N2, sum_of_zeros_N2)`` where
    ``sum_t_N2 = sum_k t_k * N(k)^2`` is the true value of ``E_line * n`` and
    ``sum_of_zeros_N2 = sum_{k : t_k = 0} N(k)^2`` is the discrepancy
    ``M^2 + C_M - E_line`` in the 0/1 encoding.
    """
    n = curve.n
    t = bit_table(curve)
    idx, counts, z = _box_array(curve, d, m, signed)
    c_m = int(np.sum(counts * counts)) - m * m
    Z = np.fft.fft2(z)
    u = np.arange(n)
    line = Z[u, (d * u) % n]
    line_power = float(np.sum(np.abs(line) ** 2))
    total_power = float(np.sum(np.abs(Z) ** 2))
    sum_t_n2 = int(np.sum(t * counts * counts))
    zeros_n2 = int(np.sum((1 - t) * counts * counts))
    return c_m, line_power, total_power, sum_t_n2, zeros_n2
