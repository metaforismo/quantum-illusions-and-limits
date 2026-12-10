"""Curve-structure audit for ``E: y^2 = x^3 + 7`` and its CM twins.

This module verifies three families of structural claims about the
Weierstrass curve ``y^2 = x^3 + b`` with ``b = 7`` (secp256k1 and its small
"twins" ``(p, n)`` where ``#E(F_p) = n`` is prime):

* **Stickelberger criterion** (waves 13/22).  With
  ``eta(P) = x(P)^3 / (x(P)^3 + 4b)`` in ``F_p`` and the cubic
  ``g(t) = 27 t^3 - 27 t^2 + (1 - 1/eta)``, the curve has complex
  multiplication by ``Z[omega]`` exactly when the cubic has a single root in
  ``F_p`` for every point -- equivalently when
  ``Legendre(3 (eta - 1) (3 eta + 1), p) == -1`` for every point.  The
  discriminant law ``disc(27 x^3 - 27 x^2 + d) = 19683 d (4 - d)`` turns the
  root count into a Legendre symbol on ``d = 1 - 1/eta``.

* **Six sextic twists** of real secp256k1 (wave 17, test 4).  Writing the
  Frobenius element as ``pi = c + d omega`` in ``Z[omega]`` with
  ``N(pi) = p`` and ``N(1 - pi) = n``, the six sextic twists
  ``y^2 = x^3 + 7 g^j`` (``g`` a generator of ``F_p^*``) have group orders
  ``n_j = N(pi zeta6^j - 1)``, computed here by pure integer arithmetic in
  ``Z[omega]``.

* **Friendly pair / full CM exchange** (waves 19/20, test 1).  The primes
  ``(p, n)`` form an "amicable cycle" ``#E(F_p) = n`` and ``#E(F_n) = p``;
  the cube roots of unity ``beta`` (mod ``p``) and ``lambda`` (mod ``n``)
  exchange the CM structure, and ``omega512 = CRT(beta, lambda)`` is a cube
  root of unity in ``Z/(p n) Z``.

Everything is deterministic.  Every routine here depends only on the shared
``qil.fp`` / ``qil.ec`` primitives plus, for the (potentially slow) integer
factorisations, a lazily imported :mod:`sympy`.
"""

from __future__ import annotations

import math
from typing import Optional

from .ec import Curve, SECP256K1
from .fp import factor, inv_mod, legendre, mod_sqrt

__all__ = [
    "B",
    "TWINS",
    "SECP256K1_P",
    "SECP256K1_N",
    "eta_value",
    "stickelberger_symbol",
    "stickelberger_point_split",
    "stickelberger_disc_split",
    "smallest_primitive_root",
    "is_primitive_root",
    "twist_battery",
    "twist_battery_aggregate",
    "discriminant_law_symbolic",
    "frobenius_cd",
    "omega_norm",
    "omega_mul",
    "omega_pow",
    "zeta6",
    "sextic_twist_orders",
    "factor_int",
    "cube_root_unity",
    "cm_cube_roots",
    "crt_pair",
    "omega512",
    "bounded_factor",
]

#: The curve coefficient ``b`` fixed throughout this audit.
B = 7

#: The small CM twins ``(p, n)`` with ``#E(F_p) = n`` (prime).
TWINS = [(43, 31), (97, 79), (349, 313), (907, 967), (12409, 12613)]

SECP256K1_P = SECP256K1.p
SECP256K1_N = SECP256K1.n

_O = None


# --------------------------------------------------------------------------- #
#  (A) Stickelberger criterion
# --------------------------------------------------------------------------- #
def eta_value(x: int, p: int, b: int = B) -> Optional[int]:
    """``eta = x^3 / (x^3 + 4b)`` in ``F_p``; ``None`` if the denominator is 0."""
    x3 = x * x * x % p
    den = (x3 + 4 * b) % p
    if den == 0:
        return None
    return x3 * inv_mod(den, p) % p


def stickelberger_symbol(eta: int, p: int) -> int:
    """``Legendre(3 (eta - 1) (3 eta + 1), p)`` as ``-1 / 0 / +1``."""
    return legendre(3 * (eta - 1) * (3 * eta + 1) % p, p)


def stickelberger_point_split(p: int, b: int = B):
    """Apply the point-level Stickelberger criterion to every affine point.

    Returns ``(counts, total, skipped)`` where ``counts`` maps each Legendre
    value ``-1, 0, +1`` to the number of points producing it, ``total`` is the
    number of points evaluated and ``skipped`` the number of points whose
    ``x^3 + 4b`` vanishes (so ``eta`` is undefined).
    """
    curve = Curve(p, b)
    counts = {-1: 0, 0: 0, 1: 0}
    total = 0
    skipped = 0
    for P in curve.points():
        eta = eta_value(P.x, p, b)
        if eta is None:
            skipped += 1
            continue
        total += 1
        counts[stickelberger_symbol(eta, p)] += 1
    return counts, total, skipped


def stickelberger_disc_split(p: int, b: int = B):
    """The same criterion expressed through the discriminant law.

    For ``d = 1 - 1/eta`` the cubic ``27 x^3 - 27 x^2 + d`` has discriminant
    ``19683 d (4 - d)``, and ``Legendre(disc, p)`` equals
    ``Legendre(3 (eta - 1) (3 eta + 1), p)``.  A non-residue discriminant
    means the cubic is irreducible and has exactly one root in ``F_p``.
    Returns the same ``(counts, total, skipped)`` tuple.
    """
    curve = Curve(p, b)
    counts = {-1: 0, 0: 0, 1: 0}
    total = 0
    skipped = 0
    for P in curve.points():
        eta = eta_value(P.x, p, b)
        if eta is None:
            skipped += 1
            continue
        d = (1 - inv_mod(eta, p)) % p
        disc = (19683 * d * (4 - d)) % p
        total += 1
        counts[legendre(disc, p)] += 1
    return counts, total, skipped


def discriminant_law_symbolic():
    """Return ``(computed, expected)`` sympy expressions for ``disc``.

    Both should simplify to the same polynomial in ``d``.  Requires sympy.
    """
    from sympy import discriminant, expand, symbols

    x = symbols("x")
    d = symbols("d")
    computed = expand(discriminant(27 * x ** 3 - 27 * x ** 2 + d, x))
    expected = expand(19683 * d * (4 - d))
    return computed, expected


def distinct_prime_factors(n: int) -> set:
    """The distinct prime factors of ``n`` (sympy for large ``n``)."""
    if n < 10 ** 12:
        return set(factor(n))
    from sympy import factorint

    return set(factorint(n))


def smallest_primitive_root(p: int) -> int:
    """The smallest primitive root modulo the odd prime ``p``."""
    fac = distinct_prime_factors(p - 1)
    g = 2
    while True:
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
        g += 1


def is_primitive_root(g: int, p: int) -> bool:
    """True iff ``g`` is a primitive root (generator of ``F_p^*``)."""
    g %= p
    if g == 0:
        return False
    return all(pow(g, (p - 1) // q, p) != 1 for q in distinct_prime_factors(p - 1))


def twist_battery(p: int, b: int = B, jmax: int = 5):
    """Point-level criterion on the twists ``y^2 = x^3 + b g^j``.

    ``g`` is the smallest primitive root of ``F_p^*``.  Returns a list of
    dicts, one per ``j`` in ``0..jmax`` (``j = 0`` is the base curve), with
    keys ``j``, ``b``, ``counts``, ``total``, ``skipped``.
    """
    g = smallest_primitive_root(p)
    assert is_primitive_root(g, p)
    out = []
    for j in range(jmax + 1):
        bj = b * pow(g, j, p) % p
        counts, total, skipped = stickelberger_point_split(p, bj)
        out.append({"j": j, "b": bj, "counts": counts,
                    "total": total, "skipped": skipped})
    return out


def twist_battery_aggregate(p: int, b: int = B, jmax: int = 5):
    """Sum ``(-1, 0, +1)`` point counts over the whole twist battery."""
    aggr = {-1: 0, 0: 0, 1: 0}
    for row in twist_battery(p, b, jmax):
        for k in (-1, 0, 1):
            aggr[k] += row["counts"][k]
    return aggr


# --------------------------------------------------------------------------- #
#  (B) Frobenius element in Z[omega] and the six sextic twists
# --------------------------------------------------------------------------- #
def omega_norm(a: int, b: int) -> int:
    """Norm in ``Z[omega]``: ``N(a + b omega) = a^2 - a b + b^2``."""
    return a * a - a * b + b * b


def omega_mul(a: int, b: int, c: int, d: int):
    """Multiply ``(a + b omega)(c + d omega)`` using ``omega^2 = -omega - 1``."""
    return a * c - b * d, a * d + b * c - b * d


def omega_pow(a: int, b: int, k: int):
    """``(a + b omega)^k`` by repeated multiplication."""
    ra, rb = 1, 0
    for _ in range(k):
        ra, rb = omega_mul(ra, rb, a, b)
    return ra, rb


def zeta6():
    """A primitive sixth root of unity in ``Z[omega]``, namely ``-omega``.

    Its powers enumerate the units ``{1, -omega, omega^2, -1, omega, -omega^2}``,
    which is the ordering under which the six sextic twist orders are indexed.
    """
    return (0, -1)


def frobenius_cd(prime: int = None, order: int = None):
    """``(c, d, t)`` with ``pi = c + d omega``, ``N(pi) = p``, ``N(1 - pi) = n``.

    Uses ``t = p + 1 - n`` and solves ``3 c^2 - 3 t c + (t^2 - p) = 0`` so that
    ``d = 2 c - t``.  The discriminant ``3 (4 p - t^2)`` must be a perfect
    square (it is a Frobenius element of a CM ``j = 0`` curve).
    """
    p = SECP256K1_P if prime is None else prime
    n = SECP256K1_N if order is None else order
    t = p + 1 - n
    disc = 3 * (4 * p - t * t)
    s = math.isqrt(disc)
    if s * s != disc:
        raise ValueError("3 (4p - t^2) is not a perfect square; no CM element")
    for sign in (1, -1):
        num = 3 * t + sign * s
        if num % 6 == 0:
            c = num // 6
            d = 2 * c - t
            # 1 - pi = (1 - c) + (-d) omega, so N(1-pi) = (1-c)^2 + (1-c)d + d^2
            if omega_norm(c, d) == p and omega_norm(1 - c, -d) == n:
                return c, d, t
    raise ValueError("no valid (c, d) solution")


def sextic_twist_orders(prime: int = None, order: int = None):
    """The six sextic twist orders ``n_j = N(pi zeta6^j - 1)``.

    Returns ``(orders, c, d, t)`` with ``orders[0] == n``.
    """
    c, d, t = frobenius_cd(prime, order)
    zc, zd = zeta6()
    orders = []
    for j in range(6):
        wc, wd = omega_pow(zc, zd, j)
        pc, pd = omega_mul(c, d, wc, wd)
        orders.append(omega_norm(pc - 1, pd))
    return orders, c, d, t


def factor_int(n: int, limit: int = 10 ** 6):
    """Bounded sympy factorisation: returns ``{prime: exponent}``.

    Uses :func:`sympy.factorint` with a trial-division ``limit``; for a factor
    that cannot be split within the internal budget it is returned as a single
    (possibly composite) key.  Lazily imports sympy.
    """
    from sympy import factorint

    return factorint(n, limit=limit)


def bounded_factor(n: int, bound: int = 2 * 10 ** 7):
    """Trial division up to ``bound``; returns ``(small, cofactor)``.

    ``small`` is ``{prime: exponent}`` for primes ``<= bound``; ``cofactor``
    is the remaining integer (1 if fully factored).
    """
    small: dict[int, int] = {}
    d = 2
    while d <= bound and d * d <= n:
        while n % d == 0:
            small[d] = small.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    return small, n


# --------------------------------------------------------------------------- #
#  (C) Friendly pair / full CM exchange
# --------------------------------------------------------------------------- #
def cube_root_unity(p: int) -> int:
    """A primitive cube root of unity ``omega`` in ``F_p``.

    ``omega = (sqrt(-3) - 1) / 2`` satisfies ``omega^2 + omega + 1 == 0``.
    Note that ``sqrt(-3)`` itself is *not* a cube root of unity: it only
    satisfies ``(sqrt(-3))^2 = -3``.
    """
    s = mod_sqrt((-3) % p, p)
    return (s - 1) * inv_mod(2, p) % p


def cm_cube_roots(p: int) -> tuple:
    """The two roots of ``x^2 + x + 1`` in ``F_p`` as ``(r, -r - 1)``."""
    r = cube_root_unity(p)
    return r, (-r - 1) % p


def crt_pair(a: int, m: int, b: int, n: int) -> int:
    """CRT solution ``x == a (mod m)``, ``x == b (mod n)`` in ``[0, mn)``."""
    return (a + m * ((b - a) * inv_mod(m, n) % n)) % (m * n)


def omega512(prime: int = None, order: int = None) -> int:
    """``omega512 = CRT(beta mod p, lambda mod n)`` in ``Z/(p n) Z``.

    ``beta`` and ``lambda`` are the cube roots of unity in ``F_p`` and
    ``F_n`` returned by :func:`cube_root_unity`.
    """
    p = SECP256K1_P if prime is None else prime
    n = SECP256K1_N if order is None else order
    beta = cube_root_unity(p)
    lam = cube_root_unity(n)
    return crt_pair(beta % p, p, lam % n, n)


def find_generator(curve: Curve, order: int, start: int = 0):
    """First point of ``curve`` (searching by x) whose order is ``order``.

    ``curve`` must not carry an ``n`` (otherwise ``mul`` reduces exponents).
    Returns ``None`` if no such point is found.
    """
    assert curve.n is None
    for P in curve.points():
        if P.x < start:
            continue
        if curve.mul(order, P) is not _O:
            continue
        # order divides `order`; confirm no proper divisor already kills P
        if all(curve.mul(order // q, P) is not _O for q in factor(order)):
            return P
    return None
