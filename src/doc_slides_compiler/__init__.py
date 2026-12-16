"""Markdown slides to HTML compiler."""

from .core import compile_deck, render_slide_html, split_slides

__version__ = "0.1.0"
__all__ = ["compile_deck", "render_slide_html", "split_slides"]
