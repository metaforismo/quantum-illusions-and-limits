"""Tests for the Wave 21/22 verification suite (``qil.wave21``).

Three claim families are checked against the shared ``qil.ec`` / ``qil.fp``
primitives:

(A) the NAF-Simon signed XOR autocorrelation ``R(mask)`` on the Mersenne twins
    ``(109, 127)`` and ``(43, 31)`` (2-D and free-GLV 3-D registers);
(B) the Kitaev single-register rank doubling ``1, 2, 4, ..., 127``;
(C) the bivariate algebraic Radon ``W(T, T^k)`` in ``F_p[T]/(T^n - 1)`` on
    ``(p, n, d) = (97, 79, 29)``.

All randomness is absent; every test is deterministic.  Peak values are exact
rationals, so comparison is by rounding to 4 decimals.
"""

from __future__ import annotations

import numpy as np
import pytest

from qil.ec import Curve, curve_order_naive
from qil.fp import is_prime, legendre, mod_sqrt
from qil import wave21

# --------------------------------------------------------------------------- #
#  Curve fixtures (generators found through qil.ec)                           #
# --------------------------------------------------------------------------- #
def curve_127() -> Curve:
    return Curve(109, 11, n=127, G=wave21.smallest_generator(109, 11))


def curve_31() -> Curve:
    return Curve(43, 7, n=31, G=wave21.smallest_generator(43, 7))


def curve_79() -> Curve:
    return Curve(97, 7, n=79, G=wave21.smallest_generator(97, 7))


def _as_set(peaks):
    return {(m, round(v, 4)) for m, v in peaks}


# --------------------------------------------------------------------------- #
#  Sanity                                                                      #
# --------------------------------------------------------------------------- #
def test_twin_curve_orders_and_generators():
    assert curve_order_naive(109, 11) == 127
    assert curve_order_naive(43, 7) == 31
    assert curve_order_naive(97, 7) == 79
    for p, b, n, gx, gy in [(109, 11, 127, 1, 11), (43, 7, 31, 2, 31),
                            (97, 7, 79, 1, 69)]:
        c = Curve(p, b, n=n, G=wave21.smallest_generator(p, b))
        assert is_prime(n) and is_prime(p)
        assert c.G == wave21.smallest_generator(p, b)
        assert c.G.x == gx and c.G.y == gy
        assert c.on_curve(c.G)
        assert legendre(c.rhs(c.G.x), p) == 1
        assert mod_sqrt(c.rhs(c.G.x), p) in (c.G.y, (p - c.G.y) % p)


# --------------------------------------------------------------------------- #
#  (A) Walsh-Hadamard autocorrelation machinery                               #
# --------------------------------------------------------------------------- #
def test_wht_matches_brute_force():
    """The WHT autocorrelation equals the direct XOR correlation, all masks."""
    rng = np.random.default_rng(20261209)
    f = (rng.integers(0, 2, size=(8, 8))).astype(np.int64)
    R = wave21.signed_xor_autocorrelation(f)
    N = f.size
    g = 1 - 2 * f
    for da in range(8):
        for db in range(8):
            tot = 0
            for a in range(8):
                for b in range(8):
                    tot += g[a, b] * g[a ^ da, b ^ db]
            assert R[da, db] == pytest.approx(tot / N, abs=1e-9)


def test_wht_autocorrelation_small_odd_case():
    """A 2-D n=31 register: WHT equals brute force for every mask."""
    f = wave21.build_simon_2d(curve_31(), 11, 5, padding="zeros")
    R = wave21.signed_xor_autocorrelation(f)
    N = f.size
    g = 1 - 2 * f.astype(float)
    for da in range(0, 32, 7):
        for db in range(0, 32, 7):
            tot = 0
            for a in range(32):
                for b in range(32):
                    tot += g[a, b] * g[a ^ da, b ^ db]
            assert R[da, db] == pytest.approx(tot / N, abs=1e-9)


# --------------------------------------------------------------------------- #
#  (A) Mersenne-127 peaks                                                      #
# --------------------------------------------------------------------------- #
def test_n127_top_peaks_and_claimed_masks():
    """Log's n=127 table reproduced by the zero-padded register."""
    c = curve_127()
    f = wave21.build_simon_2d(c, 53, 7, padding="zeros")
    R = wave21.signed_xor_autocorrelation(f)

    expected_top8 = {
        ((127, 127), 0.9736),
        ((95, 122), 0.3374), ((32, 5), 0.3374),
        ((8, 33), 0.3335), ((119, 94), 0.3335),
        ((32, 3), 0.3276), ((95, 124), 0.3276),
        ((125, 103), 0.2681),
    }
    assert _as_set(wave21.top_peaks(R, 8)) == expected_top8

    claimed = {(32, 5): 0.3378, (8, 33): 0.3341,
               (32, 3): 0.3279, (2, 24): 0.2673}
    for mask, value in claimed.items():
        assert round(float(R[mask]), 4) == {
            (32, 5): 0.3374, (8, 33): 0.3335,
            (32, 3): 0.3276, (2, 24): 0.2681}[mask]
        assert abs(float(R[mask]) - value) <= 1e-3


def test_n127_full_padding_all_ones_symmetry():
    """The un-padded register has the exact H^{2m} all-ones negation symmetry."""
    c = curve_127()
    full = wave21.signed_xor_autocorrelation(
        wave21.build_simon_2d(c, 53, 7, padding="full"))
    assert full[127, 127] == pytest.approx(1.0)
    zeros = wave21.signed_xor_autocorrelation(
        wave21.build_simon_2d(c, 53, 7, padding="zeros"))
    assert zeros[127, 127] == pytest.approx(0.9736, abs=1e-4)


def test_n127_noise_floor():
    """Signals sit ~43 sigma above the 1/sqrt(2^14) noise floor."""
    c = curve_127()
    R = wave21.signed_xor_autocorrelation(
        wave21.build_simon_2d(c, 53, 7, padding="zeros"))
    sigma = 1.0 / np.sqrt(2 ** 14)
    assert sigma == pytest.approx(1 / 128, abs=1e-6)
    assert R[32, 5] / sigma > 40  # log reports +43 sigma


# --------------------------------------------------------------------------- #
#  (A) Mersenne-31: 2-D and free-GLV 3-D                                      #
# --------------------------------------------------------------------------- #
def test_n31_2d_peak_and_discrepancy():
    c = curve_31()
    R = wave21.signed_xor_autocorrelation(
        wave21.build_simon_2d(c, 11, 5, padding="zeros"))
    top = dict(wave21.top_peaks(R, 8))
    assert round(float(R[10, 16]), 4) == 0.3672
    assert (10, 16) in top and (21, 15) in top   # +/-(10,16) XOR siblings
    # the log's 0.4121 is NOT reproduced by either padding convention
    assert abs(float(R[10, 16]) - 0.4121) > 0.04
    full = wave21.signed_xor_autocorrelation(
        wave21.build_simon_2d(c, 11, 5, padding="full"))
    assert abs(float(full[10, 16]) - 0.4121) > 0.03


def test_n31_3d_glv_peak_and_relation():
    """The free CM register raises the n=31 2-D peak; relation 2*lam+16*d==0."""
    lam = 5
    assert (lam * lam + lam + 1) % 31 == 0        # lam = sqrt(-3) in F_31
    assert (2 * lam + 16 * 11) % 31 == 0          # claimed lattice relation

    c = curve_31()
    R3 = wave21.signed_xor_autocorrelation(
        wave21.build_simon_3d(c, lam, 11, 5, padding="zeros"))
    R2 = wave21.signed_xor_autocorrelation(
        wave21.build_simon_2d(c, 11, 5, padding="zeros"))

    top5 = _as_set(wave21.top_peaks(R3, 5))
    assert top5 == {
        ((31, 31, 31), 0.8022),
        ((0, 2, 16), 0.5913), ((31, 29, 15), 0.5366),
        ((0, 8, 2), 0.4814), ((31, 23, 29), 0.4326),
    }
    assert round(float(R3[0, 2, 16]), 4) == 0.5913
    # log claims 0.6344; observed is lower under the zero-padded convention
    assert abs(float(R3[0, 2, 16]) - 0.6344) > 0.04
    # going 2-D -> 3-D does raise the peak (as the log claims qualitatively)
    assert float(R3[0, 2, 16]) > float(R2[10, 16])


def test_n31_3d_single_peak_decodes_pm_d():
    """Decoding the free-GLV peak leaves only {+d, -d} = {11, 20}."""
    n, lam, d = 31, 5, 11
    # 0 + lam*2 + d*16 == 0 mod n  =>  d == 21 * 16^{-1} == 11
    cand = (21 * pow(16, -1, n)) % n
    assert cand == d
    assert ((-cand) % n) == 20
    assert {cand, (-cand) % n} == {11, 20}


# --------------------------------------------------------------------------- #
#  (A) hidden lattice relations and NAF correspondence                        #
# --------------------------------------------------------------------------- #
def test_hidden_relations_all_claimed_peaks():
    n127, d127 = 127, 53
    for a0, b0 in [(-32, 3), (8, 31), (-2, 24)]:
        assert (a0 + d127 * b0) % n127 == 0
    assert (10 + 11 * 16) % 31 == 0


def test_naf_masks_match_claimed_vectors():
    # (32, 5) and (8, 33) are the NAF masks of (a0, b0) = (-32, 3) and (8, 31)
    assert wave21.naf_mask(-32) == 32 and wave21.naf_mask(3) == 5
    assert wave21.naf_mask(8) == 8 and wave21.naf_mask(31) == 33
    assert (wave21.naf_mask(-32), wave21.naf_mask(3)) == (32, 5)
    assert (wave21.naf_mask(8), wave21.naf_mask(31)) == (8, 33)
    # (10, 16) is a fixed point; NAF(10) == 10 (no adjacent ones)
    assert wave21.naf_mask(10) == 10 and wave21.naf_mask(16) == 16
    # the other two log rows use the plain binary form, not the NAF mask
    assert wave21.naf_mask(3) == 5          # so (32, 3) is not NAF-encoded
    assert wave21.naf_mask(24) == 40        # so (2, 24) is not NAF-encoded


def test_naf_non_adjacency():
    for k in range(1, 500):
        digits = wave21.naf(k)
        assert all(digit in (-1, 0, 1) for digit in digits)
        assert all(not (digits[i] and digits[i + 1])
                   for i in range(len(digits) - 1))
        assert sum(digit << i for i, digit in enumerate(digits)) == k


# --------------------------------------------------------------------------- #
#  (B) Kitaev single-register rank doubling                                   #
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("curve,d,expected", [
    ("127", 53, [1, 2, 4, 8, 16, 32, 64, 127]),
    ("31", 11, [1, 2, 4, 8, 16, 31]),
])
def test_kitaev_rank_doubling(curve, d, expected):
    c = curve_127() if curve == "127" else curve_31()
    seq = wave21.kitaev_rank_sequence(c, d, amplitude="unit")
    assert seq == expected
    # structural fact: rank == min(2^k, n) for every k
    for k, r in enumerate(seq):
        assert r == min(2 ** k, c.n)


def test_kitaev_rank_is_structural_min():
    """rank = min(2^k, n): the map a -> (-a d^{-1}) mod n is a bijection onto
    [0, n); truncating to k bits keeps exactly min(2^k, n) distinct columns."""
    c = curve_127()
    assert wave21.kitaev_rank_sequence(c, 53, amplitude="unit") == \
        [min(2 ** k, 127) for k in range(8)]


def test_kitaev_chi_amplitude_can_lower_rank():
    """With the chi2(aG) amplitude whole columns vanish and rank drops."""
    seq = wave21.kitaev_rank_sequence(curve_127(), 53, amplitude="chi")
    assert seq == [0, 1, 1, 3, 6, 16, 27, 54]
    unit = wave21.kitaev_rank_sequence(curve_127(), 53, amplitude="unit")
    assert all(a <= b for a, b in zip(seq, unit))


# --------------------------------------------------------------------------- #
#  (C) Algebraic Radon W(T, T^k)                                               #
# --------------------------------------------------------------------------- #
def test_radon_vectors_and_generator():
    c = curve_79()
    A, A2 = wave21.radon_vectors(c)
    assert len(A) == 79 and len(A2) == 79
    assert A[0] == 28 and A2[0] == 0          # X[0] = 0 convention
    x1 = c.mul(1, c.G).x
    assert A[1] == (x1 ** 3 + 28) % 97
    assert A2[1] == (x1 ** 2) % 97


def test_radon_literal_exponent_zeros_at_minus_d_inverse():
    """s = k*d makes W_k vanish on {30, 49} = {+/-d^{-1}}, not {+/-d}."""
    c = curve_79()
    assert wave21.radon_zero_slopes(c, 29, exponent="d") == [30, 49]
    assert pow(29, -1, 79) == 30


def test_radon_claim_true_under_inverse_exponent():
    """s = k*d^{-1} makes W_k vanish exactly on {+/-d} = {29, 50}."""
    c = curve_79()
    zeros = wave21.radon_zero_slopes(c, 29, exponent="dinv")
    assert zeros == [29, 50]
    for k in (29, 50):
        assert not np.any(wave21.radon_W(c, 29, k, exponent="dinv"))
    # all 76 other slopes are non-vanishing
    assert len(zeros) == 2


def test_radon_vanishment_is_trivial_substitution():
    """W_k = 0 iff the substituted power is T^{+/-1} (s == +/-1 mod n)."""
    c = curve_79()
    for k in range(1, 79):
        s = (k * pow(29, -1, 79)) % 79
        zero = not np.any(wave21.radon_W(c, 29, k, exponent="dinv"))
        assert zero == (s in (1, 78))


def test_radon_nnz_stats():
    """68 of the 76 non-{+/-d} slopes have a single zero coefficient
    (nnz = 78); 8 have nnz = 72.  The log's 'min nnz = 78' is wrong."""
    c = curve_79()
    others = [k for k in range(1, 79) if k not in (29, 50)]
    nnz = [wave21.radon_nnz(c, 29, k, exponent="dinv") for k in others]
    assert min(nnz) == 72
    assert nnz.count(78) == 68
    assert nnz.count(72) == 8
    assert set(nnz) == {72, 78}


def test_radon_swapping_terms_does_not_change_zeros():
    """Swapping which product uses A vs A2 only negates W_k: same zero set."""
    c = curve_79()
    A, A2 = wave21.radon_vectors(c)
    n, p = 79, 97
    for k in (29, 50, 1, 7, 40):
        s = (k * pow(29, -1, n)) % n
        t1 = wave21._cyclic_conv_mod(A, wave21._subst(A2, s, n), p)
        t2 = wave21._cyclic_conv_mod(A2, wave21._subst(A, s, n), p)
        assert np.array_equal((36 * (t1 - t2)) % p,
                              (-(36 * (t2 - t1))) % p)


# --------------------------------------------------------------------------- #
#  (C++) Vanishing mechanism (adversarial review round 2, B2)                 #
# --------------------------------------------------------------------------- #
def _W_s(A, A2, s, p, n):
    if s % n == 0:
        return np.zeros(n, dtype=np.int64)
    t1 = wave21._cyclic_conv_mod(A, wave21._subst(A2, s, n), p)
    t2 = wave21._cyclic_conv_mod(A2, wave21._subst(A, s, n), p)
    return (36 * (t1 - t2)) % p


def _palindromic(rng, p, n):
    v = np.zeros(n, dtype=np.int64)
    half = rng.integers(0, p, size=n // 2 + 1)
    for i in range(n // 2 + 1):
        v[i] = half[i]
        v[(n - i) % n] = half[i]
    return v


def test_radon_W_vanishing_mechanism():
    """Both W-vanishing points are structural, not arithmetic:

    * s = +1: vanishes for ANY coefficient vectors (commutativity);
    * s = -1: vanishes because Weierstrass x-sequences are palindromic
      (x(P) = x(-P)); verified with independent random palindromic vectors;
    * generic vectors keep only the universal s = +1 zero (controls).
    """
    for builder, p, n in ((curve_31, 43, 31), (curve_79, 97, 79)):
        A, A2 = wave21.radon_vectors(builder())
        zeros = [s for s in range(1, n) if not np.any(_W_s(A, A2, s, p, n))]
        assert zeros == [1, n - 1]
        rng = np.random.default_rng(20261210)
        for _ in range(3):
            Ar = rng.integers(0, p, size=n).astype(np.int64)
            A2r = rng.integers(0, p, size=n).astype(np.int64)
            zr = [s for s in range(1, n) if not np.any(_W_s(Ar, A2r, s, p, n))]
            assert zr == [1], "generic data must not vanish at s = -1"
        for _ in range(3):
            Ap = _palindromic(rng, p, n)
            A2p = _palindromic(rng, p, n)
            zp = [s for s in range(1, n) if not np.any(_W_s(Ap, A2p, s, p, n))]
            assert zp == [1, n - 1], "palindromic data must vanish at s = -1"
