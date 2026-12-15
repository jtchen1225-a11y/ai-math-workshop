"""
Shared HTML5 + Inline CSS Design System for AI Math Workshop Online Edition (V1.0).
Strictly follows training-workshop-site-scaffold semantic tokens, mobile UX rules (Section 33),
live workshop projection readability (Section 34), and content fidelity (Section 25).
"""
from urllib.parse import quote

NAV_ITEMS = [
    ("index.html", "總覽首頁"),
    ("deck.html", "41頁授課簡報"),
    ("workshop-flow.html", "240分教學流程"),
    ("prompts.html", "提示詞工具包"),
    ("cases.html", "六組案例與診所"),
    ("assessment.html", "評估與離堂"),
    ("facilitator.html", "導師主控台"),
    ("resources.html", "分時教材下載"),
    ("troubleshooting.html", "離線應急與勘誤"),
]

def res_url(rel_path: str) -> str:
    """Return GitHub-Pages-safe URL-encoded relative path for files inside resources/."""
    parts = rel_path.split("/")
    return "/".join(quote(p) for p in parts)

COMMON_CSS = """
:root {
  --bg: #F4F7F8;
  --bg2: #E8EFF2;
  --surface: #FFFFFF;
  --surface-strong: #E6F4F3;
  --line: #C8D6DC;
  --text: #102533;
  --muted: #4A606D;
  --inverse-text: #FFFFFF;
  --key: #007F83;
  --hi: #C26C27;
  --brand: #153344;
  --tech: #1D6FA5;
  --success: #18754B;
  --warning: #B85D19;
  --danger: #B42318;
}

*, *::before, *::after {
  box-sizing: border-box;
}

html {
  font-size: 16px;
  scroll-behavior: smooth;
  -webkit-text-size-adjust: 100%;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", Arial, sans-serif;
  line-height: 1.7;
}

a {
  color: var(--key);
  text-decoration: underline;
  text-underline-offset: 3px;
}

a:hover {
  color: var(--brand);
}

/* Sticky Top Single-Row Scrollable Navigation (Section 33.1) */
.site-nav {
  position: sticky;
  top: 0;
  z-index: 100;
  background: var(--brand);
  border-bottom: 2px solid var(--key);
  box-shadow: 0 2px 10px rgba(16, 37, 51, 0.12);
}

.nav-container {
  max-width: 1120px;
  margin: 0 auto;
  display: flex;
  flex-wrap: nowrap;
  align-items: center;
  gap: 6px;
  overflow-x: auto;
  overflow-y: hidden;
  white-space: nowrap;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: none;
  padding-inline: 18px;
  scroll-padding-inline: 18px;
}

.nav-container::-webkit-scrollbar {
  display: none;
}

.nav-brand {
  flex-shrink: 0;
  font-weight: 800;
  font-size: 0.95rem;
  color: var(--inverse-text);
  text-decoration: none;
  padding: 10px 12px 10px 0;
  margin-right: 6px;
  border-right: 1px solid rgba(255, 255, 255, 0.2);
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 46px;
}

.nav-brand:hover {
  color: #8FDECF;
}

.nav-link {
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 8px 12px;
  border-radius: 6px;
  color: rgba(255, 255, 255, 0.88);
  text-decoration: none;
  font-size: 0.92rem;
  font-weight: 600;
  transition: background 0.15s ease, color 0.15s ease;
}

.nav-link:hover {
  background: rgba(255, 255, 255, 0.12);
  color: var(--inverse-text);
}

.nav-link.active {
  background: var(--key);
  color: var(--inverse-text);
}

/* Layout Wrappers */
.wrap {
  max-width: 980px;
  margin: 0 auto;
  padding: 0 24px;
}

.wrap-wide {
  max-width: 1120px;
  margin: 0 auto;
  padding: 0 24px;
}

header.hero {
  background: linear-gradient(135deg, var(--brand) 0%, #1B4257 100%);
  color: var(--inverse-text);
  padding: 44px 0 36px;
  border-bottom: 4px solid var(--key);
}

.hero-eyebrow {
  display: inline-block;
  background: rgba(0, 127, 131, 0.35);
  border: 1px solid rgba(143, 222, 207, 0.5);
  color: #C7F5EC;
  font-size: 0.85rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  padding: 4px 12px;
  border-radius: 999px;
  margin-bottom: 12px;
}

header.hero h1 {
  margin: 0 0 12px;
  font-size: 2.1rem;
  line-height: 1.3;
  color: var(--inverse-text);
}

header.hero .lead {
  margin: 0 0 20px;
  font-size: 1.08rem;
  color: #E2EEF3;
  max-width: 780px;
}

.meta-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 14px;
}

.pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 12px;
  border-radius: 6px;
  font-size: 0.88rem;
  font-weight: 600;
  background: rgba(255, 255, 255, 0.12);
  color: var(--inverse-text);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 22px;
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 44px;
  padding: 10px 18px;
  border-radius: 8px;
  font-size: 0.96rem;
  font-weight: 700;
  text-decoration: none;
  cursor: pointer;
  border: 1px solid transparent;
  transition: transform 0.1s ease, opacity 0.15s ease, background 0.15s ease;
  font-family: inherit;
}

.btn:active {
  transform: translateY(1px);
}

.btn-primary {
  background: var(--key);
  color: var(--inverse-text);
}

.btn-primary:hover {
  background: #006669;
  color: var(--inverse-text);
}

.btn-accent {
  background: var(--hi);
  color: var(--inverse-text);
}

.btn-accent:hover {
  background: #A6581B;
  color: var(--inverse-text);
}

.btn-outline-light {
  background: rgba(255, 255, 255, 0.1);
  color: var(--inverse-text);
  border-color: rgba(255, 255, 255, 0.38);
}

.btn-outline-light:hover {
  background: rgba(255, 255, 255, 0.2);
  color: var(--inverse-text);
}

.btn-secondary {
  background: var(--surface);
  color: var(--brand);
  border-color: var(--line);
}

.btn-secondary:hover {
  background: var(--bg2);
  color: var(--brand);
}

.btn-sm {
  min-height: 36px;
  padding: 6px 12px;
  font-size: 0.86rem;
}

/* Sections & Headings */
main {
  padding: 32px 0 56px;
}

section.block {
  margin-bottom: 36px;
}

.section-head {
  margin-bottom: 16px;
}

.section-kicker {
  display: inline-block;
  font-size: 0.82rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--key);
  margin-bottom: 4px;
}

h2 {
  margin: 0 0 8px;
  font-size: 1.5rem;
  line-height: 1.35;
  color: var(--brand);
}

h3 {
  margin: 0 0 8px;
  font-size: 1.16rem;
  line-height: 1.4;
  color: var(--brand);
}

p {
  margin: 0 0 12px;
}

.muted {
  color: var(--muted);
}

/* Reusable Scaffold Components (Section 20) */
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 16px;
}

.grid-2 {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.grid-3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}

.card {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 1px 4px rgba(16, 37, 51, 0.04);
}

.card-strong {
  background: var(--surface-strong);
  border: 1px solid #A8D5D1;
  border-radius: 12px;
  padding: 20px;
}

.time-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: var(--brand);
  color: var(--inverse-text);
  font-size: 0.85rem;
  font-weight: 700;
  padding: 4px 11px;
  border-radius: 6px;
  margin-bottom: 10px;
}

.role-tag {
  display: inline-block;
  font-size: 0.78rem;
  font-weight: 800;
  padding: 2px 8px;
  border-radius: 4px;
  margin-bottom: 6px;
  letter-spacing: 0.03em;
}

.role-facilitator {
  background: #E3EEF5;
  color: var(--tech);
}

.role-participant {
  background: #E6F4F3;
  color: var(--key);
}

.role-restricted {
  background: #FCE8E6;
  color: var(--danger);
}

.two-col {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin: 14px 0;
}

.facilitator-box {
  background: #F3F8FB;
  border: 1px solid #C5D9E8;
  border-left: 4px solid var(--tech);
  border-radius: 8px;
  padding: 16px;
}

.participant-box {
  background: #F2FAF9;
  border: 1px solid #B9DFDC;
  border-left: 4px solid var(--key);
  border-radius: 8px;
  padding: 16px;
}

.out {
  background: #EFFAF5;
  border: 1px solid #B7E1CD;
  border-left: 4px solid var(--success);
  border-radius: 8px;
  padding: 14px 16px;
  margin: 12px 0;
}

.warn {
  background: #FFF6ED;
  border: 1px solid #F2D0B0;
  border-left: 4px solid var(--warning);
  border-radius: 8px;
  padding: 14px 16px;
  margin: 12px 0;
}

.danger-box {
  background: #FDF2F2;
  border: 1px solid #F3C3C0;
  border-left: 4px solid var(--danger);
  border-radius: 8px;
  padding: 14px 16px;
  margin: 12px 0;
}

.check {
  background: var(--surface);
  border: 1px solid var(--line);
  border-left: 4px solid var(--hi);
  border-radius: 8px;
  padding: 14px 16px;
  margin: 12px 0;
}

.prompt {
  background: #102533;
  color: #F4F8FB;
  border-radius: 10px;
  padding: 16px;
  margin: 12px 0;
  position: relative;
}

.prompt pre {
  margin: 0;
  white-space: pre-wrap;
  word-break: break-word;
  font-family: "Noto Sans TC", "Consolas", monospace;
  font-size: 0.94rem;
  line-height: 1.65;
  color: #F4F8FB;
}

.prompt-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
  padding-bottom: 8px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.16);
  font-size: 0.85rem;
  color: #A8C5D6;
}

.copy-btn {
  background: var(--key);
  color: var(--inverse-text);
  border: none;
  border-radius: 6px;
  padding: 6px 12px;
  font-size: 0.84rem;
  font-weight: 700;
  cursor: pointer;
  min-height: 36px;
  font-family: inherit;
}

.copy-btn:hover {
  background: #00999E;
}

.tools {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 10px 0;
}

.tool-tag {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  background: var(--bg2);
  color: var(--brand);
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 4px 10px;
  font-size: 0.84rem;
  font-weight: 600;
  text-decoration: none;
}

a.tool-tag:hover {
  background: var(--surface-strong);
  border-color: var(--key);
  color: var(--key);
}

/* Training Flow Map (Section 9C & 33.4) */
.flow-map {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 10px;
  margin: 16px 0;
}

.flow-step {
  background: var(--surface);
  border: 1px solid var(--line);
  border-top: 4px solid var(--key);
  border-radius: 10px;
  padding: 14px 12px;
  position: relative;
}

.flow-step .step-num {
  font-size: 0.78rem;
  font-weight: 800;
  color: var(--key);
  display: block;
  margin-bottom: 4px;
}

.flow-step .step-title {
  font-weight: 800;
  font-size: 0.98rem;
  color: var(--brand);
  margin-bottom: 4px;
}

.flow-step .step-desc {
  font-size: 0.84rem;
  color: var(--muted);
  margin: 0;
}

/* Individually Scannable Checklist (Section 33.5) */
.checklist {
  display: grid;
  gap: 10px;
  margin: 12px 0;
}

.check-item {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 12px 14px;
}

.check-item input[type="checkbox"] {
  width: 20px;
  height: 20px;
  margin-top: 3px;
  accent-color: var(--key);
  flex-shrink: 0;
  cursor: pointer;
}

.check-mark {
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--surface-strong);
  color: var(--key);
  font-weight: 800;
  font-size: 0.82rem;
  margin-top: 2px;
}

.check-body strong {
  display: block;
  color: var(--brand);
  font-size: 0.98rem;
  margin-bottom: 2px;
}

.check-body span {
  display: block;
  color: var(--muted);
  font-size: 0.9rem;
}

/* Tables (Section 21) */
.tw {
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  border: 1px solid var(--line);
  border-radius: 10px;
  background: var(--surface);
  margin: 12px 0;
}

table {
  width: 100%;
  min-width: 580px;
  border-collapse: collapse;
  font-size: 0.93rem;
}

th, td {
  padding: 11px 14px;
  text-align: left;
  border-bottom: 1px solid var(--line);
  vertical-align: top;
}

th {
  background: var(--bg2);
  color: var(--brand);
  font-weight: 800;
  font-size: 0.88rem;
}

tr:last-child td {
  border-bottom: none;
}

/* Collapsible Anti-Spoiler / Facilitator Gate Drawers */
details.gate {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 10px;
  margin: 12px 0;
  overflow: hidden;
}

details.gate.restricted {
  border-color: #E5B9B5;
}

details.gate summary {
  padding: 13px 16px;
  font-weight: 700;
  color: var(--brand);
  background: var(--bg2);
  cursor: pointer;
  list-style: none;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  min-height: 46px;
}

details.gate.restricted summary {
  background: #FDF2F2;
  color: #8C1D13;
}

details.gate summary::-webkit-details-marker {
  display: none;
}

details.gate summary::after {
  content: "展開 ▾";
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--key);
  flex-shrink: 0;
}

details.gate.restricted summary::after {
  color: var(--danger);
}

details.gate[open] summary::after {
  content: "收合 ▴";
}

details.gate .gate-body {
  padding: 16px;
  border-top: 1px solid var(--line);
}

ul.clean-list, ol.clean-list {
  margin: 6px 0;
  padding-left: 20px;
}

ul.clean-list li, ol.clean-list li {
  margin-bottom: 6px;
}

/* Footer (Section 33.7) */
footer.site-footer {
  background: var(--brand);
  color: rgba(255, 255, 255, 0.88);
  padding: 28px 0;
  border-top: 3px solid var(--key);
  font-size: 0.9rem;
}

footer.site-footer a {
  color: #8FDECF;
}

footer.site-footer .footer-meta {
  font-size: 0.82rem;
  color: rgba(255, 255, 255, 0.65);
  margin-top: 8px;
}

/* Tablet & Mobile Responsive Rules (Section 33) */
@media (max-width: 900px) {
  .flow-map {
    grid-template-columns: repeat(2, 1fr);
  }
  .grid-3 {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 640px) {
  .wrap, .wrap-wide {
    padding-inline: 18px;
  }
  header.hero {
    padding: 32px 0 26px;
  }
  header.hero h1 {
    font-size: 1.65rem;
  }
  h2 {
    font-size: 1.32rem;
  }
  .grid, .grid-2, .grid-3, .two-col, .flow-map {
    grid-template-columns: 1fr !important;
  }
  .hero-actions .btn {
    width: 100%;
  }
  /* Mobile Nested Card Flattening Rule (Section 33.10) */
  .card .facilitator-box,
  .card .participant-box,
  .card .out,
  .card .warn,
  .card .check,
  .card .danger-box,
  .gate-body .card,
  .gate-body .facilitator-box,
  .gate-body .participant-box {
    border-top: none;
    border-right: none;
    border-bottom: none;
    border-radius: 0;
    padding: 10px 0 10px 12px;
    box-shadow: none;
  }
}

@media print {
  .site-nav, .hero-actions, .no-print {
    display: none !important;
  }
  body {
    background: #FFFFFF;
  }
  .card, details.gate {
    break-inside: avoid;
  }
}
"""

COMMON_JS = """
function copyTextFromId(elId, btn) {
  var el = document.getElementById(elId);
  if (!el) return;
  var txt = el.innerText || el.textContent;
  navigator.clipboard.writeText(txt).then(function() {
    var old = btn.innerText;
    btn.innerText = "✓ 已複製";
    setTimeout(function() { btn.innerText = old; }, 1800);
  });
}
"""

def render_page(active_file: str, page_title: str, hero_html: str, main_html: str, extra_css: str = "", extra_js: str = "", wide: bool = False) -> str:
    nav_links = []
    for href, label in NAV_ITEMS:
        cls = "nav-link active" if href == active_file else "nav-link"
        aria = ' aria-current="page"' if href == active_file else ""
        nav_links.append(f'<a class="{cls}" href="{href}"{aria}>{label}</a>')
    nav_html = "\n      ".join(nav_links)
    wrap_cls = "wrap-wide" if wide else "wrap"

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{page_title}｜AI 助教：中學數學教師工作坊 V1.0</title>
  <style>{COMMON_CSS}
{extra_css}
  </style>
</head>
<body>
  <nav class="site-nav" aria-label="主導覽列">
    <div class="nav-container">
      <a class="nav-brand" href="index.html">📐 AI 助教・中學數學工作坊</a>
      {nav_html}
    </div>
  </nav>

  <header class="hero">
    <div class="{wrap_cls}">
      {hero_html}
    </div>
  </header>

  <main>
    <div class="{wrap_cls}">
      {main_html}
    </div>
  </main>

  <footer class="site-footer">
    <div class="{wrap_cls}">
      <div><strong>AI 助教：中學數學課程設計與教學實踐（V1.0 線上工作坊版）</strong></div>
      <div>配套 41 頁導師授課簡報 · 240 分鐘（225 分鐘教學＋15 分鐘休息） · 30 位教師／6 組協作 · 免費 AI 平台適用</div>
      <div class="footer-meta">權威來源：AI助教_中學數學教師工作坊_V1.0_正式發行包（已整合 04 版本驗收報告及跨文件勘誤 E01–E06 口徑；所有模擬作答與初稿僅供教學演練，不含真實學生個資；未經人工數學核查之內容不得直接投入課堂）。</div>
    </div>
  </footer>

  <script>{COMMON_JS}
{extra_js}
  </script>
</body>
</html>
"""
