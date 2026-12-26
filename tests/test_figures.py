"""Smoke tests for figure generators."""

import xml.etree.ElementTree as ET

import pytest

from classics_sim.kruppa1913.figures import FIGURES


@pytest.mark.parametrize("name", sorted(FIGURES))
@pytest.mark.parametrize("lang", ["zh", "en"])
def test_figure_renders_valid_svg(name: str, lang: str):
    svg = FIGURES[name](lang=lang)
    assert svg.startswith("<svg ")
    assert svg.rstrip().endswith("</svg>")
    assert "viewBox=" in svg
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
