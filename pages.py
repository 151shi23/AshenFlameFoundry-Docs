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
    "plain": "装它和装普通手机软件一样：下载 APK、点开、允许安装。以后出新版直接再装一次覆盖上去就行，不用先卸载，数据也不会丢。",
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
  <li><b>云端开关</b>：部分功能可能被开发者临时远程收起。收起后入口会消失，直接打开页面会提示「这个功能已被云端关闭」，恢复后自动回来。</li>
  <li><b>云端文案</b>：部分标题、说明与排序可能由开发者远程调整，以应用内实际显示为准。</li>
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
  <li><b>换机</b>：应用设置随系统备份迁移；产物文件需自行复制 <code>Download/MinewaysMobile/</code> 与 <code>files/exports/</code>。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 开始使用 · 上手流程

PAGES["start/flow-model.html"] = {
    "title": "存档转模型：把游戏里的房子变成 3D 模型",
    "desc": "用四条指令完成 Java 版存档到带贴图 OBJ 模型的导出。",
    "plain": "「存档转模型」说白了就是：把你在《我的世界》里盖的房子、挖的地形，打包成一个 3D 模型文件（OBJ）。有了它，就能在 Blender、Prisma3D 这类软件里打开、做动画，甚至拿去 3D 打印。",
    "toc": [("steps", "操作步骤"), ("check", "检查结果"), ("next", "下一步")],
    "html": """
<h1>存档转模型：把游戏里的房子变成 3D 模型</h1>
<p class="lead">适合 Java 版存档（含自动解密的网易存档）。每个按钮与字段的完整说明见 <a href="{p}local/world/save-to-model.html">存档转模型</a>。</p>

<h2 id="steps">操作步骤</h2>
<ol class="steps">
  <li><strong>选存档</strong>：首页进入「存档导出」，点「选择存档目录」，选到含 <code>level.dat</code> 的那一层（就是点进去能看到 <code>region</code> 文件夹的那一层）。</li>
  <li><strong>框范围</strong>：填起点 / 终点坐标，或把 3 个 / 6 个数直接粘进任意一格；留空按 -64 / 319 / 64（大概就是整张图中间那一块，够用）。</li>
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
  <li>基岩版存档不能直接导出，先走 <a href="{p}start/flow-convert.html">基岩转 Java</a>，转完点「去导出模型」会自动回到这里。</li>
  <li>网易版存档先走 <a href="{p}start/flow-netease.html">网易存档解密</a>。</li>
</ul>
""",
}

PAGES["start/flow-convert.html"] = {
    "title": "基岩转 Java：把基岩版存档翻译成 Java 版",
    "desc": "把基岩版世界转换成 Java 版世界，再继续导出 OBJ 的完整路径。",
    "plain": "「基岩版」和「Java 版」是《我的世界》两种不同的存档格式，可以理解成两种方言。导出模型的内核只听得懂 Java 版，所以基岩版存档要先在这里「翻译」一遍，转完就能直接导出模型。",
    "toc": [("steps", "操作步骤"), ("check", "检查结果")],
    "html": """
<h1>基岩转 Java：把基岩版存档翻译成 Java 版</h1>
<p class="lead">基岩版世界不能被 Mineways 内核直接导出，需要先用内置的 Chunker 内核转成 Java 版。完整说明见 <a href="{p}local/world/bedrock-to-java.html">存档格式转换</a>。</p>

<h2 id="steps">操作步骤</h2>
<ol class="steps">
  <li>首页进入「基岩 → Java 转换」，点「选择要转换的存档目录」，选到含 <code>level.dat</code> 与 <code>db/</code> 的存档根目录（点进去能看到 <code>db</code> 文件夹的那一层）。</li>
  <li>在「2 · 目标格式」的「转换为」下拉框选 Java 版目标，点「开始转换」；结果区先显示准备提示，随后进度条按百分比推进。</li>
  <li>转换成功后结果区出现「去导出模型」「打开输出目录」两个按钮。点「去导出模型」，应用会把转好的 Java 版世界 <code>converted/world</code> 自动带进「存档转模型」页并切到导出页，提示「已带入转换结果，可以直接导出 OBJ」。</li>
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
    "plain": "网易版存档是加了密的，直接打不开。这一步相当于用工具把存档复制一份「能读的副本」出来，原存档不动；之后拿这份副本去导出模型。",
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

PAGES["contribute/guide.html"] = {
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
  <li>文档错误可以直接到文档仓库提 Issue，或发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>；应用相关问题提到应用仓库。</li>
</ul>

<h2 id="layout">仓库结构</h2>
<pre><code>aff-docs/
├─ build.py          # 零依赖生成器：结构 + 内容 → 静态站
├─ structure.py      # 目录结构：大分类 / 小分类 / 子分类 / 页面顺序
├─ pages.py          # 静态文档页正文（新手上路、进阶与发布、插件开发、贡献指南等）
├─ content.py        # 合并 catalog/* 的 50 个功能条目 + 全局报错
├─ catalog/          # 按大分类拆分的功能条目：world / model / media / play / system / about.py
├─ data/web_tools.json  # 从源码提取的 132 个在线站点与分类
├─ assets/           # style.css / app.js / logo.png / favicon-32.png …
├─ start/ local/ online/ advanced/ plugin/ errors/ contribute/   # 生成的页面，勿手改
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
  <li>不方便提 PR 也可以直接把修改内容发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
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
  <li>联系与投稿邮箱：<a href="mailto:1871915299@qq.com">1871915299@qq.com</a>，详见 <a href="{p}contribute/contact.html">联系与反馈</a>。</li>
</ul>

<h2 id="license">许可</h2>
<ul>
  <li>文档文本与站点代码以 MIT 许可发布，见仓库 <code>LICENSE</code>。</li>
  <li>应用本体及其素材遵循 <a href="https://github.com/151shi23/AshenFlameFoundry" target="_blank" rel="noopener">AshenFlameFoundry</a> 仓库内的许可与第三方声明。</li>
  <li>文档内容依据应用源码与各开源项目（Mineways / Chunker / arnis / Assimp / cubiomes 等）的公开许可整理，仅作使用说明。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 新手上路 · 入门

PAGES["start/what-is.html"] = {
    "title": "这是什么",
    "desc": "第一次打开工具箱先看这一页：它是什么、能做什么、不能做什么、本地功能和在线工具有什么区别。",
    "plain": "一句话：它把《我的世界》玩家和创作者常用的文件活——存档转模型、格式转换、做材质包、看模型、做动画——搬到手机上，不用开电脑。",
    "toc": [("can", "它能做什么"), ("cannot", "它不做什么"), ("kinds", "两种功能"), ("next", "接下来看什么")],
    "html": """
<h1>这是什么</h1>
<p class="lead">AshenFlame Foundry（烬火工具箱）是 151shi23 个人移植开发的安卓工具箱，专门服务 Minecraft 玩家和内容创作者：把存档导出、格式转换、建模预览、材质与影音处理这些原本要在电脑上做的事，搬到手机上完成。</p>

<h2 id="can">它能做什么</h2>
<p>不用记全部，先看哪一类和你有关：</p>
<table>
<thead><tr><th>你想做的事</th><th>用哪些功能</th></tr></thead>
<tbody>
<tr><td>把 Minecraft 存档变成 3D 模型（OBJ）</td><td><a href="{p}local/world/save-to-model.html">存档转模型</a>、<a href="{p}local/world/bedrock-to-java.html">存档格式转换</a>、<a href="{p}local/world/netease-decrypt.html">网易存档解密</a></td></tr>
<tr><td>在手机上看模型、改模型、做皮肤和动画</td><td><a href="{p}local/model/3d-preview.html">3D 预览</a>、<a href="{p}local/model/png-to-model.html">图片转模型</a>、<a href="{p}local/model/skin-studio.html">角色皮肤工作室</a>、<a href="{p}local/model/blockbench.html">Blockbench</a>、<a href="{p}local/model/mocap.html">动作捕捉</a></td></tr>
<tr><td>转换文件格式、做材质包、处理图片和视频</td><td><a href="{p}local/media/format-convert.html">格式转换</a>、<a href="{p}local/media/bedrock-pack-to-java.html">基岩材质包转 Java</a>、<a href="{p}local/media/gif-workbench.html">GIF 工具</a>、<a href="{p}local/media/opencut.html">视频剪辑</a></td></tr>
<tr><td>找资源、下载地图 / 模型 / 材质</td><td><a href="{p}local/play/plaza.html">资源广场</a>、<a href="{p}online/index.html">在线工具</a>、<a href="{p}local/play/komi-store.html">开源商店</a></td></tr>
<tr><td>修文件、看日志、管文件、玩启动器</td><td><a href="{p}local/world/file-repair.html">文件修复</a>、<a href="{p}local/system/log-diagnosis.html">日志诊断</a>、<a href="{p}local/system/vault.html">文件保险箱</a>、<a href="{p}local/system/magicloader.html">基岩版启动器</a></td></tr>
<tr><td>看后台任务、看消息、清空间</td><td><a href="{p}local/about/job-center.html">任务中心</a>、<a href="{p}local/about/inbox.html">消息中心</a>、<a href="{p}local/about/storage-center.html">存储中心</a></td></tr>
</tbody>
</table>

<h2 id="cannot">它不做什么</h2>
<ul>
  <li><b>不是 Mojang 官方产品</b>，也不提供外挂、修改游戏数据或绕过正版验证的功能。</li>
  <li><b>不收费</b>：当前所有功能免费开放；「白名单功能」只是开放范围的标记，不需要付费。</li>
  <li><b>不改你的原始存档</b>：转换、导出、解密都会先复制到应用自己的目录里再处理，原文件保持不动。</li>
  <li><b>不偷偷上传文件</b>：导出、转换、修图都在手机本地完成；只有你主动使用在线工具、资源下载、更新检查时才联网。</li>
</ul>

<h2 id="kinds">两种功能：本地功能 与 在线工具</h2>
<table>
<thead><tr><th>类型</th><th>是什么</th><th>在哪找</th></tr></thead>
<tbody>
<tr><td><b>本地功能</b></td><td>装在手机里的工具，离线也能用（50 个）</td><td>首页「全部 / 免费 / 白名单功能」页签；每个功能在 <a href="{p}local/index.html">功能手册</a> 里都有一页说明</td></tr>
<tr><td><b>在线工具</b></td><td>别人做好的网页工具，点开在内置浏览器里打开，需要联网（132 个站点）</td><td>首页「资源」页签或 <a href="{p}online/index.html">在线工具</a> 列表</td></tr>
<tr><td><b>统一层功能</b></td><td>任务中心、消息中心、存储中心，入口固定在「关于 → 快捷入口」</td><td>见 <a href="{p}start/ui.html">界面与导航</a></td></tr>
</tbody>
</table>

<h2 id="next">接下来看什么</h2>
<ol class="steps">
  <li>想马上用起来：看 <a href="{p}start/quickstart.html">5 分钟上手</a>。</li>
  <li>遇到不认识的词（存档、level.dat、OBJ、Shizuku…）：查 <a href="{p}start/glossary.html">术语表</a>。</li>
  <li>想知道怎么把资源上架到资源广场，或推荐一个网站：看 <a href="{p}dev/index.html">开发</a>。</li>
</ol>
""",
}

PAGES["start/quickstart.html"] = {
    "title": "5 分钟上手",
    "desc": "从安装到完成第一个任务：选设备、安装、认界面、跑通一次导出，以及遇到问题怎么查。",
    "plain": "这个工具箱可以理解成「手机上的 Minecraft 文件加工厂」：把存档变成 3D 模型、把基岩版存档变成 Java 版、把图片变成模型、把材质包互相转换……原来要在电脑上做的事，手机上点几下就行。",
    "toc": [("ready", "先确认手机"), ("install", "安装"), ("first", "打开后先看这三处"), ("try", "试一个功能"), ("help", "卡住了怎么办")],
    "html": """
<h1>5 分钟上手</h1>
<p class="lead">照着下面五步做一遍，你就知道这个工具箱怎么用了。每一步都只写「点哪里、看到什么」。</p>

<h2 id="ready">第 1 步 · 先确认手机</h2>
<ul>
  <li>系统：Android 8.0 或更高。</li>
  <li>处理器：64 位 ARM（现在的手机基本都是；32 位老机型装不了）。</li>
  <li>空间：安装包约 218 MB，再留出 2 GB 以上空间给导出和转换。</li>
</ul>

<h2 id="install">第 2 步 · 安装</h2>
<ol class="steps">
  <li>下载最新版 APK，点开安装；系统提示「允许安装未知应用」时按提示允许。</li>
  <li>以后升级直接装新版即可，<b>不用先卸载</b>（版本共用同一张签名证书）。</li>
  <li>首次打开如果弹出引导窗口，读完后关掉。</li>
</ol>

<h2 id="first">第 3 步 · 打开后先看这三处</h2>
<ul>
  <li><b>底部页签</b>：「全部」是本地工具和在线工具混排；「免费」「白名单功能」按开放范围筛；「资源」是在线资源站；「关于」里有身份卡、二级菜单和统一入口。</li>
  <li><b>顶部搜索框</b>：直接搜功能名或关键词，例如「导出」「种子」「转换」。</li>
  <li><b>关于 → 快捷入口</b>：任务中心、消息中心、存储中心都在这里，首页不会重复放。</li>
</ul>
<p>更细的说明见 <a href="{p}start/ui.html">界面与导航</a>。</p>

<h2 id="try">第 4 步 · 试一个功能</h2>
<p>推荐从「存档转模型」开始，这是最常用的功能：</p>
<ol class="steps">
  <li>首页点「存档导出」（进入后标题是「存档转模型」）。</li>
  <li>点「选择存档目录」，进到存档文件夹，<b>选到同时有 <code>level.dat</code> 和 <code>region</code> 文件夹的那一层</b>。</li>
  <li>坐标范围留空即可（默认 -64 / 319 / 64），直接点「开始导出 OBJ」。</li>
  <li>完成后到 <code>Download/MinewaysMobile/</code> 找 ZIP，或点「预览模型（自动贴图）」当场看效果。</li>
</ol>
<p>存档是基岩版的？先看 <a href="{p}start/flow-convert.html">基岩转 Java</a>；是网易版加密存档？先看 <a href="{p}start/flow-netease.html">网易存档</a>。</p>

<h2 id="help">第 5 步 · 卡住了怎么办</h2>
<ol class="steps">
  <li>先看页面上的提示文字——大部分问题页面已经写了原因（例如「这层目录里没有 level.dat」）。</li>
  <li>到 <a href="{p}errors/index.html">报错排查</a> 按现象查处理办法。</li>
  <li>还解决不了：到「关于 → 诊断与日志」复制日志，发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a> 或提 Issue。</li>
</ol>
<div class="callout"><b>新手最容易踩的四个坑：</b>① 选存档要选到含 <code>level.dat</code> 的那一层；② 基岩版存档不能直接导出，要先转 Java 版；③ 导出 0 个方块先查「维度」和坐标范围；④ 入口不见了通常是被云端临时下架，不是手机坏了。</div>
""",
}

PAGES["start/glossary.html"] = {
    "title": "术语表",
    "desc": "文档里常见名词的通俗解释：存档、level.dat、region、db、OBJ、材质包、Shizuku、arm64、任务中心等。",
    "toc": [("names", "功能名说人话"), ("save", "存档相关"), ("model", "模型与文件"), ("system", "手机与系统"), ("app", "工具箱里的说法")],
    "html": """
<h1>术语表</h1>
<p class="lead">看到不认识的词就来这里查。每条只讲「是什么」和「你在哪会看到它」。</p>

<h2 id="names">功能名说人话</h2>
<p>不少功能名看着像专业术语，其实一句话就能说明白：</p>
<div class="table-wrap"><table>
<thead><tr><th>功能名</th><th>说人话</th><th>打个比方</th></tr></thead>
<tbody>
<tr><td><b>存档转模型</b></td><td>把你在游戏里盖的房子、挖的地形，变成一个 3D 模型文件（OBJ），能在 Blender、Prisma3D 里打开。</td><td>把房子「缩」成一个能拿在手里转的模型</td></tr>
<tr><td><b>基岩转 Java</b></td><td>把基岩版存档「翻译」成 Java 版存档；因为导出模型的内核只认 Java 版，所以要先翻译。</td><td>两种方言之间做翻译</td></tr>
<tr><td><b>网易存档解密</b></td><td>把网易版加密存档复制成一份能读的副本，原存档不动。</td><td>给上锁的箱子配一把钥匙</td></tr>
<tr><td><b>工具联动</b></td><td>上一个功能做出来的文件，直接给下一个功能接着用，比如转完 Java 直接去导出模型。每个功能页里的「和其他功能联动」小节写了它怎么和别的功能串起来。</td><td>流水线：切菜 → 下锅 → 装盘</td></tr>
<tr><td><b>3D 预览</b></td><td>在手机里直接转着看模型，不用装别的软件。</td><td>把模型拿在手里转着看</td></tr>
<tr><td><b>导出选项</b></td><td>导出模型前的详细设置，不改也能正常导出。</td><td>打印前的「高级设置」</td></tr>
</tbody>
</table></div>

<h2 id="save">存档相关</h2>
<table>
<thead><tr><th>名词</th><th>通俗解释</th></tr></thead>
<tbody>
<tr><td><b>存档 / 世界</b></td><td>一个 Minecraft 世界对应的整个文件夹，里面有地形、方块、玩家数据。</td></tr>
<tr><td><code>level.dat</code></td><td>存档的「身份证」，标记这一层就是存档根目录。选存档时必须选到有它的那一层。</td></tr>
<tr><td><code>region/</code></td><td>Java 版存档存放地形的文件夹。有它才说明是 Java 版，才能直接导出模型。</td></tr>
<tr><td><code>db/</code></td><td>基岩版存档的数据文件夹。只有 <code>db/</code> 没有 <code>region/</code>，就是基岩版，要先转成 Java 版。</td></tr>
<tr><td><b>网易加密存档</b></td><td>网易版客户端保存的加密存档，需要先用「网易存档解密」导出副本才能用。</td></tr>
<tr><td><b>维度</b></td><td>主世界 / 下界 / 末地。导出模型时选错维度，会导出空地图或 0 个方块。</td></tr>
<tr><td><b>坐标</b></td><td>建筑在存档里的位置（X / Y / Z）。导出时用起点和终点两个坐标框出范围，Y 是高度。</td></tr>
</tbody>
</table>

<h2 id="model">模型与文件</h2>
<table>
<thead><tr><th>名词</th><th>通俗解释</th></tr></thead>
<tbody>
<tr><td><b>OBJ / MTL</b></td><td>最常见的 3D 模型格式。OBJ 存形状，MTL 存材质，贴图是一张张图片，三者放在一起用。</td></tr>
<tr><td><b>贴图 / 纹理</b></td><td>贴在模型表面的图片。导出选项里可以选整幅大图或每个方块单独一张。</td></tr>
<tr><td><b>材质包 / 资源包</b></td><td>替换游戏里方块、物品外观的压缩包（通常是 <code>.zip</code> 或 <code>.mcpack</code>）。</td></tr>
<tr><td><b>面剔除</b></td><td>被相邻方块挡住的那些面不导出，模型更小、更快。标准 / 全显示 / 强剔除三档。</td></tr>
<tr><td><b>P3D</b></td><td>Prisma3D 的工程文件，手机上做 3D 动画的软件。</td></tr>
<tr><td><b>KGM</b></td><td>酷狗音乐的加密音频格式，本地播放器可以直接播。</td></tr>
</tbody>
</table>

<h2 id="system">手机与系统</h2>
<table>
<thead><tr><th>名词</th><th>通俗解释</th></tr></thead>
<tbody>
<tr><td><b>arm64 / arm64-v8a</b></td><td>64 位 ARM 处理器架构。本应用只支持它；Blender 渲染、真实世界生成等还依赖它自带的高级库。</td></tr>
<tr><td><b>Shizuku</b></td><td>一个帮你给应用「临时借 ADB 权限」的工具。网易存档提权扫描、Blender 渲染、本地播放器全盘扫描等会用到；不装不影响其他功能。</td></tr>
<tr><td><b>ADB</b></td><td>安卓调试桥，电脑连手机执行命令的工具。Shizuku 可以用无线调试或 ADB 启动。</td></tr>
<tr><td><b>WebView</b></td><td>安卓系统自带的网页内核。Blockbench、皮肤工作室、视频剪辑等内置网页工具依赖它，白屏时先更新系统 WebView。</td></tr>
<tr><td><code>Android/data/…</code></td><td>应用私有目录，Android 11 以后文件管理器默认进不去，需要用应用内的分享 / 导出按钮取出文件。</td></tr>
<tr><td><code>Download/MinewaysMobile/</code></td><td>应用放到公共下载目录里的产物，文件管理器直接能看到。</td></tr>
</tbody>
</table>

<h2 id="app">工具箱里的说法</h2>
<table>
<thead><tr><th>名词</th><th>通俗解释</th></tr></thead>
<tbody>
<tr><td><b>本地功能</b></td><td>装在应用里、离线也能用的工具，首页工具卡点进去就是。</td></tr>
<tr><td><b>在线工具</b></td><td>别人做的网页工具，点开在内置浏览器里打开，需要联网。</td></tr>
<tr><td><b>统一层功能</b></td><td>任务中心、消息中心、存储中心。入口只在「关于 → 快捷入口」。</td></tr>
<tr><td><b>任务中心</b></td><td>导出、转换、渲染这类耗时任务统一排队的地方：有进度、能取消、能看历史。</td></tr>
<tr><td><b>更新闸门</b></td><td>启动时检查新版本的机制。一般只提示更新，可以关掉继续用旧版。</td></tr>
<tr><td><b>白名单功能</b></td><td>开放范围标记，不是付费档位。</td></tr>
<tr><td><b>云端关闭 / 云端下架</b></td><td>开发者可以远程临时收起某个功能，入口会消失或提示「已被云端关闭」，恢复后自动回来。</td></tr>
<tr><td><b>诊断与日志</b></td><td>「关于 → 诊断与日志」里的运行记录，反馈问题时复制它最有帮助。</td></tr>
</tbody>
</table>
""",
}

PAGES["start/faq.html"] = {
    "title": "常见问题",
    "desc": "新手最常问的问题：收费吗、要联网吗、会不会改存档、支持什么设备、怎么反馈问题。",
    "toc": [("basic", "基础"), ("use", "使用"), ("data", "文件与数据"), ("feedback", "问题与反馈")],
    "html": """
<h1>常见问题</h1>
<p class="lead">这里回答「第一次用」最常问的问题。具体报错请到 <a href="{p}errors/index.html">报错排查</a>。</p>

<h2 id="basic">基础</h2>
<h3>要花钱吗？</h3>
<p>不用。当前所有功能免费开放；「白名单功能」只是开放范围标记，不是收费档。</p>
<h3>必须联网吗？</h3>
<p>不必。导出、转换、建模、修图等本地功能都能离线用。只有在线工具、资源广场下载、开源商店、更新检查、公告这些需要网络。</p>
<h3>支持苹果手机 / 电脑 / 32 位老手机吗？</h3>
<p>不支持。只提供 Android 64 位 ARM（arm64-v8a）版本，系统要求 Android 8.0 及以上。</p>
<h3>它和电脑版 Mineways 是什么关系？</h3>
<p>「存档转模型」的导出内核移植自桌面版 Mineways，其余功能是围绕手机使用场景补充的本地工具。</p>

<h2 id="use">使用</h2>
<h3>第一次用，该从哪个功能开始？</h3>
<p>看 <a href="{p}start/quickstart.html">5 分钟上手</a>；最常见的路线是 <a href="{p}start/flow-model.html">存档转模型</a>。</p>
<h3>为什么首页找不到某个功能 / 点了提示「已被云端关闭」？</h3>
<p>开发者可以远程临时收起某个功能（下架或维护中）。入口会消失，或者点进去提示「这个功能已被云端关闭」。等恢复后会自动回来，不需要重装。</p>
<h3>为什么有些功能要 Shizuku？</h3>
<p>访问 <code>Android/data</code> 里的存档、全盘扫描音乐、Blender 渲染等需要更高权限，安卓只允许通过 Shizuku 借到。不授权只影响这几个功能。安装方法见 <a href="{p}start/permissions.html">权限与 Shizuku</a>。</p>
<h3>提示更新，一定要装吗？</h3>
<p>一般只是提示，可以直接关掉继续用旧版；只有开发者标记为强制更新时才会拦截启动。详见 <a href="{p}start/t-update.html">更新提示与覆盖安装</a>。</p>
<h3>下载很慢 / 打不开 GitHub 怎么办？</h3>
<p>看 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败怎么办</a> 和 <a href="{p}start/t-github-access.html">GitHub 访问不了怎么办</a>。离线功能不受影响。</p>
<h3>安装失败 / 找不到导出的文件 / 空间不足？</h3>
<p>分别看 <a href="{p}start/t-install-fail.html">安装失败与解析包错误</a>、<a href="{p}start/t-find-files.html">找不到导出的文件</a>、<a href="{p}start/t-free-space.html">手机空间不足怎么清理</a>。</p>

<h2 id="data">文件与数据</h2>
<h3>会改坏我的存档吗？</h3>
<p>不会。转换、导出、解密都会先把存档复制到应用私有目录再处理，原始存档不动。</p>
<h3>导出的文件去哪找？</h3>
<p>优先看结果区或提示里的完整路径：公共产物在 <code>Download/MinewaysMobile/</code>；应用私有产物在 <code>Android/data/com.mineways/files/</code> 下，用页面上的「分享 / 导出」按钮取出。完整对照见 <a href="{p}start/storage.html">数据与文件位置</a>。</p>
<h3>手机空间不够了怎么办？</h3>
<p>到「关于 → 快捷入口 → 存储中心」，先清缓存（图片、音频、临时转换、预览缓存），导出产物和下载文件不会被删。</p>
<h3>我的数据会被上传吗？</h3>
<p>本地功能都在手机上处理，不上传文件。只有你主动打开在线工具、下载资源或检查更新时才会联网。</p>

<h2 id="feedback">问题与反馈</h2>
<h3>遇到报错 / 想反馈问题，需要带什么？</h3>
<p>到「关于 → 诊断与日志」复制全量日志；导出或转换失败时可以直接分享失败报告。把「你做了什么 + 看到什么 + 日志」发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>，或在 GitHub 仓库提 Issue。</p>
<h3>怎么联系开发者？</h3>
<p>邮箱 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>；也可以到 <a href="{p}contribute/contact.html">联系与反馈</a> 看其他渠道。</p>
""",
}

# ───────────────────────────────────────────── 进阶与发布 · 资源与收录

PAGES["advanced/publish-resource.html"] = {
    "title": "上架资源（投稿流程）",
    "desc": "怎么把地图、模型、材质、附加包、皮肤等资源上架到资源广场：准备材料、投稿、建 Release、写条目、过校验。",
    "toc": [("what", "先搞清楚资源放在哪"), ("prepare", "准备材料"), ("submit", "方式一：投稿 Issue"), ("pr", "方式二：自己提 PR"), ("rules", "发布约束"), ("update", "更新已有资源"), ("reject", "常见被拒原因")],
    "html": """
<h1>上架资源（投稿流程）</h1>
<p class="lead">资源广场里的资源不放在应用安装包里，而是放在一个独立的公开仓库。客户端启动后拉取目录，校验通过才显示。所以「上架资源」= 把文件传到那个仓库、再在目录里登记一条。</p>

<h2 id="what">先搞清楚资源放在哪</h2>
<ul>
  <li><b>资源仓库</b>：<a href="https://github.com/151shi23/MinewaysMobile-Resources" target="_blank" rel="noopener">151shi23/MinewaysMobile-Resources</a>，公开仓库。</li>
  <li><b>目录结构</b>：根目录按功能拆成多份 JSON：
<pre><code>catalog.json       总清单：catalog_version + 每个文件的 sha256
items.json         资源条目
creators.json      创作者
collections.json   主题合集 / 官方创作者合集
featured.json      本周精选
rankings.json      排行榜
search.json        别名 / 同义词 / 热门词 / 大分类与小分类</code></pre></li>
  <li><b>客户端怎么读</b>：先拉 <code>catalog.json</code>，再拉其余文件；所有文件的哈希和 <code>catalog_version</code> 都通过后才切换快照。任一项不对就继续用上一份完整快照，不会把不同版本混在一起。</li>
  <li><b>资源文件放哪</b>：每个资源一个独立的 GitHub Release，文件作为 Release 资产上传。客户端只信任这个仓库的 Releases 路径。</li>
</ul>

<h2 id="prepare">准备材料</h2>
<table>
<thead><tr><th>材料</th><th>要求</th></tr></thead>
<tbody>
<tr><td>资源压缩包</td><td>上传到 Release 的资产；文件名不能含 <code>/</code>、<code>\\</code>、<code>..</code>，不超过 180 个字符，可用字母、数字、<code>.</code> <code>_</code> <code>(</code> <code>)</code> <code>-</code>、中文和空格。</td></tr>
<tr><td>封面 / 预览图</td><td>放在<b>同一个 Release</b> 下，不能引用别的 Release 的图。</td></tr>
<tr><td>3D 预览（可选）</td><td>同样必须属于该资源的同一个 <code>release_tag</code>。</td></tr>
<tr><td>许可协议</td><td>必须写明，例如 <code>CC-BY-4.0</code>、<code>MIT</code>、<code>All-Rights-Reserved</code>；模型类资源还可以写更细的协议对象（见 <a href="{p}advanced/resource-schema.html">资源条目与协议字段</a>）。</td></tr>
<tr><td>文件信息</td><td>资产名 <code>asset_name</code>、大小 <code>size</code>（字节）、<code>sha256</code>（64 位小写十六进制）。</td></tr>
<tr><td>分类</td><td>一个大分类 + 一个小分类；小分类的 <code>parent</code> 必须等于大分类 id（分类表见 <a href="{p}advanced/resource-schema.html">资源条目与协议字段</a>）。</td></tr>
<tr><td>作者信息</td><td>创作者 id 需要在 <code>creators.json</code> 里存在；没有就先加一条。</td></tr>
</tbody>
</table>

<h2 id="submit">方式一：投稿 Issue（最简单）</h2>
<ol class="steps">
  <li>在应用里打开「资源广场」，找到「投稿」按钮（它打开的是资源仓库的 Issue 模板页）。也可以在浏览器打开：<br><code>https://github.com/151shi23/MinewaysMobile-Resources/issues/new?template=resource.yml</code></li>
  <li>按模板填：资源名、类型、分类、作者、许可、文件链接（网盘或直链）、简介、预览图。</li>
  <li>提交后等维护者审核。通过后由维护者上传 Release、写进 <code>items.json</code> 并更新目录。</li>
</ol>
<p>适合：不想碰 JSON、只投一两个资源的作者。云盘资源也走这条路，由维护者人工确认后登记。</p>

<h2 id="pr">方式二：自己提 PR（适合批量或频繁更新）</h2>
<ol class="steps">
  <li><strong>建 Release</strong>：在资源仓库新建 Release，tag 必须符合 <code>res-[小写字母数字-]-v[版本号]</code>，例如 <code>res-map-skyblock-v1.0</code>。上传资源包、封面、可选的 3D 预览。</li>
  <li><strong>算文件信息</strong>：记下资产的 <code>asset_name</code>、<code>size</code>、<code>sha256</code>，以及 <code>release_tag</code>。</li>
  <li><strong>写条目</strong>：在 <code>items.json</code> 里加一条（字段示例见 <a href="{p}advanced/resource-schema.html">资源条目与协议字段</a>）。云盘条目要写 <code>third_party=true</code>、<code>attribution</code> 和 <code>reviewed_at</code>。</li>
  <li><strong>更新目录</strong>：修改 <code>catalog.json</code> 的 <code>catalog_version</code>，并更新每个被改过文件的 <code>sha256</code>；所有 JSON 的 <code>catalog_version</code> 必须一致。</li>
  <li><strong>本地校验</strong>：
<pre><code>python tools/build_catalog.py
python tools/validate_resources.py</code></pre>
  PR 上 GitHub Actions 会跑同样的校验，失败不允许合并。</li>
  <li><strong>提 PR</strong>：说明资源是什么、依据哪个 Release、有没有版权/授权问题。</li>
</ol>

<h2 id="rules">发布约束</h2>
<ul>
  <li>每个官方资源一个独立 Release，tag 形如 <code>res-map-skyblock-v1.0</code>。</li>
  <li>资源更新<b>必须新建 Release</b>，旧 Release 保留。</li>
  <li><code>release_tag</code> 全局唯一，不可改名、不可替换同名资产。</li>
  <li>客户端只信任固定仓库 Releases 路径；tag / asset 与目录不一致，整条拒绝。</li>
  <li>预览图 / 3D 预览必须属于同一个资源的 <code>release_tag</code>。</li>
  <li>云盘资源只跳转浏览器 / 网盘 App，不抓取、不登录、不绕过提取码；云盘条目必须有 <code>reviewed_at</code>，由维护者人工确认。</li>
  <li>官方资源必须有 <code>license</code>、<code>sha256</code>、<code>size</code>、<code>asset_name</code>。</li>
  <li>每条资源必须同时有 <code>category</code>（大分类）与 <code>subcategory</code>（小分类），且小分类的 <code>parent</code> 等于大分类 id。</li>
  <li>第三方传输条目必须 <code>third_party=true</code> 且 <code>attribution</code> 非空。</li>
  <li><code>creator</code> 合集内所有资源必须属于合集声明的同一个 <code>creator_id</code>。</li>
  <li>云盘 <code>provider</code> 只能是 <code>baidu</code> / <code>quark</code> / <code>aliyun</code> / <code>123</code> / <code>lanzou</code> / <code>other</code>。</li>
</ul>

<h2 id="update">更新已有资源</h2>
<ol class="steps">
  <li>新建一个 Release（例如 <code>res-map-skyblock-v1.1</code>），上传新文件；旧 Release 不动。</li>
  <li>更新 <code>items.json</code> 里这条的 <code>release_tag</code>、<code>asset_name</code>、<code>size</code>、<code>sha256</code> 和版本号。</li>
  <li>重新生成 <code>catalog.json</code>、跑校验、提 PR。</li>
</ol>
<p>客户端发现新版本后会在资源管家 / 详情页提示更新，不会自动覆盖用户已下载的文件。</p>

<h2 id="reject">常见被拒原因</h2>
<table>
<thead><tr><th>现象</th><th>原因与改法</th></tr></thead>
<tbody>
<tr><td>校验报 tag 不合法</td><td>tag 不是 <code>res-xxx-v1.0</code> 格式，或包含大写字母、中文。</td></tr>
<tr><td>校验报资产名不合法</td><td>文件名含路径符号、<code>..</code>，或超过 180 个字符。</td></tr>
<tr><td>预览图被拒绝</td><td>预览图不在同一个 Release 下，或链接带了 <code>?</code> / <code>#</code>。</td></tr>
<tr><td>客户端不显示新资源</td><td>某个 JSON 的 <code>catalog_version</code> 没一起改，或 <code>catalog.json</code> 的 sha256 没更新——客户端会整份回退到旧快照。</td></tr>
<tr><td>分类报错</td><td>小分类的 <code>parent</code> 和大分类 id 对不上，或用了不存在的分类 id。</td></tr>
<tr><td>云盘条目被拒</td><td>缺 <code>third_party</code> / <code>attribution</code> / <code>reviewed_at</code>，或 provider 不在允许列表里。</td></tr>
<tr><td>版权 / 授权不明</td><td>没有写 <code>license</code>，或明显搬运他人作品。需要提供作者授权说明。</td></tr>
</tbody>
</table>
""",
}

PAGES["advanced/resource-schema.html"] = {
    "title": "资源条目与协议字段",
    "desc": "资源广场数据格式参考：items.json 条目、模型协议对象、15 个大分类与 35 个小分类、云盘字段与校验规则。",
    "toc": [("item", "资源条目 items.json"), ("model", "模型协议对象"), ("cloud", "云盘条目"), ("cats", "大分类与小分类"), ("search", "分类定义 search.json")],
    "html": """
<h1>资源条目与协议字段</h1>
<p class="lead">这一页是给要改 <code>items.json</code> 的人看的参考。投稿流程见 <a href="{p}advanced/publish-resource.html">上架资源</a>。</p>

<h2 id="item">资源条目 items.json</h2>
<p>官方资源（文件在资源仓库 Releases 里）的基本字段：</p>
<pre><code>{
  "id": "map-skyblock-01",
  "type": "map",
  "title": "空岛生存地图",
  "summary": "一句话介绍这张地图",
  "creator_id": "151shi23",
  "category": "cat-java-map",
  "subcategory": "cat-java-map-skyblock",
  "license": "CC-BY-4.0",
  "release_tag": "res-map-skyblock-v1.0",
  "asset_name": "skyblock-v1.0.zip",
  "size": 10485760,
  "sha256": "64 位小写十六进制",
  "preview": "https://github.com/151shi23/MinewaysMobile-Resources/releases/download/res-map-skyblock-v1.0/cover.png"
}</code></pre>
<p>要点：<code>id</code> 与 <code>release_tag</code> 全局唯一；<code>preview</code> 必须是同一个 <code>release_tag</code> 下的资产链接；<code>type=model</code> 时可以额外带 <code>model</code> 对象。</p>

<h2 id="model">模型协议对象（type=model 可带）</h2>
<p>详情页据此显示「模型参数」与「授权协议」两块；其他类型会忽略这个对象。</p>
<pre><code>"model": {
  "protocol": "CC-BY-4.0",
  "protocol_name": "署名 4.0 国际",
  "protocol_url": "https://creativecommons.org/licenses/by/4.0/",
  "allow_commercial": true,
  "allow_modify": true,
  "require_credit": true,
  "usage": "转载/二创请保留作者名与来源链接",
  "format": "glb",
  "software": "Blockbench",
  "polygons": 52310,
  "bones": 68,
  "animations": 12
}</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>类型</th><th>约束</th><th>缺省 / 显示</th></tr></thead>
<tbody>
<tr><td><code>protocol</code></td><td>字符串</td><td>≤40，可用 A-Z 0-9 . _ : -</td><td>空则用 <code>license</code></td></tr>
<tr><td><code>protocol_name</code></td><td>字符串</td><td>≤80</td><td>空则显示 <code>protocol</code></td></tr>
<tr><td><code>protocol_url</code></td><td>字符串</td><td>必须 https，可为空</td><td>为空不显示「查看协议全文」</td></tr>
<tr><td><code>allow_commercial</code></td><td>布尔</td><td>—</td><td>false 显示「商用需授权」</td></tr>
<tr><td><code>allow_modify</code></td><td>布尔</td><td>—</td><td>false 显示「修改需授权」</td></tr>
<tr><td><code>require_credit</code></td><td>布尔</td><td>缺省 true</td><td>true 显示「需署名」</td></tr>
<tr><td><code>usage</code></td><td>字符串</td><td>≤600</td><td>空则不显示</td></tr>
<tr><td><code>format</code></td><td>字符串</td><td>≤24，小写</td><td>空显示「—」</td></tr>
<tr><td><code>software</code></td><td>字符串</td><td>≤60</td><td>空则不显示</td></tr>
<tr><td><code>polygons</code></td><td>数字</td><td>-1 或 0…20,000,000</td><td>-1 显示「—」</td></tr>
<tr><td><code>bones</code></td><td>数字</td><td>-1 或 0…20,000</td><td>-1 显示「—」</td></tr>
<tr><td><code>animations</code></td><td>数字</td><td>-1 或 0…10,000</td><td>-1 显示「—」</td></tr>
</tbody>
</table></div>
<ul>
  <li>协议名优先 <code>protocol_name</code> → <code>protocol</code> → <code>license</code>。</li>
  <li>三个许可标签由 <code>allow_commercial / allow_modify / require_credit</code> 直接推导，不另设文案字段。</li>
  <li><code>model</code> 整体可省略，旧条目不受影响；字段越界整条资源会被丢弃。</li>
  <li>官方资源仍必须有顶层 <code>license</code>；<code>model.protocol</code> 只用于展示更细的授权信息。</li>
</ul>

<h2 id="cloud">云盘条目（第三方传输）</h2>
<pre><code>{
  "id": "pack-cloud-01",
  "type": "texture",
  "title": "某材质包",
  "category": "cat-java-texture",
  "subcategory": "cat-java-texture-real",
  "third_party": true,
  "attribution": "作者：某某 / 来源：某社区",
  "cloud": { "provider": "quark", "url": "https://pan.quark.cn/s/xxxx", "code": "1234" },
  "reviewed_at": "2026-12-01"
}</code></pre>
<p>约束：<code>provider</code> 只能是 <code>baidu</code> / <code>quark</code> / <code>aliyun</code> / <code>123</code> / <code>lanzou</code> / <code>other</code>；必须 <code>third_party=true</code>、<code>attribution</code> 非空、<code>reviewed_at</code> 有值；应用只负责跳转，不抓取、不登录、不绕过提取码。</p>

<h2 id="cats">大分类与小分类</h2>
<p>分类写在 <code>search.json</code> 的 <code>categories</code> 数组里：<code>level=big</code> 是大分类，<code>level=small</code> 是小分类并用 <code>parent</code> 指向大分类 id。资源页先显示大分类胶囊，选中后再显示对应小分类。</p>
<p><b>大分类（15 个）</b>：</p>
<div class="table-wrap"><table>
<thead><tr><th>大分类 id</th><th>显示名</th><th>type</th></tr></thead>
<tbody>
<tr><td><code>cat-java-map</code></td><td>Java 地图</td><td>map</td></tr>
<tr><td><code>cat-java-model</code></td><td>Java 模型</td><td>model</td></tr>
<tr><td><code>cat-java-texture</code></td><td>Java 材质</td><td>texture</td></tr>
<tr><td><code>cat-java-mod</code></td><td>Java 模组</td><td>other</td></tr>
<tr><td><code>cat-java-shader</code></td><td>Java 光影</td><td>other</td></tr>
<tr><td><code>cat-java-skin</code></td><td>Java 皮肤</td><td>other</td></tr>
<tr><td><code>cat-java-tool</code></td><td>Java 工具</td><td>other</td></tr>
<tr><td><code>cat-bedrock-map</code></td><td>基岩地图</td><td>map</td></tr>
<tr><td><code>cat-bedrock-model</code></td><td>基岩模型</td><td>model</td></tr>
<tr><td><code>cat-bedrock-texture</code></td><td>基岩材质</td><td>texture</td></tr>
<tr><td><code>cat-bedrock-addon</code></td><td>基岩附加包</td><td>other</td></tr>
<tr><td><code>cat-bedrock-skin</code></td><td>基岩皮肤</td><td>other</td></tr>
<tr><td><code>cat-bedrock-tool</code></td><td>基岩工具</td><td>other</td></tr>
<tr><td><code>cat-cross</code></td><td>通用跨版本</td><td>all</td></tr>
<tr><td><code>cat-other</code></td><td>其他资源</td><td>other</td></tr>
</tbody>
</table></div>
<p><b>小分类（35 个）</b>：</p>
<pre><code>Java 地图：生存 cat-java-map-survival / 建筑 cat-java-map-build / 冒险 cat-java-map-adventure / 空岛 cat-java-map-skyblock / 风景 cat-java-map-scenery
Java 模型：生物模型 cat-java-model-creature / 人物模型 cat-java-model-character / 动画模型 cat-java-model-anim
Java 材质：写实材质 cat-java-texture-real / 卡通材质 cat-java-texture-cartoon
Java 模组：科技模组 cat-java-mod-tech / 魔法模组 cat-java-mod-magic
Java 光影：写实光影 cat-java-shader-real / 卡通光影 cat-java-shader-cartoon
Java 皮肤：男皮肤 cat-java-skin-male / 女皮肤 cat-java-skin-female
Java 工具：编辑器 cat-java-tool-editor / 转换器 cat-java-tool-convert
基岩地图：生存 cat-bedrock-map-survival / 建筑 cat-bedrock-map-build
基岩模型：生物模型 cat-bedrock-model-creature / 人物模型 cat-bedrock-model-character / 动画模型 cat-bedrock-model-anim
基岩材质：写实材质 cat-bedrock-texture-real / 卡通材质 cat-bedrock-texture-cartoon
基岩附加包：玩法附加 cat-bedrock-addon-gameplay / 科技附加 cat-bedrock-addon-tech
基岩皮肤：Q版皮肤 cat-bedrock-skin-cute / 男皮肤 cat-bedrock-skin-male
基岩工具：编辑器 cat-bedrock-tool-editor
通用跨版本：界面 UI cat-cross-ui / 音效音乐 cat-cross-audio / 动捕动画 cat-cross-anim / 地图模型 cat-cross-model-map
其他资源：杂项 cat-other-misc</code></pre>

<h2 id="search">分类定义 search.json</h2>
<pre><code>"categories": [
  { "id": "cat-java-map", "name": "Java 地图", "level": "big", "type": "map" },
  { "id": "cat-java-map-skyblock", "name": "空岛", "level": "small", "parent": "cat-java-map" }
]</code></pre>
<p>同文件里还有别名、同义词、热门词，用于资源广场的增强搜索。</p>
""",
}

PAGES["advanced/submit-site.html"] = {
    "title": "推荐收录在线网站",
    "desc": "怎么把一个好用的 Minecraft 相关网站推荐给工具箱收录：收录标准、推荐方式、收录后在哪看到。",
    "toc": [("what", "在线工具从哪来"), ("standard", "什么样的网站会被收录"), ("how", "怎么推荐"), ("after", "收录之后"), ("remove", "更正与下架")],
    "html": """
<h1>推荐收录在线网站</h1>
<p class="lead">工具箱的「在线工具」是一份人工挑选的网站清单：点开在内置浏览器里打开，不需要安装。清单由维护者统一维护，你只需要把好网站推荐过来。</p>

<h2 id="what">在线工具从哪来</h2>
<ul>
  <li>一部分是<b>内置</b>在应用里的站点，安装后就有。</li>
  <li>另一部分由维护者<b>后续补充</b>，应用联网时会自动拿到最新清单，不用更新安装包。</li>
  <li>目前收录 132 个站点，分成 11 类：皮肤、模型、材质、像素画、音乐、自制工具站、建筑规划、命令数据、服务器、免版权素材、中文社区。</li>
</ul>

<h2 id="standard">什么样的网站会被收录</h2>
<ul>
  <li>和 Minecraft 创作相关：皮肤、模型、材质、地图、建筑、命令、工具、社区等。</li>
  <li>地址是 <code>https://</code>，手机浏览器能正常打开和使用。</li>
  <li>公开可访问，不需要邀请码或付费才能看到主要内容。</li>
  <li>没有恶意脚本、诱导下载、赌博色情等违规内容。</li>
  <li>尽量是原创或获得授权的站点；搬运站、镜像站一般不收。</li>
</ul>
<p>收录不收费，也不代表合作或背书；维护者保留最终取舍权。</p>

<h2 id="how">怎么推荐</h2>
<ol class="steps">
  <li>发邮件到 <a href="mailto:1871915299@qq.com?subject=%E7%BD%91%E7%AB%99%E6%94%B6%E5%BD%95%E6%8E%A8%E8%8D%90">1871915299@qq.com</a>，主题写「网站收录推荐」；或到 <a href="https://github.com/151shi23/AshenFlameFoundry/issues" target="_blank" rel="noopener">主仓库</a> 提 Issue。</li>
  <li>按下面五项写清楚：
    <ul>
      <li><b>网站名称</b>：简短好认，例如「皮肤站」。</li>
      <li><b>网址</b>：完整的 <code>https://</code> 链接。</li>
      <li><b>一句话功能</b>：能干什么，例如「在线画皮肤，导出 PNG」。</li>
      <li><b>建议分类</b>：皮肤 / 模型 / 材质 / 像素 / 音乐 / 工具 / 建筑 / 命令 / 服务器 / 素材 / 社区。</li>
      <li><b>是否需要登录 / 收费</b>：以及手机上的使用体验如何。</li>
    </ul>
  </li>
  <li>维护者试用后会回复是否收录；收录后通常会在下一次清单更新时出现在应用里。</li>
</ol>

<h2 id="after">收录之后</h2>
<ul>
  <li>站点会出现在首页「资源」页签和 <a href="{p}online/index.html">在线工具</a> 文档里，点开走内置浏览器。</li>
  <li>站点改域名、改名、改简介：同样发邮件说明，旧链接失效时请一并告知新地址。</li>
  <li>网站打不开：先换网络或浏览器重试；确认是站点本身问题后发邮件反馈。</li>
</ul>

<h2 id="remove">更正与下架</h2>
<ul>
  <li>如果你是站长，希望更正信息或从清单里移除，发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a> 说明站点名称与要求即可。</li>
  <li>发现违规或失效站点也欢迎反馈，维护者会核实后处理。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 进阶与发布 · 发版

PAGES["advanced/release.html"] = {
    "title": "版本发布流程",
    "desc": "从改版本号、写更新说明、构建签名到发布 Release 的完整步骤与自检清单。",
    "toc": [("bump", "改版本号"), ("notes", "写更新说明"), ("build", "构建与签名"), ("verify", "出包核验"), ("publish", "发布 Release"), ("checklist", "发版自检清单")],
    "html": """
<h1>版本发布流程</h1>
<p class="lead">这一页给维护者看：一个新版本从代码到用户手机上的完整步骤。普通用户不需要读。</p>

<h2 id="bump">第 1 步 · 改版本号</h2>
<ul>
  <li>工程在 <code>neteasemc/</code>，版本号在 <code>local.properties</code> 的 <code>versionName</code> 与 <code>versionCode</code>（例如 <code>5.61</code> / <code>571</code>）。</li>
  <li>每次发布两个都要加一，<code>versionCode</code> 只能升不能降。</li>
  <li>文档站 <code>build.py</code> 里的 <code>VERSION_LABEL</code> 同步改到新版本。</li>
</ul>

<h2 id="notes">第 2 步 · 写更新说明</h2>
<ul>
  <li>更新说明写在 GitHub Release 正文里，同时把同样内容写进仓库根目录的 <code>policy.json</code>，两处保持一致。</li>
  <li><b>首行写法决定更新行为</b>：首行写「更新 全部」表示只提示更新，用户可以关掉继续用旧版；只有确实需要拦截启动时才写强制更新的措辞，并单独说明原因。</li>
  <li>正文用纯文本分段，<b>不要使用反引号、加粗、Markdown 链接</b>等标记——应用内渲染对重复标记处理不好。</li>
  <li>说明里写清楚：新增了什么、修复了什么、有没有需要注意的兼容变化。</li>
</ul>

<h2 id="build">第 3 步 · 构建与签名</h2>
<p>环境：JDK 17、Android SDK（platform 36、build-tools 36.1.0）、Gradle；原生依赖的离线缓存保持不动。</p>
<pre><code># 1) 只打 arm64-v8a 的 release 包（离线）
gradle -Pabi=arm64-v8a :app:assembleRelease --offline

# 2) 4 字节对齐（-P 16 保留 16KB 页对齐）
zipalign -f -P 16 4 app-release-unsigned.apk out.apk

# 3) 用正式签名证书签名
apksigner sign --ks &lt;你的密钥库.jks&gt; --ks-key-alias &lt;别名&gt; \\
  --ks-pass pass:&lt;密钥库密码&gt; --key-pass pass:&lt;密钥密码&gt; \\
  --out AshenFlameFoundry-&lt;版本&gt;.apk out.apk</code></pre>
<div class="callout"><b>签名证书不要换。</b>后续版本沿用同一张证书，用户才能直接覆盖安装；换证书会导致必须卸载重装、数据丢失。</div>
<p>只改 Java / Kotlin 时代码增量编译约半分钟到一分钟；动了 <code>cpp/</code>、<code>jniLibs</code> 或原生缓存才需要重编原生库。不要随手清 <code>build</code> 或 <code>.cxx</code>。</p>

<h2 id="verify">第 4 步 · 出包核验</h2>
<ul>
  <li>包内 dex 数量正确（当前 16 个），<code>lib/arm64-v8a/libmasterdsp.so</code> 存在。</li>
  <li>运行 <code>python neteasemc/tools/verify_apk.py &lt;apk&gt;</code>，全部命中再发布。</li>
  <li>改过 smali 的版本，额外跑 <code>tools/verify_invoke_args.py</code>、<code>verify_smali_registers.py</code>、<code>verify_packed_dex_native.py</code>、<code>verify_invoke_range.py</code>。</li>
  <li>真机覆盖安装一次，确认能启动、能进首页、更新提示正常。</li>
</ul>

<h2 id="publish">第 5 步 · 发布 Release</h2>
<ol class="steps">
  <li>在 GitHub 仓库新建 Release，tag 用版本号（例如 <code>v5.61</code>）。</li>
  <li>正文粘贴更新说明（与 <code>policy.json</code> 一致）。</li>
  <li>上传签名后的 APK，资产名用 <code>AshenFlameFoundry-&lt;版本&gt;.apk</code>。</li>
  <li>先存草稿，核对资产大小与签名后再发布。</li>
  <li>发布后装一遍旧版 → 触发更新提示 → 下载安装，确认更新链路正常。</li>
</ol>

<h2 id="checklist">发版自检清单</h2>
<ul>
  <li>版本号、<code>versionCode</code>、文档站版本标记都改了。</li>
  <li>Release 正文与 <code>policy.json</code> 一致，首行是「更新 全部」（除非确需强更）。</li>
  <li>APK 已 zipalign、已用正式证书签名、核验脚本全过。</li>
  <li>真机覆盖安装成功，首页、任务中心、资源广场、关于页都能正常打开。</li>
  <li>文档站里与新版本相关的页面（版本号、变更说明）已更新。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 进阶与发布 · 二次开发

PAGES["advanced/local-feature.html"] = {
    "title": "新增 / 下架本地功能",
    "desc": "本地功能层用法：一条声明搞定入口、图标、云控开关与本地开关，不用再改四处。",
    "toc": [("why", "为什么要有这一层"), ("files", "涉及的文件"), ("add", "新增一个本地功能"), ("builder", "Builder 字段说明"), ("state", "什么时候显示"), ("remove", "下架一个本地功能"), ("notes", "注意事项")],
    "html": """
<h1>新增 / 下架本地功能</h1>
<p class="lead">本地功能层（<code>com.mineways.localfeat</code>）把「入口、图标、点击跳转、云端开关、本地开关」收进一条声明。新增一个本地功能只需要：写页面 + 加一行声明。</p>

<h2 id="why">为什么要有这一层</h2>
<p>以前新增一个本地工具要同时改四处：<code>MainActivity.LOCAL_TOOLS</code> 加行、<code>rows()</code> 里补门禁判断、<code>HomeIndex.iconFor()</code> 加图标分支、<code>HomeIndex.target()</code> 加跳转分支。漏一处就会出现「列表里有但点不进 / 图标是通用扳手 / 关不掉」。现在这些全部由一条声明推导。</p>

<h2 id="files">涉及的文件</h2>
<table>
<thead><tr><th>文件</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>localfeat/LocalFeature.java</code></td><td>一条功能声明（Builder + 不可变字段）</td></tr>
<tr><td><code>localfeat/LocalFeatures.java</code></td><td>注册表：<code>add / all / find / size / on / setEnabled / invalidate</code></td></tr>
<tr><td><code>AndroidManifest.xml</code></td><td>新 Activity 必须在这里注册</td></tr>
<tr><td><code>res/drawable/ic_*.xml</code></td><td>功能图标（矢量图）</td></tr>
</tbody>
</table>

<h2 id="add">新增一个本地功能</h2>
<ol class="steps">
  <li><strong>写页面</strong>：新建 Activity（例如 <code>StorageCenterActivity</code>），并在 <code>AndroidManifest.xml</code> 里注册。</li>
  <li><strong>准备图标</strong>：在 <code>res/drawable/</code> 放一个矢量图标。</li>
  <li><strong>加一行声明</strong>：在 <code>LocalFeatures</code> 的静态块里 <code>add(...)</code>：
<pre><code>static {
    add(new LocalFeature.Builder("storage", "存储中心",
            "看本机占用：缓存、导出产物各占多少；一键清理缓存，不碰已导出的文件",
            R.drawable.ic_storage, StorageCenterActivity.class)
            .flag("storage_on", true)
            .build());
}</code></pre></li>
  <li><strong>编译验证</strong>：首页列表、图标、点击跳转、关于页快捷入口计数会自动生效。</li>
</ol>

<h2 id="builder">Builder 字段说明</h2>
<div class="table-wrap"><table>
<thead><tr><th>方法 / 参数</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>Builder(key, title, desc, iconRes, target)</code></td><td><code>key</code> 是唯一键（图标、本地开关、云端 page 键共用）；<code>target</code> 是入口 Activity，必须已在 Manifest 注册；只用自定义 Intent 时可传 <code>null</code>。</td></tr>
<tr><td><code>paid()</code></td><td>标成白名单档，只影响标签与默认档位展示。</td></tr>
<tr><td><code>flag(cloudFlag, defaultValue)</code></td><td>绑定云端开关：开关为 0 时入口和页面一起下架；不绑就不受云端控制。</td></tr>
<tr><td><code>disabledByDefault()</code></td><td>出厂默认不上架，适合「先发代码、再开放」的灰度功能。</td></tr>
<tr><td><code>gate(Gate)</code></td><td>追加自定义门禁，和云端开关是「且」的关系。</td></tr>
<tr><td><code>intentFactory(IntentFactory)</code></td><td>需要带 extra 等自定义 Intent 时使用。</td></tr>
</tbody>
</table></div>

<h2 id="state">什么时候显示</h2>
<p>一个本地功能上架需要同时满足：</p>
<ol class="steps">
  <li>出厂开关 <code>enabled</code> 为真（没有调用 <code>disabledByDefault()</code>）；</li>
  <li>本地开关 <code>aff_local_features</code> 里的 <code>on_&lt;key&gt;</code> 为真（默认开）；</li>
  <li>如果绑定了云端开关，该开关为真；</li>
  <li>如果设置了 <code>gate</code>，门禁通过。</li>
</ol>
<p>云端读取异常时按默认值放行，不会因为开关解析失败把功能弄丢。</p>

<h2 id="remove">下架一个本地功能</h2>
<ul>
  <li><b>临时</b>：把绑定的云端开关置 0，或运行时调用 <code>LocalFeatures.setEnabled(context, key, false)</code>。</li>
  <li><b>永久</b>：删掉声明行，实现类可留可删。</li>
</ul>

<h2 id="notes">注意事项</h2>
<ul>
  <li><code>key</code> 不要重复：重复时后声明的会覆盖前面的。</li>
  <li>目前旧的 47 条功能还在 <code>MainActivity.LOCAL_TOOLS</code> 里，由同一套 <code>HomeIndex</code> 合并展示；新功能一律走注册表。</li>
  <li>关于页「快捷入口」只展示注册表里当前可用的条目；首页列表不重复摆统一层入口。</li>
  <li>加了新功能记得在文档站 <code>catalog/</code> 里补一页，并挂到 <code>structure.py</code> 的对应小分类。</li>
</ul>
""",
}

PAGES["advanced/jobcenter-dev.html"] = {
    "title": "接入任务中心",
    "desc": "把耗时操作接进统一后台任务调度中心：提交任务、报进度、响应取消、登记重试工厂。",
    "toc": [("when", "什么时候该用"), ("api", "核心类"), ("submit", "提交一个任务"), ("cancel", "取消与异常"), ("retry", "重试工厂"), ("state", "状态与持久化"), ("notes", "注意事项")],
    "html": """
<h1>接入任务中心</h1>
<p class="lead">导出、转换、渲染、转码这类耗时操作统一交给 <code>com.mineways.jobs.JobCenter</code>：排队、进度、通知、取消、历史一次到位，切到后台也不会丢。</p>

<h2 id="when">什么时候该用</h2>
<ul>
  <li>预计超过 1 秒的工作；</li>
  <li>需要显示进度或阶段文字；</li>
  <li>用户可能中途取消；</li>
  <li>切到后台后仍希望继续跑完并收到通知。</li>
</ul>
<p>只是读个文件、算个几十毫秒的结果，不需要进任务中心。</p>

<h2 id="api">核心类</h2>
<table>
<thead><tr><th>类</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>JobSpec</code></td><td>任务描述：<code>kind</code>（类型）、<code>title</code>（标题）、<code>work</code>（工作体）、<code>detail</code>、<code>foreground</code></td></tr>
<tr><td><code>JobContext</code></td><td>工作句柄：<code>progress</code> / <code>stage</code> / <code>result</code> / <code>isCancelled</code> / <code>throwIfCancelled</code> / <code>id</code></td></tr>
<tr><td><code>JobCenter</code></td><td>调度器：<code>submit / cancel / canRetry / retry / register / list / get / remove / clearFinished / addListener</code></td></tr>
<tr><td><code>Job</code></td><td>任务快照：状态、进度、结果、错误、时间戳</td></tr>
</tbody>
</table>

<h2 id="submit">提交一个任务</h2>
<pre><code>String id = JobCenter.submit(new JobSpec("fmtconv", "格式转换 · " + name, ctx -> {
    ctx.stage("准备中…");
    for (int i = 0; i &lt; total; i++) {
        ctx.throwIfCancelled();              // 协作式取消检查点
        doStep(i);
        ctx.progress((i + 1f) / total, "已处理 " + (i + 1) + "/" + total);
    }
    ctx.result("输出：" + outPath);           // 完成通知里会显示
}).detail("源文件：" + src));</code></pre>
<ul>
  <li><code>submit</code> 立即返回任务 id，不阻塞调用线程；任务进入固定并发的线程池排队。</li>
  <li>返回 <code>null</code> 表示没提交成功（任务中心被关闭、参数不合法或尚未初始化），调用方要兜底提示用户。</li>
  <li><code>progress</code> 的取值 0..1，NaN 或越界会被钳掉；进度更新在监听侧合并，约 100ms 一次。</li>
</ul>

<h2 id="cancel">取消与异常</h2>
<ul>
  <li><b>取消是协作式的</b>：<code>cancel(id)</code> 只打标记并中断线程，工作体必须在检查点调用 <code>throwIfCancelled()</code>（或自行判断 <code>isCancelled()</code>）才会退出。</li>
  <li>工作体抛出 <code>CancellationException</code> 或收到取消后正常返回，任务记为「已取消」。</li>
  <li>工作体抛其他异常 = 失败，异常信息记入任务的错误字段。</li>
</ul>

<h2 id="retry">重试工厂</h2>
<pre><code>JobCenter.register("fmtconv", () -&gt; buildConvertSpec(lastSrc, lastDst));</code></pre>
<ul>
  <li>只有登记了 <code>kind</code> 对应工厂的任务，历史里才会出现「重试」。</li>
  <li>工厂必须能<strong>脱离原页面状态</strong>重建任务；依赖页面输入的任务（例如刚选完文件）不要登记，回原页面重新发起即可。</li>
  <li>进程内未完成的任务不保留闭包，避免泄漏 Activity。</li>
</ul>

<h2 id="state">状态与持久化</h2>
<ul>
  <li>状态：<code>QUEUED</code> → <code>RUNNING</code> → <code>DONE</code> / <code>FAILED</code> / <code>CANCELED</code>；进程被杀时未完成的任务下次启动改判为 <code>INTERRUPTED</code>。</li>
  <li>历史写在应用私有目录 <code>files/jobs/jobs.json</code>（状态变化与进度每秒落盘，先写临时文件再改名）。</li>
  <li>运行中的任务按开关拉起前台服务，通知栏一条合并进度通知；完成 / 失败再发一条结果通知，点通知回到任务中心。</li>
  <li>页面观察用 <code>JobCenter.addListener(listener)</code>，回调统一在主线程；离开页面时 <code>removeListener</code>。</li>
</ul>

<h2 id="notes">注意事项</h2>
<ul>
  <li>工作体里不要持有 Activity / View 引用，用 Application Context。</li>
  <li>Android 13+ 需要通知权限才有进度通知；没有权限任务照常执行。</li>
  <li>验证接入是否正常：到任务中心点「运行自检任务」，走一遍队列、进度条、通知与取消。</li>
  <li>接入后任务会出现在任务中心与消息中心，无需额外写界面。</li>
</ul>
""",
}

PAGES["advanced/kits.html"] = {
    "title": "统一层 Kit",
    "desc": "FeedbackKit（提示与对话框）、ShareKit（复制与分享）、StorageCenter（占用统计与清缓存）的接口与约定。",
    "toc": [("feedback", "FeedbackKit"), ("share", "ShareKit"), ("storage", "StorageCenter"), ("rules", "统一约定")],
    "html": """
<h1>统一层 Kit</h1>
<p class="lead">三套已经收口的基础能力。新代码直接用它们，不要另写一套 Toast、剪贴板或清理逻辑。</p>

<h2 id="feedback">FeedbackKit · 提示与对话框</h2>
<p>位置：<code>com.mineways.kit.FeedbackKit</code>。所有方法内部 try/catch 自包裹，提示本身不会成为第二个崩溃源；弹窗统一走主题样式，自动适配深浅色。</p>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>toast(ctx, msg)</code> / <code>toast(ctx, resId)</code></td><td>唯一轻提示：主线程派发；同一句文案 1.2 秒内去重；超过 28 字自动用长时长。</td></tr>
<tr><td><code>confirm(act, title, message, confirmLabel, onOk)</code></td><td>确认对话：危险操作统一「取消」在左，主按钮按强调色；点确认后在主线程执行 <code>onOk</code>。</td></tr>
<tr><td><code>alert(act, title, message)</code></td><td>告知对话。</td></tr>
<tr><td><code>choose(act, title, items, pick)</code></td><td>单选列表对话。</td></tr>
<tr><td><code>copy(act, label, text)</code></td><td>转发到 <code>ShareKit</code>，复制并统一提示。</td></tr>
<tr><td><code>shareText(act, subject, text)</code></td><td>转发到 <code>ShareKit</code> 分享文本。</td></tr>
</tbody>
</table></div>

<h2 id="share">ShareKit · 复制与分享</h2>
<p>位置：<code>com.mineways.kit.ShareKit</code>。所有对外方法都不抛异常：失败统一走 <code>FeedbackKit.toast</code> 并记日志。</p>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>writeClipboard(ctx, label, text)</code></td><td>唯一剪贴板实现：写入后回读校验，国产 ROM 后台丢弃时返回 false。需要在窗口有焦点时调用。</td></tr>
<tr><td><code>copy(act, label, text)</code></td><td>复制 + 统一提示，页面里一行搞定。</td></tr>
<tr><td><code>shareText(act, chooserTitle, subject, text)</code></td><td>纯文本分享。</td></tr>
<tr><td><code>shareFile(act, chooserTitle, file)</code> / <code>shareFiles(...)</code></td><td>文件走 <code>FileProvider</code>（authority 固定为 <code>包名.fileprovider</code>），按扩展名自动取 MIME；不在 <code>file_paths.xml</code> 允许目录内的文件会先转存到外部缓存 <code>share/</code> 再分享。</td></tr>
<tr><td><code>openWith(act, file)</code></td><td>用别的应用打开文件。</td></tr>
<tr><td><code>mimeOf(file)</code></td><td>按扩展名取 MIME 类型。</td></tr>
</tbody>
</table></div>
<p>新增可分享目录时，在 <code>res/xml/file_paths.xml</code> 里补对应路径；目前包含外部根、缓存根、外部缓存根。</p>

<h2 id="storage">StorageCenter · 占用统计与清缓存</h2>
<p>位置：<code>com.mineways.storage.StorageCenter</code>；界面是「关于 → 快捷入口 → 存储中心」。</p>
<div class="table-wrap"><table>
<thead><tr><th>成员</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>scan(Context)</code></td><td>后台扫描缓存与产物目录，返回 <code>Report</code>（缓存 / 产物分项、文件数、大小、可用空间）。</td></tr>
<tr><td><code>clearCache(Context)</code></td><td>只清理缓存目录，返回释放的字节数；导出产物与下载目录不动。</td></tr>
<tr><td><code>format(long bytes)</code></td><td>把字节数格式化成可读大小。</td></tr>
</tbody>
</table></div>

<h2 id="rules">统一约定</h2>
<ul>
  <li>新页面不直接调用 <code>Toast.makeText</code>、<code>AlertDialog.Builder</code>、<code>ClipboardManager</code>；统一走 <code>FeedbackKit</code> / <code>ShareKit</code>。</li>
  <li>对话框颜色与按钮样式跟随主题，不要写死颜色值。</li>
  <li>需要「清空间」的新功能，把目录登记进存储中心的统计规则，而不是另做清理按钮。</li>
  <li>反馈与分享的文案保持一致：复制成功、分享失败等提示由 Kit 统一给出。</li>
</ul>
""",
}

PAGES["advanced/ui-theme.html"] = {
    "title": "界面与主题令牌",
    "desc": "Compose 用 MwTokens，View 用 MwViews；深浅色、强调色与圆角如何统一，以及压在强调色上的文字怎么取色。",
    "toc": [("tokens", "MwTokens（Compose）"), ("views", "MwViews（View）"), ("contrast", "压在强调色上的文字"), ("rules", "界面约定")],
    "html": """
<h1>界面与主题令牌</h1>
<p class="lead">应用的界面颜色、圆角、间距统一由 <code>com.mineways.ui</code> 提供：Compose 用 <code>MwTokens</code>，传统 View 用 <code>MwViews</code>。新页面不要再另造一套配色和圆角。</p>

<h2 id="tokens">MwTokens（Compose）</h2>
<div class="table-wrap"><table>
<thead><tr><th>令牌</th><th>用途</th></tr></thead>
<tbody>
<tr><td><code>bg</code> / <code>bgTop</code></td><td>页面背景（深色为纯黑系，浅色为浅灰蓝系）</td></tr>
<tr><td><code>surfaceHigh</code> / <code>surfaceTop</code></td><td>卡片、面板底色</td></tr>
<tr><td><code>ink</code></td><td>主文字色（深浅色自动切换）</td></tr>
<tr><td><code>onAccent</code></td><td>压在强调色实底上的文字色，由 <code>onColorFor(accent)</code> 计算</td></tr>
<tr><td><code>textInverse</code></td><td>与主文字相反的对比色</td></tr>
<tr><td><code>cardRadius</code> / <code>cardBorder</code></td><td>卡片圆角与描边（可被主题配置覆盖）</td></tr>
<tr><td><code>themeStamp</code></td><td>主题版本号；主题变化时递增，用作 remember 的 key</td></tr>
</tbody>
</table></div>
<p>在 Composable 里通过 <code>MwTokens</code> 读取；如果某个 <code>remember</code> 缓存了与主题相关的值，记得把 <code>MwTokens.themeStamp</code>（或皮肤版本）作为 key，否则切换主题后不会刷新。</p>

<h2 id="views">MwViews（View）</h2>
<ul>
  <li>颜色：<code>MwViews.bg(c)</code>、<code>surface(c)</code>、<code>surfaceHigh(c)</code>、<code>text(c)</code>、<code>text2(c)</code>、<code>text3(c)</code>、<code>hairline(c)</code>、<code>accent(c)</code>、<code>onAccent()</code>、<code>ok(c)</code>、<code>info(c)</code>、<code>warn(c)</code>、<code>danger(c)</code>。</li>
  <li>样式：<code>MwViews.Style</code> 与 <code>MwViews.style(ctx)</code> 提供统一的文字与控件样式；<code>restyle(activity)</code> 可刷新整页主题。</li>
  <li>自定义绘制文字时，用 <code>MwViews.onAccent()</code> 或在绘制函数里按对比度判断（低于 3.0 时换色）。</li>
</ul>

<h2 id="contrast">压在强调色上的文字</h2>
<p>强调色可能被主题设置改成任意颜色，<b>不能写死白色或黑色</b>：</p>
<ul>
  <li>Compose：用 <code>MwTokens.onColorFor(accentColor)</code> 取前景色。</li>
  <li>View：用 <code>MwViews.onAccent()</code>（无参或带 Context 版本）。</li>
  <li>自绘：计算对比度，低于 3.0 就换深/浅色。</li>
</ul>

<h2 id="rules">界面约定</h2>
<ul>
  <li>配色克制：一个页面最多一个强调色，不另造色板；深浅色都要检查对比度。</li>
  <li>图标用矢量 SVG / VectorDrawable，<b>不使用 emoji</b>。</li>
  <li>按钮文字、卡片标题、说明文字层级清楚；禁用态要能一眼看出。</li>
  <li>主题变化后所有页面（包括本地功能页）都要跟着变；不要缓存写死的颜色值。</li>
  <li>弹窗与提示统一走 <code>FeedbackKit</code>，见 <a href="{p}advanced/kits.html">统一层 Kit</a>。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 插件开发（预留分类）

PLUGIN_NOTICE = ('<div class="callout reserved-note"><b>预留分类：</b>插件机制尚未在正式版开放，'
                 '本页是规划与草案，字段和接口都可能调整，最终以正式发布说明为准。'
                 '有想法或想参与内测，发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>（主题写「插件机制」）。</div>')

PAGES["plugin/overview.html"] = {
    "title": "插件机制概览",
    "desc": "插件开发分类的入口页：插件想解决什么、可能的形态、已经确定的安全边界与推进节奏。",
    "toc": [("why", "为什么做插件"), ("kinds", "插件可能长什么样"), ("boundary", "已经确定的安全边界"), ("roadmap", "推进节奏"), ("join", "想参与怎么做")],
    "html": """
<h1>插件机制概览</h1>
""" + PLUGIN_NOTICE + """
<p class="lead">这个分类是为后续的插件机制预留的。先在这里把方向、边界和约定写清楚，正式开放后再补全细节。</p>

<h2 id="why">为什么做插件</h2>
<p>工具箱现在新增一个本地功能要发一次版本；在线站点和部分能力可以后续补充，但仍有边界。插件机制想解决的是：让第三方作者在不改应用代码、不重新发版的前提下，给工具箱补充功能或内容。</p>

<h2 id="kinds">插件可能长什么样</h2>
<table>
<thead><tr><th>形态</th><th>能做什么</th><th>例子</th></tr></thead>
<tbody>
<tr><td>本地功能页</td><td>用受限的网页资源实现一个工具页，挂到首页工具列表</td><td>一个自定义的材质 / 皮肤小工具</td></tr>
<tr><td>站点合集</td><td>提供一组在线站点，出现在「在线工具」里</td><td>某个主题的创作站合集</td></tr>
<tr><td>主题与资源包</td><td>替换界面配色、图标，或提供素材包</td><td>一套浅色主题、一套图标</td></tr>
<tr><td>内容包</td><td>文档、教程、词库等纯数据内容</td><td>某类教程合集、命令词库</td></tr>
</tbody>
</table>

<h2 id="boundary">已经确定的安全边界</h2>
<ul>
  <li><b>不下发原生代码</b>：插件只包含声明、数据和受限网页资源，不能注入 so / dex，也不能修改应用本身。</li>
  <li><b>权限透明</b>：安装前展示插件需要的能力（存储读取、网络、剪贴板等），按需授权，不授权也能用不依赖它的部分。</li>
  <li><b>可随时停用和卸载</b>：停用后不留后台进程、不占入口；卸载清理插件自己的数据，不影响主应用。</li>
  <li><b>不碰其他应用的数据</b>：插件只能访问宿主开放给它的目录与接口。</li>
  <li><b>不绕过签名与更新</b>：插件不能改应用签名、更新链路或收费 / 权限判定。</li>
</ul>

<h2 id="roadmap">推进节奏</h2>
<ol class="steps">
  <li><b>草案阶段（当前）</b>：确定形态、清单格式、权限模型与审核规则，就是你现在看到的这些页面。</li>
  <li><b>开发者预览</b>：提供最小可用的加载器与示例插件，邀请少量作者试做，收集问题。</li>
  <li><b>正式开放</b>：补齐发布渠道、审核流程与文档，开放给所有作者。</li>
</ol>

<h2 id="join">想参与怎么做</h2>
<ul>
  <li>有想做的插件类型、需要的接口，或者愿意参与内测：发邮件到 <a href="mailto:1871915299@qq.com?subject=%E6%8F%92%E4%BB%B6%E6%9C%BA%E5%88%B6">1871915299@qq.com</a>，主题写「插件机制」，说清楚你想做什么、需要哪些能力。</li>
  <li>继续读：<a href="{p}plugin/manifest.html">插件清单规范（草案）</a>、<a href="{p}plugin/lifecycle.html">生命周期与权限</a>、<a href="{p}plugin/api.html">插件 API 参考（草案）</a>。</li>
</ul>
""",
}

PAGES["plugin/manifest.html"] = {
    "title": "插件清单规范（草案）",
    "desc": "预留分类：插件清单 manifest 的草案字段说明与示例，最终以正式版为准。",
    "toc": [("what", "清单是什么"), ("fields", "字段草案"), ("example", "示例"), ("rules", "校验规则草案")],
    "html": """
<h1>插件清单规范（草案）</h1>
""" + PLUGIN_NOTICE + """
<h2 id="what">清单是什么</h2>
<p>每个插件根目录放一个 <code>manifest.json</code>，声明插件是谁、要什么权限、往工具箱里加什么。宿主先读清单做校验，通过后才显示和加载。</p>

<h2 id="fields">字段草案</h2>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>必填</th><th>说明（草案）</th></tr></thead>
<tbody>
<tr><td><code>id</code></td><td>是</td><td>全局唯一，反向域名风格，例如 <code>com.example.skinhelper</code></td></tr>
<tr><td><code>name</code></td><td>是</td><td>显示名，简短好认</td></tr>
<tr><td><code>version</code></td><td>是</td><td>语义化版本，例如 <code>1.0.0</code>；更新必须递增</td></tr>
<tr><td><code>apiVersion</code></td><td>是</td><td>插件使用的接口版本，宿主按它决定兼容性</td></tr>
<tr><td><code>minAppVersion</code></td><td>否</td><td>要求的最低应用版本（versionCode）</td></tr>
<tr><td><code>entry</code></td><td>是</td><td>入口文件（相对于插件根目录）</td></tr>
<tr><td><code>icon</code></td><td>否</td><td>图标路径，矢量或 PNG</td></tr>
<tr><td><code>description</code></td><td>是</td><td>一句话说明插件做什么</td></tr>
<tr><td><code>author</code></td><td>是</td><td>作者名与联系方式（可选主页）</td></tr>
<tr><td><code>permissions</code></td><td>否</td><td>需要的能力列表，安装前展示给用户</td></tr>
<tr><td><code>contributes</code></td><td>否</td><td>贡献的内容：功能页、站点、主题、内容包等</td></tr>
</tbody>
</table></div>

<h2 id="example">示例</h2>
<pre><code>{
  "id": "com.example.skinhelper",
  "name": "皮肤助手",
  "version": "1.0.0",
  "apiVersion": "1",
  "entry": "index.html",
  "icon": "icon.png",
  "description": "在手机上快速调整皮肤配色并导出 PNG",
  "author": { "name": "示例作者", "homepage": "https://example.com" },
  "permissions": ["storage.read", "share"],
  "contributes": {
    "tools": [
      { "key": "skinhelper", "title": "皮肤助手", "desc": "快速调整皮肤配色并导出" }
    ]
  }
}</code></pre>
<p>以上字段只是草案示例，正式版可能增删或改名。</p>

<h2 id="rules">校验规则草案</h2>
<ul>
  <li><code>id</code> 不能与已有插件或内置功能重名；<code>version</code> 只能升不能降。</li>
  <li>清单里声明的文件必须真实存在，路径不能跳出插件目录。</li>
  <li>未在 <code>permissions</code> 里声明能力，运行时调用会被拒绝。</li>
  <li>清单解析失败或校验不通过，插件不显示并给出原因。</li>
</ul>
""",
}

PAGES["plugin/lifecycle.html"] = {
    "title": "生命周期与权限",
    "desc": "预留分类：插件从安装到卸载的生命周期，以及权限模型的草案。",
    "toc": [("life", "生命周期"), ("perm", "权限模型"), ("isolate", "隔离与失败处理")],
    "html": """
<h1>生命周期与权限</h1>
""" + PLUGIN_NOTICE + """
<h2 id="life">生命周期</h2>
<ol class="steps">
  <li><b>安装</b>：用户选择插件包后，宿主读取清单、校验结构、展示作者、说明与所需权限。</li>
  <li><b>授权</b>：用户确认权限后插件进入「已安装」状态；被拒绝的权限对应功能不可用，但插件仍可安装。</li>
  <li><b>启用</b>：插件入口出现在对应位置；首次启用时初始化插件自己的数据目录。</li>
  <li><b>运行</b>：只在用户打开插件页面时运行；离开页面即暂停，不常驻后台。</li>
  <li><b>停用</b>：入口隐藏，数据保留，可随时重新启用。</li>
  <li><b>更新</b>：新版本清单通过校验后替换文件；不兼容时保留旧版并提示原因。</li>
  <li><b>卸载</b>：删除插件文件与插件自己的数据；主应用与其他插件不受影响。</li>
</ol>

<h2 id="perm">权限模型（草案）</h2>
<div class="table-wrap"><table>
<thead><tr><th>权限</th><th>能做什么</th><th>备注</th></tr></thead>
<tbody>
<tr><td><code>storage.read</code></td><td>通过系统选择器读取用户选中的文件</td><td>不能直接遍历手机存储</td></tr>
<tr><td><code>storage.write</code></td><td>把产物保存到插件自己的导出目录</td><td>写入公共目录需用户确认</td></tr>
<tr><td><code>network</code></td><td>请求清单里声明的域名</td><td>未声明的域名被拦截</td></tr>
<tr><td><code>share</code></td><td>调用宿主的复制 / 分享能力</td><td>经 ShareKit 统一出口</td></tr>
<tr><td><code>clipboard</code></td><td>读取或写入剪贴板</td><td>读取需要用户触发</td></tr>
<tr><td><code>notify</code></td><td>发送通知</td><td>受系统通知权限约束</td></tr>
</tbody>
</table></div>

<h2 id="isolate">隔离与失败处理</h2>
<ul>
  <li>插件运行在独立沙箱里，崩溃或超时只影响自己，不拖垮主应用。</li>
  <li>插件数据存在独立目录，卸载即清理。</li>
  <li>网络请求只放行清单声明的域名，重定向到未声明域名同样拦截。</li>
  <li>插件加载失败时回退到不加载状态，并在插件管理页给出原因与重试入口。</li>
</ul>
""",
}

PAGES["plugin/api.html"] = {
    "title": "插件 API 参考（草案）",
    "desc": "预留分类：插件可用的宿主能力草案——页面注册、存储、网络、分享、任务与事件。",
    "toc": [("modules", "能力一览"), ("storage", "存储"), ("net", "网络"), ("host", "宿主能力"), ("events", "事件")],
    "html": """
<h1>插件 API 参考（草案）</h1>
""" + PLUGIN_NOTICE + """
<h2 id="modules">能力一览（草案）</h2>
<div class="table-wrap"><table>
<thead><tr><th>模块</th><th>用途</th><th>对应权限</th></tr></thead>
<tbody>
<tr><td><code>storage</code></td><td>读写插件私有目录、打开系统文件选择器</td><td><code>storage.read</code> / <code>storage.write</code></td></tr>
<tr><td><code>net</code></td><td>请求声明过的域名</td><td><code>network</code></td></tr>
<tr><td><code>host</code></td><td>调用宿主的提示、复制、分享、打开外部链接</td><td><code>share</code> / <code>clipboard</code></td></tr>
<tr><td><code>jobs</code></td><td>把耗时工作交给任务中心排队（可选）</td><td>—</td></tr>
<tr><td><code>ui</code></td><td>声明式界面组件（与宿主风格一致）</td><td>—</td></tr>
</tbody>
</table></div>

<h2 id="storage">存储</h2>
<pre><code>// 草案示意，接口名可能变化
const v = await plugin.storage.get("lastColor");
await plugin.storage.set("lastColor", "#1f6feb");</code></pre>
<p>插件只能读写自己的私有键值空间与目录，不能访问主应用数据或其他插件的数据。</p>

<h2 id="net">网络</h2>
<ul>
  <li>只能请求清单 <code>permissions</code> 或配置里声明的域名，且必须是 HTTPS。</li>
  <li>请求失败、超时、被拦截都会返回明确错误码，由插件自行提示用户。</li>
</ul>

<h2 id="host">宿主能力</h2>
<ul>
  <li>提示、确认框、复制、分享统一走宿主（对应 <code>FeedbackKit</code> / <code>ShareKit</code>），保证风格与主题一致。</li>
  <li>打开外部链接必须由用户点击触发，不能自动跳转。</li>
  <li>任务中心接入：耗时操作可提交为后台任务，获得进度、取消与通知（接入方式与 <a href="{p}advanced/jobcenter-dev.html">接入任务中心</a> 的语义一致）。</li>
</ul>

<h2 id="events">事件</h2>
<div class="table-wrap"><table>
<thead><tr><th>事件</th><th>时机</th></tr></thead>
<tbody>
<tr><td><code>onInstall</code></td><td>首次安装并授权后</td></tr>
<tr><td><code>onEnable</code> / <code>onDisable</code></td><td>启用 / 停用时</td></tr>
<tr><td><code>onThemeChange</code></td><td>应用深浅色或主题变化时</td></tr>
<tr><td><code>onUninstall</code></td><td>卸载前，用于清理</td></tr>
</tbody>
</table></div>
""",
}

PAGES["plugin/publish.html"] = {
    "title": "打包与发布",
    "desc": "预留分类：插件打包结构、版本规则、提交流程的草案。",
    "toc": [("pack", "插件包结构"), ("version", "版本规则"), ("submit", "提交流程"), ("update", "更新与下架")],
    "html": """
<h1>打包与发布</h1>
""" + PLUGIN_NOTICE + """
<h2 id="pack">插件包结构（草案）</h2>
<pre><code>com.example.skinhelper/
├─ manifest.json      清单（必须有）
├─ index.html         入口页面
├─ icon.png           图标
├─ assets/            样式、脚本、图片等静态资源
└─ README.md          说明（可选）</code></pre>
<ul>
  <li>打包成 <code>.zip</code>，顶层就是插件目录，不要多套一层。</li>
  <li>不能包含可执行文件、原生库或指向插件目录之外的路径。</li>
  <li>包内所有文件的总大小会有上限（正式版公布）。</li>
</ul>

<h2 id="version">版本规则</h2>
<ul>
  <li><code>version</code> 用「主.次.修订」三段式，更新必须递增。</li>
  <li><code>apiVersion</code> 表示使用的接口版本；接口不兼容升级时，旧插件仍按旧接口运行或提示更新。</li>
</ul>

<h2 id="submit">提交流程（草案）</h2>
<ol class="steps">
  <li>自检：清单字段齐全、权限声明与实际使用一致、页面在手机宽度下可用、没有写死颜色。</li>
  <li>发送插件包与说明到 <a href="mailto:1871915299@qq.com?subject=%E6%8F%92%E4%BB%B6%E6%8F%90%E4%BA%A4">1871915299@qq.com</a>（主题写「插件提交」），附：插件名、作者、功能说明、所需权限、测试过的应用版本。</li>
  <li>维护者按 <a href="{p}plugin/review.html">审核规范</a> 检查安全、隐私、内容与版权。</li>
  <li>通过后进入插件清单，用户可在应用内插件页安装。</li>
</ol>

<h2 id="update">更新与下架</h2>
<ul>
  <li>更新同样走提交与审核；用户端会提示有新版本，不强制升级。</li>
  <li>作者可随时申请下架自己的插件；发现违规的插件维护者会先下架再通知作者。</li>
</ul>
""",
}

PAGES["plugin/review.html"] = {
    "title": "审核规范",
    "desc": "预留分类：插件上架前的审核清单、禁止行为与下架申诉。",
    "toc": [("check", "审核清单"), ("forbid", "禁止行为"), ("privacy", "隐私与数据"), ("takedown", "下架与申诉")],
    "html": """
<h1>审核规范</h1>
""" + PLUGIN_NOTICE + """
<h2 id="check">审核清单</h2>
<ul>
  <li><b>安全</b>：不含恶意代码、原生库或越权访问；权限声明与功能相符。</li>
  <li><b>隐私</b>：不收集与功能无关的个人信息；需要联网时说明用途与域名。</li>
  <li><b>内容</b>：说明与功能一致，没有误导性标题、诱导分享或广告跳转。</li>
  <li><b>版权</b>：素材、代码、字体有明确来源与授权；不搬运他人作品。</li>
  <li><b>质量</b>：在常见手机宽度下可用；深浅色主题都能看清；不卡死、不闪退。</li>
  <li><b>风格</b>：界面遵循宿主配色与圆角约定，不使用 emoji 作为图标。</li>
</ul>

<h2 id="forbid">禁止行为</h2>
<ul>
  <li>绕过宿主权限、签名、更新或收费 / 开放范围判定。</li>
  <li>读取其他应用数据、插件私有目录之外的文件。</li>
  <li>后台常驻、自启动、偷跑流量或静默下载安装其他应用。</li>
  <li>伪装成官方功能或官方公告。</li>
  <li>包含赌博、色情、暴力或其他违法违规内容。</li>
</ul>

<h2 id="privacy">隐私与数据</h2>
<ul>
  <li>插件产生的数据只保存在插件自己的目录，卸载时清理。</li>
  <li>需要上传数据的功能必须事先说明上传内容、目的与保存期限，并默认关闭。</li>
  <li>不得在用户不知情时收集设备标识、位置、通讯录等。</li>
</ul>

<h2 id="takedown">下架与申诉</h2>
<ul>
  <li>违反以上规则的插件会被下架，已安装用户收到停用提示。</li>
  <li>作者可在收到通知后发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a> 申诉或提交整改版本。</li>
  <li>用户发现插件问题也可通过同一邮箱反馈。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 参与贡献 · 联系

PAGES["contribute/contact.html"] = {
    "title": "联系与反馈",
    "desc": "联系开发者与反馈问题的方式：邮箱、GitHub 仓库、反馈模板与响应说明。",
    "toc": [("email", "邮箱"), ("github", "GitHub"), ("template", "反馈模板"), ("tips", "写反馈的小技巧"), ("note", "响应说明")],
    "html": """
<h1>联系与反馈</h1>
<p class="lead">应用问题、文档纠错、网站推荐、资源投稿、插件合作，都可以通过下面的方式联系。</p>

<h2 id="email">邮箱</h2>
<div class="contact-card">
  <span class="contact-label">开发者邮箱</span>
  <a class="contact-mail" href="mailto:1871915299@qq.com">1871915299@qq.com</a>
  <p>建议在主题里写清类型：应用反馈 / 文档纠错 / 网站收录 / 资源投稿 / 插件机制。</p>
</div>

<h2 id="github">GitHub</h2>
<table>
<thead><tr><th>仓库</th><th>用途</th></tr></thead>
<tbody>
<tr><td><a href="https://github.com/151shi23/AshenFlameFoundry" target="_blank" rel="noopener">151shi23/AshenFlameFoundry</a></td><td>应用本体：功能问题、Bug、功能建议</td></tr>
<tr><td><a href="https://github.com/151shi23/AshenFlameFoundry-Docs" target="_blank" rel="noopener">151shi23/AshenFlameFoundry-Docs</a></td><td>本文档站：错字、过时内容、缺页</td></tr>
<tr><td><a href="https://github.com/151shi23/MinewaysMobile-Resources" target="_blank" rel="noopener">151shi23/MinewaysMobile-Resources</a></td><td>资源广场：资源投稿与数据问题</td></tr>
</tbody>
</table>

<h2 id="template">反馈模板</h2>
<p>发邮件或提 Issue 时，按这四项写最省时间：</p>
<ol class="steps">
  <li><strong>做了什么</strong>：在哪个页面、点了哪个按钮、之前选了什么文件。</li>
  <li><strong>看到了什么</strong>：页面提示原文、报错文字，或者截图 / 录屏。</li>
  <li><strong>设备信息</strong>：手机型号、系统版本、应用版本号（关于页顶部能看到）。</li>
  <li><strong>日志</strong>：「关于 → 诊断与日志」复制的全量日志；导出 / 转换失败可以直接分享失败报告。</li>
</ol>

<h2 id="tips">写反馈的小技巧</h2>
<ul>
  <li>先说结论：哪个功能、什么问题，一句话概括。</li>
  <li>能复现的步骤尽量写全，包括选的是哪个文件、点了哪些选项。</li>
  <li>一个反馈只说一件事，方便逐条处理。</li>
  <li>报错提示能复制就复制原文，不要凭印象转述。</li>
</ul>

<h2 id="note">响应说明</h2>
<ul>
  <li>本项目是个人开发维护，回复可能不是即时的；能复现、带日志的反馈会优先处理。</li>
  <li>功能建议不一定会全部实现，但都会看；被采纳的会在更新说明里致谢。</li>
  <li>涉及资源版权、隐私或违规内容的反馈会优先核实。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 新手上路 · 实用教程

PAGES["start/t-slow-download.html"] = {
    "title": "下载慢 / 下载失败怎么办",
    "desc": "安装包、更新、资源广场、开源商店与站内下载太慢或失败时的排查顺序与提速办法。",
    "plain": "下载慢不是手机坏了，多半是网络到 GitHub（放安装包的地方）那条路太挤。这一页按「先换网络、再换线路、最后换工具」的顺序试，一般前两步就能解决。",
    "toc": [("which", "先分清是哪种下载"), ("common", "通用五招"), ("apk", "安装包与更新下载慢"), ("plaza", "资源广场下载慢 / 被限次"), ("big", "Blender 环境等大文件"), ("site", "在线工具站内下载"), ("still", "还是不行")],
    "html": """
<h1>下载慢 / 下载失败怎么办</h1>
<p class="lead">先别急着删应用重装。不同地方的下载走的是不同通道，原因和办法也不一样——先对号入座，再按顺序试。</p>

<h2 id="which">先分清是哪种下载</h2>
<div class="table-wrap"><table>
<thead><tr><th>你正在下载什么</th><th>从哪下</th><th>常见卡点</th></tr></thead>
<tbody>
<tr><td>安装包 / 应用更新</td><td>GitHub Release 的下载链接（浏览器或系统下载器）</td><td>GitHub 直连不稳定，速度忽快忽慢或直接失败</td></tr>
<tr><td>资源广场的资源</td><td>应用内下载，自动在直连与镜像之间择优</td><td>被下载次数限制拦住；网络差时单源慢</td></tr>
<tr><td>开源商店的 APK</td><td>应用内从 GitHub 下载</td><td>GitHub 不稳定、匿名接口限流</td></tr>
<tr><td>Blender 环境、素材包等大文件</td><td>应用内下载器（多镜像 + 分段 + 断点续传）</td><td>中途断网；空间不足</td></tr>
<tr><td>在线工具里的文件</td><td>第三方站点自己的下载</td><td>站点本身慢或限制，和工具箱无关</td></tr>
</tbody>
</table></div>

<h2 id="common">通用五招（先做这五个）</h2>
<ol class="steps">
  <li><strong>换网络对比</strong>：Wi-Fi 和手机流量互换试一次；Wi-Fi 尽量连 5G 频段（名字通常带 5G），离路由近一点。</li>
  <li><strong>重置网络</strong>：开飞行模式 10 秒再关掉，让手机重新拿一次 DNS 和线路。</li>
  <li><strong>留够空间</strong>：安装包约 200 MB，下载过程还要临时空间；剩余空间不足会下到一半失败。</li>
  <li><strong>别让系统掐后台</strong>：下载时保持应用在前台，关掉省电模式；把应用加入电池「不受限制」白名单。</li>
  <li><strong>断点续传别重来</strong>：应用内大文件下载中断后，重新点一次会从断点接着下，不要卸载重装。</li>
</ol>

<h2 id="apk">安装包与更新下载慢</h2>
<ol class="steps">
  <li>更新提示里的下载按钮打开的是 GitHub 的下载页或直链。如果页面打不开，先看 <a href="{p}start/t-github-access.html">GitHub 访问不了怎么办</a>。</li>
  <li>用手机自带浏览器或支持断点续传的下载器下载，比在应用内点开更稳；下载完再点安装。</li>
  <li>直链太慢时，可以在链接前面加镜像前缀再访问：
    <ul>
      <li><code>https://gh-proxy.com/</code> + 原始链接</li>
      <li><code>https://ghfast.top/</code> + 原始链接</li>
    </ul>
    例如原链接是 <code>https://github.com/…/AshenFlameFoundry-5.61.apk</code>，就改成 <code>https://gh-proxy.com/https://github.com/…/AshenFlameFoundry-5.61.apk</code>。</li>
  <li>镜像偶尔也会抽风：换一个前缀、换网络、过几分钟重试，通常就能下完。</li>
  <li>下载完先看文件大小是否正常（200 MB 左右）；明显偏小就是没下完，删掉重下。</li>
</ol>

<h2 id="plaza">资源广场下载慢 / 被限次</h2>
<ul>
  <li><b>提示「下载次数已达上限（每 N 分钟 N 次）」</b>：这是防止刷流量的限制，同一台设备和同一网络各算一份。等提示里的时间过去再下；不要反复狂点。</li>
  <li><b>提示「预览次数已达上限」</b>：预览和正式下载分开计数，同理等窗口过去即可。</li>
  <li><b>下载很慢或卡住</b>：应用会自动在直连和镜像之间探测、失败自动换源。点重试一次，或换 Wi-Fi / 流量。</li>
  <li><b>下载失败</b>：先看空间够不够；再看资源详情里的文件大小，下完的文件大小对不上就是没下完。</li>
</ul>

<h2 id="big">Blender 环境等大文件</h2>
<ul>
  <li>应用内的下载器会同时探测多个镜像、按最快的分段并行下载，并校验文件哈希；中途断网后重试会从断点继续。</li>
  <li>下载期间尽量别切走太久，避免系统限制后台网络。</li>
  <li>提示「安装失败（镜像不通？）」时：换网络重试，或在页面里的「镜像设置」换一组镜像地址。</li>
</ul>

<h2 id="site">在线工具站内下载</h2>
<ul>
  <li>在线工具里的下载由那个网站自己提供，慢或失败先换网络重试，或换一个同类站点。</li>
  <li>站点需要登录 / 验证码时按站点提示操作；下载完成后回到对应本地功能继续处理。</li>
</ul>

<h2 id="still">还是不行</h2>
<ul>
  <li>测一下别的应用下载是否也慢：如果都慢，是当前网络的问题，换网络或等一会儿。</li>
  <li>确认没开省电模式、流量节省或第三方限速软件。</li>
  <li>把「下载的是什么、在哪一步失败、提示原文、网络环境」发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ul>
""",
}

PAGES["start/t-github-access.html"] = {
    "title": "GitHub 访问不了怎么办",
    "desc": "手机打不开 GitHub、下载不了 Release、资源广场或开源商店加载失败时，应用里哪些功能有兜底、哪些可以自己解决。",
    "plain": "GitHub 是存放安装包和源码的国外网站，国内手机网络有时候打不开或很慢。打不开时不用折腾，先按这一页试镜像或换网络。",
    "toc": [("why", "为什么会这样"), ("affect", "会影响哪些功能"), ("browser", "浏览器打不开的解决办法"), ("download", "下载 GitHub 文件的办法"), ("dont", "不建议的做法"), ("still", "还是不行")],
    "html": """
<h1>GitHub 访问不了怎么办</h1>
<p class="lead">工具箱的安装包、更新说明、资源广场目录和开源商店都放在 GitHub 上。国内网络访问 GitHub 经常不稳定，打不开、很慢、下到一半断了都算正常现象。先看这一页，大多数情况不用折腾。</p>

<h2 id="why">为什么会这样</h2>
<ul>
  <li>GitHub 的网页、接口、文件直链（raw）和 Release 附件在国内网络下经常超时或被重置。</li>
  <li>同一时间不同运营商、不同地区表现差别很大；今天不通明天可能就好了。</li>
  <li>这不是应用坏了，也不是你手机的问题。</li>
</ul>

<h2 id="affect">会影响哪些功能（以及应用的兜底）</h2>
<div class="table-wrap"><table>
<thead><tr><th>场景</th><th>打不开时会怎样</th><th>你该怎么做</th></tr></thead>
<tbody>
<tr><td>启动时检查更新</td><td>自动依次尝试 GitHub 接口、仓库里的 <code>policy.json</code> 与镜像；都失败就按放行处理，照常使用</td><td>不用管，正常进入即可</td></tr>
<tr><td>公告 / 更新说明</td><td>按顺序尝试多个来源（含镜像），失败就用上次缓存</td><td>联网后过一会儿会自动刷新</td></tr>
<tr><td>资源广场</td><td>目录有镜像地址与上一份完整快照兜底；下载会在直连与镜像间自动择优</td><td>重试一次，或换网络</td></tr>
<tr><td>开源商店</td><td>有本地缓存；匿名接口可能限流</td><td>稍后重试或换网络</td></tr>
<tr><td>「投稿」「去 GitHub 看看」等外链</td><td>在浏览器里打开，页面可能加载不出来</td><td>见下面的浏览器办法，或直接发邮件</td></tr>
</tbody>
</table></div>

<h2 id="browser">浏览器打不开的解决办法</h2>
<ol class="steps">
  <li><strong>换网络</strong>：Wi-Fi 和手机流量互换试一次，很多时候换一下就能打开。</li>
  <li><strong>重置网络</strong>：开飞行模式 10 秒再关掉；或重启浏览器再试。</li>
  <li><strong>改私人 DNS（可选）</strong>：系统设置 → 网络和互联网 → 私人 DNS，填 <code>dns.alidns.com</code> 或 <code>dot.pub</code>；不行就改回「自动」。（不同品牌手机路径略有差异，Android 9 以上才有。）</li>
  <li><strong>换入口</strong>：用 GitHub 官方 App 打开仓库；或用手机浏览器的「桌面版网站」模式再试。</li>
  <li><strong>用镜像访问</strong>：
    <ul>
      <li>网页 / Release 页面：在地址前加 <code>https://gh-proxy.com/</code> 或 <code>https://ghfast.top/</code>，例如 <code>https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry</code>。</li>
      <li>仓库里的文本 / JSON 文件：用 jsDelivr，例如 <code>https://cdn.jsdelivr.net/gh/151shi23/AshenFlameFoundry@main/policy.json</code>（只适合仓库文件，Release 附件不能用）。</li>
    </ul>
  </li>
</ol>

<h2 id="download">下载 GitHub 文件的办法</h2>
<ul>
  <li><b>Release 附件（APK 等）</b>：给下载直链加镜像前缀（见上）；或用支持断点续传的下载器多试几次。</li>
  <li><b>实在下不动</b>：让能访问的朋友帮忙下载后通过网盘或聊天工具发给你；文件本身不区分渠道，装的是同一个包。</li>
  <li><b>下载完核对大小</b>：明显偏小就是没下完，删掉重来。</li>
  <li><b>资源投稿 / 网站推荐</b>：GitHub 打不开不影响反馈——直接发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>，见 <a href="{p}advanced/publish-resource.html">上架资源</a> 与 <a href="{p}advanced/submit-site.html">推荐收录在线网站</a>。</li>
</ul>

<h2 id="dont">不建议的做法</h2>
<ul>
  <li>不要安装来路不明的「加速器」「破解工具」，有安全风险。</li>
  <li>不要为了访问 GitHub 关闭系统安全校验或随意改 hosts（需要 root，且很快失效）。</li>
  <li>不要因为更新检查失败就卸载重装——检查失败会自动放行，应用可以照常使用。</li>
</ul>

<h2 id="still">还是不行</h2>
<ul>
  <li>离线功能完全不受影响：导出、转换、建模、修图等都可以照常用。</li>
  <li>隔一段时间或换个地点再试；GitHub 的连通性会自己恢复。</li>
  <li>如果是某个页面提示异常，把截图和提示原文发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ul>
""",
}

PAGES["start/t-install-fail.html"] = {
    "title": "安装失败与解析包错误",
    "desc": "安装时提示「解析包错误」「应用未安装」「签名不一致」或安装后闪退，按提示对号入座处理。",
    "plain": "安装失败一般是三种原因：安装包没下完整、手机里已经有一个签名不一样的旧版、或者系统把「未知来源安装」拦了。对照提示看这一页就行。",
    "toc": [("table", "先看提示"), ("steps", "通用排查步骤"), ("block", "被系统拦截"), ("crash", "装上了但闪退"), ("cover", "覆盖安装要注意什么")],
    "html": """
<h1>安装失败与解析包错误</h1>
<p class="lead">安装失败大多不是手机坏了，而是包没下完、空间不够、架构不对或者签名对不上。照着提示逐条排查就行。</p>

<h2 id="table">先看提示</h2>
<div class="table-wrap"><table>
<thead><tr><th>系统提示</th><th>通常原因</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>解析包错误 / 解析软件包时出现问题</td><td>安装包没下完整或已损坏</td><td>删掉重新下载，核对文件大小（约 200 MB）；换网络或换下载方式</td></tr>
<tr><td>应用未安装 / 安装失败</td><td>空间不足、签名冲突、系统拦截，或旧版本残留</td><td>先看下面「通用排查步骤」</td></tr>
<tr><td>签名不一致 / 与已安装应用冲突</td><td>手机上已有一个同包名但不同证书的版本</td><td>先备份需要的数据，再卸载旧版，装新版</td></tr>
<tr><td>无法安装 / 此应用与您的手机不兼容</td><td>系统低于 Android 8.0，或处理器不是 64 位 ARM</td><td>本应用只支持 Android 8.0+ 的 arm64 设备，无法绕过</td></tr>
<tr><td>安装被阻止 / 发现风险</td><td>未知来源限制、纯净模式或安全检测</td><td>见下面「被系统拦截」</td></tr>
</tbody>
</table></div>

<h2 id="steps">通用排查步骤</h2>
<ol class="steps">
  <li><strong>核对文件大小</strong>：到文件管理器看安装包大小，和下载页显示的对不上就是没下完。删掉重下。</li>
  <li><strong>留出空间</strong>：安装过程需要额外空间，至少留 1 GB 以上。</li>
  <li><strong>重新下载</strong>：换 Wi-Fi / 流量，或按 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败</a> 的办法下载。</li>
  <li><strong>允许安装未知应用</strong>：系统设置 → 应用 → 特殊权限 → 安装未知应用，给浏览器或文件管理器放行。</li>
  <li><strong>确认不是旧包</strong>：如果之前装过别的渠道的同名应用，先备份数据再卸载旧版。</li>
</ol>

<h2 id="block">被系统拦截</h2>
<ul>
  <li><b>纯净模式 / 安全检测（华为、小米、OPPO、vivo 等）</b>：按弹窗提示选择「继续安装」「仍要安装」或临时关闭纯净模式；安装完可以再打开。</li>
  <li><b>Play 保护机制</b>：提示「未知开发者」时选择「仍然安装」。</li>
  <li><b>安装按钮点不动</b>：检查是否开了护眼 / 悬浮窗遮挡了按钮，关掉悬浮球再点。</li>
  <li><b>企业管控 / 学生模式</b>：被系统策略禁止安装应用，需要先解除管控。</li>
</ul>

<h2 id="crash">装上了但闪退</h2>
<ol class="steps">
  <li>彻底退出应用（从最近任务划掉）再打开一次。</li>
  <li>到系统设置 → 应用 → 本应用 → 存储，先「清除缓存」再试（不要点「清除数据」，会清掉偏好与任务历史）。</li>
  <li>更新系统 WebView：部分页面依赖系统网页内核，版本太老会白屏或闪退。</li>
  <li>打开「关于 → 诊断与日志」看最近错误；崩溃会记录到 <code>logs/last-error.txt</code>，下次启动可能弹出来。</li>
  <li>还是闪退：把机型和系统版本、操作步骤、日志发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ol>

<h2 id="cover">覆盖安装要注意什么</h2>
<ul>
  <li>新版本沿用同一张签名证书，可以直接覆盖安装，<b>不用先卸载</b>，设置与任务历史会保留。</li>
  <li>公共下载目录 <code>Download/MinewaysMobile/</code> 里的导出文件不受安装 / 卸载影响，但应用私有目录里的原始产物（<code>files/exports/</code> 等）卸载后会清空——要保留请先分享或复制出来。</li>
  <li>提示更新时如果下载的包装不上，按上面的步骤检查文件大小和空间。</li>
</ul>
""",
}

PAGES["start/t-find-files.html"] = {
    "title": "找不到导出的文件？",
    "desc": "导出、转换、修图后的文件在哪：三步定位法、各功能产物位置速查、Android/data 进不去怎么办。",
    "plain": "找不到导出的文件，多半是因为应用把文件放在两个地方：一个是公共的「下载」文件夹（文件管理器能直接看到），另一个是应用自己的私有目录（要在应用里点分享或导出才拿得到）。",
    "toc": [("three", "三步定位法"), ("where", "产物位置速查"), ("why", "为什么文件管理器里找不到"), ("private", "怎么取出应用私有目录里的文件")],
    "html": """
<h1>找不到导出的文件？</h1>
<p class="lead">导出成功但不知道文件在哪，先按这三步找，九成都能找到。</p>

<h2 id="three">三步定位法</h2>
<ol class="steps">
  <li><strong>看结果区</strong>：导出 / 转换完成后，页面结果区或弹窗里会写出完整路径（例如「已导出 ZIP：…」）。先照着路径找。</li>
  <li><strong>先看公共下载目录</strong>：<code>内部存储/Download/MinewaysMobile/</code>，文件管理器里直接可见；不少功能的成品都会放到这里。</li>
  <li><strong>再看应用私有目录</strong>：<code>Android/data/com.mineways/files/</code> 下的 <code>exports/</code>、<code>converted/</code>、<code>convert/</code> 等。Android 11 以后文件管理器默认进不去，回到功能页面点「分享 / 导出」取出，或到「关于 → 快捷入口 → 存储中心」看占用与路径说明。</li>
</ol>

<h2 id="where">产物位置速查</h2>
<div class="table-wrap"><table>
<thead><tr><th>功能</th><th>产物在哪</th><th>怎么取</th></tr></thead>
<tbody>
<tr><td>存档转模型</td><td>ZIP 在 <code>Download/MinewaysMobile/</code>；原始 OBJ / MTL / tex 在 <code>files/exports/</code></td><td>文件管理器直接看；或页面「预览模型」「分享结果」</td></tr>
<tr><td>基岩 ⇄ Java 转换</td><td><code>files/converted/world/</code>（转换出的世界）</td><td>转换页「打开输出目录」或「去导出模型」</td></tr>
<tr><td>网易存档解密</td><td><code>Download/MinewaysMobile/网易存档/</code></td><td>文件管理器直接看；解密完成会自动设为当前世界</td></tr>
<tr><td>格式转换 / 材质包转换</td><td>结果区显示的路径（<code>files/convert/</code> 或 <code>Download/</code> 下对应目录）</td><td>结果区按钮「打开输出目录」「分享」</td></tr>
<tr><td>P3D 工程工具</td><td><code>Download/P3D/</code></td><td>文件管理器直接看</td></tr>
<tr><td>文件保险箱</td><td><code>Download/文件保险箱/</code></td><td>文件管理器直接看</td></tr>
<tr><td>真实世界 / 像素地图 / 稀疏文件 / 通用资源提取</td><td><code>Download/MinewaysMobile/</code> 下对应子目录</td><td>文件管理器直接看；结果区也会写路径</td></tr>
<tr><td>GIF / 修图 / 剪辑导出 / 动作捕捉</td><td>结果区或完成提示里会写完整路径</td><td>看结果区；或在对应页面点分享</td></tr>
<tr><td>日志与任务历史</td><td><code>files/logs/</code>、<code>files/jobs/jobs.json</code></td><td>「关于 → 诊断与日志」「关于 → 快捷入口 → 任务中心」</td></tr>
</tbody>
</table></div>
<p>更完整的目录地图见 <a href="{p}start/storage.html">数据与文件位置</a>。</p>

<h2 id="why">为什么文件管理器里找不到</h2>
<ul>
  <li><b>存在应用私有目录</b>：Android 11+ 限制了 <code>Android/data</code> 的访问，普通文件管理器看不到；用应用内分享 / 导出。</li>
  <li><b>文件管理器没刷新</b>：下拉刷新，或退出文件管理器重进；部分机型要等几秒才显示新文件。</li>
  <li><b>同名文件被覆盖</b>：同一功能的同名产物会覆盖旧的；需要保留就先改名或先复制走。</li>
  <li><b>ZIP 在导出时被关掉了</b>：导出选项里 ZIP 开关关闭时只生成 <code>files/exports/</code> 里的原始产物，不生成 ZIP。</li>
  <li><b>找错了目录</b>：有些功能写到 <code>Download/</code> 下自己的子目录（如 <code>Download/P3D/</code>），不一定在 <code>Download/MinewaysMobile/</code>。</li>
</ul>

<h2 id="private">怎么取出应用私有目录里的文件</h2>
<ul>
  <li><b>首选页面按钮</b>：各功能页的「分享」「导出」「打开输出目录」会通过系统分享 / 文件选择器把文件交给你，可以存到网盘、聊天工具或公共目录。</li>
  <li><b>存储中心</b>：看得到各目录占用与说明；清缓存只清缓存目录，不会动导出产物。</li>
  <li><b>系统文件选择器</b>：部分机型在「选择目录」界面里允许直接进入 <code>Android/data</code>，可以先把文件复制到 <code>Download</code>。</li>
  <li><b>进阶</b>：用 Shizuku 提权后的文件管理器，或电脑 ADB 拉取（适合大文件）；普通用户优先用分享按钮。</li>
</ul>
""",
}

PAGES["start/t-free-space.html"] = {
    "title": "手机空间不足怎么清理",
    "desc": "用存储中心看清缓存与产物占用，按顺序清理，不误删导出的成果。",
    "plain": "手机空间不够时别乱删照片。先清应用里「存储中心」能清的东西，再删已经导出的旧压缩包和旧转换结果，一般就够了。",
    "toc": [("look", "先看是谁占了空间"), ("order", "按顺序清理"), ("big", "常见占用大户"), ("safe", "哪些能删、哪些别删"), ("move", "把文件转移出去")],
    "html": """
<h1>手机空间不足怎么清理</h1>
<p class="lead">先别乱删。工具箱的「存储中心」会把缓存和产物分开统计，照着清最安全。</p>

<h2 id="look">先看是谁占了空间</h2>
<ol class="steps">
  <li>打开「关于 → 快捷入口 → 存储中心」。</li>
  <li>等「正在统计…」结束，顶部会显示：本机共占用多少（缓存多少 · 产物与数据多少）、可用空间与总空间。</li>
  <li>下面两块清单分别列出「缓存（可清理）」和「产物与数据（不会清理）」的子目录、文件数和大小。</li>
</ol>

<h2 id="order">按顺序清理</h2>
<ol class="steps">
  <li><strong>先清缓存</strong>：点「清理缓存 · 大小」，确认后提示「已释放 X」。清理只作用于缓存目录（图片、音频、临时转换、预览缓存），导出产物和下载文件不会被删。</li>
  <li><strong>再清公共下载目录</strong>：到 <code>Download/MinewaysMobile/</code>，把已经导入电脑或不再需要的导出 ZIP、地图、网易存档副本删掉。</li>
  <li><strong>清不用的转换结果</strong>：<code>files/converted/world/</code> 里的旧转换世界、<code>files/exports/</code> 里的旧 OBJ / 贴图，可以重新导出，不需要长期留。</li>
  <li><strong>清下载的素材</strong>：音乐缓存、素材包、Blender 环境等，不用了就在对应页面或存储中心说明的目录里删。</li>
  <li><strong>重新扫描</strong>：回到存储中心点「重新扫描」看还剩多少。</li>
</ol>

<h2 id="big">常见占用大户</h2>
<div class="table-wrap"><table>
<thead><tr><th>占空间的东西</th><th>说明</th><th>能删吗</th></tr></thead>
<tbody>
<tr><td>导出的 OBJ + 贴图 / ZIP</td><td>范围越大、贴图模式越细（单独纹理）体积越大</td><td>能，导入电脑后删</td></tr>
<tr><td>基岩 ⇄ Java 转换出的世界</td><td>相当于完整存一份世界</td><td>能，导出完 OBJ 后删</td></tr>
<tr><td>真实世界地图</td><td>瓦片多时占用大</td><td>能，不用了删</td></tr>
<tr><td>预览缓存 / 图片缓存</td><td>存储中心里的「缓存」</td><td>能，一键清理</td></tr>
<tr><td>音乐下载与缓存</td><td>无损音乐单首就几十 MB</td><td>能，按需删</td></tr>
<tr><td>Blender 环境</td><td>几百 MB 到 1 GB 以上</td><td>不渲染了可以删，下次用再装</td></tr>
<tr><td>网易存档解密副本</td><td><code>Download/MinewaysMobile/网易存档/</code></td><td>能，原存档不受影响</td></tr>
</tbody>
</table></div>

<h2 id="safe">哪些能删、哪些别删</h2>
<ul>
  <li><b>放心删</b>：缓存目录、<code>Download/MinewaysMobile/</code> 里已备份的成品、旧转换结果、旧导出。</li>
  <li><b>别乱删</b>：<code>files/world/world</code>（当前工作世界，删了要重新选存档）、<code>files/jobs/jobs.json</code>（任务历史，删了记录清空）、<code>files/logs/</code>（反馈问题时有用）。</li>
  <li><b>删之前确认</b>：原存档还在不在；成品有没有复制到电脑或网盘。</li>
</ul>

<h2 id="move">把文件转移出去</h2>
<ul>
  <li>大文件优先转到电脑：用数据线拷贝 <code>Download/MinewaysMobile/</code>；私有目录里的用页面「分享」发到聊天工具或网盘。</li>
  <li>转移完再回存储中心确认占用下降；缓存会按需重新生成，不影响使用。</li>
</ul>
""",
}

PAGES["start/t-find-save.html"] = {
    "title": "存档目录怎么选",
    "desc": "找不到 level.dat？分不清 Java、基岩和网易存档？这一页教你把目录选对。",
    "plain": "选存档其实就是找到那个「装世界的文件夹」。记住一个标志：里面有一个叫 level.dat 的文件，选到有它的那一层就对了。",
    "toc": [("rule", "一句口诀"), ("where", "存档通常在哪"), ("steps", "选择器怎么点"), ("msg", "提示对照"), ("zip", "存档是压缩包怎么办")],
    "html": """
<h1>存档目录怎么选</h1>
<p class="lead">选存档只认一个标志：<b>文件夹里要有 <code>level.dat</code></b>。选到这一层，剩下的应用会自己判断。</p>

<h2 id="rule">一句口诀</h2>
<ul>
  <li>同时有 <code>level.dat</code> 和 <code>region/</code> → <b>Java 版存档</b>，可以直接导出模型。</li>
  <li>同时有 <code>level.dat</code> 和 <code>db/</code> → <b>基岩版存档</b>，要先转成 Java 版。</li>
  <li>网易版存档是加密的 → 用「网易存档解密」扫描导出副本。</li>
</ul>

<h2 id="where">存档通常在哪</h2>
<div class="table-wrap"><table>
<thead><tr><th>版本</th><th>常见位置</th><th>备注</th></tr></thead>
<tbody>
<tr><td>Java 版（手机启动器）</td><td>启动器目录下的 <code>saves/&lt;世界名&gt;/</code>，或 <code>.minecraft/saves/&lt;世界名&gt;/</code></td><td>含 <code>level.dat</code>、<code>region/</code>；世界名文件夹就是存档根目录</td></tr>
<tr><td>基岩版</td><td><code>Android/data/com.mojang.minecraftpe/files/games/com.mojang/minecraftWorlds/&lt;世界ID&gt;/</code>，或 <code>games/com.mojang/minecraftWorlds/&lt;世界ID&gt;/</code></td><td>含 <code>level.dat</code>、<code>db/</code>；世界 ID 是数字字母串，不是显示名</td></tr>
<tr><td>网易版</td><td>网易客户端的私有目录</td><td>普通方式看不到也读不了，用「网易存档解密」页扫描</td></tr>
</tbody>
</table></div>

<h2 id="steps">选择器怎么点</h2>
<ol class="steps">
  <li>在功能页点「选择存档目录」，系统会打开文件夹选择器。</li>
  <li>一层层进入，直到看到 <code>level.dat</code> 所在的文件夹（Java 版同层还有 <code>region</code> 文件夹，基岩版有 <code>db</code> 文件夹）。</li>
  <li>确认当前就在这一层，点「使用此文件夹 / 选择当前文件夹」。</li>
  <li>回到应用，结果区显示「世界目录已就绪」并列出存档信息，就选对了。</li>
</ol>
<div class="callout"><b>看不到 <code>Android/data</code>？</b>Android 11 以后系统限制了访问：可以先用 Shizuku 提权扫描（网易存档页有入口），或把整个世界文件夹复制到 <code>Download</code> 这类可见目录再选。也可以在应用提示「选错层级」时看它给出的判断。</div>

<h2 id="msg">提示对照</h2>
<div class="table-wrap"><table>
<thead><tr><th>看到提示</th><th>说明</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td>这层目录里没有 level.dat</td><td>选到了上级目录或世界内部子目录</td><td>再往里或往外找，选到有 <code>level.dat</code> 的那一层</td></tr>
<tr><td>检测到 db/，是基岩版存档</td><td>只有 <code>db/</code> 没有 <code>region/</code></td><td>先去「基岩 → Java 转换」转成 Java 版，或用页面上的「去转换」</td></tr>
<tr><td>缺少 region/</td><td>可能是选高了，或不是完整的 Java 存档</td><td>确认选的是世界文件夹本身，不是 <code>saves/</code> 总目录</td></tr>
<tr><td>网易加密 / 解密未完成</td><td>网易存档还没解密</td><td>到「网易存档解密」导出副本，再选副本目录</td></tr>
</tbody>
</table></div>

<h2 id="zip">存档是压缩包怎么办</h2>
<ol class="steps">
  <li>先用文件管理器 / 解压工具把压缩包解压到 <code>Download</code> 等可见目录。</li>
  <li>看解压出来的结构：如果多套了一层文件夹，进到含 <code>level.dat</code> 的那一层。</li>
  <li>再按上面的步骤选目录。</li>
</ol>
<p>选好之后的操作见 <a href="{p}start/flow-model.html">存档转模型</a> 或 <a href="{p}start/flow-convert.html">基岩转 Java</a>。</p>
""",
}

PAGES["start/t-shizuku.html"] = {
    "title": "Shizuku 从零安装与授权",
    "desc": "哪些功能需要 Shizuku、怎么安装、无线调试或 ADB 怎么启动服务、怎么给工具箱授权。",
    "plain": "Shizuku 是一个帮你给应用「临时借权限」的小工具，不是必须装的。只有网易存档提权扫描、Blender 渲染、本地播放器全盘扫描这类需要更高权限的功能才会用到它。",
    "toc": [("what", "它是什么、哪些功能要用"), ("install", "安装"), ("start", "启动服务"), ("auth", "回到工具箱授权"), ("stop", "服务停了怎么办"), ("safe", "安全提醒")],
    "html": """
<h1>Shizuku 从零安装与授权</h1>
<p class="lead">Shizuku 是一个帮你「临时借 ADB 权限」的工具。只有少数功能需要它，不装完全不影响其他功能。</p>

<h2 id="what">它是什么、哪些功能要用</h2>
<p>安卓对应用访问别的应用目录、系统设置管得很严。Shizuku 通过无线调试或电脑 ADB 启动一个服务，让应用在得到你允许后执行少量高权限操作。需要它的功能：</p>
<ul>
  <li>网易存档提权扫描（访问 <code>Android/data</code> 里的存档）</li>
  <li>Blender 渲染（安装环境、执行渲染）</li>
  <li>本地播放器全盘扫描（找深藏在私有目录里的音频）</li>
  <li>AstrBot 机器人部署</li>
  <li>棱镜玩机的一键锁屏、写设置等</li>
  <li>安全守护的部分自愈操作</li>
</ul>

<h2 id="install">第 1 步 · 安装</h2>
<ol class="steps">
  <li>在应用商店搜索「Shizuku」安装（开发者 RikkaApps），或从官方 GitHub 仓库下载安装。</li>
  <li>安装后打开 Shizuku，按首页提示查看服务状态（通常是「未运行」）。</li>
</ol>

<h2 id="start">第 2 步 · 启动服务</h2>
<p><b>方式 A：无线调试（Android 11 及以上，不需要电脑）</b></p>
<ol class="steps">
  <li>系统设置 → 关于手机 → 连续点「版本号」打开开发者选项。</li>
  <li>开发者选项里打开「无线调试」（手机需连 Wi-Fi）。</li>
  <li>回到 Shizuku，点「通过无线调试启动」，按应用内向导操作：在通知栏的无线调试配对通知里拿到配对码，输入到 Shizuku 的配对框。</li>
  <li>配对成功后点启动，首页状态变成「正在运行」即可。</li>
</ol>
<p><b>方式 B：电脑 ADB（Android 8–10 或无线调试不可用时）</b></p>
<ol class="steps">
  <li>电脑安装 ADB 工具，手机用数据线连电脑并打开「USB 调试」。</li>
  <li>按 Shizuku 应用内「通过连接电脑启动」的提示，在电脑终端执行官方启动命令：<br><code>adb shell sh /storage/emulated/0/Android/data/moe.shizuku.privileged.api/start.sh</code></li>
  <li>执行成功后 Shizuku 显示「正在运行」。</li>
</ol>

<h2 id="auth">第 3 步 · 回到工具箱授权</h2>
<ol class="steps">
  <li>打开需要 Shizuku 的功能（例如「网易存档解密」），页面会弹出授权请求。</li>
  <li>点允许；如果之前拒绝过，到 Shizuku 应用里的「已授权应用」列表里给本应用打开开关。</li>
  <li>回到功能页重试一次即可。</li>
</ol>

<h2 id="stop">服务停了怎么办</h2>
<ul>
  <li>重启手机、关闭无线调试或系统清理后台后，Shizuku 服务会停止——这是正常现象。</li>
  <li>重新打开 Shizuku 再启动一次（无线调试方式通常几秒就好），不需要重装。</li>
  <li>提示「未授权 / 服务未运行」时，先确认 Shizuku 首页显示「正在运行」，再回应用重试。</li>
</ul>

<h2 id="safe">安全提醒</h2>
<ul>
  <li>只从官方渠道（应用商店或 RikkaApps 官方仓库）安装 Shizuku。</li>
  <li>只给信任的应用授权；不用相关功能时可以直接停止 Shizuku 服务。</li>
  <li>Shizuku 只是借权限，不会替应用上传数据；工具箱的本地功能仍然在手机本地处理。</li>
</ul>
""",
}

PAGES["start/t-import-3d.html"] = {
    "title": "模型导出后怎么打开",
    "desc": "导出的 OBJ 模型怎么在手机和电脑上打开、贴图丢失怎么办、模型太大卡顿怎么处理。",
    "plain": "导出的 OBJ 是模型的「形状」，MTL 是「用什么材质」，tex 文件夹是「贴图图片」。三样要放在同一个文件夹里，少一样模型就会变白或者没颜色。",
    "toc": [("unzip", "先解压，别只拿 OBJ"), ("phone", "在手机上打开"), ("pc", "在电脑上打开"), ("texture", "贴图丢了怎么办"), ("slow", "模型太大 / 打开很卡")],
    "html": """
<h1>模型导出后怎么打开</h1>
<p class="lead">导出得到的是一个压缩包（ZIP），里面是 OBJ 模型、MTL 材质和贴图文件夹。三者要放在一起才能正确显示贴图。</p>

<h2 id="unzip">先解压，别只拿 OBJ</h2>
<ol class="steps">
  <li>到 <code>Download/MinewaysMobile/</code> 找到 <code>mineways_export-时间.zip</code>。</li>
  <li>用文件管理器解压到一个文件夹，确认里面有：
    <ul>
      <li><code>mineways_export.obj</code>（模型形状）</li>
      <li><code>mineways_export.mtl</code>（材质定义）</li>
      <li><code>tex/</code> 文件夹（贴图图片）</li>
    </ul>
  </li>
  <li>保持这三个在同一目录，不要改名，也不要单独把 OBJ 发走——只发 OBJ 会没有贴图。</li>
</ol>

<h2 id="phone">在手机上打开</h2>
<ul>
  <li><b>应用内 3D 预览</b>：在「存档转模型」页点「预览模型（自动贴图）」，或在「3D 预览」功能里打开最近一次导出 / 选择 ZIP，切线框、看贴图、自动旋转都在里面。</li>
  <li><b>Prisma3D</b>：导入 OBJ 做动画。导出前在「导出选项」里打开「适配 Prisma3D」，可以避免模型过曝。</li>
  <li><b>其他 3D 查看器</b>：支持 OBJ 的手机查看器都能打开，记得把贴图目录一起放进去。</li>
</ul>

<h2 id="pc">在电脑上打开</h2>
<ul>
  <li><b>Blender</b>：文件 → 导入 → Wavefront (.obj)，选中 <code>.obj</code> 文件；确认勾选了「按 MTL 导入材质」，贴图会自动按 <code>tex/</code> 相对路径找到。导入后如果模型特别小或方向不对，在导入面板调整缩放与坐标轴（Y 向上 / Z 向上）。</li>
  <li><b>其他软件</b>：3ds Max、Maya、C4D 等支持 OBJ 的软件同理，导入时把 <code>.mtl</code> 和 <code>tex/</code> 放在同目录。</li>
  <li><b>只查看不改</b>：Windows 自带的 3D 查看器或在线 OBJ 查看器也能打开，但贴图支持不一定完整。</li>
</ul>

<h2 id="texture">贴图丢了怎么办</h2>
<div class="table-wrap"><table>
<thead><tr><th>现象</th><th>原因</th><th>解决</th></tr></thead>
<tbody>
<tr><td>模型是白的 / 灰的</td><td>只复制了 OBJ，没带 MTL 和 tex 目录</td><td>把整个解压文件夹一起移动或导入</td></tr>
<tr><td>提示找不到贴图</td><td>MTL 里的路径和实际文件位置不一致，或改过文件名</td><td>恢复原目录结构与文件名；不要重命名 <code>tex/</code></td></tr>
<tr><td>电脑上能看到贴图、手机上看不到</td><td>查看器不支持 MTL 或相对路径</td><td>换支持 OBJ+MTL 的查看器，或用应用内 3D 预览</td></tr>
<tr><td>贴图错位 / 花掉</td><td>导出时贴图模式选得不对，或自定义材质包没对上</td><td>重新导出，材质与纹理先选默认的「整幅大图」再试</td></tr>
</tbody>
</table></div>

<h2 id="slow">模型太大 / 打开很卡</h2>
<ul>
  <li><b>缩小导出范围</b>：只框住建筑，不要整张地图。</li>
  <li><b>开启面数简化</b>：合并共面，模型明显变小，细节要求高时再关。</li>
  <li><b>选面剔除方案</b>：默认「标准」即可；不需要被遮挡的面就保持默认。</li>
  <li><b>贴图模式</b>：「单独纹理」会产生很多小图，文件数量多；一般用默认的整幅大图更省事。</li>
  <li><b>分区导出</b>：超大建筑分几块导出，在电脑里再合并。</li>
</ul>
""",
}

PAGES["start/t-update.html"] = {
    "title": "更新提示与覆盖安装",
    "desc": "启动时的更新提示是什么意思、能不能跳过、怎么下载安装新版、更新后数据会不会丢。",
    "plain": "启动时提示更新，一般只是提醒，点掉就能继续用旧版；只有开发者标了「必须更新」才会拦住不让用。更新直接装新版覆盖即可，不会丢数据。",
    "toc": [("gate", "启动时的两种提示"), ("skip", "提示更新能不能跳过"), ("do", "怎么更新"), ("keep", "覆盖安装会丢数据吗"), ("after", "更新之后")],
    "html": """
<h1>更新提示与覆盖安装</h1>
<p class="lead">启动时如果检测到新版本，会按更新说明的写法给出提示：大多数时候只是提醒，可以直接跳过；只有开发者标记为强制更新时才会拦截启动。</p>

<h2 id="gate">启动时的两种提示</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示</th><th>行为</th><th>你该怎么做</th></tr></thead>
<tbody>
<tr><td>提示更新（普通）</td><td>告诉你新版本有什么变化，可以直接关闭继续用旧版</td><td>想更新就点下载；不想更新就关掉</td></tr>
<tr><td>强制更新</td><td>拦截启动，必须安装新版才能进入</td><td>按提示下载安装新版</td></tr>
</tbody>
</table></div>
<ul>
  <li>更新信息会优先联网获取；网络不通时会读取备用策略文件，仍然失败就按放行处理，不会把你拦在门外。</li>
  <li>检查更新失败不代表应用坏了，可以照常使用离线功能。</li>
</ul>

<h2 id="skip">提示更新能不能跳过</h2>
<ul>
  <li>可以。提示更新时直接关闭弹窗或按返回，就能继续用当前版本。</li>
  <li>建议还是尽量更新：新版本通常修复了问题和兼容性。</li>
</ul>

<h2 id="do">怎么更新</h2>
<ol class="steps">
  <li>在更新提示里点下载，会打开新版本的下载链接（GitHub Release）。</li>
  <li>下载慢或打不开：看 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败</a> 与 <a href="{p}start/t-github-access.html">GitHub 访问不了</a>。</li>
  <li>下载完成后直接点安装包安装，<b>不需要先卸载旧版</b>。</li>
  <li>安装失败：看 <a href="{p}start/t-install-fail.html">安装失败与解析包错误</a>。</li>
</ol>

<h2 id="keep">覆盖安装会丢数据吗</h2>
<ul>
  <li><b>不会丢</b>：应用设置、任务历史、偏好都保留；公共下载目录 <code>Download/MinewaysMobile/</code> 里的导出文件不受影响。</li>
  <li><b>注意</b>：只有「卸载重装」才会清空应用私有目录（<code>files/exports/</code>、<code>files/converted/</code>、日志与任务记录）。遇到安装问题优先覆盖安装或重新下载，不要直接卸载。</li>
  <li>如果确实要卸载（例如签名冲突），先把重要产物通过页面「分享 / 导出」或复制到 <code>Download</code>。</li>
</ul>

<h2 id="after">更新之后</h2>
<ol class="steps">
  <li>打开「关于」页，看顶部身份卡显示的版本号是不是新版。</li>
  <li>首次启动稍慢是正常现象（要重建缓存、检查配置）。</li>
  <li>如果发现某个入口不见了，可能是该功能被临时下架，不是更新弄丢了；恢复后会自动回来。</li>
  <li>更新后遇到问题：带版本号、操作步骤和日志反馈到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ol>
""",
}

# ───────────────────────────────────────────── 进阶与发布 · 发版（补充）

PAGES["advanced/build-env.html"] = {
    "title": "构建环境与编译",
    "desc": "编译 AshenFlame Foundry 需要哪些工具、工程目录结构、常用构建命令、增量构建原则与常见编译错误。",
    "toc": [("need", "需要什么"), ("layout", "工程结构"), ("first", "第一次构建"), ("incremental", "增量构建原则"), ("errors", "常见编译错误")],
    "html": """
<h1>构建环境与编译</h1>
<p class="lead">这一页给要自己编译安装包的人看：工具版本、工程长什么样、怎么出包，以及编译失败时先查哪里。只装应用的用户不需要读。</p>

<h2 id="need">需要什么</h2>
<div class="table-wrap"><table>
<thead><tr><th>工具</th><th>版本 / 说明</th></tr></thead>
<tbody>
<tr><td>JDK</td><td>17（Gradle 与 AGP 8.7 要求）</td></tr>
<tr><td>Android SDK</td><td>platform 36、build-tools 36.1.0；设置 <code>ANDROID_HOME</code> 或在 <code>local.properties</code> 里写 <code>sdk.dir</code></td></tr>
<tr><td>Gradle</td><td>随工程 wrapper 或本机安装均可；首次构建需要依赖缓存</td></tr>
<tr><td>CMake / NDK</td><td>只有改动原生代码（<code>cpp/</code>）时才需要；原生依赖的源码缓存可离线复用</td></tr>
</tbody>
</table></div>
<ul>
  <li>最低系统 Android 8.0（API 26），目标 API 34，编译 API 36。</li>
  <li>只支持 <code>arm64-v8a</code>，构建时请限定 ABI。</li>
</ul>

<h2 id="layout">工程结构</h2>
<pre><code>neteasemc/
├─ app/                     # 宿主应用（com.mineways）
│  ├─ src/main/java/com/mineways/   # 功能页面、任务中心、Kit、本地功能层…
│  ├─ src/main/cpp/          # 原生代码（母带 DSP、Chunker、打包等）
│  ├─ src/main/assets/       # 内置网页工具、词库、密钥表
│  └─ build.gradle.kts
├─ .cmake-cache/             # 原生依赖源码缓存（assimp / zstd 等）
├─ tools/                    # verify_apk.py 与各种 smali 校验脚本
└─ local.properties          # 版本号、SDK 路径、签名与构建参数</code></pre>

<h2 id="first">第一次构建</h2>
<ol class="steps">
  <li>装好 JDK 17 与 Android SDK，确认命令行能运行 <code>gradle</code> 或 <code>./gradlew</code>。</li>
  <li>在工程根目录构建 release 包（只打 arm64）：
<pre><code>gradle -Pabi=arm64-v8a :app:assembleRelease --offline</code></pre>
    如果工程包含托管的游戏 dex，需要额外传 <code>-PgameDexDir=&lt;dex 目录的绝对路径&gt;</code>，且必须是绝对路径。</li>
  <li>产物在 <code>app/build/outputs/apk/release/app-release-unsigned.apk</code>。</li>
  <li>需要原生重编时，提前指定离线依赖源码目录，避免构建时联网下载：
<pre><code>set FETCHCONTENT_SOURCE_DIR_ASSIMP=&lt;工程&gt;/.cmake-cache/assimp-src
set FETCHCONTENT_SOURCE_DIR_ZSTD=&lt;工程&gt;/.cmake-cache/zstd-src</code></pre>
  （Linux / macOS 用 <code>export</code>，Windows PowerShell 用 <code>$env:</code>。）</li>
  <li>打包完成后按 <a href="{p}advanced/signing.html">签名与证书管理</a> 做对齐与签名，再按 <a href="{p}advanced/release.html">版本发布流程</a> 出包。</li>
</ol>

<h2 id="incremental">增量构建原则</h2>
<ul>
  <li><b>只改 Java / Kotlin</b>：增量编译通常几十秒到一分钟。</li>
  <li><b>改了 <code>cpp/</code>、<code>jniLibs</code> 或原生依赖缓存</b>：需要重编原生库，耗时约两三分钟。</li>
  <li><b>不要随手清 <code>build</code> 或 <code>.cxx</code></b>：清掉之后所有原生库都要从头编译，慢很多，还可能需要重新联网拉依赖。</li>
  <li>调试时可以用 <code>:app:assembleDebug</code> 只做编译检查，不一定每次都出 release 包。</li>
</ul>

<h2 id="errors">常见编译错误</h2>
<div class="table-wrap"><table>
<thead><tr><th>现象</th><th>原因</th><th>解决</th></tr></thead>
<tbody>
<tr><td>SDK location not found</td><td>没设 <code>ANDROID_HOME</code>，也没有 <code>local.properties</code> 的 <code>sdk.dir</code></td><td>设置环境变量或补上 <code>sdk.dir</code></td></tr>
<tr><td>Unsupported class file major version</td><td>JDK 版本不对</td><td>切到 JDK 17，检查 <code>JAVA_HOME</code></td></tr>
<tr><td>离线模式下找不到依赖</td><td>本地 Gradle 缓存没有该依赖</td><td>首次联网构建一次填充缓存，再恢复 <code>--offline</code></td></tr>
<tr><td>CMake 下载 assimp / zstd 失败</td><td>构建时尝试联网拉源码</td><td>设置 <code>FETCHCONTENT_SOURCE_DIR_ASSIMP</code> / <code>FETCHCONTENT_SOURCE_DIR_ZSTD</code> 指向本地缓存</td></tr>
<tr><td>dex 数量明显不对 / 启动缺类</td><td><code>gameDexDir</code> 没传或传了相对路径</td><td>传绝对路径，并确认目录里 dex 文件完整</td></tr>
<tr><td>编译时内存不足（GC overhead / OOM）</td><td>Gradle 堆太小</td><td>调大 <code>gradle.properties</code> 里的 JVM 堆参数后重试</td></tr>
<tr><td>改了 smali 后运行时报错</td><td>指令槽位或寄存器不匹配</td><td>跑 <code>tools/</code> 下的校验脚本：<code>verify_invoke_args</code>、<code>verify_smali_registers</code>、<code>verify_packed_dex_native</code>、<code>verify_invoke_range</code></td></tr>
</tbody>
</table></div>
""",
}

PAGES["advanced/signing.html"] = {
    "title": "签名与证书管理",
    "desc": "为什么签名决定能不能覆盖安装、怎么生成密钥库、怎么签名与验证、证书丢了怎么办。",
    "toc": [("why", "为什么签名很重要"), ("gen", "生成密钥库"), ("sign", "对齐与签名"), ("verify", "验证签名"), ("keep", "证书保管与更换")],
    "html": """
<h1>签名与证书管理</h1>
<p class="lead">安卓要求每个安装包都有签名；<b>签名证书决定了新版本能不能直接覆盖安装旧版本</b>。证书一旦换掉，用户就必须卸载重装、丢失应用私有数据。</p>

<h2 id="why">为什么签名很重要</h2>
<ul>
  <li>系统只允许「同一个包名 + 同一张证书」的安装包覆盖安装。</li>
  <li>证书不同时，安装会报「签名不一致 / 与已安装应用冲突」，只能先卸载旧版。</li>
  <li>所以正式发版的密钥库（<code>.jks</code>）和密码要长期妥善保管；丢了就再也发不出能覆盖旧版的更新。</li>
</ul>

<h2 id="gen">生成密钥库（只需一次）</h2>
<pre><code>keytool -genkeypair -v -keystore mineways-release.jks -alias mineways \\
  -keyalg RSA -keysize 2048 -validity 10000 \\
  -storepass &lt;密钥库密码&gt; -keypass &lt;密钥密码&gt;</code></pre>
<ul>
  <li>密钥库、密码、别名都不要提交到公开仓库，也不要写进文档或脚本明文里。</li>
  <li>建议离线备份两份密钥库文件，并单独记住密码。</li>
</ul>

<h2 id="sign">对齐与签名</h2>
<pre><code># 1) 先做 4 字节对齐（-P 16 保留 16KB 页对齐）
zipalign -f -P 16 4 app-release-unsigned.apk aligned.apk

# 2) 用正式证书签名
apksigner sign --ks &lt;你的密钥库.jks&gt; --ks-key-alias &lt;别名&gt; \\
  --ks-pass pass:&lt;密钥库密码&gt; --key-pass pass:&lt;密钥密码&gt; \\
  --out AshenFlameFoundry-&lt;版本&gt;.apk aligned.apk</code></pre>
<ul>
  <li>顺序不能反：先 <code>zipalign</code> 再 <code>apksigner</code>，签名后再对齐会破坏签名。</li>
  <li>签名完成后不要再改动 APK 内容（包括重命名内部文件、二次压缩）。</li>
  <li>密码不方便写在命令行时，可以交互输入或通过环境变量传入，避免留在命令历史里。</li>
</ul>

<h2 id="verify">验证签名</h2>
<pre><code>apksigner verify --print-certs AshenFlameFoundry-&lt;版本&gt;.apk</code></pre>
<ul>
  <li>输出里会列出证书的 SHA-256 指纹；与上一次发版对比，必须完全一致。</li>
  <li>同时检查包内容：dex 数量、<code>lib/arm64-v8a/libmasterdsp.so</code> 是否存在，以及 <code>python neteasemc/tools/verify_apk.py &lt;apk&gt;</code> 是否全部命中。</li>
</ul>

<h2 id="keep">证书保管与更换</h2>
<ul>
  <li><b>日常</b>：密钥库离线保存，不随代码仓库走；团队成员需要发版时走安全渠道传递。</li>
  <li><b>必须更换证书时</b>（例如证书泄露）：在更新说明里明确告知用户「本次需要卸载重装」；卸载前先让用户把重要产物分享或复制到公共目录。</li>
  <li><b>用户遇到签名冲突</b>：先备份 <code>files/exports/</code> 等重要产物，再卸载旧版安装新版；<code>Download/MinewaysMobile/</code> 里的文件一般不受卸载影响。</li>
  <li>不要用调试证书（debug keystore）发布正式版：换机器后签名就变了，无法覆盖安装。</li>
</ul>
""",
}
