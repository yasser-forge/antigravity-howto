#!/usr/bin/env python3
"""Build the interactive bilingual (Arabic RTL + English LTR) static website."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"

LANG_CONFIG = {
    "ar": {
        "dir": "rtl",
        "lang": "ar",
        "out_dir": SITE_DIR,
        "src_dir": ROOT,
        "other_href": "en/index.html",
        "other_guide_href": "en/guide.html",
        "other_label": "English",
        "epub_name": "antigravity-howto-guide-ar.epub",
        "brand": "🚀 دليل Antigravity العملي",
        "title_index": "دليل Antigravity العملي — antigravity-howto",
        "title_guide": "القارئ التفاعلي — دليل Antigravity العملي",
        "hero_h1": "أتقن Google Antigravity (<code>agy</code>) خطوة بخطوة",
        "hero_p": "دليل عملي من 10 وحدات متدرّجة: من أوامر الـ Slash والقواعد والمهارات، إلى الأسراب، بروتوكول MCP، الخطافات، الأتمتة، وPython SDK.",
        "btn_browse": "تصفح الدليل الكامل",
        "btn_theme": "تبديل المظهر",
        "btn_theme_short": "المظهر",
        "btn_start": "ابدأ من الوحدة 01",
        "btn_quickref": "المرجع السريع",
        "btn_epub": "تحميل كتاب EPUB",
        "progress_tpl": "تقدّمك: {count} من 10 وحدات",
        "done_badge": "✓ مكتملة",
        "btn_mark_done": "تحديد كمكتملة",
        "btn_unmark_done": "✓ مكتملة (إلغاء)",
        "home_label": "🏠 الرئيسية",
        "search_ph": "ابحث في الوحدات...",
        "prev_btn": "→ السابق",
        "next_btn": "التالي ←",
        "copy_btn": "نسخ",
        "copied_btn": "تم النسخ ✓",
        "footer": "antigravity-howto — مفتوح المصدر تحت رخصة MIT",
        "modules": [
            ("01-slash-commands", "01", "أوامر الـ Slash والإشارات", "إتقان \u2066/plan\u2069 و\u2066/goal\u2069 و\u2066/swarm\u2069 و\u2066/schedule\u2069 وإشارات @"),
            ("02-rules-and-memory", "02", "القواعد والذاكرة", "GEMINI.md وAGENTS.md وأولويات التحميل والميزانية"),
            ("03-skills", "03", "المهارات (Skills)", "بناء SKILL.md والكشف التدريجي Progressive Disclosure"),
            ("04-subagents-and-swarms", "04", "الوكلاء الفرعيون والأسراب", "research وbrowser و\u2066/swarm\u2069 و\u2066/teamwork\u2069"),
            ("05-mcp-and-sidecars", "05", "خوادم MCP والمرافقات", "mcp_config.json وStdio وStreamable HTTP وMCP Apps"),
            ("06-hooks", "06", "الخطافات (Hooks)", "hooks.json وأحداث دورة حياة الوكيل الستة"),
            ("07-plugins", "07", "الإضافات والمتجر", "plugin.json وتعدد الحسابات AGY_ACCOUNT"),
            ("08-browser-and-sandbox", "08", "المتصفح والبيئة المعزولة", "Terminal Sandbox ووكيل المتصفح والـ Artifacts"),
            ("09-workflows-and-automation", "09", "مسارات العمل والأتمتة", "تنسيق Python عبر run_workflow وجدولة schedule"),
            ("10-cli-and-sdk", "10", "الواجهات، CLI وPython SDK", "Antigravity 2.0 وIDE وagy CLI وgoogle-antigravity"),
        ],
        "extras": [
            ("overview", "نظرة عامة", ROOT / "README.md"),
            ("roadmap", "خارطة التعلم", ROOT / "LEARNING-ROADMAP.md"),
            ("quickref", "المرجع السريع", ROOT / "QUICK_REFERENCE.md"),
            ("style", "دليل الأسلوب", ROOT / "STYLE_GUIDE.md"),
        ],
    },
    "en": {
        "dir": "ltr",
        "lang": "en",
        "out_dir": SITE_DIR / "en",
        "src_dir": ROOT / "en",
        "other_href": "../index.html",
        "other_guide_href": "../guide.html",
        "other_label": "العربية",
        "epub_name": "antigravity-howto-guide-en.epub",
        "brand": "🚀 Practical Antigravity Guide",
        "title_index": "Practical Antigravity Guide — antigravity-howto",
        "title_guide": "Interactive Reader — antigravity-howto",
        "hero_h1": "Master Google Antigravity (<code>agy</code>) Step by Step",
        "hero_p": "A hands-on 10-module guide: from slash commands, rules, and skills to subagents, swarms, MCP servers, hooks, automation, and Python SDK.",
        "btn_browse": "Browse Full Guide",
        "btn_theme": "Toggle Theme",
        "btn_theme_short": "Theme",
        "btn_start": "Start Module 01",
        "btn_quickref": "Quick Reference",
        "btn_epub": "Download EPUB",
        "progress_tpl": "Progress: {count} of 10 modules",
        "done_badge": "✓ Done",
        "btn_mark_done": "Mark Complete",
        "btn_unmark_done": "✓ Completed (Undo)",
        "home_label": "🏠 Home",
        "search_ph": "Search modules...",
        "prev_btn": "← Previous",
        "next_btn": "Next →",
        "copy_btn": "Copy",
        "copied_btn": "Copied ✓",
        "footer": "antigravity-howto — Open Source under MIT License",
        "modules": [
            ("01-slash-commands", "01", "Slash Commands & Mentions", "Master /plan, /goal, /swarm, /schedule, and @ mentions"),
            ("02-rules-and-memory", "02", "Rules & Memory", "GEMINI.md, AGENTS.md, hierarchical discovery & budget"),
            ("03-skills", "03", "Skills (SKILL.md)", "Reusable runbooks and Progressive Disclosure"),
            ("04-subagents-and-swarms", "04", "Subagents & Swarms", "research, browser, /swarm, and /teamwork"),
            ("05-mcp-and-sidecars", "05", "MCP Servers & Sidecars", "mcp_config.json, Stdio, Streamable HTTP & MCP Apps"),
            ("06-hooks", "06", "Lifecycle Hooks", "hooks.json and the 6 agent lifecycle events"),
            ("07-plugins", "07", "Plugins & Marketplace", "plugin.json bundles and AGY_ACCOUNT multi-account CLI"),
            ("08-browser-and-sandbox", "08", "Browser & Sandbox", "Terminal Sandbox, browser subagent, and Artifacts"),
            ("09-workflows-and-automation", "09", "Workflows & Automation", "Python orchestration via run_workflow & schedule"),
            ("10-cli-and-sdk", "10", "Surfaces, CLI & Python SDK", "Antigravity 2.0, IDE, agy CLI, and google-antigravity"),
        ],
        "extras": [
            ("overview", "Overview", ROOT / "en" / "README.md"),
            ("roadmap", "Learning Roadmap", ROOT / "en" / "LEARNING-ROADMAP.md"),
            ("quickref", "Quick Reference", ROOT / "en" / "QUICK_REFERENCE.md"),
        ],
    },
}


def convert_markdown(md_text: str) -> str:
    """Convert Markdown to HTML while preserving ```mermaid blocks for client rendering."""
    mermaid_blocks: list[str] = []

    def _stash_mermaid(match: re.Match[str]) -> str:
        idx = len(mermaid_blocks)
        mermaid_blocks.append(match.group(1).strip())
        return f"\n\n<!--MERMAID_BLOCK_{idx}-->\n\n"

    cleaned = re.sub(r"```mermaid\s*\n(.*?)```", _stash_mermaid, md_text, flags=re.DOTALL)
    rendered = markdown.markdown(
        cleaned,
        extensions=["fenced_code", "tables", "toc", "codehilite"],
        extension_configs={"codehilite": {"css_class": "highlight", "guess_lang": False}},
    )

    for idx, code in enumerate(mermaid_blocks):
        placeholder = f"<!--MERMAID_BLOCK_{idx}-->"
        div = f'<div class="mermaid">{html.escape(code)}</div>'
        rendered = rendered.replace(f"<p>{placeholder}</p>", div).replace(placeholder, div)

    return rendered


COMMON_CSS = """
:root {
  --bg: #0b1020;
  --surface: #121a30;
  --surface-2: #192340;
  --text: #eef2ff;
  --muted: #9aa7c7;
  --accent: #38bdf8;
  --accent-2: #818cf8;
  --border: rgba(148, 163, 184, 0.18);
  --code-bg: #080d1a;
  --success: #34d399;
}
html[data-theme="light"] {
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-2: #f1f5f9;
  --text: #0f172a;
  --muted: #475569;
  --accent: #0284c7;
  --accent-2: #4f46e5;
  --border: rgba(15, 23, 42, 0.12);
  --code-bg: #0f172a;
  --success: #059669;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "IBM Plex Sans Arabic", "Cairo", "Segoe UI", Tahoma, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.75;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
code {
  font-family: "JetBrains Mono", Consolas, monospace;
  direction: ltr;
  unicode-bidi: isolate;
  background: rgba(56, 189, 248, 0.12);
  padding: 0.15em 0.4em;
  border-radius: 5px;
  font-size: 0.9em;
}
pre {
  direction: ltr;
  text-align: left;
  background: var(--code-bg);
  color: #e2e8f0;
  padding: 1rem 1.15rem;
  border-radius: 10px;
  overflow-x: auto;
  border: 1px solid var(--border);
  position: relative;
}
pre code { background: transparent; padding: 0; color: inherit; }
.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.6rem 1.15rem;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: var(--surface-2);
  color: var(--text);
  font-weight: 600;
  cursor: pointer;
  font-family: inherit;
}
.btn-primary {
  background: linear-gradient(135deg, var(--accent), var(--accent-2));
  color: #ffffff;
  border: none;
}
.btn:hover { opacity: 0.92; text-decoration: none; }
"""


def build_index_html(cfg: dict) -> str:
    cards_html = []
    for folder, num, title, desc in cfg["modules"]:
        cards_html.append(
            f"""
            <a class="card" href="guide.html#{folder}" data-mod="{folder}">
              <div class="card-top">
                <span class="badge">{num}</span>
                <span class="done-pill" id="pill-{folder}"></span>
              </div>
              <h3>{html.escape(title)}</h3>
              <p>{html.escape(desc)}</p>
            </a>
            """
        )

    progress_js = cfg["progress_tpl"].replace("{count}", "${count}")

    return f"""<!DOCTYPE html>
<html lang="{cfg['lang']}" dir="{cfg['dir']}" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(cfg['title_index'])}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    {COMMON_CSS}
    .nav {{
      max-width: 1180px; margin: 0 auto; padding: 1.1rem 1.5rem;
      display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;
    }}
    .brand {{ font-weight: 700; font-size: 1.15rem; display: flex; align-items: center; gap: 0.6rem; }}
    .hero {{
      max-width: 1180px; margin: 1.5rem auto 2.5rem; padding: 2.5rem 1.5rem;
      background: linear-gradient(145deg, var(--surface), var(--surface-2));
      border: 1px solid var(--border); border-radius: 20px; text-align: center;
    }}
    .hero h1 {{ font-size: clamp(1.9rem, 4vw, 2.9rem); margin: 0 0 0.8rem; }}
    .hero p {{ color: var(--muted); max-width: 720px; margin: 0 auto 1.6rem; font-size: 1.08rem; }}
    .actions {{ display: flex; justify-content: center; flex-wrap: wrap; gap: 0.8rem; }}
    .progress-bar-wrap {{
      max-width: 520px; margin: 1.6rem auto 0; background: var(--bg);
      border-radius: 999px; height: 10px; overflow: hidden; border: 1px solid var(--border);
    }}
    .progress-bar-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--accent), var(--success)); transition: width 0.3s; }}
    .progress-label {{ font-size: 0.9rem; color: var(--muted); margin-top: 0.5rem; }}
    .grid {{
      max-width: 1180px; margin: 0 auto 4rem; padding: 0 1.5rem;
      display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 1.1rem;
    }}
    .card {{
      display: block; background: var(--surface); border: 1px solid var(--border);
      border-radius: 16px; padding: 1.25rem; color: var(--text); transition: transform 0.15s, border-color 0.15s;
    }}
    .card:hover {{ transform: translateY(-3px); border-color: var(--accent); text-decoration: none; }}
    .card-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.7rem; }}
    .badge {{
      background: rgba(56, 189, 248, 0.16); color: var(--accent);
      font-weight: 700; padding: 0.2rem 0.65rem; border-radius: 8px; font-size: 0.85rem;
    }}
    .done-pill {{ font-size: 0.8rem; color: var(--success); font-weight: 600; }}
    .card h3 {{ margin: 0 0 0.4rem; font-size: 1.12rem; }}
    .card p {{ margin: 0; color: var(--muted); font-size: 0.94rem; }}
    footer {{ text-align: center; color: var(--muted); padding: 2rem 1rem; border-top: 1px solid var(--border); }}
  </style>
</head>
<body>
  <header class="nav">
    <div class="brand">{html.escape(cfg['brand'])}</div>
    <div style="display:flex;gap:0.6rem;align-items:center;flex-wrap:wrap;">
      <a class="btn" href="{cfg['other_href']}">{html.escape(cfg['other_label'])}</a>
      <a class="btn" href="guide.html">{html.escape(cfg['btn_browse'])}</a>
      <button class="btn" id="themeBtn" type="button">{html.escape(cfg['btn_theme'])}</button>
    </div>
  </header>

  <section class="hero">
    <h1>{cfg['hero_h1']}</h1>
    <p>{html.escape(cfg['hero_p'])}</p>
    <div class="actions">
      <a class="btn btn-primary" href="guide.html#01-slash-commands">{html.escape(cfg['btn_start'])}</a>
      <a class="btn" href="guide.html#quickref">{html.escape(cfg['btn_quickref'])}</a>
      <a class="btn" href="{cfg['epub_name']}" download>{html.escape(cfg['btn_epub'])}</a>
    </div>
    <div class="progress-bar-wrap"><div class="progress-bar-fill" id="progressFill"></div></div>
    <div class="progress-label" id="progressLabel">{cfg['progress_tpl'].format(count=0)}</div>
  </section>

  <main class="grid">
    {''.join(cards_html)}
  </main>

  <footer>{html.escape(cfg['footer'])}</footer>

  <script>
    const htmlEl = document.documentElement;
    const savedTheme = localStorage.getItem('agy-howto-theme') || 'dark';
    htmlEl.setAttribute('data-theme', savedTheme);
    document.getElementById('themeBtn').onclick = () => {{
      const next = htmlEl.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      htmlEl.setAttribute('data-theme', next);
      localStorage.setItem('agy-howto-theme', next);
    }};
    const done = JSON.parse(localStorage.getItem('agy-howto-done') || '{{}}');
    let count = 0;
    document.querySelectorAll('.card').forEach(c => {{
      const id = c.dataset.mod;
      if (done[id]) {{
        count++;
        const p = document.getElementById('pill-' + id);
        if (p) p.textContent = {json.dumps(cfg['done_badge'])};
      }}
    }});
    document.getElementById('progressFill').style.width = (count * 10) + '%';
    document.getElementById('progressLabel').textContent = `{progress_js}`;
  </script>
</body>
</html>
"""


def build_guide_html(cfg: dict) -> str:
    sections = []
    nav_items = []
    is_rtl = cfg["dir"] == "rtl"
    sidebar_border = "border-left: 1px solid var(--border);" if is_rtl else "border-right: 1px solid var(--border);"
    blockquote_border = "border-right: 4px solid var(--accent);" if is_rtl else "border-left: 4px solid var(--accent);"
    text_align = "right" if is_rtl else "left"
    check_margin = "margin-right: auto;" if is_rtl else "margin-left: auto;"

    for slug, title, path in cfg["extras"]:
        if path.exists():
            content_html = convert_markdown(path.read_text(encoding="utf-8"))
            nav_items.append(f'<a class="nav-item" href="#{slug}" data-id="{slug}">{html.escape(title)}</a>')
            sections.append(
                f'<section class="doc-section" id="{slug}" data-title="{html.escape(title)}">{content_html}</section>'
            )

    for folder, num, title, _ in cfg["modules"]:
        md_path = cfg["src_dir"] / folder / "README.md"
        content_html = convert_markdown(md_path.read_text(encoding="utf-8"))
        nav_items.append(
            f'<a class="nav-item" href="#{folder}" data-id="{folder}">'
            f'<span class="nav-num">{num}</span> {html.escape(title)}'
            f'<span class="nav-check" id="chk-{folder}"></span></a>'
        )
        sections.append(
            f"""
            <section class="doc-section" id="{folder}" data-title="{html.escape(title)}">
              <div class="section-toolbar">
                <button class="btn toggle-done" data-mod="{folder}" type="button">{html.escape(cfg['btn_mark_done'])}</button>
              </div>
              {content_html}
            </section>
            """
        )

    order_json = json.dumps([s[0] for s in cfg["extras"]] + [m[0] for m in cfg["modules"]])

    return f"""<!DOCTYPE html>
<html lang="{cfg['lang']}" dir="{cfg['dir']}" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(cfg['title_guide'])}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    {COMMON_CSS}
    .layout {{ display: grid; grid-template-columns: 300px 1fr; min-height: 100vh; }}
    .sidebar {{
      background: var(--surface); {sidebar_border}
      padding: 1.2rem; position: sticky; top: 0; height: 100vh; overflow-y: auto;
    }}
    .sidebar-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; gap: 0.4rem; }}
    .search-box {{
      width: 100%; padding: 0.55rem 0.8rem; border-radius: 9px;
      border: 1px solid var(--border); background: var(--bg); color: var(--text);
      font-family: inherit; margin-bottom: 1rem;
    }}
    .nav-item {{
      display: flex; align-items: center; gap: 0.5rem; padding: 0.55rem 0.7rem;
      border-radius: 9px; color: var(--text); font-size: 0.93rem; margin-bottom: 0.25rem;
    }}
    .nav-item:hover, .nav-item.active {{ background: var(--surface-2); text-decoration: none; color: var(--accent); }}
    .nav-num {{ font-weight: 700; color: var(--accent); min-width: 1.5rem; }}
    .nav-check {{ {check_margin} color: var(--success); font-weight: 700; }}
    .content {{ max-width: 920px; width: 100%; min-width: 0; margin: 0 auto; padding: 2rem 2rem 5rem; }}
    .doc-section {{ display: none; }}
    .doc-section.active {{ display: block; }}
    .section-toolbar {{ display: flex; justify-content: flex-end; margin-bottom: 1rem; }}
    table {{ width: 100%; border-collapse: collapse; margin: 1.2rem 0; background: var(--surface); border-radius: 10px; overflow: hidden; }}
    th, td {{ padding: 0.7rem 0.85rem; border: 1px solid var(--border); text-align: {text_align}; }}
    th {{ background: var(--surface-2); }}
    blockquote {{
      margin: 1rem 0; padding: 0.8rem 1.1rem; {blockquote_border}
      background: var(--surface); border-radius: 8px;
    }}
    .mermaid {{ background: #ffffff; color: #0f172a; padding: 1rem; border-radius: 12px; margin: 1.2rem 0; text-align: center; overflow-x: auto; }}
    .mermaid svg {{ max-width: 100%; height: auto; }}
    .pager {{ display: flex; justify-content: space-between; margin-top: 2.5rem; padding-top: 1.2rem; border-top: 1px solid var(--border); }}
    .copy-btn {{
      position: absolute; top: 0.5rem; right: 0.5rem; font-size: 0.78rem;
      padding: 0.25rem 0.55rem; border-radius: 6px; border: 1px solid rgba(255,255,255,0.2);
      background: rgba(15,23,42,0.8); color: #e2e8f0; cursor: pointer;
    }}
    @media (max-width: 900px) {{
      .layout {{ grid-template-columns: 1fr; }}
      .sidebar {{ position: static; height: auto; border: none; border-bottom: 1px solid var(--border); }}
    }}
  </style>
</head>
<body>
  <div class="layout">
    <aside class="sidebar">
      <div class="sidebar-top">
        <a href="index.html" style="font-weight:700;">{html.escape(cfg['home_label'])}</a>
        <div style="display:flex;gap:0.35rem;">
          <a class="btn" href="{cfg['other_guide_href']}" style="padding:0.35rem 0.65rem;font-size:0.82rem;">{html.escape(cfg['other_label'])}</a>
          <button class="btn" id="themeBtn" type="button" style="padding:0.35rem 0.65rem;font-size:0.82rem;">{html.escape(cfg['btn_theme_short'])}</button>
        </div>
      </div>
      <input class="search-box" id="searchBox" type="search" placeholder="{html.escape(cfg['search_ph'])}" />
      <nav id="navList">
        {''.join(nav_items)}
      </nav>
    </aside>

    <main class="content">
      {''.join(sections)}
      <div class="pager">
        <button class="btn" id="prevBtn" type="button">{html.escape(cfg['prev_btn'])}</button>
        <button class="btn btn-primary" id="nextBtn" type="button">{html.escape(cfg['next_btn'])}</button>
      </div>
    </main>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
  <script>
    const htmlEl = document.documentElement;
    htmlEl.setAttribute('data-theme', localStorage.getItem('agy-howto-theme') || 'dark');
    document.getElementById('themeBtn').onclick = () => {{
      const next = htmlEl.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      htmlEl.setAttribute('data-theme', next);
      localStorage.setItem('agy-howto-theme', next);
    }};

    const order = {order_json};
    let done = JSON.parse(localStorage.getItem('agy-howto-done') || '{{}}');

    function syncDoneUI() {{
      document.querySelectorAll('.toggle-done').forEach(btn => {{
        const id = btn.dataset.mod;
        const isDone = !!done[id];
        btn.textContent = isDone ? {json.dumps(cfg['btn_unmark_done'])} : {json.dumps(cfg['btn_mark_done'])};
        const chk = document.getElementById('chk-' + id);
        if (chk) chk.textContent = isDone ? '✓' : '';
      }});
    }}

    document.querySelectorAll('.toggle-done').forEach(btn => {{
      btn.onclick = () => {{
        const id = btn.dataset.mod;
        done[id] = !done[id];
        localStorage.setItem('agy-howto-done', JSON.stringify(done));
        syncDoneUI();
      }};
    }});

    function showSection(id) {{
      const target = order.includes(id) ? id : '01-slash-commands';
      document.querySelectorAll('.doc-section').forEach(s => s.classList.toggle('active', s.id === target));
      document.querySelectorAll('.nav-item').forEach(a => a.classList.toggle('active', a.dataset.id === target));
      const idx = order.indexOf(target);
      document.getElementById('prevBtn').disabled = idx <= 0;
      document.getElementById('nextBtn').disabled = idx >= order.length - 1;
      document.getElementById('prevBtn').onclick = () => {{ if (idx > 0) location.hash = order[idx - 1]; }};
      document.getElementById('nextBtn').onclick = () => {{ if (idx < order.length - 1) location.hash = order[idx + 1]; }};
      window.scrollTo(0, 0);
      if (window.mermaid) mermaid.run({{ querySelector: '#' + CSS.escape(target) + ' .mermaid' }});
    }}

    window.addEventListener('hashchange', () => showSection(location.hash.slice(1)));

    document.getElementById('searchBox').addEventListener('input', (e) => {{
      const q = e.target.value.trim().toLowerCase();
      document.querySelectorAll('.nav-item').forEach(a => {{
        const sec = document.getElementById(a.dataset.id);
        const match = !q || a.textContent.toLowerCase().includes(q) || (sec && sec.textContent.toLowerCase().includes(q));
        a.style.display = match ? 'flex' : 'none';
      }});
    }});

    document.querySelectorAll('pre').forEach(pre => {{
      const btn = document.createElement('button');
      btn.className = 'copy-btn';
      btn.textContent = {json.dumps(cfg['copy_btn'])};
      btn.onclick = () => {{
        const code = pre.querySelector('code');
        navigator.clipboard.writeText(code ? code.innerText : pre.innerText);
        btn.textContent = {json.dumps(cfg['copied_btn'])};
        setTimeout(() => btn.textContent = {json.dumps(cfg['copy_btn'])}, 1500);
      }};
      pre.appendChild(btn);
    }});

    if (window.mermaid) mermaid.initialize({{ startOnLoad: false, theme: 'default' }});
    syncDoneUI();
    showSection(location.hash.slice(1) || '01-slash-commands');
  </script>
</body>
</html>
"""


def main() -> None:
    for lang, cfg in LANG_CONFIG.items():
        out_dir: Path = cfg["out_dir"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(build_index_html(cfg), encoding="utf-8")
        (out_dir / "guide.html").write_text(build_guide_html(cfg), encoding="utf-8")
        print(f"Built {lang} website in {out_dir}")


if __name__ == "__main__":
    main()
