"""Kruppa's numbered equations, written as he printed them.

Every function works on numbers or on symbols, and nothing here refers to a scene. To review the
reconstruction, compare this file with the paper; README.md in this folder lists where each
equation appears and which test checks it.

`k` stands for his six minors (δ12, δ13, δ23, δ1, δ2, δ3).
Indices run from 0 here and from 1 in the paper. A trailing `p` marks his prime.
"""

from __future__ import annotations


def minors(a):
    """The six minors of the conic matrix `a`, defined just before Eq. (1)."""
    return (
        a[0, 0] * a[1, 1] - a[0, 1] ** 2,
        a[0, 0] * a[2, 2] - a[0, 2] ** 2,
        a[1, 1] * a[2, 2] - a[1, 2] ** 2,
        a[0, 0] * a[2, 1] - a[2, 0] * a[0, 1],
        a[1, 1] * a[0, 2] - a[0, 1] * a[1, 2],
        a[2, 2] * a[1, 0] - a[1, 2] * a[2, 0],
    )


def tangent_form(k, x):
    """Eq. (1): A11, A12, A22. Their quadratic form gives the points where the two tangents
    from the epipole `x` to the conic meet the side y3 = 0.
    """
    d12, d13, d23, d1, d2, d3 = k
    x1, x2, x3 = x
    return (
        d12 * x2**2 + d13 * x3**2 + 2 * d1 * x2 * x3,
        d3 * x3**2 - d12 * x1 * x2 - d1 * x1 * x3 - d2 * x2 * x3,
        d12 * x1**2 + d23 * x3**2 + 2 * d2 * x1 * x3,
    )


def eq4(d, dp, x, xp):
    """Eq. (4) for one point pair, cross-multiplied: left side minus right side."""
    return (d[2] * x[0] - d[0] * x[2]) * x[1] * (dp[2] * xp[1] - dp[1] * xp[2]) * xp[0] - (
        dp[2] * xp[0] - dp[0] * xp[2]
    ) * xp[1] * (d[2] * x[1] - d[1] * x[2]) * x[0]


def eq4a(k, kp, x, xp):
    """Eq. (4a), cross-multiplied."""
    a11, a12, _ = tangent_form(k, x)
    b11, b12, _ = tangent_form(kp, xp)
    return a11 * x[0] * b12 * xp[1] - b11 * xp[0] * a12 * x[1]


def eq4b(k, kp, x, xp):
    """Eq. (4b), cross-multiplied."""
    _, a12, a22 = tangent_form(k, x)
    _, b12, b22 = tangent_form(kp, xp)
    return a22 * x[1] * b12 * xp[0] - b22 * xp[1] * a12 * x[0]


def phi(u):
    """Eq. (5): the substitution Φ, which is its own inverse up to scale."""
    return (u[1] * u[2], u[2] * u[0], u[0] * u[1])


def eq6(d, dp, u, up):
    """Eq. (6) for one point pair."""
    return (d[0] * u[0] - d[2] * u[2]) * (dp[1] * up[1] - dp[2] * up[2]) - (
        dp[0] * up[0] - dp[2] * up[2]
    ) * (d[1] * u[1] - d[2] * u[2])


def conics(k, u):
    """M, N and C of Eq. (9): the factors of Eqs. (6a) and (6b) that belong to one image."""
    d12, d13, d23, d1, d2, d3 = k
    u1, u2, u3 = u
    return (
        d12 * u3**2 + d13 * u2**2 + 2 * d1 * u2 * u3,
        d12 * u3**2 + d23 * u1**2 + 2 * d2 * u1 * u3,
        d12 * u3**2 + d1 * u2 * u3 + d2 * u1 * u3 - d3 * u1 * u2,
    )


def eq6a(k, kp, u, up):
    """Eq. (6a), in the form M C' - M' C of Eq. (9)."""
    m, _, c = conics(k, u)
    mp, _, cp = conics(kp, up)
    return m * cp - mp * c


def eq6b(k, kp, u, up):
    """Eq. (6b), in the form N C' - N' C of Eq. (9)."""
    _, n, c = conics(k, u)
    _, np_, cp = conics(kp, up)
    return n * cp - np_ * c


def bracket(d, u):
    """[du], from the footnote to Eq. (7)."""
    return (
        d[1] * u[1] - d[2] * u[2],
        d[2] * u[2] - d[0] * u[0],
        d[0] * u[0] - d[1] * u[1],
    )


def sigma(d, e, dp, ep, u):
    """Eq. (7): the quadratic transformation Σ, which solves the two equations (6) for u'."""
    du, eu = bracket(d, u), bracket(e, u)
    return (
        dp[1] * ep[2] * du[1] * eu[2] - dp[2] * ep[1] * du[2] * eu[1],
        dp[2] * ep[0] * du[2] * eu[0] - dp[0] * ep[2] * du[0] * eu[2],
        dp[0] * ep[1] * du[0] * eu[1] - dp[1] * ep[0] * du[1] * eu[0],
    )


def eq8(d, e, dp, ep, u1, u2):
    """Eq. (8): Σ on the side u3 = 0."""
    return (
        u1 * (e[0] * d[0] * (ep[1] * dp[2] - ep[2] * dp[1]) * u1
              + (e[1] * d[0] * ep[2] * dp[1] - e[0] * d[1] * ep[1] * dp[2]) * u2),
        u2 * (e[1] * d[1] * (ep[2] * dp[0] - ep[0] * dp[2]) * u2
              + (e[1] * d[0] * ep[0] * dp[2] - e[0] * d[1] * ep[2] * dp[0]) * u1),
        u1 * u2 * (e[1] * d[0] * ep[0] * dp[1] - e[0] * d[1] * ep[1] * dp[0]),
    )
