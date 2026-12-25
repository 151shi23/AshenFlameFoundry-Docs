# -*- coding: utf-8 -*-
"""AshenFlame Foundry 官方文档站生成器（零第三方依赖）。

用法：
    python build.py

结构：大分类（section）→ 小分类（group）→ 子分类（subgroup）→ 页面（leaf）。
内容源：content.py（本地功能 / 全局报错）、pages.py（静态页正文）、
structure.py（目录结构）、data/web_tools.json（在线站点）。
"""
import html
import json
import re
import shutil
import subprocess
import time
from pathlib import Path

from seo import PAGE_SEO
from urllib.parse import quote

from content import CATEGORIES, TOOLS, GLOBAL_ERRORS
from pages import PAGES
from structure import (LOCAL_SUBS, WEB_GROUPS, ERROR_GROUPS, START_SUBS,
                       COLLECT_SUBS, RELEASE_SUBS, DEV_SUBS, PLUGIN_SUBS, CONTRIBUTE_SUBS,
                       SECTION_DESC)

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://151shi23.github.io/AshenFlameFoundry-Docs"
REPO_URL = "https://github.com/151shi23/AshenFlameFoundry-Docs"
MAIN_REPO_URL = "https://github.com/151shi23/AshenFlameFoundry"
SITE_NAME = "AshenFlame Foundry 文档"
VERSION_LABEL = "v5.85"

CONTACT_EMAIL = "1871915299@qq.com"

# 重点讲解功能：功能页会额外展开「重点讲解」小节
FEATURED = {
    "save-to-model", "bedrock-to-java", "netease-decrypt", "3d-preview",
    "png-to-model", "bedrock-pack-to-java", "plaza", "p3d-tools",
    "blender-render", "job-center", "local-player", "magicloader",
}

CONTRIBUTORS = [
    ("151shi123（123）", "开发人员", "个人移植开发工具，不属于任何团队与组织；移植（桌面版 Mineways → 安卓）与全部实现均由开发者本人主导。", "https://github.com/151shi23"),
    ("WINDQI2380570091", "贡献人员 · 界面与主题", "浅色主题、Google Sans 字体、设计令牌与连续曲率圆角（PR #1）。", "https://github.com/151shi23/AshenFlameFoundry/pulls"),
    ("ZERO寂零", "贡献人员 · 策划与新功能建议", "功能取舍与优先级、方向提案；不少工具入口与改进建议最初来自他的提案。", "https://github.com/ZEROJILING"),
    ("赤犹", "贡献人员 · 测试", "测试反馈：找出导出选项失效、3D 预览、0 方块、玻璃漏导、维度错误、选择器三态等多个问题并给出可复现现象与日志。", "https://github.com/151shi23/AshenFlameFoundry"),
    ("犟去", "特别感谢", "感谢在反馈、测试与建议上的帮助。", ""),
    ("天雨", "特别感谢", "感谢在反馈、测试与建议上的帮助。", ""),
]

# ── 主题图标（线性，24 网格） ──────────────────────────────────────
ICON = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    "theme": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>',
    "github": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.56v-2.17c-3.2.7-3.87-1.36-3.87-1.36-.52-1.33-1.28-1.68-1.28-1.68-1.04-.71.08-.7.08-.7 1.15.08 1.76 1.18 1.76 1.18 1.03 1.75 2.69 1.25 3.35.95.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.25.45-2.28 1.18-3.08-.12-.29-.51-1.46.11-3.05 0 0 .96-.31 3.15 1.18a10.9 10.9 0 0 1 5.74 0c2.19-1.49 3.15-1.18 3.15-1.18.62 1.59.23 2.76.11 3.05.74.8 1.18 1.83 1.18 3.08 0 4.41-2.69 5.39-5.25 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.68.8.56A11.5 11.5 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/></svg>',
    "edit": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4l10.5-10.5a2.1 2.1 0 0 0-3-3L5 17v3z"/><path d="M13.5 6.5l3 3"/></svg>',
}


def asset_v(name):
    """静态资源版本号：取文件内容短哈希，改样式/脚本后 URL 自动变，避免浏览器用旧缓存。"""
    import hashlib
    p = ROOT / "assets" / name
    try:
        return hashlib.md5(p.read_bytes()).hexdigest()[:8]
    except Exception:
        return "1"


def logo_img(prefix, cls="brand-logo", size=28, alt="AshenFlame Foundry"):
    return f'<img class="{cls}" src="{prefix}assets/logo.png" alt="{esc(alt)}" width="{size}" height="{size}">'


# ── 数据 ───────────────────────────────────────────────────────────

CAT_BY_ID = {c["id"]: c for c in CATEGORIES}
TOOL_BY_SLUG = {t["slug"]: t for t in TOOLS}
SUBS_BY_CAT = {c["id"]: LOCAL_SUBS[c["id"]] for c in CATEGORIES}
SLUG_TO_SUB = {}
for _c, _subs in SUBS_BY_CAT.items():
    for _sid, _stitle, _sdesc, _slugs in _subs:
        for _s in _slugs:
            SLUG_TO_SUB[_s] = (_sid, _stitle, _sdesc)

WEB = json.loads((ROOT / "data" / "web_tools.json").read_text(encoding="utf-8"))
WEB_CATS = [{"id": c[0], "name": c[1], "desc": c[2]} for c in WEB["cats"]]
WEB_CAT_BY_ID = {c["id"]: c for c in WEB_CATS}
WEB_SITES = [{"title": r[0], "desc": r[1], "url": r[2], "tags": r[3], "cat": r[4] if len(r) > 4 else ""} for r in WEB["web"]]

ERR_BY_SLUG = {}
ERR_SECTION = []  # [(gid, gtitle, gdesc, [(slug, title, idx)])]
for _gid, _gtitle, _gdesc, _items in ERROR_GROUPS:
    _leaves = []
    for _slug, _title, _idx in _items:
        _leaves.append((_slug, _title, _idx))
        ERR_BY_SLUG[_slug] = (_gid, _idx)
    ERR_SECTION.append((_gid, _gtitle, _gdesc, _leaves))


def mdcode(s):
    """把 `code` 反引号转成 <code>。"""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", s or "")


def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return html.unescape(re.sub(r"\s+", " ", s)).strip()


def esc(s):
    return html.escape(s or "", quote=True)


def first_sentence(s, limit=96):
    s = strip_tags(mdcode(s))
    for sep in ("。", "；", "，"):
        i = s.find(sep)
        if 12 <= i <= limit:
            return s[:i] + ("。" if sep != "，" else "。")
    return s if len(s) <= limit else s[:limit] + "…"


def abs_url(path):
    return f"{SITE_URL}/{path}"


# ── 导航树：大分类 → 小分类 → 子分类 → 页面 ─────────────────────────

def page_node(title, path):
    pg = PAGES.get(path, {})
    return {"title": title, "path": path, "desc": pg.get("desc", "")}


def group_nodes(groups):
    out = []
    for gid, gtitle, gdesc, pages in groups:
        out.append({"id": gid, "title": gtitle, "desc": gdesc,
                    "children": [page_node(t, p) for t, p in pages]})
    return out


def sub_nodes(subs):
    """子分类：带 sub 标记、没有独立页面，只在侧栏与落地页里分组展示。"""
    return [{"id": sid, "title": stitle, "desc": sdesc, "sub": True,
             "children": [page_node(t, p) for t, p in pages]}
            for sid, stitle, sdesc, pages in subs]


def count_leaves(n):
    if n.get("children"):
        return sum(count_leaves(c) for c in n["children"])
    return 1 if n.get("path") else 0


def nav_tree():
    # ── 基础 · 功能手册
    local_children = []
    for c in CATEGORIES:
        subs = SUBS_BY_CAT[c["id"]]
        local_children.append({
            "id": c["id"], "title": c["name"], "path": f"local/{c['id']}/index.html",
            "desc": c["desc"], "badge": str(sum(len(x[3]) for x in subs)),
            "children": [
                {"id": sid, "title": stitle, "desc": sdesc, "sub": True, "children": [
                    {"title": TOOL_BY_SLUG[s]["name"], "path": f"local/{c['id']}/{s}.html",
                     "tool": s, "desc": first_sentence(TOOL_BY_SLUG[s]["summary"])}
                    for s in slugs]}
                for sid, stitle, sdesc, slugs in subs
            ],
        })

    # ── 基础 · 在线工具
    online_children = []
    for gid, gtitle, gdesc, cids in WEB_GROUPS:
        children = []
        for cid in cids:
            c = WEB_CAT_BY_ID[cid]
            n = sum(1 for s in WEB_SITES if s["cat"] == cid)
            children.append({"title": c["name"], "path": f"online/{cid}.html",
                             "desc": c["desc"], "badge": str(n), "cat": cid})
        online_children.append({"id": gid, "title": gtitle, "desc": gdesc, "children": children})

    # ── 基础 · 报错排查
    err_children = []
    for gid, gtitle, gdesc, leaves in ERR_SECTION:
        err_children.append({"id": gid, "title": gtitle, "desc": gdesc, "children": [
            {"title": t, "path": f"errors/{slug}.html", "desc": gdesc, "err": slug}
            for slug, t, _idx in leaves]})

    base = {
        "id": "base", "title": "基础", "path": "base/index.html", "desc": SECTION_DESC["base"],
        "children": [
            {"id": "start", "title": "教程", "path": "start/index.html",
             "desc": "文档重点：按入门 → 配置 → 核心教程 → 常见麻烦 → 词典分类，每篇都写到点哪里、看到什么、怎么算成功。",
             "children": sub_nodes(START_SUBS)},
            {"id": "errors", "title": "故障排查", "path": "errors/index.html",
             "desc": f"出问题了查这里：{len(GLOBAL_ERRORS)} 个分组，每条都有怎么回事、照这样做的步骤和还不行时找谁。",
             "children": err_children},
            {"id": "local", "title": "功能手册", "path": "local/index.html",
             "desc": f"{len(TOOLS)} 个本机功能，按 {len(CATEGORIES)} 个小分类、{sum(len(v) for v in SUBS_BY_CAT.values())} 个子分类组织，每项一页。",
             "children": local_children},
            {"id": "online", "title": "在线工具", "path": "online/index.html",
             "desc": f"{len(WEB_SITES)} 个在线站点，分 3 组、{len(WEB_CATS)} 类，附原始链接。",
             "children": online_children},
        ],
    }
    for ch in base["children"]:
        if ch["id"] == "local":
            ch["badge"] = f"{count_leaves(ch)} 项"
        elif ch["id"] == "online":
            ch["badge"] = f"{count_leaves(ch)} 站"
        elif ch["id"] == "errors":
            ch["badge"] = f"{len(GLOBAL_ERRORS)} 组"
        else:
            ch["badge"] = f"{count_leaves(ch)} 篇"

    # ── 开发
    dev = {
        "id": "dev", "title": "开发", "path": "dev/index.html", "desc": SECTION_DESC["dev"],
        "children": [
            {"id": "collect", "title": "资源与收录", "desc": "把资源上架到资源广场，或推荐一个好用的网站",
             "children": sub_nodes(COLLECT_SUBS)},
            {"id": "release", "title": "发版", "desc": "从改版本号到构建、签名出包、写更新说明",
             "children": sub_nodes(RELEASE_SUBS)},
            {"id": "devdev", "title": "二次开发", "desc": "本地功能层、任务中心、统一 Kit 与主题令牌",
             "children": sub_nodes(DEV_SUBS)},
            {"id": "plugin", "title": "插件开发", "path": "plugin/index.html",
             "desc": "已实现：网页功能、站点、主题与节庆、内容包、注入、能力桥、原生界面改写、整页接管、声明式组件、管理钩子与原生 dex/so；17 页，含全量参考与排错。",
             "children": sub_nodes(PLUGIN_SUBS)},
        ],
    }

    # ── 贡献
    contribute = {
        "id": "contribute", "title": "贡献", "path": "contribute/index.html",
        "desc": SECTION_DESC["contribute"],
        "children": group_nodes(CONTRIBUTE_SUBS),
    }

    return [base, dev, contribute]


NAV = nav_tree()


def flatten(node):
    """节点下所有可点击页面（深度优先）。"""
    if node.get("path"):
        yield node
    for ch in node.get("children", []):
        yield from flatten(ch)


LEAVES = []
for _sec in NAV:
    LEAVES.extend(flatten(_sec))
# 去掉首页在开始使用里重复出现的问题：index.html 只保留一次
_seen, _leaves2 = set(), []
for _n in LEAVES:
    if _n["path"] in _seen:
        continue
    _seen.add(_n["path"])
    _leaves2.append(_n)
LEAVES = _leaves2
LEAF_BY_PATH = {n["path"]: n for n in LEAVES}
PATH_ORDER = [n["path"] for n in LEAVES]


def find_trail(target, nodes=None, ancestors=()):
    """返回从大分类到目标节点的祖先链（含目标）。"""
    if nodes is None:
        nodes = NAV
    for n in nodes:
        chain = ancestors + (n,)
        if n.get("path") == target:
            return list(chain)
        if n.get("children"):
            got = find_trail(target, n["children"], chain)
            if got:
                return got
    return None


_sec_children_cache = {}


def contains_path(node, target):
    return any(x.get("path") == target for x in flatten(node))


def section_titles():
    d = {}
    for n in LEAVES:
        tr = find_trail(n["path"]) or []
        parts = [x["title"] for x in tr if not x.get("sub") and x is not n]
        d[n["path"]] = parts
    return d


# ── 组件 ───────────────────────────────────────────────────────────

def sidebar_html(active, prefix):
    """侧栏导航：三级都可折叠（大分类 / 小分类 / 子分类）。

    每一级都是 <details>，只有「当前页所在的链路」默认展开（带 has-active 类），
    其余默认收起 —— 一屏能看完全部分类，点开才看到叶子。
    """
    def act_open(node):
        return contains_path(node, active)

    out = ['<nav class="nav" aria-label="文档导航">']
    out.append(
        '<div class="nav-tools">'
        '<button type="button" class="nav-tool" data-nav-expand>展开全部</button>'
        '<button type="button" class="nav-tool" data-nav-collapse>只看当前</button>'
        '</div>')
    for sec in NAV:
        sec_active = active == sec.get("path")
        sec_open = act_open(sec) or sec_active
        key = sec.get("id") or sec.get("title", "")
        out.append(f'<details class="nav-sec{" has-active" if sec_open else ""}" data-nav-key="sec:{esc(key)}"{" open" if sec_open else ""}>')
        n_group = len([g for g in sec.get("children", []) if g.get("children")])
        out.append(
            f'<summary class="nav-sec-sum">'
            f'<a class="nav-sec-link{" is-active" if sec_active else ""}" href="{prefix}{sec["path"]}">{esc(sec["title"])}</a>'
            + (f'<span class="nav-count">{n_group} 组</span>' if n_group else "")
            + '</summary>')
        out.append('<div class="nav-body nav-sec-body">')
        for g in sec["children"]:
            # 组首页（plugin/index.html 等）本身不在任何子分类里：默认展开本组及其全部子分组，
            # 否则一进来只看到「开始/清单与包/…」标题，看不到具体页面。
            g_landing = active == g.get("path")
            g_open = act_open(g) or sec_active or g_landing
            open_attr = " open" if g_open else ""
            gkey = g.get("id") or g.get("title", "")
            badge = f'<span class="nav-count">{esc(g["badge"])}</span>' if g.get("badge") else ""
            res = '<span class="nav-tag">预留</span>' if g.get("reserved") else ""
            out.append(f'<details class="nav-group{" has-active" if g_open else ""}" data-nav-key="grp:{esc(str(key))}/{esc(str(gkey))}"{open_attr}>'
                       f'<summary><span class="sg-title">{esc(g["title"])}{res}</span>{badge}</summary>')
            out.append('<div class="nav-body nav-group-body">')
            for ch in g.get("children", []):
                if ch.get("children"):
                    ch_open = act_open(ch) or g_landing
                    ckey = ch.get("id") or ch.get("title", "")
                    out.append(f'<details class="nav-subgroup{" has-active" if ch_open else ""}" data-nav-key="sub:{esc(str(key))}/{esc(str(gkey))}/{esc(str(ckey))}"{" open" if ch_open else ""}>')
                    out.append(f'<summary class="nav-sub">{esc(ch["title"])}</summary>')
                    out.append('<div class="nav-body nav-subgroup-body">')
                    if ch.get("path"):
                        act = " is-active" if ch["path"] == active else ""
                        out.append(f'<a class="nav-sub-link{act}" href="{prefix}{ch["path"]}">概览</a>')
                    for sc in ch["children"]:
                        if sc.get("children"):
                            sc_open = act_open(sc)
                            skey = sc.get("id") or sc.get("title", "")
                            out.append(f'<details class="nav-subgroup nav-subgroup2{" has-active" if sc_open else ""}" data-nav-key="sub2:{esc(str(key))}/{esc(str(gkey))}/{esc(str(ckey))}/{esc(str(skey))}"{" open" if sc_open else ""}>')
                            out.append(f'<summary class="nav-sub nav-sub2">{esc(sc["title"])}</summary>')
                            out.append('<div class="nav-body nav-subgroup-body">')
                            for leaf in sc["children"]:
                                out.append(nav_link(leaf, active, prefix, "nav-link nav-leaf nav-leaf2"))
                            out.append('</div></details>')
                        else:
                            out.append(nav_link(sc, active, prefix, "nav-link nav-leaf"))
                    out.append('</div></details>')
                else:
                    out.append(nav_link(ch, active, prefix))
            out.append("</div></details>")
        out.append("</div></details>")
    out.append("</nav>")
    return "\n".join(out)


def nav_link(node, active, prefix, cls="nav-link"):
    if not node.get("path"):
        return ""
    act = " is-active" if node["path"] == active else ""
    badge = f'<span class="nav-count">{esc(node["badge"])}</span>' if node.get("badge") else ""
    return f'<a class="{cls}{act}" href="{prefix}{node["path"]}">{esc(node["title"])}{badge}</a>'


def crumbs_for(active):
    """面包屑：首页 + 祖先（大分类 / 小分类 / 子分类）+ 当前页。"""
    trail = find_trail(active)
    if not trail:
        return [("首页", "index.html")]
    out = [("首页", "index.html")]
    current_sec = None
    for i, n in enumerate(trail):
        last = i == len(trail) - 1
        title = n["title"]
        if n.get("sub") or (n.get("children") and not n.get("path")):
            # 子分类 / 无独立页面的分组：锚到父级页面
            parent = trail[i - 1] if i > 0 else None
            href = f'{parent["path"]}#{n.get("id", "")}' if parent and parent.get("path") else None
        elif last:
            href = None
        else:
            href = n.get("path")
        if href == "index.html" and len(out) == 1 and not last:
            # 站点首页即当前文档首页，不重复列
            continue
        if href == active:
            href = None
        out.append((title, href))
    # 去重相邻同名
    res = []
    for t, h in out:
        if res and res[-1][0] == t and h is None:
            continue
        res.append((t, h))
    return res


def breadcrumb_html(active, prefix):
    items = crumbs_for(active)
    parts = []
    for i, (label, href) in enumerate(items):
        if i:
            # 手机上只保留「首页 / 当前页」，中间的层级与分隔符都隐藏
            mid = i < len(items) - 1
            parts.append(f'<span class="sep{" sep-mid" if mid else ""}" aria-hidden="true">/</span>')
        mid_item = 0 < i < len(items) - 1
        cls = ' class="crumb-mid"' if mid_item else ""
        if href:
            parts.append(f'<a{cls} href="{prefix}{href}">{esc(label)}</a>')
        else:
            parts.append(f'<span{cls} aria-current="page">{esc(label)}</span>')
    return '<nav class="breadcrumb" aria-label="面包屑">' + "".join(parts) + "</nav>"


def breadcrumb_ld(active):
    items = crumbs_for(active)
    arr = []
    for i, (label, href) in enumerate(items):
        u = SITE_URL + "/" if (href or active) == "index.html" and i == 0 else abs_url(href or active)
        arr.append({"@type": "ListItem", "position": i + 1, "name": label, "item": u})
    return {"@type": "BreadcrumbList", "itemListElement": arr}


def prev_next_html(active, prefix):
    try:
        idx = PATH_ORDER.index(active)
    except ValueError:
        return ""
    prev_n = LEAVES[idx - 1] if idx > 0 else None
    next_n = LEAVES[idx + 1] if idx < len(LEAVES) - 1 else None
    parts = ['<nav class="pager" aria-label="上一页 / 下一页">']
    if prev_n:
        parts.append(f'<a class="pager-prev" href="{prefix}{prev_n["path"]}"><span>上一页</span>{esc(prev_n["title"])}</a>')
    else:
        parts.append("<span></span>")
    if next_n:
        parts.append(f'<a class="pager-next" href="{prefix}{next_n["path"]}"><span>下一页</span>{esc(next_n["title"])}</a>')
    else:
        parts.append("<span></span>")
    parts.append("</nav>")
    return "".join(parts)


def toc_html(toc):
    if not toc:
        return ""
    links = "".join(f'<a href="#{i}">{esc(label)}</a>' for i, label in toc)
    return (f'<details class="toc" open aria-label="本页目录">'
            f'<summary class="toc-title">本页目录</summary>{links}</details>')


def toc_mobile(toc):
    if not toc:
        return ""
    links = "".join(f'<a href="#{i}">{esc(label)}</a>' for i, label in toc)
    return (f'<details class="toc-inline"><summary>本页目录</summary><div class="toc-inline-body">{links}</div></details>')


TOP_NAV = [
    ("基础", "base/index.html"),
    ("开发", "dev/index.html"),
    ("贡献", "contribute/index.html"),
]

_SEC_BY_PREFIX = {
    "base": "base/index.html",
    "start": "base/index.html",
    "tutorials": "base/index.html",
    "local": "base/index.html",
    "online": "base/index.html",
    "errors": "base/index.html",
    "dev": "dev/index.html",
    "advanced": "dev/index.html",
    "plugin": "dev/index.html",
    "contribute": "contribute/index.html",
}


def top_section(active):
    seg = (active or "").split("/")[0]
    return _SEC_BY_PREFIX.get(seg, "")


def toc_key(active):
    if active == "index.html":
        return ""
    return top_section(active)


def page_shell(rel_path, title, desc, body, toc=None, active="", jsonld=None, edit_source="build.py", wide=False):
    # 集中式 SEO 覆盖（seo.py），没配的页面沿用调用方传进来的默认值
    _seo = PAGE_SEO.get(rel_path)
    if _seo:
        title = _seo.get("title") or title
        desc = _seo.get("desc") or desc
        if _seo.get("kw") and jsonld is not None:
            jsonld["keywords"] = _seo["kw"]
    depth = rel_path.count("/")
    prefix = "../" * depth
    active = active or rel_path
    full_title = f"{title} · {SITE_NAME}"
    desc = strip_tags(desc) if desc else SITE_NAME
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    body = re.sub(r'<table\b.*?</table>', lambda m: f'<div class="table-wrap">{m.group(0)}</div>', body, flags=re.S)
    t_html = toc_html(toc)
    mobile_toc = toc_mobile(toc)
    if mobile_toc and "</h1>" in body:
        # 手机上目录放在标题之后、导语之前，先看到标题再看到目录
        body = body.replace("</h1>", "</h1>\n" + mobile_toc, 1)
    elif mobile_toc and "<article" in body:
        body = body.replace("<article", mobile_toc + "\n<article", 1)
    main_cls = "content content-wide" if wide else "content"

    # 正文顶部：适用版本 + 最近更新（首页与 404 不显示，首页标题里已有版本）
    ver_html = ""
    if rel_path not in ("index.html", "404.html"):
        upd = page_updated(rel_path)
        ver = page_version(rel_path)
        upd_txt = f'<span class="doc-ver-item">最近更新 <time datetime="{esc(upd)}">{esc(upd)}</time></span>' if upd else ''
        ver_html = (f'<div class="doc-ver" aria-label="适用版本与更新时间">'
                    f'<span class="doc-ver-chip">适用版本 <b>{esc(ver)}</b></span>'
                    f'{upd_txt}</div>')
        if "</h1>" in body:
            body = body.replace("</h1>", "</h1>\n" + ver_html, 1)
        elif "<article" in body:
            body = re.sub(r'(<article[^>]*>)', lambda m: m.group(1) + "\n" + ver_html, body, count=1)
        else:
            body = ver_html + "\n" + body

    nav_links = "".join(
        f'<a class="topnav-link{" is-active" if key == toc_key(active) else ""}" href="{prefix}{key}">{esc(label)}</a>'
        for label, key in TOP_NAV)

    issue_title = quote(f"[文档] {title}")
    issue_body = quote(f"页面：{abs_url(rel_path)}\n\n问题描述：\n")
    edit_url = f'{REPO_URL}/edit/main/{edit_source}'
    issue_url = f'{REPO_URL}/issues/new?title={issue_title}&body={issue_body}'

    doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(abs_url(rel_path))}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(abs_url(rel_path))}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#09090b" media="(prefers-color-scheme: dark)">
<meta name="msvalidate.01" content="213AA91B19479FCCCD53052372A404ED">
<link rel="icon" type="image/png" sizes="32x32" href="{prefix}assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="{prefix}assets/favicon-64.png">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{prefix}assets/style.css?v={asset_v('style.css')}">
<link rel="alternate" type="text/plain" title="llms.txt" href="{prefix}llms.txt">
{ld}
</head>
<body>
<a class="skip" href="#content">跳到正文</a>
<div class="read-progress" aria-hidden="true"><span data-read-progress></span></div>
<header class="topbar">
  <button class="icon-btn nav-toggle" type="button" data-nav-toggle aria-label="打开文档目录">{ICON['menu']}</button>
  <a class="brand" href="{prefix}index.html">
    {logo_img(prefix, "brand-logo", 26)}
    <span class="brand-name">AshenFlame Foundry</span>
    <span class="brand-name-short">烬火文档</span>
    <span class="brand-sub">文档</span>
  </a>
  <nav class="topnav" aria-label="主导航">{nav_links}</nav>
  <a class="to-site" href="https://151shi23.github.io/ACE-.github.io/" target="_blank" rel="noopener" title="打开 AFF 官网">官网<span aria-hidden="true">↗</span></a>
  <div class="topbar-spacer"></div>
  <div class="search" role="search">
    {ICON['search']}
    <input type="search" placeholder="搜索文档" aria-label="搜索文档" data-search autocomplete="off" spellcheck="false">
    <kbd class="search-kbd" aria-hidden="true">/</kbd>
    <div class="search-panel" data-search-panel hidden></div>
  </div>
  <button class="icon-btn search-toggle" type="button" data-search-toggle aria-label="搜索文档">{ICON['search']}</button>
  <a class="icon-btn" href="{REPO_URL}" target="_blank" rel="noopener" aria-label="GitHub 仓库">{ICON['github']}</a>
  <button class="icon-btn" type="button" data-theme-toggle aria-label="切换深浅色">{ICON['theme']}</button>
</header>
<div class="ticker" aria-label="开发与致谢名单">
  <div class="ticker-track"><span class="ticker-item">开发人员：151shi123（123）　贡献人员：WINDQI2380570091　ZERO寂零　赤犹　特别感谢：犟去　天雨</span><span class="ticker-item" aria-hidden="true">开发人员：151shi123（123）　贡献人员：WINDQI2380570091　ZERO寂零　赤犹　特别感谢：犟去　天雨</span><span class="ticker-item" aria-hidden="true">开发人员：151shi123（123）　贡献人员：WINDQI2380570091　ZERO寂零　赤犹　特别感谢：犟去　天雨</span><span class="ticker-item" aria-hidden="true">开发人员：151shi123（123）　贡献人员：WINDQI2380570091　ZERO寂零　赤犹　特别感谢：犟去　天雨</span><span class="ticker-item" aria-hidden="true">开发人员：151shi123（123）　贡献人员：WINDQI2380570091　ZERO寂零　赤犹　特别感谢：犟去　天雨</span><span class="ticker-item" aria-hidden="true">开发人员：151shi123（123）　贡献人员：WINDQI2380570091　ZERO寂零　赤犹　特别感谢：犟去　天雨</span></div>
</div>


<div class="backdrop" data-nav-toggle></div>
<div class="layout">
  <aside class="sidebar" id="sidebar" aria-label="文档目录">
    {sidebar_html(active, prefix)}
    <div class="side-cta">
      <div class="side-cta-title">参与改进</div>
      <a href="{prefix}contribute/guide.html">贡献指南</a>
      <a href="{prefix}contribute/credits.html#contact">联系与反馈</a>
      <a href="{REPO_URL}/edit/main/assets/style.css" target="_blank" rel="noopener">修改此界面</a>
      <a href="https://151shi23.github.io/ACE-.github.io/" target="_blank" rel="noopener">官网首页 ↗</a>
      <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub 仓库</a>
    </div>
  </aside>
  <div class="content-col">
    <main class="{main_cls}" id="content">
{body}
    </main>
    {prev_next_html(active, prefix)}
    <footer class="page-foot">
      <div class="foot-meta">开发人员 151shi123（123） · 联系 <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> · <a href="{prefix}contribute/credits.html">署名与许可</a></div>
      <div class="foot-actions">
        <a href="{edit_url}" target="_blank" rel="noopener">{ICON['edit']}修改此页</a>
        <a href="{REPO_URL}/edit/main/assets/style.css" target="_blank" rel="noopener">{ICON['edit']}修改此界面</a>
        <a href="{issue_url}" target="_blank" rel="noopener">问题反馈</a>
      </div>
    </footer>
  </div>
  {t_html}
</div>
<div class="read-pct" aria-hidden="true" data-read-pct>已读 <b>0%</b></div>
<button class="to-top" type="button" aria-label="回到顶部" data-to-top>
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5.5 11.5L12 5l6.5 6.5"/></svg>
</button>
<script>window.__BASE__ = "{prefix}";</script>
<script src="{prefix}assets/app.js?v={asset_v('app.js')}" defer></script>
</body>
</html>
"""
    out = ROOT / rel_path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")


# ── 首页 ───────────────────────────────────────────────────────────

HOME_ICONS = {
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H20v3H6.5A2.5 2.5 0 0 1 4 20.5z"/></svg>',
    "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>',
    "rocket": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3c3.5 2 5.5 5.5 5.5 9.5L15 16H9l-2.5-3.5C6.5 8.5 8.5 5 12 3z"/><circle cx="12" cy="10" r="1.6"/><path d="M9 16l-2 4 4-1.5M15 16l2 4-4-1.5"/></svg>',
    "puzzle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M10 4h4v2.2a1.8 1.8 0 1 0 3.6 0V4H20v4h-2.2a1.8 1.8 0 1 0 0 3.6H20V20h-4v-2.2a1.8 1.8 0 1 0-3.6 0V20H4v-4h2.2a1.8 1.8 0 1 0 0-3.6H4V4h6z"/></svg>',
    "alert": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4l9 15.5H3z"/><path d="M12 10v4.2M12 17.2v.3"/></svg>',
    "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5.2a3.2 3.2 0 0 1 0 5.6M17.5 14.4c2 .7 3.5 2.6 3.5 5.1"/></svg>',
}


def build_home():
    counts = {sec["id"]: len({x["path"] for x in flatten(sec)}) for sec in NAV}
    n_tool_cats = len(CATEGORIES)
    n_web_cats = len(WEB_CATS)

    steps = [
        ("1", "先认识它", "start/what-is.html", "它是什么、能做什么、本地功能和在线工具有什么区别。", "约 2 分钟"),
        ("2", "5 分钟上手", "start/quickstart.html", "从安装到跑通第一个功能，每一步只写点哪里、看到什么。", "约 5 分钟"),
        ("3", "照着教程做一遍", "start/flow-model.html", "核心教程：存档转模型、基岩转 Java、网易存档、材质包、图片转模型等。", "按需查看"),
    ]
    steps_html = "".join(
        f'<li class="start-card"><span class="step-no">{n}</span><h3><a href="{href}">{esc(title)}</a></h3>'
        f'<p>{esc(desc)}</p><span class="step-meta">{esc(meta)}</span></li>'
        for n, title, href, desc, meta in steps)

    cards = [
        ("book", "基础", f"{counts['base']} 篇 · 面向使用者", "base/index.html",
         "教程（重点，详细分类）、故障排查（每条给步骤与渠道）、功能手册（50 个本机功能）与在线工具（132 个站点）。"),
        ("rocket", "开发", f"{counts['dev']} 篇 · 面向作者与维护者", "dev/index.html",
         "上架资源、推荐收录网站、发版与构建签名、二次开发接口，以及插件开发。"),
        ("users", "贡献", f"{counts['contribute']} 篇 · 面向贡献者", "contribute/index.html",
         "怎么改文档、写作规范、署名口径、联系与反馈。"),
    ]
    cards_html = "".join(
        f'<a class="section-card" href="{href}"><span class="sc-icon">{HOME_ICONS[icon]}</span>'
        f'<h3>{esc(title)}<span class="sc-meta">{esc(meta)}</span></h3><p>{esc(desc)}</p>'
        f'<span class="sc-go">进入<span aria-hidden="true">→</span></span></a>'
        for icon, title, meta, href, desc in cards)

    quick_groups = [
        ("上手与教程", [
            ("存档转模型", "把 Java 存档导出成带贴图的 OBJ", "local/world/save-to-model.html"),
            ("基岩转 Java", "基岩版存档先转 Java 再导出", "start/flow-convert.html"),
            ("材质包与自定义材质", "用自己的材质导出模型", "start/t-pack.html"),
            ("图片转模型", "把像素画变成 3D 方块模型", "start/t-png2model.html"),
            ("资源广场怎么用", "找资源、下载限额与导入", "start/t-plaza.html"),
            ("术语表", "不认识的词在这里查", "start/glossary.html"),
        ]),
        ("遇到问题", [
            ("下载慢与 GitHub 访问不了", "换网络、镜像链接与断点续传", "start/t-slow-download.html"),
            ("安装、更新与卸载", "设备要求、更新弹窗、解析包错误与卸载清理", "start/install.html"),
            ("数据与文件位置", "找不到导出的文件、空间不足怎么清", "start/storage.html"),
            ("权限、Shizuku 与兼容性", "每个权限用在哪、Shizuku 怎么装", "start/permissions.html"),
            ("常见问题", "第一次用最常问的问题", "start/faq.html"),
            ("联系与反馈", "邮箱、反馈模板与响应说明", "contribute/credits.html#contact"),
        ]),
        ("资源与开发", [
            ("上架资源与推荐收录", "投稿资源到资源广场、推荐在线网站", "advanced/publish-resource.html"),
            ("构建、签名与发布", "构建环境、签名证书、出包核验与发 Release", "advanced/release.html"),
            ("界面主题令牌与新增本地功能", "主题令牌、一条声明接入新功能", "advanced/ui-theme.html"),
            ("接入任务中心与统一层 Kit", "耗时任务排队、提示/分享/存储统一层", "advanced/jobcenter-dev.html"),
            ("插件开发", "网页功能、站点、主题与安全边界", "plugin/overview.html"),
            ("贡献指南与写作规范", "怎么改文档、写作规范与自检", "contribute/guide.html"),
        ]),
    ]
    quick_html = "".join(
        f'<section class="quick-col"><h3>{esc(gname)}</h3>'
        + "".join(
            f'<a class="quick-item" href="{href}"><b>{esc(title)}</b><span>{esc(desc)}</span></a>'
            for title, desc, href in items)
        + "</section>"
        for gname, items in quick_groups)

    body = f"""
<section class="home-hero">
  <div class="home-hero-top">
    {logo_img("", "home-logo", 56, "AshenFlame Foundry 图标")}
    <div class="home-hero-text">
      <p class="eyebrow">官方文档 · {VERSION_LABEL}+ · 最近更新 {page_updated("index.html")}</p>
      <h1>AshenFlame Foundry 文档</h1>
      <p class="lead"><span class="lead-wide">烬火工具箱的使用文档，分三大分类：<b>基础</b>（<b>教程</b>、<b>故障排查</b>、功能手册、在线工具）、<b>开发</b>（上架资源、发版、二次开发、插件开发）、<b>贡献</b>（改文档与联系）。教程是文档重点，按入门 / 配置 / 核心教程 / 常见麻烦 / 词典与问答组织。</span><span class="lead-narrow">烬火工具箱官方文档：教程、故障排查、功能手册与在线工具，按你要做的事分类。</span></p>
    </div>
  </div>
  <div class="home-hero-actions">
    <a class="btn primary" href="start/what-is.html">我是新手，从这里开始</a>
    <a class="btn" href="local/index.html">按功能查找</a>
    <a class="btn" href="start/probe.html">识别当前功能并看教程</a>
    <a class="btn" href="https://151shi23.github.io/ACE-.github.io/" target="_blank" rel="noopener">访问官网 ↗</a>
  </div>
  <ul class="home-stats">
    <li><b>{len(TOOLS)}</b><span>本机功能</span></li>
    <li><b>{len(WEB_SITES)}</b><span>在线工具</span></li>
    <li><b>{counts['base']}</b><span>基础文档</span></li>
    <li><b>{counts['dev']}</b><span>开发文档</span></li>
  </ul>
</section>

<section class="home-block">
  <div class="block-head"><h2>第一次用？按这个顺序</h2><p>三步走完，就知道怎么找功能、怎么操作、出了问题去哪查。</p></div>
  <ol class="start-steps">{steps_html}</ol>
</section>

<section class="home-block">
  <div class="block-head"><h2>文档分区</h2><p>按你要做的事选一个分区。</p></div>
  <div class="section-grid">{cards_html}</div>
</section>

<section class="home-block">
  <div class="block-head"><h2>常用入口</h2><p>按「上手 / 遇到问题 / 资源与开发」分三组，被问得最多的页面都在这里。</p></div>
  <div class="quick-cols">{quick_html}</div>
</section>

<div class="home-note">
  <p><b>联系与反馈</b>：<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> · <a href="contribute/credits.html#contact">反馈模板</a> · <a href="contribute/credits.html">署名与许可</a></p>
  <p><b>给 AI 与爬虫</b>：每个页面都有独立 URL、结构化数据与 <code>meta description</code>，正文不依赖 JavaScript；另提供 <a href="llms.txt">llms.txt</a>、<a href="sitemap.xml">sitemap.xml</a> 与 <a href="search.json">search.json</a>。</p>
</div>
"""
    jsonld = {
        "@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/",
        "inLanguage": "zh-CN",
        "description": "AshenFlame Foundry 工具箱官方文档：详细分类的教程、故障排查与解决、功能手册与在线工具、上架资源与发版。",
        "author": {"@type": "Person", "name": "151shi23"},
    }
    page_shell("index.html", "文档首页",
               f"AshenFlame Foundry 官方文档：{len(TOOLS)} 个本地功能与 {len(WEB_SITES)} 个在线工具的使用、上架资源、发版与报错处理。",
               body, active="index.html", jsonld=jsonld, edit_source="build.py", wide=True)


LANDING = {
    "base": {
        "eyebrow": "基础",
        "title": "使用文档：教程优先",
        "lead": "面向使用者：重点是教程——先按分类看完入门与核心教程，再去功能手册查具体工具、在线工具找网站；出问题到「故障排查」按现象查。",
        "cta": ("我是新手，从这里开始", "start/what-is.html"),
    },
    "dev": {
        "eyebrow": "开发",
        "title": "上架、发版与二次开发",
        "lead": "面向资源作者、站长与维护者：把资源上架到资源广场、推荐网站被收录、新版本从构建签名到发 Release、新增本地功能与统一层 Kit；插件开发已开放，可做网页功能、站点、主题与节庆、内容包、注入、整页接管与管理钩子。",
        "cta": ("先看上架资源", "advanced/publish-resource.html"),
    },
    "contribute": {
        "eyebrow": "贡献",
        "title": "参与文档改进",
        "lead": "文档站是纯静态站点，由内容源生成。修文字、补报错、加页面只需要改内容源；不方便提 PR 也可以直接发邮件。",
        "cta": ("看贡献指南", "contribute/guide.html"),
    },
    "start": {
        "eyebrow": "教程",
        "title": "教程：从第一次打开到熟练",
        "lead": "文档的重点在这里。按「入门 → 配置 → 核心教程 → 常见麻烦 → 词典与问答」分类：先看入门和配置，再按要做的功能挑一篇核心教程照着做。",
        "cta": ("先看 5 分钟上手", "start/quickstart.html"),
    },
    "plugin": {
        "eyebrow": "开发 · 插件",
        "title": "插件开发",
        "lead": "写一个 zip（manifest.json + 网页 / 数据 / 可选 dex 与 so），导入后给工具箱加功能、站点、主题与节庆覆盖，改原生界面与控件，整页接管内置页面，往 Compose 插槽放声明式组件，并参与安装、卸载、崩溃、权限这些管理流程；原生插件在独立 :plugin 进程运行。",
        "cta": ("看插件机制概览", "plugin/overview.html"),
    },
}


def find_nav(node_id, nodes=None):
    for n in (nodes if nodes is not None else NAV):
        if n.get("id") == node_id:
            return n
        r = find_nav(node_id, n.get("children", []))
        if r:
            return r
    return None


def find_nav_path(path, nodes=None):
    for n in (nodes if nodes is not None else NAV):
        if n.get("path") == path:
            return n
        r = find_nav_path(path, n.get("children", []))
        if r:
            return r
    return None


def _leaf_card(ch, prefix):
    return (f'<a class="landing-card" href="{prefix}{ch["path"]}"><h3>{esc(ch["title"])}</h3>'
            f'<p>{esc(ch.get("desc") or "")}</p><span class="sc-go">阅读<span aria-hidden="true">→</span></span></a>')


def build_landing(node_id):
    node = find_nav(node_id)
    meta = LANDING[node_id]
    rel = node["path"]
    prefix = "../"
    blocks = []
    for g in node["children"]:
        gid = g.get("id", "")
        if g.get("children") and g.get("path"):
            # 小分类有自己的页面：标题 + 说明 + 子分类胶囊
            chips = []
            for ch in g["children"]:
                if ch.get("children"):
                    href = ch.get("path") or (g["path"] + "#" + ch.get("id", ""))
                    chips.append(f'<a class="sub-chip" href="{prefix}{href}">{esc(ch["title"])}</a>')
                elif ch.get("path"):
                    chips.append(f'<a class="sub-chip" href="{prefix}{ch["path"]}">{esc(ch["title"])}</a>')
                else:
                    chips.append(f'<span class="sub-chip">{esc(ch["title"])}</span>')
            badge = f'<span class="sc-meta">{esc(g["badge"])}</span>' if g.get("badge") else ""
            blocks.append(
                f'<section class="landing-group" id="{gid}">'
                f'<h2><a href="{prefix}{g["path"]}">{esc(g["title"])}</a>{badge}</h2>'
                + (f'<p class="cat-desc">{esc(g.get("desc", ""))}</p>' if g.get("desc") else "")
                + f'<div class="chip-row">{"".join(chips)}</div></section>')
        elif g.get("children"):
            # 小分类没有独立页面：按子分类分组展示页面卡片
            inner = []
            if all(not x.get("children") for x in g["children"]):
                cards = "".join(_leaf_card(x, prefix) for x in g["children"] if x.get("path"))
                inner.append(f'<div class="landing-grid">{cards}</div>')
            else:
                for ch in g["children"]:
                    if ch.get("children"):
                        title = (f'<a href="{prefix}{ch["path"]}">{esc(ch["title"])}</a>'
                                 if ch.get("path") else esc(ch["title"]))
                        cards = "".join(_leaf_card(x, prefix) for x in ch["children"] if x.get("path"))
                        inner.append(f'<div class="landing-sub"><h3>{title}</h3>'
                                     + (f'<p class="cat-desc">{esc(ch.get("desc", ""))}</p>' if ch.get("desc") else "")
                                     + f'<div class="landing-grid">{cards}</div></div>')
                    elif ch.get("path"):
                        inner.append(f'<div class="landing-grid">{_leaf_card(ch, prefix)}</div>')
            blocks.append(f'<section class="landing-group" id="{gid}">'
                          f'<h2>{esc(g["title"])}</h2>'
                          + (f'<p class="cat-desc">{esc(g.get("desc", ""))}</p>' if g.get("desc") else "")
                          + "".join(inner) + "</section>")
        elif g.get("path"):
            blocks.append(f'<section class="landing-group" id="{gid}">'
                          f'<div class="landing-grid">{_leaf_card(g, prefix)}</div></section>')
    notice = ""
    if node.get("reserved"):
        notice = ('<div class="callout reserved-note"><b>预留分类：</b>插件机制尚未在正式版开放，'
                  '以下页面为规划与草案，字段和接口都可能调整。有想法或想参与内测，发邮件到 '
                  f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>（主题写「插件机制」）。</div>')
    body = f"""
{breadcrumb_html(rel, prefix)}
<article class="doc landing">
<p class="eyebrow">{esc(meta["eyebrow"])}</p>
<h1>{esc(meta["title"])}</h1>
<p class="lead">{esc(meta["lead"])}</p>
{notice}
<div class="hero-actions"><a class="btn primary" href="{prefix}{meta["cta"][1]}">{esc(meta["cta"][0])}</a></div>
{''.join(blocks)}
</article>
"""
    page_shell(rel, meta["title"], meta["lead"], body, toc=None, active=rel,
               edit_source="structure.py", wide=True,
               jsonld={"@context": "https://schema.org", "@type": "CollectionPage", "name": meta["title"],
                       "description": meta["lead"], "url": abs_url(rel), "inLanguage": "zh-CN",
                       "breadcrumb": dict({"@context": "https://schema.org"}, **breadcrumb_ld(rel))})


# ── 静态页（pages.py） ─────────────────────────────────────────────

def plain_block(text):
    """页面 / 功能页顶部的「说人话」白话解释卡片。"""
    if not text:
        return ""
    return (f'<div class="plain-talk"><span class="pt-k">说人话</span>'
            f'<p>{mdcode(text)}</p></div>\n')


def build_static_pages():
    for path, pg in PAGES.items():
        prefix = "../" * path.count("/")
        html = pg["html"].replace("{p}", prefix)
        if pg.get("plain"):
            blk = plain_block(pg["plain"])
            if '<p class="lead">' in html:
                html = re.sub(r'(<p class="lead">.*?</p>\s*)', lambda m: m.group(1) + blk, html, count=1, flags=re.S)
            else:
                html = html.replace("</h1>", "</h1>\n" + blk, 1)
        toc = list(pg.get("toc") or [])
        if not toc:
            # 未显式写 toc 的静态页：从正文的 h2 自动生成「本页目录」
            toc = [(hid, strip_tags(htxt))
                   for hid, htxt in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', html, flags=re.S)]
        if pg.get("chain"):
            items = "".join(f"<li><b>{mdcode(k)}</b>：{mdcode(v)}</li>" for k, v in pg["chain"])
            html += ('\n<h2 id="chain">和其他功能一起用</h2>\n'
                     f'<ul class="chain-list">{items}</ul>')
            toc.append(("chain", "和其他功能一起用"))
        body = f'{breadcrumb_html(path, prefix)}\n<article class="doc">{html}</article>'
        jsonld = {
            "@context": "https://schema.org", "@type": "TechArticle",
            "headline": pg["title"], "description": pg["desc"], "inLanguage": "zh-CN",
            "url": abs_url(path), "author": {"@type": "Person", "name": "151shi23"},
            "breadcrumb": dict({"@context": "https://schema.org"}, **breadcrumb_ld(path)),
        }
        page_shell(path, pg["title"], pg["desc"], body, toc=toc, active=path, jsonld=jsonld, edit_source="pages.py")


# ── 本地功能手册 ───────────────────────────────────────────────────

def build_local_index():
    prefix = "../"
    rows = []
    for c in CATEGORIES:
        subs = SUBS_BY_CAT[c["id"]]
        sub_html = []
        for sid, stitle, sdesc, slugs in subs:
            links = "".join(
                f'<a href="{c["id"]}/{s}.html">{esc(TOOL_BY_SLUG[s]["name"])}</a>'
                + ('<span class="featured-tag">重点</span>' if s in FEATURED else "")
                for s in slugs)
            sub_html.append(f'<div class="subrow"><span class="subrow-name">{esc(stitle)}</span><div class="subrow-links">{links}</div></div>')
        rows.append(f"""<section class="cat-block" id="{c['id']}">
  <h2><a href="{c['id']}/index.html">{esc(c['name'])}</a><span class="count">{sum(len(x[3]) for x in subs)}</span></h2>
  <p class="cat-desc">{esc(c['desc'])}</p>
  <div class="subrows">{''.join(sub_html)}</div>
</section>""")
    body = f"""
{breadcrumb_html("local/index.html", prefix)}
<article class="doc">
<h1>功能手册</h1>
<p class="lead">{len(TOOLS)} 个本机功能，按 {len(CATEGORIES)} 个小分类、{sum(len(v) for v in SUBS_BY_CAT.values())} 个子分类组织。每个功能一页：入口、开始前准备、一步一步做、选项说明、输出位置与常见报错。</p>
{''.join(rows)}
<p class="note">任务中心、消息中心、存储中心属于统一层功能，入口唯一在「关于 → 快捷入口」，见 <a href="about/index.html">统一功能（关于页）</a>。</p>
</article>
"""
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "功能手册",
              "url": abs_url("local/index.html"), "inLanguage": "zh-CN",
              "hasPart": [{"@type": "TechArticle", "name": t["name"], "url": abs_url(f"local/{t['cat']}/{t['slug']}.html")} for t in TOOLS]}
    page_shell("local/index.html", "功能手册", f"全部 {len(TOOLS)} 个本地功能的使用手册，按小分类与子分类组织。",
               body, toc=[(c["id"], c["name"]) for c in CATEGORIES], active="local/index.html", jsonld=jsonld)


def build_category_page(cat):
    cid = cat["id"]
    rel = f"local/{cid}/index.html"
    prefix = "../../"
    subs = SUBS_BY_CAT[cid]
    blocks = []
    toc = []
    for sid, stitle, sdesc, slugs in subs:
        toc.append((sid, stitle))
        items = []
        for s in slugs:
            t = TOOL_BY_SLUG[s]
            items.append(f'<li><a class="doc-item-title" href="{s}.html">{esc(t["name"])}</a><p>{esc(first_sentence(t["summary"], 110))}</p></li>')
        blocks.append(f'<h2 id="{sid}">{esc(stitle)}<span class="count">{len(slugs)}</span></h2>\n<p class="sub-desc">{esc(sdesc)}</p>\n<ul class="doc-list">{"".join(items)}</ul>')
    body = f"""
{breadcrumb_html(rel, prefix)}
<article class="doc">
<h1>{esc(cat["name"])}</h1>
<p class="lead">{esc(cat["desc"])}，共 {sum(len(x[3]) for x in subs)} 个功能。</p>
{''.join(blocks)}
</article>
"""
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": cat["name"],
              "url": abs_url(rel), "inLanguage": "zh-CN",
              "breadcrumb": dict({"@context": "https://schema.org"}, **breadcrumb_ld(rel))}
    page_shell(rel, cat["name"], f"{cat['name']}：{cat['desc']}。", body, toc=toc, active=rel, jsonld=jsonld, edit_source="structure.py")


def build_tool_page(t):
    cat = CAT_BY_ID[t["cat"]]
    sid, stitle, sdesc = SLUG_TO_SUB[t["slug"]]
    rel = f"local/{cat['id']}/{t['slug']}.html"
    prefix = "../../"
    toc = []
    if t.get("requires"):
        toc.append(("requires", "开始前准备"))
    if t.get("scenes"):
        toc.append(("scenes", "什么时候用"))
    toc.append(("steps", "一步一步做"))
    if t.get("chain"):
        toc.append(("chain", "和其他功能联动"))
    if t.get("options"):
        toc.append(("options", "选项说明"))
    toc += [("outputs", "输出与产物"), ("tips", "实用技巧")]
    if t.get("deep"):
        toc.append(("deep", "重点讲解"))
    toc += [("errors", "常见报错"), ("related", "相关功能")]
    toc = [x for x in toc if x[0] not in ("outputs", "tips") or t.get(x[0])]

    steps = "".join(f"<li>{mdcode(x)}</li>" for x in t["steps"])
    outputs = "".join(f"<li>{mdcode(x)}</li>" for x in t.get("outputs") or [])
    tips = "".join(f"<li>{mdcode(x)}</li>" for x in t.get("tips") or [])
    errs = "".join(f'<tr><td class="q">{mdcode(q)}</td><td>{mdcode(a)}</td></tr>' for q, a in t.get("errors") or [])
    related = [x for x in TOOLS if x["cat"] == t["cat"] and x["slug"] != t["slug"]][:5]

    def section(anchor, title, inner):
        return f'<h2 id="{anchor}">{title}</h2>\n{inner}'

    parts = []
    if t.get("requires"):
        req = "".join(f"<li>{mdcode(x)}</li>" for x in t["requires"])
        parts.append(section("requires", "开始前准备", f'<ul class="req-list">{req}</ul>'))
    if t.get("scenes"):
        items = "".join(f'<li><b>{mdcode(k)}</b>：{mdcode(v)}</li>' for k, v in t["scenes"])
        parts.append(section("scenes", "什么时候用", f'<ul class="chain-list">{items}</ul>'))
    parts.append(section("steps", "一步一步做", f'<ol class="steps">{steps}</ol>'))
    if t.get("chain"):
        items = "".join(f'<li><b>{mdcode(k)}</b>：{mdcode(v)}</li>' for k, v in t["chain"])
        parts.append(section("chain", "和其他功能联动",
                             f'<ul class="chain-list">{items}</ul>'))
    if t.get("options"):
        rows = "".join(f'<tr><td class="q">{mdcode(k)}</td><td>{mdcode(v)}</td></tr>' for k, v in t["options"])
        parts.append(section("options", "选项说明",
                             f'<table class="err-table opt-table"><thead><tr><th>选项</th><th>说明</th></tr></thead><tbody>{rows}</tbody></table>'))
    if outputs:
        parts.append(section("outputs", "输出与产物", f"<ul>{outputs}</ul>"))
    if tips:
        parts.append(section("tips", "实用技巧", f"<ul>{tips}</ul>"))
    if t.get("deep"):
        deep_html = "".join(
            f'<section class="deep-item"><h3>{esc(k)}</h3>{v}</section>'
            for k, v in t["deep"])
        parts.append(section("deep", "重点讲解", f'<div class="deep-wrap">{deep_html}</div>'))
    if errs:
        parts.append(section("errors", "常见报错", f'<table class="err-table"><thead><tr><th>现象 / 提示</th><th>原因与解决办法</th></tr></thead><tbody>{errs}</tbody></table>'
                             f'<p class="note">没找到你的报错？看 <a href="{prefix}errors/index.html">报错排查</a> 总览。</p>'))
    rel_links = "".join(
        f'<li><a href="{x["slug"]}.html">{esc(x["name"])}</a><span>{esc(first_sentence(x["summary"], 64))}</span></li>'
        for x in related)
    parts.append(section("related", "相关功能", f'<ul class="doc-list compact">{rel_links}</ul>'))

    body = f"""
{breadcrumb_html(rel, prefix)}
<article class="doc">
<h1>{esc(t["name"])}</h1>
<p class="lead">{mdcode(t["summary"])}</p>
{plain_block(t.get("plain"))}<div class="doc-meta">
  <span><a href="index.html">{esc(cat["name"])}</a> › <a href="index.html#{sid}">{esc(stitle)}</a></span>
  <span class="meta-tag">{esc(t["tag"])}</span>
  {'<span class="featured-tag">重点讲解</span>' if t["slug"] in FEATURED else ""}
  <code>{esc(t["key"])}</code>
</div>
<div class="entry"><span class="entry-k">入口</span><div class="entry-v">{mdcode(t["entry"])}</div></div>
<div class="beginner-bar">
  <span>第一次用这个功能？</span>
  <a href="{prefix}start/quickstart.html">先看 5 分钟上手</a>
  <a href="{prefix}start/glossary.html">有不懂的词</a>
  <a href="{prefix}errors/index.html">遇到报错</a>
</div>
{''.join(parts)}
</article>
"""
    jsonld = {
        "@context": "https://schema.org", "@type": "TechArticle",
        "headline": t["name"], "description": strip_tags(mdcode(t["summary"])),
        "inLanguage": "zh-CN", "url": abs_url(rel),
        "author": {"@type": "Person", "name": "151shi23"},
        "publisher": {"@type": "Organization", "name": "AshenFlame Foundry"},
        "articleSection": f'{cat["name"]} / {stitle}',
        "keywords": t.get("kw") or [t["name"], t["key"], cat["name"], stitle, "使用教程"],
        "breadcrumb": dict({"@context": "https://schema.org"}, **breadcrumb_ld(rel)),
    }
    # seo_title / seo_desc 为可选覆盖：不写就沿用「名字 + 摘要」的默认拼法
    page_shell(rel, t.get("seo_title") or t["name"],
               t.get("seo_desc") or f'{t["name"]}：{strip_tags(mdcode(t["summary"]))[:120]}', body,
               toc=toc, active=rel, jsonld=jsonld, edit_source=f"catalog/{t['cat']}.py")


# ── 在线工具 ───────────────────────────────────────────────────────

def build_online():
    prefix = "../"
    groups = []
    for gid, gtitle, gdesc, cids in WEB_GROUPS:
        items = []
        for cid in cids:
            c = WEB_CAT_BY_ID[cid]
            n = sum(1 for s in WEB_SITES if s["cat"] == cid)
            items.append(f'<li><a class="doc-item-title" href="{cid}.html">{esc(c["name"])}<span class="count">{n}</span></a><p>{esc(c["desc"])}</p></li>')
        groups.append(f'<h2 id="{gid}">{esc(gtitle)}</h2>\n<p class="sub-desc">{esc(gdesc)}</p>\n<ul class="doc-list">{"".join(items)}</ul>')
    body = f"""
{breadcrumb_html("online/index.html", prefix)}
<article class="doc">
<h1>在线工具</h1>
<p class="lead">工具箱收录 {len(WEB_SITES)} 个在线站点，分 {len(WEB_CATS)} 类。它们由第三方站点或官方工具站维护，需要联网，在应用内点击后由内置浏览器打开。</p>
{''.join(groups)}
<h2 id="how">使用方式</h2>
<ul>
  <li><b>打开</b>：在应用内点击站点卡片进入内置浏览器，按站点自身界面操作。</li>
  <li><b>下载</b>：站点内下载的文件走应用内置下载桥接保存到设备；需要继续加工时回到对应的本地功能。</li>
  <li><b>说明</b>：站点内容与可用性由各站点自行维护，站点无法访问不影响离线功能。</li>
</ul>
<h2 id="submit">推荐收录</h2>
<p>发现好用的站点？可以推荐给维护者，收录后会出现在这个列表里。需要准备什么、怎么推荐见 <a href="../advanced/publish-resource.html#site">推荐收录在线网站</a>。</p>
</article>
"""
    page_shell("online/index.html", "在线工具",
               f"AshenFlame Foundry 收录的 {len(WEB_SITES)} 个在线工具，按 {len(WEB_CATS)} 类整理。",
               body, toc=[(g[0], g[1]) for g in WEB_GROUPS] + [("how", "使用方式"), ("submit", "推荐收录")],
               active="online/index.html", edit_source="structure.py",
               jsonld={"@context": "https://schema.org", "@type": "CollectionPage", "name": "在线工具",
                       "url": abs_url("online/index.html"), "inLanguage": "zh-CN"})

    for c in WEB_CATS:
        sites = [s for s in WEB_SITES if s["cat"] == c["id"]]
        rel = f"online/{c['id']}.html"
        items = "".join(
            f'<li><a class="site-title" href="{esc(s["url"])}" target="_blank" rel="noopener">{esc(s["title"])}</a>'
            f'<p>{esc(s["desc"])}</p><span class="site-url">{esc(s["url"])}</span></li>' for s in sites)
        body = f"""
{breadcrumb_html(rel, prefix)}
<article class="doc">
<h1>{esc(c["name"])}</h1>
<p class="lead">{esc(c["desc"])}。共 {len(sites)} 个站点，点击名称在应用内置浏览器打开。</p>
<ul class="site-list">{items}</ul>
</article>
"""
        page_shell(rel, c["name"], f'{c["name"]}：{c["desc"]}，共 {len(sites)} 个在线站点。', body,
                   toc=None, active=rel,
                   jsonld={"@context": "https://schema.org", "@type": "ItemList", "name": c["name"], "inLanguage": "zh-CN",
                           "url": abs_url(rel),
                           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["title"], "url": s["url"]} for i, s in enumerate(sites)],
                           "breadcrumb": dict({"@context": "https://schema.org"}, **breadcrumb_ld(rel))},
                   edit_source="structure.py")


# ── 报错排查 ───────────────────────────────────────────────────────

HELP_CHANNELS = """
<div class="help-box" id="help">
  <h2>按上面做完还不行？走这三个渠道</h2>
  <ol class="steps">
    <li><b>发邮件（最直接）</b>：打开「关于 → 诊断 → 日志记录」，点「复制并关闭」或「分享」，把日志连同问题现象、应用版本（关于 → 概览）和手机型号发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。导出 / 转换失败就直接点弹窗里的「分享报错文件」。</li>
    <li><b>GitHub Issue</b>：能访问 GitHub 时到 <a href="https://github.com/151shi23/AshenFlameFoundry/issues" target="_blank" rel="noopener">Issues</a> 提，附版本号、日志与复现步骤。</li>
    <li><b>抖音主页</b>：<a href="https://www.douyin.com/search/32811719925" target="_blank" rel="noopener">抖音主页</a> 有开发进度与新版本演示，也可以直接留言。</li>
  </ol>
</div>
"""


def err_answer_text(it):
    parts = [it.get("why", "")]
    parts += list(it.get("steps") or [])
    if it.get("alt"):
        parts.append(it["alt"])
    return "；".join(x for x in parts if x)


def err_cards(items):
    out = []
    for it in items:
        steps = "".join(f"<li>{mdcode(s)}</li>" for s in it.get("steps") or [])
        why = (f'<p class="err-why"><span class="err-tag">怎么回事</span>{mdcode(it["why"])}</p>'
               if it.get("why") else "")
        alt = (f'<p class="err-alt"><span class="err-tag">还不行</span>{mdcode(it["alt"])}</p>'
               if it.get("alt") else "")
        out.append(
            f'<section class="err-card">\n  <h3>{mdcode(it["q"])}</h3>\n  {why}\n'
            f'  <p class="err-tag er">照这样做</p>\n  <ol class="steps">{steps}</ol>\n  {alt}\n</section>')
    return "\n".join(out)


def build_errors():
    prefix = "../"
    blocks = []
    for gid, gtitle, gdesc, leaves in ERR_SECTION:
        items = "".join(f'<li><a class="doc-item-title" href="{slug}.html">{esc(title)}</a></li>' for slug, title, _ in leaves)
        blocks.append(f'<section class="err-group" id="{gid}"><h2><a href="{leaves[0][0]}.html">{esc(gtitle)}</a>'
                      f'<span class="count">{len(leaves)}</span></h2><p class="sub-desc">{esc(gdesc)}</p>'
                      f'<ul class="doc-list compact">{items}</ul></section>')
    # 按功能查报错（紧凑链接）
    per = []
    for c in CATEGORIES:
        links = " · ".join(f'<a href="../local/{c["id"]}/{t["slug"]}.html">{esc(t["name"])}</a>' for t in TOOLS if t["cat"] == c["id"])
        per.append(f'<div class="subrow"><span class="subrow-name">{esc(c["name"])}</span><div class="subrow-links">{links}</div></div>')
    body = f"""
{breadcrumb_html("errors/index.html", prefix)}
<article class="doc">
<h1>报错排查</h1>
<p class="lead">按你看到的现象点进去。每个分组里每一条都写清三件事：<b>怎么回事</b>、<b>照这样做的具体步骤</b>、<b>还不行走哪个渠道</b>。</p>
<div class="callout"><b>不是报错，是常见麻烦？</b>下载慢 / GitHub 打不开 / 装不上 / 找不到文件：<a href="../start/t-slow-download.html">下载慢</a> · <a href="../start/install.html#install-fail">安装失败与解析包错误</a> · <a href="../start/storage.html#find">找不到导出的文件</a> · <a href="../start/storage.html#freespace">空间不足怎么清</a>。</div>
<div class="err-grid">{''.join(blocks)}</div>
{HELP_CHANNELS}
<h2 id="per-tool">按功能查报错</h2>
<p class="sub-desc">每项功能自己的报错清单，在该功能页末尾的「常见报错」。</p>
<div class="subrows">{''.join(per)}</div>
</article>
"""
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "zh-CN", "url": abs_url("errors/index.html"),
          "mainEntity": [{"@type": "Question", "name": strip_tags(mdcode(it["q"])),
                          "acceptedAnswer": {"@type": "Answer", "text": strip_tags(mdcode(err_answer_text(it)))}}
                         for g in GLOBAL_ERRORS for it in g["items"]]}
    page_shell("errors/index.html", "报错排查", "按现象查原因与步骤：安装、存档、导出、转换、权限、存储、网络与音视频问题的处理办法。",
               body, toc=[(g[0], g[1]) for g in ERR_SECTION] + [("per-tool", "按功能查报错")],
               active="errors/index.html", jsonld=ld, edit_source="content.py")

    for gid, gtitle, gdesc, leaves in ERR_SECTION:
        for slug, title, idx in leaves:
            g = GLOBAL_ERRORS[idx]
            rel = f"errors/{slug}.html"
            body = f"""
{breadcrumb_html(rel, prefix)}
<article class="doc">
<p class="eyebrow">报错排查</p>
<h1>{esc(g["group"])}</h1>
<p class="lead">{esc(gdesc)}。共 {len(g["items"])} 条；每条都给出原因、可执行步骤，以及解决不了时的反馈渠道。</p>
{err_cards(g["items"])}
{HELP_CHANNELS}
<p class="note">没找到你要找的？回到 <a href="index.html">报错排查</a> 看其他分组，或到 <a href="../start/faq.html">常见问题</a>。</p>
</article>
"""
            ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "zh-CN", "url": abs_url(rel),
                  "mainEntity": [{"@type": "Question", "name": strip_tags(mdcode(it["q"])),
                                  "acceptedAnswer": {"@type": "Answer", "text": strip_tags(mdcode(err_answer_text(it)))}} for it in g["items"]],
                  "breadcrumb": dict({"@context": "https://schema.org"}, **breadcrumb_ld(rel))}
            page_shell(rel, g["group"], f'{g["group"]}：{gdesc}。每条都有原因与可执行步骤。', body, active=rel, jsonld=ld, edit_source="content.py")


# ── 404 / 索引文件 / 仓库元信息 ────────────────────────────────────

def build_404():
    """404 页：在任意子路径下都能用。

    功能：
    - 用 <base href="/AshenFlameFoundry-Docs/"> 把相对链接钉到站点根（GitHub Pages
      的 404 会在 /repo/任意/深/路径/ 下返回，不钉住的话 css/js 全 404）；
    - 顶部有「试试搜索」输入框，直接复用 app.js 的搜索索引（search.json）；
    - 从当前地址推断用户可能想找的页面：
      1) 命中原站旧路径（MERGED_REDIRECTS 的旧页）→ 给「它已经合并到 →」的直接入口；
      2) 末尾文件名与现有页面相同 → 给「同名页面」直达；
      3) 否则按路径关键词在 search.json 里找最接近的几条；
    - 热门入口 + 三大分区卡片，一屏能跳走。
    """
    base = "/AshenFlameFoundry-Docs/"

    # 把地址里能利用的线索都抽出来（纯前端做，避免 404 静态页写死）
    merged_json = json.dumps(
        {k: {"to": v[0], "href": v[1], "note": v[2]} for k, v in MERGED_REDIRECTS.items()},
        ensure_ascii=False)

    def quick(title, desc, href):
        return (f'<a class="nf-quick" href="{href}"><b>{esc(title)}</b>'
                f'<span>{esc(desc)}</span></a>')

    quicks = "".join([
        quick("文档首页", "从三大分区重新开始", "index.html"),
        quick("5 分钟上手", "第一次用按这个顺序", "start/quickstart.html"),
        quick("功能手册", f"{len(TOOLS)} 个本机功能逐个说明", "local/index.html"),
        quick("在线工具", f"{len(WEB_SITES)} 个在线站点合集", "online/index.html"),
        quick("报错排查", f"{len(GLOBAL_ERRORS)} 组现象对照原因", "errors/index.html"),
        quick("常见问题", "第一次用最常问的", "start/faq.html"),
        quick("术语表", "不认识的词在这里查", "start/glossary.html"),
        quick("插件开发", "写一个 zip 给工具箱加功能", "plugin/overview.html"),
    ])

    body = f"""
<div class="notfound">
  <div class="nf-hero">
    <div class="nf-code" aria-hidden="true">
      <span class="nf-float nf-f1"></span>
      <span class="nf-float nf-f2"></span>
      <span class="nf-float nf-f3"></span>
      <span class="nf-digit nf-4">4</span>
      <span class="nf-cube">
        <span class="nf-face nf-front"></span><span class="nf-face nf-back"></span>
        <span class="nf-face nf-right"></span><span class="nf-face nf-left"></span>
        <span class="nf-face nf-top"></span><span class="nf-face nf-bottom"></span>
      </span>
      <span class="nf-digit nf-4">4</span>
    </div>
    <p class="eyebrow">404 · NOT FOUND</p>
    <h1>哎呀，这一页被方块挖走了</h1>
    <p class="lead">链接可能已经调整、拼错，或者页面并到了别处。别慌——搜一下，或者从下面最近的路继续。</p>
  </div>

  <div class="nf-search" role="search">
    <label class="nf-search-label" for="nf-q">想找什么？直接搜文档</label>
    <div class="nf-search-row">
      <input id="nf-q" type="search" placeholder="例如：存档转模型、安装失败、插件清单…" autocomplete="off" spellcheck="false" data-nf-search>
      <a class="btn primary" href="index.html">回首页</a>
    </div>
    <div class="nf-search-result" data-nf-result hidden></div>
  </div>

  <div class="nf-smart" data-nf-smart hidden></div>

  <section class="nf-section">
    <h2>常用入口</h2>
    <div class="nf-quick-grid">{quicks}</div>
  </section>

  <section class="nf-section">
    <h2>按分区找</h2>
    <div class="section-grid nf-sections">
      <a class="section-card" href="base/index.html"><span class="sc-icon">{HOME_ICONS['book']}</span><h3>基础</h3><p>教程（重点）、故障排查、功能手册与在线工具。</p><span class="sc-go">进入<span aria-hidden="true">→</span></span></a>
      <a class="section-card" href="dev/index.html"><span class="sc-icon">{HOME_ICONS['rocket']}</span><h3>开发</h3><p>上架资源、发版签名、二次开发与插件开发。</p><span class="sc-go">进入<span aria-hidden="true">→</span></span></a>
      <a class="section-card" href="contribute/index.html"><span class="sc-icon">{HOME_ICONS['users']}</span><h3>贡献</h3><p>改文档、写作规范、署名口径与联系反馈。</p><span class="sc-go">进入<span aria-hidden="true">→</span></span></a>
    </div>
  </section>

  <div class="nf-foot">
    <p><b>还是找不到？</b>可能页面已经改名或合并。可以直接 <a href="index.html">从首页进</a>，或到 <a href="errors/index.html">报错排查</a> 按现象找；也欢迎 <a href="{REPO_URL}/issues/new?title={quote('[文档] 找不到页面')}&amp;body={quote('我访问的地址：\n\n我想找的内容：\n')}" target="_blank" rel="noopener">告诉我们哪个链接失效了</a>。</p>
  </div>
</div>
<script>window.__NF__ = {{"merged": {merged_json}}};</script>
"""
    page_shell("404.html", "页面不存在", "你要找的文档页面不存在：搜一下或从常用入口继续。", body,
               active="404.html", edit_source="build.py", wide=True)
    # 404 会在任意子路径下被访问：用 <base> 把相对链接钉到站点根
    p2 = ROOT / "404.html"
    t = p2.read_text(encoding="utf-8")
    t = t.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
                  f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<base href="{base}">', 1)
    t = t.replace('window.__BASE__ = "";', f'window.__BASE__ = "{base}";')
    # 404 不参与 SEO：加 noindex，去掉 canonical 以免被当成正常页
    t = t.replace('<meta name="description" content="你要找的文档页面不存在：搜一下或从常用入口继续。">',
                  '<meta name="description" content="你要找的文档页面不存在：搜一下或从常用入口继续。">\n<meta name="robots" content="noindex">', 1)
    t = t.replace('<link rel="canonical" href="https://151shi23.github.io/AshenFlameFoundry-Docs/404.html">\n', '', 1)
    p2.write_text(t, encoding="utf-8")


def git_last_commit_dates():
    """
    一次性取每个 HTML 的最后提交日期，给 sitemap 的 <lastmod> 用。

    搜索引擎判断「要不要重抓」主要看 lastmod；全站统一写构建日期等于每天都说
    「全站都变了」，反而不可信。这里用真实提交日期，没有提交记录的（新页）留空。
    """
    try:
        out = subprocess.check_output(
            ["git", "log", "--name-only", "--format=@%cs", "--", "*.html"],
            cwd=str(ROOT), text=True, errors="ignore")
    except Exception:
        return {}
    dates, cur = {}, None
    for line in out.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("@"):
            cur = line[1:]
        elif cur and line not in dates:
            # git log 是新→旧，第一次遇到就是最后一次改动
            dates[line] = cur
    # 还没提交的改动按今天算，否则本次发布会写成上一次的日期
    try:
        st = subprocess.check_output(["git", "status", "--porcelain"],
                                     cwd=str(ROOT), text=True, errors="ignore")
        today = time.strftime("%Y-%m-%d")
        for line in st.splitlines():
            p = line[3:].strip()
            if p.endswith(".html"):
                dates[p] = today
    except Exception:
        pass
    return dates


# 每页「适用版本 / 最近更新」：
#   PAGE_VERSION 只给需要单独标注的页面（插件能力等与正式版号不同的）；
#   其余页面统一用 VERSION_LABEL（正式版）。
#   更新日期由 git_last_commit_dates() 自动取「最后提交日期」，不用手写。
PAGE_VERSION = {
    "plugin/host-bridge.html": "v5.65+",
    "plugin/": "v5.85+ · 插件能力 v.35+",
    "plugin/reference.html": "v5.85+ · 插件能力 v.35+",
    "plugin/native-ui.html": "v5.85+ · 插件能力 v.35+",
    "plugin/host-script.html": "v5.85+ · 插件能力 v.35+",
    "plugin/lifecycle.html": "v5.85+ · 插件能力 v.35+",
    "plugin/manifest.html": "v5.85+ · 插件能力 v.35+",
    "plugin/quickstart.html": "v5.85+ · 插件能力 v.35+",
    "plugin/troubleshoot.html": "v5.85+ · 插件能力 v.35+",
}

def page_version(rel_path):
    """页面适用版本：插件页标「v5.85+ · 插件能力 v.35+」，其余标正式版号。"""
    if rel_path in PAGE_VERSION:
        return PAGE_VERSION[rel_path]
    for k, v in PAGE_VERSION.items():
        if k.endswith("/") and rel_path.startswith(k):
            return v
    return VERSION_LABEL + "+"


_LAST_DATES = None

def page_updated(rel_path):
    """页面最近更新日期：优先用 git 最后提交日期（与 sitemap 同源），没有记录就留空。"""
    global _LAST_DATES
    if _LAST_DATES is None:
        _LAST_DATES = git_last_commit_dates()
    return _LAST_DATES.get(rel_path, "")


def build_indexes():
    titles = section_titles()
    urls = [n["path"] for n in LEAVES]
    dates = git_last_commit_dates()

    # sitemap
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        pri = "1.0" if u == "index.html" else ("0.8" if u.count("/") <= 1 or u.endswith("/index.html") else "0.6")
        lastmod = dates.get(u)
        lm = f"<lastmod>{lastmod}</lastmod>" if lastmod else ""
        sm.append(f"  <url><loc>{esc(abs_url(u))}</loc>{lm}<changefreq>weekly</changefreq><priority>{pri}</priority></url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")

    # search.json
    search = []
    for n in LEAVES:
        path = n["path"]
        cat_path = " · ".join(titles.get(path, []))
        kw = [n["title"], path]
        if n.get("tool"):
            t = TOOL_BY_SLUG[n["tool"]]
            kw += [t["key"], t["tag"], t["name"], strip_tags(mdcode(t["summary"]))[:160]]
            kw += [strip_tags(mdcode(q)) for q, _ in t["errors"][:3]]
        elif n.get("cat"):
            cid = n["cat"]
            kw += [WEB_CAT_BY_ID[cid]["name"], WEB_CAT_BY_ID[cid]["desc"]]
            kw += [s["title"] for s in WEB_SITES if s["cat"] == cid]
        elif n.get("err"):
            g = GLOBAL_ERRORS[ERR_BY_SLUG[n["err"]][1]]
            kw += [strip_tags(mdcode(it["q"])) for it in g["items"]]
        else:
            pg = PAGES.get(path)
            if pg:
                kw += [strip_tags(mdcode(pg["desc"]))]
            else:
                node = find_nav_path(path)
                if node:
                    kw += [node.get("title", ""), node.get("desc", "")]
        search.append({"t": n["title"], "c": cat_path, "k": " ".join(kw), "u": path})
    (ROOT / "search.json").write_text(json.dumps(search, ensure_ascii=False), encoding="utf-8")

    # llms.txt
    lines = [
        f"# {SITE_NAME}",
        "",
        "> AshenFlame Foundry（烬火工具箱）官方文档，分三大分类：基础（教程、故障排查、50 个本地功能、132 个在线工具）、开发（资源收录、构建签名与发布、二次开发、插件开发）、贡献（贡献指南与写作规范、署名许可与联系反馈）。基于源码整理，静态 HTML 可直接抓取。",
        "",
        f"- 站点：{SITE_URL}/",
        f"- 仓库：{REPO_URL}",
        "- 开发人员：151shi123（123）（个人移植开发工具，不属于任何团队与组织）",
        "- 贡献人员：WINDQI2380570091、ZERO寂零、赤犹；特别感谢：犟去、天雨",
        f"- 联系邮箱：{CONTACT_EMAIL}",
        "",
    ]
    def llms_leaves(leaves, head="#####"):
        out = []
        for leaf in leaves:
            if leaf.get("children"):
                out.append("")
                out.append(f"{head} {leaf['title']}" + (f" — {strip_tags(leaf.get('desc', ''))}" if leaf.get("desc") else ""))
                if leaf.get("path"):
                    out.append(f"- 入口页：{abs_url(leaf['path'])}")
                out.extend(llms_leaves(leaf["children"], head + "#"))
            else:
                out.append(f"- [{leaf['title']}]({abs_url(leaf['path'])}): {strip_tags(leaf.get('desc', ''))}")
        return out

    for sec in NAV:
        lines.append(f"## {sec['title']}")
        lines.append("")
        lines.append(f"- 分区首页：{abs_url(sec['path'])} — {strip_tags(sec.get('desc', ''))}")
        for g in sec["children"]:
            lines.append("")
            lines.append(f"### {g['title']}" + ("（预留）" if g.get("reserved") else ""))
            if g.get("desc"):
                lines.append(strip_tags(g["desc"]))
            if g.get("path"):
                lines.append(f"- 入口页：{abs_url(g['path'])}")
            if g.get("children"):
                lines.extend(llms_leaves(g["children"], "####"))
        lines.append("")
    lines += ["## 机器可读", "",
              f"- [search.json]({SITE_URL}/search.json): 全站搜索索引（标题 / 分类路径 / 关键词 / URL）",
              f"- [sitemap.xml]({SITE_URL}/sitemap.xml): 全部页面 URL",
              f"- [robots.txt]({SITE_URL}/robots.txt): 允许全站抓取",
              f"- 联系邮箱：{CONTACT_EMAIL}", ""]
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def build_repo_meta():
    readme = f"""# {SITE_NAME}

AshenFlame Foundry（烬火工具箱）官方文档站点。覆盖 {len(TOOLS)} 个本地功能与 {len(WEB_SITES)} 个在线工具，按源码整理：新手上路、怎么用、产物在哪、怎么上架资源、报错怎么解。

- 在线阅读：{SITE_URL}/
- 应用仓库：{MAIN_REPO_URL}
- 联系与投稿：{CONTACT_EMAIL}

## 文档结构

三个大分类：**基础**（面向使用者）、**开发**（面向作者与维护者）、**贡献**（面向文档贡献者）。

| 大分类 | 小分类 | 内容 |
|---|---|---|
| 基础 | 教程 | 入门（这是什么、5 分钟上手、安装更新与卸载、界面与导航、功能识别）、配置（权限与 Shizuku、数据与文件位置、存档目录）、核心教程（存档转模型、基岩转 Java、网易解密、模型与素材、资源与渲染）、常见麻烦（下载慢与 GitHub）、词典与问答（术语表、常见问题） |
| 基础 | 故障排查 | {len(GLOBAL_ERRORS)} 个分组，按现象查原因与步骤 |
| 基础 | 功能手册 | {len(TOOLS)} 个功能，{len(CATEGORIES)} 个小分类、{sum(len(v) for v in SUBS_BY_CAT.values())} 个子分类 |
| 基础 | 在线工具 | {len(WEB_SITES)} 个站点，3 组 {len(WEB_CATS)} 类 |
| 开发 | 资源与收录 | 上架资源与推荐收录、资源条目与协议字段 |
| 开发 | 发版 | 构建、签名与发布（版本号、更新说明、编译环境、证书管理、出包核验、Release） |
| 开发 | 二次开发 | 界面主题令牌与新增本地功能、接入任务中心与统一层 Kit |
| 开发 | 插件开发 | 机制概览、5 分钟上手、全量参考、清单目录与打包发布、API 参考、宿主 JS 运行时（AFF）、主题包（含节庆与自绘背景）、内容包、页面注入、协议联动、原生界面改写与页签、原生插件与后台定时、蓝色大肥鱼实战、生命周期与权限、安全与审核规范、报错排查 + FAQ |
| 贡献 | 文档贡献 / 关于项目 | 贡献指南与写作规范、署名许可与联系反馈 |

目录层级（大分类 → 小分类 → 子分类 → 页面）定义在 `structure.py`。

## 本地生成

```bash
python build.py          # 重新生成全部 HTML / search.json / sitemap.xml / llms.txt
python -m http.server 8000
```

零第三方依赖，需要 Python 3.9+。**不要直接改生成的 HTML**，改 `content.py` / `pages.py` / `structure.py` 后重新生成。

## 贡献

欢迎提 Issue / PR 修正错误、补充报错处理或为新增功能写页面，规范见 [{SITE_URL}/contribute/guide.html]({SITE_URL}/contribute/guide.html) 与 `CONTRIBUTING.md`。也可以直接发邮件到 {CONTACT_EMAIL}。

## 署名

- 开发人员：151shi123（123）（个人移植开发工具，不属于任何团队与组织）
- 贡献人员：WINDQI2380570091（界面与主题）、ZERO寂零（策划与新功能建议）、赤犹（测试）
- 特别感谢：犟去、天雨

## 许可

文档文本与站点代码以 MIT 许可发布；应用本体与素材遵循应用仓库许可及第三方声明。
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    contrib = f"""# 贡献指南

完整说明见在线版：{SITE_URL}/contribute/guide.html

联系方式：{CONTACT_EMAIL}

## 快速流程

1. Fork 本仓库并克隆。
2. 改内容源：本地功能改 `catalog/<分类>.py`，全局报错改 `content.py`，静态页改 `pages.py`，目录结构改 `structure.py`。
3. 运行 `python build.py` 重新生成站点。
4. 本地预览：`python -m http.server 8000`。
5. 提 PR，说明修改依据（源码位置或复现步骤）。

## 规范

- 内容以应用源码为准，不照抄旧说明、不猜测。
- 面向新手写：先说这一页能帮你做成什么，再写「点哪里、看到什么」。
- 步骤写清按钮名与预期结果；产物写完整路径或取出方式。
- 报错按「现象 → 原因 → 做法」写；简体中文、无 emoji。
- 不改生成的 HTML，只改内容源与 `assets/`。
- 保留已有页面路径，避免外部链接失效。
- 不写云端配置（云控规则）相关内容。
"""
    (ROOT / "CONTRIBUTING.md").write_text(contrib, encoding="utf-8")
    lic = ROOT / "LICENSE"
    if not lic.exists():
        lic.write_text("""MIT License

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


def clean_generated():
    for d in ("base", "dev", "tutorials", "start", "local", "online", "advanced", "plugin", "errors", "contribute"):
        p = ROOT / d
        if p.exists():
            shutil.rmtree(p)
    for f in ("getting-started.html", "troubleshooting.html", "contribute.html"):
        p = ROOT / f
        if p.exists():
            p.unlink()


MERGED_REDIRECTS = {
    "plugin/extend-map.html": ("plugin/overview.html", "overview.html",
                               "「扩展点地图与插件宪法」已并入「插件机制概览」的「内核与壳层」与「扩展形态与扩展点地图」两节。"),
    "plugin/extend.html": ("plugin/overview.html#freedom", "overview.html#freedom",
                           "「扩展能力总览（对标 Blockbench）」已并入「插件机制概览」的能力矩阵与扩展点地图。"),
    "plugin/package.html": ("plugin/manifest.html#tree", "manifest.html#tree",
                            "「目录结构与文件引用」已并入「插件清单与包结构」的目录、路径与限制各节。"),
    "plugin/sample.html": ("plugin/quickstart.html#sample", "quickstart.html#sample",
                           "「示例插件逐行讲」已并入「5 分钟做一个插件」的「示例插件：四合一怎么拆」一节。"),
    "plugin/cookbook.html": ("plugin/api.html", "api.html",
                             "「能力实战手册」的脚本示例已并入「插件 API 参考」各节。"),
    "plugin/background.html": ("plugin/native.html#background", "native.html#background",
                               "「后台任务、定时与事件钩子」已并入「原生插件开发指南」的「后台任务、定时与事件钩子」一节。"),
    "plugin/faq.html": ("plugin/troubleshoot.html#faq", "troubleshoot.html#faq",
                        "「插件开发 FAQ」已并入「报错与排查 + FAQ」的「常见问答」一节。"),
    # ── 整站重排（44 篇主页面）：14 个偏薄/重叠页并入对应主页面
    "start/t-update.html": ("start/install.html#howto-update", "install.html#howto-update",
                            "「更新提示与覆盖安装」已并入「安装、更新与卸载」的「更新提示与覆盖安装」一节。"),
    "start/t-install-fail.html": ("start/install.html#install-fail", "install.html#install-fail",
                                  "「安装失败与解析包错误」已并入「安装、更新与卸载」的「安装失败与解析包错误」一节。"),
    "start/t-shizuku.html": ("start/permissions.html#shizuku", "permissions.html#shizuku",
                             "「Shizuku 从零安装与授权」已并入「权限、Shizuku 与兼容性」的「Shizuku」一节。"),
    "start/t-find-files.html": ("start/storage.html#find", "storage.html#find",
                                "「找不到导出的文件？」已并入「数据与文件位置」的「找不到导出的文件？」一节。"),
    "start/t-free-space.html": ("start/storage.html#freespace", "storage.html#freespace",
                                "「手机空间不足怎么清理」已并入「数据与文件位置」的「手机空间不足怎么清理」一节。"),
    "start/t-github-access.html": ("start/t-slow-download.html#github", "t-slow-download.html#github",
                                   "「GitHub 访问不了怎么办」已并入「下载慢与 GitHub 访问不了」的「GitHub 访问不了怎么办」一节。"),
    "advanced/submit-site.html": ("advanced/publish-resource.html#site", "publish-resource.html#site",
                                  "「推荐收录在线网站」已并入「上架资源与推荐收录」的「推荐收录在线网站」一节。"),
    "advanced/build-env.html": ("advanced/release.html#rel-env", "release.html#rel-env",
                                "「构建环境与编译」已并入「构建、签名与发布」的「构建环境与编译」一节。"),
    "advanced/signing.html": ("advanced/release.html#rel-sign", "release.html#rel-sign",
                              "「签名与证书管理」已并入「构建、签名与发布」的「对齐与签名」一节。"),
    "advanced/local-feature.html": ("advanced/ui-theme.html#local-feature", "ui-theme.html#local-feature",
                                    "「新增 / 下架本地功能」已并入「界面主题令牌与新增本地功能」的「新增 / 下架本地功能」一节。"),
    "advanced/kits.html": ("advanced/jobcenter-dev.html#kit", "jobcenter-dev.html#kit",
                           "「统一层 Kit」已并入「接入任务中心与统一层 Kit」的「统一层 Kit」一节。"),
    "contribute/style.html": ("contribute/guide.html#style", "guide.html#style",
                              "「写作规范」已并入「贡献指南与写作规范」的「写作规范」一节。"),
    "contribute/contact.html": ("contribute/credits.html#contact", "credits.html#contact",
                                "「联系与反馈」已并入「署名、许可与联系反馈」的「联系与反馈」一节。"),
    "plugin/publish.html": ("plugin/manifest.html#publish", "manifest.html#publish",
                            "「打包与发布」已并入「插件清单、目录与打包发布」的「打包与发布」一节。"),
}


def build_redirects():
    """旧地址保持可访问：跳到新位置。

    含两类：
    1) 教程合并：tutorials/ → start/；
    2) 插件文档合并归档（24 → 17 页）：被合并的 7 个旧插件页跳到保留页的对应章节，
       保证外部链接与搜索引擎收录不失效。
    """
    p = ROOT / "tutorials" / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f"""<!DOCTYPE html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>页面已移动 · {SITE_NAME}</title>
<meta http-equiv="refresh" content="0;url=../start/index.html">
<link rel="canonical" href="{SITE_URL}/start/index.html">
</head><body>
<p>「新手上路」与「实用教程」已合并为「教程」。如果页面没有自动跳转，<a href="../start/index.html">点这里继续</a>。</p>
</body></html>
""", encoding="utf-8")

    merged = MERGED_REDIRECTS
    for old, (target, href, note) in merged.items():
        out = ROOT / old
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f"""<!DOCTYPE html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>页面已合并 · {SITE_NAME}</title>
<meta http-equiv="refresh" content="0;url={href}">
<link rel="canonical" href="{SITE_URL}/{target}">
<meta name="robots" content="noindex">
</head><body>
<p>{note}如果页面没有自动跳转，<a href="{href}">点这里继续</a>。</p>
</body></html>
""", encoding="utf-8")


def main():
    clean_generated()
    build_redirects()
    build_home()
    for node_id in ("base", "dev", "contribute", "start", "plugin"):
        build_landing(node_id)
    build_static_pages()
    build_local_index()
    for c in CATEGORIES:
        build_category_page(c)
    for t in TOOLS:
        build_tool_page(t)
    build_online()
    build_errors()
    build_404()
    build_indexes()
    build_repo_meta()
    print(f"built {len(LEAVES) + 1} pages · {len(TOOLS)} tools · {len(WEB_SITES)} online sites · nav sections {len(NAV)}")


if __name__ == "__main__":
    main()
