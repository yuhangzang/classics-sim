"""Checks that every code/test link in each reconstruction's README points to the right line."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = sorted(p.parent for p in (ROOT / "classics_sim").glob("*/__init__.py"))
LINK_RE = re.compile(r"\[`(\w+)`\]\(([^)#]+\.py)#L(\d+)\)")
DEF_RE = re.compile(r"^(?:def|class)\s+(\w+)\b")


def parse_links(readme: Path) -> list[tuple[str, str, int]]:
    return [(name, target, int(line)) for name, target, line in LINK_RE.findall(readme.read_text())]


def find_definition_line(path: Path, name: str) -> int | None:
    for lineno, line in enumerate(path.read_text().splitlines(), 1):
        m = DEF_RE.match(line)
        if m and m.group(1) == name:
            return lineno
    return None


@pytest.mark.parametrize("folder", FOLDERS, ids=lambda p: p.name)
def test_readme_links_point_to_exact_lines(folder: Path):
    en_links = parse_links(folder / "README.md")
    zh_links = parse_links(folder / "README.zh-CN.md")
    assert en_links, f"no code/test links found in {folder / 'README.md'}"
    assert en_links == zh_links, "README.md and README.zh-CN.md link lists differ"

    for name, target, lineno in en_links:
        path = (folder / target).resolve()
        assert path.is_file(), f"missing target for `{name}`: {target}"
        actual = find_definition_line(path, name)
        assert actual is not None, f"`{name}` is not defined in {target}"
        assert actual == lineno, f"`{name}` in {target} moved: README says #L{lineno}, actual is #L{actual}"
