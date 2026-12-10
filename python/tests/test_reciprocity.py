"""Tests for reciprocity, immersion degree and the μ₃ selection rule."""

from qil.ec import Curve
from qil.reciprocity import (
    immersion_degree_facts,
    mu3_selection_rule,
    reciprocity_real,
)


def test_reciprocity_real_secp256k1():
    res = reciprocity_real()
    for name, ok in res.items():
        assert ok, f"reciprocity fact failed: {name}"


def test_immersion_degree_facts():
    v2, three_ok = immersion_degree_facts()
    assert v2 == 5, "v2(ord_n(p)) should be 5"
    assert three_ok, "3 must not divide ord_n(p)"


def test_mu3_selection_rule_twins():
    for p, n in ((43, 31), (97, 79)):
        c = Curve(p, 7)
        c.n = n
        for Q in c.points():
            if c.mul(n, Q) is None:
                c.G = Q
                break
        vals = mu3_selection_rule(c)
        assert vals[1] == 0, f"M1(y) != 0 on (p={p}, n={n})"
        assert vals[2] == 0, f"M2(y) != 0 on (p={p}, n={n})"
        assert vals[3] != 0, f"M3(y) == 0 on (p={p}, n={n})"
