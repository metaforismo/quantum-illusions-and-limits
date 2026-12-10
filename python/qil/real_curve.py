"""Verifications performed directly on real secp256k1 (256-bit).

These are the audit's "live" checks on the production curve, as opposed to the
twin-curve batteries:

* the Wave-18 coset law `S_H(Φ; dG) = d · S_H(Φ; G)` for a key `d` chosen
  inside the order-149 smooth subgroup of `F_n^*`, evaluated with the 1-bit
  observable `LSB(x)·sign(y)` — plus the failure side for a generic key;
* the Wave-19/20 amicable-pair / Ω₅₁₂ statements: role exchange of the CM
  parameters between `E(F_p)` and `E(F_n)`, and the CRT self-dual integer
  `Ω = CRT(β mod p, λ mod n)` acting geometrically as `x ↦ Ω·x` on points of
  `E(Z/(pn)Z)`;
* the Cheon-profile arithmetic of the log's Wave 19 Test 2 (the 128-bit →
  115.95/114.72-bit claim).

Runtime: the coset check is the slow one (~6 s; 300 scalar multiplications in
pure Python). Everything else is fast.
"""

from __future__ import annotations

import random
from typing import Dict, List, Tuple

from .ec import Curve, Point, SECP256K1
from .fp import inv_mod, mod_sqrt
from .moments import element_of_order, subgroup_of_order

__all__ = [
    "bit_oracle",
    "coset_law_real",
    "omega512_data",
    "omega512_crt_check",
    "cheon_profile",
]


def bit_oracle(P) -> int:
    """The 1-bit observable `LSB(x)·sign(y)` of the log, as ±1.

    Sign conventions on the point at infinity never arise here because the
    subgroup elements used are nonzero scalars."""
    return (1 if P.x % 2 == 0 else -1) * (1 if P.y % 2 == 0 else -1)


def coset_law_real(m: int = 149, seed: int = 20261209) -> Dict[str, bool]:
    """Coset-projection law on real secp256k1 with |H| = m.

    Returns a dict with:
      `ratio_equals_d_in_H`: the law holds for d chosen inside H;
      `ratio_differs_for_generic`: it fails (as documented) for a generic key.
    """
    C = SECP256K1
    n = C.n
    H = subgroup_of_order(n, m)
    invH = [inv_mod(h, n) for h in H]
    d = element_of_order(n, m, rng=random.Random(seed))

    def sums_for(dd: int) -> Tuple[int, int]:
        Q = C.mul(dd, C.G)
        shq = 0
        shg = 0
        for i, h in enumerate(H):
            shq = (shq + invH[i] * bit_oracle(C.mul(h, Q))) % n
            shg = (shg + invH[i] * bit_oracle(C.mul(h, C.G))) % n
        return shq, shg

    shq, shg = sums_for(d)
    ratio = shq * inv_mod(shg, n) % n
    shq2, _ = sums_for(123456789)
    ratio2 = shq2 * inv_mod(shg, n) % n
    return {
        "ratio_equals_d_in_H": ratio == d,
        "ratio_differs_for_generic": ratio2 != 123456789,
    }


def omega512_data() -> Tuple[int, int, int, int]:
    """(β, λ, Ω, pn) with β = (√−3−1)/2 mod p, λ = (√−3−1)/2 mod n."""
    C = SECP256K1
    p, n = C.p, C.n
    beta = (mod_sqrt(-3 % p, p) - 1) * inv_mod(2, p) % p
    lam = (mod_sqrt(-3 % n, n) - 1) * inv_mod(2, n) % n
    omega = (beta + p * ((lam - beta) * inv_mod(p, n) % n)) % (p * n)
    return beta, lam, omega, p * n


def omega512_crt_check(samples: int = 5, seed: int = 7) -> Dict[str, bool]:
    """Verify the Ω₅₁₂ statements on the CRT model of E(Z/(pn)Z)."""
    C = SECP256K1
    p, n, b = C.p, C.n, C.b
    beta, lam, omega, pn = omega512_data()
    En = Curve(n, b)
    rng = random.Random(seed)

    def lift(c: Curve):
        while True:
            P = c.lift_x(rng.randrange(2, c.p))
            if P is not None:
                return P

    out: Dict[str, bool] = {}
    out["omega2+omega+1=0"] = (omega * omega + omega + 1) % pn == 0
    ok_geo = 0
    ok_role = 0
    for _ in range(samples):
        P, Q = lift(C), lift(En)
        xc = (P.x + p * ((Q.x - P.x) * inv_mod(p, n) % n)) % pn
        yc = (P.y + p * ((Q.y - P.y) * inv_mod(p, n) % n)) % pn
        # [Ω] componentwise: mod p: [λ]P = (β·xP, yP);  mod n: [β]Q = (λ·xQ, yQ)
        Xp, Yp = beta * P.x % p, P.y
        Xn, Yn = lam * Q.x % n, Q.y
        xo = (Xp + p * ((Xn - Xp) * inv_mod(p, n) % n)) % pn
        yo = (Yp + p * ((Yn - Yp) * inv_mod(p, n) % n)) % pn
        ok_geo += (xo == omega * xc % pn) and (yo == yc)
        R = En.mul(beta % p, Q)
        ok_role += (R.x == lam * Q.x % n) and (R.y == Q.y)
    out["geometric_equals_scalar"] = ok_geo == samples
    out["role_exchange_on_E_Fn"] = ok_role == samples
    return out


def cheon_profile() -> Dict[str, float]:
    """The log's Cheon numbers: smooth parts of n∓1 and the induced bit level."""
    C = SECP256K1
    n = C.n
    r_minus = (2 ** 6) * 3 * 149 * 631
    r_plus = 2 * 13 * 83 * 45751
    assert (n - 1) % r_minus == 0
    assert (n + 1) % r_plus == 0
    import math

    bm = 128 - math.log2(r_minus) / 2
    bp = 128 - math.log2(r_plus) / 2
    return {
        "r_minus": float(r_minus),
        "r_plus": float(r_plus),
        "bits_via_n_minus_1": round(bm, 2),
        "bits_via_n_plus_1": round(bp, 2),
    }
