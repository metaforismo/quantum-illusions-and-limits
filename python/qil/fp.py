"""Finite-field and number-theoretic helpers.

Pure-Python, dependency-free (standard library only) so that every result in
this repository can be reproduced with a stock CPython interpreter.

Everything here is deterministic: ``is_prime`` uses a fixed Miller-Rabin base
set (deterministic for n < 3.3 * 10**24 with the first 13 primes as bases,
which covers every modulus used in this repository).
"""

from __future__ import annotations

__all__ = [
    "inv_mod",
    "is_prime",
    "legendre",
    "mod_sqrt",
    "factor",
    "is_smooth",
]

# First 13 primes: the resulting Miller-Rabin test is deterministic for
# n < 3_317_044_064_679_887_385_961_981.
_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def inv_mod(a: int, m: int) -> int:
    """Modular inverse of ``a`` modulo ``m``; raises if not invertible."""
    a %= m
    if a == 0:
        raise ZeroDivisionError("0 is not invertible")
    return pow(a, -1, m)


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for the range used in this repository."""
    if n < 2:
        return False
    for p in _MR_BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def legendre(a: int, p: int) -> int:
    """Legendre symbol (a | p) for odd prime p, returned as -1, 0, +1."""
    a %= p
    if a == 0:
        return 0
    ls = pow(a, (p - 1) // 2, p)
    return -1 if ls == p - 1 else ls


def mod_sqrt(a: int, p: int) -> int:
    """Square root of ``a`` modulo the odd prime ``p`` (Tonelli-Shanks).

    Returns one root; the other is ``p - r``.  Raises if ``a`` is not a
    quadratic residue.
    """
    a %= p
    if a == 0:
        return 0
    if legendre(a, p) != 1:
        raise ValueError(f"{a} is not a quadratic residue mod {p}")
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    # Tonelli-Shanks
    q = p - 1
    s = 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while legendre(z, p) != -1:
        z += 1
    m = s
    c = pow(z, q, p)
    t = pow(a, q, p)
    r = pow(a, (q + 1) // 2, p)
    while t != 1:
        i = 0
        t2 = t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
            if i == m:
                raise ValueError("Tonelli-Shanks failed")
        b = pow(c, 1 << (m - i - 1), p)
        m = i
        c = b * b % p
        t = t * c % p
        r = r * b % p
    return r


def factor(n: int) -> dict[int, int]:
    """Trial-division factorisation (small arguments only).

    Returns ``{prime: exponent}``.
    """
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def is_smooth(n: int, bound: int) -> bool:
    """True iff n factors into primes <= bound (trial division)."""
    d = 2
    while d <= bound and d * d <= n:
        while n % d == 0:
            n //= d
        d += 1 if d == 2 else 2
    return n == 1
