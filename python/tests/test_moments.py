"""Tests for the Wave 16-18 moment-sum laws (exact integer arithmetic)."""

import pytest

from qil.ec import Curve, curve_order_naive
from qil.moments import (
    centroid_shift,
    coset_sum,
    element_of_order,
    moment,
    moment_minus1,
    peak_smooth_order,
    subgroup_of_order,
    verify_centroid_shift,
    verify_coset_projection,
    verify_rescaling_laws,
)


def twin(p: int, n: int) -> Curve:
    c = Curve(p, 7)
    assert curve_order_naive(p, 7) == n
    c.n = n
    # canonical generator: smallest x point of order n
    for Q in c.points():
        if c.mul(n, Q) is None:
            c.G = Q
            break
    assert c.G is not None
    return c


TWINS = [(43, 31, 11), (97, 79, 29), (349, 313, 73), (907, 967, 137)]


@pytest.mark.parametrize("p,n,d", TWINS)
def test_rescaling_laws(p, n, d):
    c = twin(p, n)
    res = verify_rescaling_laws(c, d)
    for name, ok in res.items():
        assert ok, f"{name} failed on (p={p}, n={n}, d={d})"


@pytest.mark.parametrize("p,n,d", TWINS)
def test_moment_small_j_handwritten(p, n, d):
    # small independent re-derivation for j = 1 and j = -1 with a hand-rolled phi
    c = twin(p, n)
    phi_table = {(k * 7) % n: (k * k + 1) % n for k in range(1, n)}
    phi = lambda k: phi_table[k]  # noqa: E731

    lhs1 = moment(n, phi, 1, d)
    rhs1 = pow(d, -1, n) * moment(n, phi, 1, 1) % n
    assert lhs1 == rhs1

    lhsm = moment_minus1(n, phi, d)
    rhsm = d * moment_minus1(n, phi, 1) % n
    assert lhsm == rhsm


def test_element_of_order():
    n = 313
    for m in (4, 6, 8, 12, 13, 24, 26):
        h = element_of_order(n, m)
        assert pow(h, m, n) == 1
        for q in (2, 3, 13):
            if m % q == 0:
                assert pow(h, m // q, n) != 1
        H = subgroup_of_order(n, m)
        assert len(H) == m and h in H


def test_coset_projection_n313():
    c = twin(349, 313)
    for m in (4, 6, 8, 12, 13, 24, 26):
        res = verify_coset_projection(c, m)
        for name, ok in res.items():
            assert ok, f"{name} failed for |H|={m}"


def test_centroid_shift_n313():
    c = twin(349, 313)
    d = 73
    ok, size = verify_centroid_shift(c, d, 79)
    assert ok and size == 79
    # doc's Setup: |F| = 79 on n = 313, recovers d = 73
    # independent direct check with an explicit asymmetric set
    F = list(range(1, 80))  # 1..79, asymmetric mod 313 (no k with 313-k <= 79)
    assert all((313 - k) % 313 not in set(F) for k in F)
    assert centroid_shift(313, d, F) == d


def test_centroid_shift_exhaustive_small():
    """Exhaustive audit of the centroid identity for all F, all d (n = 7, 11).

    This pins the review finding that the log's "asymmetric subset"
    hypothesis (and ``0 not in F``) is a convention, not a requirement: the
    identity holds for every nonempty F.
    """
    for n in (7, 11):
        for bits in range(1, 1 << n):
            F = [k for k in range(n) if (bits >> k) & 1]
            if len(F) % n == 0:  # |F| not invertible mod n (only F = all)
                continue
            for d in range(n):
                assert centroid_shift(n, d, F) == d % n, (n, F, d)


def test_centroid_shift_n967():
    c = twin(907, 967)
    ok, size = verify_centroid_shift(c, 137, 101, rng_seed=7)
    assert ok and size == 101


def test_peak_smooth_order_real_secp():
    # secp256k1 group order
    n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    n_minus_1 = n - 1
    assert n_minus_1 % (2**6 * 3 * 149 * 631) == 0
    s = peak_smooth_order(n_minus_1, 631)
    assert s % (2**6 * 3 * 149 * 631) == 0
    # the coarse log claim: most of n-1 stays in a giant cofactor (>= 200 bits)
    cofactor = n_minus_1 // s
    assert cofactor.bit_length() >= 200


def test_moment_minus1_multiplies_with_dlog():
    # a sliding consistency check: M-1(dG) / M-1(G) == d for several d
    c = twin(43, 31)
    n, phi_table = 31, {(2 * k) % 31: (k + 5) % 31 for k in range(1, 31)}
    phi = lambda k: phi_table[k]  # noqa: E731
    base = moment_minus1(n, phi, 1)
    assert base != 0
    for d in (3, 5, 9, 17):
        assert moment_minus1(n, phi, d) == d * base % n
