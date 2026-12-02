#!/usr/bin/env python3
"""Build Arabic (RTL) and English (LTR) EPUB books for antigravity-howto."""

from __future__ import annotations

import shutil
from pathlib import Path

import markdown
from ebooklib import epub

ROOT = Path(__file__).resolve().parent.parent

BOOK_SPECS = [
    {
        "lang": "ar",
        "dir": "rtl",
        "identifier": "antigravity-howto-ar-v1",
        "title": "دليل Antigravity العملي (antigravity-howto)",
        "out_epub": ROOT / "antigravity-howto-guide-ar.epub",
        "site_epub": ROOT / "site" / "antigravity-howto-guide-ar.epub",
        "src_dir": ROOT,
        "chapters": [
            ("intro.xhtml", "مقدمة الدليل", "README.md"),
            ("roadmap.xhtml", "خارطة التعلم", "LEARNING-ROADMAP.md"),
            ("quickref.xhtml", "المرجع السريع", "QUICK_REFERENCE.md"),
            ("01.xhtml", "الوحدة 01: أوامر الـ Slash والإشارات", "01-slash-commands/README.md"),
            ("02.xhtml", "الوحدة 02: القواعد والذاكرة", "02-rules-and-memory/README.md"),
            ("03.xhtml", "الوحدة 03: المهارات (Skills)", "03-skills/README.md"),
            ("04.xhtml", "الوحدة 04: الوكلاء الفرعيون والأسراب", "04-subagents-and-swarms/README.md"),
            ("05.xhtml", "الوحدة 05: خوادم MCP والمرافقات", "05-mcp-and-sidecars/README.md"),
            ("06.xhtml", "الوحدة 06: الخطافات (Hooks)", "06-hooks/README.md"),
            ("07.xhtml", "الوحدة 07: الإضافات والمتجر", "07-plugins/README.md"),
            ("08.xhtml", "الوحدة 08: المتصفح والبيئة المعزولة", "08-browser-and-sandbox/README.md"),
            ("09.xhtml", "الوحدة 09: مسارات العمل والأتمتة", "09-workflows-and-automation/README.md"),
            ("10.xhtml", "الوحدة 10: الواجهات، CLI وPython SDK", "10-cli-and-sdk/README.md"),
        ],
    },
    {
        "lang": "en",
        "dir": "ltr",
        "identifier": "antigravity-howto-en-v1",
        "title": "Practical Antigravity Guide (antigravity-howto)",
        "out_epub": ROOT / "antigravity-howto-guide-en.epub",
        "site_epub": ROOT / "site" / "en" / "antigravity-howto-guide-en.epub",
        "src_dir": ROOT / "en",
        "chapters": [
            ("intro.xhtml", "Introduction", "README.md"),
            ("roadmap.xhtml", "Learning Roadmap", "LEARNING-ROADMAP.md"),
            ("quickref.xhtml", "Quick Reference", "QUICK_REFERENCE.md"),
            ("01.xhtml", "Module 01: Slash Commands & Mentions", "01-slash-commands/README.md"),
            ("02.xhtml", "Module 02: Rules & Memory", "02-rules-and-memory/README.md"),
            ("03.xhtml", "Module 03: Skills", "03-skills/README.md"),
            ("04.xhtml", "Module 04: Subagents & Swarms", "04-subagents-and-swarms/README.md"),
            ("05.xhtml", "Module 05: MCP Servers & Sidecars", "05-mcp-and-sidecars/README.md"),
            ("06.xhtml", "Module 06: Lifecycle Hooks", "06-hooks/README.md"),
            ("07.xhtml", "Module 07: Plugins & Marketplace", "07-plugins/README.md"),
            ("08.xhtml", "Module 08: Browser, Sandbox & Permissions", "08-browser-and-sandbox/README.md"),
            ("09.xhtml", "Module 09: Workflows & Automation", "09-workflows-and-automation/README.md"),
            ("10.xhtml", "Module 10: Surfaces, CLI & Python SDK", "10-cli-and-sdk/README.md"),
        ],
    },
]


def make_css(direction: str) -> str:
    align = "right" if direction == "rtl" else "left"
    bq_side = "border-right" if direction == "rtl" else "border-left"
    return f"""
body {{
  direction: {direction};
  text-align: {align};
  font-family: "DejaVu Sans", "Arial", sans-serif;
  line-height: 1.7;
  margin: 1.2em;
}}
h1, h2, h3 {{ color: #0f172a; }}
pre, code {{
  direction: ltr;
  text-align: left;
  font-family: monospace;
  background-color: #f1f5f9;
}}
pre {{
  padding: 0.8em;
  border: 1px solid #cbd5e1;
  white-space: pre-wrap;
}}
table {{
  width: 100%;
  border-collapse: collapse;
  margin: 1em 0;
}}
th, td {{
  border: 1px solid #cbd5e1;
  padding: 0.45em;
  text-align: {align};
}}
th {{ background-color: #e2e8f0; }}
blockquote {{
  {bq_side}: 4px solid #0284c7;
  padding: 0.5em 0.9em;
  background-color: #f8fafc;
}}
"""


def build_book(spec: dict) -> None:
    book = epub.EpubBook()
    book.set_identifier(spec["identifier"])
    book.set_title(spec["title"])
    book.set_language(spec["lang"])
    book.set_direction(spec["dir"])
    book.add_author("Antigravity-howto Contributors")

    style_item = epub.EpubItem(
        uid="style_main",
        file_name="style/main.css",
        media_type="text/css",
        content=make_css(spec["dir"]).encode("utf-8"),
    )
    book.add_item(style_item)

    epub_chapters: list[epub.EpubHtml] = []
    for file_name, title, rel_path in spec["chapters"]:
        md_text = (spec["src_dir"] / rel_path).read_text(encoding="utf-8")
        body_html = markdown.markdown(md_text, extensions=["fenced_code", "tables"])
        chapter = epub.EpubHtml(title=title, file_name=file_name, lang=spec["lang"], direction=spec["dir"])
        chapter.content = (
            f'<html xmlns="http://www.w3.org/1999/xhtml" dir="{spec["dir"]}" lang="{spec["lang"]}">'
            f"<head><title>{title}</title></head>"
            f"<body>{body_html}</body></html>"
        ).encode("utf-8")
        chapter.add_item(style_item)
        book.add_item(chapter)
        epub_chapters.append(chapter)

    book.toc = tuple(epub_chapters)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = ["nav", *epub_chapters]

    out_epub: Path = spec["out_epub"]
    site_epub: Path = spec["site_epub"]
    epub.write_epub(str(out_epub), book, {})
    if site_epub.parent.exists():
        shutil.copy2(out_epub, site_epub)
    print(f"Built {spec['lang']} EPUB: {out_epub} ({out_epub.stat().st_size} bytes)")


def main() -> None:
    for spec in BOOK_SPECS:
        build_book(spec)


if __name__ == "__main__":
    main()
