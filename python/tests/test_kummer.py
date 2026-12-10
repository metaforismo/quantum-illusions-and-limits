"""Verification suite for the Kummer-quotient rationalization (``qil.kummer``).

Covers the log's claims (A1)-(A4) two ways:

* symbolically, via :mod:`sympy` rational-function simplification, and
* numerically, via exact modular arithmetic on real secp256k1 and the CM
  ``j = 0`` twins ``p = 43, 349, 907, 12409`` (``#E = 31, 313, 967, 12613``).

The suite is fully deterministic: every random sample is drawn from a fixed
seed (``SEED = 20261209``) on a per-curve :class:`random.Random` instance.

One claim in the log is FALSE: the "equivalently" cleared form of (A4) is off
by a factor ``u = x2^3``.  It is documented by a strict-xfail test and by a
passing test that pins the exact discrepancy.  See ``qil/kummer.py``.
"""

from __future__ import annotations

import random

import pytest

from qil import ec, kummer
from qil.ec import curve_order_naive
from qil.fp import inv_mod, is_prime, legendre, mod_sqrt

SEED = 20261209
PER_CURVE = 50

# (name, curve, #E) -- #E is None for the large curve (n is the real group order).
CURVES = [
    ("secp256k1", ec.SECP256K1, ec.SECP256K1.n),
    ("p=43", ec.Curve(43, 7, n=31), 31),
    ("p=349", ec.Curve(349, 7, n=313), 313),
    ("p=907", ec.Curve(907, 7, n=967), 967),
    ("p=12409", ec.Curve(12409, 7, n=12613), 12613),
]


def _random_point(curve, rng):
    """A uniformly-random affine point with nonzero x (deterministic in ``rng``)."""
    p = curve.p
    while True:
        x = rng.randrange(1, p)
        r = curve.rhs(x)
        if legendre(r, p) == 1:
            y = mod_sqrt(r, p)
            if rng.randrange(2):
                y = (p - y) % p
            return ec.Point(x, y)


def _sample(curve, seed=SEED, count=PER_CURVE):
    """Return ``(valid, skipped_same_x, skipped_conic)``.

    ``valid`` is ``count`` triples ``(P1, P2, params)`` with ``x1 != x2`` and
    ``s^2 != t^3``; both degeneracies are counted as they are skipped.
    """
    rng = random.Random(seed)
    valid = []
    skipped_same_x = 0
    skipped_conic = 0
    while len(valid) < count:
        P1 = _random_point(curve, rng)
        P2 = _random_point(curve, rng)
        if P1.x % curve.p == P2.x % curve.p:
            skipped_same_x += 1
            continue
        kp = kummer.kummer_params(curve, P1, P2)
        if (kp.s * kp.s - pow(kp.t, 3, kp.p)) % kp.p == 0:
            skipped_conic += 1
            continue
        valid.append((P1, P2, kp))
    return valid, skipped_same_x, skipped_conic


@pytest.fixture(scope="module")
def samples():
    return [(name, curve, n, *_sample(curve)) for name, curve, n in CURVES]


# --------------------------------------------------------------------------- #
#  Symbolic proofs                                                            #
# --------------------------------------------------------------------------- #
def test_A1_symbolic_conic():
    residual = kummer.sympy_A1_residual()
    assert residual == 0, f"(A1) conic is not an identity; residual = {residual}"


def test_A2_symbolic_parametrization():
    r1, r2 = kummer.sympy_A2_residuals()
    assert r1 == 0, f"(A2) w' != s u' + b; residual = {r1}"
    assert r2 == 0, f"(A2) (w')^2 != conic; residual = {r2}"


def test_A3_symbolic_numerator_factorization():
    residual = kummer.sympy_A3_residual()
    assert residual == 0, f"(A3) factorization failed; residual = {residual}"


def test_C_symbolic_signed_numerator():
    residual = kummer.sympy_numerator_signed_residual()
    assert residual == 0, f"(C) N != (t^2 + t - 2s) u; residual = {residual}"


def test_A4_symbolic_chord_identity():
    residual = kummer.sympy_A4_residual()
    assert residual == 0, (
        "(A4) xsum != x2 (t^2 + t - 2s)/(1 - t)^2 as a rational identity; "
        f"residual = {residual}"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "(A4) 'equivalently' cleared form is off by a factor u = x2^3; the "
        "corrected identity multiplies the LHS by u. See qil/kummer.py docstring."
    ),
)
def test_A4_cleared_claim_is_garbled_symbolic():
    residual = kummer.sympy_A4_cleared_claim_residual()
    assert residual == 0, f"(A4) claimed cleared identity is FALSE; residual = {residual}"


def test_A4_cleared_discrepancy_is_exactly_factor_u():
    residual = kummer.sympy_A4_cleared_discrepancy()
    assert residual == 0, (
        "(A4) discrepancy is not exactly x2 (t^2 + t - 2s)(s^2 - t^3)(1 - u); "
        f"residual = {residual}"
    )


# --------------------------------------------------------------------------- #
#  Numeric verification on real curves                                        #
# --------------------------------------------------------------------------- #
def test_A1_conic_numeric(samples):
    for name, _curve, _n, valid, _sk, _sc in samples:
        for P1, P2, kp in valid:
            res = kummer.conic_residual(kp)
            assert res == 0, f"{name}: (A1) residual {res} for P1={P1} P2={P2}"


def test_A2_parametrization_numeric(samples):
    for name, _curve, _n, valid, _sk, _sc in samples:
        for P1, P2, kp in valid:
            r1, r2 = kummer.parametrization_residual(kp)
            assert r1 == 0, f"{name}: (A2) w' != s u' + b (residual {r1})"
            assert r2 == 0, f"{name}: (A2) (w')^2 != conic (residual {r2})"


def test_A3_numerator_factorization_numeric(samples):
    for name, _curve, _n, valid, _sk, _sc in samples:
        for P1, P2, kp in valid:
            res = kummer.numerator_factorization_residual(kp)
            assert res == 0, f"{name}: (A3) residual {res} for P1={P1} P2={P2}"


def test_C_signed_numerator_numeric(samples):
    for name, _curve, _n, valid, _sk, _sc in samples:
        for P1, P2, kp in valid:
            res = kummer.numerator_signed_residual(kp)
            assert res == 0, (
                f"{name}: (C) N != (t^2 + t - 2s) u (residual {res})"
            )
            # The literal "N/u = t^2 + t - 2s" form (u is invertible, x2 != 0).
            signed = (
                kummer.shor_numerator(kp) * inv_mod(kp.u, kp.p) % kp.p
            )
            expected = (kp.t * kp.t + kp.t - 2 * kp.s) % kp.p
            assert signed == expected, (
                f"{name}: (C) N/u = {signed} != t^2 + t - 2s = {expected}"
            )


def test_A4_chord_identity_numeric(samples):
    for name, curve, _n, valid, _sk, _sc in samples:
        for P1, P2, kp in valid:
            res = kummer.chord_x_residual(curve, P1, P2, kp)
            assert res == 0, (
                f"{name}: (A4) chord x != Kummer x (residual {res}) "
                f"for P1={P1} P2={P2}"
            )


def test_A4_cleared_claim_is_garbled_numeric(samples):
    had_nonzero = False
    for name, curve, _n, valid, _sk, _sc in samples:
        for P1, P2, kp in valid:
            xsum = kummer.chord_x_sum(curve, P1, P2)
            claimed = kummer.cleared_claim_residual(kp, xsum)
            predicted = kummer.cleared_claim_discrepancy(kp)
            # The literal claim would require claimed == 0; it never is, and the
            # discrepancy matches the predicted factor-of-u statement exactly.
            assert claimed == predicted, (
                f"{name}: claimed cleared residual {claimed} != predicted "
                f"{predicted} for P1={P1} P2={P2}"
            )
            assert kummer.cleared_corrected_residual(kp, xsum) == 0, (
                f"{name}: corrected cleared identity should hold for P1={P1} P2={P2}"
            )
            if claimed != 0:
                had_nonzero = True
    assert had_nonzero, (
        "(A4): expected the claimed cleared identity to fail on at least one "
        "sample; if it never does, the residual code is suspect"
    )


# --------------------------------------------------------------------------- #
#  Sampling / degeneracy / twins                                             #
# --------------------------------------------------------------------------- #
def test_sampling_is_deterministic():
    for name, curve, _n in CURVES:
        first = _sample(curve)
        second = _sample(curve)
        assert first == second, f"{name}: sampling is not deterministic"


def test_degenerate_samples_are_skipped_and_counted(samples):
    for name, curve, _n, valid, skipped_same_x, skipped_conic in samples:
        assert len(valid) == PER_CURVE, (
            f"{name}: expected {PER_CURVE} valid samples, got {len(valid)}"
        )
        assert skipped_same_x >= 0 and skipped_conic >= 0
        for P1, P2, kp in valid:
            assert (P1.x - P2.x) % curve.p != 0, f"{name}: accepted x1 == x2"
            assert (kp.s * kp.s - pow(kp.t, 3, kp.p)) % kp.p != 0, (
                f"{name}: accepted s^2 == t^3"
            )
            assert kp.x1 != 0 and kp.x2 != 0 and kp.u != 0


def test_near_degenerate_same_x_opposite_y_is_the_infinity_point():
    """Boundary behaviour: ``x1 == x2`` with ``y1 = -y2`` gives ``P1 + P2 = O``.

    The chord law (and hence the map) is undefined there: ``t = 1`` makes the
    Kummer denominator ``(1 - t)^2`` vanish, and ``chord_x_sum`` divides by
    ``x1 - x2 = 0``.  Documented explicitly rather than silently skipped.
    """
    for name, curve, _n in CURVES:
        rng = random.Random(SEED)
        P = _random_point(curve, rng)
        Q = curve.neg(P)
        assert P.x == Q.x and (P.y + Q.y) % curve.p == 0
        assert curve.add(P, Q) is None, f"{name}: P + (-P) should be the identity"
        with pytest.raises(ZeroDivisionError):
            kummer.chord_x_sum(curve, P, Q)
        with pytest.raises(ValueError):
            kummer.kummer_params(curve, P, Q)  # x1 == x2 is rejected
        # Encode t = 1 by hand to expose the vanishing (1 - t)^2 denominator.
        kp = kummer.KummerParams(
            p=curve.p, b=curve.b, x1=P.x, x2=P.x, t=1,
            u=pow(P.x, 3, curve.p),
            w=P.y * Q.y % curve.p,
            s=(P.y * Q.y - curve.b) * pow(pow(P.x, 3, curve.p), -1, curve.p) % curve.p,
        )
        assert kp.t == 1
        with pytest.raises(ZeroDivisionError):
            kummer.xsum_from_kummer(kp)


def test_kummer_params_rejects_degenerate_inputs():
    curve = CURVES[1][1]  # p = 43
    rng = random.Random(SEED)
    P = _random_point(curve, rng)
    Q = curve.neg(P)
    with pytest.raises(ValueError):
        kummer.kummer_params(curve, P, Q)  # x1 == x2
    with pytest.raises(ValueError):
        kummer.kummer_params(curve, P, ec.Point(0, 0))  # x2 == 0
    with pytest.raises(ValueError):
        kummer.kummer_params(curve, ec.Point(0, 0), P)  # x1 == 0


def test_twins_orders_match_the_log():
    expected = {43: 31, 349: 313, 907: 967, 12409: 12613}
    for p, n in expected.items():
        assert is_prime(p) and is_prime(n)
        assert curve_order_naive(p, 7) == n, (
            f"#E(F_{p}) is not {n}"
        )
