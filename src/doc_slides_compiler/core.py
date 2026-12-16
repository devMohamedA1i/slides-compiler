"""Markdown slide decks (--- separated) to self-contained HTML."""

from __future__ import annotations

import html
import re

CSS = (
    "body{font-family:system-ui,sans-serif;margin:0;background:#111;color:#eee}"
    ".slide{display:none;min-height:100vh;padding:3rem;box-sizing:border-box}"
    ".slide.active{display:block}"
    "pre{background:#222;padding:1rem;overflow:auto}"
    "code{color:#9ecbff}"
    ".nav{position:fixed;bottom:1rem;right:1rem;background:#333;color:#fff;"
    "border:0;padding:.5rem 1rem;cursor:pointer}"
)

JS = (
    "let current=0;const slides=document.querySelectorAll('.slide');"
    'function show(i){slides.forEach((s,j)=>s.classList.toggle("active",j===i));'
    "document.getElementById('counter').textContent=(i+1)+' / '+slides.length;}"
    "function next(){current=Math.min(slides.length-1,current+1);show(current);}"
    "function prev(){show(Math.max(0,current-1));current=Math.max(0,current-1);}"
    "document.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key===' ')next();"
    "if(e.key==='ArrowLeft')prev();});show(0);"
)


def _inline(text):
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    escaped = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', escaped)
    return escaped


def render_slide_html(body):
    out = []
    in_fence = False
    list_open = False
    for line in str(body).splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            if in_fence:
                out.append("</code></pre>")
                in_fence = False
            else:
                if list_open:
                    out.append("</ul>")
                    list_open = False
                out.append("<pre><code>")
                in_fence = True
            continue
        if in_fence:
            out.append(html.escape(line))
            continue
        heading = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if heading:
            if list_open:
                out.append("</ul>")
                list_open = False
            level = min(6, len(heading.group(1)) + 1)
            out.append(f"<h{level}>{_inline(heading.group(2))}</h{level}>")
            continue
        if re.match(r"^[-*]\s+", stripped):
            if not list_open:
                out.append("<ul>")
                list_open = True
            content = re.sub(r"^[-*]\s+", "", stripped)
            out.append(f"<li>{_inline(content)}</li>")
            continue
        if list_open:
            out.append("</ul>")
            list_open = False
        if stripped:
            out.append(f"<p>{_inline(stripped)}</p>")
    if list_open:
        out.append("</ul>")
    if in_fence:
        out.append("</code></pre>")
    return "\n".join(out)


def split_slides(markdown):
    text = str(markdown)
    lines = text.splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                start = i + 1
                break
    slides = []
    current = []
    in_fence = False
    for line in lines[start:]:
        if line.strip().startswith("```"):
            in_fence = not in_fence
            current.append(line)
            continue
        if line.strip() == "---" and not in_fence:
            slides.append("\n".join(current).strip())
            current = []
            continue
        current.append(line)
    slides.append("\n".join(current).strip())
    return [s for s in slides if s]


def compile_deck(markdown, title="Slides"):
    slides = split_slides(markdown)
    rendered = []
    for index, slide in enumerate(slides):
        klass = "slide active" if index == 0 else "slide"
        rendered.append(
            f'<section class="{klass}" id="slide-{index + 1}">\n'
            f"{render_slide_html(slide)}\n</section>"
        )
    body = "\n".join(rendered)
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        f"<title>{html.escape(title)}</title>\n<style>{CSS}</style>\n</head>\n"
        f"<body>\n{body}\n"
        '<button class="nav" onclick="prev()">Prev</button>'
        '<button class="nav" onclick="next()">Next</button>'
        '<span id="counter"></span>\n'
        f"<script>{JS}</script>\n</body>\n</html>\n"
    )
