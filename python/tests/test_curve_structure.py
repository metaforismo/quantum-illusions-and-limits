"""Verification tests for :mod:`qil.curve_structure`.

Each test corresponds to one claim of the curve-structure audit:

* (A) the Stickelberger criterion, its discriminant-law form and the twist
  battery on the CM twins;
* (B) the six sextic twists of real secp256k1 via the Frobenius element in
  ``Z[omega]``;
* (C) the friendly-pair / CM-exchange claims on ``(907, 967)`` and on real
  secp256k1.

All tests are deterministic (fixed RNG seeds).  Tests that touch the
``256``-bit twist orders avoid unbounded integer factorisation: they confirm
the log's *listed* small factors by exact divisibility and check the bit
length (and, where feasible, primality) of the residual cofactor.
"""

from __future__ import annotations

import random

import pytest
from sympy import isprime as sympy_isprime

from qil.curve_structure import (
    B,
    SECP256K1_N,
    SECP256K1_P,
    TWINS,
    bounded_factor,
    cm_cube_roots,
    crt_pair,
    cube_root_unity,
    find_generator,
    frobenius_cd,
    is_primitive_root,
    omega512,
    omega_norm,
    sextic_twist_orders,
    smallest_primitive_root,
    stickelberger_disc_split,
    stickelberger_point_split,
    twist_battery,
    twist_battery_aggregate,
)
from qil.ec import Curve, SECP256K1, curve_order_naive
from qil.fp import is_prime, legendre, mod_sqrt


# --------------------------------------------------------------------------- #
#  (A) Stickelberger criterion
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("p,n", TWINS)
def test_twins_orders(p, n):
    assert curve_order_naive(p, B) == n, f"#E(F_{p}) = {curve_order_naive(p, B)} != {n}"
    assert is_prime(p) and is_prime(n), f"({p},{n}) not both prime"
    assert p % 3 == 1 and n % 3 == 1


@pytest.mark.parametrize("p,n", TWINS)
def test_stickelberger_all_points(p, n):
    """Legendre(3(eta-1)(3eta+1), p) == -1 for *every* affine point."""
    counts, total, skipped = stickelberger_point_split(p, B)
    assert skipped == 0, f"p={p}: {skipped} points with x^3+4b=0"
    assert total == n - 1, f"p={p}: affine points {total} != n-1 = {n - 1}"
    assert counts == {-1: total, 0: 0, 1: 0}, (
        f"p={p}: criterion split {counts} (expected all -1)")
    assert legendre(-1, p) == (-1) ** ((p - 1) // 2)


def test_discriminant_law_identity():
    """disc(27x^3 - 27x^2 + d) == 19683*d*(4-d) as polynomials."""
    import sympy

    x, d = sympy.symbols("x d")
    computed = sympy.expand(sympy.discriminant(27 * x ** 3 - 27 * x ** 2 + d, x))
    expected = sympy.expand(19683 * d * (4 - d))
    assert sympy.simplify(computed - expected) == 0


@pytest.mark.parametrize("p,n", TWINS)
def test_stickelberger_discriminant_form(p, n):
    """The discriminant law reproduces the point-level criterion exactly."""
    counts_pt, total_pt, skip_pt = stickelberger_point_split(p, B)
    counts_disc, total_disc, skip_disc = stickelberger_disc_split(p, B)
    assert (total_pt, skip_pt) == (total_disc, skip_disc)
    assert counts_pt == counts_disc, (
        f"p={p}: point-form {counts_pt} != disc-form {counts_disc}")
    assert counts_disc == {-1: total_disc, 0: 0, 1: 0}, (
        f"p={p}: disc-form split {counts_disc} (expected all -1)")


@pytest.mark.parametrize("p,n", TWINS)
def test_twist_battery_structure(p, n):
    """3 twist classes are 'one root' (criterion -1), 3 are '0 or 3 roots'."""
    rows = twist_battery(p, B)
    assert len(rows) == 6
    neg = [r for r in rows if r["counts"][-1] > 0]
    pos = [r for r in rows if r["counts"][1] > 0]
    assert len(neg) == 3 and len(pos) == 3, (
        f"p={p}: {len(neg)} -1-class, {len(pos)} +1-class twists")
    assert {r["j"] for r in neg} == {0, 2, 4}, f"p={p}: neg indices "
    assert {r["j"] for r in pos} == {1, 3, 5}, f"p={p}: pos indices"
    for r in rows:
        assert r["counts"][1] == 0 or r["counts"][-1] == 0, (
            f"p={p} j={r['j']}: mixed criterion {r['counts']}")
        assert r["counts"][0] in (0, 3), (
            f"p={p} j={r['j']}: zero-criterion count {r['counts'][0]} not in 0/3")
        nonzero = r["counts"][-1] + r["counts"][1]
        assert nonzero + r["counts"][0] == r["total"]


def test_twist_battery_p12409_exact():
    """Exact per-twist numbers for p = 12409 and the aggregate 6204/6203."""
    rows = twist_battery(12409, B)
    observed = [(r["counts"][-1], r["counts"][0], r["counts"][1]) for r in rows]
    expected = [
        (12612, 0, 0),      # j=0  secp256k1
        (0, 0, 12584),      # j=1  (+1, 6 skipped)
        (12384, 3, 0),      # j=2  cubic twist
        (0, 0, 12206),      # j=3  cubic twist
        (12228, 0, 0),      # j=4  cubic twist
        (0, 3, 12428),      # j=5  (+1)
    ]
    assert observed == expected, f"p=12409 twist battery: {observed}"

    aggr = twist_battery_aggregate(12409, B)
    assert (aggr[-1], aggr[0], aggr[1]) == (37224, 6, 37218), (
        f"p=12409 aggregate {aggr}")
    assert aggr[-1] // 6 == 6204 and aggr[1] // 6 == 6203, (
        "aggregate/6 does not give the log's 6204/6203")


def test_primitive_roots_of_twins():
    for p, _ in TWINS:
        g = smallest_primitive_root(p)
        assert is_primitive_root(g, p), f"{g} is not a primitive root mod {p}"


# --------------------------------------------------------------------------- #
#  (B) Six sextic twists of real secp256k1
# --------------------------------------------------------------------------- #
def test_frobenius_element():
    c, d, t = frobenius_cd()
    assert 2 * c - d == t
    assert omega_norm(c, d) == SECP256K1_P, "N(pi) != p"
    assert omega_norm(1 - c, -d) == SECP256K1_N, "N(1-pi) != n"
    assert (SECP256K1_P + 1 - SECP256K1_N) == t


def test_sextic_twist_orders():
    orders, c, d, t = sextic_twist_orders()
    assert len(orders) == 6
    assert orders[0] == SECP256K1_N, "n_0 != n"
    assert is_prime(SECP256K1_N), "secp256k1 n is not prime"
    assert SECP256K1_N.bit_length() == 256
    for j, nj in enumerate(orders):
        assert nj > 0 and nj * 1 == nj
        if j > 0:
            assert nj != SECP256K1_N, f"n_{j} equals n"
    # the six orders are all distinct
    assert len(set(orders)) == 6


def test_sextic_twist_factor_claims():
    """Compare the computed twist orders with the audited factor claims.

    The log indexes the twists by ``zeta6 = -omega``; the listed small factors
    are confirmed by exact divisibility.  The residual cofactor bit lengths are
    those the log reports.  Where the log omits extra small factors, they are
    confirmed as well (see the audited report).
    """
    orders, _, _, _ = sextic_twist_orders()

    # j=1: small factor 2^2 * 3, residual 253 bits.
    assert orders[1] % 12 == 0
    small1, cof1 = bounded_factor(orders[1], 2 * 10 ** 7)
    assert small1.get(2) == 2 and small1.get(3) == 1
    assert cof1.bit_length() == 253, f"j=1 residual {cof1.bit_length()} bits"
    # the log's 253-bit 'largest factor' is composite: it also contains this
    assert orders[1] % 20412485227 == 0

    # j=2: factor 109903, largest prime factor 188 bits.
    assert orders[2] % 109903 == 0
    assert orders[2] % 12977017 == 0 and orders[2] % 383229727 == 0
    cof2 = orders[2] // (109903 * 12977017 * 383229727)
    assert cof2.bit_length() == 188 and sympy_isprime(cof2), (
        f"j=2 largest factor {cof2.bit_length()} bits, prime={sympy_isprime(cof2)}")

    # j=3: exact factorisation 3^2 * 13^2 * 3319 * 22639 * (220-bit prime).
    assert orders[3] % (3 ** 2 * 13 ** 2 * 3319 * 22639) == 0
    cof3 = orders[3] // (3 ** 2 * 13 ** 2 * 3319 * 22639)
    assert cof3.bit_length() == 220 and sympy_isprime(cof3), (
        f"j=3 largest factor {cof3.bit_length()} bits, prime={sympy_isprime(cof3)}")

    # j=4: listed 2^2 * 7^2 * 10903, largest 180 bits.
    assert orders[4] % (2 ** 2 * 7 ** 2 * 10903) == 0
    assert orders[4] % 10833080827 == 0 and orders[4] % 5290657 == 0
    cof4 = orders[4] // (2 ** 2 * 7 ** 2 * 10903 * 10833080827 * 5290657)
    assert cof4.bit_length() == 180, f"j=4 largest factor {cof4.bit_length()} bits"

    # j=5: listed 3 * 199 * 18979, largest 233 bits.
    assert orders[5] % (3 * 199 * 18979) == 0
    cof5 = orders[5] // (3 * 199 * 18979)
    assert cof5.bit_length() == 233, f"j=5 largest factor {cof5.bit_length()} bits"


def test_n_plus_one_factorisation():
    """n+1 = 2 * 13 * 83 * 45751 * 509879 * P211 (log omits 509879)."""
    m = SECP256K1_N + 1
    for q in (2, 13, 83, 45751):
        assert m % q == 0
    assert m % 509879 == 0, "extra factor 509879 missing"
    cof = m // (2 * 13 * 83 * 45751 * 509879)
    assert cof.bit_length() == 211 and sympy_isprime(cof), (
        f"cofactor {cof.bit_length()} bits, prime={sympy_isprime(cof)}")


def test_g3_is_primitive_root():
    assert is_primitive_root(3, SECP256K1_P), "3 is not a primitive root mod p"


# --------------------------------------------------------------------------- #
#  (C) Friendly pair / full CM exchange
# --------------------------------------------------------------------------- #
def test_friendly_pair_small():
    p, n = 907, 967
    assert curve_order_naive(967, B) == 907, "#E(F_967) != 907"
    assert curve_order_naive(907, B) == 967, "#E(F_907) != 967"
    t_p = (p + 1) - n
    t_n = (n + 1) - 907
    assert (t_p, t_n) == (-59, 61) and t_p + t_n == 2

    curve = Curve(967, B)  # n unset -> real scalar multiplication
    G2 = find_generator(curve, 907)
    assert G2 is not None, "no generator of order 907 found"
    assert curve.mul(907, G2) is None, "[907]G2 != O"
    assert curve.mul(906, G2) == curve.neg(G2), "[906]G2 != -G2"


def test_secp_primes_and_order():
    p, n = SECP256K1_P, SECP256K1_N
    assert is_prime(p) and is_prime(n), "p and n must be prime"
    assert p != n
    assert p.bit_length() == 256 and n.bit_length() == 256
    curve = Curve(p, B)  # n unset -> real double-and-add, no mod-n shortcut
    assert curve.mul(n, SECP256K1.G) is None, "[n]G != O"


def test_secp_E_Fn_lift():
    """Probabilistic check that #E(F_n) == p: 3 random lifted points."""
    p, n = SECP256K1_P, SECP256K1_N
    curve = Curve(n, B)
    rng = random.Random(1234)
    pts = []
    while len(pts) < 3:
        x = rng.randrange(1, n)
        Q = curve.lift_x(x)
        if Q is not None:
            pts.append(Q)
    assert len(pts) == 3
    for Q in pts:
        assert curve.mul(p, Q) is None, "[p]P != O on E(F_n)"


def test_cm_cube_roots():
    """beta, lambda are cube roots of unity (sqrt(-3) itself is not)."""
    p, n = SECP256K1_P, SECP256K1_N
    beta = cube_root_unity(p)
    lam = cube_root_unity(n)
    assert (beta * beta + beta + 1) % p == 0
    assert (lam * lam + lam + 1) % n == 0

    s = mod_sqrt((-3) % p, p)
    assert s * s % p == (-3) % p
    assert (s * s + s + 1) % p != 0, (
        "sqrt(-3) should NOT satisfy x^2+x+1==0 (literal log claim is false)")


def test_endomorphism_candidates():
    """(x, y) -> (beta x, y) equals multiplication by exactly one cube root."""
    p, n = SECP256K1_P, SECP256K1_N
    beta = cube_root_unity(p)
    r1, r2 = cm_cube_roots(n)

    curve = Curve(p, B)
    rng = random.Random(4321)
    pts = []
    while len(pts) < 5:
        x = rng.randrange(1, p)
        Q = curve.lift_x(x)
        if Q is not None:
            pts.append(Q)
    assert len(pts) == 5

    def score(k):
        hit = 0
        for P in pts:
            R = curve.mul(k, P)
            if R is not None and R.x == beta * P.x % p:
                hit += 1
        return hit

    s1, s2 = score(r1), score(r2)
    assert {s1, s2} == {0, 5}, (
        f"candidates scored {s1}/5 and {s2}/5 (expected one perfect match)")


def test_omega512():
    """omega512^2 + omega512 + 1 == 0 mod (p n)."""
    p, n = SECP256K1_P, SECP256K1_N
    om = omega512()
    assert 0 <= om < p * n
    assert (om * om + om + 1) % (p * n) == 0
    # and it reduces to the right cube roots respectively
    assert om % p == cube_root_unity(p)
    assert om % n == cube_root_unity(n)
    # CRT helper sanity
    assert crt_pair(2, 3, 3, 5) == 8
