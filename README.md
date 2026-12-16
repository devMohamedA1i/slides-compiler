# doc-slides-compiler

Splits `---`-delimited Markdown decks into self-contained HTML presentation slides with keyboard navigation. A Python package for document parsing, diffing, and publishing that runs locally, with a test suite designed to pass completely offline.

## Problem

Slide decks should build from plain Markdown with zero tooling. This compiler splits on separators (fence-aware), renders a small Markdown subset, and inlines CSS/JS navigation.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Compile a deck:

```bash
doc-slides-compiler deck.md --title "Q4 Review" --output deck.html
```

3. Or to stdout:

```bash
doc-slides-compiler deck.md
```

## Architecture

Splitting skips a leading frontmatter block and ignores `---` inside fenced code. Rendering covers headings, paragraphs, lists, inline code/bold/links, and fenced code blocks. Arrow keys and buttons navigate; a counter tracks position.

## Usage

```python
from doc_slides_compiler import compile_deck

html_text = compile_deck(deck_md, title="Demo")
print(html_text[:80])
```

CLI flags: positional `deck` (or `-`), `--title`, and `--output/-o`.

## License

Apache-2.0. See [LICENSE](LICENSE).
