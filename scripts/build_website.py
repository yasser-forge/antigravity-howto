#!/usr/bin/env python3
"""Build the interactive bilingual (Arabic RTL + English LTR) Warm Editorial website."""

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
        "brand": "دليل Antigravity العملي",
        "brand_sub": "antigravity-howto",
        "title_index": "دليل Antigravity العملي — antigravity-howto",
        "title_guide": "القارئ التفاعلي — دليل Antigravity العملي",
        "hero_badge": "10 وحدات عملية • عربي وإنجليزي • EPUB",
        "hero_h1": "أتقن Google Antigravity (<code>agy</code>) خطوة بخطوة",
        "hero_p": "دليل عملي مصمّم للقراءة المريحة: من أوامر الـ Slash والقواعد والمهارات، إلى الأسراب، بروتوكول MCP، الخطافات، الأتمتة، وPython SDK.",
        "btn_browse": "تصفح الدليل الكامل",
        "btn_theme": "المظهر",
        "btn_start": "ابدأ من الوحدة 01",
        "btn_quickref": "المرجع السريع",
        "btn_epub": "تحميل EPUB",
        "progress_tpl": "تقدّمك: {count} من 10 وحدات",
        "done_badge": "✓ مكتملة",
        "btn_mark_done": "تحديد كمكتملة",
        "btn_unmark_done": "✓ مكتملة (إلغاء)",
        "home_label": "الرئيسية",
        "search_ph": "ابحث في الوحدات...",
        "prev_btn": "→ السابق",
        "next_btn": "التالي ←",
        "copy_btn": "نسخ",
        "copied_btn": "تم النسخ ✓",
        "footer": "antigravity-howto — دليل مفتوح المصدر تحت رخصة MIT",
        "modules": [
            ("01-slash-commands", "01", "⌘", "أوامر الـ Slash والإشارات", "إتقان \u2066/plan\u2069 و\u2066/goal\u2069 و\u2066/swarm\u2069 و\u2066/schedule\u2069 وإشارات @"),
            ("02-rules-and-memory", "02", "📜", "القواعد والذاكرة", "GEMINI.md وAGENTS.md وأولويات التحميل والميزانية"),
            ("03-skills", "03", "⚡", "المهارات (Skills)", "بناء SKILL.md والكشف التدريجي Progressive Disclosure"),
            ("04-subagents-and-swarms", "04", "🐝", "الوكلاء الفرعيون والأسراب", "research وbrowser و\u2066/swarm\u2069 و\u2066/teamwork\u2069"),
            ("05-mcp-and-sidecars", "05", "🔌", "خوادم MCP والمرافقات", "mcp_config.json وStdio وStreamable HTTP وMCP Apps"),
            ("06-hooks", "06", "🪝", "الخطافات (Hooks)", "hooks.json وأحداث دورة حياة الوكيل الستة"),
            ("07-plugins", "07", "🧩", "الإضافات والمتجر", "plugin.json وتعدد الحسابات AGY_ACCOUNT"),
            ("08-browser-and-sandbox", "08", "🛡️", "المتصفح والبيئة المعزولة", "Terminal Sandbox ووكيل المتصفح والـ Artifacts"),
            ("09-workflows-and-automation", "09", "⚙️", "مسارات العمل والأتمتة", "تنسيق Python عبر run_workflow وجدولة schedule"),
            ("10-cli-and-sdk", "10", "💻", "الواجهات، CLI وPython SDK", "Antigravity 2.0 وIDE وagy CLI وgoogle-antigravity"),
        ],
        "extras": [
            ("overview", "📖", "نظرة عامة", ROOT / "README.md"),
            ("roadmap", "🗺️", "خارطة التعلم", ROOT / "LEARNING-ROADMAP.md"),
            ("quickref", "⚡", "المرجع السريع", ROOT / "QUICK_REFERENCE.md"),
            ("style", "✍️", "دليل الأسلوب", ROOT / "STYLE_GUIDE.md"),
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
        "brand": "Practical Antigravity Guide",
        "brand_sub": "antigravity-howto",
        "title_index": "Practical Antigravity Guide — antigravity-howto",
        "title_guide": "Interactive Reader — antigravity-howto",
        "hero_badge": "10 Hands-On Modules • Bilingual • EPUB",
        "hero_h1": "Master Google Antigravity (<code>agy</code>) Step by Step",
        "hero_p": "An editorial, developer-friendly guide: from slash commands, rules, and skills to subagents, swarms, MCP servers, hooks, automation, and Python SDK.",
        "btn_browse": "Browse Full Guide",
        "btn_theme": "Theme",
        "btn_start": "Start Module 01",
        "btn_quickref": "Quick Reference",
        "btn_epub": "Download EPUB",
        "progress_tpl": "Progress: {count} of 10 modules",
        "done_badge": "✓ Done",
        "btn_mark_done": "Mark Complete",
        "btn_unmark_done": "✓ Completed (Undo)",
        "home_label": "Home",
        "search_ph": "Search modules...",
        "prev_btn": "← Previous",
        "next_btn": "Next →",
        "copy_btn": "Copy",
        "copied_btn": "Copied ✓",
        "footer": "antigravity-howto — Open Source under MIT License",
        "modules": [
            ("01-slash-commands", "01", "⌘", "Slash Commands & Mentions", "Master /plan, /goal, /swarm, /schedule, and @ mentions"),
            ("02-rules-and-memory", "02", "📜", "Rules & Memory", "GEMINI.md, AGENTS.md, hierarchical discovery & budget"),
            ("03-skills", "03", "⚡", "Skills (SKILL.md)", "Reusable runbooks and Progressive Disclosure"),
            ("04-subagents-and-swarms", "04", "🐝", "Subagents & Swarms", "research, browser, /swarm, and /teamwork"),
            ("05-mcp-and-sidecars", "05", "🔌", "MCP Servers & Sidecars", "mcp_config.json, Stdio, Streamable HTTP & MCP Apps"),
            ("06-hooks", "06", "🪝", "Lifecycle Hooks", "hooks.json and the 6 agent lifecycle events"),
            ("07-plugins", "07", "🧩", "Plugins & Marketplace", "plugin.json bundles and AGY_ACCOUNT multi-account CLI"),
            ("08-browser-and-sandbox", "08", "🛡️", "Browser & Sandbox", "Terminal Sandbox, browser subagent, and Artifacts"),
            ("09-workflows-and-automation", "09", "⚙️", "Workflows & Automation", "Python orchestration via run_workflow & schedule"),
            ("10-cli-and-sdk", "10", "💻", "Surfaces, CLI & Python SDK", "Antigravity 2.0, IDE, agy CLI, and google-antigravity"),
        ],
        "extras": [
            ("overview", "📖", "Overview", ROOT / "en" / "README.md"),
            ("roadmap", "🗺️", "Learning Roadmap", ROOT / "en" / "LEARNING-ROADMAP.md"),
            ("quickref", "⚡", "Quick Reference", ROOT / "en" / "QUICK_REFERENCE.md"),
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
        div = f'<div class="mermaid" data-src="{html.escape(code)}">{html.escape(code)}</div>'
        rendered = rendered.replace(f"<p>{placeholder}</p>", div).replace(placeholder, div)

    return rendered


COMMON_CSS = """
:root {
  /* Warm Editorial Light (Default) */
  --bg: #FAF7F2;
  --surface: #FFFFFF;
  --surface-2: #F3EDE3;
  --header-bg: rgba(250, 247, 242, 0.86);
  --text: #231F1D;
  --muted: #665E57;
  --accent: #C85A17;
  --accent-hover: #A8480F;
  --accent-soft: rgba(200, 90, 23, 0.10);
  --border: rgba(35, 31, 29, 0.11);
  --code-bg: #231F1D;
  --code-inline-bg: #EFE7DC;
  --code-inline-fg: #9A3E0A;
  --success: #1E7A4C;
  --success-soft: rgba(30, 122, 76, 0.12);
  --shadow: 0 8px 28px rgba(35, 31, 29, 0.06);
}
html[data-theme="dark"] {
  /* Warm Charcoal Dark */
  --bg: #171412;
  --surface: #211D1A;
  --surface-2: #2B2521;
  --header-bg: rgba(23, 20, 18, 0.86);
  --text: #F2ECE4;
  --muted: #ACA298;
  --accent: #E8823A;
  --accent-hover: #F59753;
  --accent-soft: rgba(232, 130, 58, 0.14);
  --border: rgba(242, 236, 228, 0.11);
  --code-bg: #110E0D;
  --code-inline-bg: #2E2723;
  --code-inline-fg: #F5A368;
  --success: #4CC38A;
  --success-soft: rgba(76, 195, 138, 0.14);
  --shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "IBM Plex Sans Arabic", "Cairo", system-ui, -apple-system, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.8;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent); text-decoration: none; }
a:hover { color: var(--accent-hover); text-decoration: underline; }
code {
  font-family: "JetBrains Mono", Consolas, monospace;
  direction: ltr;
  unicode-bidi: isolate;
  background: var(--code-inline-bg);
  color: var(--code-inline-fg);
  padding: 0.14em 0.42em;
  border-radius: 6px;
  font-size: 0.88em;
}
pre {
  direction: ltr;
  text-align: left;
  background: var(--code-bg);
  color: #F4EDE4;
  padding: 1.15rem 1.25rem;
  border-radius: 12px;
  overflow-x: auto;
  border: 1px solid var(--border);
  position: relative;
  line-height: 1.6;
  box-shadow: var(--shadow);
}
pre code { background: transparent; padding: 0; color: inherit; font-size: 0.9em; }
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.45rem;
  padding: 0.55rem 1.1rem;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  font-weight: 600;
  font-size: 0.92rem;
  cursor: pointer;
  font-family: inherit;
  transition: background 0.15s, border-color 0.15s, transform 0.12s;
}
.btn:hover { background: var(--surface-2); border-color: var(--accent); text-decoration: none; }
.btn-primary {
  background: var(--accent);
  color: #FFFFFF;
  border-color: var(--accent);
}
.btn-primary:hover { background: var(--accent-hover); border-color: var(--accent-hover); color: #FFFFFF; }
/* Pygments warm syntax tinting inside dark pre blocks */
.highlight .k, .highlight .kd, .highlight .kn { color: #F59E6C; font-weight: 600; }
.highlight .s, .highlight .s1, .highlight .s2 { color: #A6D995; }
.highlight .c, .highlight .c1, .highlight .cm { color: #8C8278; font-style: italic; }
.highlight .nf, .highlight .nc { color: #7CC4FA; }
.highlight .mi, .highlight .mf { color: #E5C07B; }
"""


def build_index_html(cfg: dict) -> str:
    cards_html = []
    for folder, num, icon, title, desc in cfg["modules"]:
        cards_html.append(
            f"""
            <a class="card" href="guide.html#{folder}" data-mod="{folder}">
              <div class="card-top">
                <span class="badge">{icon} {num}</span>
                <span class="done-pill" id="pill-{folder}"></span>
              </div>
              <h3>{html.escape(title)}</h3>
              <p>{html.escape(desc)}</p>
            </a>
            """
        )

    progress_js = cfg["progress_tpl"].replace("{count}", "${count}")

    return f"""<!DOCTYPE html>
<html lang="{cfg['lang']}" dir="{cfg['dir']}" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(cfg['title_index'])}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    {COMMON_CSS}
    .topbar {{
      position: sticky; top: 0; z-index: 40;
      background: var(--header-bg); backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
    }}
    .nav {{
      max-width: 1180px; margin: 0 auto; padding: 0.85rem 1.5rem;
      display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;
    }}
    .brand {{ font-weight: 700; font-size: 1.1rem; display: flex; align-items: center; gap: 0.6rem; color: var(--text); }}
    .brand-tag {{ font-size: 0.78rem; color: var(--muted); font-family: "JetBrains Mono", monospace; background: var(--surface-2); padding: 0.15rem 0.5rem; border-radius: 6px; }}
    .hero {{
      max-width: 1180px; margin: 2rem auto 2.5rem; padding: 3rem 1.8rem;
      background: var(--surface); border: 1px solid var(--border); border-radius: 22px;
      text-align: center; box-shadow: var(--shadow);
    }}
    .hero-pill {{
      display: inline-block; padding: 0.28rem 0.85rem; border-radius: 999px;
      background: var(--accent-soft); color: var(--accent); font-weight: 600; font-size: 0.85rem; margin-bottom: 1rem;
    }}
    .hero h1 {{ font-size: clamp(1.9rem, 4vw, 2.85rem); margin: 0 0 0.85rem; line-height: 1.3; }}
    .hero p {{ color: var(--muted); max-width: 720px; margin: 0 auto 1.7rem; font-size: 1.06rem; }}
    .actions {{ display: flex; justify-content: center; flex-wrap: wrap; gap: 0.8rem; }}
    .progress-bar-wrap {{
      max-width: 480px; margin: 1.8rem auto 0; background: var(--surface-2);
      border-radius: 999px; height: 9px; overflow: hidden; border: 1px solid var(--border);
    }}
    .progress-bar-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--accent), var(--success)); transition: width 0.3s; }}
    .progress-label {{ font-size: 0.88rem; color: var(--muted); margin-top: 0.55rem; font-weight: 500; }}
    .grid {{
      max-width: 1180px; margin: 0 auto 4rem; padding: 0 1.5rem;
      display: grid; grid-template-columns: repeat(auto-fill, minmax(290px, 1fr)); gap: 1.15rem;
    }}
    .card {{
      display: block; background: var(--surface); border: 1px solid var(--border);
      border-radius: 16px; padding: 1.35rem; color: var(--text); box-shadow: 0 2px 10px rgba(0,0,0,0.03);
      transition: transform 0.16s, border-color 0.16s, box-shadow 0.16s;
    }}
    .card:hover {{ transform: translateY(-3px); border-color: var(--accent); box-shadow: var(--shadow); text-decoration: none; }}
    .card-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem; }}
    .badge {{
      background: var(--accent-soft); color: var(--accent);
      font-weight: 700; padding: 0.22rem 0.65rem; border-radius: 8px; font-size: 0.84rem;
    }}
    .done-pill {{ font-size: 0.8rem; color: var(--success); font-weight: 700; }}
    .card h3 {{ margin: 0 0 0.4rem; font-size: 1.12rem; }}
    .card p {{ margin: 0; color: var(--muted); font-size: 0.93rem; }}
    footer {{ text-align: center; color: var(--muted); padding: 2rem 1rem; border-top: 1px solid var(--border); font-size: 0.92rem; }}
  </style>
</head>
<body>
  <div class="topbar">
    <header class="nav">
      <div class="brand">
        <span>{html.escape(cfg['brand'])}</span>
        <span class="brand-tag">{html.escape(cfg['brand_sub'])}</span>
      </div>
      <div style="display:flex;gap:0.55rem;align-items:center;flex-wrap:wrap;">
        <a class="btn" href="{cfg['other_href']}">{html.escape(cfg['other_label'])}</a>
        <a class="btn" href="guide.html">{html.escape(cfg['btn_browse'])}</a>
        <button class="btn" id="themeBtn" type="button">◐ {html.escape(cfg['btn_theme'])}</button>
      </div>
    </header>
  </div>

  <section class="hero">
    <span class="hero-pill">{html.escape(cfg['hero_badge'])}</span>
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
    const savedTheme = localStorage.getItem('agy-howto-theme') || 'light';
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

    for slug, icon, title, path in cfg["extras"]:
        if path.exists():
            content_html = convert_markdown(path.read_text(encoding="utf-8"))
            nav_items.append(
                f'<a class="nav-item" href="#{slug}" data-id="{slug}">'
                f'<span class="nav-icon">{icon}</span><span>{html.escape(title)}</span></a>'
            )
            sections.append(
                f'<section class="doc-section" id="{slug}" data-title="{html.escape(title)}">{content_html}</section>'
            )

    nav_items.append('<div class="nav-divider"></div>')

    for folder, num, icon, title, _ in cfg["modules"]:
        md_path = cfg["src_dir"] / folder / "README.md"
        content_html = convert_markdown(md_path.read_text(encoding="utf-8"))
        nav_items.append(
            f'<a class="nav-item" href="#{folder}" data-id="{folder}">'
            f'<span class="nav-num">{num}</span>'
            f'<span>{html.escape(title)}</span>'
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
    progress_js = cfg["progress_tpl"].replace("{count}", "${count}")

    return f"""<!DOCTYPE html>
<html lang="{cfg['lang']}" dir="{cfg['dir']}" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(cfg['title_guide'])}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    {COMMON_CSS}
    .topbar {{
      position: sticky; top: 0; z-index: 50;
      background: var(--header-bg); backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      padding: 0.7rem 1.4rem;
      display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;
    }}
    .topbar-left {{ display: flex; align-items: center; gap: 0.85rem; }}
    .topbar-right {{ display: flex; align-items: center; gap: 0.55rem; }}
    .mini-progress {{ display: flex; align-items: center; gap: 0.6rem; font-size: 0.84rem; color: var(--muted); }}
    .mini-bar {{ width: 110px; height: 7px; background: var(--surface-2); border-radius: 999px; overflow: hidden; border: 1px solid var(--border); }}
    .mini-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--accent), var(--success)); transition: width 0.25s; }}
    .layout {{ display: grid; grid-template-columns: 310px 1fr; min-height: calc(100vh - 58px); }}
    .sidebar {{
      background: var(--surface); {sidebar_border}
      padding: 1.15rem; position: sticky; top: 58px; height: calc(100vh - 58px); overflow-y: auto;
    }}
    .search-box {{
      width: 100%; padding: 0.6rem 0.85rem; border-radius: 10px;
      border: 1px solid var(--border); background: var(--bg); color: var(--text);
      font-family: inherit; font-size: 0.92rem; margin-bottom: 0.9rem;
    }}
    .search-box:focus {{ outline: 2px solid var(--accent-soft); border-color: var(--accent); }}
    .nav-divider {{ height: 1px; background: var(--border); margin: 0.65rem 0; }}
    .nav-item {{
      display: flex; align-items: center; gap: 0.55rem; padding: 0.55rem 0.75rem;
      border-radius: 10px; color: var(--text); font-size: 0.92rem; margin-bottom: 0.22rem;
      transition: background 0.12s, color 0.12s;
    }}
    .nav-item:hover {{ background: var(--surface-2); text-decoration: none; color: var(--accent); }}
    .nav-item.active {{ background: var(--accent-soft); color: var(--accent); font-weight: 600; text-decoration: none; }}
    .nav-num {{ font-weight: 700; color: var(--accent); min-width: 1.5rem; font-family: "JetBrains Mono", monospace; font-size: 0.85rem; }}
    .nav-icon {{ min-width: 1.5rem; text-align: center; }}
    .nav-check {{ {check_margin} color: var(--success); font-weight: 700; }}
    .content {{ max-width: 960px; width: 100%; min-width: 0; margin: 0 auto; padding: 2rem 2.2rem 5rem; }}
    .doc-section {{ display: none; }}
    .doc-section.active {{ display: block; }}
    .doc-section h1 {{ font-size: 1.95rem; margin-top: 0; line-height: 1.35; }}
    .doc-section h2 {{ margin-top: 2rem; padding-bottom: 0.35rem; border-bottom: 1px solid var(--border); font-size: 1.35rem; }}
    .section-toolbar {{ display: flex; justify-content: flex-end; margin-bottom: 1rem; }}
    table {{
      width: 100%; border-collapse: collapse; margin: 1.3rem 0; background: var(--surface);
      border-radius: 12px; overflow: hidden; border: 1px solid var(--border); box-shadow: 0 2px 10px rgba(0,0,0,0.03);
    }}
    th, td {{ padding: 0.75rem 0.95rem; border-bottom: 1px solid var(--border); text-align: {text_align}; }}
    th {{ background: var(--surface-2); font-weight: 700; }}
    tr:last-child td {{ border-bottom: none; }}
    blockquote {{
      margin: 1.2rem 0; padding: 0.85rem 1.15rem; {blockquote_border}
      background: var(--surface-2); border-radius: 10px; color: var(--text);
    }}
    .mermaid {{
      background: var(--surface); border: 1px solid var(--border); color: var(--text);
      padding: 1.25rem; border-radius: 14px; margin: 1.3rem 0; text-align: center;
      overflow-x: auto; box-shadow: 0 2px 12px rgba(0,0,0,0.04);
    }}
    .mermaid svg {{ max-width: 100%; height: auto; }}
    .pager {{ display: flex; justify-content: space-between; margin-top: 2.8rem; padding-top: 1.3rem; border-top: 1px solid var(--border); }}
    .copy-btn {{
      position: absolute; top: 0.55rem; right: 0.55rem; font-size: 0.78rem;
      padding: 0.25rem 0.6rem; border-radius: 7px; border: 1px solid rgba(255,255,255,0.18);
      background: rgba(255,255,255,0.08); color: #F4EDE4; cursor: pointer; font-family: inherit;
    }}
    .copy-btn:hover {{ background: rgba(255,255,255,0.18); }}
    @media (max-width: 920px) {{
      .layout {{ grid-template-columns: 1fr; }}
      .sidebar {{ position: static; height: auto; border: none; border-bottom: 1px solid var(--border); }}
      .content {{ padding: 1.5rem 1.2rem 4rem; }}
    }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-left">
      <a class="btn" href="index.html">🏠 {html.escape(cfg['home_label'])}</a>
      <span style="font-weight:700;">{html.escape(cfg['brand'])}</span>
    </div>
    <div class="topbar-right">
      <div class="mini-progress">
        <span id="miniLabel">{cfg['progress_tpl'].format(count=0)}</span>
        <div class="mini-bar"><div class="mini-fill" id="miniFill"></div></div>
      </div>
      <a class="btn" href="{cfg['other_guide_href']}">{html.escape(cfg['other_label'])}</a>
      <button class="btn" id="themeBtn" type="button">◐ {html.escape(cfg['btn_theme'])}</button>
    </div>
  </header>

  <div class="layout">
    <aside class="sidebar">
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
    let currentTheme = localStorage.getItem('agy-howto-theme') || 'light';
    htmlEl.setAttribute('data-theme', currentTheme);

    function initMermaid(theme) {{
      if (!window.mermaid) return;
      const isDark = theme === 'dark';
      mermaid.initialize({{
        startOnLoad: false,
        theme: 'base',
        themeVariables: isDark ? {{
          background: '#211D1A',
          primaryColor: '#2E2723',
          primaryTextColor: '#F2ECE4',
          primaryBorderColor: '#E8823A',
          lineColor: '#ACA298',
          secondaryColor: '#2B2521',
          tertiaryColor: '#171412'
        }} : {{
          background: '#FFFFFF',
          primaryColor: '#FAF7F2',
          primaryTextColor: '#231F1D',
          primaryBorderColor: '#C85A17',
          lineColor: '#665E57',
          secondaryColor: '#F3EDE3',
          tertiaryColor: '#FFFFFF'
        }}
      }});
    }}

    function renderActiveMermaid(target) {{
      if (!window.mermaid) return;
      const nodes = document.querySelectorAll('#' + CSS.escape(target) + ' .mermaid');
      nodes.forEach(n => {{
        n.removeAttribute('data-processed');
        n.textContent = n.dataset.src;
      }});
      mermaid.run({{ nodes: Array.from(nodes) }});
    }}

    document.getElementById('themeBtn').onclick = () => {{
      currentTheme = htmlEl.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      htmlEl.setAttribute('data-theme', currentTheme);
      localStorage.setItem('agy-howto-theme', currentTheme);
      initMermaid(currentTheme);
      renderActiveMermaid(currentSection);
    }};

    const order = {order_json};
    let done = JSON.parse(localStorage.getItem('agy-howto-done') || '{{}}');
    let currentSection = '01-slash-commands';

    function syncDoneUI() {{
      let count = 0;
      document.querySelectorAll('.toggle-done').forEach(btn => {{
        const id = btn.dataset.mod;
        const isDone = !!done[id];
        if (isDone) count++;
        btn.textContent = isDone ? {json.dumps(cfg['btn_unmark_done'])} : {json.dumps(cfg['btn_mark_done'])};
        const chk = document.getElementById('chk-' + id);
        if (chk) chk.textContent = isDone ? '✓' : '';
      }});
      document.getElementById('miniFill').style.width = (count * 10) + '%';
      document.getElementById('miniLabel').textContent = `{progress_js}`;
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
      currentSection = target;
      document.querySelectorAll('.doc-section').forEach(s => s.classList.toggle('active', s.id === target));
      document.querySelectorAll('.nav-item').forEach(a => a.classList.toggle('active', a.dataset.id === target));
      const idx = order.indexOf(target);
      document.getElementById('prevBtn').disabled = idx <= 0;
      document.getElementById('nextBtn').disabled = idx >= order.length - 1;
      document.getElementById('prevBtn').onclick = () => {{ if (idx > 0) location.hash = order[idx - 1]; }};
      document.getElementById('nextBtn').onclick = () => {{ if (idx < order.length - 1) location.hash = order[idx + 1]; }};
      window.scrollTo(0, 0);
      renderActiveMermaid(target);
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

    initMermaid(currentTheme);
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
