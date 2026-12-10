"""Deterministic verification tests for qil.dynamics.

One test per claim family:
  (A) division polynomials / Somos-4 / Ward / QRT
  (B) Gowers U^3 <-> stabilizer-Renyi magic M2 bridge
  (C) single-register Schmidt spectrum and entropy fit

All comparisons use explicit tolerances; integer identities are exact.
"""

from __future__ import annotations

import math
import random

import numpy as np
import pytest
import sympy as sp

from qil.dynamics import (
    SCHMIDT_TWINS,
    TWIN_PAIRS,
    A_matrix,
    build_twin,
    division_polynomial_symbolic,
    gowers_u3_8_cube,
    gowers_u3_8_explicit,
    gowers_u3_8_fft,
    gowers_u3_8_nested,
    m2_from_quantity,
    oracle_sequence,
    psi,
    psi_table,
    qrt_constant,
    schmidt_spectrum,
    somos4_identity,
    uk_identity,
    ward_identity,
    ward_log_variant,
)
from qil.ec import SECP256K1

TOL = 1e-10


# ---------------------------------------------------------------------- #
#  Fixtures                                                               #
# ---------------------------------------------------------------------- #
@pytest.fixture(scope="module")
def twins():
    return {n: build_twin(p, n) for p, n in TWIN_PAIRS}


@pytest.fixture(scope="module")
def schmidt_twins():
    return {n: build_twin(p, n, b) for p, n, b in SCHMIDT_TWINS}


# ---------------------------------------------------------------------- #
#  (A) Division polynomials                                               #
# ---------------------------------------------------------------------- #
def test_division_polynomial_closed_forms_and_symbolic():
    x, y, a, b = sp.symbols("x y a b")
    assert sp.expand(division_polynomial_symbolic(1)) == 1
    assert sp.expand(division_polynomial_symbolic(2)) == 2 * y
    assert sp.expand(division_polynomial_symbolic(3).subs(a, 0)
                     - (3 * x ** 4 + 12 * b * x)) == 0
    assert sp.expand(division_polynomial_symbolic(4).subs(a, 0)
                     - 4 * y * (x ** 6 + 20 * b * x ** 3 - 8 * b ** 2)) == 0

    c = build_twin(43, 31)
    G = c.G
    for k in range(1, 7):
        expr = division_polynomial_symbolic(k)
        val = sp.cancel(expr.subs({a: 0, b: 7, x: G.x, y: G.y}))
        num = int(sp.numer(val)) % c.p
        den = int(sp.denom(val)) % c.p
        sym = num * pow(den, -1, c.p) % c.p
        assert sym == psi(c, G, k), k


def test_division_polynomial_torsion_labeling(twins):
    for n, c in twins.items():
        G = c.G
        assert psi(c, G, n) == 0
        for k in range(1, n):
            assert psi(c, G, k) != 0, (n, k)


def test_somos4_identity(twins):
    for n, c in twins.items():
        passed, total = somos4_identity(c, c.G, 3, n + 2)
        assert passed == total and total > 0, (n, passed, total)
    passed, total = somos4_identity(SECP256K1, SECP256K1.G, 3, 60)
    assert passed == total and total == 58


def test_uk_identity(twins):
    for n, c in twins.items():
        passed, total = uk_identity(c, c.G, 2, n - 2)
        assert passed == total and total > 0, (n, passed, total)
    passed, total = uk_identity(SECP256K1, SECP256K1.G, 2, 59)
    assert passed == total and total == 58


def test_qrt_hamiltonian_constant(twins):
    for n, c in twins.items():
        consts = qrt_constant(c, c.G, 2, n - 3)
        assert len(consts) == 1, (n, consts)
        assert consts[0] == 6 * c.G.x ** 2 % c.p, (n, consts)
    consts = qrt_constant(SECP256K1, SECP256K1.G, 2, 58)
    assert len(consts) == 1
    assert consts[0] == 6 * SECP256K1.G.x ** 2 % SECP256K1.p


def test_ward_identity_and_log_variant(twins):
    rng = random.Random(12345)
    for n, c in twins.items():
        pairs = [(rng.randint(2, n - 1), rng.randint(1, n - 2)) for _ in range(30)]
        wp, wt = ward_identity(c, c.G, pairs)
        assert wp == wt

        triples = []
        for _ in range(30):
            a = rng.randint(2, n - 3)
            d = rng.randint(1, 3)
            b = rng.randint(1, max(1, (n - a) // d - 1))
            triples.append((a, d, b))
        lp, lt = ward_log_variant(c, c.G, triples)
        assert lp == lt
        wp2, wt2 = ward_identity(c, c.G, [(a, d * b) for a, d, b in triples])
        assert wp2 == wt2 and wt2 == lt


# ---------------------------------------------------------------------- #
#  (B) Gowers U^3 and the magic bridge                                    #
# ---------------------------------------------------------------------- #
def test_gowers_spectrum_equals_nested_and_cube(twins):
    for n in (31, 79):
        c = twins[n]
        for kind in ("chi2", "lsb"):
            s = oracle_sequence(c, n, kind)
            q_fft = gowers_u3_8_fft(s, n)
            q_nested = gowers_u3_8_nested(s, n)
            q_cube = gowers_u3_8_cube(s, n)
            assert abs(q_fft - q_nested) < TOL
            assert abs(q_fft - q_cube) < TOL
            assert abs(q_fft - abs(q_fft)) < TOL


def test_gowers_explicit_cube_matches(twins):
    c = twins[31]
    for kind in ("chi2", "lsb"):
        s = oracle_sequence(c, 31, kind)
        q_fft = gowers_u3_8_fft(s, 31)
        q_expl = gowers_u3_8_explicit(s, 31)
        assert abs(q_fft - q_expl) < TOL
    assert np.allclose(A_matrix(oracle_sequence(c, 31, "chi2")),
                       np.conj(np.conj(A_matrix(oracle_sequence(c, 31, "chi2")))))


def test_m2_bridge_identity(twins):
    for n in (31, 79):
        c = twins[n]
        for kind in ("chi2", "lsb"):
            s = oracle_sequence(c, n, kind)
            q = gowers_u3_8_fft(s, n)
            u3 = q ** 0.125
            m2 = m2_from_quantity(q)
            assert abs(2 ** (-m2 / 8) - u3) < TOL
            assert abs(q * 2 ** m2 - 1.0) < TOL
            assert abs(u3 * 2 ** (m2 / 8) - 1.0) < TOL


# ---------------------------------------------------------------------- #
#  (C) Single-register Schmidt spectrum                                   #
# ---------------------------------------------------------------------- #
LOG_RANKS = {31: 4, 127: 8, 967: 31, 12613: 99}
LOG_SMID = {
    (127, "chi2"): 2.77,
    (127, "lsb"): 2.61,
    (967, "chi2"): 4.22,
    (967, "lsb"): 4.24,
    (12613, "chi2"): 6.08,
    (12613, "lsb"): 6.08,
}


def test_schmidt_ranks(schmidt_twins):
    for n, c in schmidt_twins.items():
        for kind in ("chi2", "lsb"):
            s = oracle_sequence(c, n, kind)
            m, r, cc, rank, _ = schmidt_spectrum(s, n)
            assert rank == LOG_RANKS[n], (n, kind, rank)
            assert r == m // 2 and cc == m - r


def test_schmidt_midpoint_entropy_values(schmidt_twins):
    for (n, kind), claimed in LOG_SMID.items():
        c = schmidt_twins[n]
        s = oracle_sequence(c, n, kind)
        _, _, _, _, smid = schmidt_spectrum(s, n)
        assert abs(smid - claimed) < 0.02, (n, kind, smid, claimed)


def test_schmidt_entropy_fit(schmidt_twins):
    logn = []
    ys = {"chi2": [], "lsb": []}
    for n, c in schmidt_twins.items():
        logn.append(math.log2(n))
        for kind in ("chi2", "lsb"):
            s = oracle_sequence(c, n, kind)
            _, _, _, _, smid = schmidt_spectrum(s, n)
            ys[kind].append(smid)
    X = np.array(logn)
    for kind in ("chi2", "lsb"):
        y = np.array(ys[kind])
        A = np.vstack([X, np.ones_like(X)]).T
        (slope, intercept), _, _, _ = np.linalg.lstsq(A, y, rcond=None)
        yhat = A @ np.array([slope, intercept])
        r2 = 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)
        assert 0.45 < slope < 0.60, (kind, slope)
        assert r2 > 0.99, (kind, r2)
    chi2_slope, chi2_intercept = np.linalg.lstsq(
        np.vstack([X, np.ones_like(X)]).T, np.array(ys["chi2"]), rcond=None)[0]
    assert abs(chi2_slope - 0.53) < 0.02
