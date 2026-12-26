"""Figure generators for the Kruppa (1913) five-point reconstruction."""

from __future__ import annotations

from . import (
    bezout_count,
    decic_roots,
    five_point,
    gram_bridge,
    gram_vectors,
    sextics_and_twist,
    tangency_multiplicity,
    triangle_transform,
)

FIGURES = {
    "five-point": five_point.render,
    "sextics-and-twist": sextics_and_twist.render,
    "tangency-multiplicity": tangency_multiplicity.render,
    "triangle-transform": triangle_transform.render,
    "bezout-count": bezout_count.render,
    "gram-vectors": gram_vectors.render,
    "gram-bridge": gram_bridge.render,
    "decic-roots": decic_roots.render,
}

__all__ = [
    "FIGURES",
    "five_point",
    "sextics_and_twist",
    "tangency_multiplicity",
    "triangle_transform",
    "bezout_count",
    "gram_vectors",
    "gram_bridge",
    "decic_roots",
]
