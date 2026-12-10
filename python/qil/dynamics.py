"""Dynamics of the elliptic divisibility sequence and the U^3 <-> magic bridge.

Verification toolkit for three families of claims in the
"Quantum Illusions and Limits" audit:

(A) Division polynomials / Somos-4 (Wave 16/22)
    ``psi_k`` is the k-th division polynomial of ``y^2 = x^3 + a x + b``.
    Evaluated at a point ``P`` (so a plain field element), it satisfies the
    Somos-4 / elliptic-divisibility bilinear identity, the ``u_k`` identity
    ``u_k = psi_{k-1} psi_{k+1} / psi_k^2 = x(P) - x(kP)``, the Ward
    (elliptic-net) identity and the associated QRT Hamiltonian conservation
    with constant ``6 x(P)^2``.

(B) Gowers U^3 norm of a bit-oracle sequence and the stabilizer-Renyi
    "magic" ``M2`` of the single-register state
    ``|psi_s> = n^{-1/2} sum_k s(k) |k>``.  The exact bridge is

        ||s||_{U^3}^8 = Q := (1/n) sum_{q,p} |A(q,p)|^4 ,
        A(q,p) = (1/n) sum_k s(k+q) conj(s(k)) exp(2 pi i p k / n),

    and with ``M2 := -log2 Q`` this reads ``||s||_{U^3} = 2^{-M2/8}``.
    ``Q`` also equals ``(1/n) sum_{q,p} |<psi_s| D_{q,p}|psi_s>|^4`` with
    ``D_{q,p}`` the n x n Heisenberg-Weyl displacement operators, so the sum
    runs over n^2 operators and the normalisation is 1/n (not 1/n^2).

(C) Single-register Schmidt spectrum (Wave 20.2/22): the n-dimensional state
    is zero-padded at the end into 2^m amplitudes (m = ceil(log2 n)) and cut
    ``m/2 | m/2`` (floor|ceil for odd m).  The Schmidt rank and the midpoint
    entropy ``Smid`` are computed from the singular values.

Everything here is deterministic; the only imports beyond the standard
library are ``numpy`` (spectral sums) and ``sympy`` (symbolic spot checks).
"""

from __future__ import annotations

import math
from typing import Dict, List, Tuple

import numpy as np

from .ec import Curve, Point, SECP256K1
from .fp import legendre

__all__ = [
    "TWIN_PAIRS",
    "build_twin",
    "psi",
    "psi_table",
    "division_polynomial_symbolic",
    "somos4_identity",
    "uk_identity",
    "qrt_constant",
    "ward_identity",
    "ward_log_variant",
    "oracle_sequence",
    "A_matrix",
    "gowers_u3_8_fft",
    "gowers_u3_8_nested",
    "gowers_u3_8_cube",
    "gowers_u3_8_explicit",
    "m2_from_quantity",
    "state_vector",
    "schmidt_spectrum",
]

# The three toy CM twins used throughout the audit (a = 0, b = 7), given as
# (p, n); the generator is recovered as the smallest-x point of order n.
TWIN_PAIRS: Tuple[Tuple[int, int], ...] = ((43, 31), (97, 79), (349, 313))

# Additional twins used for the Schmidt-spectrum study (n = 127, 967, 12613);
# the n = 127 case uses the log's Mersenne curve (p = 109, b = 11).
SCHMIDT_TWINS: Tuple[Tuple[int, int, int], ...] = (
    (43, 31, 7),
    (109, 127, 11),
    (907, 967, 7),
    (12409, 12613, 7),
)


# ---------------------------------------------------------------------- #
#  Curve construction                                                      #
# ---------------------------------------------------------------------- #
def build_twin(p: int, n: int, b: int = 7) -> Curve:
    """Return the twin ``y^2 = x^3 + b`` over F_p of prime order n.

    The generator is the smallest-x affine point with ``[n] * G = O``, where
    the check uses a *non-reducing* scalar multiplication: the ``mul`` method
    of a curve with ``n`` set would reduce the scalar modulo ``n`` and make
    the order check vacuous (adversarial review round 2, B-nit).
    """
    raw = Curve(p, b)
    c = Curve(p, b, n=n)
    for q in c.points():
        if raw.mul(n, q) is None:
            c.G = q
            return c
    raise ValueError(f"no point of order {n} on y^2 = x^3 + {b} over F_{p}")


# ---------------------------------------------------------------------- #
#  (A) Division polynomials                                                #
# ---------------------------------------------------------------------- #
def psi_table(c: Curve, P: Point, kmax: int) -> Dict[int, int]:
    """psi_k(P) for -kmax <= k <= kmax as field elements, one shared memo.

    Uses the standard recurrences with seeds psi_1 = 1, psi_2 = 2y,
    psi_3 = 3x^4 + 6a x^2 + 12b x - a^2 and

        psi_4 = 4y (x^6 + 5a x^4 + 20b x^3 - 5a^2 x^2 - 4ab x - 8b^2 - a^3),

        psi_{2m}   = psi_m (psi_{m+2} psi_{m-1}^2 - psi_{m-2} psi_{m+1}^2) / 2y,
        psi_{2m+1} = psi_{m+2} psi_m^3 - psi_{m-1} psi_{m+1}^3,

    together with psi_{-k} = -psi_k.  Evaluation at P is a ring homomorphism
    from the coordinate ring F_p[x,y]/(y^2 - x^3 - ax - b) to F_p, so the
    identity holds verbatim after substituting x, y; the division by 2y is
    exact (P is not 2-torsion in every use here).
    """
    p = c.p
    y = P.y
    inv2y = pow(2 * y % p, -1, p)
    memo: Dict[int, int] = {}

    def rec(k: int) -> int:
        if k in memo:
            return memo[k]
        if k < 0:
            v = (-rec(-k)) % p
        elif k == 0:
            v = 0
        elif k == 1:
            v = 1
        elif k == 2:
            v = 2 * y % p
        elif k == 3:
            v = (3 * P.x ** 4 + 6 * c.a * P.x ** 2 + 12 * c.b * P.x - c.a ** 2) % p
        elif k == 4:
            v = (4 * y * (P.x ** 6 + 5 * c.a * P.x ** 4 + 20 * c.b * P.x ** 3
                          - 5 * c.a ** 2 * P.x ** 2 - 4 * c.a * c.b * P.x
                          - 8 * c.b ** 2 - c.a ** 3)) % p
        elif k % 2 == 0:
            m = k // 2
            num = rec(m) * ((rec(m + 2) * rec(m - 1) ** 2
                             - rec(m - 2) * rec(m + 1) ** 2) % p) % p
            v = num * inv2y % p
        else:
            m = (k - 1) // 2
            v = (rec(m + 2) * rec(m) ** 3 - rec(m - 1) * rec(m + 1) ** 3) % p
        memo[k] = v
        return v

    for k in range(-kmax, kmax + 1):
        rec(k)
    return memo


def psi(c: Curve, P: Point, k: int) -> int:
    """The division polynomial psi_k evaluated at P (field element)."""
    return psi_table(c, P, abs(k))[k]


def division_polynomial_symbolic(k: int):
    """psi_k as a sympy expression in x, y, a, b (polynomial up to psi_{-k}).

    Used to spot-check that the field recursion agrees with the closed
    polynomial forms for small k.
    """
    import sympy as sp

    x, y, a, b = sp.symbols("x y a b")
    memo: Dict[int, object] = {}

    def rec(k: int):
        if k in memo:
            return memo[k]
        if k < 0:
            v = sp.expand(-rec(-k))
        elif k == 0:
            v = sp.Integer(0)
        elif k == 1:
            v = sp.Integer(1)
        elif k == 2:
            v = 2 * y
        elif k == 3:
            v = 3 * x ** 4 + 6 * a * x ** 2 + 12 * b * x - a ** 2
        elif k == 4:
            v = 4 * y * (x ** 6 + 5 * a * x ** 4 + 20 * b * x ** 3
                         - 5 * a ** 2 * x ** 2 - 4 * a * b * x
                         - 8 * b ** 2 - a ** 3)
        elif k % 2 == 0:
            m = k // 2
            v = sp.cancel(rec(m) * (rec(m + 2) * rec(m - 1) ** 2
                                    - rec(m - 2) * rec(m + 1) ** 2) / (2 * y))
        else:
            m = (k - 1) // 2
            v = rec(m + 2) * rec(m) ** 3 - rec(m - 1) * rec(m + 1) ** 3
        memo[k] = v = sp.expand(v)
        return v

    return rec(k)


def somos4_identity(c: Curve, P: Point, kmin: int, kmax: int) -> Tuple[int, int]:
    """Somos-4: W_{k+2} W_{k-2} == W_2^2 W_{k+1} W_{k-1} - W_3 W_k^2 mod p.

    Returns (passed, total) for k in [kmin, kmax].
    """
    p = c.p
    W = psi_table(c, P, kmax + 2)
    W2, W3 = W[2], W[3]
    passed = total = 0
    for k in range(kmin, kmax + 1):
        total += 1
        lhs = W[k + 2] * W[k - 2] % p
        rhs = (W2 * W2 % p * W[k + 1] % p * W[k - 1] - W3 * W[k] % p * W[k]) % p
        passed += lhs == rhs
    return passed, total


def uk_identity(c: Curve, P: Point, kmin: int, kmax: int) -> Tuple[int, int]:
    """u_k := W_{k-1} W_{k+1} / W_k^2 == x(P) - x(kP) mod p.

    Skips k with W_k = 0 (denominator not invertible).  Returns (passed, total).
    """
    p = c.p
    W = psi_table(c, P, kmax + 1)
    passed = total = 0
    for k in range(kmin, kmax + 1):
        if W[k] % p == 0:
            continue
        u = W[k - 1] * W[k + 1] % p * pow(W[k] * W[k] % p, -1, p) % p
        kP = c.mul(k, P)
        if kP is None:
            continue
        total += 1
        passed += u == (P.x - kP.x) % p
    return passed, total


def qrt_constant(c: Curve, P: Point, kmin: int, kmax: int) -> List[int]:
    """Distinct values of the QRT Hamiltonian over k in [kmin, kmax].

    The expression is
        u_k u_{k+1} + W_2^2 (1/u_k + 1/u_{k+1}) - W_3 / (u_k u_{k+1})
    with u_k = W_{k-1} W_{k+1} / W_k^2.  The claim is a single constant
    equal to 6 x(P)^2.  Terms with W_k = 0 or W_{k+1} = 0 are skipped.
    """
    p = c.p
    W = psi_table(c, P, kmax + 2)
    W2, W3 = W[2], W[3]
    inv = lambda v: pow(v % p, -1, p)
    out = set()
    for k in range(kmin, kmax + 1):
        if W[k] % p == 0 or W[k + 1] % p == 0:
            continue
        uk = W[k - 1] * W[k + 1] % p * inv(W[k] * W[k] % p) % p
        uk1 = W[k] * W[k + 2] % p * inv(W[k + 1] * W[k + 1] % p) % p
        val = (uk * uk1 + W2 * W2 * (inv(uk) + inv(uk1)) - W3 * inv(uk * uk1)) % p
        out.add(val)
    return sorted(out)


def ward_identity(c: Curve, P: Point, pairs) -> Tuple[int, int]:
    """Ward (elliptic-net): W_{m+n} W_{m-n} == W_{m+1} W_{m-1} W_n^2
    - W_{n+1} W_{n-1} W_m^2 mod p, for each (m, n) in ``pairs``."""
    p = c.p
    need = max(abs(m) + abs(n) for m, n in pairs) + 1
    W = psi_table(c, P, need)
    passed = total = 0
    for m, n in pairs:
        total += 1
        lhs = W[m + n] * W[m - n] % p
        rhs = (W[m + 1] * W[m - 1] % p * W[n] % p * W[n]
               - W[n + 1] * W[n - 1] % p * W[m] % p * W[m]) % p
        passed += lhs == rhs
    return passed, total


def ward_log_variant(c: Curve, P: Point, pairs) -> Tuple[int, int]:
    """The log's variant, for each (a, d, b) in ``pairs``:

        W_{a+db} W_{a-db} == W_{a+1} W_{a-1} W_{db}^2 - W_a^2 W_{db+1} W_{db-1}.

    This is the Ward identity with m = a, n = d*b; returned so the caller can
    confirm it is the *same* statement rather than a distinct one."""
    p = c.p
    need = max(abs(a) + d * abs(b) + 1 for a, d, b in pairs)
    W = psi_table(c, P, need)
    passed = total = 0
    for a, d, b in pairs:
        total += 1
        db = d * b
        lhs = W[a + db] * W[a - db] % p
        rhs = (W[a + 1] * W[a - 1] % p * W[db] % p * W[db]
               - W[a] * W[a] % p * W[db + 1] % p * W[db - 1]) % p
        passed += lhs == rhs
    return passed, total


# ---------------------------------------------------------------------- #
#  (B) Oracles, quadratic Fourier spectrum and the U^3 norm               #
# ---------------------------------------------------------------------- #
def oracle_sequence(c: Curve, n: int = None, kind: str = "chi2") -> np.ndarray:
    """Sequence s: Z/n -> C for the bit oracles on k -> kG.

    kind = "chi2": s(k) = Legendre(x(kG), p) as +1/-1 (0 at x = 0), so in
    particular s(0) = 0 because 0*G is the point at infinity (x := 0).
    kind = "lsb":  s(k) = +1 if the low bit of x(kG) is 0 else -1, with the
    convention x(O) := 0 (hence s(0) = +1).
    """
    if n is None:
        n = c.n
    s = np.zeros(n, dtype=complex)
    for k in range(n):
        pnt = c.mul(k, c.G)
        x = 0 if pnt is None else pnt.x
        if kind == "chi2":
            s[k] = legendre(x, c.p)
        elif kind == "lsb":
            s[k] = 1.0 if (x & 1) == 0 else -1.0
        else:
            raise ValueError(f"unknown oracle {kind!r}")
    return s


def A_matrix(s: np.ndarray, n: int = None) -> np.ndarray:
    """A(q, p) = (1/n) sum_k s(k+q) conj(s(k)) exp(2 pi i p k / n).

    Computed with the inverse FFT: A[q] = ifft(roll(s,-q) * conj(s)).
    """
    s = np.asarray(s, dtype=complex)
    if n is None:
        n = s.size
    A = np.empty((n, n), dtype=complex)
    for q in range(n):
        A[q] = np.fft.ifft(np.roll(s, -q) * np.conj(s))
    return A


def gowers_u3_8_fft(s: np.ndarray, n: int = None) -> float:
    """Q = (1/n) sum_{q,p} |A(q,p)|^4 (quadratic-Fourier / standard identity)."""
    if n is None:
        n = s.size
    A = A_matrix(s, n)
    return float(np.sum(np.abs(A) ** 4) / n)


def gowers_u3_8_nested(s: np.ndarray, n: int = None) -> float:
    """||s||_{U^3}^8 = E_q ||Delta_q s||_{U^2}^4, with
    ||g||_{U^2}^4 = sum_p |g_hat(p)|^4 = sum_p |fft(g)_p|^4 / n^4."""
    if n is None:
        n = s.size
    s = np.asarray(s, dtype=complex)
    total = 0.0
    for q in range(n):
        g = np.roll(s, -q) * np.conj(s)
        total += np.sum(np.abs(np.fft.fft(g)) ** 4) / n ** 4
    return float(total / n)


def gowers_u3_8_cube(s: np.ndarray, n: int = None) -> float:
    """Direct 8-fold Gowers cube, factorised exactly as
    (1/n^4) sum_{h1,h2} |sum_x s(x) conj s(x+h1) conj s(x+h2) s(x+h1+h2)|^2."""
    if n is None:
        n = s.size
    s = np.asarray(s, dtype=complex)
    total = 0.0
    for h1 in range(n):
        a1 = np.conj(np.roll(s, -h1))
        for h2 in range(n):
            inner = np.sum(s * a1 * np.conj(np.roll(s, -h2))
                           * np.roll(s, -((h1 + h2) % n)))
            total += float(abs(inner) ** 2)
    return float(total / n ** 4)


def gowers_u3_8_explicit(s: np.ndarray, n: int = None) -> float:
    """Un-factorised 8-fold cube:
    (1/n^4) sum_{x,h1,h2,h3} s(x) conj s(x+h1) conj s(x+h2) s(x+h1+h2)
      conj s(x+h3) s(x+h1+h3) s(x+h2+h3) conj s(x+h1+h2+h3).

    Loops over h1, h2, h3 (vectorised over x); use for small n only.
    """
    if n is None:
        n = s.size
    s = np.asarray(s, dtype=complex)
    total = 0.0
    for h1 in range(n):
        c1 = np.conj(np.roll(s, -h1))
        for h2 in range(n):
            c2 = np.conj(np.roll(s, -h2))
            f12 = np.roll(s, -((h1 + h2) % n))
            for h3 in range(n):
                v = (s * c1 * c2 * f12
                     * np.conj(np.roll(s, -h3))
                     * np.roll(s, -((h1 + h3) % n))
                     * np.roll(s, -((h2 + h3) % n))
                     * np.conj(np.roll(s, -((h1 + h2 + h3) % n))))
                total += float(np.real(np.sum(v)))
    return float(total / n ** 4)


def m2_from_quantity(q: float) -> float:
    """M2 := -log2(q) with q = (1/n) sum_{q,p} |<psi_s| D_{q,p} |psi_s>|^4.

    Then ||s||_{U^3} = 2^{-M2/8} exactly, because q = ||s||_{U^3}^8.
    """
    return float(-math.log2(q))


# ---------------------------------------------------------------------- #
#  (C) Single-register Schmidt spectrum                                   #
# ---------------------------------------------------------------------- #
def state_vector(s: np.ndarray, n: int = None) -> np.ndarray:
    """|psi_s> = n^{-1/2} sum_k s(k)|k> zero-padded at the end to 2^m."""
    if n is None:
        n = s.size
    m = max(1, math.ceil(math.log2(n)))
    v = np.zeros(1 << m, dtype=complex)
    v[:n] = np.asarray(s, dtype=complex) / math.sqrt(n)
    return v


def schmidt_spectrum(s: np.ndarray, n: int = None,
                     tol_rel: float = 1e-12) -> Tuple[int, int, int, int, float]:
    """Schmidt rank and midpoint entropy of the zero-padded state.

    Returns (m, r, c, rank, Smid): m = ceil(log2 n), the register split is
    r | c with r = m//2, c = m - r; rank counts singular values above
    tol_rel * sigma_max; Smid is the Shannon entropy (base 2) of the normalised
    squared singular values.
    """
    if n is None:
        n = s.size
    v = state_vector(s, n)
    m = max(1, math.ceil(math.log2(n)))
    r = m // 2
    c = m - r
    mat = v.reshape(1 << r, 1 << c)
    sv = np.linalg.svd(mat, compute_uv=False)
    rank = int(np.sum(sv > tol_rel * sv.max()))
    p2 = sv ** 2
    p2 = p2 / p2.sum()
    nz = p2[p2 > 1e-15]
    smid = float(-np.sum(nz * np.log2(nz)))
    return m, r, c, rank, smid
