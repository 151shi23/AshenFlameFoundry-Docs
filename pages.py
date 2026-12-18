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
    "chain": [
 [
  "装完先跑通一次",
  "安装后按「<a href=\"quickstart.html\">5 分钟上手</a>」跑一次「<a href=\"flow-model.html\">存档转模型</a>」，能导出就说明核心环境正常。"
 ],
 [
  "更新下载慢",
  "更新弹窗打开的是 GitHub 直链；慢时按「<a href=\"t-slow-download.html\">下载慢 / 下载失败</a>」里的镜像链接下载。"
 ]
],
    "toc": [("require", "系统要求"), ("install", "安装与覆盖"), ("gate", "更新闸门"), ("version", "版本号")],
    "html": """
<h1>安装与更新</h1>
<p class="lead">这一页只讲三件事：设备要求、怎么装、启动时那个更新提示怎么看。</p>

<h2 id="require">系统要求</h2>
<ul>
  <li><b>系统</b>Android 8.0（API 26）及以上。</li>
  <li><b>架构</b>仅支持 64 位 ARM（<code>arm64-v8a</code>）。真实世界生成、YSM 解密、Blender 渲染、PhotoCraft 修图、Mine-imator 工作室依赖 arm64 原生库，其他架构会直接被拦下并提示。</li>
  <li><b>空间</b>安装包约 218 MB；导出 / 转换会在应用目录产生额外文件，建议至少留出 2 GB 可用空间。</li>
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
    "chain": [
 [
  "联动入口",
  "「存档转模型」里点「去导出模型」「预览模型（自动贴图）」会直接跳到对应功能并自动带入数据，不用手动复制文件。"
 ],
 [
  "统一层入口",
  "任务中心、消息中心、存储中心只在「关于 → 快捷入口」，页面不会重复放；后台任务进度去「<a href=\"../local/about/job-center.html\">任务中心</a>」看。"
 ]
],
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
  <li><b>身份卡</b>应用名、版本与数量（本机功能 / 在线工具）。</li>
  <li><b>二级菜单</b>概览 / 社区 / 诊断 / 鸣谢 四组。</li>
  <li><b>快捷入口</b>（在「概览」里）：任务中心、消息中心、存储中心。<b>只从这里进入</b>，首页工具表不再重复摆放。</li>
  <li>其余分组：社区（说明、开发者、贡献者、友链）、诊断（诊断与日志、云端配置）、鸣谢（开源项目与各收录站点，长清单默认折叠）。</li>
</ul>

<h2 id="entries">入口规则</h2>
<ul>
  <li><b>本地功能</b>共 50 个条目，从首页工具卡进入；其中统一层三项只在关于页。</li>
  <li><b>在线工具</b>132 个站点分 11 类，点击后在内置浏览器打开，需要联网。</li>
  <li><b>云端开关</b>部分功能可能被开发者临时远程收起。收起后入口会消失，直接打开页面会提示「这个功能已被云端关闭」，恢复后自动回来。</li>
  <li><b>云端文案</b>部分标题、说明与排序可能由开发者远程调整，以应用内实际显示为准。</li>
</ul>

<h2 id="theme">主题</h2>
<p>支持深浅色跟随系统、多套皮肤与强调色；所有页面配色跟随当前主题自动适配，包括全部本地功能页。</p>
""",
}

# ───────────────────────────────────────────── 开始使用 · 配置

PAGES["start/permissions.html"] = {
    "title": "权限与兼容",
    "desc": "AshenFlame Foundry 需要哪些权限、用在哪里，以及 Shizuku 的安装与授权方式。",
    "chain": [
 [
  "授权后能串起来",
  "Shizuku 授权后：「<a href=\"flow-netease.html\">网易存档解密</a>」提权扫描 → 导出副本 →「<a href=\"flow-model.html\">存档转模型</a>」；「<a href=\"../local/model/blender-render.html\">Blender 渲染</a>」也才有授权去装环境与渲染。"
 ],
 [
  "本地播放器",
  "授权后「<a href=\"../local/media/local-player.html\">本地播放器</a>」能扫全盘的 KGM 音乐。"
 ],
 [
  "不授权",
  "其它离线功能照常用，不影响导出与转换。"
 ]
],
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
    "chain": [
 [
  "产物接力",
  "「<a href=\"flow-convert.html\">基岩转 Java</a>」把世界写到 <code>converted/world</code>，点「去导出模型」就带到「存档转模型」接着导出；查具体路径看「<a href=\"t-find-files.html\">找不到导出的文件</a>」。"
 ],
 [
  "清理",
  "「<a href=\"../local/about/storage-center.html\">存储中心</a>」只清缓存，不动产物；旧 ZIP 与转换结果要自己按目录删。"
 ]
],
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
  <li><b>谁占了空间</b>关于 → 快捷入口 → <a href="{p}local/about/storage-center.html">存储中心</a>，按缓存与产物分别统计，总览页可一键清理缓存。</li>
  <li><b>清理边界</b>清理缓存只作用于缓存目录，导出产物与 <code>Download/MinewaysMobile</code> 不会被删除。</li>
  <li><b>换机</b>应用设置随系统备份迁移；产物文件需自行复制 <code>Download/MinewaysMobile/</code> 与 <code>files/exports/</code>。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 开始使用 · 上手流程

PAGES["start/flow-model.html"] = {
    "title": "存档转模型：把游戏里的房子变成 3D 模型",
    "desc": "Java 版存档导出成带贴图 OBJ 的完整教程：选存档、框范围、选项、导出、检查结果与卡住怎么办。",
    "plain": "「存档转模型」说白了就是：把你在《我的世界》里盖的房子、挖的地形，打包成一个 3D 模型文件（OBJ）。有了它，就能在 Blender、Prisma3D 这类软件里打开、做动画，甚至拿去 3D 打印。",
    "chain": [
 [
  "转格式 → 导出",
  "基岩存档先在「<a href=\"flow-convert.html\">基岩 → Java 转换</a>」转好，点「去导出模型」自动带入；网易存档先在「<a href=\"flow-netease.html\">网易存档解密</a>」导出副本。"
 ],
 [
  "导出 → 预览 / 动画 / 编辑",
  "点「预览模型（自动贴图）」进「<a href=\"t-import-3d.html\">3D 预览与使用</a>」；做动画打开「适配 Prisma3D」，见「<a href=\"t-prisma.html\">Prisma3D 动画</a>」。"
 ],
 [
  "导出 → 自定义材质",
  "想换掉方块外观，先按「<a href=\"t-pack.html\">材质包互转与自定义材质</a>」转好资源包，再在导出选项里选中它。"
 ]
],
    "toc": [("what", "这篇教程做什么"), ("ready", "开始前准备"), ("steps", "一步一步做"), ("check", "检查做对了没"), ("trouble", "卡住了？"), ("next", "下一步")],
    "html": """
<h1>存档转模型：把游戏里的房子变成 3D 模型</h1>
<p class="lead">最常用的核心教程：把 Java 版存档里的建筑导出成带贴图的 OBJ 模型，全程离线。跟着做一遍，后面其它功能就都会用了。</p>

<h2 id="what">这篇教程做什么</h2>
<p>完成后你会得到：一个 ZIP 压缩包，里面是 <code>mineways_export.obj</code>（模型形状）、<code>mineways_export.mtl</code>（材质）和 <code>tex/</code>（贴图）。它可以在本应用里转着预览，也能拿到 Blender、Prisma3D、Blockbench 里用。</p>

<h2 id="ready">开始前准备</h2>
<ul>
  <li>一个 <b>Java 版</b>存档：文件夹里同时有 <code>level.dat</code> 和 <code>region/</code> 文件夹（选存档只认 <code>level.dat</code>，见 <a href="{p}start/t-find-save.html">存档目录怎么选</a>）。</li>
  <li>存档是<b>基岩版</b>（有 <code>db/</code> 没 <code>region/</code>）→ 先看 <a href="{p}start/flow-convert.html">基岩版：转 Java 再导出</a>。</li>
  <li>存档是<b>网易版</b>（加密）→ 先看 <a href="{p}start/flow-netease.html">网易版：解密后导出</a>。</li>
  <li>建议留 2 GB 以上空间（导出会生成模型与贴图）。</li>
</ul>

<h2 id="steps">一步一步做</h2>
<ol class="steps">
  <li><b>打开功能</b>首页 → 全部 → 点「存档导出」（进入后标题是「存档转模型」）。</li>
  <li><b>选存档</b>在「1 · 存档」卡点「选择存档目录」，在系统文件选择器里点进你的世界文件夹，<b>选到含 <code>level.dat</code> 的那一层</b>（同层能看到 <code>region</code> 文件夹）。应用会把整个目录复制到自己的工作目录，结果区显示「世界目录已就绪，已读取 N 个文件。」并列出存档信息。</li>
  <li><b>选错层级怎么办</b>不用慌，结果区会直接告诉你是哪种情况——看到「这层目录里没有 level.dat（不是存档根目录）」就再往里或往外找一层；看到「这是基岩版存档，不能直接导出 OBJ」就点弹窗里的「去「转换」页」。</li>
  <li><b>框范围</b>进入「2 · 框选范围」。起点默认 -64 / -64 / -64，终点默认 64 / 319 / 64，<b>整张图导出可以直接跳过这步</b>。只导建筑就填建筑外围的起点（最小角）和终点（最大角）。<br>小技巧：把游戏里 <code>/tp ~ ~ ~</code> 的坐标或网页上的坐标复制，<b>直接粘进任意一个坐标框</b>——3 个数填一组，6 个数同时填起点和终点，支持 <code>X: -7 Y: -53 Z: -7</code> 这种写法；按轴自动把小的放起点、大的放终点。</li>
  <li><b>确认选项</b>进入「3 · 输出与选项」。默认就能导：输出格式是 Wavefront OBJ、面剔除方案「标准」、面数简化关闭。需要更多设置点「导出选项」：
    <ul>
      <li><b>材质与纹理</b>默认「整幅大图 3 张马赛克」；可选单独纹理、实体材质颜色等。</li>
      <li><b>维度</b>建筑在下界 / 末地时务必在这里切对，否则导出的是另一张地图。</li>
      <li><b>适配 Prisma3D</b>要拿去做动画就打开（见 <a href="{p}start/t-prisma.html">Prisma3D 动画</a>）。</li>
      <li><b>自定义材质包</b>想用自己喜欢的材质，见 <a href="{p}start/t-pack.html">材质包互转与自定义材质</a>。</li>
      <li><b>ZIP</b>默认开，导出成功后自动打包到下载目录。</li>
    </ul>
    改动会自动保存，下次导出沿用。</li>
  <li><b>开始导出</b>点「开始导出 OBJ」。导出前会先校验：没选目录提示「请先选择存档目录」；缺 <code>level.dat</code> 提示「该目录不是有效的存档（缺少 level.dat）」；X 或 Z 起点大于终点提示「X/Z 选区范围不正确（起点应小于等于终点）」；Y 写反了会自动对调并提示。</li>
  <li><b>等它跑完</b>导出在任务中心里执行（任务名「存档导出 · 世界名」），进度条和结果区实时更新；切到后台不会中断，也可以到「关于 → 快捷入口 → 任务中心」看进度。</li>
</ol>

<h2 id="check">检查做对了没</h2>
<ul>
  <li>结果区出现 <b>「已导出 ZIP：路径（N 个文件，大小）」</b>——有这一行才算成功；失败会弹报错对话框。</li>
  <li>文件管理器里去 <code>内部存储/Download/MinewaysMobile/</code>，能看到 <code>mineways_export-时间.zip</code>。</li>
  <li>点结果下方的「预览模型（自动贴图）」，应该能在本机转着看带贴图的模型。</li>
  <li>原始产物在 <code>Android/data/com.mineways/files/exports/</code>（OBJ / MTL / <code>tex/</code>），需要时用「分享结果」取出。</li>
</ul>

<h2 id="trouble">卡住了？</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>「这层目录里没有 level.dat」</td><td>选到了世界文件夹的上一层或子文件夹。重新点进含 <code>level.dat</code> 那一层再选。</td></tr>
<tr><td>「这是基岩版存档，不能直接导出 OBJ」</td><td>点弹窗的「去「转换」页」把存档转成 Java 版，成功后再点「去导出模型」。</td></tr>
<tr><td>导出结果 0 个方块 / ERR files=0</td><td>先确认维度（导出选项 → 维度）和坐标范围是否盖住建筑；详情见 <a href="{p}errors/export-obj.html">导出 OBJ 报错</a>。</td></tr>
<tr><td>勾了 ZIP 但没生成 ZIP</td><td>看结果区有没有「已导出 ZIP」一行；关掉了 ZIP 或发布失败时原始产物仍在 <code>files/exports/</code>，可用「预览模型」或分享取出。</td></tr>
<tr><td>导出取消后按钮没恢复</td><td>等几秒到检查点就会恢复；超过 1 分钟仍卡，划掉应用重进再导。</td></tr>
</tbody>
</table></div>
<p>完整选项与报错见功能页：<a href="{p}local/world/save-to-model.html">存档转模型</a>；全部报错见 <a href="{p}errors/export-obj.html">导出 OBJ / 模型</a>。</p>

<h2 id="next">下一步</h2>
<ul>
  <li>拿到模型之后怎么预览、在电脑打开：<a href="{p}start/t-import-3d.html">导出之后：预览与使用模型</a>。</li>
  <li>想用自己的材质：<a href="{p}start/t-pack.html">材质包互转与自定义材质</a>。</li>
  <li>拿去做动画：<a href="{p}start/t-prisma.html">Prisma3D 动画</a>。</li>
</ul>
""",
}
PAGES["start/flow-convert.html"] = {
    "title": "基岩转 Java：把基岩版存档翻译成 Java 版",
    "desc": "把基岩版世界用内置转换器转成 Java 版，再「去导出模型」直接导出 OBJ 的完整教程与卡住怎么办。",
    "plain": "「基岩版」和「Java 版」是《我的世界》两种不同的存档格式，可以理解成两种方言。导出模型的内核只听得懂 Java 版，所以基岩版存档要先在这里「翻译」一遍，转完就能直接导出模型。",
    "chain": [
 [
  "转完直接导出",
  "「去导出模型」把 <code>converted/world</code> 自动带入「<a href=\"flow-model.html\">存档转模型</a>」，接着框范围、点「开始导出 OBJ」即可。"
 ],
 [
  "结果被覆盖",
  "<code>converted/world</code> 每次转换都会替换成最新结果；要留旧结果先复制出去，见「<a href=\"t-find-files.html\">找不到导出的文件</a>」。"
 ],
 [
  "任务进度",
  "转换在后台跑，进度和取消都在「<a href=\"../local/about/job-center.html\">任务中心</a>」。"
 ]
],
    "toc": [("what", "这篇教程做什么"), ("ready", "开始前准备"), ("steps", "一步一步做"), ("check", "检查做对了没"), ("trouble", "卡住了？"), ("next", "下一步")],
    "html": """
<h1>基岩转 Java：把基岩版存档翻译成 Java 版</h1>
<p class="lead">基岩版存档不能直接导出模型。先用内置的 Chunker 内核把它转成 Java 版，转完点「去导出模型」，应用会自动把它带进导出页。</p>

<h2 id="what">这篇教程做什么</h2>
<p>把基岩版世界（<code>level.dat</code> + <code>db/</code>）转成 Java 版结构（<code>level.dat</code> + <code>region/</code>），输出到 <code>converted/world</code>，再接着导出成 3D 模型。原始存档不会被改动——应用是复制一份到自己的目录再转的。</p>

<h2 id="ready">开始前准备</h2>
<ul>
  <li>基岩版存档文件夹：里面同时有 <code>level.dat</code> 和 <code>db/</code> 文件夹。</li>
  <li>存储空间：转换会先复制一份再转，准备约 2 倍于存档的空间。</li>
  <li>不用先装别的软件：转换内核（Chunker）已经内置。</li>
</ul>

<h2 id="steps">一步一步做</h2>
<ol class="steps">
  <li><b>打开功能</b>首页 → 全部 → 点「基岩 → Java 转换」（进入后标题「存档格式转换」）。<br>也可以从「存档转模型」进：页面里有「基岩版？去转换」，或者直接选基岩版存档时弹窗里的「去「转换」页」。</li>
  <li><b>选输入存档</b>在「1 · 输入存档」卡点「选择要转换的存档目录」，点进存档文件夹，<b>选到含 <code>level.dat</code> 与 <code>db/</code> 的那一层</b>。结果区先后显示「已选择目录，正在读取存档文件…」「已载入存档「名称」，共读取 N 个文件。」（网易加密存档会附「已解密 N 个文件」）。</li>
  <li><b>选目标格式</b>在「2 · 目标格式」的「转换为」下拉框里选 <b>Java 版</b>目标（列表里就是内核支持的输出格式）。</li>
  <li><b>开始转换</b>在「3 · 转换」卡点「开始转换」。结果区先显示「正在准备转换（首次使用会解压内置映射，稍等）…」，然后进度条按百分比推进、显示「转换进度：N%」。中途可点「取消转换」。</li>
  <li><b>点「去导出模型」</b>转换成功后会出现两个按钮，点<b>「去导出模型」</b>。应用会把转好的 <code>converted/world</code> 自动带入「存档转模型」页并切到导出页，提示「已带入转换结果，可以直接导出 OBJ」。</li>
  <li><b>继续导出</b>回到 <a href="{p}start/flow-model.html">存档转模型</a> 的第 4 步：框范围（整图可跳过）→ 点「开始导出 OBJ」。</li>
</ol>

<h2 id="check">检查做对了没</h2>
<ul>
  <li>转换结果目录 <code>Android/data/com.mineways/files/converted/world/</code> 里应有 <code>level.dat</code> 和 <code>region/</code> 文件夹。</li>
  <li>点「去导出模型」后页面标题变成「存档转模型」，存档路径一栏已经填好，并弹出「已带入转换结果，可以直接导出 OBJ」。</li>
  <li>如果点「去导出模型」时提示「输出世界还不存在，请先完成一次转换」——说明转换还没成功或没转完，回转换页确认结果。</li>
</ul>

<h2 id="trouble">卡住了？</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>「所选存档无效（缺少 level.dat）。」</td><td>选错层级了。重新选到含 <code>level.dat</code> 的那一层（基岩版同层带 <code>db/</code>）。</td></tr>
<tr><td>转换失败或一直 0%</td><td>看结果区原文：常见是缺 <code>level.dat</code>、存档损坏、空间不足或转换方向选反了。换一个小存档对比测试。</td></tr>
<tr><td>转换完导出说没有 region/</td><td>「转换为」没选 Java 版目标，重新转一次。</td></tr>
<tr><td>同名输出目录被覆盖</td><td><code>converted/world</code> 每次转换都会替换成最新结果；需要保留旧结果就先复制出去。</td></tr>
</tbody>
</table></div>
<p>完整说明见功能页：<a href="{p}local/world/bedrock-to-java.html">存档格式转换</a>；报错见 <a href="{p}errors/save-convert.html">存档转换（基岩 ⇄ Java）</a>。</p>

<h2 id="next">下一步</h2>
<ul>
  <li>接着导出模型：<a href="{p}start/flow-model.html">存档转模型（Java 版）</a>。</li>
  <li>导出后预览与使用：<a href="{p}start/t-import-3d.html">导出之后：预览与使用模型</a>。</li>
</ul>
""",
}
PAGES["start/flow-netease.html"] = {
    "title": "网易存档：解密后再导出",
    "desc": "扫描网易版加密存档、解密导出副本、自动设为当前存档，再导出 OBJ 的完整教程与卡住怎么办。",
    "plain": "网易版存档是加了密的，直接打不开。这一步相当于用工具把存档复制一份「能读的副本」出来，原存档不动；之后拿这份副本去导出模型。",
    "chain": [
 [
  "解密 → 导出",
  "导出副本后应用已自动设为当前存档：切到「<a href=\"flow-model.html\">存档转模型</a>」直接点「开始导出 OBJ」。"
 ],
 [
  "扫不到",
  "用 Shizuku 提权（见「<a href=\"t-shizuku.html\">Shizuku 从零安装</a>」）或「手动指定存档文件夹」；两者都在这页里。"
 ],
 [
  "导出后",
  "预览与电脑打开见「<a href=\"t-import-3d.html\">导出之后：预览与使用模型</a>」。"
 ]
],
    "toc": [("what", "这篇教程做什么"), ("ready", "开始前准备"), ("steps", "一步一步做"), ("check", "检查做对了没"), ("trouble", "卡住了？"), ("next", "下一步")],
    "html": """
<h1>网易存档：解密后再导出</h1>
<p class="lead">网易版存档是加密的。先在「网易存档解密」里扫出来、导出成普通存档副本，应用会自动把它设为当前存档，切回「存档转模型」直接导出就行。</p>

<h2 id="what">这篇教程做什么</h2>
<p>扫描本机网易版《我的世界》的存档，把加密的存档复制一份并解密到 <code>Download/MinewaysMobile/网易存档/</code>，同时自动设为「存档转模型」的当前存档。原存档只读不改。</p>

<h2 id="ready">开始前准备</h2>
<ul>
  <li>手机上装有网易版《我的世界》，并且里面有你想要的存档。</li>
  <li>建议装好 <a href="{p}start/t-shizuku.html">Shizuku</a>（可选）：Android 11 以后系统会隔离 <code>Android/data</code>，普通扫描扫不到时要用「Shizuku 提权扫描」。</li>
  <li>存储空间：解密会生成一份完整副本，留出与存档差不多的空间。</li>
</ul>

<h2 id="steps">一步一步做</h2>
<ol class="steps">
  <li><b>打开功能</b>首页 → 全部 → 点「网易存档解密」。</li>
  <li><b>扫描</b>点「扫描网易版存档」，状态文字显示「正在扫描网易版存档…（Android/data 被系统隔离时，请改用 Shizuku 提权扫描）」。<br>扫不到时二选一：
    <ul>
      <li>点「Shizuku 提权扫描（被系统隔离时用）」（未授权会先弹授权）；</li>
      <li>点「手动指定存档文件夹」，直接选到含 <code>level.dat</code> 的那一层。</li>
    </ul>
  </li>
  <li><b>选存档</b>扫描完成会弹出「选择要导出的存档」列表，每项显示存档名、大小、标记（「· 网易加密」或「· 未加密」）和路径。点一个选中。</li>
  <li><b>解密导出</b>点「解密并导出到下载目录」。状态区先显示「正在解密并导出，请稍候…」，完成后提示「已导出到下载目录」，并显示「落点：路径（可直接在「导出」页转 OBJ）」。</li>
  <li><b>去导出</b>此时副本已经自动设为当前存档。切到「存档转模型」页，存档路径已经填好，直接点「开始导出 OBJ」即可；后续按 <a href="{p}start/flow-model.html">存档转模型</a> 的框范围与导出步骤做。</li>
</ol>

<h2 id="check">检查做对了没</h2>
<ul>
  <li>文件管理器里能看到 <code>Download/MinewaysMobile/网易存档/世界名/</code>，里面有 <code>level.dat</code> 与 <code>region/</code>。</li>
  <li>「存档转模型」页的存档路径已经变成刚才的副本路径，并显示存档信息。</li>
</ul>

<h2 id="trouble">卡住了？</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>「没找到网易版存档。可以依次试：Shizuku 提权扫描；或者手动指定存档文件夹…」</td><td>普通扫描被 Android 11+ 的隔离挡住了。依次试 Shizuku 提权扫描、手动指定存档文件夹（选到含 <code>level.dat</code> 那一层）。</td></tr>
<tr><td>「未检测到 Shizuku。请先安装 Shizuku 并开启其服务。」</td><td>先装 Shizuku 并用无线调试或 ADB 启动，再回来点提权扫描。</td></tr>
<tr><td>「导出失败：…」</td><td>看失败原因：确认所选目录含 <code>level.dat</code>、下载目录有空间；源存档损坏只能从原处重新获取。</td></tr>
<tr><td>点「打开下载目录」没反应</td><td>部分系统不支持跳到 Downloads 界面，手动在文件管理器打开 <code>Download/MinewaysMobile/网易存档/</code>。</td></tr>
<tr><td>列表里显示「· 未加密」</td><td>这种存档不用解密，直接在「存档转模型」里选它就行。</td></tr>
</tbody>
</table></div>
<p>完整说明见功能页：<a href="{p}local/world/netease-decrypt.html">网易存档解密</a>；系统冲突看 <a href="{p}start/t-shizuku.html">Shizuku 从零安装</a>。</p>

<h2 id="next">下一步</h2>
<ul>
  <li>继续导出模型：<a href="{p}start/flow-model.html">存档转模型（Java 版）</a>。</li>
  <li>导出之后怎么用：<a href="{p}start/t-import-3d.html">导出之后：预览与使用模型</a>。</li>
</ul>
""",
}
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
  <li><strong>Fork 并克隆</strong><code>git clone https://github.com/&lt;你的用户名&gt;/AshenFlameFoundry-Docs.git</code>。</li>
  <li><strong>改内容</strong>本地功能改 <code>catalog/&lt;分类&gt;.py</code> 里对应字典的 <code>summary / entry / requires / steps / options / outputs / tips / errors</code>；全局报错改 <code>content.py</code> 的 <code>GLOBAL_ERRORS</code>；静态页面改 <code>pages.py</code>。</li>
  <li><strong>重新生成</strong>在仓库根目录执行 <code>python build.py</code>。</li>
  <li><strong>本地预览</strong><code>python -m http.server 8000</code> 后打开 <code>http://localhost:8000/</code>。</li>
  <li><strong>提 PR</strong>说明改了哪些功能、依据的源码位置或复现步骤。</li>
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
  <li><b>以源码为准</b>功能描述、路径、开关名、错误提示必须能在当前源码里对应到（Activity / 常量 / 字符串）。</li>
  <li><b>可操作</b>步骤从用户看到的第一屏写起，写清按钮名称（用「」包住）与预期结果；产物写完整路径或「怎么取出」。</li>
  <li><b>报错写「现象 → 原因 → 做法」</b>现象尽量用源码里的原提示，给出可验证的处理步骤。</li>
  <li><b>风格</b>简体中文、无 emoji、术语统一（「存档转模型」「基岩 ⇄ Java 转换」「任务中心」）；一句话能讲清就不写两句。</li>
  <li><b>HTML</b>正文允许 <code>&lt;code&gt;</code>、<code>&lt;b&gt;</code>、<code>&lt;a&gt;</code>、<code>&lt;table&gt;</code>；不要写脚本或外链样式。</li>
  <li><b>结构稳定</b>已有页面的路径不要改，确需更名时在 PR 里注明并保留跳转。</li>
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
    "chain": [
 [
  "一条龙的例子",
  "基岩版存档 →「<a href=\"../local/world/bedrock-to-java.html\">存档格式转换</a>」转 Java →「<a href=\"../local/world/save-to-model.html\">存档转模型</a>」导出 OBJ →「<a href=\"../local/model/3d-preview.html\">3D 预览</a>」当场看。"
 ],
 [
  "用上自己的材质",
  "「<a href=\"../local/media/bedrock-pack-to-java.html\">基岩材质包转 Java</a>」转好资源包后，在「存档转模型」的导出选项里选中它，模型就带上你的材质。"
 ],
 [
  "耗时任务",
  "导出、转换、渲染都进「<a href=\"../local/about/job-center.html\">任务中心</a>」：有进度、能取消、切后台不中断。"
 ]
],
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
  <li><b>不收费</b>当前所有功能免费开放；「白名单功能」只是开放范围的标记，不需要付费。</li>
  <li><b>不改你的原始存档</b>转换、导出、解密都会先复制到应用自己的目录里再处理，原文件保持不动。</li>
  <li><b>不偷偷上传文件</b>导出、转换、修图都在手机本地完成；只有你主动使用在线工具、资源下载、更新检查时才联网。</li>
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
    "chain": [
 [
  "第一次串起来用",
  "安装 →「5 分钟上手」→ 基岩存档先「<a href=\"flow-convert.html\">转 Java</a>」→「<a href=\"flow-model.html\">存档转模型</a>」→「预览模型（自动贴图）」。网易存档先走「<a href=\"flow-netease.html\">解密导出副本</a>」。"
 ],
 [
  "产物在哪 / 怎么取",
  "ZIP 在 <code>Download/MinewaysMobile/</code>；私有产物用页面「分享 / 预览」取出，目录地图见「<a href=\"storage.html\">数据与文件位置</a>」。"
 ],
 [
  "卡住了",
  "到「<a href=\"../errors/index.html\">故障排查</a>」按现象查；还不行看「<a href=\"../contribute/contact.html\">联系与反馈</a>」。"
 ]
],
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
  <li><b>底部页签</b>「全部」是本地工具和在线工具混排；「免费」「白名单功能」按开放范围筛；「资源」是在线资源站；「关于」里有身份卡、二级菜单和统一入口。</li>
  <li><b>顶部搜索框</b>直接搜功能名或关键词，例如「导出」「种子」「转换」。</li>
  <li><b>关于 → 快捷入口</b>任务中心、消息中心、存储中心都在这里，首页不会重复放。</li>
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
    "chain": [
 [
  "术语串起来",
  "存档 → 转 Java（基岩版）→ OBJ / MTL / 贴图 → 3D 预览 → 动画 / 渲染；每一步对应一篇核心教程。"
 ],
 [
  "按词找教程",
  "「存档转模型」「基岩转 Java」「网易存档解密」是三条主路线，见「<a href=\"index.html\">教程首页</a>」。"
 ]
],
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
    "chain": [
 [
  "按问题找教程",
  "下载慢 / GitHub / 装不上 →「<a href=\"t-slow-download.html\">常见麻烦</a>」；具体报错 →「<a href=\"../errors/index.html\">故障排查</a>」；功能不见了 → 本页云端关闭那条。"
 ],
 [
  "从入门到熟练",
  "看「<a href=\"index.html\">教程首页</a>」按入门 → 配置 → 核心教程顺序走。"
 ]
],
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
<p>开发者可以远程临时收起某个功能（下架或维护中）。入口会消失，或者点进去提示「这个功能已被云端关闭」。这不是手机或安装的问题：记下功能名和应用版本（关于 → 概览），发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a> 或到抖音主页留言申请恢复；恢复后入口自动回来，不用重装。</p>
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
  <li><b>资源仓库</b><a href="https://github.com/151shi23/MinewaysMobile-Resources" target="_blank" rel="noopener">151shi23/MinewaysMobile-Resources</a>，公开仓库。</li>
  <li><b>目录结构</b>根目录按功能拆成多份 JSON：
<pre><code>catalog.json       总清单：catalog_version + 每个文件的 sha256
items.json         资源条目
creators.json      创作者
collections.json   主题合集 / 官方创作者合集
featured.json      本周精选
rankings.json      排行榜
search.json        别名 / 同义词 / 热门词 / 大分类与小分类</code></pre></li>
  <li><b>客户端怎么读</b>先拉 <code>catalog.json</code>，再拉其余文件；所有文件的哈希和 <code>catalog_version</code> 都通过后才切换快照。任一项不对就继续用上一份完整快照，不会把不同版本混在一起。</li>
  <li><b>资源文件放哪</b>每个资源一个独立的 GitHub Release，文件作为 Release 资产上传。客户端只信任这个仓库的 Releases 路径。</li>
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
  <li><strong>建 Release</strong>在资源仓库新建 Release，tag 必须符合 <code>res-[小写字母数字-]-v[版本号]</code>，例如 <code>res-map-skyblock-v1.0</code>。上传资源包、封面、可选的 3D 预览。</li>
  <li><strong>算文件信息</strong>记下资产的 <code>asset_name</code>、<code>size</code>、<code>sha256</code>，以及 <code>release_tag</code>。</li>
  <li><strong>写条目</strong>在 <code>items.json</code> 里加一条（字段示例见 <a href="{p}advanced/resource-schema.html">资源条目与协议字段</a>）。云盘条目要写 <code>third_party=true</code>、<code>attribution</code> 和 <code>reviewed_at</code>。</li>
  <li><strong>更新目录</strong>修改 <code>catalog.json</code> 的 <code>catalog_version</code>，并更新每个被改过文件的 <code>sha256</code>；所有 JSON 的 <code>catalog_version</code> 必须一致。</li>
  <li><strong>本地校验</strong>
<pre><code>python tools/build_catalog.py
python tools/validate_resources.py</code></pre>
  PR 上 GitHub Actions 会跑同样的校验，失败不允许合并。</li>
  <li><strong>提 PR</strong>说明资源是什么、依据哪个 Release、有没有版权/授权问题。</li>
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
      <li><b>网站名称</b>简短好认，例如「皮肤站」。</li>
      <li><b>网址</b>完整的 <code>https://</code> 链接。</li>
      <li><b>一句话功能</b>能干什么，例如「在线画皮肤，导出 PNG」。</li>
      <li><b>建议分类</b>皮肤 / 模型 / 材质 / 像素 / 音乐 / 工具 / 建筑 / 命令 / 服务器 / 素材 / 社区。</li>
      <li><b>是否需要登录 / 收费</b>以及手机上的使用体验如何。</li>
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
  <li><b>首行写法决定更新行为</b>首行写「更新 全部」表示只提示更新，用户可以关掉继续用旧版；只有确实需要拦截启动时才写强制更新的措辞，并单独说明原因。</li>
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
  <li><strong>写页面</strong>新建 Activity（例如 <code>StorageCenterActivity</code>），并在 <code>AndroidManifest.xml</code> 里注册。</li>
  <li><strong>准备图标</strong>在 <code>res/drawable/</code> 放一个矢量图标。</li>
  <li><strong>加一行声明</strong>在 <code>LocalFeatures</code> 的静态块里 <code>add(...)</code>：
<pre><code>static {
    add(new LocalFeature.Builder("storage", "存储中心",
            "看本机占用：缓存、导出产物各占多少；一键清理缓存，不碰已导出的文件",
            R.drawable.ic_storage, StorageCenterActivity.class)
            .flag("storage_on", true)
            .build());
}</code></pre></li>
  <li><strong>编译验证</strong>首页列表、图标、点击跳转、关于页快捷入口计数会自动生效。</li>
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
  <li><b>临时</b>把绑定的云端开关置 0，或运行时调用 <code>LocalFeatures.setEnabled(context, key, false)</code>。</li>
  <li><b>永久</b>删掉声明行，实现类可留可删。</li>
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
  <li><b>取消是协作式的</b><code>cancel(id)</code> 只打标记并中断线程，工作体必须在检查点调用 <code>throwIfCancelled()</code>（或自行判断 <code>isCancelled()</code>）才会退出。</li>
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

PAGES["plugin/overview.html"] = {
    "title": "插件机制概览",
    "desc": "插件系统已实现：网页功能、站点合集、主题包、内容包、注入、宿主能力桥、后台任务、定时任务、原生 dex/so 与插件互调；最高自由度扩展。",
    "plain": "插件就是一个小 zip 包：放一个清单文件和网页（或 dex/so 原生代码），导入后工具箱里就多出你的功能入口、站点、主题，甚至能改宿主页面、跑后台任务、定时执行，不用改 App 也不用等发版。",
    "toc": [("what", "插件能做什么"), ("kinds", "扩展形态"), ("how", "安装与运行模型"), ("freedom", "最高自由度能力矩阵"), ("boundary", "仍然保留的硬边界"), ("limits", "数值上限"), ("start", "从哪开始")],
    "html": """
<h1>插件机制概览</h1>
<p class="lead">插件系统已经在应用里开放（入口：关于 → 快捷入口 → 插件中心）。设计目标是「能力上限极大、自由度最高」：除篡改宿主完整性的少数核心外，插件几乎能做子应用能做的一切。</p>

<h2 id="what">插件能做什么</h2>
<ul>
  <li>在首页多出工具卡（点开是插件自己的网页，HTML/CSS/JS/WebGL 全开放）。</li>
  <li>在在线工具里多出站点；在插件中心提供主题包；附带任意内容包数据。</li>
  <li>用 <code>window.AFFPlugin</code> 调宿主 40+ 能力：文件、网络、剪贴板、通知、确认框、宿主工具、设备信息、插件数据目录等。</li>
  <li>带 <code>dex/so</code> 的原生插件在独立 <code>:plugin</code> 进程运行，可提交后台任务、注册定时任务、接收启动事件。</li>
  <li>CSS/JS 注入全部 WebView 页面；主题包全局生效；元数据覆盖可改宿主条目标题与描述。</li>
</ul>

<h2 id="kinds">扩展形态</h2>
<div class="table-wrap"><table>
<thead><tr><th>形态</th><th>在清单里写</th><th>效果</th></tr></thead>
<tbody>
<tr><td>网页功能</td><td><code>contributes.tools</code></td><td>首页工具卡 + 关于页快捷入口；点开进入插件页（带来源条）</td></tr>
<tr><td>站点合集</td><td><code>contributes.sites</code></td><td>在线工具列表新增站点</td></tr>
<tr><td>主题包</td><td><code>contributes.theme</code></td><td>插件中心选择后<b>全局生效</b>：色板、圆角、间距、字体、玻璃、卡片样式</td></tr>
<tr><td>内容包</td><td><code>contributes.content</code></td><td>数据文件供插件读取（<code>pluginReadFile</code>）</td></tr>
<tr><td>页面注入</td><td><code>contributes.inject</code></td><td>CSS / JS 注入插件页与 16 个宿主 WebView 页（<code>web:*</code>）</td></tr>
<tr><td>元数据覆盖</td><td><code>contributes.overrides</code></td><td>覆盖内置/插件条目的标题与描述</td></tr>
<tr><td>原生能力</td><td><code>native</code> + dex/so</td><td>独立进程执行；可接后台任务、定时任务、启动钩子、插件互调</td></tr>
</tbody>
</table></div>

<h2 id="how">安装与运行模型</h2>
<ol class="steps">
  <li><b>安装</b>：在插件中心点「导入插件（.zip）」，选包后做 sha256、敏感符号静态扫描、解压校验，通过才落盘。</li>
  <li><b>运行（网页插件）</b>：主进程插件页用 WebView 加载 <code>file://</code> 入口页，通过 <code>window.AFFPlugin</code> 调用宿主能力。</li>
  <li><b>运行（原生插件）</b>：在独立 <code>:plugin</code> 进程里加载 dex/so，宿主用 AIDL 调用；插件崩溃不影响主应用。</li>
  <li><b>管控</b>：插件系统可被云端关闭、单插件可被云端停用、命中的插件会被远程下架清理。</li>
</ol>

<h2 id="freedom">最高自由度能力矩阵</h2>
<div class="table-wrap"><table>
<thead><tr><th>能力面</th><th>插件能做什么</th></tr></thead>
<tbody>
<tr><td>自定义界面</td><td>任意 HTML/CSS/JS：ES module、localStorage、WebGL、Canvas、音视频，file:// 全权限加载</td></tr>
<tr><td>宿主能力桥</td><td><code>window.AFFPlugin</code> 40+ 方法：存储、文件读写、HTTP(S)、请求头、剪贴板、通知、确认框、宿主工具、插件互调、设备信息、振动、打开链接、主题</td></tr>
<tr><td>原生代码</td><td>任意 dex + so（JNI/OpenCV/FFmpeg/自研引擎），独立进程，AIDL 调用，单次 300 秒</td></tr>
<tr><td>后台与定时</td><td>任务中心提交（进度/结果/取消/通知）；定时任务最小 15 分钟，开机自动重排；启动事件 <code>event:app_start</code></td></tr>
<tr><td>注入宿主页面</td><td>CSS/JS 注入插件页 + 全部 16 个内置 WebView 宿主页（在线工具、Blockbench、OpenCut、皮肤工作室、粒子、蓝图等）</td></tr>
<tr><td>改宿主外观</td><td>主题包全局覆盖：色板、圆角、间距、字体、字号、玻璃、卡片样式、图标着色</td></tr>
<tr><td>改宿主条目</td><td><code>overrides</code> 覆盖标题与描述（云控优先级更高）</td></tr>
<tr><td>联动宿主功能</td><td><code>hostTools()</code> 查询宿主可用功能；<code>openTool(key, extras)</code> 直接打开并传参</td></tr>
<tr><td>插件互调</td><td><code>callPlugin(id, method, args)</code> 经宿主中转调用其它插件原生入口</td></tr>
<tr><td>自由数据与文件</td><td>插件专属数据目录可建子目录、读写、列目录、删除（64MB/文件）；SAF 选文件 64MB；写公共下载目录（含子目录）64MB</td></tr>
<tr><td>自由网络</td><td><code>fetch</code> / <code>fetchWithHeaders</code>：http/https 均可、自定义请求头、响应 64MB</td></tr>
</tbody>
</table></div>

<h2 id="boundary">仍然保留的硬边界</h2>
<ul>
  <li><b>不能碰宿主核心</b>：插件（含原生 dex）引用云控、更新闸门、签名伪装、解密核心的符号会被静态扫描直接拒装；即使漏了，运行时类加载器也会拒绝加载宿主包。</li>
  <li><b>权限透明</b>：清单声明权限，能力桥每次调用复核；未声明的能力返回 <code>PERM_DENIED</code>。</li>
  <li><b>不绕过签名与更新</b>：插件不能修改 APK 签名、更新策略与更新闸门。</li>
  <li><b>可停用可卸载</b>：停用后入口消失；卸载会清掉插件数据、定时任务与偏好。</li>
</ul>

<h2 id="limits">数值上限</h2>
<ul>
  <li>包 2 GB、解压后 4 GB、20 万个文件；最多安装 500 个插件。</li>
  <li>单次传输 64 MB；原生调用单次 300 秒（连接 30 秒）；通知每日 2000 条；定时最小 15 分钟；任务中心全局并发 2。</li>
  <li>原生 ABI 不设白名单（由插件自带 so 与设备实际 ABI 决定）；插件专属数据目录不设总配额。</li>
</ul>

<h2 id="start">从哪开始</h2>
<ul>
  <li>照着 <a href="manifest.html">插件清单规范</a> 写 <code>manifest.json</code>。</li>
  <li>能力接口见 <a href="api.html">插件 API 参考</a>；生命周期与权限见 <a href="lifecycle.html">生命周期与权限</a>。</li>
  <li>打包和导入见 <a href="publish.html">打包与发布</a>；示例包在仓库的 <code>plugin-sample/</code>，成品 zip 在 <code>产物/plugin-sample-fourinone.zip</code>。</li>
  <li>有问题发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ul>
""",
}
PAGES["plugin/manifest.html"] = {
    "title": "插件清单规范",
    "desc": "manifest.json 的字段说明、示例与实际校验规则（当前版本已实现）。",
    "plain": "清单就是插件的身份证：写明它是谁、入口在哪、要什么权限、往工具箱里加什么。",
    "toc": [("what", "清单是什么"), ("fields", "字段说明"), ("example", "完整示例"), ("rules", "校验与上限"), ("contrib", "contributes 可写什么")],
    "html": """
<h1>插件清单规范</h1>
<p class="lead">插件根目录必须有一个 <code>manifest.json</code>。宿主先解析并校验清单，通过才允许安装。</p>

<h2 id="what">清单是什么</h2>
<p>每个 zip 的根目录放一个 <code>manifest.json</code>（UTF-8 JSON）。<code>entry</code>、<code>icon</code>、<code>contributes.*.file</code> 等路径都相对插件根目录，最终必须能对应到包里的真实文件。</p>

<h2 id="fields">字段说明</h2>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>必填</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>id</code></td><td>是</td><td>小写字母 / 数字 / 点，如 <code>com.example.skinhelper</code>。不能以 <code>plugin_</code> 开头，不能与内置功能 key 冲突</td></tr>
<tr><td><code>name</code></td><td>是</td><td>显示名</td></tr>
<tr><td><code>version</code></td><td>是</td><td>数字版本，如 <code>1.0</code> 或 <code>1.0.0</code>；同 id 只允许升或相同，降级要强制</td></tr>
<tr><td><code>apiVersion</code></td><td>否</td><td>默认 1；高于应用支持的值会被拒装</td></tr>
<tr><td><code>minAppVersion</code></td><td>否</td><td>最低应用 versionCode（预留字段，当前仅保存）</td></tr>
<tr><td><code>entry</code></td><td>是</td><td>入口 HTML，如 <code>assets/index.html</code></td></tr>
<tr><td><code>icon</code></td><td>否</td><td>图标路径；写了就必须存在</td></tr>
<tr><td><code>description</code></td><td>否</td><td>一句话说明</td></tr>
<tr><td><code>author</code></td><td>否</td><td><code>{"name":"作者","homepage":"https://..."}</code></td></tr>
<tr><td><code>permissions</code></td><td>否</td><td>能力声明，见 <a href="api.html">API</a> 与 <a href="lifecycle.html">权限</a></td></tr>
<tr><td><code>native</code></td><td>否</td><td><code>{"service":"插件入口类","libs":["libs/libx.so"],"abi":["arm64-v8a"]}</code>；ABI 不设白名单</td></tr>
<tr><td><code>screenOrientation</code></td><td>否</td><td><code>auto</code>（默认）/ <code>portrait</code> / <code>landscape</code></td></tr>
<tr><td><code>hideSourceBar</code></td><td>否</td><td>默认 false；true 时插件页不显示来源条</td></tr>
<tr><td><code>depends</code></td><td>否</td><td>依赖声明（当前仅保存，不做依赖检查）</td></tr>
<tr><td><code>contributes</code></td><td>否</td><td>贡献内容：tools / sites / theme / content / inject / overrides</td></tr>
</tbody>
</table></div>

<h2 id="example">完整示例</h2>
<pre><code>{
  "id": "com.example.skinhelper",
  "name": "皮肤助手",
  "version": "1.0.0",
  "apiVersion": 1,
  "entry": "assets/index.html",
  "description": "在手机上快速调整皮肤配色并导出 PNG",
  "author": { "name": "示例作者", "homepage": "https://example.com" },
  "permissions": ["storage.read", "storage.write", "share", "clipboard", "notify", "network"],
  "screenOrientation": "auto",
  "contributes": {
    "tools": [{ "key": "skinedit", "title": "皮肤助手", "desc": "改配色并导出" }],
    "sites": [{ "title": "某素材站", "desc": "...", "url": "https://...", "cat": "w_sinc" }],
    "theme": { "file": "themes/seed.json", "name": "示例主题" },
    "content": [{ "key": "tutorial", "title": "教程合集", "file": "data/tutorial.json" }],
    "overrides": [{ "target": "save-to-model", "title": "存档转模型（增强）", "desc": "由插件补充说明" }],
    "inject": [{ "pages": ["plugin", "web:*"], "css": "inject/a.css", "js": "inject/a.js" }]
  }
}</code></pre>

<h2 id="rules">校验与上限</h2>
<ul>
  <li><code>id</code> 不匹配规则、<code>name</code> 空、<code>version</code> 不是数字版本 → 拒装并提示具体原因。</li>
  <li><code>entry</code> 不能是绝对路径或含 <code>..</code>；包内必须存在该文件。</li>
  <li><code>native.service</code> 不能以 <code>com.mineways.</code> 开头；<code>native.abi</code> 不限制（按声明与设备实际 ABI 加载）。</li>
  <li>包大小 ≤ 2 GB、文件数 ≤ 200000、解压后总量 ≤ 4 GB；含 <code>..</code> 或绝对路径的条目（zip slip）→ 拒装。</li>
  <li>最多安装 500 个插件；同 id 降级需要强制覆盖。</li>
</ul>

<h2 id="contrib">contributes 可写什么</h2>
<div class="table-wrap"><table>
<thead><tr><th>键</th><th>结构</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>tools</code></td><td><code>[{key,title,desc}]</code></td><td>生成网页功能入口，点开进入插件页</td></tr>
<tr><td><code>sites</code></td><td><code>[{title,desc,url,cat}]</code></td><td>在线工具站点；<code>cat</code> 缺省 <code>w_sinc</code></td></tr>
<tr><td><code>theme</code></td><td><code>{file,name}</code></td><td>主题包 JSON；选中后全局生效（色板/圆角/间距/字体/字号/玻璃/卡片样式）</td></tr>
<tr><td><code>content</code></td><td><code>[{key,title,file}]</code></td><td>内容包文件，插件用 <code>pluginReadFile</code> 读取</td></tr>
<tr><td><code>overrides</code></td><td><code>[{target,title,desc}]</code></td><td>覆盖内置/插件条目的标题与描述（云控优先级更高）</td></tr>
<tr><td><code>inject</code></td><td><code>[{pages,css,js}]</code></td><td>注入页面；<code>pages</code> 可用 <code>["plugin"]</code>、<code>["web:*"]</code>、<code>["*"]</code>、<code>["web:blockbench"]</code> 等；单文件 ≤ 8MB</td></tr>
</tbody>
</table></div>
""",
}
PAGES["plugin/lifecycle.html"] = {
    "title": "生命周期与权限",
    "desc": "插件从导入、校验、安装、启停、运行到卸载的完整流程，以及权限模型、后台任务、定时任务与崩溃兜底。",
    "toc": [("install", "安装流水线"), ("enable", "启停与开关"), ("run", "运行与进程"), ("bg", "后台任务、定时与事件"), ("crash", "崩溃兜底"), ("remove", "卸载与清理"), ("perm", "权限模型")],
    "html": """
<h1>生命周期与权限</h1>
<p class="lead">插件的一生：选包 → 校验 → 安装 → 启停 → 运行 → 卸载。每一步失败都有明确提示。</p>

<h2 id="install">安装流水线</h2>
<ol class="steps">
  <li>插件中心点「导入插件（.zip）」，系统文件选择器选包。</li>
  <li>把包复制到缓存并限制 ≤ 2 GB，计算 SHA-256。</li>
  <li>静态扫描包内 dex / so（单文件 ≤ 256 MB，分块扫描）：命中宿主敏感符号（云控、更新闸门、签名、解密核心、危险反射等）直接拒装并列出命中项。</li>
  <li>读取根目录 <code>manifest.json</code> 并校验；检查版本（同 id 不允许降级，除非强制覆盖）。</li>
  <li>解压到临时目录：拒绝 <code>..</code> / 绝对路径（zip slip），限制 200000 文件 / 4 GB；确认 <code>entry</code>、<code>icon</code>、<code>native.libs</code> 存在。</li>
  <li>删旧目录后原子落位到 <code>files/plugins/&lt;id&gt;/</code>，写 <code>registry.json</code>；只保留最新版本。</li>
  <li>应用启动时清理 <code>.tmp_</code> 残留，兜底安装中断。</li>
</ol>

<h2 id="enable">启停与开关</h2>
<ul>
  <li><b>用户启停</b>：插件中心每条有「启用 / 停用」，停用后首页卡片、关于页入口、站点、注入、主题一并失效；重新启用恢复。</li>
  <li><b>云端开关</b>：插件系统总开关关闭时插件入口与插件中心全部消失；单插件也可被云端停用。</li>
  <li><b>远程下架</b>：云端黑名单命中的插件会被删除目录、清理数据与定时任务并记入本地黑名单，恢复后不会自动回来（管理页会留「已被云端下架」记录）。</li>
  <li><b>安装时清黑名单</b>：重新导入同一插件会解除它的本地黑名单。</li>
</ul>

<h2 id="run">运行与进程</h2>
<div class="table-wrap"><table>
<thead><tr><th>类型</th><th>进程</th><th>加载方式</th></tr></thead>
<tbody>
<tr><td>网页功能 / 站点 / 主题 / 内容包 / 注入</td><td>主进程</td><td>插件页 WebView 加载 <code>file://</code> 入口；能力经 <code>window.AFFPlugin</code></td></tr>
<tr><td>带 <code>native</code> 的插件</td><td><code>:plugin</code> 独立进程</td><td><code>PluginProcessService</code> 用受限 <code>DexClassLoader</code> 加载插件入口类，宿主 AIDL 调用</td></tr>
</tbody>
</table></div>
<p>原生入口类需提供 <code>public static String invoke(String method, String args)</code>，单次调用超时 300 秒（连接等待 30 秒）；崩溃只影响 <code>:plugin</code> 进程。原生库按 manifest <code>native.libs</code> 声明，ABI 不设白名单。</p>

<h2 id="bg">后台任务、定时与事件</h2>
<ul>
  <li><b>后台任务</b>：插件调用 <code>submitJob(title, method, args)</code> 提交任务中心，执行时在后台线程调用原生入口；进度/结果/取消/完成通知走任务中心统一体系；单次 300 秒。</li>
  <li><b>定时任务</b>：<code>schedule(intervalMin, method, args)</code> 注册，最小 15 分钟；AlarmManager 到点在后台调用原生入口；开机与覆盖安装后自动重排；卸载/停用自动清理。用 <code>unschedule(id)</code> 取消。</li>
  <li><b>启动事件</b>：应用启动时向所有已启用且带原生入口的插件异步派发 <code>invoke("event:app_start", "")</code>，每个插件独立线程，不阻塞启动。</li>
</ul>

<h2 id="crash">崩溃兜底</h2>
<ul>
  <li>同一插件 5 分钟内崩溃 3 次 → 自动停用，管理页显示「反复崩溃已自动停用」，可手动重新启用并清零计数。</li>
  <li>插件页加载失败也会记一次失败。</li>
  <li>注入连续失败 3 次 → 只熔断这条注入，插件其余功能仍可用。</li>
</ul>

<h2 id="remove">卸载与清理</h2>
<ul>
  <li>插件中心点「卸载」并确认：删除插件目录、注册表记录、定时任务、插件数据目录（<code>files/plugin_data/&lt;flagId&gt;/</code>）与插件自己的偏好数据（<code>aff_plugin_&lt;id&gt;</code>）。</li>
  <li>卸载不影响主应用与其他插件；写进公共下载目录的文件不自动删除。</li>
</ul>

<h2 id="perm">权限模型</h2>
<p>清单 <code>permissions</code> 声明后，页面里的每次能力调用都会再复核一次；未声明返回 <code>PERM_DENIED</code>。基础能力（存储、主题、确认框、宿主工具、任务/定时、插件数据目录等）无需权限。</p>
<div class="table-wrap"><table>
<thead><tr><th>权限</th><th>对应能力</th></tr></thead>
<tbody>
<tr><td>（无需）</td><td><code>getInfo</code>、<code>theme</code>、<code>storageGet/Set/Remove</code>、<code>toast</code>、<code>log</code>、<code>confirm</code>、<code>cloudGet</code>、<code>hostTools</code>、<code>openTool</code>、<code>callPlugin</code>、<code>deviceInfo</code>、<code>vibrate</code>、<code>openUrl</code>、<code>submitJob</code>、<code>schedule</code>、<code>unschedule</code>、<code>pluginReadFile/WriteFile/ListFiles/DeleteFile</code></td></tr>
<tr><td><code>storage.read</code></td><td><code>pickFile</code>（系统选择器选文件，读入 ≤ 64MB）</td></tr>
<tr><td><code>storage.write</code></td><td><code>saveFile</code>（写入 <code>Download/MinewaysMobile/插件/插件名/</code>，支持子目录，单次 ≤ 64MB）</td></tr>
<tr><td><code>share</code></td><td><code>share</code>（系统分享文本）</td></tr>
<tr><td><code>clipboard</code></td><td><code>copy</code> / <code>clipboardGet</code>（写/读剪贴板）</td></tr>
<tr><td><code>notify</code></td><td><code>notify</code>（独立通知渠道，每日最多 2000 条）</td></tr>
<tr><td><code>network</code></td><td><code>fetch</code> / <code>fetchWithHeaders</code>（宿主代理转发，http/https 均可，单次 ≤ 64MB）</td></tr>
</tbody>
</table></div>
""",
}
PAGES["plugin/api.html"] = {
    "title": "插件 API 参考",
    "desc": "插件页可用的 window.AFFPlugin 全量能力：信息、存储、文件、分享、通知、网络、确认框、后台任务、定时任务、宿主工具、插件互调、设备信息与云控读取。",
    "toc": [("init", "怎么用"), ("basic", "基础信息与存储"), ("device", "文件 / 分享 / 通知 / 系统"), ("net", "网络"), ("host", "宿主能力与插件互调"), ("jobs", "后台任务与定时"), ("files", "插件专属数据目录"), ("cloud", "云控读取"), ("native", "原生插件入口"), ("limits", "带上限与限制")],
    "html": """
<h1>插件 API 参考</h1>
<p class="lead">插件页里用 <code>window.AFFPlugin</code> 调宿主能力。所有方法同步返回（JS 桥线程执行），失败返回错误码 JSON。</p>

<h2 id="init">怎么用</h2>
<pre><code>var info = JSON.parse(window.AFFPlugin.getInfo());
window.AFFPlugin.storageSet('note', 'hello');
window.AFFPlugin.toast('已保存');
var tools = JSON.parse(window.AFFPlugin.hostTools());</code></pre>
<p>页面还会收到宿主推送的 <code>window.__AFF_THEME__ = {dark:true, accent:'#rrggbb'}</code>，可在自己的页面里跟随深浅色。</p>

<h2 id="basic">基础信息与存储</h2>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>getInfo()</code></td><td>无</td><td>返回 JSON 字符串：<code>{ok,id,name,version,theme}</code></td></tr>
<tr><td><code>theme()</code></td><td>无</td><td>返回当前主题：<code>{dark,accent,text,bg}</code>；选了主题包时 accent 用主题色并带 <code>pluginTheme</code></td></tr>
<tr><td><code>storageGet(key)</code></td><td>无</td><td>返回 JSON 字符串：<code>{ok,value}</code>（不存在时 value 为 null）</td></tr>
<tr><td><code>storageSet(key, value)</code></td><td>无</td><td>写入插件自己的偏好（<code>aff_plugin_&lt;id&gt;</code>），返回 boolean</td></tr>
<tr><td><code>storageRemove(key)</code></td><td>无</td><td>删除一个键，返回 boolean</td></tr>
<tr><td><code>toast(msg)</code></td><td>无</td><td>宿主风格提示</td></tr>
<tr><td><code>confirm(title, message)</code></td><td>无</td><td>宿主风格确认框，同步返回 <code>{"ok":true,"value":true|false}</code>（最长等 600 秒）</td></tr>
<tr><td><code>log(msg)</code></td><td>无</td><td>写 logcat，tag 为 <code>MwPlugin:&lt;id&gt;</code></td></tr>
</tbody>
</table></div>

<h2 id="device">文件 / 分享 / 通知 / 系统</h2>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>pickFile(mime)</code></td><td><code>storage.read</code></td><td>系统文件选择器；返回 <code>{ok,name,size,base64}</code>（≤ 64MB，等待最长 600 秒）；取消返回 <code>{"ok":false,"code":"CANCELLED"}</code></td></tr>
<tr><td><code>saveFile(name, base64)</code></td><td><code>storage.write</code></td><td>写 <code>Download/MinewaysMobile/插件/&lt;插件名&gt;/name</code>，<b>name 可带子目录</b>（如 <code>tex/a.png</code>），≤ 64MB；返回 <code>{ok,path,size}</code></td></tr>
<tr><td><code>share(text)</code></td><td><code>share</code></td><td>系统分享文本，返回 boolean</td></tr>
<tr><td><code>copy(text)</code></td><td><code>clipboard</code></td><td>写入剪贴板，返回 boolean</td></tr>
<tr><td><code>clipboardGet()</code></td><td><code>clipboard</code></td><td>读取剪贴板文本（无内容返回空串）</td></tr>
<tr><td><code>notify(title, body)</code></td><td><code>notify</code></td><td>独立通知渠道 <code>plugin_&lt;id&gt;</code>；每日最多 2000 条，超出返回 false</td></tr>
<tr><td><code>vibrate(ms)</code></td><td>无</td><td>振动 1–5000 毫秒，返回 boolean</td></tr>
<tr><td><code>openUrl(url)</code></td><td>无</td><td>用系统浏览器打开 http/https/mailto/tel，返回 boolean</td></tr>
<tr><td><code>deviceInfo()</code></td><td>无</td><td>返回 <code>{ok,model,brand,manufacturer,sdk,release,abis,versionName,versionCode,package,dark}</code></td></tr>
</tbody>
</table></div>

<h2 id="net">网络</h2>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>fetch(url, method, body)</code></td><td><code>network</code></td><td>宿主代理转发，<b>http/https 均可</b>；连接 30 秒、读取 120 秒；响应 ≤ 64MB。返回 <code>{ok,status,body}</code>；错误返回 <code>{"ok":false,"code":"NETWORK"|"TOO_LARGE"|"ONLY_HTTP"}</code></td></tr>
<tr><td><code>fetchWithHeaders(url, method, body, headersJson)</code></td><td><code>network</code></td><td>同上，追加自定义请求头，例如 <code>{"Authorization":"Bearer x","X-Api-Key":"..."}</code></td></tr>
</tbody>
</table></div>

<h2 id="host">宿主能力与插件互调</h2>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>hostTools()</code></td><td>无</td><td>列出宿主当前可用本地功能：<code>{ok,tools:[{key,title,desc,flag}]}</code></td></tr>
<tr><td><code>openTool(key, argsJson)</code></td><td>无</td><td>打开宿主本地功能；<code>argsJson</code> 作为 Intent extras 合并。返回 <code>{ok}</code> 或 <code>NOT_FOUND / DISABLED</code></td></tr>
<tr><td><code>callPlugin(pluginId, method, args)</code></td><td>无</td><td>经宿主中转调用其它插件的原生入口，返回其字符串结果</td></tr>
</tbody>
</table></div>

<h2 id="jobs">后台任务与定时</h2>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>submitJob(title, method, args)</code></td><td>无</td><td>提交任务中心；后台调用原生入口，单次 300 秒；返回 <code>{ok,id}</code> 或 <code>NO_NATIVE / JOB_DENIED</code></td></tr>
<tr><td><code>schedule(intervalMin, method, args)</code></td><td>无</td><td>注册定时任务（最小 15 分钟，开机重排）；返回 <code>{ok,id}</code> 或 <code>NO_NATIVE</code></td></tr>
<tr><td><code>unschedule(id)</code></td><td>无</td><td>取消定时任务，返回 boolean</td></tr>
</tbody>
</table></div>

<h2 id="files">插件专属数据目录</h2>
<p>位置 <code>Android/data/com.mineways/files/plugin_data/&lt;flagId&gt;/</code>，无需权限，可建子目录，单文件 ≤ 64MB，不设总配额。</p>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>pluginWriteFile(relPath, base64)</code></td><td>写入文件（自动建父目录）；返回 <code>{ok,size}</code></td></tr>
<tr><td><code>pluginReadFile(relPath)</code></td><td>读取文件；返回 <code>{ok,size,base64}</code> 或 <code>NOT_FOUND / TOO_LARGE</code></td></tr>
<tr><td><code>pluginListFiles()</code></td><td>递归列出文件：<code>{ok,files:[{path,size}]}</code>（最多 5000 条）</td></tr>
<tr><td><code>pluginDeleteFile(relPath)</code></td><td>删除文件或目录，返回 boolean</td></tr>
</tbody>
</table></div>

<h2 id="cloud">云控读取</h2>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>cloudGet(key)</code></td><td>只允许读取 <code>plugin_&lt;flagId&gt;_*</code> 前缀的键（<code>flagId</code> 是 id 把非字母数字换成下划线），否则返回 <code>{"ok":false,"code":"PERM_DENIED"}</code>；读到空返回空串</td></tr>
</tbody>
</table></div>

<h2 id="native">原生插件入口</h2>
<pre><code>package com.example.nativeplug;
public final class Entry {
    // 宿主在 :plugin 进程里反射调用；method/args 由宿主侧传入
    public static String invoke(String method, String args) {
        if ("ping".equals(method)) return "pong";
        if ("event:app_start".equals(method)) { /* 应用启动钩子 */ return "ok"; }
        return "";
    }
}</code></pre>
<ul>
  <li>清单里写 <code>native.service</code> 为该类全名，dex 放在插件根目录（<code>classes.dex</code> 或 <code>plugin.dex</code>），so 放 <code>libs/</code> 并在 <code>native.libs</code> 声明。</li>
  <li>类加载器拒绝 <code>com.mineways.*</code> 宿主包；只允许加载插件自己目录下的 so。</li>
  <li>入口类也可响应事件：<code>event:app_start</code>（应用启动）、任务与定时调用的自定义 <code>method</code>。</li>
</ul>

<h2 id="limits">带上限与限制</h2>
<ul>
  <li>单次传输 ≤ 64MB；<code>fetch</code> 支持 http/https，单次响应 ≤ 64MB；通知每日 2000 条。</li>
  <li>原生调用单次超时 300 秒（连接 30 秒）；崩溃 5 分钟内 3 次自动停用。</li>
  <li>桥方法都在后台线程同步执行，不要在页面里并发狂调；<code>confirm</code> / <code>pickFile</code> 会阻塞等待用户操作。</li>
</ul>
""",
}
PAGES["plugin/publish.html"] = {
    "title": "打包与发布",
    "desc": "插件 zip 的目录结构、示例包位置、打包步骤、导入方法与版本规则。",
    "toc": [("layout", "目录结构"), ("sample", "示例包"), ("zip", "打包步骤"), ("install", "导入到手机"), ("version", "版本与更新"), ("share", "分发与反馈")],
    "html": """
<h1>打包与发布</h1>
<p class="lead">插件就是一个 zip：根目录放 <code>manifest.json</code>，其余资源按清单里写的路径摆放。</p>

<h2 id="layout">目录结构</h2>
<pre><code>my-plugin.zip
├─ manifest.json           # 根目录必须有
├─ assets/
│  └─ index.html           # entry 指向它
├─ themes/
│  └─ seed.json            # 可选：主题包
├─ data/
│  └─ tutorial.json        # 可选：内容包
├─ inject/
│  ├─ a.css                # 可选：注入
│  └─ a.js
├─ classes.dex             # 可选：原生插件
└─ libs/libcore.so         # 可选：原生 so（ABI 不限）</code></pre>

<h2 id="sample">示例包</h2>
<ul>
  <li>应用仓库里的 <code>plugin-sample/</code> 是源码目录；打包好的四合一示例在 <code>产物/plugin-sample-fourinone.zip</code>。</li>
  <li>它同时演示：一个网页工具（示例工具）、一个站点、一个主题（示例主题）、一个内容包，以及一条只作用于插件页的注入。</li>
  <li>可以直接导入手机看效果，再改成自己的；新能力（宿主工具、任务、定时、数据目录）按 <a href="api.html">API</a> 在页面脚本里调用即可。</li>
</ul>

<h2 id="zip">打包步骤</h2>
<ol class="steps">
  <li>新建一个文件夹，按上面的结构放 <code>manifest.json</code> 与资源。</li>
  <li>写清单：<code>id</code> 用反向域名；<code>entry</code> 指向入口 HTML；需要能力就在 <code>permissions</code> 里写。</li>
  <li>在文件夹<b>内部</b>全选所有文件与目录压缩成 zip（不要把外层文件夹一起压进去，<code>manifest.json</code> 必须在 zip 根目录）。</li>
  <li>可选自检：<code>python -c "import zipfile;print(zipfile.ZipFile('my-plugin.zip').namelist())"</code> 确认第一项是 <code>manifest.json</code>。</li>
</ol>

<h2 id="install">导入到手机</h2>
<ol class="steps">
  <li>把 zip 传到手机。</li>
  <li>应用：关于 → 快捷入口 → 插件中心 →「导入插件（.zip）」→ 选包。</li>
  <li>等待安装结果弹窗：成功会显示插件名与版本；失败会写明原因（如敏感符号拒装、zip slip、缺少入口）。</li>
  <li>导入后首页工具卡 / 在线工具站点 / 插件中心主题选项随即出现；带原生入口的插件还会收到 <code>event:app_start</code>。</li>
</ol>

<h2 id="version">版本与更新</h2>
<ul>
  <li>同 id 新版本直接导入即可覆盖安装（只保留最新版本目录）；降级需要强制覆盖（当前界面会提示「已有更高版本」）。</li>
  <li>升级会保留用户的启用状态与插件存储数据。</li>
  <li>每个插件包会记录 SHA-256，可在插件中心列表中核对版本信息。</li>
</ul>

<h2 id="share">分发与反馈</h2>
<ul>
  <li>没有插件商店：把 zip 放在你能控制的地方（网盘 / 聊天 / 仓库 Release），让用户手动导入。</li>
  <li>安装时提醒用户：只装可信来源的插件——插件页跑在 WebView 里，原生插件还有独立进程，恶意包能在自己范围内做它声明的事。</li>
  <li>需要反馈或申请收录：发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ul>
""",
}
PAGES["plugin/review.html"] = {
    "title": "安全与审核规范",
    "desc": "插件能碰什么、不能碰什么：静态扫描拒装规则、运行时类加载拦截、权限与注入约束，以及发布前自查清单。",
    "toc": [("scan", "静态扫描拒装"), ("runtime", "运行时拦截"), ("perm", "权限最小化"), ("inject", "注入注意"), ("check", "发布前自查")],
    "html": """
<h1>安全与审核规范</h1>
<p class="lead">插件系统在能力上给到最高自由度（网页、原生、注入、主题、后台、定时、宿主工具），只保留一条硬边界：不能篡改宿主完整性（云控、更新闸门、签名、解密核心）。</p>

<h2 id="scan">静态扫描拒装</h2>
<p>安装时扫描包内所有 dex / so 的字符串（单文件 ≤ 256MB，分块扫描），命中下列符号即拒装（并列出命中项）：</p>
<div class="table-wrap"><table>
<thead><tr><th>类别</th><th>命中示例</th></tr></thead>
<tbody>
<tr><td>云控</td><td><code>CloudFlags</code>、<code>FeatureCatalog</code>、<code>CloudCatalog</code>、<code>FeatureGate</code></td></tr>
<tr><td>更新闸门</td><td><code>UpdateGateActivity</code>、<code>UpdateState</code>、<code>policy.json</code>、<code>releases/latest</code></td></tr>
<tr><td>签名 / 组件开关</td><td><code>setComponentEnabledSetting</code>、<code>GET_SIGNATURES</code>、<code>PackageManager.getPackageInfo</code></td></tr>
<tr><td>宿主核心</td><td><code>MagicLoaderActivity</code>、<code>KgmCore</code>、<code>KgmStreamServer</code>、<code>NeteaseDecryptor</code>、<code>NeteaseSaveExporter</code>、<code>NeteaseWorldScanner</code>、<code>KugouSsa</code></td></tr>
<tr><td>危险反射 / 二次加载</td><td><code>java.lang.Runtime</code>、<code>DexClassLoader</code>、<code>PathClassLoader</code></td></tr>
</tbody>
</table></div>
<p>提示：插件里不要 <code>import</code> 宿主的任何类；需要宿主能力只能走 <code>window.AFFPlugin</code>（网页）或宿主 AIDL（原生）。</p>

<h2 id="runtime">运行时拦截</h2>
<ul>
  <li>原生插件在独立 <code>:plugin</code> 进程，用专用 <code>DexClassLoader</code>：<code>com.mineways.*</code> 一律加载不到。</li>
  <li>原生库只允许插件自己目录下的 <code>lib/</code>；ABI 不设白名单，由声明与设备决定。</li>
  <li>单次原生调用超时 300 秒；崩溃 5 分钟 3 次自动停用。</li>
</ul>

<h2 id="perm">权限最小化</h2>
<ul>
  <li>只声明真正用到的权限：不声明 <code>network</code> 就不能联网；不声明 <code>notify</code> 就不能发通知；不声明 <code>clipboard</code> 就不能读写剪贴板。</li>
  <li><code>storage.read</code> 只能通过系统选择器读用户主动选的文件；<code>storage.write</code> 只能写 <code>Download/MinewaysMobile/插件/插件名/</code>（可建子目录）。</li>
  <li><code>cloudGet</code> 只允许读自己前缀的云控键；插件专属数据目录只限自己目录内的路径（拒绝 <code>..</code> 越界）。</li>
</ul>

<h2 id="inject">注入注意</h2>
<ul>
  <li>注入作用于插件页与全部 16 个内置 WebView 宿主页（<code>pages</code> 写 <code>["plugin"]</code>、<code>["web:*"]</code>、<code>["*"]</code> 或具体 <code>["web:blockbench"]</code>）；单文件 ≤ 8MB。</li>
  <li>注入内容内联执行、不做哈希；同一注入连续失败 3 次会被熔断，不影响插件本体。</li>
  <li>不要用注入伪装宿主界面诱导用户点按；来源条默认显示，插件不应依赖隐藏来源条来误导。</li>
</ul>

<h2 id="check">发布前自查</h2>
<ol class="steps">
  <li>zip 根目录是 <code>manifest.json</code>，不是外层文件夹。</li>
  <li><code>id</code> 唯一且为小写反向域名；<code>version</code> 数字；<code>entry</code> 文件存在。</li>
  <li><code>permissions</code> 只列用到的；页面里每次调用都判断返回值的 <code>ok</code>。</li>
  <li>没有引用宿主类与敏感 API（原生插件尤其注意）。</li>
  <li>在真机上导入测试：工具卡、站点、主题、注入、宿主工具、任务/定时能工作；停用后入口消失；卸载后数据与定时任务清除。</li>
</ol>
""",
}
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
  <li><strong>做了什么</strong>在哪个页面、点了哪个按钮、之前选了什么文件。</li>
  <li><strong>看到了什么</strong>页面提示原文、报错文字，或者截图 / 录屏。</li>
  <li><strong>设备信息</strong>手机型号、系统版本、应用版本号（关于页顶部能看到）。</li>
  <li><strong>日志</strong>「关于 → 诊断与日志」复制的全量日志；导出 / 转换失败可以直接分享失败报告。</li>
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
    "desc": "安装包、更新、资源广场、开源商店与 Blender 环境下载慢或被限次时的具体做法：镜像链接、多线程下载器、校验大小与 SHA256。",
    "plain": "装包放在 GitHub 上，国内直连经常慢到断。这一页不只告诉你「换网络」：直接给你能点的镜像链接、能粘贴的下载器用法，以及下完怎么确认文件是完整的。",
    "chain": [
 [
  "下载完接着用",
  "安装包覆盖安装后，按「<a href=\"quickstart.html\">5 分钟上手</a>」跑一次导出，确认环境正常。"
 ],
 [
  "资源广场限次",
  "资源广场的下载与预览是分开计数的（默认每 60 分钟 3 次 / 10 次），规则见「<a href=\"t-plaza.html\">资源广场：找资源到用上</a>」。"
 ],
 [
  "失败反馈",
  "看「<a href=\"../local/system/log-diagnosis.html\">日志诊断</a>」取日志，或到「<a href=\"../errors/network.html\">网络与在线功能报错</a>」按现象查。"
 ]
],
    "toc": [("apk", "安装包 / 更新下载慢（最常见）"), ("why", "为什么这几步有用"), ("plaza", "资源广场：被限次怎么办"), ("big", "Blender 环境等大文件"), ("store", "开源商店 / GitHub 文件"), ("site", "在线工具站内下载"), ("still", "试完还不行")],
    "html": """
<h1>下载慢 / 下载失败怎么办</h1>
<p class="lead">先看你下的是哪一类。90% 的情况是「安装包 / 更新」走 GitHub 直链被限速——下面第一条就给完整的镜像链接，照着复制粘贴即可。</p>

<h2 id="apk">一、安装包 / 更新下载慢（最常见）</h2>
<p>更新弹窗里的「前往下载更新」会用系统浏览器打开 GitHub 直链。直连慢时，把链接换成镜像地址，或者用多线程下载器抓镜像地址。</p>
<h3>1. 直接复制下面的链接（以 5.61 为例）</h3>
<ul class="dl-links">
  <li><div class="dl-head"><span class="dl-name">镜像 1（优先）</span><a class="btn primary sm" href="https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk" target="_blank" rel="noopener">直接下载</a></div><code>https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk</code></li>
  <li><div class="dl-head"><span class="dl-name">镜像 2（备选）</span><a class="btn sm" href="https://ghproxy.net/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk" target="_blank" rel="noopener">直接下载</a></div><code>https://ghproxy.net/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk</code></li>
  <li><div class="dl-head"><span class="dl-name">GitHub 直连（原链接）</span><a class="btn sm" href="https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk" target="_blank" rel="noopener">直接下载</a></div><code>https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk</code></li>
</ul>
<p class="note">镜像规则就是「前缀 + 原链接」。以后出了新版本，把链接里的 <code>v5.61</code> 和 <code>AshenFlameFoundry-5.61.apk</code> 换成新版本号即可；也可以在 Release 页面复制新版链接后再加前缀。</p>

<h3>2. 用镜像链接下载</h3>
<ol class="steps">
  <li><strong>长按复制「镜像 1」的整段链接</strong>，粘到手机浏览器地址栏打开。能直接下就开始下；浏览器打不开页面时，看 <a href="{p}start/t-github-access.html">GitHub 访问不了</a>。</li>
  <li><strong>浏览器单线程慢 → 换下载器</strong>装一个支持多线程与断点续传的下载器（ADM、1DM、迅雷等），新建下载 → 粘贴镜像 1 的链接 → 线程数调到 8～16。</li>
  <li><strong>断了不用从头来</strong>镜像支持断点续传（HTTP Range），下载器里点「继续」会从断点接着下；浏览器下载失败则删掉重新开始。</li>
  <li><strong>下完核对大小</strong>文件应约 <b>209 MB</b>。偏小就是没下完，删掉重下。</li>
  <li><strong>覆盖安装</strong>点开 APK 直接安装。与旧版同签名，不用卸载，数据不丢。</li>
</ol>
<div class="callout"><b>5.61 安装包校验值</b><br>大小：<code>209 MB</code>　SHA256：<code>c38400f51dcdd56e5ba471a58de0f988020b9dec3a03e31c9576f80cac3ad65b</code><br>用 MT 管理器 / 文件管理器长按文件看大小；MT 管理器还能点「文件校验 → SHA256」比对，一致说明文件完整。</div>

<h3>3. 对照处理</h3>
<div class="table-wrap"><table>
<thead><tr><th>你遇到的情况</th><th>直接这样做</th></tr></thead>
<tbody>
<tr><td>浏览器里进度一直是 0 / 几 KB 每秒</td><td>换成镜像 1 的链接；或把链接交给多线程下载器</td></tr>
<tr><td>下到一半断了</td><td>下载器里点继续（断点续传）；浏览器则重下镜像 1</td></tr>
<tr><td>下完提示「解析包错误」</td><td>看大小是否 209 MB；偏小删掉重下。仍不行见 <a href="{p}start/t-install-fail.html">安装失败</a></td></tr>
<tr><td>镜像 1 也慢</td><td>换镜像 2；或切 Wi‑Fi / 流量后再试；隔几分钟重试</td></tr>
<tr><td>手机空间不够</td><td>先清出 1 GB 以上空间（见 <a href="{p}start/t-free-space.html">空间不足</a>），安装包 + 解压安装约需 500 MB</td></tr>
</tbody>
</table></div>

<h2 id="why">为什么这几步有用</h2>
<ul>
  <li><b>直连慢</b>安装包在 GitHub Release 上，国内网络到 GitHub 的线路经常被限速或断开。</li>
  <li><b>镜像前缀</b>把请求交给第三方中转服务器，它从 GitHub 取文件再转发给你，绕开你到 GitHub 的慢线路。镜像服务器也有限速，所以慢时换一个前缀。</li>
  <li><b>多线程下载器</b>镜像支持分段请求（返回 206），下载器可以同时开多个连接分段拉取，总速度通常比浏览器单连接高；断开后还能只补没下完的那段。</li>
  <li><b>核对大小 / SHA256</b>确认下到的是完整、未被篡改的安装包，避免「安装包解析错误」白忙一场。</li>
</ul>

<h2 id="plaza">二、资源广场：下载慢 / 被限次</h2>
<p>资源广场的下载和预览<strong>分开计数</strong>，计数只存在你的手机上，按「同一设备」和「同一公网 IP」各算一份（默认每 60 分钟：下载 3 次、预览 10 次，以提示里的数字为准）。</p>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>原因</th><th>直接这样做</th></tr></thead>
<tbody>
<tr><td>「下载次数已达上限（每 N 分钟 N 次）」</td><td>本设备或本公网 IP 在窗口内下载次数用完了</td><td>看提示里的 N 分钟：从第一次下载算起，到点自动恢复，<b>不用清数据也不用重装</b>。换 Wi‑Fi / 流量没用，同 IP 一样计数。</td></tr>
<tr><td>「预览次数已达上限」</td><td>预览单独计数（默认 10 次 / 小时）</td><td>等提示里的窗口过去；下次先看资源详情与文件大小，确定要下再点预览。</td></tr>
<tr><td>下载中卡住 / 很慢</td><td>当前源线路差</td><td>点「重试」一次；应用会在直连和镜像间切换；换个网络通常更快。</td></tr>
<tr><td>下载失败</td><td>空间不足、线路断开或文件没下完</td><td>看剩余空间；对照资源详情写的大小检查下载文件是否完整；重试一次。</td></tr>
</tbody>
</table></div>
<div class="callout"><b>省次数的做法</b>：先用预览或详情页看文件大小、作者说明，确认要了再点「下载」；预览的次数和下载互不影响。</div>

<h2 id="big">三、Blender 环境等大文件</h2>
<p>这类文件走应用内自带的下载器：同时探测多个镜像、分段并行下载、校验文件哈希，断网后重新点会从断点继续。</p>
<ol class="steps">
  <li>在下载页点「安装环境」后保持应用在前台，别锁屏放后台太久。</li>
  <li>很慢或提示「安装失败（镜像不通？）」：点页面上的「<b>镜像设置</b>」，换一组源再装。默认 Blender 走南京大学 / 清华源，Debian 依赖走阿里 / 中科大源，可以改成其中另一个。</li>
  <li>确认剩余空间：环境 + 依赖要 1 GB 以上。</li>
</ol>

<h2 id="store">四、开源商店 / GitHub 文件</h2>
<ul>
  <li><b>开源商店加载失败 / 限流</b>它直接读 GitHub 公开接口，匿名每个 IP 每小时只有 60 次。换一个网络（Wi‑Fi ⇄ 流量会换公网 IP，额度重置），或直接用浏览器打开对应项目的 <code>Releases</code> 页面下 APK。</li>
  <li><b>GitHub 页面打不开</b>在地址前加镜像前缀，如 <code>https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry</code>。仓库里的文本文件（如 policy.json）也可以用 jsDelivr，但它<b>不能</b>下 Release 附件。</li>
</ul>

<h2 id="site">五、在线工具站内下载</h2>
<ul>
  <li>在线工具里的下载由那个网站自己提供，和工具箱无关：慢或失败时换网络重试，或回到 <a href="{p}online/index.html">在线工具</a> 换一个同类站点。</li>
  <li>站点要求登录 / 验证码时按站点提示走；文件下完后回到对应本地功能继续处理。</li>
</ul>

<h2 id="still">六、试完还不行</h2>
<ul>
  <li>测一下别的应用下载是否也慢：都慢就是当前宽带 / 流量线路的问题，换网络或隔一会儿再试。</li>
  <li>把「下载的是什么、用的哪个链接、卡在哪一步、提示原文」发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
  <li>也不要装来路不明的「加速器」「破解工具」；不要因为更新下载失败就卸载重装（会清掉应用数据）。</li>
</ul>
""",
}

PAGES["start/t-github-access.html"] = {
    "title": "GitHub 访问不了怎么办",
    "desc": "手机打不开 GitHub 时，哪些功能照常可用、下载安装包的具体镜像链接、浏览器打不开的逐步做法。",
    "plain": "GitHub 是放安装包和源码的国外网站，国内网络有时打不开。打不开时不用折腾手机：看下面那张表，大部分功能本来就有兜底，只有下载安装包需要换个镜像链接。",
    "chain": [
 [
  "离线功能照常用",
  "导出、转换、建模、修图、剪辑、本地播放器都不依赖 GitHub；只有下载安装包与在线目录需要换线路。"
 ],
 [
  "下载走镜像",
  "安装包镜像直链在「<a href=\"t-slow-download.html\">下载慢 / 下载失败</a>」里，能点、能复制。"
 ],
 [
  "投稿不用 GitHub",
  "投稿资源、推荐网站直接发邮件，见「<a href=\"../advanced/publish-resource.html\">上架资源</a>」与「<a href=\"../advanced/submit-site.html\">推荐收录在线网站</a>」。"
 ]
],
    "toc": [("what", "先确认：哪件事做不了"), ("apk", "要下载安装包"), ("browser", "浏览器打不开 GitHub 页面"), ("affect", "哪些功能不受影响"), ("dont", "不要做的事"), ("still", "还是不行")],
    "html": """
<h1>GitHub 访问不了怎么办</h1>
<p class="lead">打不开 GitHub 不影响离线功能，也不影响应用启动。真正需要处理的只有两件事：下载安装包、在浏览器里看 GitHub 页面。</p>

<h2 id="what">先确认：哪件事做不了</h2>
<div class="table-wrap"><table>
<thead><tr><th>你想做的事</th><th>要处理吗</th><th>直接这样做</th></tr></thead>
<tbody>
<tr><td>下载 / 更新安装包</td><td><b>要</b></td><td>用镜像链接下载，见下一节</td></tr>
<tr><td>看更新说明、公告</td><td>不用</td><td>应用内照常显示；失败时用缓存或仓库里的静态配置兜底</td></tr>
<tr><td>逛资源广场</td><td>不用</td><td>目录有镜像与快照兜底，下载会自动在直连和镜像间切换</td></tr>
<tr><td>开源商店</td><td>偶尔</td><td>接口限流时换网络；或在浏览器打开项目 Releases 页下载</td></tr>
<tr><td>投稿资源、推荐网站、提 Issue</td><td>不用</td><td>直接发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a></td></tr>
</tbody>
</table></div>

<h2 id="apk">一、要下载安装包：用镜像链接</h2>
<p>在 GitHub 下载链接前加镜像前缀即可。5.61 安装包的可直接复制链接：</p>
<ul class="dl-links">
  <li><div class="dl-head"><span class="dl-name">镜像 1（优先）</span><a class="btn primary sm" href="https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk" target="_blank" rel="noopener">直接下载</a></div><code>https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk</code></li>
  <li><div class="dl-head"><span class="dl-name">镜像 2（备选）</span><a class="btn sm" href="https://ghproxy.net/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk" target="_blank" rel="noopener">直接下载</a></div><code>https://ghproxy.net/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.61/AshenFlameFoundry-5.61.apk</code></li>
</ul>
<ol class="steps">
  <li>长按复制上面任一整段链接，粘贴到浏览器地址栏打开。</li>
  <li>还是慢就用多线程下载器（ADM / 1DM / 迅雷）粘贴该链接下载，支持断点续传。</li>
  <li>下完核对大小约 209 MB；偏小就是没下完，删掉重下。</li>
</ol>
<p>更细的下载与校验步骤见 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败</a>。</p>

<h2 id="browser">二、浏览器打不开 GitHub 页面</h2>
<ol class="steps">
  <li><strong>换网络</strong>Wi‑Fi 和流量互换试一次，很多地区换一个就能打开。</li>
  <li><strong>重置网络</strong>开飞行模式 10 秒再关；或换一个浏览器。</li>
  <li><strong>改私人 DNS（可选）</strong>系统设置 → 网络和互联网 → 私人 DNS，填 <code>dns.alidns.com</code> 或 <code>dot.pub</code>；不行改回「自动」。（Android 9 以上才有，路径各品牌略有差异。）</li>
  <li><strong>用镜像打开网页</strong>在地址前加 <code>https://gh-proxy.com/</code>，例如 <code>https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry</code>。</li>
  <li><strong>仓库里的文本文件</strong>用 jsDelivr，例如 <code>https://cdn.jsdelivr.net/gh/151shi23/AshenFlameFoundry@main/policy.json</code>（只适合仓库文件，Release 附件不能用）。</li>
</ol>

<h2 id="affect">三、哪些功能不受影响</h2>
<ul>
  <li>启动时的更新检查：会依次尝试 GitHub 接口、仓库 policy.json 和镜像，全部失败按放行处理，照常进。</li>
  <li>公告、更新说明：失败时用上次缓存。</li>
  <li>资源广场：有镜像地址与上一份完整快照兜底。</li>
  <li>所有离线功能：导出、转换、建模、预览、修图、剪辑、本地播放器等，完全不需要 GitHub。</li>
</ul>

<h2 id="dont">四、不要做的事</h2>
<ul>
  <li>不要安装来路不明的「加速器」「破解工具」。</li>
  <li>不要为了访问 GitHub 关闭系统安全校验或改 hosts（需要 root，很快失效）。</li>
  <li>不要因为更新检查失败就卸载重装——检查失败会自动放行，应用照常能用。</li>
</ul>

<h2 id="still">五、还是不行</h2>
<ul>
  <li>把「你要打开哪个链接、什么提示、截图」发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
  <li>到 <a href="https://www.douyin.com/search/32811719925" target="_blank" rel="noopener">抖音主页</a> 看开发进度与新版本演示，也可以直接留言。</li>
</ul>
""",
}

PAGES["start/t-install-fail.html"] = {
    "title": "安装失败与解析包错误",
    "desc": "安装时提示「解析包错误」「应用未安装」「签名不一致」或安装后闪退，按提示对号入座处理。",
    "plain": "安装失败一般是三种原因：安装包没下完整、手机里已经有一个签名不一样的旧版、或者系统把「未知来源安装」拦了。对照提示看这一页就行。",
    "chain": [
 [
  "先拿到完整包",
  "解析包错误通常是没下完：用「<a href=\"t-slow-download.html\">下载慢 / 下载失败</a>」的镜像链接重下，并核对大小与 SHA256。"
 ],
 [
  "装不上先查环境",
  "更新闸门与覆盖安装说明见「<a href=\"t-update.html\">更新提示与覆盖安装</a>」。"
 ],
 [
  "闪退带日志",
  "按「<a href=\"../local/system/log-diagnosis.html\">日志诊断</a>」复制日志反馈。"
 ]
],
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
  <li><strong>核对文件大小</strong>到文件管理器看安装包大小，和下载页显示的对不上就是没下完。删掉重下。</li>
  <li><strong>留出空间</strong>安装过程需要额外空间，至少留 1 GB 以上。</li>
  <li><strong>重新下载</strong>换 Wi-Fi / 流量，或按 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败</a> 的办法下载。</li>
  <li><strong>允许安装未知应用</strong>系统设置 → 应用 → 特殊权限 → 安装未知应用，给浏览器或文件管理器放行。</li>
  <li><strong>确认不是旧包</strong>如果之前装过别的渠道的同名应用，先备份数据再卸载旧版。</li>
</ol>

<h2 id="block">被系统拦截</h2>
<ul>
  <li><b>纯净模式 / 安全检测（华为、小米、OPPO、vivo 等）</b>按弹窗提示选择「继续安装」「仍要安装」或临时关闭纯净模式；安装完可以再打开。</li>
  <li><b>Play 保护机制</b>提示「未知开发者」时选择「仍然安装」。</li>
  <li><b>安装按钮点不动</b>检查是否开了护眼 / 悬浮窗遮挡了按钮，关掉悬浮球再点。</li>
  <li><b>企业管控 / 学生模式</b>被系统策略禁止安装应用，需要先解除管控。</li>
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
    "chain": [
 [
  "从结果区 / 分享取出",
  "导出成功点「预览模型（自动贴图）」或「分享结果」；私有目录取文件见「<a href=\"../local/about/storage-center.html\">存储中心</a>」。"
 ],
 [
  "产物接力",
  "「<a href=\"flow-convert.html\">基岩转 Java</a>」的输出会被「<a href=\"flow-model.html\">存档转模型</a>」直接带入，不必手动找 <code>converted/world</code>。"
 ],
 [
  "模型怎么用",
  "找到 ZIP 后看「<a href=\"t-import-3d.html\">导出之后：预览与使用模型</a>」。"
 ]
],
    "toc": [("three", "三步定位法"), ("where", "产物位置速查"), ("why", "为什么文件管理器里找不到"), ("private", "怎么取出应用私有目录里的文件")],
    "html": """
<h1>找不到导出的文件？</h1>
<p class="lead">导出成功但不知道文件在哪，先按这三步找，九成都能找到。</p>

<h2 id="three">三步定位法</h2>
<ol class="steps">
  <li><strong>看结果区</strong>导出 / 转换完成后，页面结果区或弹窗里会写出完整路径（例如「已导出 ZIP：…」）。先照着路径找。</li>
  <li><strong>先看公共下载目录</strong><code>内部存储/Download/MinewaysMobile/</code>，文件管理器里直接可见；不少功能的成品都会放到这里。</li>
  <li><strong>再看应用私有目录</strong><code>Android/data/com.mineways/files/</code> 下的 <code>exports/</code>、<code>converted/</code>、<code>convert/</code> 等。Android 11 以后文件管理器默认进不去，回到功能页面点「分享 / 导出」取出，或到「关于 → 快捷入口 → 存储中心」看占用与路径说明。</li>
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
  <li><b>存在应用私有目录</b>Android 11+ 限制了 <code>Android/data</code> 的访问，普通文件管理器看不到；用应用内分享 / 导出。</li>
  <li><b>文件管理器没刷新</b>下拉刷新，或退出文件管理器重进；部分机型要等几秒才显示新文件。</li>
  <li><b>同名文件被覆盖</b>同一功能的同名产物会覆盖旧的；需要保留就先改名或先复制走。</li>
  <li><b>ZIP 在导出时被关掉了</b>导出选项里 ZIP 开关关闭时只生成 <code>files/exports/</code> 里的原始产物，不生成 ZIP。</li>
  <li><b>找错了目录</b>有些功能写到 <code>Download/</code> 下自己的子目录（如 <code>Download/P3D/</code>），不一定在 <code>Download/MinewaysMobile/</code>。</li>
</ul>

<h2 id="private">怎么取出应用私有目录里的文件</h2>
<ul>
  <li><b>首选页面按钮</b>各功能页的「分享」「导出」「打开输出目录」会通过系统分享 / 文件选择器把文件交给你，可以存到网盘、聊天工具或公共目录。</li>
  <li><b>存储中心</b>看得到各目录占用与说明；清缓存只清缓存目录，不会动导出产物。</li>
  <li><b>系统文件选择器</b>部分机型在「选择目录」界面里允许直接进入 <code>Android/data</code>，可以先把文件复制到 <code>Download</code>。</li>
  <li><b>进阶</b>用 Shizuku 提权后的文件管理器，或电脑 ADB 拉取（适合大文件）；普通用户优先用分享按钮。</li>
</ul>
""",
}

PAGES["start/t-free-space.html"] = {
    "title": "手机空间不足怎么清理",
    "desc": "用存储中心看清缓存与产物占用，按顺序清理，不误删导出的成果。",
    "plain": "手机空间不够时别乱删照片。先清应用里「存储中心」能清的东西，再删已经导出的旧压缩包和旧转换结果，一般就够了。",
    "chain": [
 [
  "先清缓存",
  "「<a href=\"../local/about/storage-center.html\">存储中心</a>」只清缓存，不动导出产物；空间还是不够再按本页手动删旧 ZIP。"
 ],
 [
  "占用大户",
  "Blender 环境、素材包、旧导出与转换结果占空间最多，删之前确认还要不要。"
 ],
 [
  "删错了",
  "重要产物删除后无法找回，先按「<a href=\"t-find-files.html\">找不到导出的文件</a>」里的路径确认。"
 ]
],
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
  <li><strong>先清缓存</strong>点「清理缓存 · 大小」，确认后提示「已释放 X」。清理只作用于缓存目录（图片、音频、临时转换、预览缓存），导出产物和下载文件不会被删。</li>
  <li><strong>再清公共下载目录</strong>到 <code>Download/MinewaysMobile/</code>，把已经导入电脑或不再需要的导出 ZIP、地图、网易存档副本删掉。</li>
  <li><strong>清不用的转换结果</strong><code>files/converted/world/</code> 里的旧转换世界、<code>files/exports/</code> 里的旧 OBJ / 贴图，可以重新导出，不需要长期留。</li>
  <li><strong>清下载的素材</strong>音乐缓存、素材包、Blender 环境等，不用了就在对应页面或存储中心说明的目录里删。</li>
  <li><strong>重新扫描</strong>回到存储中心点「重新扫描」看还剩多少。</li>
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
  <li><b>放心删</b>缓存目录、<code>Download/MinewaysMobile/</code> 里已备份的成品、旧转换结果、旧导出。</li>
  <li><b>别乱删</b><code>files/world/world</code>（当前工作世界，删了要重新选存档）、<code>files/jobs/jobs.json</code>（任务历史，删了记录清空）、<code>files/logs/</code>（反馈问题时有用）。</li>
  <li><b>删之前确认</b>原存档还在不在；成品有没有复制到电脑或网盘。</li>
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
    "chain": [
 [
  "选对之后",
  "选到含 <code>level.dat</code> 的那一层：Java 版（有 <code>region/</code>）直接「<a href=\"flow-model.html\">存档转模型</a>」；基岩版（有 <code>db/</code>）先「<a href=\"flow-convert.html\">基岩转 Java</a>」。"
 ],
 [
  "看不到 Android/data",
  "用「<a href=\"flow-netease.html\">网易存档解密</a>」的 Shizuku 提权扫描，或把存档复制到 <code>Download/</code> 再选。"
 ]
],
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
    "chain": [
 [
  "网易存档链",
  "装好并授权后，用「<a href=\"flow-netease.html\">网易存档解密</a>」提权扫描 → 导出副本 →「<a href=\"flow-model.html\">存档转模型</a>」。"
 ],
 [
  "渲染链",
  "「<a href=\"../local/model/blender-render.html\">Blender 渲染</a>」的环境安装与渲染需要 Shizuku，教程见「<a href=\"t-blender.html\">Blender 渲染入门</a>」。"
 ],
 [
  "音乐链",
  "授权后「<a href=\"../local/media/local-player.html\">本地播放器</a>」能扫描应用私有目录里的音乐。"
 ]
],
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
    "title": "导出之后：预览与使用模型",
    "desc": "导出得到的 ZIP 怎么在手机上预览、在 Prisma3D / Blockbench / Blender 打开，贴图丢了怎么办，模型太大卡顿怎么处理。",
    "plain": "导出的 OBJ 是模型的「形状」，MTL 是「用什么材质」，tex 文件夹是「贴图图片」。三样要放在同一个文件夹里，少一样模型就会变白或者没颜色。",
    "chain": [
 [
  "导出 → 预览",
  "导出成功页点「预览模型（自动贴图）」直接进 3D 预览；也能在「<a href=\"../local/model/3d-preview.html\">3D 预览</a>」里选 ZIP。"
 ],
 [
  "模型 → 动画 / 渲染 / 编辑",
  "做动画看「<a href=\"t-prisma.html\">Prisma3D</a>」，手机渲染看「<a href=\"t-blender.html\">Blender 渲染入门</a>」，改模型用「<a href=\"../local/model/blockbench.html\">Blockbench</a>」。"
 ],
 [
  "换材质再导出",
  "颜色不对时按「<a href=\"t-pack.html\">材质包互转与自定义材质</a>」重新导出一次。"
 ]
],
    "toc": [("what", "拿到的是什么"), ("unzip", "第一步：先解压"), ("phone", "手机上怎么看、怎么用"), ("pc", "电脑上打开（Blender 等）"), ("texture", "贴图丢了怎么办"), ("slow", "模型太大 / 打开很卡"), ("next", "下一步")],
    "html": """
<h1>导出之后：预览与使用模型</h1>
<p class="lead">「存档转模型」导出成功后会得到一个 ZIP 压缩包。这一页讲清它里面是什么、手机上怎么马上看、怎么放到电脑软件里用。</p>

<h2 id="what">拿到的是什么</h2>
<p>ZIP 里有三样东西，<b>要放一起用</b>：</p>
<ul>
  <li><code>mineways_export.obj</code>：模型的形状（顶点、面）。</li>
  <li><code>mineways_export.mtl</code>：材质定义，告诉软件每块面用哪张贴图。</li>
  <li><code>tex/</code> 文件夹：贴图图片。</li>
</ul>

<h2 id="unzip">第一步：先解压</h2>
<ol class="steps">
  <li>到 <code>Download/MinewaysMobile/</code> 找到 <code>mineways_export-时间.zip</code>（安卓解压软件、MT 管理器都能解）。</li>
  <li>解压到一个文件夹，确认里面有 <code>.obj</code>、<code>.mtl</code> 与 <code>tex/</code>。</li>
  <li><b>不要改名、不要只把 OBJ 单独发走</b>——只发 OBJ 会没有贴图。</li>
</ol>

<h2 id="phone">手机上怎么看、怎么用</h2>
<ul>
  <li><b>马上看效果（最省事）</b>在「存档转模型」导出成功后，直接点「预览模型（自动贴图）」，会打开 3D 预览页并自动读取刚导出的模型和贴图；单指旋转、双指缩放。</li>
  <li><b>单独打开预览</b>首页 →「3D 预览」；默认加载最近一次导出的模型；也可以「选择 .obj 文件」，或用「预览 ZIP 压缩包（选择文件）」直接选导出的 ZIP。</li>
  <li><b>Prisma3D 做动画</b>导出前在「导出选项」打开「适配 Prisma3D」，解压后在 Prisma3D 里导入 OBJ（三件套放一起）。详见 <a href="{p}start/t-prisma.html">Prisma3D 动画</a>。</li>
  <li><b>Blockbench 继续改</b>解压 ZIP，用 Blockbench 导入 OBJ。</li>
  <li><b>AR 实景</b>在 3D 预览里点「AR 实景」，把当前模型交给 <a href="{p}local/model/ar-place.html">AR 实景摆放</a>，用摄像头摆到桌面上看比例。</li>
</ul>

<h2 id="pc">电脑上打开（Blender 等）</h2>
<ol class="steps">
  <li>把解压后的整个文件夹传到电脑（数据线 / 聊天工具 / 网盘都行）。</li>
  <li>打开 Blender → 文件 → 导入 → Wavefront (.obj)，选中 <code>.obj</code> 文件。</li>
  <li>在导入面板里确认勾选了「按 MTL 导入材质」；贴图会按 <code>tex/</code> 的相对路径自动找到。</li>
  <li>导入后模型太小或方向不对：在导入面板调缩放与坐标轴（Y 向上 / Z 向上）。</li>
  <li>其它软件（3ds Max、Maya、C4D 等）同理：OBJ、MTL、<code>tex/</code> 放在同一个文件夹里。</li>
</ol>

<h2 id="texture">贴图丢了怎么办</h2>
<div class="table-wrap"><table>
<thead><tr><th>现象</th><th>原因</th><th>解决</th></tr></thead>
<tbody>
<tr><td>模型是白的 / 灰的</td><td>只复制了 OBJ，没带 MTL 和 tex 目录</td><td>把整个解压文件夹一起移动或导入</td></tr>
<tr><td>提示找不到贴图</td><td>MTL 里的路径和实际文件位置不一致，或改过文件名</td><td>恢复原目录结构与文件名；不要重命名 <code>tex/</code></td></tr>
<tr><td>电脑上能看到贴图、手机上看不到</td><td>查看器不支持 MTL 或相对路径</td><td>换支持 OBJ+MTL 的查看器，或直接用应用内 3D 预览</td></tr>
<tr><td>贴图错位 / 花掉</td><td>导出时贴图模式选得不对，或自定义材质包没对上</td><td>重新导出，材质与纹理先选默认的「整幅大图」再试</td></tr>
</tbody>
</table></div>

<h2 id="slow">模型太大 / 打开很卡</h2>
<ul>
  <li><b>缩小导出范围</b>只框住建筑，别整张地图。</li>
  <li><b>打开「面数简化」</b>合并共面，模型明显变小。</li>
  <li><b>贴图模式</b>「单独纹理」会产生很多小图，一般用默认「整幅大图」更省事。</li>
  <li><b>分区导出</b>超大建筑分几块导出，在电脑里再合并。</li>
</ul>

<h2 id="next">下一步</h2>
<ul>
  <li>用自己的材质导出：<a href="{p}start/t-pack.html">材质包互转与自定义材质</a>。</li>
  <li>做动画：<a href="{p}start/t-prisma.html">Prisma3D 动画</a>。</li>
  <li>在手机上渲染：<a href="{p}start/t-blender.html">Blender 渲染入门</a>。</li>
</ul>
""",
}
PAGES["start/t-update.html"] = {
    "title": "更新提示与覆盖安装",
    "desc": "启动时的更新提示是什么意思、能不能跳过、怎么下载安装新版、更新后数据会不会丢。",
    "plain": "启动时提示更新，一般只是提醒，点掉就能继续用旧版；只有开发者标了「必须更新」才会拦住不让用。更新直接装新版覆盖即可，不会丢数据。",
    "chain": [
 [
  "提示更新",
  "「更新 全部」只是提示，点「继续使用当前版本」即可；强制更新要装新版才能进。"
 ],
 [
  "下载慢",
  "更新按钮用浏览器打开 GitHub 直链；慢时按「<a href=\"t-slow-download.html\">下载慢 / 下载失败</a>」换镜像链接。"
 ],
 [
  "覆盖后",
  "同签名直接覆盖，数据不丢；装完建议跑一次「<a href=\"quickstart.html\">5 分钟上手</a>」验证。"
 ]
],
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
  <li><b>不会丢</b>应用设置、任务历史、偏好都保留；公共下载目录 <code>Download/MinewaysMobile/</code> 里的导出文件不受影响。</li>
  <li><b>注意</b>只有「卸载重装」才会清空应用私有目录（<code>files/exports/</code>、<code>files/converted/</code>、日志与任务记录）。遇到安装问题优先覆盖安装或重新下载，不要直接卸载。</li>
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
  <li><b>只改 Java / Kotlin</b>增量编译通常几十秒到一分钟。</li>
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
  <li><b>日常</b>密钥库离线保存，不随代码仓库走；团队成员需要发版时走安全渠道传递。</li>
  <li><b>必须更换证书时</b>（例如证书泄露）：在更新说明里明确告知用户「本次需要卸载重装」；卸载前先让用户把重要产物分享或复制到公共目录。</li>
  <li><b>用户遇到签名冲突</b>先备份 <code>files/exports/</code> 等重要产物，再卸载旧版安装新版；<code>Download/MinewaysMobile/</code> 里的文件一般不受卸载影响。</li>
  <li>不要用调试证书（debug keystore）发布正式版：换机器后签名就变了，无法覆盖安装。</li>
</ul>
""",
}

# ───────────────────────────────────────────── 教程 · 核心教程（精讲）

PAGES["start/t-pack.html"] = {
    "title": "材质包互转与自定义材质：用自己的材质导出模型",
    "desc": "把基岩版材质包转成 Java 版，再在「存档转模型 → 导出选项 → 材质与纹理」里选中它，导出就带上自己的材质；也讲了 Java 转基岩的反方向。",
    "plain": "材质包就是替换方块外观的「皮肤包」。导出模型时想用自己喜欢的材质，先把材质包转成 Java 版，再在导出选项里选中它就行。",
    "chain": [
 [
  "材质包 → 导出模型",
  "转好的 Java 资源包在「存档转模型 → 导出选项 → 材质与纹理 → 选择资源包(.zip)」里选中，导出就带上你的材质。"
 ],
 [
  "反方向",
  "Java 材质包要放进基岩游戏，用「<a href=\"../local/media/java-pack-to-bedrock.html\">Java 材质包转基岩</a>」。"
 ],
 [
  "模型后续",
  "导出完成看「<a href=\"t-import-3d.html\">导出之后：预览与使用模型</a>」。"
 ]
],
    "toc": [("what", "这篇教程做什么"), ("ready", "开始前准备"), ("tojava", "第一步：基岩材质包转 Java"), ("use", "第二步：导出时用上它"), ("check", "检查做对了没"), ("trouble", "卡住了？"), ("back", "反方向：Java 转基岩"), ("next", "下一步")],
    "html": """
<h1>材质包互转与自定义材质：用自己的材质导出模型</h1>
<p class="lead">「存档转模型」默认用原版贴图。如果你有喜欢的材质包，先转成 Java 版，导出时就能用自己的方块材质。</p>

<h2 id="what">这篇教程做什么</h2>
<p>走完两条线：</p>
<ul>
  <li><b>基岩材质包 → Java 材质包</b>把 <code>.mcpack</code> / <code>.zip</code> 转成 Java 版资源包。</li>
  <li><b>导出模型时选自定义材质包</b>在「存档转模型 → 导出选项 → 材质与纹理」里选中刚转好的包，导出时用它合成贴图。</li>
</ul>

<h2 id="ready">开始前准备</h2>
<ul>
  <li>一个基岩版材质包（<code>.mcpack</code> 或 <code>.zip</code>），或者一个已经解包的材质包文件夹。</li>
  <li>一份可以导出的 Java 版存档（没有的话先看 <a href="{p}start/flow-model.html">存档转模型</a>；基岩版先看 <a href="{p}start/flow-convert.html">基岩转 Java</a>）。</li>
</ul>

<h2 id="tojava">第一步：把基岩材质包转成 Java 版</h2>
<ol class="steps">
  <li>首页 → 全部 → 点「基岩材质包转 Java」。页面默认就是「基岩 → Java」模式。</li>
  <li>点「选择文件」选 <code>.mcpack</code> 或 <code>.zip</code>；也可以点「已解包目录」选解压后的文件夹，或点「粘贴路径」直接填本机路径。</li>
  <li>读入后信息区会显示包内条目统计和内核对结果（「内核自检（基岩→Java）：…」）；就绪时提示「就绪。点『开始转换』输出到 Download/材质包转换/」。</li>
  <li>点「开始转换」。转换在后台任务里跑，状态显示「转换中…」与进度。</li>
  <li>完成后产物在 <code>Download/材质包转换/&lt;原名&gt;_java.zip</code>。想确认哪些条目无法 1:1 还原，可以点「看降级清单」。</li>
</ol>
<div class="callout">建议解压一下看看结构：Java 版资源包根目录里应有 <code>assets/minecraft/textures/</code>，导出模型用的是里面方块的贴图。</div>

<h2 id="use">第二步：导出模型时用上它</h2>
<ol class="steps">
  <li>打开「存档转模型」，按平常一样选存档、框范围。</li>
  <li>点「导出选项」，进入「材质与纹理」。先打开「自定义材质包」开关，再点「选择资源包(.zip)」。<b>注意选的是 <code>.zip</code> 文件本身，不是解压后的文件夹。</b></li>
  <li>选刚才转好的 <code>&lt;原名&gt;_java.zip</code>，点确定保存。</li>
  <li>回到导出页，点「开始导出 OBJ」。导出时会把资源包贴图合成图集，<b>对得上的方块用你的材质</b>，对不上的保持原版。</li>
</ol>

<h2 id="check">检查做对了没</h2>
<ul>
  <li>结果区出现「已导出 ZIP：…」且没有报「已开启但没选资源包」。</li>
  <li>导出后的原始产物目录 <code>files/exports/</code> 里除了 <code>mineways_export.obj / .mtl / tex/</code>，还会多出一张合成的 <code>terrain_custom.png</code>。</li>
  <li>点「预览模型（自动贴图）」，看看建筑方块的纹理是不是材质包的样子。</li>
</ul>

<h2 id="trouble">卡住了？</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>「导出选项 → 自定义材质」提示已开启但没选资源包</td><td>回到「导出选项 → 材质与纹理」点「选择资源包(.zip)」选一个 zip；或者把该开关关掉再导出。</td></tr>
<tr><td>选了材质包但模型外观没变化</td><td>先确认选区里的方块真的被这个材质包覆盖；再看资源包是不是 Java 结构（<code>assets/minecraft/textures/</code>）。</td></tr>
<tr><td>转换后「降级清单」里有条目</td><td>那是无法 1:1 还原的部分（例如部分动画或声音），不影响贴图导出；按需接受即可。</td></tr>
<tr><td>想做的是反方向</td><td>看下面「反方向：Java 转基岩」。</td></tr>
</tbody>
</table></div>
<p>更细的报错与路径见功能页：<a href="{p}local/media/bedrock-pack-to-java.html">基岩材质包转 Java</a>、<a href="{p}local/world/save-to-model.html">存档转模型</a>。</p>

<h2 id="back">反方向：Java 材质包转基岩</h2>
<ol class="steps">
  <li>首页 → 全部 → 点「Java 材质包转基岩」。</li>
  <li>选 Java 版材质包（<code>.zip</code> 或已解包目录），点「开始转换」。</li>
  <li>产物是 <code>.mcpack</code>，放进基岩版游戏的资源包目录使用。说明见 <a href="{p}local/media/java-pack-to-bedrock.html">Java 材质包转基岩</a>。</li>
</ol>

<h2 id="next">下一步</h2>
<ul>
  <li>导出完成后怎么预览与在电脑打开：<a href="{p}start/t-import-3d.html">导出之后：预览与使用模型</a>。</li>
  <li>想把模型拿去做动画：<a href="{p}start/t-prisma.html">Prisma3D 动画</a>。</li>
</ul>
""",
}

PAGES["start/t-png2model.html"] = {
    "title": "图片转模型：把像素画变成 3D 方块模型",
    "desc": "选一张 PNG 像素图，前景像素立成立方体、同色相邻自动合并，输出 .bbmodel / .obj / .mtl / .png 到 Download/MinewaysMobile/png转模型/。",
    "plain": "像素画里每个像素其实就是一个方块。这个功能把图里每个像素立起来变成立体方块，同色的连成一片，得到一个真的 3D 模型，还能用 Blockbench 打开继续改。",
    "chain": [
 [
  "模型 → 预览 / Blockbench",
  "产物在 <code>Download/MinewaysMobile/png转模型/</code>，OBJ 用「<a href=\"../local/model/3d-preview.html\">3D 预览</a>」看，bbmodel 用「<a href=\"../local/model/blockbench.html\">Blockbench</a>」继续改。"
 ],
 [
  "模型 → 其他格式",
  "需要 GLB、STL 时用「<a href=\"../local/media/format-convert.html\">格式转换</a>」再转一次。"
 ],
 [
  "模型 → 动画",
  "做好后用「<a href=\"t-prisma.html\">Prisma3D 动画</a>」让它动起来。"
 ]
],
    "toc": [("what", "这篇教程做什么"), ("ready", "先准备图片"), ("steps", "四步转换"), ("use", "产物怎么用"), ("check", "检查做对了没"), ("trouble", "卡住了？"), ("next", "下一步")],
    "html": """
<h1>图片转模型：把像素画变成 3D 方块模型</h1>
<p class="lead">一张平面像素图 → 一个立体方块模型。适合把像素画、图标、角色小人做成 Minecraft 风格的 3D 模型。</p>

<h2 id="what">这篇教程做什么</h2>
<p>走完你会得到 4 个文件：<code>模型名.bbmodel</code>（Blockbench 工程）、<code>模型名.obj</code> + <code>模型名.mtl</code>（通用模型）、<code>模型名.png</code>（贴图）。</p>

<h2 id="ready">先准备图片</h2>
<ul>
  <li><b>必须是 PNG</b>选到 JPEG 会提示「请改用 PNG：JPEG 的压缩噪点会让背景判定失真」。</li>
  <li><b>纯色或透明背景</b>背景越干净，抠得越准。透明背景的 PNG 直接可以用。</li>
  <li><b>尺寸别太大</b>每个前景像素会变成方块，同色才合并。图越大方块越多；超过预算应用会自动缩小并在结果里说明。</li>
</ul>

<h2 id="steps">四步转换</h2>
<ol class="steps">
  <li>首页 → 全部 → 点「图片转模型」，点「选择像素图（PNG）」选图。载入后状态显示「已载入 宽×高，点『开始转换』」。</li>
  <li>填「模型名（同时作为贴图与文件名）」。</li>
  <li>按需调两项：
    <ul>
      <li><b>背景容差</b>（默认 12，范围 0～441）：数值越大，越多接近背景的像素被当作背景剔除。</li>
      <li><b>锐化轮廓</b>勾上会剔除边缘抗锯齿产生的混色像素，轮廓更干净。</li>
    </ul>
  </li>
  <li>点「开始转换」。完成后显示像素尺寸、前景像素数、合并后的方块数、背景与透明像素数、产物大小。</li>
  <li>点「保存到下载」写出产物；要发给别人点「分享 .bbmodel」。</li>
</ol>

<h2 id="use">产物怎么用</h2>
<ul>
  <li><b>手机上转着看</b>用「3D 预览」选 <code>模型名.obj</code>（贴图与 MTL 在同一目录自动读取）。</li>
  <li><b>继续编辑</b>用 Blockbench 打开 <code>模型名.bbmodel</code>，改颜色、加细节、做动画。</li>
  <li><b>进其他软件</b><code>.obj / .mtl / .png</code> 一起复制到 Blender 等软件里导入；需要 GLB、STL 等格式用「格式转换」再转一次。</li>
</ul>

<h2 id="check">检查做对了没</h2>
<ul>
  <li>状态行给出方块数与产物大小；方块数为 0 说明整张图都被当成了背景（把背景容差调小或换一张对比度更高的图）。</li>
  <li>Android 10 及以上：产物在 <code>Download/MinewaysMobile/png转模型/</code>，提示会写「已保存到 下载/MinewaysMobile/png转模型/…」。</li>
  <li>Android 8 / 9：在应用目录 <code>files/png转模型/</code>，提示里给出绝对路径。</li>
</ul>

<h2 id="trouble">卡住了？</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>提示「请改用 PNG」</td><td>用画图或在线工具把图另存为 PNG，不要用 JPEG。</td></tr>
<tr><td>提示方块偏多、Blockbench 打开会卡</td><td>把图片缩小（比如宽 ≤ 64 像素），或先把背景抠成透明再转。</td></tr>
<tr><td>转出来只剩一点点</td><td>背景容差太大，把多数像素当成背景了：把容差调小（如 6～12）再试。</td></tr>
<tr><td>轮廓有毛边 / 杂色</td><td>勾上「锐化轮廓」；或先把原图边缘清理干净。</td></tr>
</tbody>
</table></div>
<p>详细字段说明见功能页：<a href="{p}local/model/png-to-model.html">图片转模型</a>。</p>

<h2 id="next">下一步</h2>
<ul>
  <li>看怎么改模型：<a href="{p}local/model/blockbench.html">Blockbench</a>。</li>
  <li>看怎么做动画：<a href="{p}start/t-prisma.html">Prisma3D 动画</a>。</li>
</ul>
""",
}

PAGES["start/t-prisma.html"] = {
    "title": "Prisma3D 动画：适配导出与工程转模型",
    "desc": "两条路线：把存档导出的模型拿进 Prisma3D 做动画（导出前先开「适配 Prisma3D」）；或用 P3D 工程工具把 .prisma 工程转成 OBJ / Blockbench。",
    "plain": "Prisma3D 是手机上做 3D 动画的软件。两条路线：① 存档导出的模型要放进 Prisma3D，导出前先打开「适配 Prisma3D」，不然会过曝发白；② Prisma3D 的工程文件能用「P3D 工程工具」转成 OBJ 或 Blockbench 文件。",
    "chain": [
 [
  "存档 → Prisma3D",
  "「存档转模型」打开「适配 Prisma3D」导出 → 解压 ZIP → 在 Prisma3D 里导入 OBJ；否则模型发白过曝。"
 ],
 [
  "Prisma3D → 其它软件",
  "「<a href=\"../local/world/p3d-tools.html\">P3D 工程工具</a>」把 <code>.prisma</code> 转成 OBJ（含贴图）或 Blockbench 的 <code>.bbmodel</code>，再去 Blender 等软件里用。"
 ],
 [
  "图片也能做动画",
  "先用「<a href=\"t-png2model.html\">图片转模型</a>」把像素画变成 OBJ，再导入 Prisma3D。"
 ]
],
    "toc": [("what", "两条路线"), ("a", "路线一：存档模型 → Prisma3D"), ("b", "路线二：Prisma3D 工程 → OBJ / Blockbench"), ("check", "检查做对了没"), ("trouble", "卡住了？"), ("next", "下一步")],
    "html": """
<h1>Prisma3D 动画：适配导出与工程转模型</h1>
<p class="lead">Prisma3D 是手机上做 3D 动画的软件。这一页讲清它和工具箱怎么配合：导出的模型怎么不过曝地进 Prisma3D，Prisma3D 的工程又怎么转出来。</p>

<h2 id="what">两条路线</h2>
<ul>
  <li><b>路线一（存档 → Prisma3D）</b>在「存档转模型」的导出选项里打开「适配 Prisma3D」，再解压 ZIP 把模型导入 Prisma3D。</li>
  <li><b>路线二（Prisma3D 工程 → 其他软件）</b>用「P3D 工程工具」把 <code>.prisma</code> 工程转成 OBJ（含贴图）或 Blockbench 的 <code>.bbmodel</code>。</li>
</ul>

<h2 id="a">路线一：存档模型 → Prisma3D</h2>
<ol class="steps">
  <li>按 <a href="{p}start/flow-model.html">存档转模型</a> 选好存档、框好范围。</li>
  <li>点「导出选项」，找到「适配 Prisma3D」并打开。它会把材质参数改成不会在 Prisma3D 里过曝的组合（Ka 0 / 无环境贴图 / 无自发光 / illum 4）。</li>
  <li>点「开始导出 OBJ」。完成后到 <code>Download/MinewaysMobile/</code> 取 ZIP。</li>
  <li>解压 ZIP 到任意文件夹，确认里面有 <code>mineways_export.obj</code>、<code>mineways_export.mtl</code> 与 <code>tex/</code>。</li>
  <li>打开 Prisma3D → 新建或打开工程 → 用它的「导入模型」选 <code>.obj</code> 文件（三样保持在同一目录，贴图才会自动找到）。</li>
</ol>

<h2 id="b">路线二：Prisma3D 工程 → OBJ / Blockbench</h2>
<ol class="steps">
  <li>首页 → 全部 → 点「P3D 工程工具」，点「选择 .prisma 工程包」选文件（单文件上限 256 MB）。</li>
  <li>读取后识别结果区显示「已识别：… 个条目」与版本信息。</li>
  <li>按需要点按钮（都在后台任务里跑，结果弹窗提示）：
    <ul>
      <li><b>「转 OBJ 模型（含贴图）」</b>把工程里的全部网格合成 <code>model.obj</code>（附 <code>model.mtl</code> 与贴图），写到 <code>Download/P3D/obj/工程名/</code>。</li>
      <li><b>「转 Blockbench 静态版」</b>最稳，世界位置烘进顶点、没有组变换，输出 .bbmodel 到 <code>Download/P3D/bb/</code>。</li>
      <li><b>「转 Blockbench 骨骼版」</b>每个部件一条可摆姿势的骨骼；如果导入后整包偏移，改用「骨骼版 · 轴心归零」。</li>
      <li><b>「解包到 Download」</b>按原目录把全部条目导到 <code>Download/P3D/工程名/</code>，方便看贴图和原始数据。</li>
      <li><b>「修复头部另存」</b>3.0 工程包有时打不开，它把 60 4B 头改成标准 ZIP 头，另存到 <code>Download/P3D/</code>，就能用解压工具打开。</li>
    </ul>
  </li>
</ol>
<div class="callout"><b>注意：</b>转 Blockbench 是「按导出姿态烘焙」——蒙皮网格已经贴回身体，不搬动画。动效请留在 Prisma3D 里做。</div>

<h2 id="check">检查做对了没</h2>
<ul>
  <li>路线一：导出结果区有「已导出 ZIP：…」，ZIP 里有 OBJ、MTL、<code>tex/</code>；导入 Prisma3D 后模型颜色正常、没有发白过曝。</li>
  <li>路线二：弹窗提示「OBJ 已导出：… → Download/P3D/obj/」或「Blockbench 文件已写到 Download/P3D/bb/」；在文件管理器对应目录能看到文件。</li>
</ul>

<h2 id="trouble">卡住了？</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>「包里没有可识别的工程数据」</td><td>2.0 工程要有 <code>.proj</code>，3.0 工程要有 <code>project.proj</code> + <code>*.pobject</code>；文件可能不是 Prisma3D 工程，或已损坏——先试「修复头部另存」。</td></tr>
<tr><td>导入 Prisma3D 后发白过曝</td><td>导出前没开「适配 Prisma3D」；重新导出时在「导出选项」里打开它。</td></tr>
<tr><td>Blockbench 打开后整包偏移</td><td>换用「转 Blockbench 骨骼版 · 轴心归零」。</td></tr>
<tr><td>贴图丢失</td><td>导入时只拿了 OBJ。把 MTL 与 <code>tex/</code> 和 OBJ 放在同一目录一起导入。</td></tr>
</tbody>
</table></div>
<p>完整字段见：<a href="{p}local/world/p3d-tools.html">P3D 工程工具</a>、<a href="{p}local/world/save-to-model.html">存档转模型</a>。</p>

<h2 id="next">下一步</h2>
<ul>
  <li>导出与预览基础：<a href="{p}start/t-import-3d.html">导出之后：预览与使用模型</a>。</li>
  <li>用自己的材质导出：<a href="{p}start/t-pack.html">材质包互转与自定义材质</a>。</li>
</ul>
""",
}

PAGES["start/t-plaza.html"] = {
    "title": "资源广场：找资源、下载限额与用上",
    "desc": "资源广场怎么逛、详情页看什么、下载与预览限额怎么算、下载完的文件在哪和怎么用。",
    "plain": "资源广场是官方整理好的资源商店，分地图、人物、纹理、通用四类。这一页讲清三件事：怎么找到想要的、下载和预览的次数限制怎么算、下完之后文件在哪、怎么用起来。",
    "chain": [
 [
  "地图 → 模型",
  "下载的地图解压后找到含 <code>level.dat</code> 的那一层，用「<a href=\"flow-model.html\">存档转模型</a>」导出；基岩版先「<a href=\"flow-convert.html\">转 Java</a>」。"
 ],
 [
  "模型 / 纹理 → 继续用",
  "OBJ 用「<a href=\"../local/model/3d-preview.html\">3D 预览</a>」；材质包配合「<a href=\"t-pack.html\">材质包互转与自定义材质</a>」导出自己的模型。"
 ],
 [
  "自己也要上架",
  "按「<a href=\"../advanced/publish-resource.html\">上架资源</a>」投稿。"
 ]
],
    "toc": [("what", "资源广场是什么"), ("find", "怎么找"), ("detail", "下载前先看详情"), ("limit", "下载与预览限额（重要）"), ("files", "下载后：文件在哪、怎么用"), ("trouble", "卡住了？"), ("next", "下一步")],
    "html": """
<h1>资源广场：找资源、下载限额与用上</h1>
<p class="lead">资源广场是应用内的官方精选资源目录，分「地图 / 人物 / 纹理 / 通用」四类。先看完这一页，能少踩「次数用完」和「下载完不知道文件在哪」两个坑。</p>

<h2 id="what">资源广场是什么</h2>
<ul>
  <li>首页 → 全部 / 免费 → 点「资源广场」。</li>
  <li>顶部大分类：全部 / 地图 / 人物 / 纹理 / 通用；点「♥ 收藏」只看收藏。</li>
  <li>页头右侧：投稿、刷新、管家（管理已下载资源）、缓存。</li>
</ul>

<h2 id="find">怎么找</h2>
<ol class="steps">
  <li>用搜索框直接搜：<b>标题、创作者、标签、简介</b>都能搜到；结果区显示「搜索结果」与「N 条」。</li>
  <li>看子页签：资源、排行榜（每周更新）、用户（创作者）、合集；首页还有「本周精选」与「猜你喜欢」（按你的浏览和下载推荐）。</li>
  <li>卡片右上角的 ♥ 可以收藏，之后在「♥ 收藏」里集中看。</li>
</ol>

<h2 id="detail">下载前先看详情</h2>
<p>点卡片进入详情页，先确认四件事再决定下不下：</p>
<ul>
  <li><b>模型参数</b>（人物 / 模型类）：格式、面数、骨骼、动画、制作软件。</li>
  <li><b>授权协议</b>是否可商用、可修改、需署名。</li>
  <li><b>文件大小</b>对照手机剩余空间（见 <a href="{p}start/t-free-space.html">空间不足</a>）。</li>
  <li><b>在线预览（免下载）</b>可以先在线看效果；注意预览和下载是<b>分开计数</b>的。</li>
</ul>

<h2 id="limit">下载与预览限额（重要）</h2>
<p>为了防止刷流量，资源广场对下载和预览分别限次。规则（默认值，实际以提示里的数字为准）：</p>
<div class="table-wrap"><table>
<thead><tr><th>项目</th><th>默认上限</th><th>怎么算</th></tr></thead>
<tbody>
<tr><td>下载</td><td>每 60 分钟 3 次</td><td>同一设备、同一公网 IP 各算一份，计数只有本机在记</td></tr>
<tr><td>预览</td><td>每 60 分钟 10 次</td><td>与下载分开计数</td></tr>
</tbody>
</table></div>
<ul>
  <li><b>窗口从第一次计数开始算</b>到点自动恢复，不用清数据、不用重装。</li>
  <li><b>换 Wi‑Fi / 流量没用</b>同一个公网 IP 照样计数；计数只在本机，卸载重装反而会把「已下载资源」记录清掉。</li>
  <li><b>省次数的做法</b>先在详情页看清楚（大小、说明、在线预览），确定要了再点下载；别用「下载-删除-再下载」来试。</li>
</ul>

<h2 id="files">下载后：文件在哪、怎么用</h2>
<ol class="steps">
  <li>下载完成会提示「下载完成，已保存到 …」，<b>以这条提示里的路径为准</b>。</li>
  <li>已下载的资源在「管家」里能看到；卡片上出现「可更新」标记时，可以点更新拿新版。</li>
  <li>按资源类型继续：
    <ul>
      <li><b>地图 / 存档</b>解压后找到含 <code>level.dat</code> 的那一层，用 <a href="{p}start/flow-model.html">存档转模型</a> 选它就能导出模型；基岩版先走 <a href="{p}start/flow-convert.html">基岩转 Java</a>。</li>
      <li><b>模型（OBJ / bbmodel）</b>OBJ 用 <a href="{p}local/model/3d-preview.html">3D 预览</a> 打开；bbmodel 用 <a href="{p}local/model/blockbench.html">Blockbench</a> 打开。</li>
      <li><b>纹理（材质包）</b>基岩 / Java 互转看 <a href="{p}start/t-pack.html">材质包互转与自定义材质</a>；在导出模型时用自定义材质包。</li>
      <li><b>通用</b>按详情页的说明使用。</li>
    </ul>
  </li>
</ol>

<h2 id="trouble">卡住了？</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>「下载次数已达上限（每 N 分钟 N 次）」</td><td>看提示里的 N 分钟，到点自动恢复；别反复点，也别卸载重装。</td></tr>
<tr><td>「预览次数已达上限」</td><td>等提示的窗口过去；下次先看详情文字再决定要不要预览。</td></tr>
<tr><td>下载卡住 / 很慢</td><td>点重试一次，应用会在直连与镜像间切换；换 Wi‑Fi / 流量通常更快。</td></tr>
<tr><td>下载失败</td><td>看剩余空间够不够；对照详情里的文件大小确认没下完；再点一次下载。</td></tr>
<tr><td>下载完找不到文件</td><td>看「下载完成，已保存到 …」的路径；在「管家」里也能看到已下载资源。</td></tr>
</tbody>
</table></div>
<p>完整说明见功能页：<a href="{p}local/play/plaza.html">资源广场</a>；下载慢的通用办法见 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败</a>。</p>

<h2 id="next">下一步</h2>
<ul>
  <li>下载的地图想导出成 3D 模型：<a href="{p}start/flow-model.html">存档转模型（Java 版）</a>。</li>
  <li>想把自己做的资源上架：<a href="{p}advanced/publish-resource.html">上架资源（投稿流程）</a>。</li>
</ul>
""",
}

PAGES["start/t-blender.html"] = {
    "title": "Blender 渲染入门：在手机上跑 Blender",
    "desc": "需要 Shizuku；安装渲染环境、选工程、选引擎与分辨率、预检、开始渲染与导出产物，附参数怎么选。",
    "plain": "这个功能是在手机里装一套真的 Blender，把 .blend 工程渲染成图片或视频。第一次用按六步走：授权 → 装环境 → 选工程 → 设参数 → 自检 → 渲染。",
    "chain": [
 [
  "模型从哪来",
  "「<a href=\"flow-model.html\">存档转模型</a>」导出的 OBJ、「<a href=\"t-png2model.html\">图片转模型</a>」的 OBJ，或「<a href=\"t-prisma.html\">P3D 工程转出的 OBJ</a>」都能当渲染素材。"
 ],
 [
  "渲染产物",
  "PNG 序列用「序列 → MP4（硬编）」合成视频；要分享到相册用页面的产物/分享入口。"
 ],
 [
  "失败找谁",
  "「查看上次崩溃」「复制运行日志」后，按「<a href=\"../errors/media.html\">音视频与渲染报错</a>」对照，或直接反馈。"
 ]
],
    "toc": [("what", "这篇教程做什么"), ("ready", "开始前准备"), ("steps", "六步走完"), ("params", "参数怎么选（小白版）"), ("check", "检查做对了没"), ("trouble", "卡住了？"), ("next", "下一步")],
    "html": """
<h1>Blender 渲染入门：在手机上跑 Blender</h1>
<p class="lead">在手机本地跑完整 Blender，把 <code>.blend</code> 工程渲染成静帧或视频。第一次用先按这一页的六步走。</p>

<h2 id="what">这篇教程做什么</h2>
<ul>
  <li>在手机里装 Blender 的渲染环境（运行时下载，不进安装包）。</li>
  <li>选一个 <code>.blend</code> 工程或工程文件夹，用 Cycles / EEVEE / Workbench 渲染出图或视频。</li>
</ul>

<h2 id="ready">开始前准备</h2>
<ul>
  <li><b>Shizuku</b>必须安装并运行、给本应用授权（原生程序不能放在应用私有目录）。不会装的看 <a href="{p}start/t-shizuku.html">Shizuku 从零安装</a>。</li>
  <li><b>64 位 ARM 手机</b>（只支持 arm64-v8a）。</li>
  <li><b>网络 + 存储</b>环境与引擎要下载，装好后占 1 GB 以上空间。</li>
</ul>

<h2 id="steps">六步走完</h2>
<ol class="steps">
  <li><b>① 环境</b>首页 →「Blender 渲染」→「① 环境」页签 → 点「申请 / 检查授权」完成 Shizuku 授权。</li>
  <li><b>② 渲染环境</b>切到「② 渲染环境」→ 点「安装 / 更新」，等待引擎与 Blender 下载安装完成。下载慢就点「镜像设置」换源（见 <a href="{p}start/t-slow-download.html">下载慢</a>）。</li>
  <li><b>③ 工程文件</b>切到「③ 工程文件」→ 点「选择 .blend」选单个工程文件；<b>需要外部贴图/字体就点「选择工程文件夹」</b>，把相对路径的资源一起带进来。也可以先用「模板工程（原生 .blend）」练手。</li>
  <li><b>④ 渲染参数</b>选引擎、分辨率、输出格式、采样数、是否动画（见下节「参数怎么选」）。</li>
  <li><b>渲染前自检</b>先点「渲染前预检（推荐）」或「最小自检渲染」（256×256 / 1 采样），看三种引擎哪个跑得通。</li>
  <li><b>开始渲染</b>点「开始渲染」，进度与日志实时显示；完成后到「⑤ 渲染产物」点「刷新」看结果。</li>
</ol>

<h2 id="params">参数怎么选（小白版）</h2>
<div class="table-wrap"><table>
<thead><tr><th>选项</th><th>怎么选</th></tr></thead>
<tbody>
<tr><td>引擎</td><td><b>Cycles</b>（CPU 光追，最稳，首选）；<b>EEVEE</b>（需要软件 OpenGL，快）；<b>Workbench</b>（着色预览，最快，适合先看构图）</td></tr>
<tr><td>分辨率</td><td>先跑「960×540 预览」确认效果，满意再改 720p / 1080p / 工程原始分辨率</td></tr>
<tr><td>输出格式</td><td>静帧选 PNG；要视频选 MP4（H.264）等；要中途可续选「PNG 序列」</td></tr>
<tr><td>采样数</td><td>预览用低采样（如 16～32），成片再调高；越高越慢</td></tr>
<tr><td>是否动画</td><td>先关掉渲染单帧测通；要做动画再打开并填起止帧</td></tr>
</tbody>
</table></div>
<p class="note">硬件 GPU 加速只对 EEVEE / Workbench 有意义（Cycles 手机上只能 CPU）。在「④ 硬件加速（GPU）」区可以「GPU 探测并试跑」或装 Mesa Vulkan 驱动；不熟就先别动，用 Cycles 一样能出图。</p>

<h2 id="check">检查做对了没</h2>
<ul>
  <li>「① 环境」显示已授权；「② 渲染环境」显示已安装。</li>
  <li>「最小自检渲染」给出结论：全过 = 环境没问题；只有 Cycles 过 = GL 那条路没通（EEVEE/Workbench 用不了）；Cycles 也失败 = 环境有问题，重装环境。</li>
  <li>「⑤ 渲染产物」点「刷新」能看到输出文件；做了 PNG 序列的，可以点「序列 → MP4（硬编）」合成视频。</li>
</ul>

<h2 id="trouble">卡住了？</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示 / 现象</th><th>怎么办</th></tr></thead>
<tbody>
<tr><td>「没装 Shizuku：请先从应用商店安装并启动…」</td><td>先装并运行 Shizuku；页面上的「打开 Shizuku」可直接跳过去。</td></tr>
<tr><td>安装环境很慢 / 中途失败</td><td>「镜像设置」换下载源；保持前台、留足空间，再点「安装 / 更新」。</td></tr>
<tr><td>渲染很慢</td><td>先用 Workbench / EEVEE 或 960×540 + 低采样出预览；成片再提分辨率与采样。</td></tr>
<tr><td>单文件缺贴图</td><td>改用「选择工程文件夹」导入，把外部贴图/字体一起带进来。</td></tr>
<tr><td>提示架构不支持</td><td>只支持 64 位 ARM；32 位设备无法使用。</td></tr>
<tr><td>渲染失败想看原因</td><td>「查看上次崩溃」「复制运行日志」，连同现象发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</td></tr>
</tbody>
</table></div>
<p>完整字段见功能页：<a href="{p}local/model/blender-render.html">Blender 渲染</a>。</p>

<h2 id="next">下一步</h2>
<ul>
  <li>模型从哪来：<a href="{p}start/flow-model.html">存档转模型（Java 版）</a> / <a href="{p}start/t-png2model.html">图片转模型</a>。</li>
  <li>模型进 Blockbench / Prisma3D：<a href="{p}start/t-prisma.html">Prisma3D 动画</a>。</li>
</ul>
""",
}

