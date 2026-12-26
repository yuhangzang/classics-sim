"""Keeps the comparison table of each reconstruction in step with its code and tests.

The tests hold the list of rows. `@pytest.mark.claim("K4", "sigma")` says that a test supports row K4
and checks the function `sigma`. The tables must show the same rows, functions and tests.
"""

import importlib
import inspect
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = sorted(p.parent for p in (ROOT / "classics_sim").glob("*/__init__.py"))
EACH = pytest.mark.parametrize("folder", FOLDERS, ids=lambda p: p.name)


def read_rows(readme):
    """Row number -> (functions, tests). Rows without a number list mistakes and are counted off."""
    rows, mistakes = {}, []
    for line in readme.read_text().splitlines():
        names = re.findall(r"`(\w+)`", line)
        tests = [n for n in names if n.startswith("test_")]
        if not line.startswith("|") or not tests:
            continue
        number = re.match(r"\| *(K\d+) *\|", line)
        if number:
            assert number[1] not in rows, f"{number[1]} appears twice"
            rows[number[1]] = ([n for n in names if n not in tests], tests)
        else:
            mistakes.append(tests)
    return rows, mistakes


def load_tests(folder):
    """Test name -> ([(row, functions), ...], source)."""
    found = {}
    for path in ROOT.glob(f"tests/test_{folder.name}*.py"):
        module = importlib.import_module(path.stem)
        for name, f in vars(module).items():
            if name.startswith("test_"):
                marks = [(m.args[0], m.args[1:]) for m in getattr(f, "pytestmark", []) if m.name == "claim"]
                found[name] = (marks, inspect.getsource(f))
    return found


@EACH
def test_both_languages_have_the_same_rows(folder):
    english = read_rows(folder / "README.md")
    assert english == read_rows(folder / "README.zh-CN.md")
    assert list(english[0]) == [f"K{i}" for i in range(1, len(english[0]) + 1)] != []


@EACH
def test_the_table_matches_the_marked_tests(folder):
    rows, mistakes = read_rows(folder / "README.md")
    package = importlib.import_module(f"classics_sim.{folder.name}")
    equations = importlib.import_module(f"classics_sim.{folder.name}.equations")
    expected, unmarked = {}, set()
    for test, (marks, source) in load_tests(folder).items():
        for number, functions in marks:
            for name in functions:
                assert hasattr(equations, name) or hasattr(package, name), name
                assert re.search(rf"\b{name}\(", source), f"{test} does not call {name}"
            row = expected.setdefault(number, (set(), set()))
            row[0].update(functions)
            row[1].add(test)
        if not marks:
            unmarked.add(test)
    assert {number: (set(f), set(t)) for number, (f, t) in rows.items()} == expected
    assert all(functions for functions, _ in expected.values())
    assert {t for row in mistakes for t in row} == unmarked


@EACH
def test_every_equation_has_a_row(folder):
    rows, _ = read_rows(folder / "README.md")
    listed = {name for functions, _ in rows.values() for name in functions}
    module = importlib.import_module(f"classics_sim.{folder.name}.equations")
    source = inspect.getsource(module)
    for name, f in inspect.getmembers(module, inspect.isfunction):
        if f.__module__ == module.__name__ and name not in listed:
            # A helper needs no row of its own if another equation uses it.
            assert len(re.findall(rf"\b{name}\(", source)) > 1, name


def test_there_is_something_to_check():
    assert FOLDERS
