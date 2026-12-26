from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import sympy as sp
from sympy import Matrix, Rational


def skew(v: Sequence[Rational | int]) -> Matrix:
    x, y, z = (Rational(c) for c in v)
    return Matrix([
        [0, -z, y],
        [z, 0, -x],
        [-y, x, 0],
    ])


def cayley_rotation(s: Sequence[Rational | int]) -> Matrix:
    S = skew(s)
    I = sp.eye(3)
    R = (I - S).inv() * (I + S)
    assert R.T * R == I and R.det() == 1
    return R


@dataclass(frozen=True)
class RationalStereoScene:
    """Calibrated views with K₁ = K₂ = I and X₂ = R X₁ + t."""

    R: Matrix
    t: Matrix
    points_3d: tuple[Matrix, ...]

    @property
    def rays_1(self) -> tuple[Matrix, ...]:
        return self.points_3d

    @property
    def rays_2(self) -> tuple[Matrix, ...]:
        return tuple(self.R * X + self.t for X in self.points_3d)

    @property
    def epipole_1_cam(self) -> Matrix:
        return -self.R.T * self.t

    @property
    def epipole_2_cam(self) -> Matrix:
        return self.t

    @property
    def essential_true(self) -> Matrix:
        return skew([self.t[0], self.t[1], self.t[2]]) * self.R


def default_scene() -> RationalStereoScene:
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


def second_scene() -> RationalStereoScene:
    return RationalStereoScene(
        R=cayley_rotation([Rational(-1, 3), Rational(1, 4), Rational(2, 5)]),
        t=Matrix([Rational(-2), Rational(1), Rational(3)]),
        points_3d=(
            Matrix([Rational(0), Rational(1), Rational(4)]),
            Matrix([Rational(2), Rational(-1), Rational(5)]),
            Matrix([Rational(-1), Rational(-2), Rational(6)]),
            Matrix([Rational(1), Rational(2), Rational(7)]),
            Matrix([Rational(-2), Rational(1), Rational(8)]),
        ),
    )
