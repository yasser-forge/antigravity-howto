#!/usr/bin/env python3
"""Build the interactive bilingual Google Antigravity-inspired website."""

from __future__ import annotations

import html
import json
import re
import shutil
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
        "brand": "Antigravity How-To",
        "brand_sub": "agy",
        "title_index": "دليل Antigravity العملي — antigravity-howto",
        "title_guide": "القارئ التفاعلي — دليل Antigravity العملي",
        "hero_badge": "بيئة Google Antigravity • 10 وحدات • عربي وإنجليزي",
        "hero_h1": "أتقن Google Antigravity (<code>agy</code>) من الداخل",
        "hero_p": "دليل عملي تفاعلي مستوحى من بيئة Antigravity: أوامر الـ Slash، القواعد، المهارات، الأسراب، MCP، الخطافات، الأتمتة، وPython SDK.",
        "btn_browse": "فتح القارئ التفاعلي",
        "btn_theme": "المظهر",
        "btn_start": "ابدأ من الوحدة 01",
        "btn_quickref": "المرجع السريع",
        "btn_epub": "تحميل EPUB",
        "progress_tpl": "تقدّمك: {count} من 10 وحدات",
        "done_badge": "✓ مكتملة",
        "btn_mark_done": "تحديد كمكتملة",
        "btn_unmark_done": "✓ مكتملة (إلغاء)",
        "home_label": "الرئيسية",
        "search_ph": "ابحث في الوحدات... (اضغط /)",
        "prev_btn": "→ السابق",
        "next_btn": "التالي ←",
        "copy_btn": "نسخ",
        "copied_btn": "تم النسخ ✓",
        "footer": "antigravity-howto — مفتوح المصدر تحت رخصة MIT",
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
        "brand": "Antigravity How-To",
        "brand_sub": "agy",
        "title_index": "Practical Antigravity Guide — antigravity-howto",
        "title_guide": "Interactive Reader — antigravity-howto",
        "hero_badge": "Google Antigravity Environment • 10 Modules • Bilingual",
        "hero_h1": "Master Google Antigravity (<code>agy</code>) from the Inside",
        "hero_p": "An interactive guide inspired by the Antigravity workspace: slash commands, rules, skills, swarms, MCP servers, hooks, automation, and Python SDK.",
        "btn_browse": "Open Reader",
        "btn_theme": "Theme",
        "btn_start": "Start Module 01",
        "btn_quickref": "Quick Reference",
        "btn_epub": "Download EPUB",
        "progress_tpl": "Progress: {count} of 10 modules",
        "done_badge": "✓ Done",
        "btn_mark_done": "Mark Complete",
        "btn_unmark_done": "✓ Completed (Undo)",
        "home_label": "Home",
        "search_ph": "Search modules... (press /)",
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
  /* Antigravity Daylight */
  --bg: #F8FAFC;
  --surface: rgba(255, 255, 255, 0.88);
  --surface-solid: #FFFFFF;
  --surface-2: #F1F5F9;
  --header-bg: rgba(248, 250, 252, 0.78);
  --text: #0F172A;
  --muted: #475569;
  --accent: #1A73E8;
  --accent-2: #6366F1;
  --accent-3: #0EA5E9;
  --accent-soft: rgba(26, 115, 232, 0.10);
  --border: rgba(15, 23, 42, 0.10);
  --code-bg: #0F172A;
  --code-inline-bg: #EFF6FF;
  --code-inline-fg: #1D4ED8;
  --success: #10B981;
  --shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
  --glow: radial-gradient(600px circle at var(--mx, 50%) var(--my, 50%), rgba(26, 115, 232, 0.10), transparent 45%);
}
html[data-theme="dark"] {
  /* Antigravity Orbit (Deep Space) */
  --bg: #080B12;
  --surface: rgba(17, 23, 38, 0.78);
  --surface-solid: #111726;
  --surface-2: #192238;
  --header-bg: rgba(8, 11, 18, 0.78);
  --text: #F1F5F9;
  --muted: #94A3B8;
  --accent: #60A5FA;
  --accent-2: #818CF8;
  --accent-3: #38BDF8;
  --accent-soft: rgba(96, 165, 250, 0.14);
  --border: rgba(148, 163, 184, 0.15);
  --code-bg: #05070C;
  --code-inline-bg: rgba(56, 189, 248, 0.12);
  --code-inline-fg: #7DD3FC;
  --success: #34D399;
  --shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
  --glow: radial-gradient(600px circle at var(--mx, 50%) var(--my, 50%), rgba(96, 165, 250, 0.16), transparent 45%);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "IBM Plex Sans Arabic", "Inter", system-ui, -apple-system, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.78;
  -webkit-font-smoothing: antialiased;
  overflow-x: hidden;
}
/* Ambient Antigravity Particle Canvas + Aurora Mesh */
#agy-canvas {
  position: fixed; inset: 0; width: 100%; height: 100%;
  pointer-events: none; z-index: 0;
}
.aurora-bg {
  position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background:
    radial-gradient(ellipse 65% 45% at 20% 0%, rgba(26, 115, 232, 0.11), transparent 70%),
    radial-gradient(ellipse 55% 40% at 85% 15%, rgba(99, 102, 241, 0.10), transparent 70%),
    radial-gradient(ellipse 50% 40% at 50% 100%, rgba(14, 165, 233, 0.08), transparent 70%);
}
.page-layer { position: relative; z-index: 1; }
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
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
  color: #E2E8F0;
  padding: 1.15rem 1.25rem;
  border-radius: 14px;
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
  padding: 0.52rem 1.15rem;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--surface);
  backdrop-filter: blur(8px);
  color: var(--text);
  font-weight: 600;
  font-size: 0.9rem;
  cursor: pointer;
  font-family: inherit;
  transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), background 0.15s, border-color 0.15s, box-shadow 0.22s;
}
.btn:hover {
  transform: translateY(-2px);
  background: var(--surface-2);
  border-color: var(--accent);
  text-decoration: none;
  box-shadow: 0 6px 18px rgba(26, 115, 232, 0.14);
}
.btn:active { transform: translateY(0) scale(0.98); }
.btn-primary {
  background: linear-gradient(135deg, var(--accent), var(--accent-2));
  color: #FFFFFF;
  border-color: transparent;
}
.btn-primary:hover {
  color: #FFFFFF;
  border-color: transparent;
  box-shadow: 0 8px 24px rgba(99, 102, 241, 0.32);
}
.agy-orb {
  width: 10px; height: 10px; border-radius: 50%;
  background: linear-gradient(135deg, var(--accent-3), var(--accent-2));
  box-shadow: 0 0 12px var(--accent);
  animation: agyFloat 3.4s ease-in-out infinite;
}
@keyframes agyFloat {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-4px); }
}
@keyframes agyReveal {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
@media (prefers-reduced-motion: reduce) {
  .agy-orb, .card, .btn, .doc-section.active { animation: none !important; transition: none !important; }
}
/* Pygments syntax tinting */
.highlight .k, .highlight .kd, .highlight .kn { color: #93C5FD; font-weight: 600; }
.highlight .s, .highlight .s1, .highlight .s2 { color: #6EE7B7; }
.highlight .c, .highlight .c1, .highlight .cm { color: #64748B; font-style: italic; }
.highlight .nf, .highlight .nc { color: #C4B5FD; }
.highlight .mi, .highlight .mf { color: #FCD34D; }
"""

PARTICLE_JS = """
(function() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const canvas = document.getElementById('agy-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  let w = canvas.width = window.innerWidth;
  let h = canvas.height = window.innerHeight;
  let mouse = { x: -999, y: -999 };
  window.addEventListener('resize', () => {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
  });
  window.addEventListener('mousemove', e => { mouse.x = e.clientX; mouse.y = e.clientY; });
  const colors = ['#4285F4', '#6366F1', '#38BDF8', '#34A853'];
  const dots = Array.from({ length: 34 }, (_, i) => ({
    x: Math.random() * w,
    y: Math.random() * h,
    r: 1.4 + Math.random() * 2.1,
    vy: -(0.18 + Math.random() * 0.35),
    vx: (Math.random() - 0.5) * 0.22,
    c: colors[i % colors.length],
    a: 0.22 + Math.random() * 0.35
  }));
  function tick() {
    ctx.clearRect(0, 0, w, h);
    for (const d of dots) {
      const dx = d.x - mouse.x, dy = d.y - mouse.y;
      const dist = Math.hypot(dx, dy);
      if (dist < 110 && dist > 1) {
        d.x += (dx / dist) * 0.8;
        d.y += (dy / dist) * 0.8;
      }
      d.x += d.vx; d.y += d.vy;
      if (d.y < -10) { d.y = h + 10; d.x = Math.random() * w; }
      if (d.x < -10) d.x = w + 10;
      if (d.x > w + 10) d.x = -10;
      ctx.beginPath();
      ctx.arc(d.x, d.y, d.r, 0, Math.PI * 2);
      ctx.fillStyle = d.c;
      ctx.globalAlpha = d.a;
      ctx.fill();
    }
    ctx.globalAlpha = 1;
    requestAnimationFrame(tick);
  }
  tick();
})();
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
<html lang="{cfg['lang']}" dir="{cfg['dir']}" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(cfg['title_index'])}</title>
  <link rel="icon" type="image/svg+xml" href="logo.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    {COMMON_CSS}
    .topbar {{
      position: sticky; top: 0; z-index: 40;
      background: var(--header-bg); backdrop-filter: blur(16px);
      border-bottom: 1px solid var(--border);
    }}
    .nav {{
      max-width: 1180px; margin: 0 auto; padding: 0.85rem 1.5rem;
      display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;
    }}
    .brand {{ font-weight: 700; font-size: 1.08rem; display: flex; align-items: center; gap: 0.65rem; color: var(--text); }}
    .brand-tag {{ font-size: 0.76rem; color: var(--accent); font-family: "JetBrains Mono", monospace; background: var(--accent-soft); padding: 0.14rem 0.55rem; border-radius: 999px; }}
    .hero {{
      max-width: 1180px; margin: 2rem auto 2.5rem; padding: 3.2rem 1.8rem;
      background: var(--surface); backdrop-filter: blur(16px);
      border: 1px solid var(--border); border-radius: 26px;
      text-align: center; box-shadow: var(--shadow);
      animation: agyReveal 0.45s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .hero-pill {{
      display: inline-flex; align-items: center; gap: 0.45rem; padding: 0.3rem 0.9rem; border-radius: 999px;
      background: var(--accent-soft); color: var(--accent); font-weight: 600; font-size: 0.84rem; margin-bottom: 1.1rem;
    }}
    .hero h1 {{ font-size: clamp(1.9rem, 4vw, 2.95rem); margin: 0 0 0.85rem; line-height: 1.28; }}
    .hero p {{ color: var(--muted); max-width: 720px; margin: 0 auto 1.75rem; font-size: 1.06rem; }}
    .actions {{ display: flex; justify-content: center; flex-wrap: wrap; gap: 0.8rem; }}
    .progress-bar-wrap {{
      max-width: 480px; margin: 1.8rem auto 0; background: var(--surface-2);
      border-radius: 999px; height: 8px; overflow: hidden; border: 1px solid var(--border);
    }}
    .progress-bar-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--accent-3), var(--accent-2), var(--success)); transition: width 0.35s cubic-bezier(0.22, 1, 0.36, 1); }}
    .progress-label {{ font-size: 0.88rem; color: var(--muted); margin-top: 0.55rem; font-weight: 500; }}
    .grid {{
      max-width: 1180px; margin: 0 auto 4rem; padding: 0 1.5rem;
      display: grid; grid-template-columns: repeat(auto-fill, minmax(290px, 1fr)); gap: 1.2rem;
    }}
    .card {{
      position: relative; display: block; background: var(--surface); backdrop-filter: blur(12px);
      border: 1px solid var(--border); border-radius: 20px; padding: 1.35rem; color: var(--text);
      box-shadow: var(--shadow); overflow: hidden;
      transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.2s, box-shadow 0.25s;
    }}
    .card::before {{
      content: ""; position: absolute; inset: 0; background: var(--glow); opacity: 0; transition: opacity 0.25s; pointer-events: none;
    }}
    .card:hover {{ transform: translateY(-6px); border-color: var(--accent); text-decoration: none; box-shadow: 0 18px 38px rgba(26, 115, 232, 0.16); }}
    .card:hover::before {{ opacity: 1; }}
    .card-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem; }}
    .badge {{
      background: var(--accent-soft); color: var(--accent);
      font-weight: 700; padding: 0.24rem 0.7rem; border-radius: 999px; font-size: 0.84rem;
    }}
    .done-pill {{ font-size: 0.8rem; color: var(--success); font-weight: 700; }}
    .card h3 {{ margin: 0 0 0.4rem; font-size: 1.12rem; }}
    .card p {{ margin: 0; color: var(--muted); font-size: 0.93rem; }}
    footer {{ text-align: center; color: var(--muted); padding: 2rem 1rem; border-top: 1px solid var(--border); font-size: 0.92rem; }}
  </style>
</head>
<body>
  <div class="aurora-bg"></div>
  <canvas id="agy-canvas"></canvas>
  <div class="page-layer">
    <div class="topbar">
      <header class="nav">
        <div class="brand">
          <span class="agy-orb"></span>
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
      <span class="hero-pill"><span class="agy-orb" style="width:7px;height:7px;"></span> {html.escape(cfg['hero_badge'])}</span>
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
  </div>

  <script>
    {PARTICLE_JS}
    const htmlEl = document.documentElement;
    const savedTheme = localStorage.getItem('agy-howto-theme') || 'dark';
    htmlEl.setAttribute('data-theme', savedTheme);
    document.getElementById('themeBtn').onclick = () => {{
      const next = htmlEl.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      htmlEl.setAttribute('data-theme', next);
      localStorage.setItem('agy-howto-theme', next);
    }};
    document.querySelectorAll('.card').forEach(card => {{
      card.addEventListener('mousemove', e => {{
        const r = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        card.style.setProperty('--my', (e.clientY - r.top) + 'px');
      }});
    }});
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
<html lang="{cfg['lang']}" dir="{cfg['dir']}" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(cfg['title_guide'])}</title>
  <link rel="icon" type="image/svg+xml" href="logo.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    {COMMON_CSS}
    .topbar {{
      position: sticky; top: 0; z-index: 50;
      background: var(--header-bg); backdrop-filter: blur(16px);
      border-bottom: 1px solid var(--border);
      padding: 0.7rem 1.4rem;
      display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;
    }}
    .topbar-left {{ display: flex; align-items: center; gap: 0.85rem; }}
    .topbar-right {{ display: flex; align-items: center; gap: 0.55rem; }}
    .mini-progress {{ display: flex; align-items: center; gap: 0.6rem; font-size: 0.84rem; color: var(--muted); }}
    .mini-bar {{ width: 110px; height: 7px; background: var(--surface-2); border-radius: 999px; overflow: hidden; border: 1px solid var(--border); }}
    .mini-fill {{ height: 100%; width: 0%; background: linear-gradient(90deg, var(--accent-3), var(--accent-2), var(--success)); transition: width 0.3s cubic-bezier(0.22, 1, 0.36, 1); }}
    .layout {{ display: grid; grid-template-columns: 310px 1fr; min-height: calc(100vh - 58px); }}
    .sidebar {{
      background: var(--surface); backdrop-filter: blur(14px); {sidebar_border}
      padding: 1.15rem; position: sticky; top: 58px; height: calc(100vh - 58px); overflow-y: auto;
    }}
    .search-box {{
      width: 100%; padding: 0.6rem 0.9rem; border-radius: 999px;
      border: 1px solid var(--border); background: var(--bg); color: var(--text);
      font-family: inherit; font-size: 0.9rem; margin-bottom: 0.9rem;
    }}
    .search-box:focus {{ outline: 2px solid var(--accent-soft); border-color: var(--accent); }}
    .nav-divider {{ height: 1px; background: var(--border); margin: 0.65rem 0; }}
    .nav-item {{
      display: flex; align-items: center; gap: 0.55rem; padding: 0.55rem 0.78rem;
      border-radius: 12px; color: var(--text); font-size: 0.92rem; margin-bottom: 0.22rem;
      transition: transform 0.15s, background 0.12s, color 0.12s;
    }}
    .nav-item:hover {{ background: var(--surface-2); text-decoration: none; color: var(--accent); transform: translateX({ '-3px' if is_rtl else '3px' }); }}
    .nav-item.active {{ background: var(--accent-soft); color: var(--accent); font-weight: 600; text-decoration: none; }}
    .nav-num {{ font-weight: 700; color: var(--accent); min-width: 1.5rem; font-family: "JetBrains Mono", monospace; font-size: 0.85rem; }}
    .nav-icon {{ min-width: 1.5rem; text-align: center; }}
    .nav-check {{ {check_margin} color: var(--success); font-weight: 700; }}
    .content {{ max-width: 960px; width: 100%; min-width: 0; margin: 0 auto; padding: 2rem 2.2rem 5rem; }}
    .doc-section {{ display: none; }}
    .doc-section.active {{ display: block; animation: agyReveal 0.32s cubic-bezier(0.22, 1, 0.36, 1); }}
    .doc-section h1 {{ font-size: 1.95rem; margin-top: 0; line-height: 1.35; }}
    .doc-section h2 {{ margin-top: 2rem; padding-bottom: 0.35rem; border-bottom: 1px solid var(--border); font-size: 1.35rem; }}
    .section-toolbar {{ display: flex; justify-content: flex-end; margin-bottom: 1rem; }}
    table {{
      width: 100%; border-collapse: collapse; margin: 1.3rem 0; background: var(--surface);
      backdrop-filter: blur(10px); border-radius: 14px; overflow: hidden; border: 1px solid var(--border); box-shadow: var(--shadow);
    }}
    th, td {{ padding: 0.75rem 0.95rem; border-bottom: 1px solid var(--border); text-align: {text_align}; }}
    th {{ background: var(--surface-2); font-weight: 700; }}
    tr:last-child td {{ border-bottom: none; }}
    blockquote {{
      margin: 1.2rem 0; padding: 0.85rem 1.15rem; {blockquote_border}
      background: var(--surface); backdrop-filter: blur(8px); border-radius: 12px; color: var(--text);
    }}
    .mermaid {{
      background: var(--surface); backdrop-filter: blur(10px); border: 1px solid var(--border); color: var(--text);
      padding: 1.25rem; border-radius: 16px; margin: 1.3rem 0; text-align: center;
      overflow-x: auto; box-shadow: var(--shadow);
    }}
    .mermaid svg {{ max-width: 100%; height: auto; }}
    .pager {{ display: flex; justify-content: space-between; margin-top: 2.8rem; padding-top: 1.3rem; border-top: 1px solid var(--border); }}
    .copy-btn {{
      position: absolute; top: 0.55rem; right: 0.55rem; font-size: 0.78rem;
      padding: 0.25rem 0.65rem; border-radius: 999px; border: 1px solid rgba(255,255,255,0.18);
      background: rgba(255,255,255,0.08); color: #F1F5F9; cursor: pointer; font-family: inherit;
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
  <div class="aurora-bg"></div>
  <canvas id="agy-canvas"></canvas>
  <div class="page-layer">
    <header class="topbar">
      <div class="topbar-left">
        <a class="btn" href="index.html">🏠 {html.escape(cfg['home_label'])}</a>
        <span class="agy-orb"></span>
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
  </div>

  <script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
  <script>
    {PARTICLE_JS}
    const htmlEl = document.documentElement;
    let currentTheme = localStorage.getItem('agy-howto-theme') || 'dark';
    htmlEl.setAttribute('data-theme', currentTheme);

    function initMermaid(theme) {{
      if (!window.mermaid) return;
      const isDark = theme === 'dark';
      mermaid.initialize({{
        startOnLoad: false,
        theme: 'base',
        themeVariables: isDark ? {{
          background: '#111726',
          primaryColor: '#192238',
          primaryTextColor: '#F1F5F9',
          primaryBorderColor: '#60A5FA',
          lineColor: '#94A3B8',
          secondaryColor: '#1E293B',
          tertiaryColor: '#080B12'
        }} : {{
          background: '#FFFFFF',
          primaryColor: '#EFF6FF',
          primaryTextColor: '#0F172A',
          primaryBorderColor: '#1A73E8',
          lineColor: '#475569',
          secondaryColor: '#F1F5F9',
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

    const searchBox = document.getElementById('searchBox');
    searchBox.addEventListener('input', (e) => {{
      const q = e.target.value.trim().toLowerCase();
      document.querySelectorAll('.nav-item').forEach(a => {{
        const sec = document.getElementById(a.dataset.id);
        const match = !q || a.textContent.toLowerCase().includes(q) || (sec && sec.textContent.toLowerCase().includes(q));
        a.style.display = match ? 'flex' : 'none';
      }});
    }});

    /* Keyboard shortcuts: / to search, Esc to clear */
    document.addEventListener('keydown', (e) => {{
      if (e.key === '/' && document.activeElement !== searchBox) {{
        e.preventDefault();
        searchBox.focus();
      }} else if (e.key === 'Escape' && document.activeElement === searchBox) {{
        searchBox.value = '';
        searchBox.dispatchEvent(new Event('input'));
        searchBox.blur();
      }}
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
    logo_src = ROOT / "assets" / "logo.svg"
    for lang, cfg in LANG_CONFIG.items():
        out_dir: Path = cfg["out_dir"]
        out_dir.mkdir(parents=True, exist_ok=True)
        if logo_src.exists():
            shutil.copy2(logo_src, out_dir / "logo.svg")
        (out_dir / "index.html").write_text(build_index_html(cfg), encoding="utf-8")
        (out_dir / "guide.html").write_text(build_guide_html(cfg), encoding="utf-8")
        print(f"Built {lang} website in {out_dir}")


if __name__ == "__main__":
    main()
