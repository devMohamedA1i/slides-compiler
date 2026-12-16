from doc_slides_compiler import compile_deck, split_slides
from doc_slides_compiler.cli import main

DECK = (
    "# Title Slide\n\nWelcome.\n\n"
    "---\n\n"
    "## Agenda\n\n- One\n- Two\n\n"
    "---\n\n"
    "## Code\n\n```python\n---\nnot a separator\n```\n"
)


def test_split_and_compile():
    slides = split_slides(DECK)
    assert len(slides) == 3
    assert "not a separator" in slides[2]
    html_text = compile_deck(DECK, title="Demo")
    assert "<title>Demo</title>" in html_text
    assert html_text.count("<section") == 3
    assert "slide-1" in html_text


def test_cli(tmp_path, capsys):
    deck = tmp_path / "deck.md"
    deck.write_text(DECK)
    out = tmp_path / "deck.html"
    assert main([str(deck), "--title", "Demo", "-o", str(out)]) == 0
    assert "<section" in out.read_text()
