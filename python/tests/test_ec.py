"""Sanity tests for the core library (elliptic curves over prime fields)."""

import pytest

from qil.ec import (
    Curve,
    Point,
    SECP256K1,
    curve_order_naive,
    find_twins,
)
from qil.fp import inv_mod, is_prime, legendre, mod_sqrt


def test_secp256k1_constants():
    C = SECP256K1
    assert C.on_curve(C.G)
    assert C.mul(C.n, C.G) is None
    assert C.mul(C.n - 1, C.G) == C.neg(C.G)
    assert is_prime(C.p) and is_prime(C.n)
    assert C.p % 3 == 1  # -3 is a quadratic residue (CM by Z[omega])


def test_twin_orders():
    for p, expected in [
        (43, 31),
        (97, 79),
        (349, 313),
        (907, 967),
        (12409, 12613),
        (547, 547),
    ]:
        assert curve_order_naive(p, 7) == expected
        if expected != 547:
            assert is_prime(expected)


def test_find_twins_contains_known_curves():
    twins = find_twins(1200)
    found = {(c.p, c.n) for c in twins}
    for pair in [(43, 31), (97, 79), (349, 313), (907, 967), (547, 547)]:
        assert pair in found


def test_group_law_sanity():
    C = SECP256K1
    G = C.G
    P = C.mul(7, G)
    Q = C.mul(11, G)
    assert C.add(P, Q) == C.mul(18, G)
    assert C.add(P, C.neg(P)) is None
    assert C.double(P) == C.mul(14, G)
    # associativity sample
    R = C.mul(13, G)
    assert C.add(C.add(P, Q), R) == C.add(P, C.add(Q, R))


def test_mod_sqrt_and_legendre():
    p = 97
    for a in range(1, 10):
        ls = legendre(a, p)
        if ls == 1:
            r = mod_sqrt(a, p)
            assert r * r % p == a
        elif ls == -1:
            with pytest.raises(ValueError):
                mod_sqrt(a, p)
    # p = 349 ≡ 1 mod 4 exercises Tonelli-Shanks' general branch
    p = 349
    for a in (2, 3, 5, 7, 11):
        if legendre(a, p) == 1:
            r = mod_sqrt(a, p)
            assert r * r % p == a


def test_inv_mod_errors():
    with pytest.raises(ZeroDivisionError):
        inv_mod(0, 7)
    assert inv_mod(3, 7) * 3 % 7 == 1
