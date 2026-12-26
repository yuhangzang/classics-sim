"""Exact rational calibrated five-point stereo scenes over Q."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import sympy as sp
from sympy import Matrix, Rational


def skew(v: Sequence[Rational | int]) -> Matrix:
    """Return the 3x3 skew-symmetric cross-product matrix [v]_x."""
    x, y, z = (Rational(c) for c in v)
    return Matrix([
        [0, -z, y],
        [z, 0, -x],
        [-y, x, 0],
    ])


def cayley_rotation(s: Sequence[Rational | int]) -> Matrix:
    """Construct an exact rational proper rotation matrix R in SO(3, Q) via Cayley's transform."""
    S = skew(s)
    I = sp.eye(3)
    R = (I - S).inv() * (I + S)
    assert R.T * R == I and R.det() == 1
    return R


@dataclass(frozen=True)
class RationalStereoScene:
    """Two calibrated cameras (K = K' = I) observing five generic rational 3D points."""

    R: Matrix
    t: Matrix
    points_3d: tuple[Matrix, ...]

    @property
    def rays_1(self) -> tuple[Matrix, ...]:
        """Homogeneous normalized image rays in view 1 (Cam 1 at origin, R = I)."""
        return self.points_3d

    @property
    def rays_2(self) -> tuple[Matrix, ...]:
        """Homogeneous normalized image rays in view 2 (x2 = R X + t)."""
        return tuple(self.R * X + self.t for X in self.points_3d)

    @property
    def epipole_1_cam(self) -> Matrix:
        """True epipole in view 1 (image of camera 2 center -R^T t)."""
        return -self.R.T * self.t

    @property
    def epipole_2_cam(self) -> Matrix:
        """True epipole in view 2 (image of camera 1 center 0)."""
        return self.t

    @property
    def essential_true(self) -> Matrix:
        """Ground-truth essential matrix E = [t]_x R (satisfying x2^T E x1 = 0)."""
        return skew([self.t[0], self.t[1], self.t[2]]) * self.R


def default_scene() -> RationalStereoScene:
    """A generic rational five-point stereo configuration with small denominators."""
    R = cayley_rotation([Rational(1, 2), Rational(-1, 5), Rational(1, 3)])
    t = Matrix([Rational(1), Rational(-1), Rational(2)])
    Xs = (
        Matrix([Rational(1), Rational(0), Rational(3)]),
        Matrix([Rational(0), Rational(1), Rational(4)]),
        Matrix([Rational(-1), Rational(1), Rational(5)]),
        Matrix([Rational(1), Rational(-1), Rational(6)]),
        Matrix([Rational(2), Rational(1), Rational(7)]),
    )
    return RationalStereoScene(R=R, t=t, points_3d=Xs)
