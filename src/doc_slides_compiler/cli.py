"""CLI for doc-slides-compiler."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .core import compile_deck, split_slides


def build_parser():
    p = argparse.ArgumentParser(
        prog="doc-slides-compiler", description="Compile Markdown decks to standalone HTML slides."
    )
    p.add_argument("deck", nargs="?", default="-", type=Path)
    p.add_argument("--title", default="Slides")
    p.add_argument("--output", "-o", type=Path, default=None)
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        text = sys.stdin.read() if str(args.deck) == "-" else args.deck.read_text(encoding="utf-8")
        html_text = compile_deck(text, title=args.title)
        if args.output:
            args.output.write_text(html_text, encoding="utf-8")
            print(f"wrote {len(split_slides(text))} slides to {args.output}")
        else:
            sys.stdout.write(html_text)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
