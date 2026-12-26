"""Exact algebraic reproduction of Erwin Kruppa's 1913 five-point relative pose paper."""

from .scene import RationalStereoScene, cayley_rotation, default_scene
from .sextics import (
    KruppaSystem,
    build_kruppa_system,
    prove_universal_tangency_at_c,
    verify_resultant_decomposition_mod_p,
)
from .essential import cross_check_epipoles, solve_essential_matrix_10, verify_bijection_with_kruppa

__all__ = [
    "RationalStereoScene",
    "cayley_rotation",
    "default_scene",
    "KruppaSystem",
    "build_kruppa_system",
    "prove_universal_tangency_at_c",
    "verify_resultant_decomposition_mod_p",
    "solve_essential_matrix_10",
    "cross_check_epipoles",
    "verify_bijection_with_kruppa",
]
