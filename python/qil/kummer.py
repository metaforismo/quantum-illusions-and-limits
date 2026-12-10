"""Rationalization of the Kummer quotient ``Kum(E x E)/mu_3`` for ``E: y^2 = x^3 + b``.

This module turns the audit log's claims (A1)-(A4) into precise, independently
checkable statements.  Two verification paths are provided:

* symbolic -- exact rational-function simplification with :mod:`sympy`
  (``sympy_*`` helpers), and
* numeric -- exact modular arithmetic on ``qil.ec`` points
  (``conic_residual`` and friends).

Setup (matching the log, de-garbled)
------------------------------------
::

    E: y^2 = x^3 + b                    over F_p
    P1 = (x1, y1), P2 = (x2, y2) in E,  x1, x2 != 0,  x1 != x2
    t = x1 / x2
    u = x2^3
    w = y1 * y2
    s = (w - b) / u                     (the log's substitution  w = s*u + b)

Claims and status
-----------------
* (A1) conic        ``w^2 = (t^3 u + b)(u + b)``                       -- TRUE
* (A2) parametriz.  ``u' = b (t^3 + 1 - 2s) / (s^2 - t^3)``,
                    ``w' = -b (s - 1)(s - t^3) / (s^2 - t^3)``,
                    with ``w' = s u' + b`` and ``(w')^2 = (t^3 u' + b)(u' + b)``
                                                                      -- TRUE
* (A3) numerator    ``N := 2b + (t^2 + t) u - 2 w``,
                    ``N = b (2s - t^2 - t)(2s - t^3 - 1) / (s^2 - t^3)``
                                                                      -- TRUE
                    This is a rational identity in ``t, s, b`` once ``u, w`` are
                    taken from the (A2) parametrization.  It also holds for the
                    actual points, because the conic relation (A1) forces
                    ``u = u'`` whenever ``s^2 != t^3``.
* (A4) chord law    ``x(P1 + P2) = x2 (t^2 + t - 2s) / (1 - t)^2``   -- TRUE
                    (the standard chord formula, with ``x1 = t x2``)

GARBLED CLAIM -- the "equivalently" of (A4)
-------------------------------------------
The log states, as an equivalent cleared form, ::

    xsum * (1 - t)^2 * (s^2 - t^3) = b * x2 * (2s - t^2 - t) * (2s - t^3 - 1).

**This cleared form is FALSE** -- it is off by exactly a factor ``u = x2^3``.
The correct identity is ::

    xsum * (1 - t)^2 * (s^2 - t^3) * u = b * x2 * (2s - t^2 - t) * (2s - t^3 - 1),

equivalently the claimed right-hand side equals ``u`` times the claimed
left-hand side.  The signed discrepancy is, symbolically, ::

    claimed_LHS - claimed_RHS = x2 (t^2 + t - 2s)(s^2 - t^3)(1 - u).

The strict-xfail test ``test_A4_cleared_claim_is_garbled_symbolic`` documents
this; ``cleared_claim_residual`` / ``cleared_corrected_residual`` expose it
numerically.

Degenerate / boundary behaviour
-------------------------------
The rational map is defined only for ``x1 != x2`` (i.e. ``t != 1``); the chord
law itself also requires ``x1 != x2``.  At ``x1 == x2`` the expression for
``xsum`` has a vanishing denominator ``(1 - t)^2`` and the chord law is
undefined.  In particular the "same x, opposite y" case gives ``P1 + P2 = O``,
which has no affine ``x``-coordinate at all.  The (A2) parametrization
degenerates additionally on ``s^2 = t^3``.
"""

from __future__ import annotations

from dataclasses import dataclass

from .ec import Curve, Point
from .fp import inv_mod

__all__ = [
    "KummerParams",
    "kummer_params",
    "conic_residual",
    "parametrize",
    "parametrization_residual",
    "shor_numerator",
    "numerator_factorization_residual",
    "numerator_signed_residual",
    "chord_x_sum",
    "xsum_from_kummer",
    "chord_x_residual",
    "cleared_claim_residual",
    "cleared_corrected_residual",
    "cleared_claim_discrepancy",
    "sympy_A1_residual",
    "sympy_A2_residuals",
    "sympy_A3_residual",
    "sympy_numerator_signed_residual",
    "sympy_A4_residual",
    "sympy_A4_cleared_claim_residual",
    "sympy_A4_cleared_discrepancy",
]


@dataclass(frozen=True)
class KummerParams:
    """The log's coordinates for a pair of points on ``y^2 = x^3 + b``.

    ``t = x1/x2``, ``u = x2^3``, ``w = y1*y2``, ``s = (w - b)/u`` (so that
    ``w = s*u + b`` by construction).  ``x1``/``x2`` are kept for the
    chord-law checks.
    """

    p: int
    b: int
    x1: int
    x2: int
    t: int
    u: int
    w: int
    s: int


def kummer_params(curve: Curve, P1: Point, P2: Point) -> KummerParams:
    """Compute ``(t, u, w, s)`` for two affine points with ``x1 != x2``.

    Raises :class:`ValueError` when ``x1`` or ``x2`` is zero, or when
    ``x1 == x2`` (the chord law, and hence the map, is undefined there).
    """
    p = curve.p
    x1 = P1.x % p
    x2 = P2.x % p
    if x1 == 0 or x2 == 0:
        raise ValueError("x1 and x2 must be nonzero")
    if x1 == x2:
        raise ValueError("x1 != x2 required (chord law / map undefined)")
    t = x1 * inv_mod(x2, p) % p
    u = pow(x2, 3, p)
    w = P1.y * P2.y % p
    s = (w - curve.b) % p * inv_mod(u, p) % p
    return KummerParams(p=p, b=curve.b, x1=x1, x2=x2, t=t, u=u, w=w, s=s)


# --------------------------------------------------------------------------- #
#  Numeric identity residuals (exact modular arithmetic)                       #
# --------------------------------------------------------------------------- #
def conic_residual(kp: KummerParams) -> int:
    """(A1) ``w^2 - (t^3 u + b)(u + b)`` mod p; zero exactly when (A1) holds."""
    p = kp.p
    return (kp.w * kp.w - (pow(kp.t, 3, p) * kp.u + kp.b) * (kp.u + kp.b)) % p


def parametrize(kp: KummerParams) -> tuple[int, int]:
    """(A2) the rational parametrization ``(u', w')`` of the conic.

    Requires ``s^2 != t^3`` (raises :class:`ZeroDivisionError` otherwise).
    """
    p = kp.p
    den = (kp.s * kp.s - pow(kp.t, 3, p)) % p
    dinv = inv_mod(den, p)
    up = kp.b * (pow(kp.t, 3, p) + 1 - 2 * kp.s) % p * dinv % p
    wp = (-kp.b * (kp.s - 1) * (kp.s - pow(kp.t, 3, p))) % p * dinv % p
    return up, wp


def parametrization_residual(kp: KummerParams) -> tuple[int, int]:
    """(A2) residuals ``(w' - (s u' + b), (w')^2 - (t^3 u' + b)(u' + b))``."""
    p = kp.p
    up, wp = parametrize(kp)
    r1 = (wp - (kp.s * up + kp.b)) % p
    r2 = (wp * wp - (pow(kp.t, 3, p) * up + kp.b) * (up + kp.b)) % p
    return r1, r2


def shor_numerator(kp: KummerParams) -> int:
    """(A3) the Shor numerator ``N = 2b + (t^2 + t) u - 2 w`` mod p."""
    p = kp.p
    return (2 * kp.b + (kp.t * kp.t + kp.t) * kp.u - 2 * kp.w) % p


def numerator_factorization_residual(kp: KummerParams) -> int:
    """(A3) cross-multiplied residual of ``N = b(2s-t^2-t)(2s-t^3-1)/(s^2-t^3)``.

    Written without inversion to stay valid for every nondegenerate sample.
    """
    p = kp.p
    den = (kp.s * kp.s - pow(kp.t, 3, p)) % p
    rhs = kp.b * (2 * kp.s - kp.t * kp.t - kp.t) * (2 * kp.s - pow(kp.t, 3, p) - 1)
    return (shor_numerator(kp) * den - rhs) % p


def numerator_signed_residual(kp: KummerParams) -> int:
    """(C) residual of ``N = (t^2 + t - 2s) u`` (one line from ``w = s u + b``)."""
    p = kp.p
    return (shor_numerator(kp) - (kp.t * kp.t + kp.t - 2 * kp.s) * kp.u) % p


def chord_x_sum(curve: Curve, P1: Point, P2: Point) -> int:
    """Standard chord law ``x(P1 + P2) = ((y1 - y2)/(x1 - x2))^2 - x1 - x2``.

    Requires ``x1 != x2`` (raises :class:`ZeroDivisionError` otherwise).
    """
    p = curve.p
    lam = (P2.y - P1.y) * inv_mod((P2.x - P1.x) % p, p) % p
    return (lam * lam - P1.x - P2.x) % p


def xsum_from_kummer(kp: KummerParams) -> int:
    """(A4) ``xsum = x2 (t^2 + t - 2s)/(1 - t)^2`` (needs ``t != 1``)."""
    p = kp.p
    den = pow((1 - kp.t) % p, 2, p)
    return kp.x2 * (kp.t * kp.t + kp.t - 2 * kp.s) % p * inv_mod(den, p) % p


def chord_x_residual(curve: Curve, P1: Point, P2: Point, kp: KummerParams) -> int:
    """(A4) residual ``xchord - xsum_from_kummer`` mod p."""
    return (chord_x_sum(curve, P1, P2) - xsum_from_kummer(kp)) % kp.p


def cleared_claim_residual(kp: KummerParams, xsum: int) -> int:
    """Residual of the log's *claimed* cleared (A4) identity (which is FALSE)."""
    p = kp.p
    lhs = xsum * pow((1 - kp.t) % p, 2, p) * (kp.s * kp.s - pow(kp.t, 3, p))
    rhs = kp.b * kp.x2 * (2 * kp.s - kp.t * kp.t - kp.t) * (2 * kp.s - pow(kp.t, 3, p) - 1)
    return (lhs - rhs) % p


def cleared_corrected_residual(kp: KummerParams, xsum: int) -> int:
    """Residual of the *corrected* cleared (A4) identity (extra factor ``u``)."""
    p = kp.p
    lhs = xsum * pow((1 - kp.t) % p, 2, p) * (kp.s * kp.s - pow(kp.t, 3, p)) * kp.u
    rhs = kp.b * kp.x2 * (2 * kp.s - kp.t * kp.t - kp.t) * (2 * kp.s - pow(kp.t, 3, p) - 1)
    return (lhs - rhs) % p


def cleared_claim_discrepancy(kp: KummerParams) -> int:
    """Predicted signed discrepancy ``x2 (t^2 + t - 2s)(s^2 - t^3)(1 - u)`` mod p."""
    p = kp.p
    return (
        kp.x2
        * (kp.t * kp.t + kp.t - 2 * kp.s)
        * (kp.s * kp.s - pow(kp.t, 3, p))
        * (1 - kp.u)
    ) % p


# --------------------------------------------------------------------------- #
#  Symbolic proofs (sympy rational-function simplification)                     #
# --------------------------------------------------------------------------- #
def _sympy():
    import sympy as sp  # imported lazily so the numeric helpers stay dependency-free

    return sp


def sympy_A1_residual():
    """Symbolic residual of (A1); ``0`` proves ``w^2 = (t^3 u + b)(u + b)``.

    Uses ``x1 = t x2``, ``u = x2^3``, ``w = y1 y2`` and the curve equations
    ``y1^2 = x1^3 + b``, ``y2^2 = x2^3 + b``.
    """
    sp = _sympy()
    b, t, x2, y1, y2 = sp.symbols("b t x2 y1 y2")
    x1 = t * x2
    u = x2**3
    w = y1 * y2
    expr = w**2 - (t**3 * u + b) * (u + b)
    expr = expr.subs(y1**2, x1**3 + b).subs(y2**2, x2**3 + b)
    return sp.simplify(expr)


def sympy_A2_residuals():
    """Symbolic residuals for (A2): ``(w' - (s u' + b), (w')^2 - conic)``."""
    sp = _sympy()
    b, t, s = sp.symbols("b t s")
    up = b * (t**3 + 1 - 2 * s) / (s**2 - t**3)
    wp = -b * (s - 1) * (s - t**3) / (s**2 - t**3)
    r1 = sp.cancel(wp - (s * up + b))
    r2 = sp.cancel(wp**2 - (t**3 * up + b) * (up + b))
    return r1, r2


def sympy_A3_residual():
    """Symbolic residual for (A3) with ``u, w`` from the (A2) parametrization."""
    sp = _sympy()
    b, t, s = sp.symbols("b t s")
    up = b * (t**3 + 1 - 2 * s) / (s**2 - t**3)
    wp = -b * (s - 1) * (s - t**3) / (s**2 - t**3)
    N = 2 * b + (t**2 + t) * up - 2 * wp
    return sp.cancel(N - b * (2 * s - t**2 - t) * (2 * s - t**3 - 1) / (s**2 - t**3))


def sympy_numerator_signed_residual():
    """(C) symbolic proof that ``N = (t^2 + t - 2s) u`` under ``w = s u + b``."""
    sp = _sympy()
    b, t, u, s, w = sp.symbols("b t u s w")
    N = 2 * b + (t**2 + t) * u - 2 * w
    return sp.simplify((N - (t**2 + t - 2 * s) * u).subs(w, s * u + b))


def sympy_A4_residual():
    """Symbolic residual of the (TRUE) chord-law identity (A4).

    LHS: the chord law rewritten with ``u = x2^3`` and ``w = s u + b``.
    """
    sp = _sympy()
    b, t, s, x2 = sp.symbols("b t s x2")
    u = x2**3
    w = s * u + b
    xsum_chord = (u * (t**3 + 1) + 2 * b - 2 * w) / (x2**2 * (1 - t) ** 2) - x2 * (t + 1)
    xsum_kummer = x2 * (t**2 + t - 2 * s) / (1 - t) ** 2
    return sp.cancel(xsum_chord - xsum_kummer)


def sympy_A4_cleared_claim_residual():
    """Symbolic residual of the log's *claimed* cleared (A4) identity.

    Nonzero -- it is off by a factor ``u = x2^3``.  Used by a strict-xfail test.
    """
    sp = _sympy()
    b, t, s, x2 = sp.symbols("b t s x2")
    xsum_kummer = x2 * (t**2 + t - 2 * s) / (1 - t) ** 2
    lhs = xsum_kummer * (1 - t) ** 2 * (s**2 - t**3)
    rhs = b * x2 * (2 * s - t**2 - t) * (2 * s - t**3 - 1)
    return sp.cancel(lhs - rhs)


def sympy_A4_cleared_discrepancy():
    """Symbolic proof that the (A4) discrepancy equals ``x2(t^2+t-2s)(s^2-t^3)(1-u)``.

    Here ``u`` is the (A2) parametrized value ``u' = b(t^3+1-2s)/(s^2-t^3)``,
    which is the actual ``u = x2^3`` on the conic (the conic relation (A1)
    forces ``u = u'``).  This is exactly the A3 relation rewritten: the claimed
    cleared identity is short by a factor ``u``.
    """
    sp = _sympy()
    b, t, s, x2 = sp.symbols("b t s x2")
    u = b * (t**3 + 1 - 2 * s) / (s**2 - t**3)  # parametrized u' == actual u on the conic
    xsum_kummer = x2 * (t**2 + t - 2 * s) / (1 - t) ** 2
    lhs = xsum_kummer * (1 - t) ** 2 * (s**2 - t**3)
    rhs = b * x2 * (2 * s - t**2 - t) * (2 * s - t**3 - 1)
    predicted = x2 * (t**2 + t - 2 * s) * (s**2 - t**3) * (1 - u)
    return sp.cancel(lhs - rhs - predicted)
