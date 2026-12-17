# -*- coding: utf-8 -*-
"""AshenFlame Foundry 官方文档站生成器（零第三方依赖）。

用法：
    python build.py

读取同目录 content.py（本地功能与全局报错内容）、data/web_tools.json（从源码提取的在线工具），
在仓库根目录生成静态 HTML、search.json、sitemap.xml、robots.txt、llms.txt。
"""
import html
import json
import os
import re
import shutil
from pathlib import Path

from content import CATEGORIES, TOOLS, GLOBAL_ERRORS

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://151shi23.github.io/AshenFlameFoundry-Docs"
REPO_URL = "https://github.com/151shi23/AshenFlameFoundry-Docs"
MAIN_REPO_URL = "https://github.com/151shi23/AshenFlameFoundry"
SITE_NAME = "AshenFlame Foundry 官方文档"
VERSION_LABEL = "v5.61+"

CAT_BY_ID = {c["id"]: c for c in CATEGORIES}
TOOL_BY_SLUG = {t["slug"]: t for t in TOOLS}
TOOLS_BY_CAT = {c["id"]: [t for t in TOOLS if t["cat"] == c["id"]] for c in CATEGORIES}

WEB = json.loads((ROOT / "data" / "web_tools.json").read_text(encoding="utf-8"))
WEB_CATS = [{"id": c[0], "name": c[1], "desc": c[2]} for c in WEB["cats"]]
WEB_SITES = [{"title": r[0], "desc": r[1], "url": r[2], "tags": r[3], "cat": r[4] if len(r) > 4 else ""} for r in WEB["web"]]

CONTRIBUTORS = [
    {"name": "151shi23", "role": "主开发", "note": "移植（桌面版 Mineways → 安卓）、全部实现与维护，个人项目，不属于任何团队或组织。",
     "url": "https://github.com/151shi23"},
    {"name": "AshenFlame·赤犹", "role": "贡献者 · 测试", "note": "测试反馈：找出导出选项失效、3D 预览、0 方块、玻璃漏导、维度错误、选择器三态等多个问题并给出可复现现象与日志。",
     "url": "https://github.com/151shi23/AshenFlameFoundry"},
    {"name": "AshenFlame·ZERO寂零", "role": "贡献者 · 策划与新功能建议", "note": "功能取舍与优先级、方向提案，不少工具入口与改进建议最初来自他的提案。",
     "url": "https://github.com/ZEROJILING"},
    {"name": "WINDQI", "role": "贡献者 · 界面与主题", "note": "浅色主题、Google Sans 字体、设计令牌与连续曲率圆角（PR #1）。",
     "url": "https://github.com/151shi23/AshenFlameFoundry/pulls"},
]

ICON = {
    "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5l2.4 6.1 6.1 2.4-6.1 2.4L12 19.5l-2.4-6.1L3.5 11l6.1-2.4z"/></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "theme": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>',
}


def first_sentence(s, limit=110):
    s = strip_tags(s)
    for sep in ("。", "；"):
        i = s.find(sep)
        if 0 < i <= limit:
            return s[:i + 1]
    return s if len(s) <= limit else s[:limit] + "…"


def first_sentence(s, limit=110):
    s = strip_tags(s)
    for sep in ("。", "；"):
        i = s.find(sep)
        if 0 < i <= limit:
            return s[:i + 1]
    return s if len(s) <= limit else s[:limit] + "…"


def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return html.unescape(re.sub(r"\s+", " ", s)).strip()


def esc(s):
    return html.escape(s or "", quote=True)


def slug_url(path):
    return f"{SITE_URL}/{path}"


# ─────────────────────────────────────────────────────────── 导航

def build_sidebar(prefix, active):
    out = [f'<aside class="sidebar" aria-label="文档导航">']
    out.append(f'<nav><div class="side-group"><div class="side-title">开始</div>')
    for href, label in [("index.html", "文档首页"), ("getting-started.html", "快速开始"), ("troubleshooting.html", "报错与故障排查"), ("contribute.html", "贡献指南")]:
        cls = ' class="active"' if active == href else ''
        out.append(f'<a href="{prefix}{href}"{cls}>{label}</a>')
    out.append("</div>")

    out.append('<div class="side-group"><div class="side-title">本地功能</div>')
    out.append(f'<a href="{prefix}tools/index.html"{" class=active" if active == "tools/index.html" else ""}>全部本地功能</a>')
    for cat in CATEGORIES:
        active_in_cat = any(active == f"tools/{t['slug']}.html" for t in TOOLS_BY_CAT[cat["id"]])
        out.append(f'<details class="side-group"{" open" if active_in_cat else ""} style="margin-bottom:6px">')
        out.append(f'<summary>{esc(cat["name"])} <span style="font-weight:500">{len(TOOLS_BY_CAT[cat["id"]])}</span></summary>')
        out.append('<div class="sub">')
        for t in TOOLS_BY_CAT[cat["id"]]:
            href = f"tools/{t['slug']}.html"
            cls = ' class="active"' if active == href else ''
            out.append(f'<a href="{prefix}{href}"{cls}>{esc(t["name"])}</a>')
        out.append("</div></details>")
    out.append("</div>")

    out.append('<div class="side-group"><div class="side-title">在线工具</div>')
    out.append(f'<a href="{prefix}online/index.html"{" class=active" if active == "online/index.html" else ""}>在线工具总览</a>')
    for c in WEB_CATS:
        href = f"online/{c['id']}.html"
        cls = ' class="active"' if active == href else ''
        out.append(f'<a href="{prefix}{href}"{cls}>{esc(c["name"])}</a>')
    out.append("</div></nav></aside>")
    return "\n".join(out)


def page_shell(title, desc, rel_path, body, toc=None, active="", canonical=None, jsonld=None, prefix=None):
    depth = rel_path.count("/")
    prefix = prefix if prefix is not None else "../" * depth
    canonical = canonical or slug_url(rel_path)
    toc_html = ""
    if toc:
        links = "".join(f'<a href="#{i}">{esc(label)}</a>' for i, label in toc)
        toc_html = f'<aside class="page-toc" aria-label="本页目录"><div class="toc-title">本页目录</div>{links}</aside>'
    ld = ""
    if jsonld:
        ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>'
    html_out = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · {SITE_NAME}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(canonical)}">
<meta name="theme-color" content="#fbfbfa" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111110" media="(prefers-color-scheme: dark)">
<link rel="stylesheet" href="{prefix}assets/style.css">
<link rel="alternate" type="text/plain" title="llms.txt" href="{prefix}llms.txt">
{ld}
</head>
<body>
<header class="site-header">
  <button class="icon-btn nav-toggle" type="button" data-nav-toggle aria-label="打开目录">{ICON['menu']}</button>
  <a class="brand" href="{prefix}index.html">
    <span class="brand-mark" aria-hidden="true">{ICON['spark']}</span>
    <span class="brand-text">AshenFlame Foundry<small>官方使用文档 · {VERSION_LABEL}</small></span>
  </a>
  <span class="header-spacer"></span>
  <div class="search-wrap">
    {ICON['search']}
    <input type="search" placeholder="搜索功能、报错、工具…" aria-label="搜索文档" data-search autocomplete="off">
    <div class="search-results" data-search-results hidden></div>
  </div>
  <a class="header-link hide-sm" href="{CONTRIBUTORS[0]['url']}" target="_blank" rel="noopener">GitHub</a>
  <button class="icon-btn" type="button" data-theme-toggle aria-label="切换主题">{ICON['theme']}</button>
</header>
<div class="mobile-backdrop" data-nav-toggle></div>
<div class="shell">
{build_sidebar(prefix, active)}
<div class="main-wrap">
  <main class="main" id="content">
{body}
  </main>
  {toc_html}
</div>
</div>
<footer class="site-footer">
  <div class="foot-row">
    <div>AshenFlame Foundry 官方文档 · 主开发 151shi23 · 贡献者 AshenFlame·赤犹 / AshenFlame·ZERO寂零 / WINDQI</div>
    <div><a href="{REPO_URL}" target="_blank" rel="noopener">文档仓库</a> · <a href="{prefix}contribute.html">参与贡献</a> · <a href="{prefix}llms.txt">llms.txt</a> · <a href="{prefix}sitemap.xml">站点地图</a></div>
  </div>
</footer>
<script>window.__BASE__ = "{prefix}";</script>
<script src="{prefix}assets/app.js" defer></script>
</body>
</html>
"""
    out_file = ROOT / rel_path
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(html_out, encoding="utf-8")


def breadcrumb(items, prefix):
    parts = []
    for i, (label, href) in enumerate(items):
        if href:
            parts.append(f'<a href="{prefix}{href}">{esc(label)}</a>')
        else:
            parts.append(f"<span>{esc(label)}</span>")
    return '<div class="breadcrumb">' + '<span aria-hidden="true">/</span>'.join(parts) + "</div>"


def tool_card(t, prefix):
    return (f'<a class="tool-card" href="{prefix}tools/{t["slug"]}.html">'
            f'<span class="tc-title">{esc(t["name"])}</span>'
            f'<span class="tc-desc">{esc(strip_tags(t["summary"]))[:92]}…</span>'
            f'<span class="tc-key">{esc(t["key"])} · {esc(t["tag"])}</span></a>')


def tool_card_grid(cat_id, prefix):
    return '<div class="grid cols-2">' + "".join(tool_card(t, prefix) for t in TOOLS_BY_CAT[cat_id]) + "</div>"


# ─────────────────────────────────────────────────────────── 首页

def build_index():
    cards = []
    for c in CATEGORIES:
        cards.append(f"""<div class="card">
  <h3>{esc(c['name'])}</h3>
  <p style="color:var(--text-2);font-size:13.5px">{esc(c['desc'])}</p>
  <p style="margin:0;font-size:12.5px;color:var(--text-3)">{len(TOOLS_BY_CAT[c['id']])} 个功能 · <a href="tools/index.html#{c['id']}">查看全部</a></p>
</div>""")
    body = f"""
<section class="hero">
  <div class="eyebrow">Official Documentation · {VERSION_LABEL}</div>
  <h1>每一个功能，都有据可查。</h1>
  <p class="lead">这是 AshenFlame Foundry（烬火工具箱）的官方使用文档：按源码逐个梳理本机功能与在线工具怎么用、产物落在哪、碰到报错怎么解。面向普通用户、贡献者与自动化抓取，全部页面为静态语义化 HTML。</p>
  <div class="hero-actions">
    <a class="btn primary" href="getting-started.html">从快速开始读起</a>
    <a class="btn ghost" href="tools/index.html">浏览 {len(TOOLS)} 个本地功能</a>
    <a class="btn ghost" href="troubleshooting.html">报错与故障排查</a>
  </div>
  <div class="stats">
    <div class="stat"><b>{len(TOOLS)}</b><span>本地功能条目</span></div>
    <div class="stat"><b>{len(WEB_SITES)}</b><span>在线工具站点</span></div>
    <div class="stat"><b>{len(CATEGORIES)}</b><span>功能大分类</span></div>
    <div class="stat"><b>{sum(len(g['items']) for g in GLOBAL_ERRORS)}+</b><span>全局报错速查</span></div>
    <div class="stat"><b>0</b><span>需要登录的文档</span></div>
  </div>
</section>

<h2 id="start">从哪里开始</h2>
<div class="grid cols-3">
  <a class="tool-card" href="getting-started.html">
    <span class="tc-title">快速开始</span>
    <span class="tc-desc">安装、更新闸门、界面结构、权限申请、文件位置地图，以及从存档到模型 / 基岩转 Java 的推荐路径。</span>
    <span class="tc-key">5 分钟上手</span>
  </a>
  <a class="tool-card" href="tools/index.html">
    <span class="tc-title">本地功能手册</span>
    <span class="tc-desc">{len(TOOLS)} 个本机功能，按 {len(CATEGORIES)} 个大分类组织：功能定位、入口、使用步骤、产物位置、技巧与报错。</span>
    <span class="tc-key">逐项详解</span>
  </a>
  <a class="tool-card" href="troubleshooting.html">
    <span class="tc-title">报错与故障排查</span>
    <span class="tc-desc">安装、存档识别、OBJ 导出、基岩转 Java、权限、Shizuku、存储、网络、音视频与日志回报的全局对照表。</span>
    <span class="tc-key">遇到问题先查这里</span>
  </a>
</div>

<h2 id="categories">功能大分类</h2>
<div class="grid cols-3">
{''.join(cards)}
</div>

<h2 id="local-highlights">常用功能直达</h2>
<div class="grid cols-2">
{''.join(tool_card(t, "") for t in TOOLS[:8])}
</div>
<p style="margin-top:12px"><a href="tools/index.html">查看全部 {len(TOOLS)} 个本地功能 →</a></p>

<h2 id="online">在线工具</h2>
<p>工具箱同时收录 {len(WEB_SITES)} 个在线站点，按 {len(WEB_CATS)} 类整理在应用内浏览器中打开；完整清单与分类说明见 <a href="online/index.html">在线工具总览</a>。</p>
<div class="grid cols-3">
{''.join(f'<a class="tool-card" href="online/{c["id"]}.html"><span class="tc-title">{esc(c["name"])}</span><span class="tc-desc">{esc(c["desc"])}</span><span class="tc-key">{sum(1 for s in WEB_SITES if s["cat"] == c["id"])} 个站点 · {c["id"]}</span></a>' for c in WEB_CATS[:6])}
</div>

<h2 id="for-ai">给 AI 与爬虫</h2>
<div class="callout tip">
  <div class="c-title">结构化、可抓取</div>
  <p>本站每个功能都有独立 URL、语义化标题层级（h1 → h2 → h3）、<code>TechArticle</code> 与 <code>BreadcrumbList</code> 结构化数据、<code>meta description</code>；另提供 <a href="llms.txt">llms.txt</a>（全站索引）、<a href="sitemap.xml">sitemap.xml</a> 与 <a href="search.json">search.json</a>，正文不依赖 JavaScript 渲染。</p>
</div>

<h2 id="contributors">署名</h2>
<div class="table-wrap"><table>
<thead><tr><th>角色</th><th>名字</th><th>说明</th></tr></thead>
<tbody>
<tr><td>主开发</td><td><a href="{CONTRIBUTORS[0]['url']}" target="_blank" rel="noopener">151shi23</a></td><td>个人移植开发工具，不属于任何团队与组织；移植（桌面版 Mineways → 安卓）与全部实现均由开发者本人主导。</td></tr>
<tr><td>贡献者</td><td><a href="{CONTRIBUTORS[1]['url']}" target="_blank" rel="noopener">AshenFlame·赤犹</a></td><td>{esc(CONTRIBUTORS[1]['note'])}</td></tr>
<tr><td>贡献者</td><td><a href="{CONTRIBUTORS[2]['url']}" target="_blank" rel="noopener">AshenFlame·ZERO寂零</a></td><td>{esc(CONTRIBUTORS[2]['note'])}</td></tr>
<tr><td>贡献者</td><td><a href="{CONTRIBUTORS[3]['url']}" target="_blank" rel="noopener">WINDQI</a></td><td>{esc(CONTRIBUTORS[3]['note'])}</td></tr>
</tbody>
</table></div>
<p>发现文档与实际行为不一致？欢迎到 <a href="{REPO_URL}" target="_blank" rel="noopener">文档仓库</a> 提 Issue 或 PR，流程见 <a href="contribute.html">贡献指南</a>。</p>
"""
    jsonld = {
        "@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/",
        "inLanguage": "zh-CN", "description": "AshenFlame Foundry 工具箱官方使用文档，覆盖每个本地功能与在线工具的使用、产物与报错处理。",
        "author": {"@type": "Person", "name": "151shi23"},
    }
    page_shell("文档首页", "AshenFlame Foundry 官方使用文档：逐个介绍本机功能与在线工具怎么用、产物落在哪、报错怎么解。",
               "index.html", body, active="index.html", jsonld=jsonld, prefix="")


# ─────────────────────────────────────────────────────────── 快速开始

def build_getting_started():
    toc = [("install", "安装与版本"), ("ui", "界面结构"), ("entry-rules", "入口规则与云控"), ("permissions", "权限与 Shizuku"),
           ("file-map", "文件位置地图"), ("flows", "三条推荐上手路径"), ("concepts", "本地与在线功能"), ("get-help", "遇到问题怎么反馈")]
    body = f"""
{breadcrumb([("首页", "index.html"), ("快速开始", None)], "")}
<h1>快速开始</h1>
<p class="lead">用五分钟了解 AshenFlame Foundry 的安装方式、界面结构、权限与产物位置。更具体到每个功能的操作，请到 <a href="tools/index.html">本地功能手册</a> 查阅对应条目。</p>

<h2 id="install">安装与版本</h2>
<ul>
  <li><b>系统要求</b>：Android 8.0（API 26）及以上，64 位 ARM 设备（<code>arm64-v8a</code>）。部分功能（真实世界生成、YSM 解密、Blender 渲染、PhotoCraft 修图、Mine-imator 工作室）依赖 arm64 原生库，其他架构会被明确拦下提示。</li>
  <li><b>安装与覆盖</b>：后续版本沿用同一签名证书，可直接覆盖安装；安装包较大（约 218MB），请预留足够空间。首次启动若弹出引导窗口，按提示阅读后关闭。</li>
  <li><b>更新闸门</b>：启动时读取更新信息。<code>更新 全部</code> 表示提示更新、可不安装；带有强更 / 最低 / 停止等关键词时才会拦截。网络不通会退回读取仓库里的 <code>policy.json</code>。被提示更新时可直接关闭继续使用旧版，也可点链接下载新版（支持断点续传）。</li>
  <li><b>版本号</b>：当前文档对应 v5.61+；关于页「关于本应用」会显示实际版本号与内置 / 收录数量。</li>
</ul>

<h2 id="ui">界面结构</h2>
<ul>
  <li><b>底部五个页签</b>：全部 / 免费 / 白名单功能 / 关于 / 资源。本地工具与在线工具混排在「全部」里，按「本地工具」和 11 个网页分类分区展示。</li>
  <li><b>搜索</b>：顶部搜索框可按名称、说明、分类搜索功能（如「导出」「种子」「转换」）。</li>
  <li><b>关于页</b>：顶部身份卡（应用名、版本与数量）→ 二级菜单「概览 / 社区 / 诊断 / 鸣谢」→ 概览中的「快捷入口」。任务中心、消息中心、存储中心<b>只从这里进入</b>，首页工具表不重复摆放。</li>
  <li><b>关于页其余分组</b>：社区（说明与社区、开发者、贡献者、友链）、诊断（诊断与日志、云端配置）、鸣谢（开源项目鸣谢、各收录站点，长清单默认折叠可展开）。</li>
  <li><b>主题</b>：支持深浅色、皮肤与强调色；所有页面配色跟随当前主题自动适配。</li>
</ul>

<h2 id="entry-rules">入口规则与云控</h2>
<ul>
  <li><b>本地功能</b>：共 {len(TOOLS)} 个条目（含关于页的存储中心）。大部分从首页工具卡进入；任务中心 / 消息中心 / 存储中心唯一入口在「关于 → 快捷入口」。</li>
  <li><b>在线工具</b>：{len(WEB_SITES)} 个站点，分 {len(WEB_CATS)} 类，点击后在内置浏览器打开，需要联网。</li>
  <li><b>云端开关</b>：每个大功能可由云端布尔开关控制上架 / 下架（例如 <code>jobcenter_on</code>、<code>inbox_on</code>、<code>storage_on</code>、<code>plaza_on</code>、<code>phrase_on</code>、<code>sparse_on</code>、<code>magicloader_on</code>、<code>gjgjx_on</code>、<code>prism_on</code>、<code>komi_on</code>、<code>ysm_on</code>、<code>fmtconv_on</code>、<code>uniextract_on</code>、<code>plaza_on</code> 等）。开关为 0 时入口整条消失，直接打开页面也会提示「已被云端关闭」。</li>
  <li><b>云端文案与顺序</b>：功能的标题、说明、排序与分组可被配置覆盖；配置有问题时关于页的「云端配置」面板会标出。</li>
</ul>

<h2 id="permissions">权限与 Shizuku</h2>
<div class="table-wrap"><table>
<thead><tr><th>权限 / 能力</th><th>用在哪</th><th>说明</th></tr></thead>
<tbody>
<tr><td>相机</td><td>AR 实景摆放、动作捕捉</td><td>仅本地采集画面/人体关键点，不上传。</td></tr>
<tr><td>通知</td><td>任务中心进度、消息中心、音乐后台</td><td>Android 13+ 会请求通知权限；拒绝后任务仍执行，只是没有进度通知。</td></tr>
<tr><td>悬浮窗（显示在其他应用上层）</td><td>音乐播放器悬浮条</td><td>可选；不授权可选「只放声音」。</td></tr>
<tr><td>Shizuku</td><td>网易存档提权扫描、AstrBot 部署、Blender 渲染、本地播放器全盘扫描、棱镜玩机一键锁屏 / 写设置、安全守护自愈</td><td>需自行安装并启动 Shizuku（无线调试或 ADB 启动服务），首次使用时在弹窗中授权。</td></tr>
<tr><td>所有文件访问 / 读存储</td><td>串词工具箱导入 txt / 扫谐音表、部分扫描与下载</td><td>Android 11+ 可用系统选择器或剪贴板替代；Android 8/9 写公共下载目录需存储权限。</td></tr>
<tr><td>安装未知应用</td><td>开源商店、基岩版启动器等下载安装场景</td><td>按系统提示跳转设置允许。</td></tr>
<tr><td>无障碍 / 通知监听</td><td>安全守护</td><td>用来检测异常自动操作；按页面缺项提示逐个授权。</td></tr>
</tbody>
</table></div>

<h2 id="file-map">文件位置地图</h2>
<div class="table-wrap"><table>
<thead><tr><th>位置</th><th>里面有什么</th><th>怎么取</th></tr></thead>
<tbody>
<tr><td><code>内部存储/Download/MinewaysMobile/</code></td><td>导出 ZIP、网易存档导出、真实世界地图、稀疏文件、像素地图、通用资源提取导出等</td><td>文件管理器直接可见</td></tr>
<tr><td><code>Download/P3D/</code>、<code>Download/文件保险箱/</code></td><td>P3D 解包与转换产物、保险箱加密容器与解密明文</td><td>文件管理器直接可见</td></tr>
<tr><td><code>Android/data/com.mineways/files/exports/</code></td><td>OBJ / MTL / tex 原始导出产物</td><td>Android 11+ 用应用内「预览模型」或分享；或看存储中心</td></tr>
<tr><td><code>.../files/convert/</code>、<code>converted/world/</code></td><td>格式转换产物、基岩 ↔ Java 转换出的世界</td><td>转换页「打开输出目录」或「去导出模型」</td></tr>
<tr><td><code>.../files/repair/</code>、<code>scrub/</code>、<code>mocap/</code>、<code>ysm/</code>、<code>logan/</code>、<code>komi/</code></td><td>对应工具的产物或报告</td><td>各工具页面的「分享 / 导出」按钮</td></tr>
<tr><td><code>.../files/logs/</code></td><td>AppLog 日志与最近错误（<code>last-error.txt</code>）</td><td>关于 → 诊断与日志 →「日志记录」</td></tr>
<tr><td><code>.../files/logs/../jobs/jobs.json</code></td><td>任务中心历史</td><td>任务中心 / 消息中心页面查看</td></tr>
</tbody>
</table></div>
<p>不确定谁占了空间？直接到「关于 → 快捷入口 → 存储中心」看分类占用并清理缓存（不会动导出产物与下载文件）。</p>

<h2 id="flows">三条推荐上手路径</h2>
<h3>路径一：Java 存档 → 3D 模型</h3>
<ol class="steps">
  <li><strong>选存档</strong>：首页进入「存档导出」→ 点「选择存档目录」选到含 <code>level.dat</code> 的那一层。</li>
  <li><strong>框范围</strong>：填起点 / 终点坐标（或直接粘贴坐标，支持 3 个 / 6 个数一组），留空按 -64 / 319 / 64。</li>
  <li><strong>调选项</strong>：通常保持默认；需要分组、材质、维度、旋转等点「导出选项」。</li>
  <li><strong>导出</strong>：点「开始导出 OBJ」→ 完成后到 Download/MinewaysMobile/ 拿 ZIP，或点「预览模型（自动贴图）」直接看。</li>
</ol>
<h3>路径二：基岩版存档 → Java → 模型</h3>
<ol class="steps">
  <li>首页进入「基岩 → Java 转换」→ 选含 <code>level.dat</code> 与 <code>db/</code> 的存档根目录。</li>
  <li>目标格式选 Java 版目标 → 点「开始转换」→ 等进度到 100%。</li>
  <li>点「去导出模型」会带入 converted/world 并切到导出页，后续同路径一。</li>
</ol>
<h3>路径三：网易版存档</h3>
<ol class="steps">
  <li>首页进入「网易存档解密」→ 扫描（被系统隔离时用 Shizuku 提权扫描，或手动指定存档文件夹）。</li>
  <li>选择存档并「解密并导出到下载目录」。</li>
  <li>导出结果会自动成为当前世界，回「存档转模型」即可转 OBJ；若仍提示没 region/，重新选择下载目录里的导出副本。</li>
</ol>

<h2 id="concepts">本地与在线功能</h2>
<ul>
  <li><b>本地功能</b>：在设备上离线运行，包括原生内核（Mineways / Chunker / arnis / Assimp / cubiomes 等）、纯 Java 算法与内置 Web 应用。除网络功能（开源商店、资源广场、像素地图、AI 助手、音乐）外不依赖网络。</li>
  <li><b>在线工具</b>：由第三方站点或官方工具站提供，通过内置浏览器打开。链接与分类见 <a href="online/index.html">在线工具总览</a>。</li>
  <li><b>白名单功能</b>：视频剪辑（OpenCut）与本地播放器在「白名单功能」页签中展示，属于工具箱的独立档位。</li>
  <li><b>任务中心</b>：导出、格式转换、材质包转换、P3D、GIF 等长任务统一进后台队列，切后台不中断，进度与结果可在「关于 → 快捷入口 → 任务中心」查看；取消是协作式的，需要任务到检查点才会退出。</li>
</ul>

<h2 id="get-help">遇到问题怎么反馈</h2>
<ul>
  <li>先查本页与 <a href="troubleshooting.html">报错与故障排查</a>，再查对应功能页末尾的「常见报错与解决」。</li>
  <li>应用内路径：<code>关于 → 诊断与日志 → 日志记录</code>，可复制或分享全量日志；崩溃会在下次启动弹出并可一键复制。</li>
  <li>导出 / 转换失败：结果区提供可长按选中的完整报告，直接复制或点「分享结果」；失败记录也会落在本地报错文件。</li>
  <li>反馈渠道：到 <a href="{MAIN_REPO_URL}/issues" target="_blank" rel="noopener">AshenFlameFoundry Issues</a> 贴日志与复现步骤；文档错误请提给 <a href="{REPO_URL}/issues" target="_blank" rel="noopener">文档仓库</a>。</li>
</ul>
"""
    jsonld = {"@context": "https://schema.org", "@type": "TechArticle", "headline": "快速开始",
              "description": "AshenFlame Foundry 的安装、界面结构、权限、文件位置与推荐上手路径。",
              "inLanguage": "zh-CN", "author": {"@type": "Person", "name": "151shi23"},
              "url": slug_url("getting-started.html"),
              "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "首页", "item": SITE_URL + "/"},
                  {"@type": "ListItem", "position": 2, "name": "快速开始", "item": slug_url("getting-started.html")}]}}
    page_shell("快速开始", "安装、更新闸门、界面结构、权限与 Shizuku、文件位置地图，以及从存档到模型 / 基岩转 Java 的上手路径。",
               "getting-started.html", body, toc=toc, active="getting-started.html", jsonld=jsonld, prefix="")


# ─────────────────────────────────────────────────────────── 本地功能索引

def build_tools_index():
    body = [breadcrumb([("首页", "index.html"), ("本地功能手册", None)], "../")]
    body.append(f"<h1>本地功能手册</h1>")
    body.append(f'<p class="lead">共 {len(TOOLS)} 个本机功能，分 {len(CATEGORIES)} 个大分类。每个功能都有独立页面：功能定位、入口、使用步骤、输出位置、实用技巧与常见报错。入口唯一在「关于 → 快捷入口」的任务中心 / 消息中心 / 存储中心已单独标出。</p>')
    toc = []
    for c in CATEGORIES:
        toc.append((c["id"], c["name"]))
        body.append(f'<div class="cat-head" id="{c["id"]}"><h2>{esc(c["name"])}</h2><span>{len(TOOLS_BY_CAT[c["id"]])} 项 · {esc(c["desc"])}</span></div>')
        body.append(tool_card_grid(c["id"], "../"))
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "本地功能手册",
              "url": slug_url("tools/index.html"), "inLanguage": "zh-CN",
              "hasPart": [{"@type": "TechArticle", "name": t["name"], "url": slug_url(f"tools/{t['slug']}.html")} for t in TOOLS]}
    page_shell("本地功能手册", f"AshenFlame Foundry 全部 {len(TOOLS)} 个本地功能的使用手册索引，按 {len(CATEGORIES)} 个分类组织。",
               "tools/index.html", "\n".join(body), toc=toc, active="tools/index.html", jsonld=jsonld)


# ─────────────────────────────────────────────────────────── 单个功能页

def build_tool_page(idx, t):
    cat = CAT_BY_ID[t["cat"]]
    rel = f"tools/{t['slug']}.html"
    prefix = "../"
    prev_t = TOOLS[idx - 1] if idx > 0 else None
    next_t = TOOLS[idx + 1] if idx < len(TOOLS) - 1 else None
    toc = [("overview", "功能定位"), ("entry", "入口"), ("usage", "使用步骤"), ("outputs", "输出与产物"),
           ("tips", "实用技巧"), ("errors", "常见报错与解决"), ("related", "相关功能")]

    related = [x for x in TOOLS_BY_CAT[t["cat"]] if x["slug"] != t["slug"]][:4]
    err_rows = "".join(f'<tr><td class="q">{q}</td><td>{a}</td></tr>' for q, a in t["errors"])
    tip_html = "".join(f"<li>{x}</li>" for x in t["tips"])
    out_html = "".join(f"<li>{x}</li>" for x in t["outputs"])
    step_html = "".join(f"<li>{x}</li>" for x in t["steps"])

    body = f"""
{breadcrumb([("首页", "index.html"), ("本地功能手册", "tools/index.html"), (cat["name"], f"tools/index.html#{cat['id']}"), (t["name"], None)], prefix)}
<div class="meta-row">
  <span class="badge accent">{esc(cat["name"])}</span>
  <span class="badge">{esc(t["tag"])}</span>
  <span class="badge">key: {esc(t["key"])}</span>
  <span class="badge ok">本地离线优先</span>
</div>
<h1>{esc(t["name"])}</h1>
<p class="lead">{t["summary"]}</p>

<h2 id="overview">功能定位</h2>
<p>{esc(strip_tags(t["summary"]))}</p>
<p>所在分类：<a href="../tools/index.html#{cat['id']}">{esc(cat["name"])}</a> —— {esc(cat["desc"])}。</p>

<h2 id="entry">入口</h2>
<div class="callout tip"><div class="c-title">从哪里打开</div><p>{t["entry"]}</p></div>

<h2 id="usage">使用步骤</h2>
<ol class="steps">{step_html}</ol>

<h2 id="outputs">输出与产物</h2>
<ul>{out_html}</ul>

<h2 id="tips">实用技巧</h2>
<ul>{tip_html}</ul>

<h2 id="errors">常见报错与解决</h2>
<div class="table-wrap"><table>
<thead><tr><th>现象 / 提示</th><th>原因与解决办法</th></tr></thead>
<tbody>{err_rows}</tbody>
</table></div>
<p style="font-size:12.5px;color:var(--text-3)">没找到你的报错？看 <a href="../troubleshooting.html">全局报错与故障排查</a>，或按 <a href="../getting-started.html#get-help">反馈方法</a> 带上日志反馈。</p>

<h2 id="related">相关功能</h2>
<div class="grid cols-2">
{''.join(tool_card(x, prefix) for x in related)}
</div>

<nav class="prev-next" aria-label="上一项 / 下一项">
{('<a href="' + prev_t['slug'] + '.html"><span>上一项</span>' + esc(prev_t['name']) + '</a>') if prev_t else '<span></span>'}
{('<a href="' + next_t['slug'] + '.html" style="text-align:right"><span>下一项</span>' + esc(next_t['name']) + '</a>') if next_t else '<span></span>'}
</nav>
"""
    desc = f'{t["name"]}：{strip_tags(t["summary"])[:110]}'
    jsonld = {
        "@context": "https://schema.org", "@type": "TechArticle",
        "headline": t["name"], "description": strip_tags(t["summary"]),
        "inLanguage": "zh-CN", "url": slug_url(rel),
        "author": {"@type": "Person", "name": "151shi23"},
        "publisher": {"@type": "Organization", "name": "AshenFlame Foundry"},
        "articleSection": cat["name"],
        "keywords": [t["name"], t["key"], cat["name"], "教程", "使用说明"],
        "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首页", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": "本地功能手册", "item": slug_url("tools/index.html")},
            {"@type": "ListItem", "position": 3, "name": cat["name"], "item": slug_url("tools/index.html") + "#" + cat["id"]},
            {"@type": "ListItem", "position": 4, "name": t["name"], "item": slug_url(rel)}]},
    }
    page_shell(t["name"], desc, rel, body, toc=toc, active=rel, jsonld=jsonld)


# ─────────────────────────────────────────────────────────── 在线工具

def build_online():
    prefix = "../"
    body = [breadcrumb([("首页", "index.html"), ("在线工具总览", None)], prefix)]
    body.append("<h1>在线工具总览</h1>")
    body.append(f'<p class="lead">工具箱收录 {len(WEB_SITES)} 个在线站点，分 {len(WEB_CATS)} 类。它们由第三方站点或官方工具站维护，需要联网；在应用内点击后会在内置浏览器打开，可返回继续使用其他工具。下面按分类列出每个站点的用途与原始链接，可直接点开。</p>')
    cards = []
    for c in WEB_CATS:
        n = sum(1 for s in WEB_SITES if s["cat"] == c["id"])
        cards.append(f'<a class="tool-card" href="{c["id"]}.html"><span class="tc-title">{esc(c["name"])}</span><span class="tc-desc">{esc(c["desc"])}</span><span class="tc-key">{n} 个站点</span></a>')
    body.append('<h2 id="cats">按分类浏览</h2><div class="grid cols-3">' + "".join(cards) + "</div>")
    body.append("""
<h2 id="how">在线工具怎么用</h2>
<ol class="steps">
  <li><strong>联网打开</strong>：点击站点卡片进入内置浏览器，页面加载后按站点自身界面操作；部分站点可能需要在国外网络环境下访问（说明中会特别标注）。</li>
  <li><strong>下载与回传</strong>：站点内下载的文件走应用内置下载桥接保存到设备；需要再加工时，用工具箱对应本地功能（如 3D 预览、Blockbench、颜色代码）继续处理。</li>
  <li><strong>外链与适配</strong>：个别站点对自动抓取返回 403，但手机浏览器可正常打开；云端可对指定站点注入适配样式，不影响原站点功能。</li>
</ol>
<div class="callout warn"><div class="c-title">说明</div><p>在线工具内容与可用性由各站点自行维护，与本机工具箱的离线功能相互独立；站点无法访问时不影响本地功能使用。</p></div>
""")
    toc = [("cats", "按分类浏览"), ("how", "在线工具怎么用")]
    # 使用通用模板（位于 online/ 下）
    full_body = "\n".join(body)
    page_shell("在线工具总览", f"AshenFlame Foundry 收录的 {len(WEB_SITES)} 个在线工具，按 {len(WEB_CATS)} 类整理并附带原始链接。",
               "online/index.html", full_body, toc=toc, active="online/index.html",
               jsonld={"@context": "https://schema.org", "@type": "CollectionPage", "name": "在线工具总览", "url": slug_url("online/index.html"), "inLanguage": "zh-CN"})

    for c in WEB_CATS:
        sites = [s for s in WEB_SITES if s["cat"] == c["id"]]
        rel = f"online/{c['id']}.html"
        b = [breadcrumb([("首页", "index.html"), ("在线工具总览", "online/index.html"), (c["name"], None)], prefix)]
        b.append(f'<div class="meta-row"><span class="badge accent">在线工具</span><span class="badge">{len(sites)} 个站点</span><span class="badge">需要联网</span></div>')
        b.append(f'<h1>{esc(c["name"])}</h1>')
        b.append(f'<p class="lead">{esc(c["desc"])}。以下站点在工具箱「全部 / 资源」中按分类展示，点击即在内置浏览器打开；说明来自源码内的登记信息。</p>')
        b.append(f'<h2 id="sites">站点清单</h2><div class="grid cols-2">')
        for s in sites:
            b.append(f'<a class="site-card" href="{esc(s["url"])}" target="_blank" rel="noopener"><span class="sc-title">{esc(s["title"])}</span><span class="sc-desc">{esc(s["desc"])}</span><span class="sc-url">{esc(s["url"])}</span></a>')
        b.append("</div>")
        b.append(f'<p style="margin-top:16px"><a href="index.html">← 返回在线工具总览</a></p>')
        page_shell(f'{c["name"]} · 在线工具', f'{c["desc"]}：AshenFlame Foundry 收录的 {len(sites)} 个在线站点清单。', rel,
                   "\n".join(b), toc=[("sites", "站点清单")], active=rel,
                   jsonld={"@context": "https://schema.org", "@type": "ItemList", "name": c["name"], "inLanguage": "zh-CN",
                           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["title"], "url": s["url"]} for i, s in enumerate(sites)]})


# ─────────────────────────────────────────────────────────── 报错大全

def build_troubleshooting():
    prefix = ""
    toc = [(f"g{i}", g["group"]) for i, g in enumerate(GLOBAL_ERRORS)]
    toc = [(f"g{i}", g["group"]) for i, g in enumerate(GLOBAL_ERRORS)]
    body = [breadcrumb([("首页", "index.html"), ("报错与故障排查", None)], prefix)]
    body.append("<h1>报错与故障排查</h1>")
    body.append('<p class="lead">先按你看到的现象定位：安装、存档识别、导出 OBJ、存档转换、权限与 Shizuku、存储、网络、音视频渲染、日志回报。每个功能更具体的报错，在对应功能页末尾的「常见报错与解决」里。</p>')
    body.append('<div class="callout tip"><div class="c-title">反馈问题时带上三样</div><p>① 具体操作步骤；② 结果区完整文本（可点「复制结果 / 分享结果」）；③ 关于 → 诊断与日志 → 日志记录（全量日志）。有这三样，多数问题能一次定位。</p></div>')
    for i, g in enumerate(GLOBAL_ERRORS):
        body.append(f'<h2 id="g{i}">{esc(g["group"])}</h2>')
        rows = "".join(f'<tr><td class="q">{q}</td><td>{a}</td></tr>' for q, a in g["items"])
        body.append(f'<div class="table-wrap"><table><thead><tr><th>现象 / 提示</th><th>原因与解决办法</th></tr></thead><tbody>{rows}</tbody></table></div>')
    body.append('<h2 id="per-tool">按功能查报错</h2><p>下面每个功能页都附带该功能源码中出现过的提示与对应处理：</p><div class="grid cols-2">')
    body.append("".join(tool_card(t, prefix) for t in TOOLS))
    body.append("</div>")
    toc2 = toc + [("per-tool", "按功能查报错")]
    jsonld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "zh-CN",
              "mainEntity": [{"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for g in GLOBAL_ERRORS for q, a in g["items"]]}
    page_shell("报错与故障排查", "AshenFlame Foundry 全局报错速查：安装、存档、导出、转换、权限、Shizuku、存储、网络与音视频问题。",
               "troubleshooting.html", "\n".join(body), toc=toc2, active="troubleshooting.html", jsonld=jsonld, prefix=prefix)


# ─────────────────────────────────────────────────────────── 贡献指南

def build_contribute():
    prefix = ""
    rows = "".join(f'<tr><td><a href="{esc(p["url"])}" target="_blank" rel="noopener">{esc(p["name"])}</a></td><td>{esc(p["role"])}</td><td>{esc(p["note"])}</td></tr>' for p in CONTRIBUTORS)
    body = f"""
{breadcrumb([("首页", "index.html"), ("贡献指南", None)], prefix)}
<h1>贡献指南</h1>
<p class="lead">本站在 <a href="{REPO_URL}" target="_blank" rel="noopener">AshenFlameFoundry-Docs</a> 开源维护。你可以修正过时描述、补充报错处理、为新功能添加页面，或改进样式与可访问性。</p>

<h2 id="credits">署名</h2>
<div class="table-wrap"><table>
<thead><tr><th>名字</th><th>角色</th><th>说明</th></tr></thead>
<tbody>{rows}</tbody>
</table></div>
<p>署名口径与项目保持一致：主开发 151shi23（151shi123 个人移植开发工具，不属于任何团队与组织），贡献者按实际贡献列名；合并 PR 后可把自己的名字与说明加进 <code>content.py</code> 的 <code>CONTRIBUTORS</code>。</p>

<h2 id="structure">仓库结构</h2>
<pre><code>aff-docs/
├─ build.py            # 零依赖生成器：content.py + data/ → 根目录静态站
├─ content.py          # 全部文档内容（分类、{len(TOOLS)} 个功能条目、全局报错）
├─ data/web_tools.json # 从应用源码提取的 {len(WEB_SITES)} 个在线站点与 {len(WEB_CATS)} 个分类
├─ assets/style.css    # 设计令牌与布局（浅色 / 深色）
├─ assets/app.js       # 主题切换、搜索、目录高亮等渐进增强
├─ index.html …        # 生成产物（勿直接改，改 content.py 后重新生成）
├─ tools/*.html
├─ online/*.html
└─ search.json / sitemap.xml / robots.txt / llms.txt</code></pre>

<h2 id="edit">如何修改一篇文档</h2>
<ol class="steps">
  <li><strong>Fork 并克隆</strong>：<code>git clone https://github.com/&lt;你的用户名&gt;/AshenFlameFoundry-Docs.git</code>。</li>
  <li><strong>改内容</strong>：在 <code>content.py</code> 找到对应功能的字典，修改 <code>summary</code> / <code>steps</code> / <code>outputs</code> / <code>tips</code> / <code>errors</code>；全局报错在 <code>GLOBAL_ERRORS</code>。新增功能：复制一个字典，改 <code>key</code>、唯一 <code>slug</code>、<code>cat</code> 与内容即可，导航、搜索、sitemap、llms.txt 会自动更新。</li>
  <li><strong>重新生成</strong>：在仓库根目录执行 <code>python build.py</code>（需要 Python 3.9+，无第三方依赖）。本地预览：<code>python -m http.server 8000</code> 后打开 <code>http://localhost:8000/</code>。</li>
  <li><strong>自检</strong>：确认页面在手机宽度（&lt; 420px）与桌面宽度均可读；浅色 / 深色切换下对比度正常；新增链接无 404。</li>
  <li><strong>提 PR</strong>：说明改了哪些功能、依据的源码位置或实际复现步骤；合并后 GitHub Pages 自动更新。</li>
</ol>

<h2 id="rules">写作规范</h2>
<ul>
  <li><b>以源码为准</b>：功能描述、路径、开关名、错误提示必须能在当前源码里对应到（Activity / 常量 / 字符串）。不要照抄旧说明或凭猜测写。</li>
  <li><b>可操作</b>：步骤从用户看到的第一屏开始写，写清按钮名称与预期结果；产物写完整路径或「如何取出」。</li>
  <li><b>报错写「现象 → 原因 → 做法」</b>：现象尽量用源码里的原提示；给出可验证的处理步骤。</li>
  <li><b>风格</b>：简体中文、无 emoji、术语统一（如「存档转模型」「基岩 → Java 转换」「任务中心」）；界面按钮名用「」包住。</li>
  <li><b>HTML</b>：内容字段允许少量内联标签（<code>&lt;code&gt;</code>、<code>&lt;b&gt;</code>、<code>&lt;a&gt;</code>），不要写脚本或外链样式。</li>
  <li><b>结构稳定</b>：保留功能的 slug 与标题，避免外部链接失效；确需改名时在 PR 里注明。</li>
</ul>

<h2 id="ai">AI 可抓取约定</h2>
<ul>
  <li>每个页面都是服务端生成的完整 HTML，正文不依赖 JavaScript；脚本只负责主题、搜索与目录高亮。</li>
  <li><code>llms.txt</code> 提供全站 Markdown 索引；<code>sitemap.xml</code>、<code>robots.txt</code> 允许全站抓取；<code>search.json</code> 给出标题、分类、关键词与 URL。</li>
  <li>功能页带 <code>TechArticle</code> 与 <code>BreadcrumbList</code> JSON-LD；报错页带 <code>FAQPage</code> JSON-LD。</li>
  <li>改版时请保持语义标签（<code>main</code> / <code>article</code> 结构、h1 → h2 不乱跳）与上述文件的持续生成。</li>
</ul>

<h2 id="license">许可</h2>
<p>文档文本与站点代码建议以 MIT 许可发布（见仓库 <code>LICENSE</code>）；应用本体及其素材遵循 <a href="{MAIN_REPO_URL}" target="_blank" rel="noopener">AshenFlameFoundry</a> 仓库内的许可与第三方声明。</p>
"""
    toc = [("credits", "署名"), ("structure", "仓库结构"), ("edit", "如何修改一篇文档"), ("rules", "写作规范"), ("ai", "AI 可抓取约定"), ("license", "许可")]
    page_shell("贡献指南", "如何为 AshenFlame Foundry 官方文档贡献内容：仓库结构、编辑流程、写作规范与署名。",
               "contribute.html", body, toc=toc, active="contribute.html", prefix=prefix,
               jsonld={"@context": "https://schema.org", "@type": "WebPage", "name": "贡献指南", "url": slug_url("contribute.html"), "inLanguage": "zh-CN"})


# ─────────────────────────────────────────────────────────── 404 / 索引文件

def build_404():
    body = """
<div style="padding:60px 0">
  <div class="eyebrow">404</div>
  <h1>这一页不在工具箱里。</h1>
  <p class="lead">链接可能已经调整，或功能页面换了地址。可以从下面的入口继续：</p>
  <div class="hero-actions">
    <a class="btn primary" href="index.html">文档首页</a>
    <a class="btn ghost" href="tools/index.html">本地功能手册</a>
    <a class="btn ghost" href="troubleshooting.html">报错与故障排查</a>
  </div>
</div>
"""
    page_shell("页面不存在", "你要找的文档页面不存在。", "404.html", body, active="", prefix="")
    # 404 页面若在子路径被访问时相对链接会失效，GitHub Pages 自定义 404 位于根目录，可用 / 根路径
    p = ROOT / "404.html"
    s = p.read_text(encoding="utf-8").replace('href="assets/', 'href="/AshenFlameFoundry-Docs/assets/').replace('src="assets/', 'src="/AshenFlameFoundry-Docs/assets/')
    s = s.replace('href="index.html"', 'href="/AshenFlameFoundry-Docs/"').replace('href="tools/index.html"', 'href="/AshenFlameFoundry-Docs/tools/index.html"').replace('href="troubleshooting.html"', 'href="/AshenFlameFoundry-Docs/troubleshooting.html"')
    s = s.replace('window.__BASE__ = "";', 'window.__BASE__ = "/AshenFlameFoundry-Docs/";')
    p.write_text(s, encoding="utf-8")


def build_indexes():
    urls = ["", "getting-started.html", "troubleshooting.html", "contribute.html", "tools/index.html", "online/index.html", "404.html"]
    urls += [f"tools/{t['slug']}.html" for t in TOOLS]
    urls += [f"online/{c['id']}.html" for c in WEB_CATS]

    # sitemap
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        if u == "404.html":
            continue
        sm.append(f"  <url><loc>{esc(slug_url(u))}</loc><changefreq>weekly</changefreq><priority>{'1.0' if u == '' else ('0.9' if u.startswith('tools/') and u != 'tools/index.html' else '0.7')}</priority></url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")

    # search.json
    search = [
        {"t": "文档首页", "c": "开始", "k": "首页 文档 介绍 分类 署名", "u": "index.html"},
        {"t": "快速开始", "c": "开始", "k": "安装 更新 闸门 界面 权限 Shizuku 文件位置 上手 路径 云控", "u": "getting-started.html"},
        {"t": "报错与故障排查", "c": "开始", "k": "报错 错误 失败 无法 闪退 白屏 权限 存储 网络 日志 反馈", "u": "troubleshooting.html"},
        {"t": "贡献指南", "c": "开始", "k": "贡献 PR GitHub fork 写作规范 署名 许可", "u": "contribute.html"},
        {"t": "本地功能手册", "c": "本地功能", "k": "全部 本地 功能 索引 分类", "u": "tools/index.html"},
        {"t": "在线工具总览", "c": "在线工具", "k": "在线 网页 站点 外链", "u": "online/index.html"},
    ]
    for t in TOOLS:
        cat = CAT_BY_ID[t["cat"]]["name"]
        k = " ".join([t["name"], t["key"], t["tag"], cat, t["name"], strip_tags(t["summary"])[:160]] + [strip_tags(q) for q, _ in t["errors"][:3]])
        search.append({"t": t["name"], "c": cat, "k": k, "u": f"tools/{t['slug']}.html"})
    for c in WEB_CATS:
        k = " ".join([c["name"], c["desc"]] + [s["title"] for s in WEB_SITES if s["cat"] == c["id"]])
        search.append({"t": c["name"], "c": "在线工具", "k": k, "u": f"online/{c['id']}.html"})
    (ROOT / "search.json").write_text(json.dumps(search, ensure_ascii=False), encoding="utf-8")

    # llms.txt
    lines = [f"# {SITE_NAME}", "", "> AshenFlame Foundry（烬火工具箱）官方使用文档：逐个介绍本地功能与在线工具的使用步骤、产物位置与报错处理。基于源码整理，静态 HTML 可直接抓取。", "",
             f"- 站点：{SITE_URL}/", f"- 仓库：{REPO_URL}", f"- 主开发：151shi23（个人移植开发工具，不属于任何团队与组织）", "- 贡献者：AshenFlame·赤犹、AshenFlame·ZERO寂零、WINDQI", "", "## 开始", ""]
    lines += [f"- [文档首页]({SITE_URL}/index.html): 总览与分类入口",
              f"- [快速开始]({SITE_URL}/getting-started.html): 安装、更新、界面结构、权限、文件位置与上手路径",
              f"- [报错与故障排查]({SITE_URL}/troubleshooting.html): 全局报错对照表",
              f"- [贡献指南]({SITE_URL}/contribute.html): 仓库结构、写作规范与贡献流程", "", "## 本地功能（按分类）", ""]
    for c in CATEGORIES:
        lines.append(f"### {c['name']}（{len(TOOLS_BY_CAT[c['id']])} 项）")
        for t in TOOLS_BY_CAT[c["id"]]:
            lines.append(f"- [{t['name']}]({SITE_URL}/tools/{t['slug']}.html): {first_sentence(t['summary'])}")
        lines.append("")
    lines += ["## 在线工具", f"- [在线工具总览]({SITE_URL}/online/index.html): {len(WEB_SITES)} 个站点 / {len(WEB_CATS)} 个分类"]
    for c in WEB_CATS:
        lines.append(f"- [{c['name']}]({SITE_URL}/online/{c['id']}.html): {c['desc']}")
    lines += ["", "## 机器可读", f"- [search.json]({SITE_URL}/search.json): 全站搜索索引", f"- [sitemap.xml]({SITE_URL}/sitemap.xml): 全部页面 URL", ""]
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def build_repo_meta():
    readme = f"""# {SITE_NAME}

AshenFlame Foundry（烬火工具箱）官方使用文档站点。覆盖 {len(TOOLS)} 个本地功能与 {len(WEB_SITES)} 个在线工具，按源码整理：怎么用、产物在哪、报错怎么解。

- 在线阅读：{SITE_URL}/
- 应用仓库：{MAIN_REPO_URL}

## 本地生成

```bash
python build.py          # 重新生成全部 HTML / search.json / sitemap.xml / llms.txt
python -m http.server 8000
```

零第三方依赖，需要 Python 3.9+。内容源在 `content.py`，在线工具清单在 `data/web_tools.json`。**不要直接改生成的 HTML**，改内容源后重新跑 `build.py`。

## 结构

| 路径 | 说明 |
|---|---|
| `content.py` | 分类、{len(TOOLS)} 个本地功能条目、全局报错 |
| `data/web_tools.json` | 从应用源码提取的在线站点与分类 |
| `build.py` | 零依赖静态站点生成器 |
| `assets/` | 设计令牌、样式与渐进增强脚本 |
| `tools/*.html` | 每个本地功能的独立文档页 |
| `online/*.html` | 在线工具分类与站点清单 |
| `llms.txt` / `sitemap.xml` / `robots.txt` / `search.json` | AI 抓取与站内搜索索引 |

## 贡献

欢迎提 Issue / PR 修正错误、补充报错处理或为新增功能写页面，规范见 [贡献指南]({SITE_URL}/contribute.html) 与 `CONTRIBUTING.md`。

## 署名

- 主开发：151shi23（个人移植开发工具，不属于任何团队与组织）
- 贡献者：AshenFlame·赤犹（测试）、AshenFlame·ZERO寂零（策划与新功能建议）、WINDQI（界面与主题）

## 许可

文档文本与站点代码以 MIT 许可发布；应用本体与素材遵循应用仓库许可及第三方声明。
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    contrib = f"""# 贡献指南

完整说明见在线版：{SITE_URL}/contribute.html

## 快速流程

1. Fork 本仓库并克隆。
2. 编辑 `content.py`（本地功能 / 全局报错）或 `data/web_tools.json`（在线站点）。
3. 运行 `python build.py` 重新生成站点。
4. 本地预览：`python -m http.server 8000`。
5. 提 PR，说明修改依据（源码位置或复现步骤）。

## 规范

- 内容以应用源码为准，不照抄旧说明、不猜测。
- 步骤写清按钮名与预期结果；产物写完整路径或取出方式。
- 报错按「现象 → 原因 → 做法」写；简体中文、无 emoji。
- 不改生成产物，只改 `content.py` / `build.py` / `assets/`。
- 保留已有 slug，避免外部链接失效。
"""
    (ROOT / "CONTRIBUTING.md").write_text(contrib, encoding="utf-8")
    (ROOT / "LICENSE").write_text("""MIT License

Copyright (c) 2026 151shi23 and AshenFlame Foundry contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
""", encoding="utf-8")
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "CNAME").unlink(missing_ok=True) if (ROOT / "CNAME").exists() else None


def main():
    # 清掉旧的生成页，防止改名后残留
    for d in ("tools", "online"):
        p = ROOT / d
        if p.exists():
            shutil.rmtree(p)
        p.mkdir(parents=True)
    build_index()
    build_getting_started()
    build_tools_index()
    for i, t in enumerate(TOOLS):
        build_tool_page(i, t)
    build_online()
    build_troubleshooting()
    build_contribute()
    build_404()
    build_indexes()
    build_repo_meta()
    total = len(TOOLS) + len(WEB_CATS) + 6
    print(f"built {total} pages, {len(TOOLS)} tools, {len(WEB_SITES)} online sites")


if __name__ == "__main__":
    main()
