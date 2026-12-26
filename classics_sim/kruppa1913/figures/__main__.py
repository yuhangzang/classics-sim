"""CLI to export bilingual SVG figures for Kruppa (1913).

Example:
    python -m classics_sim.kruppa1913.figures -o ../yuhangzang.github.io/static/imgs/translation/kruppa
"""

from __future__ import annotations

import argparse
from pathlib import Path

from . import FIGURES


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Render Kruppa (1913) SVG figures.")
    parser.add_argument("names", nargs="*", choices=[*FIGURES, []], help="Figures to render (default: all).")
    parser.add_argument("-o", "--out", type=Path, required=True, help="Output directory for SVG files.")
    parser.add_argument("--lang", choices=("zh", "en", "both"), default="both", help="Language version(s).")
    args = parser.parse_args(argv)

    selected = args.names or list(FIGURES)
    langs = ("zh", "en") if args.lang == "both" else (args.lang,)
    args.out.mkdir(parents=True, exist_ok=True)

    for name in selected:
        render = FIGURES[name]
        for lang in langs:
            suffix = "" if lang == "zh" else f"-{lang}"
            dest = args.out / f"{name}{suffix}.svg"
            dest.write_text(render(lang=lang), encoding="utf-8")
            print(f"wrote {dest}")


if __name__ == "__main__":
    main()
