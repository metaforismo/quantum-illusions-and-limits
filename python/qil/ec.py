"""Elliptic-curve arithmetic over prime fields: y^2 = x^3 + a*x + b.

Pure-Python reference implementation used throughout the verification suite.
The formulas follow the standard short-Weierstrass chord-and-tangent group
law (a = 0 for secp256k1 and all its twins used here).

Correctness is intentionally over the ``qil.fp`` primitives only; every claim
verified with this module is re-verified in ``python/tests`` against an
independent computation path (e.g. sympy expressions or a second formula).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from .fp import legendre, mod_sqrt

__all__ = [
    "Point",
    "Curve",
    "SECP256K1",
    "curve_order_naive",
    "find_twins",
]

_O = None  # single sentinel for the point at infinity


@dataclass(frozen=True)
class Point:
    """An affine point on a curve over F_p (never the point at infinity)."""

    x: int
    y: int


class Curve:
    """y^2 = x^3 + a*x + b over the prime field F_p."""

    def __init__(self, p: int, b: int, a: int = 0, n: Optional[int] = None,
                 G: Optional[Point] = None):
        self.p = p
        self.a = a % p
        self.b = b % p
        self.n = n
        self.G = G

    # ------------------------------------------------------------------ #
    #  Membership                                                         #
    # ------------------------------------------------------------------ #
    def on_curve(self, P) -> bool:
        if P is _O:
            return True
        lhs = P.y * P.y % self.p
        rhs = (P.x * P.x * P.x + self.a * P.x + self.b) % self.p
        return lhs == rhs

    def rhs(self, x: int) -> int:
        return (x * x * x + self.a * x + self.b) % self.p

    # ------------------------------------------------------------------ #
    #  Group law                                                          #
    # ------------------------------------------------------------------ #
    def neg(self, P):
        if P is _O:
            return _O
        return Point(P.x, (-P.y) % self.p)

    def add(self, P, Q):
        """Chord-and-tangent addition; handles all special cases."""
        if P is _O:
            return Q
        if Q is _O:
            return P
        p = self.p
        if P.x == Q.x:
            if (P.y + Q.y) % p == 0:
                return _O
            # doubling (P == Q up to sign; same x and y)
            lam = (3 * P.x * P.x + self.a) * pow(2 * P.y, -1, p) % p
        else:
            lam = (Q.y - P.y) * pow(Q.x - P.x, -1, p) % p
        x3 = (lam * lam - P.x - Q.x) % p
        y3 = (lam * (P.x - x3) - P.y) % p
        return Point(x3, y3)

    def double(self, P):
        return self.add(P, P)

    def mul(self, k: int, P):
        """Scalar multiplication (double-and-add, MSB first)."""
        if self.n is not None and self.n > 0:
            k %= self.n
        if k == 0 or P is _O:
            return _O
        if k < 0:
            return self.mul(-k, self.neg(P))
        R = _O
        for bit in bin(k)[2:]:
            R = self.double(R)
            if bit == "1":
                R = self.add(R, P)
        return R

    # ------------------------------------------------------------------ #
    #  Point generation                                                   #
    # ------------------------------------------------------------------ #
    def lift_x(self, x: int):
        """Return a point with that x-coordinate, or None if x is not valid."""
        r = self.rhs(x % self.p)
        if legendre(r, self.p) != 1:
            return None
        return Point(x % self.p, mod_sqrt(r, self.p))

    def points(self):
        """All affine points (enumeration; small p only)."""
        for x in range(self.p):
            r = self.rhs(x)
            if r == 0:
                yield Point(x, 0)
            elif legendre(r, self.p) == 1:
                y = mod_sqrt(r, self.p)
                yield Point(x, y)
                yield Point(x, (self.p - y) % self.p)

    def order_from_generator(self) -> Optional[int]:
        """If G is set, return its exact order by naive search of divisors.

        Only usable for small n; used in tests to cross-check.
        """
        if self.G is None:
            return None
        if self.n is not None:
            assert self.mul(self.n, self.G) is _O
            # n prime in all uses; confirm
            for q in range(2, self.n):
                if self.n % q == 0 and self.mul(self.n // q, self.G) is _O:
                    return None
            return self.n
        # exact order by baby-step over multiples
        R = self.G
        k = 1
        while R is not _O:
            R = self.add(R, self.G)
            k += 1
            if k > 10_000_000:
                raise RuntimeError("order search too large")
        return k


def curve_order_naive(p: int, b: int, a: int = 0) -> int:
    """#E(F_p) by direct enumeration (small p only)."""
    total = 1  # point at infinity
    for x in range(p):
        r = (x * x * x + a * x + b) % p
        ls = legendre(r, p)
        if ls == 0:
            total += 1
        elif ls == 1:
            total += 2
    return total


def find_twins(p_max: int, b: int = 7, require_prime_order: bool = True):
    """All primes p <= p_max for which #E(F_p) is prime (CM j = 0 twins).

    Returns a list of ``Curve`` with ``n`` set and a canonical generator ``G``
    (the point with the smallest x among points of order n).
    """
    from .fp import is_prime

    out = []
    p = 5
    while p <= p_max:
        if is_prime(p) and p % 6 == 1:  # CM discriminant -3 needs (p-1) % 3 == 0
            n = curve_order_naive(p, b)
            if (not require_prime_order) or is_prime(n):
                c = Curve(p, b, n=n)
                G = None
                for Q in c.points():
                    if c.mul(n, Q) is _O:
                        G = Q
                        break
                if G is not None:
                    c.G = G
                    out.append(c)
        p += 1
    return out


def _secp256k1() -> Curve:
    p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
    n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
    gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
    c = Curve(p, 7, n=n, G=Point(gx, gy))
    assert c.on_curve(c.G)
    assert c.mul(n, c.G) is _O
    return c


SECP256K1 = _secp256k1()
