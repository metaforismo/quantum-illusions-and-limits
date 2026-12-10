"""Reciprocity and μ₃ facts on/around real secp256k1 (Waves 17-19 claims).

Small companion module to `test_wave21`-style batteries: here we verify
(a) the quadratic/cubic reciprocity statements of Wave 19.1, (b) the exact
2-adic valuation of the Frobenius immersion degree on real secp256k1
(`v₂(ord_n(p)) = 5`, `3 ∤ ord_n(p)`), and (c) the Wave-17 μ₃ selection rule
`M_j(y; G) ≡ 0 (mod n)` for `j ≢ 0 (mod 3)` on the twins.
"""

from __future__ import annotations

from typing import Dict, Tuple

from .ec import Curve, SECP256K1
from .fp import legendre
from .moments import moment

__all__ = [
    "reciprocity_real",
    "immersion_degree_facts",
    "mu3_selection_rule",
]


def reciprocity_real() -> Dict[str, bool]:
    """Wave 19.1: p and n are both quadratic and cubic residues of each other."""
    C = SECP256K1
    p, n = C.p, C.n
    out: Dict[str, bool] = {}
    out["quadratic: (p|n) = +1"] = legendre(p % n, n) == 1
    # (n|p)(p|n) = (-1)^(((n-1)/2)((p-1)/2)); n ≡ 1 (mod 4) kills the sign
    out["quadratic: (n|p) = +1"] = legendre(n % p, p) == 1
    out["cubic: n^((p-1)/3) = 1 mod p"] = pow(n, (p - 1) // 3, p) == 1
    out["cubic: p^((n-1)/3) = 1 mod n"] = pow(p, (n - 1) // 3, n) == 1
    return out


def immersion_degree_facts() -> Tuple[int, bool]:
    """`v₂(ord_n(p)) = 5` and `3 ∤ ord_n(p)` on real secp256k1.

    With `n - 1 = 2⁶ · u` (`u` odd), `p^((n-1)/2) = 1 ⟺ v₂(m) ≤ 5` and
    `p^((n-1)/4) ≠ 1 ⟺ v₂(m) ≥ 5`, where `m = ord_n(p)`; together they give
    `v₂(m) = 5`.  Likewise `p^((n-1)/3) = 1 ⟺ 3 ∤ m`.
    """
    C = SECP256K1
    p, n = C.p, C.n
    u = (n - 1) // 64
    assert (n - 1) % 64 == 0 and u % 2 == 1
    upper = pow(p, 32 * u, n) == 1  # m | (n-1)/2  ->  v2(m) <= 5
    lower = pow(p, 16 * u, n) != 1  # m ∤ (n-1)/4  ->  v2(m) >= 5
    v2_is_5 = upper and lower
    three_divides = pow(p, (n - 1) // 3, n) != 1  # True iff 3 | m
    return 5 if v2_is_5 else -1, not three_divides


def mu3_selection_rule(curve: Curve) -> Dict[int, int]:
    """`M_j(y; G) mod n` for j = 1, 2, 3 on the twin `curve` (order n prime)."""
    n = curve.n
    G = curve.G
    y_of = {k: curve.mul(k, G).y for k in range(1, n)}

    def phi_y(k: int) -> int:
        return y_of[k % n]

    return {j: moment(n, phi_y, j, 1) for j in (1, 2, 3)}
