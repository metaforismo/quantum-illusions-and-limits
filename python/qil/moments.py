"""Moment-sum laws for the Shor scalar-sieve family (Waves 16-18 of the log).

The audit confirms that a whole family of "recover d from a sum over all
scalars" identities are exact and elementary, and that they all share one
mechanism: rescaling the summation index k -> k*d^{-1} (mod n).

Concretely, for a group E(F_p) = <G> of prime order n, any observable
phi : {1, ..., n-1} -> Z (values read mod n) and j >= 0:

    M_j(phi; dG) = sum_{k=1}^{n-1} k^j phi(k*d mod n)  ==  d^{-j} M_j(phi; G)

and for j = -1 the same bijection gives the *linear* law

    M_{-1}(phi; dG) = sum k^{-1} phi(k*d mod n)  ==  d * M_{-1}(phi; G),

which makes P -> M_{-1}(phi; P) a group homomorphism into (Z/n, +) whenever
M_{-1}(phi; G) != 0.  All of these cost Omega(n) oracle evaluations to
evaluate - the wall that no algebraic manipulation in the log ever removes.

The centroid-shift identity of Wave 18 is the same mechanism written with
indicator functions of an asymmetric subset F of the group:

    d = |F|^{-1} * sum_{k=1}^{n-1} k * (I_F(kG) - I_F(Q + kG))  (mod n)

(the unknown barycenter sum_{kG in F} k cancels between the two terms).

Everything in this module is exact integer arithmetic mod n; no floating
point anywhere.
"""

from __future__ import annotations

from typing import Callable, Dict, List, Sequence, Tuple

from .ec import Curve, Point
from .fp import inv_mod, is_prime

__all__ = [
    "Observable",
    "moment",
    "moment_minus1",
    "coset_sum",
    "element_of_order",
    "peak_smooth_order",
    "centroid_shift",
    "verify_rescaling_laws",
    "verify_coset_projection",
    "verify_centroid_shift",
]

# An observable is a function on scalars 1..n-1 (values mod n).
Observable = Callable[[int], int]


def moment(n: int, phi: Observable, j: int, d: int = 1) -> int:
    """M_j(phi; dG) = sum_{k=1}^{n-1} k^j * phi(k*d mod n)  (mod n)."""
    if j >= 0:
        s = 0
        for k in range(1, n):
            s += pow(k, j, n) * phi(k * d % n)
        return s % n
    # j < 0: i.e. j = -1 handled by moment_minus1
    raise ValueError("use moment_minus1 for j < 0")


def moment_minus1(n: int, phi: Observable, d: int = 1) -> int:
    """M_{-1}(phi; dG) = sum_{k=1}^{n-1} k^{-1} * phi(k*d mod n)  (mod n)."""
    s = 0
    for k in range(1, n):
        s += inv_mod(k, n) * phi(k * d % n)
    return s % n


def element_of_order(n: int, m: int, rng=None) -> int:
    """An element of (Z/n)^* of exact order m, for m | (n-1), n prime.

    Random search ``r^((n-1)/m)`` with an exact order check that only needs the
    factorization of ``m`` (small), never of ``n-1`` (which may be enormous,
    e.g. 256-bit for secp256k1).
    """
    if (n - 1) % m != 0:
        raise ValueError("m must divide n-1")
    if m == 1:
        return 1
    import random as _random

    rng = rng or _random.Random(20261209)
    qs = _prime_divisors(m)
    for _ in range(10000):
        r = rng.randrange(2, n)
        h = pow(r, (n - 1) // m, n)
        if h == 1:
            continue
        if all(pow(h, m // q, n) != 1 for q in qs):
            return h
    raise RuntimeError("failed to find element of order m")


def _prime_divisors(m: int) -> List[int]:
    out: List[int] = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def coset_sum(n: int, phi: Observable, H: Sequence[int], d: int = 1) -> int:
    """S_H(phi; dG) = sum_{h in H} h^{-1} phi(h*d mod n)  (mod n).

    H: the integer representatives (1..n-1) of a subgroup of (Z/n)^*.
    """
    s = 0
    for h in H:
        s += inv_mod(h, n) * phi(h * d % n)
    return s % n


def subgroup_of_order(n: int, m: int) -> List[int]:
    """The full subgroup H <= (Z/n)^* of order m (n prime), as integers."""
    h = element_of_order(n, m)
    H = []
    x = 1
    for _ in range(m):
        H.append(x)
        x = x * h % n
    return sorted(H)


def peak_smooth_order(n_minus_1: int, smooth_bound: int) -> int:
    """Largest divisor of n-1 that is smooth with respect to smooth_bound.

    (The log's Wave 18 estimate for real secp256k1: 2^6 * 3 * 149 * 631.)
    """
    out = 1
    m = n_minus_1
    d = 2
    while d <= smooth_bound and d * d <= m:
        while m % d == 0:
            out *= d
            m //= d
        d += 1 if d == 2 else 2
    if m > 1 and m <= smooth_bound:
        out *= m
    return out


def centroid_shift(n: int, d: int, F: Sequence[int]) -> int:
    """The Wave-18 centroid-shift formula; returns recovered d (mod n).

    F: scalar indices of an asymmetric subset (no k and n-k both in F).
    """
    Fset = set(F)
    m = len(Fset)
    assert all((n - k % n) % n not in Fset for k in Fset), "F must be asymmetric"
    assert m % n != 0
    s1 = sum(k for k in Fset)
    s2 = 0
    for k in range(1, n):
        if (k + d) % n in Fset and (k + d) % n != 0:
            s2 += k
    return (s1 - s2) * inv_mod(m, n) % n


def verify_rescaling_laws(
    curve: Curve, d: int, rng_seed: int = 20261209, max_j: int = 4
) -> Dict[str, bool]:
    """Check M_j(phi; dG) == d^{-j} M_j(phi; G) and the j=-1 linear law.

    Returns a dict of claim -> bool for a deterministic pseudo-random phi.
    """
    import random

    n = curve.n
    assert n is not None and is_prime(n)
    rng = random.Random(rng_seed)
    table = {k: rng.randrange(n) for k in range(1, n)}

    def phi_memo(k: int) -> int:
        return table[k]

    out: Dict[str, bool] = {}
    for j in range(1, max_j + 1):
        lhs = moment(n, phi_memo, j, d)
        rhs = pow(inv_mod(d, n), j, n) * moment(n, phi_memo, j, 1) % n
        out[f"M{j}(Q) = d^-{j} M{j}(G)"] = lhs == rhs
    lhs = moment_minus1(n, phi_memo, d)
    rhs = d * moment_minus1(n, phi_memo, 1) % n
    out["M-1(Q) = d * M-1(G)"] = lhs == rhs
    out["M-1(P+Q) = M-1(P) + M-1(Q)"] = (
        moment_minus1(n, phi_memo, (d + 7) % n)
        == (moment_minus1(n, phi_memo, d) + moment_minus1(n, phi_memo, 7)) % n
    )
    return out


def verify_coset_projection(
    curve: Curve, m: int, rng_seed: int = 20261209
) -> Dict[str, bool]:
    """Check S_H(phi; dG) == d * S_H(phi; G) for d inside the order-m subgroup.

    Also checks the failure side: for a d' outside H the ratio is a fixed
    coset value, not d'.
    """
    import random

    n = curve.n
    rng = random.Random(rng_seed)
    table = {k: rng.randrange(n) for k in range(1, n)}
    phi = lambda k: table[k]  # noqa: E731
    H = subgroup_of_order(n, m)
    Hset = set(H)
    d_in = H[len(H) // 2]
    lhs = coset_sum(n, phi, H, d_in)
    rhs = d_in * coset_sum(n, phi, H, 1) % n
    out = {"S_H(Q) = d*S_H(G) for d in H": lhs == rhs}
    # d' outside H: the ratio S_H(phi; d'G) / S_H(phi; G) is generally not d'
    # (it equals d' only for rare coincidences, ~1/n per candidate).  The
    # robust check is existence of a counterexample among several candidates.
    base = coset_sum(n, phi, H, 1)
    candidates = [x for x in range(2, n) if x not in Hset][:25]
    mismatches = sum(
        1 for x in candidates if coset_sum(n, phi, H, x) != x * base % n
    )
    out["width_ratio_not_d_outside_H"] = mismatches > 0
    out["width_ratio_not_d_outside_H_strict"] = mismatches >= len(candidates) - 2
    return out


def verify_centroid_shift(
    curve: Curve, d: int, F_size: int, rng_seed: int = 20261209
) -> Tuple[bool, int]:
    """Build a random asymmetric F of the given size and check the formula."""
    import random

    n = curve.n
    rng = random.Random(rng_seed)
    F: List[int] = []
    while len(F) < F_size:
        k = rng.randrange(1, n)
        if k not in F and (n - k) % n not in F:
            F.append(k)
    return centroid_shift(n, d, F) == d, len(F)
