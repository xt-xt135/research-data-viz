#!/usr/bin/env python3
"""Build a self-contained static documentation site from all repo Markdown.

Also embeds the case-study figures as base64 images so the site is portable
(no external files/CDN needed). Requires the `markdown` package.
"""

import os
import base64
import html
import markdown

REPO = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(REPO, "docs")

DOCS = [
    ("总览", "README.md", "home", None),
    ("通用Skill · SKILL.md", "skills/research-data-viz/SKILL.md", "tool", None),
    ("通用Skill · 需求框架", "skills/research-data-viz/references/requirements-framework.md", "ref", None),
    ("通用Skill · 方法决策", "skills/research-data-viz/references/method-decision-table.md", "ref", None),
    ("通用Skill · 可视化规范", "skills/research-data-viz/references/visualization-standards.md", "ref", None),
    ("通用Skill · 可复现清单", "skills/research-data-viz/references/reproducibility-checklist.md", "ref", None),
    ("领域Skill · SKILL.md", "skills/rice-nue-analysis/SKILL.md", "tool", None),
    ("案例1 · 文献分析报告", "projects/osmads2-reproduction/reports/01_文献分析报告.md", "report", None),
    ("案例1 · 可复现性评估", "projects/osmads2-reproduction/reports/02_可复现性评估.md", "report", None),
    ("案例1 · 可靠性验证V1-V7", "projects/osmads2-reproduction/verification/可靠性验证方案.md", "check", None),
    ("案例2 · 需求分析备忘", "projects/viz-case-study/reports/01_需求分析备忘.md", "report", None),
    ("案例2 · 分析与可视化报告", "projects/viz-case-study/reports/02_分析与可视化报告.md", "report", " FIGURES "),
    ("案例2 · 可复现清单", "projects/viz-case-study/reports/03_可复现清单.md", "check", None),
]

MD = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])


def img_data_uri(path):
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def convert(path):
    with open(os.path.join(REPO, path), encoding="utf-8") as f:
        text = f.read()
    MD.reset()
    return MD.convert(text)


def figures_html():
    fdir = os.path.join(REPO, "projects", "viz-case-study", "figures")
    names = [
        ("fig1_haplotype.png", "Fig. 1 单倍型组成（论文报告值）"),
        ("fig2_population.png", "Fig. 2 定位群体规模"),
        ("fig3_n15.png", "Fig. 3 ¹⁵N 吸收速率（演示数据）"),
        ("fig4_nlevels.png", "Fig. 4 氮水平梯度"),
    ]
    out = ['<div class="fig-grid">']
    for fn, cap in names:
        p = os.path.join(fdir, fn)
        if os.path.exists(p):
            out.append(f'<figure><img src="{img_data_uri(p)}" alt="{html.escape(cap)}">'
                       f'<figcaption>{html.escape(cap)}</figcaption></figure>')
    out.append("</div>")
    return "\n".join(out)


def build():
    nav, sections = [], []
    for i, (label, path, icon, flag) in enumerate(DOCS):
        body = convert(path)
        if flag:
            body += "<h2>出版级可视化成果</h2>" + figures_html()
        sid = f"doc-{i}"
        nav.append(f'<a class="nav-item" href="#{sid}" onclick="setActive(this)">'
                   f'<span class="nav-dot nav-{icon}"></span>{html.escape(label)}</a>')
        sections.append(f'<section class="doc" id="{sid}">'
                        f'<div class="doc-label">{html.escape(path)}</div>'
                        f'<article class="markdown-body">{body}</article></section>')

    page = HTML_TPL.replace("__NAV__", "\n".join(nav))
    page = page.replace("__SECTIONS__", "\n".join(sections))
    page = page.replace("__COUNT__", str(len(DOCS)))
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Built docs/index.html: {len(DOCS)} sections, {len(page)} bytes")


HTML_TPL = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>科研数据分析与可视化工具包 · 文档站</title>
<style>
:root{--bg:#f7f8fa;--panel:#fff;--ink:#1f2329;--muted:#6b7280;--line:#e5e7eb;--accent:#2563eb;--accent-soft:#eff4ff;--code-bg:#f3f4f6}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--ink);line-height:1.75;font-size:15px}
.layout{display:flex;min-height:100vh}
.sidebar{width:270px;flex:0 0 270px;background:var(--panel);border-right:1px solid var(--line);position:sticky;top:0;height:100vh;overflow-y:auto;padding:24px 0}
.brand{padding:0 22px 18px;border-bottom:1px solid var(--line);margin-bottom:12px}
.brand h1{font-size:16px;margin:0 0 6px;font-weight:600}.brand p{margin:8px 0 0;font-size:12px;color:var(--muted)}
.brand a{color:var(--accent);text-decoration:none;font-size:11px;word-break:break-all}
.nav-title{padding:10px 22px 6px;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.nav-item{display:flex;align-items:center;gap:9px;padding:8px 22px;color:var(--ink);text-decoration:none;font-size:13.5px;border-left:3px solid transparent}
.nav-item:hover{background:var(--accent-soft)}.nav-item.active{background:var(--accent-soft);border-left-color:var(--accent);color:var(--accent);font-weight:600}
.nav-dot{width:8px;height:8px;border-radius:50%;flex:0 0 8px;background:var(--muted)}
.nav-home{background:var(--accent)}.nav-tool{background:#16a34a}.nav-ref{background:#0d9488}.nav-report{background:#7c3aed}.nav-check{background:#dc2626}
.main{flex:1;min-width:0;padding-bottom:70px}
.topbar{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.92);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);padding:14px 40px;display:flex;justify-content:space-between;align-items:center}
.topbar .t{font-size:14px;font-weight:600}.topbar .s{font-size:12px;color:var(--muted)}
.wrap{max-width:940px;margin:0 auto;padding:0 40px}
.doc{padding-top:36px;scroll-margin-top:64px}
.doc-label{font-family:ui-monospace,Menlo,monospace;font-size:11.5px;color:var(--muted);background:var(--code-bg);display:inline-block;padding:3px 9px;border-radius:5px;margin-bottom:14px}
.markdown-body{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:26px 30px}
.markdown-body h1{font-size:23px;margin:0 0 16px;padding-bottom:12px;border-bottom:2px solid var(--accent)}
.markdown-body h2{font-size:18px;margin:26px 0 12px;padding-left:11px;border-left:4px solid var(--accent)}
.markdown-body h3{font-size:15.5px;margin:20px 0 8px}
.markdown-body code{background:var(--code-bg);padding:2px 6px;border-radius:4px;font-size:12.5px;font-family:ui-monospace,Menlo,monospace}
.markdown-body pre{background:#1f2937;color:#e5e7eb;padding:16px 18px;border-radius:9px;overflow-x:auto}
.markdown-body pre code{background:transparent;color:inherit;padding:0}
.markdown-body table{border-collapse:collapse;width:100%;margin:14px 0;font-size:13.5px;display:block;overflow-x:auto}
.markdown-body th,.markdown-body td{border:1px solid var(--line);padding:8px 11px;text-align:left;min-width:70px}
.markdown-body th{background:var(--accent-soft)}.markdown-body tr:nth-child(even){background:#fafbfc}
.markdown-body blockquote{margin:14px 0;padding:10px 16px;background:var(--accent-soft);border-left:4px solid var(--accent);color:#374151;border-radius:0 8px 8px 0}
.markdown-body blockquote p{margin:0}
.markdown-body a{color:var(--accent);text-decoration:none}
.fig-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:18px 0}
.fig-grid figure{margin:0;border:1px solid var(--line);border-radius:10px;padding:12px;background:#fff}
.fig-grid img{width:100%;height:auto;display:block}
.fig-grid figcaption{font-size:12px;color:var(--muted);margin-top:8px;text-align:center}
.footer{text-align:center;color:var(--muted);font-size:12px;padding:30px 20px}
.menu-btn{display:none}
@media(max-width:820px){.sidebar{position:fixed;left:-270px;transition:left .2s;z-index:30;box-shadow:2px 0 12px rgba(0,0,0,.1)}.sidebar.open{left:0}.menu-btn{display:inline-block;background:none;border:1px solid var(--line);border-radius:6px;padding:5px 10px;font-size:13px;cursor:pointer}.wrap{padding:0 16px}.topbar{padding:12px 16px}.markdown-body{padding:18px 16px}.fig-grid{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="layout">
<aside class="sidebar" id="sidebar">
<div class="brand"><h1>科研数据分析与可视化工具包</h1><p>2 skills + 2 cases · __COUNT__ 篇文档</p></div>
<div class="nav-title">文档导航</div>
__NAV__
</aside>
<main class="main">
<div class="topbar"><span class="t">Research Data Analysis & Visualization Kit</span>
<span><button class="menu-btn" onclick="toggleMenu()">目录</button> &nbsp;<span class="s">Skills + Case studies</span></span></div>
<div class="wrap">__SECTIONS__<div class="footer">Generated from repo Markdown · 2026</div></div>
</main>
</div>
<script>
function setActive(el){document.querySelectorAll('.nav-item').forEach(n=>n.classList.remove('active'));el.classList.add('active');if(window.innerWidth<=820)document.getElementById('sidebar').classList.remove('open')}
function toggleMenu(){document.getElementById('sidebar').classList.toggle('open')}
window.addEventListener('scroll',()=>{var secs=document.querySelectorAll('.doc'),cur=null;secs.forEach(s=>{if(s.getBoundingClientRect().top<=120)cur=s});if(cur){var id=cur.id;document.querySelectorAll('.nav-item').forEach(n=>n.classList.toggle('active',n.getAttribute('href')==='#'+id))}});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
