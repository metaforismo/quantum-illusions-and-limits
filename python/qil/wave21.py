"""Wave 21/22 verification: NAF-Simon XOR autocorrelation, the Kitaev
single-register rank doubling, and the bivariate algebraic Radon polynomial
``W(T, T^k)`` in ``F_p[T]/(T^n - 1)``.

Three claim families from the source log are re-derived exactly here.

(A) ``NAF-Simon`` (Waves 21.2 / 22-A Test 2 / 22-B Test 2).  On the Mersenne
    twins ``(p, n) = (109, 127)`` and ``(43, 31)`` the pure-Hadamard Simon
    oracle is the Boolean function

        f(a, b) = chi2( x( (a + d*b) * G ) )  in {0, 1},

    where ``chi2`` is the quadratic character of the x-coordinate.  The
    log reports a *signed* XOR autocorrelation

        R(mask) = (1/N) * sum_{x} g(x) g(x XOR mask),   g = 1 - 2f,

    whose noise floor is ``1/sqrt(N)`` (``= 1/127`` for the 14-qubit register
    ``N = 2^14``).  ``R`` is evaluated with the fast Walsh-Hadamard transform
    via the XOR-convolution theorem (``WHT(f *_xor g) = WHT(f).WHT(g)``),
    exactly as the log's "no QFT" claim requires.

    Padding convention (state-and-document): the register is the full
    ``2^m x 2^m`` hypercube and ``f`` is built as a zero block of shape
    ``(2^m, 2^m)`` whose ``[0, n)^2`` corner holds the oracle; entries with
    ``a >= n`` or ``b >= n`` are **zero** (``padding="zeros"``).  This is the
    convention that reproduces the log's ``n = 127`` table (ordering and
    values to <= 1e-3).  The alternative "full extension"
    (``padding="full"``, where ``f[a][b] = t[(a + d*b) mod n]`` for every
    5-/7-bit ``a, b``) reproduces the all-ones mask ``R = 1`` exactly but the
    individual peaks differ; for ``n = 31`` neither convention reproduces the
    log's two reported numbers, which are recorded as discrepancies.

(B) ``Kitaev`` single-register rank doubling (Wave 20.2).  The bipartite
    amplitude matrix ``M[a, j]`` (``a`` in ``[0, n)``, ``j`` in ``[0, 2^k)``)
    of the state ``sum_a s(aG) |a> |j(a)>`` with ``j(a) = -a d^{-1} mod n``.
    With the *support* (unit-amplitude) convention the exact rank is
    ``min(2^k, n)``, giving ``1, 2, 4, ..., 127`` on ``n = 127`` and
    ``1, 2, 4, 8, 16, 31`` on ``n = 31``.  Using ``s(aG)`` as an amplitude can
    annihilate whole columns and lower the numerical rank; both are reported.

(C) Algebraic Radon ``W(T, T^k)`` (Wave 16, Teorema 16.3) on
    ``(p, n, d) = (97, 79, 29)``.  With
    ``A(T) = sum_a (X[a]^3 + 28) T^a``, ``A2(T) = sum_a X[a]^2 T^a``
    (``X[a] = x(aG)``, ``X[0] = 0``, coefficients mod ``p``) and ``subst``
    the monomial substitution ``T -> T^s`` in ``F_p[T]/(T^n - 1)``,

        W_k = 36 * ( A * A2(T^s) - A2 * A(T^s) ),   * = cyclic convolution.

    The literal log exponent ``s = k*d`` makes ``W_k`` vanish exactly for
    ``k in {+/-d^{-1}} = {30, 49}``; the claimed ``k in {+/-d} = {29, 50}``
    holds only for the exponent ``s = k*d^{-1}``.  The vanishing is trivial:
    ``W_k = 0`` iff the substituted power is ``T^{+/-1}``, because then the two
    cyclic products coincide term-by-term.

Everything is deterministic; the only external dependency is numpy (WHT/FFT).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

from .ec import Curve, Point, curve_order_naive
from .fp import inv_mod, legendre

__all__ = [
    "smallest_generator",
    "chi2_bit_table",
    "walsh_hadamard",
    "signed_xor_autocorrelation",
    "build_simon_2d",
    "build_simon_3d",
    "top_peaks",
    "naf",
    "naf_mask",
    "kitaev_rank_sequence",
    "radon_vectors",
    "radon_W",
    "radon_zero_slopes",
    "radon_nnz",
]


# --------------------------------------------------------------------------- #
#  Shared helpers                                                             #
# --------------------------------------------------------------------------- #
def smallest_generator(p: int, b: int) -> Optional[Point]:
    """First affine point of ``y^2 = x^3 + b`` over ``F_p`` (smallest x).

    Every non-identity point is a generator because the twin group orders
    (31, 127, ...) are prime.  The 2-torsion points are skipped defensively.
    """
    for P in Curve(p, b).points():
        if P.y % p:
            return P
    return None


def chi2_bit_table(curve: Curve) -> np.ndarray:
    """``t[k] = [legendre(x(kG), p) == -1]`` in ``{0, 1}`` for ``k in [0, n)``.

    ``t[0] = 0`` (the point at infinity has no x-coordinate).  ``t`` is the
    one-qudit oracle whose signed version ``(-1)^t`` drives the Simon
    autocorrelation.
    """
    n = curve.n
    t = np.zeros(n, dtype=np.int64)
    for k in range(1, n):
        P = curve.mul(k, curve.G)
        if P is not None:
            t[k] = 1 if legendre(P.x, curve.p) == -1 else 0
    return t


# --------------------------------------------------------------------------- #
#  (A) Walsh-Hadamard XOR autocorrelation                                      #
# --------------------------------------------------------------------------- #
def _wht_1d(v) -> np.ndarray:
    """In-place fast Walsh-Hadamard transform of a length ``2^m`` vector."""
    v = [float(x) for x in v]
    N = len(v)
    h = 1
    while h < N:
        for i in range(0, N, h << 1):
            for j in range(i, i + h):
                x, y = v[j], v[j + h]
                v[j], v[j + h] = x + y, x - y
        h <<= 1
    return np.asarray(v)


def walsh_hadamard(a) -> np.ndarray:
    """Unnormalised, self-inverse Walsh-Hadamard transform along every axis."""
    a = np.array(a, dtype=float)
    for ax in range(a.ndim):
        a = np.apply_along_axis(_wht_1d, ax, a)
    return a


def signed_xor_autocorrelation(f) -> np.ndarray:
    """``R(mask) = E_x[ g(x) g(x XOR mask) ]`` with ``g = 1 - 2 f``.

    Computed through the XOR-convolution theorem: the unnormalised WHT of the
    (circular) autocorrelation ``g *_xor g`` is ``WHT(g)^2``, so
    ``R = WHT(WHT(g)^2) / N^2``.  The result is the *signed* autocorrelation
    whose noise floor over ``N = 2^{2m}`` (or ``2^{3m}``) cells is ``1/sqrt(N)``.
    """
    f = np.asarray(f, dtype=float)
    N = f.size
    g = 1.0 - 2.0 * f
    W = walsh_hadamard(g)
    return walsh_hadamard(W * W) / (N * N)


def build_simon_2d(curve: Curve, d: int, m: int,
                   padding: str = "zeros") -> np.ndarray:
    """``2^m x 2^m`` Simon oracle ``f[a][b] = chi2(x((a + d b)G))``.

    ``padding="zeros"`` zeroes the ``a >= n`` / ``b >= n`` border (the log's
    representation); ``padding="full"`` keeps the reduced oracle everywhere.
    """
    if padding not in ("zeros", "full"):
        raise ValueError("padding must be 'zeros' or 'full'")
    n = curve.n
    t = chi2_bit_table(curve)
    size = 1 << m
    A, B = np.meshgrid(np.arange(size), np.arange(size), indexing="ij")
    f = t[(A + d * B) % n]
    if padding == "zeros":
        f = f * ((A < n) & (B < n))
    return f


def build_simon_3d(curve: Curve, lam: int, d: int, m: int,
                   padding: str = "zeros") -> np.ndarray:
    """``2^m x 2^m x 2^m`` free-GLV Simon oracle with the CM slope ``lam``.

    ``f[a1][a2][b] = chi2(x((a1 + lam*a2 + d*b)G))``; the extra register is the
    CM/GLV dimension (``lam = sqrt(-3)`` in ``F_n``).
    """
    if padding not in ("zeros", "full"):
        raise ValueError("padding must be 'zeros' or 'full'")
    n = curve.n
    t = chi2_bit_table(curve)
    size = 1 << m
    A1, A2, B = np.meshgrid(np.arange(size), np.arange(size), np.arange(size),
                            indexing="ij")
    f = t[(A1 + lam * A2 + d * B) % n]
    if padding == "zeros":
        f = f * ((A1 < n) & (A2 < n) & (B < n))
    return f


def top_peaks(R: np.ndarray, count: int,
              exclude_zero: bool = True) -> List[Tuple[Tuple[int, ...], float]]:
    """The ``count`` largest entries of ``R`` as ``(mask, value)``, descending.

    The trivial ``mask = 0`` (where ``R = 1`` by construction) is skipped when
    ``exclude_zero`` is true.
    """
    R = np.asarray(R, dtype=float)
    work = R.copy()
    if exclude_zero:
        work[tuple(0 for _ in range(R.ndim))] = -np.inf
    order = np.argsort(work.ravel())[::-1][:count]
    masks = np.dstack(np.unravel_index(order, R.shape))[0]
    return [(tuple(int(x) for x in mask), float(R[tuple(mask)])) for mask in masks]


# --------------------------------------------------------------------------- #
#  (A) NAF utilities                                                          #
# --------------------------------------------------------------------------- #
def naf(k: int) -> List[int]:
    """Non-adjacent form of ``k``: digits in ``{-1, 0, 1}``, LSB first."""
    k = int(k)
    sign = 1
    if k < 0:
        sign, k = -1, -k
    digits: List[int] = []
    while k > 0:
        if k & 1:
            z = 2 - (k % 4)  # k % 4 == 1 -> +1, k % 4 == 3 -> -1
            digits.append(sign * z)
            k -= z
        else:
            digits.append(0)
        k >>= 1
    return digits


def naf_mask(k: int) -> int:
    """The XOR mask induced by the NAF digits of ``k`` (``|digit|`` -> bit)."""
    m = 0
    for i, digit in enumerate(naf(k)):
        if digit:
            m |= 1 << i
    return m


# --------------------------------------------------------------------------- #
#  (B) Kitaev single-register rank doubling                                    #
# --------------------------------------------------------------------------- #
def _numeric_rank(M: np.ndarray, tol: float = 1e-12) -> int:
    if M.size == 0:
        return 0
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol).sum())


def kitaev_rank_sequence(curve: Curve, d: int,
                         amplitude: str = "unit",
                         tol: float = 1e-12) -> List[int]:
    """Ranks of the ``(n, 2^k)`` Kitaev amplitude matrix for ``k = 0 .. m``.

    ``M[a, j]`` is nonzero only when ``j`` is the ``k``-bit truncation of
    ``j(a) = -a d^{-1} mod n`` (equivalently ``a + d*j == 0 mod n``).  With
    ``amplitude="unit"`` the rank is exactly ``min(2^k, n)``; with
    ``amplitude="chi"`` the oracle bit ``s(aG)`` multiplies the entry, which
    can zero a whole column and lower the rank.
    """
    n = curve.n
    m = (n + 1).bit_length() - 1
    tab = chi2_bit_table(curve) if amplitude == "chi" else None
    seq: List[int] = []
    dinv = inv_mod(d, n)
    for k in range(m + 1):
        size = 1 << k
        M = np.zeros((n, size))
        for a in range(n):
            j = (-a * dinv) % n
            if j < size:
                M[a, j] = 1.0 if tab is None else float(tab[a])
        seq.append(_numeric_rank(M, tol))
    return seq


# --------------------------------------------------------------------------- #
#  (C) Algebraic Radon W(T, T^k) in F_p[T]/(T^n - 1)                           #
# --------------------------------------------------------------------------- #
def _cyclic_conv_mod(u: np.ndarray, v: np.ndarray, p: int) -> np.ndarray:
    """Cyclic convolution ``u * v mod (T^n - 1)`` with coefficients mod ``p``."""
    n = len(u)
    out = np.zeros(n, dtype=np.int64)
    for i in range(n):
        acc = 0
        for j in range(n):
            acc += int(u[j]) * int(v[(i - j) % n])
        out[i] = acc % p
    return out


def _subst(v: np.ndarray, s: int, n: int) -> np.ndarray:
    """Coefficient vector of ``v(T^s)`` in ``F_p[T]/(T^n - 1)`` for ``gcd(s,n)=1``."""
    si = inv_mod(s % n, n)
    out = np.zeros(n, dtype=np.int64)
    for i in range(n):
        out[i] = v[(i * si) % n]
    return out


def radon_vectors(curve: Curve) -> Tuple[np.ndarray, np.ndarray]:
    """``(A, A2)`` coefficient vectors (mod p) with ``X[0] = 0``."""
    n = curve.n
    X = np.zeros(n, dtype=np.int64)
    for a in range(1, n):
        P = curve.mul(a, curve.G)
        if P is not None:
            X[a] = P.x
    A = (X * X * X + 28) % curve.p
    A2 = (X * X) % curve.p
    return A, A2


def radon_W(curve: Curve, d: int, k: int,
            exponent: str = "dinv") -> np.ndarray:
    """``W_k = 36 * (A * A2(T^s) - A2 * A(T^s))`` in ``F_p[T]/(T^n - 1)``.

    ``s = k*d`` for ``exponent="d"`` (the literal log exponent) and
    ``s = k*d^{-1}`` for ``exponent="dinv"`` (the convention under which
    ``W_k`` vanishes exactly on ``k = +/- d``).
    """
    n = curve.n
    A, A2 = radon_vectors(curve)
    if exponent == "d":
        s = (k * d) % n
    elif exponent == "dinv":
        s = (k * inv_mod(d, n)) % n
    else:
        raise ValueError("exponent must be 'd' or 'dinv'")
    if s == 0:
        return np.zeros(n, dtype=np.int64)
    t1 = _cyclic_conv_mod(A, _subst(A2, s, n), curve.p)
    t2 = _cyclic_conv_mod(A2, _subst(A, s, n), curve.p)
    return (36 * (t1 - t2)) % curve.p


def radon_nnz(curve: Curve, d: int, k: int,
              exponent: str = "dinv") -> int:
    """Number of nonzero coefficients of ``W_k``."""
    return int(np.count_nonzero(radon_W(curve, d, k, exponent)))


def radon_zero_slopes(curve: Curve, d: int,
                      exponent: str = "dinv") -> List[int]:
    """All ``k in [1, n)`` for which ``W_k == 0 (mod p)`` identically."""
    return [k for k in range(1, curve.n)
            if not np.any(radon_W(curve, d, k, exponent))]
