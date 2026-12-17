# -*- coding: utf-8 -*-
"""静态文档页内容。

正文里的 {p} 会在生成时替换为到站点根目录的相对前缀；
每个页面提供 title / desc / toc / html，其余（导航、面包屑、上下页、JSON-LD）由 build.py 生成。
"""

PAGES = {}

# ───────────────────────────────────────────── 开始使用 · 基础

PAGES["start/install.html"] = {
    "title": "安装与更新",
    "desc": "AshenFlame Foundry 的系统要求、覆盖安装、更新闸门规则与版本号说明。",
    "toc": [("require", "系统要求"), ("install", "安装与覆盖"), ("gate", "更新闸门"), ("version", "版本号")],
    "html": """
<h1>安装与更新</h1>
<p class="lead">这一页只讲三件事：设备要求、怎么装、启动时那个更新提示怎么看。</p>

<h2 id="require">系统要求</h2>
<ul>
  <li><b>系统</b>：Android 8.0（API 26）及以上。</li>
  <li><b>架构</b>：仅支持 64 位 ARM（<code>arm64-v8a</code>）。真实世界生成、YSM 解密、Blender 渲染、PhotoCraft 修图、Mine-imator 工作室依赖 arm64 原生库，其他架构会直接被拦下并提示。</li>
  <li><b>空间</b>：安装包约 218 MB；导出 / 转换会在应用目录产生额外文件，建议至少留出 2 GB 可用空间。</li>
</ul>

<h2 id="install">安装与覆盖</h2>
<ul>
  <li>后续版本沿用同一张签名证书，可以直接覆盖安装，不用先卸载。</li>
  <li>首次启动若弹出引导窗口，按提示读完后关闭即可。</li>
  <li>部分功能（网易存档提权扫描、AstrBot、Blender 渲染、安全守护等）需要 <a href="{p}start/permissions.html">Shizuku</a>，按页内提示授权即可，不授权不影响其他功能。</li>
</ul>

<h2 id="gate">更新闸门</h2>
<p>启动时会读取最新版本说明，按第一行的规则决定怎么处理：</p>
<table>
<thead><tr><th>首行写法</th><th>行为</th></tr></thead>
<tbody>
<tr><td><code>更新 全部</code></td><td>提示更新，可以直接关闭继续用旧版</td></tr>
<tr><td>包含「强更 / 最低 / 停止」等词</td><td>拦截启动，必须更新</td></tr>
</tbody>
</table>
<ul>
  <li>网络不通时会退回读取仓库里的 <code>policy.json</code>；仍然读不到则放行。</li>
  <li>提示更新时，点链接下载新版即可，下载链接支持断点续传。</li>
</ul>

<h2 id="version">版本号</h2>
<ul>
  <li>本站对应 <b>v5.61+</b>。</li>
  <li>应用内「关于」页顶部身份卡会显示实际版本号、内置功能数与收录工具数。</li>
</ul>
""",
}

PAGES["start/ui.html"] = {
    "title": "界面与导航",
    "desc": "AshenFlame Foundry 的首页页签、搜索、关于页二级菜单、入口规则与主题。",
    "toc": [("tabs", "底部页签"), ("search", "搜索"), ("about", "关于页"), ("entries", "入口规则"), ("theme", "主题")],
    "html": """
<h1>界面与导航</h1>
<p class="lead">界面只有三层：首页的工具列表、各工具的独立页面、以及关于页里的统一入口。</p>

<h2 id="tabs">底部页签</h2>
<table>
<thead><tr><th>页签</th><th>内容</th></tr></thead>
<tbody>
<tr><td>全部</td><td>本地工具与在线工具混排，按「本地工具」与 11 个网页分类分区</td></tr>
<tr><td>免费</td><td>免费档位的本地与在线功能</td></tr>
<tr><td>白名单功能</td><td>视频剪辑（OpenCut）与本地播放器</td></tr>
<tr><td>关于</td><td>身份卡、二级菜单与文档相关入口</td></tr>
<tr><td>资源</td><td>在线资源站分类</td></tr>
</tbody>
</table>

<h2 id="search">搜索</h2>
<p>首页顶部搜索框可按名称、说明、分类检索功能，例如「导出」「种子」「转换」。</p>

<h2 id="about">关于页</h2>
<ul>
  <li><b>身份卡</b>：应用名、版本与数量（本机功能 / 在线工具）。</li>
  <li><b>二级菜单</b>：概览 / 社区 / 诊断 / 鸣谢 四组。</li>
  <li><b>快捷入口</b>（在「概览」里）：任务中心、消息中心、存储中心。<b>只从这里进入</b>，首页工具表不再重复摆放。</li>
  <li>其余分组：社区（说明、开发者、贡献者、友链）、诊断（诊断与日志、云端配置）、鸣谢（开源项目与各收录站点，长清单默认折叠）。</li>
</ul>

<h2 id="entries">入口规则</h2>
<ul>
  <li><b>本地功能</b>：共 50 个条目，从首页工具卡进入；其中统一层三项只在关于页。</li>
  <li><b>在线工具</b>：132 个站点分 11 类，点击后在内置浏览器打开，需要联网。</li>
  <li><b>云端开关</b>：每个大功能都有云控布尔开关（<code>jobcenter_on</code>、<code>inbox_on</code>、<code>storage_on</code>、<code>plaza_on</code>、<code>sparse_on</code>、<code>magicloader_on</code> 等）。开关为 0 时入口整条消失，直接打开页面也会提示已被云端关闭。</li>
  <li><b>云端文案</b>：标题、说明、排序与分组可被云端配置覆盖；配置异常会在「关于 → 诊断 → 云端配置」里标出。</li>
</ul>

<h2 id="theme">主题</h2>
<p>支持深浅色跟随系统、多套皮肤与强调色；所有页面配色跟随当前主题自动适配，包括全部本地功能页。</p>
""",
}

# ───────────────────────────────────────────── 开始使用 · 配置

PAGES["start/permissions.html"] = {
    "title": "权限与兼容",
    "desc": "AshenFlame Foundry 需要哪些权限、用在哪里，以及 Shizuku 的安装与授权方式。",
    "toc": [("perms", "权限清单"), ("shizuku", "Shizuku"), ("compat", "系统兼容")],
    "html": """
<h1>权限与兼容</h1>
<p class="lead">所有权限只在用到对应功能时才申请；拒绝后其他功能照常使用。</p>

<h2 id="perms">权限清单</h2>
<table>
<thead><tr><th>权限 / 能力</th><th>用在哪</th><th>说明</th></tr></thead>
<tbody>
<tr><td>相机</td><td>AR 实景摆放、动作捕捉</td><td>画面与人体关键点只在本地处理，不上传。</td></tr>
<tr><td>通知</td><td>任务中心进度、消息中心、音乐后台</td><td>Android 13+ 会请求；拒绝后任务照常执行，只是没有进度通知。</td></tr>
<tr><td>悬浮窗</td><td>音乐播放器悬浮条</td><td>可选；不授权可选择只放声音。</td></tr>
<tr><td>所有文件访问 / 读存储</td><td>串词工具箱、部分扫描与下载</td><td>Android 11+ 可用系统选择器或剪贴板替代；Android 8/9 写公共下载目录需要存储权限。</td></tr>
<tr><td>安装未知应用</td><td>开源商店、基岩版启动器等下载安装场景</td><td>按系统提示跳转设置允许。</td></tr>
<tr><td>无障碍 / 通知监听</td><td>安全守护</td><td>用于检测异常并自动操作；按页面缺项提示逐个授权。</td></tr>
<tr><td>Shizuku</td><td>见下节</td><td>按需授权，不授权只影响对应功能。</td></tr>
</tbody>
</table>

<h2 id="shizuku">Shizuku</h2>
<p>Shizuku 让应用以 ADB 权限执行部分操作，以下功能用到它：网易存档提权扫描、AstrBot 部署、Blender 渲染、本地播放器全盘扫描、棱镜玩机的一键锁屏 / 写设置、安全守护自愈。</p>
<ol>
  <li>安装 Shizuku 并启动服务（无线调试或 ADB 均可）。</li>
  <li>回到本应用，在需要它的页面弹窗里点允许。</li>
  <li>只授权一次即可；Shizuku 服务被系统停止后需要重新启动。</li>
</ol>

<h2 id="compat">系统兼容</h2>
<ul>
  <li>Android 11+ 限制访问 <code>Android/data</code>：选存档时请用系统选择器，或先用「网易存档解密」的 Shizuku 提权扫描 / 手动指定目录。</li>
  <li>个别机型对 <code>Download</code> 子目录写入有额外提示，按提示授权存储即可。</li>
  <li>内置 WebView 工具（Blockbench、皮肤工作室、剪辑等）依赖系统 WebView；白屏时先更新系统 WebView。</li>
</ul>
""",
}

PAGES["start/storage.html"] = {
    "title": "数据与文件位置",
    "desc": "AshenFlame Foundry 的产物、缓存、日志与任务历史分别保存在哪里，怎么取出与清理。",
    "toc": [("map", "文件位置地图"), ("clean", "清理与迁移")],
    "html": """
<h1>数据与文件位置</h1>
<p class="lead">找不到刚导出的文件时，先来这里对照路径。</p>

<h2 id="map">文件位置地图</h2>
<table>
<thead><tr><th>位置</th><th>里面有什么</th><th>怎么取</th></tr></thead>
<tbody>
<tr><td><code>Download/MinewaysMobile/</code></td><td>导出 ZIP、网易存档导出、真实世界地图、稀疏文件、像素地图、通用资源提取导出</td><td>文件管理器直接可见</td></tr>
<tr><td><code>Download/P3D/</code>、<code>Download/文件保险箱/</code></td><td>P3D 解包与转换产物、保险箱容器与解密明文</td><td>文件管理器直接可见</td></tr>
<tr><td><code>Android/data/com.mineways/files/exports/</code></td><td>OBJ / MTL / tex 原始导出产物</td><td>应用内「预览模型」或分享；也可在存储中心查看占用</td></tr>
<tr><td><code>.../files/convert/</code>、<code>converted/world/</code></td><td>格式转换产物、基岩 ⇄ Java 转换出的世界</td><td>转换页「打开输出目录」或「去导出模型」</td></tr>
<tr><td><code>.../files/repair/</code>、<code>scrub/</code>、<code>mocap/</code>、<code>ysm/</code>、<code>logan/</code>、<code>komi/</code></td><td>各工具的产物或报告</td><td>各工具页面的「分享 / 导出」按钮</td></tr>
<tr><td><code>.../files/logs/</code></td><td>AppLog 日志与最近错误 <code>last-error.txt</code></td><td>关于 → 诊断 → 日志记录</td></tr>
<tr><td><code>.../files/jobs/jobs.json</code></td><td>任务中心历史记录</td><td>关于 → 快捷入口 → 任务中心</td></tr>
</tbody>
</table>

<h2 id="clean">清理与迁移</h2>
<ul>
  <li><b>谁占了空间</b>：关于 → 快捷入口 → <a href="{p}local/about/storage-center.html">存储中心</a>，按缓存与产物分别统计，总览页可一键清理缓存。</li>
  <li><b>清理边界</b>：清理缓存只作用于缓存目录，导出产物与 <code>Download/MinewaysMobile</code> 不会被删除。</li>
  <li><b>换机</b>：应用设置与云端配置随系统备份迁移；产物文件需自行复制 <code>Download/MinewaysMobile/</code> 与 <code>files/exports/</code>。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 开始使用 · 上手流程

PAGES["start/flow-model.html"] = {
    "title": "存档转模型：从存档到 OBJ",
    "desc": "用四条指令完成 Java 版存档到带贴图 OBJ 模型的导出。",
    "toc": [("steps", "操作步骤"), ("check", "检查结果"), ("next", "下一步")],
    "html": """
<h1>存档转模型：从存档到 OBJ</h1>
<p class="lead">适合 Java 版存档（含自动解密的网易存档）。每个按钮与字段的完整说明见 <a href="{p}local/world/save-to-model.html">存档转模型</a>。</p>

<h2 id="steps">操作步骤</h2>
<ol class="steps">
  <li><strong>选存档</strong>：首页进入「存档导出」，点「选择存档目录」，选到含 <code>level.dat</code> 的那一层。</li>
  <li><strong>框范围</strong>：填起点 / 终点坐标，或把 3 个 / 6 个数直接粘进任意一格；留空按 -64 / 319 / 64。</li>
  <li><strong>调选项</strong>：默认即可；需要分组、材质、维度、旋转时点「导出选项」。</li>
  <li><strong>导出</strong>：点「开始导出 OBJ」，完成后到 <code>Download/MinewaysMobile/</code> 取 ZIP，或点「预览模型（自动贴图）」直接看。</li>
</ol>

<h2 id="check">检查结果</h2>
<ul>
  <li>结果区会显示完整报告（环境信息、参数、原生核心输出；成功时还会有「已导出 ZIP：路径（N 个文件，大小）」一行）；可点「复制结果」「分享结果」。</li>
  <li>ZIP 在 <code>Download/MinewaysMobile/</code>；原始 OBJ / MTL / tex 在应用目录 <code>files/exports/</code>。</li>
  <li>导出 0 个方块：先看 <a href="{p}errors/export-obj.html">导出 OBJ 报错</a>。</li>
</ul>

<h2 id="next">下一步</h2>
<ul>
  <li>基岩版存档先走 <a href="{p}start/flow-convert.html">基岩转 Java</a>。</li>
  <li>网易版存档先走 <a href="{p}start/flow-netease.html">网易存档解密</a>。</li>
</ul>
""",
}

PAGES["start/flow-convert.html"] = {
    "title": "基岩转 Java：从基岩存档到模型",
    "desc": "把基岩版世界转换成 Java 版世界，再继续导出 OBJ 的完整路径。",
    "toc": [("steps", "操作步骤"), ("check", "检查结果")],
    "html": """
<h1>基岩转 Java：从基岩存档到模型</h1>
<p class="lead">基岩版世界不能被 Mineways 内核直接导出，需要先用 Chunker 内核转成 Java 版。完整说明见 <a href="{p}local/world/bedrock-to-java.html">存档格式转换</a>。</p>

<h2 id="steps">操作步骤</h2>
<ol class="steps">
  <li>首页进入「基岩 → Java 转换」，点「选择要转换的存档目录」，选到含 <code>level.dat</code> 与 <code>db/</code> 的存档根目录。</li>
  <li>在「2 · 目标格式」的「转换为」下拉框选 Java 版目标，点「开始转换」；结果区先显示准备提示，随后进度条按百分比推进。</li>
  <li>转换成功后结果区出现「去导出模型」「打开输出目录」两个按钮。点「去导出模型」，应用会把 <code>converted/world</code> 带入「存档转模型」并切到导出页，提示「已带入转换结果，可以直接导出 OBJ」。</li>
  <li>后续同 <a href="{p}start/flow-model.html">存档转模型</a>：框范围、导出 OBJ。</li>
</ol>

<h2 id="check">检查结果</h2>
<ul>
  <li>转换结果在 <code>Android/data/com.mineways/files/converted/world/</code>，应含 <code>level.dat</code> 与 <code>region/</code>；同名输出目录会被覆盖，需要保留请先自行复制。</li>
  <li>点「去导出模型」时若提示「输出世界还不存在，请先完成一次转换」，说明 <code>converted/world/level.dat</code> 还不存在；先确认转换成功，或按 <a href="{p}errors/save-convert.html">存档转换报错</a> 排查。</li>
</ul>
""",
}

PAGES["start/flow-netease.html"] = {
    "title": "网易存档：解密后再导出",
    "desc": "扫描网易版加密存档、解密导出副本，再转成 OBJ 模型的路径。",
    "toc": [("steps", "操作步骤"), ("check", "检查结果")],
    "html": """
<h1>网易存档：解密后再导出</h1>
<p class="lead">网易版存档是加密的，需要先导出解密副本，再用副本导出模型。完整字段见 <a href="{p}local/world/netease-decrypt.html">网易存档解密</a>。</p>

<h2 id="steps">操作步骤</h2>
<ol class="steps">
  <li>首页进入「网易存档解密」，点「扫描网易版存档」。被系统隔离时改用「Shizuku 提权扫描（被系统隔离时用）」，或点「手动指定存档文件夹」选到含 <code>level.dat</code> 的那一层（直接解密导出）。</li>
  <li>扫描完成后在「选择要导出的存档」列表里点一个存档，再点「解密并导出到下载目录」。</li>
  <li>完成提示「已导出到下载目录」，状态区显示「落点：<路径>（可直接在「导出」页转 OBJ）」；副本位于 <code>Download/MinewaysMobile/网易存档/</code>，并会自动设为当前世界。</li>
  <li>回到「存档转模型」，按 <a href="{p}start/flow-model.html">存档转模型</a> 继续导出 OBJ（路径已自动填好）。</li>
</ol>

<h2 id="check">检查结果</h2>
<ul>
  <li>列表每项显示存档名、大小、「· 网易加密 / · 未加密」与路径；原存档不会被修改。</li>
  <li>导出副本里应有 <code>level.dat</code> 与 <code>region/</code>；普通未加密存档可直接在「存档转模型」里选，不必先解密。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 参与贡献

PAGES["contribute/index.html"] = {
    "title": "贡献指南",
    "desc": "如何为 AshenFlame Foundry 官方文档贡献内容：仓库结构、修改流程与自检。",
    "toc": [("start", "开始之前"), ("layout", "仓库结构"), ("edit", "修改一篇文档"), ("new", "新增一篇文档"), ("pr", "提交 PR"), ("checklist", "发布前自检")],
    "html": """
<h1>贡献指南</h1>
<p class="lead">文档站是纯静态站点，由 <code>build.py</code> 从内容源生成。修文字、补报错、加新页面都只需要改内容源。</p>

<h2 id="start">开始之前</h2>
<ul>
  <li>先读 <a href="{p}contribute/style.html">写作规范</a>：内容以应用源码为准，不照抄旧说明、不凭猜测。</li>
  <li>需要 Python 3.9+，无第三方依赖。</li>
  <li>文档错误可以直接到文档仓库提 Issue；应用相关问题提到应用仓库。</li>
</ul>

<h2 id="layout">仓库结构</h2>
<pre><code>aff-docs/
├─ build.py          # 零依赖生成器：结构 + 内容 → 静态站
├─ structure.py      # 目录结构：大分类 / 小分类 / 子分类 / 页面顺序
├─ pages.py          # 静态文档页正文（开始使用、贡献指南等）
├─ content.py        # 合并 catalog/* 的 50 个功能条目 + 全局报错
├─ catalog/          # 按大分类拆分的功能条目：world / model / media / play / system / about.py
├─ data/web_tools.json  # 从源码提取的 132 个在线站点与分类
├─ assets/           # style.css / app.js / logo.png / favicon-32.png …
├─ local/ online/ errors/ start/ contribute/   # 生成的页面，勿手改
└─ search.json / sitemap.xml / robots.txt / llms.txt</code></pre>

<h2 id="edit">修改一篇文档</h2>
<ol class="steps">
  <li><strong>Fork 并克隆</strong>：<code>git clone https://github.com/&lt;你的用户名&gt;/AshenFlameFoundry-Docs.git</code>。</li>
  <li><strong>改内容</strong>：本地功能改 <code>catalog/&lt;分类&gt;.py</code> 里对应字典的 <code>summary / entry / requires / steps / options / outputs / tips / errors</code>；全局报错改 <code>content.py</code> 的 <code>GLOBAL_ERRORS</code>；静态页面改 <code>pages.py</code>。</li>
  <li><strong>重新生成</strong>：在仓库根目录执行 <code>python build.py</code>。</li>
  <li><strong>本地预览</strong>：<code>python -m http.server 8000</code> 后打开 <code>http://localhost:8000/</code>。</li>
  <li><strong>提 PR</strong>：说明改了哪些功能、依据的源码位置或复现步骤。</li>
</ol>

<h2 id="new">新增一篇文档</h2>
<ol class="steps">
  <li>在 <code>pages.py</code> 的 <code>PAGES</code> 里加一条：<code>"start/xxx.html": {"title": ..., "desc": ..., "toc": [...], "html": "..."}</code>。</li>
  <li>在 <code>structure.py</code> 对应分组里加一行：<code>("页面标题", "start/xxx.html")</code>。</li>
  <li>需要新的小分类 / 子分类时，在 <code>structure.py</code> 里加一个分组数组，并在 <code>build.py</code> 的 <code>nav_tree()</code> 里拼进导航树。</li>
  <li>运行 <code>python build.py</code>：导航、面包屑、上一页 / 下一页、搜索索引、sitemap 与 llms.txt 会自动更新。</li>
</ol>

<h2 id="pr">提交 PR</h2>
<ul>
  <li>一个 PR 只做一件事：改文字、补报错、加页面分开提。</li>
  <li>合并 PR 后可把名字与说明加进 <code>build.py</code> 的 <code>CONTRIBUTORS</code>；署名口径见 <a href="{p}contribute/credits.html">署名与许可</a>。</li>
</ul>

<h2 id="checklist">发布前自检</h2>
<ul>
  <li>手机宽度（&lt; 420px）与桌面宽度都可读；浅色 / 深色下对比度正常。</li>
  <li>新增链接无 404；保留已有页面的路径，避免外部链接失效。</li>
  <li>只改内容源与资源文件，不手改生成的 HTML。</li>
</ul>
""",
}

PAGES["contribute/style.html"] = {
    "title": "写作规范",
    "desc": "文档写作规范：以源码为准、可操作、报错写法、风格与 AI 可抓取约定。",
    "toc": [("rules", "写作规范"), ("ai", "AI 可抓取约定")],
    "html": """
<h1>写作规范</h1>
<p class="lead">目标是让第一次用工具箱的人照着一页就能做成事，遇到报错能直接找到处理办法。</p>

<h2 id="rules">写作规范</h2>
<ul>
  <li><b>以源码为准</b>：功能描述、路径、开关名、错误提示必须能在当前源码里对应到（Activity / 常量 / 字符串）。</li>
  <li><b>可操作</b>：步骤从用户看到的第一屏写起，写清按钮名称（用「」包住）与预期结果；产物写完整路径或「怎么取出」。</li>
  <li><b>报错写「现象 → 原因 → 做法」</b>：现象尽量用源码里的原提示，给出可验证的处理步骤。</li>
  <li><b>风格</b>：简体中文、无 emoji、术语统一（「存档转模型」「基岩 ⇄ Java 转换」「任务中心」）；一句话能讲清就不写两句。</li>
  <li><b>HTML</b>：正文允许 <code>&lt;code&gt;</code>、<code>&lt;b&gt;</code>、<code>&lt;a&gt;</code>、<code>&lt;table&gt;</code>；不要写脚本或外链样式。</li>
  <li><b>结构稳定</b>：已有页面的路径不要改，确需更名时在 PR 里注明并保留跳转。</li>
</ul>

<h2 id="ai">AI 可抓取约定</h2>
<ul>
  <li>页面是服务端生成的完整 HTML，正文不依赖 JavaScript；脚本只负责主题、搜索与目录高亮。</li>
  <li><code>llms.txt</code> 按大分类 → 小分类 → 子分类列出全部页面与摘要；<code>search.json</code> 给出标题、分类路径、关键词与 URL；<code>sitemap.xml</code> 与 <code>robots.txt</code> 允许全站抓取。</li>
  <li>每个页面都带 <code>TechArticle</code> 与 <code>BreadcrumbList</code> JSON-LD，层级与页面内面包屑一致；报错页带 <code>FAQPage</code>。</li>
  <li>改版时保持语义标签（<code>main</code> / <code>article</code>、h1 → h2 不乱跳）与上述文件的持续生成。</li>
</ul>
""",
}

PAGES["contribute/credits.html"] = {
    "title": "署名与许可",
    "desc": "AshenFlame Foundry 文档主开发与贡献者署名，以及文档许可与取材说明。",
    "toc": [("credits", "主开发与贡献者"), ("rule", "署名口径"), ("license", "许可")],
    "html": """
<h1>署名与许可</h1>
<p class="lead">文档署名与应用内「关于」页、GitHub 仓库保持一致。</p>

<h2 id="credits">主开发与贡献者</h2>
<table>
<thead><tr><th>角色</th><th>名字</th><th>说明</th></tr></thead>
<tbody>
<tr><td>主开发</td><td><a href="https://github.com/151shi23" target="_blank" rel="noopener">151shi23</a></td><td>个人移植开发工具，不属于任何团队与组织；移植（桌面版 Mineways → 安卓）与全部实现均由开发者本人主导。</td></tr>
<tr><td>贡献者 · 测试</td><td><a href="https://github.com/151shi23/AshenFlameFoundry" target="_blank" rel="noopener">AshenFlame·赤犹</a></td><td>测试反馈：找出导出选项失效、3D 预览、0 方块、玻璃漏导、维度错误、选择器三态等多个问题，并给出可复现现象与日志。</td></tr>
<tr><td>贡献者 · 策划与新功能建议</td><td><a href="https://github.com/ZEROJILING" target="_blank" rel="noopener">AshenFlame·ZERO寂零</a></td><td>功能取舍与优先级、方向提案；不少工具入口与改进建议最初来自他的提案。</td></tr>
<tr><td>贡献者 · 界面与主题</td><td><a href="https://github.com/151shi23/AshenFlameFoundry/pulls" target="_blank" rel="noopener">WINDQI</a></td><td>浅色主题、Google Sans 字体、设计令牌与连续曲率圆角（PR #1）。</td></tr>
</tbody>
</table>

<h2 id="rule">署名口径</h2>
<ul>
  <li>主开发 151shi23 是 151shi123 个人移植开发工具，不属于任何团队与组织。</li>
  <li>贡献者按实际贡献列名；合并 PR 后可把自己的名字与说明加进 <code>build.py</code> 的 <code>CONTRIBUTORS</code>。</li>
  <li>应用内「关于 → 社区 → 贡献者」、GitHub 仓库 <code>README.md</code> 与 <code>CONTRIBUTORS.md</code>、本页四处口径逐字一致。</li>
</ul>

<h2 id="license">许可</h2>
<ul>
  <li>文档文本与站点代码以 MIT 许可发布，见仓库 <code>LICENSE</code>。</li>
  <li>应用本体及其素材遵循 <a href="https://github.com/151shi23/AshenFlameFoundry" target="_blank" rel="noopener">AshenFlameFoundry</a> 仓库内的许可与第三方声明。</li>
  <li>文档内容依据应用源码与各开源项目（Mineways / Chunker / arnis / Assimp / cubiomes 等）的公开许可整理，仅作使用说明。</li>
</ul>
""",
}
