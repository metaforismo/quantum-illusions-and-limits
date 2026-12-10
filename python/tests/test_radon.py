"""Tests for the 1-bit Radon sieve audit (``qil.radon``).

Two claim families are checked:

(A) sieve/certificate soundness and the reported recovery-rate pattern;
(B) the Minkowski-box energy identity and the "injectivity elbow".

All randomness is seeded; every test is deterministic.  Float comparisons use
the relative tolerance ``TOL_REL`` named below.
"""

from __future__ import annotations

import math

import numpy as np
import pytest

from qil.ec import Curve, Point
from qil import radon

# --------------------------------------------------------------------------- #
#  Named constants                                                            #
# --------------------------------------------------------------------------- #
TOL_REL = 1e-6  # relative tolerance for FFT/energy equalities

# twin curves: (p, generator, n)
_TWINS = {
    31: (43, Point(2, 31)),
    79: (97, Point(1, 69)),
    313: (349, Point(2, 240)),
    967: (907, Point(2, 742)),
}
_SECRET = {31: 11, 79: 29, 313: 73, 967: 137}


def curve_for(n: int) -> Curve:
    p, G = _TWINS[n]
    return Curve(p, 7, n=n, G=G)


def rel_close(a: float, b: float, tol: float = TOL_REL) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(b))


# --------------------------------------------------------------------------- #
#  Sanity: the twin curves                                                 *
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("n", [31, 79, 313, 967])
def test_twin_curve_parameters(n):
    from qil.fp import is_prime

    c = curve_for(n)
    p, G = _TWINS[n]
    assert c.n == n and c.p == p
    assert is_prime(n) and is_prime(p)
    assert c.on_curve(G)
    assert c.mul(n, G) is None  # G has exact order n


# --------------------------------------------------------------------------- #
#  Claim A: oracle structure and certificate soundness                       #
# --------------------------------------------------------------------------- #
def test_oracle_is_lsb_and_constant_on_secret_line():
    c = curve_for(313)
    d = _SECRET[313]
    t = radon.bit_table(c)
    s = radon.make_oracle(c, d)
    rng = np.random.default_rng(0)
    for _ in range(50):
        a = int(rng.integers(0, c.n))
        b = int(rng.integers(0, c.n))
        k = (a + d * b) % c.n
        assert s(a, b) == int(t[k])
        assert s(a, b) in (0, 1)


def test_sieve_never_excludes_true_key_and_contains_it():
    """A: every discordant-pair slope != d, and d in survivors at every M."""
    cases = {
        31: [5, 10, 15, 20, 25, 30],
        313: [25, 59, 89, 102, 119],
        967: [49, 114, 171, 196, 228],
    }
    for n, ms in cases.items():
        c = curve_for(n)
        d = _SECRET[n]
        s = radon.make_oracle(c, d)
        for m in ms:
            rng = np.random.default_rng(1000 + m)
            queries = radon._draw_queries(n, m, rng)
            bits = [s(a, b) for a, b in queries]
            # every discordant pair certifies a slope different from d
            discordant = 0
            for i in range(m):
                for j in range(i + 1, m):
                    ai, bi = queries[i]
                    aj, bj = queries[j]
                    if bi == bj or bits[i] == bits[j]:
                        continue
                    discordant += 1
                    dij = (-(ai - aj) * pow((bi - bj) % n, -1, n)) % n
                    assert dij != d
            # non-vacuity guard (added per adversarial review round 1, F12):
            # the certificate loop above must actually see discordant pairs.
            assert discordant > 0, f"no discordant pairs found for n={n}, m={m}"

            rng2 = np.random.default_rng(1000 + m)
            survivors, excluded = radon.sieve_survivors(c, d, m, rng2)
            assert d in survivors
            assert survivors == sorted(survivors)
            assert all(1 <= k < n for k in survivors)
            assert excluded <= n - 1


def test_certificate_negative_direction():
    """A: a fabricated wrong key that IS a discordant slope must be excluded."""
    for n in (31, 313, 967):
        c = curve_for(n)
        d = _SECRET[n]
        s = radon.make_oracle(c, d)
        m = 40
        seed = 99
        queries = radon._draw_queries(n, m, np.random.default_rng(seed))
        bits = [s(a, b) for a, b in queries]

        wrong = None
        for i in range(m):
            for j in range(i + 1, m):
                ai, bi = queries[i]
                aj, bj = queries[j]
                if bi != bj and bits[i] != bits[j]:
                    wrong = (-(ai - aj) * pow((bi - bj) % n, -1, n)) % n
                    break
            if wrong is not None:
                break

        assert wrong is not None and wrong != d  # a genuine wrong candidate

        # same seed => same queries => `wrong` is among the certified slopes
        survivors, _ = radon.sieve_survivors(c, d, m, np.random.default_rng(seed))
        assert wrong not in survivors  # fabricated key is excluded
        assert d in survivors          # true key still survives


def test_predicted_survivors_formula_and_scale():
    """A: predicted_survivors is 1 + (n-1) exp(-M^2/(4n)) and decreases to ~1."""
    for n in (31, 313, 967):
        vals = [radon.predicted_survivors(n, m) for m in range(1, 2 * n)]
        assert vals[0] > vals[-1]
        assert all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1))
        # ~1 survivor once M ~ 2 sqrt(n ln n) (the log's "2.4 sqrt(n)" is too small)
        big_m = int(3 * math.sqrt(n * math.log(n)))
        assert radon.predicted_survivors(n, big_m) < 1.5
        assert radon.predicted_survivors(n, n) < 1.1
        assert rel_close(
            radon.predicted_survivors(313, 59),
            1 + 312 * math.exp(-(59 ** 2) / (4 * 313)),
        )
        # the log's threshold, M ~ 2.4 sqrt(n), is far too small to reach {d}
        assert radon.predicted_survivors(313, int(2.4 * math.sqrt(313))) > 5.0


def test_observed_survivors_matches_prediction():
    """A: observed survivor count tracks the heuristic within a band."""
    cases = {31: [25, 30], 313: [25, 59, 89, 119], 967: [49, 114, 171, 228]}
    for n, ms in cases.items():
        c = curve_for(n)
        d = _SECRET[n]
        for m in ms:
            rng = np.random.default_rng(2024 + m)
            survivors, _ = radon.sieve_survivors(c, d, m, rng)
            obs = len(survivors)
            pred = radon.predicted_survivors(n, m)
            assert abs(obs - pred) <= max(3.0, 0.3 * pred)


def test_recovery_rate_pattern():
    """A: fraction of seeds whose survivor set is exactly {d} (seeds 0..9)."""
    observed = {
        (31, 5): 0.0, (31, 10): 0.0, (31, 15): 0.0,
        (31, 20): 0.2, (31, 25): 0.7, (31, 30): 1.0,
        (313, 25): 0.0, (313, 59): 0.0, (313, 89): 0.6,
        (313, 102): 0.7, (313, 119): 0.9,
        (967, 49): 0.0, (967, 114): 0.0, (967, 171): 0.5,
        (967, 196): 1.0, (967, 228): 1.0,
    }
    for (n, m), expected in observed.items():
        c = curve_for(n)
        d = _SECRET[n]
        hits = sum(
            1
            for seed in range(10)
            if radon.sieve_survivors(c, d, m, np.random.default_rng(seed))[0] == [d]
        )
        rate = hits / 10.0
        assert rate == expected

    # qualitative pattern: 0 at small M, monotone increasing, near-1 at large M
    for n, ms in ((313, [59, 89, 102, 119]), (967, [114, 171, 196, 228])):
        c = curve_for(n)
        d = _SECRET[n]
        rates = [
            sum(
                1
                for seed in range(10)
                if radon.sieve_survivors(c, d, m, np.random.default_rng(seed))[0] == [d]
            )
            / 10.0
            for m in ms
        ]
        assert rates[0] == 0.0
        assert all(rates[i] <= rates[i + 1] + 1e-12 for i in range(len(rates) - 1))
        assert rates[-1] >= 0.9


def test_sieve_accepts_stdlib_rng():
    """A: the sieve also works with random.Random (stdlib)."""
    import random

    c = curve_for(313)
    d = _SECRET[313]
    survivors, _ = radon.sieve_survivors(c, d, 89, random.Random(1))
    assert d in survivors


# --------------------------------------------------------------------------- #
#  Claim B: Minkowski box                                                      #
# --------------------------------------------------------------------------- #
def test_shortest_secret_vector():
    """B: minimal lattice vector for n=79,d=29 is (-8,3) with L_inf norm 8."""
    c = curve_for(79)
    vmin, arg = radon.shortest_secret_vector(c, 29)
    assert vmin == 8
    assert arg == (-8, 3)
    assert (arg[0] + 29 * arg[1]) % 79 == 0
    assert max(abs(arg[0]), abs(arg[1])) == vmin

    vmin31, arg31 = radon.shortest_secret_vector(curve_for(31), 11)
    assert vmin31 == 3 and arg31 == (-2, 3)


def test_injectivity_elbow():
    """B: C(M)=0 for M <= vmin, C(vmin+1) > 0; exact small values."""
    c = curve_for(79)
    d = 29
    for m in range(1, 9):
        assert radon.box_energies(c, d, m)[0] == 0
    assert radon.box_energies(c, d, 9)[0] == 20   # ordered pairs (log said 10 = unordered)
    assert radon.box_energies(c, d, 10)[0] == 48
    assert radon.box_energies(c, d, 79)[0] == 78 * 79 ** 2  # not the log's 600

    c31 = curve_for(31)
    for m in range(1, 4):
        assert radon.box_energies(c31, 11, m)[0] == 0
    assert radon.box_energies(c31, 11, 4)[0] == 4


@pytest.mark.parametrize("n,d", [(31, 11), (79, 29)])
def test_energy_identity_signed(n, d):
    """B: with signed (+/-1) bits, E_line == M^2 + C exactly, all M in 1..n."""
    c = curve_for(n)
    for m in range(1, n + 1):
        c_m, e_line, e_off = radon.box_energies(c, d, m, signed=True)
        assert rel_close(e_line, m * m + c_m)
        total, ref = radon.parseval_total_energy(c, d, m, signed=True)
        assert rel_close(total, ref)
        assert rel_close(total, n * n * m * m)
        # Parseval-derived off-line energy is consistent
        line_power = e_line * n
        assert rel_close(e_off, (total - line_power) / (n * (n - 1)))


@pytest.mark.parametrize("n,d", [(31, 11), (79, 29)])
def test_energy_identity_literal_01_is_false(n, d):
    """B: with the literal 0/1 bits the claimed E_line == M^2 + C is FALSE.

    The exact value is ``E_line == sum_{k : t_k = 1} N(k)^2`` and the
    discrepancy ``M^2 + C - E_line == sum_{k : t_k = 0} N(k)^2``.
    """
    c = curve_for(n)
    saw_positive_discrepancy = False
    for m in range(1, n + 1):
        c_m, e_line, _ = radon.box_energies(c, d, m, signed=False)
        _, line_power, _, sum_t_n2, zeros_n2 = radon.energy_identities(c, d, m, signed=False)
        assert rel_close(e_line, sum_t_n2)
        assert rel_close(line_power, n * sum_t_n2)
        assert (m * m + c_m) - sum_t_n2 == zeros_n2
        if zeros_n2 > 0:
            saw_positive_discrepancy = True
            assert not rel_close(e_line, m * m + c_m)
    assert saw_positive_discrepancy  # the discrepancy is real for some M


def test_offline_identity_factor_n(n=31, d=11):
    """B: the claimed E_off formula is off by a factor n under unnorm. DFT."""
    c = curve_for(n)
    m = 10
    c_m, _, e_off = radon.box_energies(c, d, m, signed=True)
    claimed = (n * m * m - m * m - c_m) / (n * (n - 1))
    assert rel_close(e_off, n * claimed)  # observed is exactly n times claimed


def test_parseval_total_is_n_squared_M_squared():
    """B: unnormalised Fourier energy is n^2 M^2, not the claimed n M^2."""
    c = curve_for(79)
    d = 29
    for m in (3, 7, 13):
        total, ref = radon.parseval_total_energy(c, d, m, signed=True)
        assert rel_close(total, 79 * 79 * m * m)
        assert not rel_close(total, 79 * m * m)  # claimed value is wrong
