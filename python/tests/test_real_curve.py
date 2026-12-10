"""Tests on real secp256k1 (Wave 18 coset law; Waves 19-20 amicable/Omega512).

The coset test is the slowest in the suite (~6 s total: ~300 scalar
multiplications in pure Python).
"""

import pytest

from qil.real_curve import (
    cheon_profile,
    coset_law_real,
    omega512_crt_check,
    omega512_data,
)


def test_coset_law_on_real_secp256k1():
    res = coset_law_real(m=149)
    assert res["ratio_equals_d_in_H"], "coset law failed on real curve for d in H"
    assert res["ratio_differs_for_generic"], (
        "generic key unexpectedly recovered: the caveat is wrong"
    )


def test_omega512_algebra():
    from qil.ec import SECP256K1

    beta, lam, omega, pn = omega512_data()
    p, n = SECP256K1.p, SECP256K1.n
    assert pn == p * n
    assert (beta * beta + beta + 1) % p == 0
    assert (lam * lam + lam + 1) % n == 0
    assert (omega * omega + omega + 1) % (p * n) == 0


def test_omega512_crt_geometry():
    res = omega512_crt_check(samples=5)
    for name, ok in res.items():
        assert ok, f"Omega512 check failed: {name}"


def test_cheon_profile_matches_log():
    prof = cheon_profile()
    assert abs(prof["bits_via_n_minus_1"] - 115.95) < 0.02
    assert abs(prof["bits_via_n_plus_1"] - 114.72) < 0.02
    assert prof["r_minus"] == float(2**6 * 3 * 149 * 631)
    assert prof["r_plus"] == float(2 * 13 * 83 * 45751)
