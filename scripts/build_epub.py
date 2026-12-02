#!/usr/bin/env python3
"""Build the Arabic RTL EPUB book for antigravity-howto."""

from __future__ import annotations

import shutil
from pathlib import Path

import markdown
from ebooklib import epub

ROOT = Path(__file__).resolve().parent.parent
OUT_EPUB = ROOT / "antigravity-howto-guide-ar.epub"
SITE_EPUB = ROOT / "site" / "antigravity-howto-guide-ar.epub"

CHAPTERS = [
    ("intro.xhtml", "مقدمة الدليل", ROOT / "README.md"),
    ("roadmap.xhtml", "خارطة التعلم", ROOT / "LEARNING-ROADMAP.md"),
    ("quickref.xhtml", "المرجع السريع", ROOT / "QUICK_REFERENCE.md"),
    ("01.xhtml", "الوحدة 01: أوامر الـ Slash والإشارات", ROOT / "01-slash-commands/README.md"),
    ("02.xhtml", "الوحدة 02: القواعد والذاكرة", ROOT / "02-rules-and-memory/README.md"),
    ("03.xhtml", "الوحدة 03: المهارات (Skills)", ROOT / "03-skills/README.md"),
    ("04.xhtml", "الوحدة 04: الوكلاء الفرعيون والأسراب", ROOT / "04-subagents-and-swarms/README.md"),
    ("05.xhtml", "الوحدة 05: خوادم MCP والمرافقات", ROOT / "05-mcp-and-sidecars/README.md"),
    ("06.xhtml", "الوحدة 06: الخطافات (Hooks)", ROOT / "06-hooks/README.md"),
    ("07.xhtml", "الوحدة 07: الإضافات والمتجر", ROOT / "07-plugins/README.md"),
    ("08.xhtml", "الوحدة 08: المتصفح والبيئة المعزولة", ROOT / "08-browser-and-sandbox/README.md"),
    ("09.xhtml", "الوحدة 09: مسارات العمل والأتمتة", ROOT / "09-workflows-and-automation/README.md"),
    ("10.xhtml", "الوحدة 10: الواجهات، CLI وPython SDK", ROOT / "10-cli-and-sdk/README.md"),
]

EPUB_CSS = """
body {
  direction: rtl;
  text-align: right;
  font-family: "DejaVu Sans", "Arial", sans-serif;
  line-height: 1.7;
  margin: 1.2em;
}
h1, h2, h3 { color: #0f172a; }
pre, code {
  direction: ltr;
  text-align: left;
  font-family: monospace;
  background-color: #f1f5f9;
}
pre {
  padding: 0.8em;
  border: 1px solid #cbd5e1;
  white-space: pre-wrap;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 1em 0;
}
th, td {
  border: 1px solid #cbd5e1;
  padding: 0.45em;
  text-align: right;
}
th { background-color: #e2e8f0; }
blockquote {
  border-right: 4px solid #0284c7;
  padding: 0.5em 0.9em;
  background-color: #f8fafc;
}
"""


def main() -> None:
    book = epub.EpubBook()
    book.set_identifier("antigravity-howto-ar-v1")
    book.set_title("دليل Antigravity العملي (antigravity-howto)")
    book.set_language("ar")
    book.set_direction("rtl")
    book.add_author("Antigravity-howto Contributors")

    style_item = epub.EpubItem(
        uid="style_rtl",
        file_name="style/rtl.css",
        media_type="text/css",
        content=EPUB_CSS.encode("utf-8"),
    )
    book.add_item(style_item)

    epub_chapters: list[epub.EpubHtml] = []
    for file_name, title, md_path in CHAPTERS:
        md_text = md_path.read_text(encoding="utf-8")
        body_html = markdown.markdown(md_text, extensions=["fenced_code", "tables"])
        chapter = epub.EpubHtml(title=title, file_name=file_name, lang="ar", direction="rtl")
        chapter.content = (
            f'<html xmlns="http://www.w3.org/1999/xhtml" dir="rtl" lang="ar">'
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

    epub.write_epub(str(OUT_EPUB), book, {})
    if SITE_EPUB.parent.exists():
        shutil.copy2(OUT_EPUB, SITE_EPUB)
    print(f"Built EPUB: {OUT_EPUB} ({OUT_EPUB.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
