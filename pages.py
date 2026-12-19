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
<tr><td>改宿主外观</td><td>主题包全局覆盖：色板、圆角、间距、字体、字号、玻璃、卡片样式、图标着色；<b>主题自绘背景</b>（HTML / JS / Canvas 动画）</td></tr>
<tr><td>改宿主原生界面</td><td><code>contributes.ui</code>：任意页面任意控件改 16 种属性、换图、悬浮贴图、<b>控件旁插入新控件</b>（<code>add</code>）、绑定点击动作</td></tr>
<tr><td>改宿主设置页</td><td><code>contributes.settings</code> / <code>AFF.defineSetting</code>：设置页「插件设置」分组出现开关 / 选项 / 输入框 / 按钮</td></tr>
<tr><td>改宿主条目</td><td><code>overrides</code> 覆盖标题与描述（云控优先级更高）</td></tr>
<tr><td>扩展点插槽</td><td><code>slot:home.bottom</code> / <code>slot:about.bottom</code> / <code>slot:settings.extra</code> / <code>slot:global.bottom</code> / <code>slot:&lt;Activity&gt;.bottom</code></td></tr>
<tr><td>事件、服务与导出切入</td><td><code>AFF.on</code> 订阅 <code>app_start</code> / <code>export_before</code> / <code>export_after</code>；同步切入 <code>export_options</code> / <code>export_grid</code> / <code>export_texture</code> 改写选项、OBJ/MTL 与贴图；<code>AFF.registerService</code> 注册服务</td></tr>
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
  <li>第一次写插件先看 <a href="quickstart.html">5 分钟做一个插件</a>，再对照 <a href="sample.html">示例插件逐行讲</a> 与 <a href="bluefish.html">实战：蓝色大肥鱼全解</a>。</li>
  <li>照着 <a href="manifest.html">插件清单规范</a> 写 <code>manifest.json</code>；目录规则见 <a href="package.html">目录结构与文件引用</a>。</li>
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
<tr><td><code>script</code></td><td>否</td><td>宿主 JS 运行时入口脚本（≤ 512 KB），如 <code>main.js</code>；见 <a href="host-script.html">宿主 JS 运行时</a></td></tr>
<tr><td><code>icon</code></td><td>否</td><td>图标路径；写了就必须存在</td></tr>
<tr><td><code>description</code></td><td>否</td><td>一句话说明</td></tr>
<tr><td><code>author</code></td><td>否</td><td><code>{"name":"作者","homepage":"https://..."}</code></td></tr>
<tr><td><code>permissions</code></td><td>否</td><td>能力声明，见 <a href="api.html">API</a> 与 <a href="lifecycle.html">权限</a></td></tr>
<tr><td><code>native</code></td><td>否</td><td><code>{"service":"插件入口类","libs":["libs/libx.so"],"abi":["arm64-v8a"]}</code>；ABI 不设白名单</td></tr>
<tr><td><code>screenOrientation</code></td><td>否</td><td><code>auto</code>（默认）/ <code>portrait</code> / <code>landscape</code></td></tr>
<tr><td><code>hideSourceBar</code></td><td>否</td><td>默认 false；true 时插件页不显示来源条</td></tr>
<tr><td><code>depends</code></td><td>否</td><td>依赖声明（当前仅保存，不做依赖检查）</td></tr>
<tr><td><code>contributes</code></td><td>否</td><td>贡献内容：tools / sites / theme / settings / content / inject / ui / icons / tabs / slots / overrides，逐字段见 <a href="reference.html#contributes">全量参考</a></td></tr>
</tbody>
</table></div>

<h2 id="example">完整示例</h2>
<pre><code>{
  "id": "com.example.skinhelper",
  "name": "皮肤助手",
  "version": "1.0.0",
  "apiVersion": 1,
  "entry": "assets/index.html",
  "script": "main.js",
  "description": "在手机上快速调整皮肤配色并导出 PNG",
  "author": { "name": "示例作者", "homepage": "https://example.com" },
  "permissions": ["storage.read", "storage.write", "share", "clipboard", "notify", "network"],
  "screenOrientation": "auto",
  "contributes": {
    "tools": [{ "key": "skinedit", "title": "皮肤助手", "desc": "改配色并导出" }],
    "sites": [{ "title": "某素材站", "desc": "...", "url": "https://...", "cat": "w_sinc" }],
    "theme": { "file": "themes/seed.json", "name": "示例主题" },
    "settings": [
      { "key": "glow", "title": "发光描边", "desc": "给卡片加一圈发光边", "type": "switch", "default": true },
      { "key": "mode", "title": "配色模式", "type": "choice", "default": "soft",
        "options": [ { "value": "soft", "label": "柔和" }, { "value": "hard", "label": "锐利" } ] }
    ],
    "slots": [
      { "point": "slot:settings.extra", "id": "skin-help", "title": "皮肤助手说明", "action": "open:page" }
    ],
    "content": [{ "key": "tutorial", "title": "教程合集", "file": "data/tutorial.json" }],
    "overrides": [{ "target": "save-to-model", "title": "存档转模型（增强）", "desc": "由插件补充说明" }],
    "inject": [{ "pages": ["plugin", "web:*"], "css": "inject/a.css", "js": "inject/a.js" }],
    "tabs": [{ "title": "皮肤面板", "page": "assets/panel.html", "icon": "ic_nav_all" }],
    "icons": { "真实世界生成": "images/icon_real.png" },
    "ui": [
      { "page": "*", "find": { "text": "全部" }, "set": { "text": "我的工具", "textColor": "#FF3366" } },
      { "page": "*", "find": { "text": "我的工具" },
        "add": { "text": "皮肤助手", "where": "after", "click": "service:skin.open" } },
      { "page": "MainActivity",
        "image": { "src": "images/banner.png", "x": 16, "y": 120, "w": 320, "h": 90 } }
    ]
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
<tr><td><code>tabs</code></td><td><code>[{title,page,icon}]</code></td><td>把插件页挂到底部导航当新页签，最多 4 个；<code>icon</code> 只认内置 drawable 名（如 <code>ic_nav_all</code>），填错退回默认图标；装/卸后重启应用生效。见 <a href="native-ui.html">原生界面改写</a></td></tr>
<tr><td><code>ui</code></td><td><code>[{page,find,set,icon,image}]</code></td><td><b>原生界面全开放改写</b>：任意页面的任意控件改文字、颜色、尺寸、显隐、透明度，<code>image</code> 还能在任意坐标盖一张图。见 <a href="native-ui.html">原生界面改写</a></td></tr>
<tr><td><code>icons</code></td><td><code>{"条目标题": "图片路径"}</code></td><td>按条目标题替换首页功能图标，Compose 列表与旧 View 列表都生效</td></tr>
</tbody>
</table></div>
""",
}
PAGES["plugin/native-ui.html"] = {
    "title": "原生界面改写与页签",
    "desc": "插件/主题包改原生界面的全部手段：底部导航新页签、任意控件改文案与样式、任意位置悬浮图片、功能图标替换，以及云控边界。",
    "plain": "不只是网页：插件能往底部导航加页签，也能直接改应用里原生页面的字、颜色、尺寸和显隐，还能在任意位置盖一张图。",
    "toc": [("tabs", "底部导航页签"), ("page", "页面怎么匹配"), ("find", "四步定位控件"), ("text", "改文字（Compose 生效）"), ("set", "能改哪些属性"), ("add", "插入新控件"), ("image", "悬浮图片"), ("icons", "替换功能图标"), ("example", "完整示例"), ("bluefish", "完整示例：蓝色大肥鱼"), ("cloud", "云控边界"), ("limits", "限制")],
    "html": """
<h1>原生界面改写与页签</h1>
<p class="lead">前面几篇讲的是网页层：插件页、CSS/JS 注入。这一篇讲另一半 —— 直接改应用自己的原生界面。两块能力都在 <code>contributes</code> 里声明，不需要写一行 Java。</p>

<h2 id="tabs">底部导航页签</h2>
<p>写 <code>contributes.tabs</code>，装好后重启应用，底部导航会在内置 5 个页签右边多出你的页签，点开就是插件自己的页面。</p>
<pre><code>"tabs": [
  { "title": "皮肤面板", "page": "assets/panel.html", "icon": "ic_nav_all" }
]</code></pre>
<ul>
  <li><code>title</code>：页签文字，必填；空字符串会被忽略。</li>
  <li><code>page</code>：插件目录内的页面，缺省用清单里的 <code>entry</code>。</li>
  <li><code>icon</code>：只能填<b>应用内置 drawable 名</b>（如 <code>ic_nav_all</code>、<code>ic_plaza</code>）。插件自带的 PNG 变不成资源 id，填错或不填统一用默认图标。</li>
  <li>最多 <b>4 个</b>，超出的忽略 —— 底部导航挤成一排按钮就没法用了。</li>
  <li>只读<b>已启用</b>插件：停用或云端关闭后页签立刻消失，不会留点不动的空壳。</li>
</ul>

<h2 id="page">页面怎么匹配</h2>
<p>每条 <code>ui</code> 规则都有 <code>page</code> 字段，有三种写法：</p>
<div class="table-wrap"><table>
<thead><tr><th>写法</th><th>含义</th></tr></thead>
<tbody>
<tr><td><code>"*"</code></td><td>所有页面都套用</td></tr>
<tr><td><code>"MainActivity"</code> / <code>"LocalPlayerActivity"</code></td><td>按 Activity 简单类名精确匹配</td></tr>
<tr><td><code>"local-player"</code> / <code>"plaza"</code> / <code>"main"</code></td><td>别名，内部转成对应 Activity</td></tr>
</tbody>
</table></div>

<h2 id="find">四步定位控件</h2>
<p><code>find</code> 写一个条件即可，四条都写时按 <code>tag → text → cls → id</code> 顺序取第一个命中的：</p>
<div class="table-wrap"><table>
<thead><tr><th>条件</th><th>匹配规则</th><th>例子</th></tr></thead>
<tbody>
<tr><td><code>tag</code></td><td>前缀匹配 View 的 tag</td><td><code>{"tag": "slot:title"}</code>、<code>{"tag": "icon:"}</code></td></tr>
<tr><td><code>text</code></td><td>TextView 文本<b>包含</b>该串</td><td><code>{"text": "全部"}</code></td></tr>
<tr><td><code>id</code></td><td>资源 id 名精确匹配</td><td><code>{"id": "btn_play"}</code></td></tr>
<tr><td><code>cls</code></td><td>类名包含该串</td><td><code>{"cls": "ImageView"}</code></td></tr>
</tbody>
</table></div>
<p>宿主会递归遍历整棵 View 树（最多 60 层），同一条件命中的所有控件都会被改 —— 想只改一处，条件写具体一点。</p>

<h2 id="text">改文字（Compose 页面也生效）</h2>
<p>Compose 页面不是 View 树，<code>find</code>/<code>set</code> 遍历不到里面的控件。这类页面改成在读数据时先问一次插件：宿主把页签名、首页大标题、页签说明、搜索占位、功能卡标题都交给 <code>PluginUi.text()</code> 过一遍，命中 <code>find.text</code> 就换成 <code>set.text</code>。</p>
<div class="table-wrap"><table>
<thead><tr><th>能改的文字</th><th>原文示例</th></tr></thead>
<tbody>
<tr><td>底部页签名</td><td>全部 / 免费 / 白名单功能 / 关于 / 资源</td></tr>
<tr><td>首页大标题</td><td>工具箱</td></tr>
<tr><td>页签说明与统计行</td><td>顶部那段说明、数量统计</td></tr>
<tr><td>搜索占位</td><td>搜功能、站点、分类（如：皮肤 / 存档 / 光影）</td></tr>
<tr><td>功能卡标题</td><td>每个工具卡的标题，按原文精确匹配</td></tr>
</tbody>
</table></div>
<pre><code>{
  "ui": [
    { "page": "*", "find": { "text": "工具箱" }, "set": { "text": "蓝色大肥鱼" } },
    { "page": "*", "find": { "text": "本地播放器" }, "set": { "text": "鲸歌播放器" } }
  ]
}</code></pre>
<ul>
  <li><b>精确匹配</b>：<code>find.text</code> 必须与原文完全一致（含空格、标点），差一个字就不生效。</li>
  <li>同一条规则在 View 页面仍按「包含匹配」替换，在 Compose 页面按精确映射。</li>
  <li>只改写进规则的那几条，没写的保持原样；插件停用或云控关闭后立即恢复原文。</li>
</ul>

<h2 id="set">能改哪些属性</h2>
<div class="table-wrap"><table>
<thead><tr><th>属性</th><th>取值</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>text</code></td><td>字符串</td><td>改 TextView 文字</td></tr>
<tr><td><code>textColor</code></td><td><code>#RRGGBB</code></td><td>文字颜色</td></tr>
<tr><td><code>textSize</code></td><td>数字（sp）</td><td>字号</td></tr>
<tr><td><code>bgColor</code></td><td><code>#RRGGBB</code></td><td>背景色</td></tr>
<tr><td><code>corner</code></td><td>数字（dp）</td><td>圆角，配合 <code>bgColor</code> 使用</td></tr>
<tr><td><code>visible</code></td><td>true / false</td><td>显示或隐藏（隐藏后不占位）</td></tr>
<tr><td><code>enabled</code></td><td>true / false</td><td>可点或置灰</td></tr>
<tr><td><code>alpha</code></td><td>0 ~ 1</td><td>透明度</td></tr>
<tr><td><code>width</code> / <code>height</code></td><td>数字（dp，&gt;0 生效）</td><td>尺寸</td></tr>
<tr><td><code>padding</code></td><td>数字（dp）</td><td>四边内边距</td></tr>
<tr><td><code>tint</code></td><td><code>#RRGGBB</code></td><td>ImageView 着色</td></tr>
<tr><td><code>rotation</code> / <code>scale</code> / <code>elevation</code></td><td>数字</td><td>旋转角度 / 缩放 / 阴影高度</td></tr>
<tr><td><code>click</code></td><td>字符串</td><td>绑定点击：<code>url:https://…</code> 打开链接、<code>service:名字</code> 调插件服务、<code>close</code> 关闭当前页</td></tr>

</tbody>
</table></div>


<h2 id="add">在任意位置插入新控件</h2>
<p><code>set</code> 是改已有控件；<code>add</code> 是<b>在命中的控件旁边加新控件</b> —— 按钮、标签、提示条、卡片都行，单个对象或数组都可以。</p>
<pre><code>{
  "page": "*",
  "find": { "text": "导出" },
  "add": {
    "text": "蓝色大肥鱼 · 一键美化",
    "textSize": 13,
    "textColor": "#FFFFFF",
    "bgColor": "#2F6BFF",
    "corner": 12,
    "padding": 8,
    "bold": true,
    "where": "after",
    "click": "service:bluefish.greet"
  }
}</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>类型</th><th>默认</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>text</code></td><td>string</td><td><code>插件</code></td><td>控件文字</td></tr>
<tr><td><code>textSize</code></td><td>数字（sp）</td><td>13</td><td>字号</td></tr>
<tr><td><code>textColor</code></td><td><code>#RRGGBB</code></td><td><code>#2F6BFF</code></td><td>文字颜色</td></tr>
<tr><td><code>bgColor</code></td><td><code>#RRGGBB</code> / <code>#AARRGGBB</code></td><td>透明</td><td>背景色（写了才画底）</td></tr>
<tr><td><code>corner</code></td><td>数字（dp）</td><td>0</td><td>圆角（单独写也会画底，默认底色 <code>#142F6BFF</code>）</td></tr>
<tr><td><code>padding</code></td><td>数字（dp）</td><td>10</td><td>四边内边距</td></tr>
<tr><td><code>bold</code></td><td>bool</td><td>false</td><td>加粗</td></tr>
<tr><td><code>where</code></td><td>string</td><td>见说明</td><td><code>append</code> 加进命中容器末尾 / <code>prepend</code> 容器开头 / <code>before</code> 插在命中控件前面 / <code>after</code> 插在后面；不写时：命中 ViewGroup → <code>append</code>，命中普通控件 → <code>after</code></td></tr>
<tr><td><code>click</code></td><td>string</td><td>—</td><td><code>url:https://…</code> 打开链接 / <code>service:&lt;服务名&gt;</code> 调插件服务 / <code>close</code> 关闭当前页面</td></tr>
</tbody>
</table></div>
<h3>一次插多个</h3>
<pre><code>{
  "page": "MainActivity",
  "find": { "tag": "slot:toolbar" },
  "add": [
    { "text": "主题设置", "where": "append", "click": "url:https://example.com/theme" },
    { "text": "刷新主题", "where": "append", "click": "service:bluefish.reset" }
  ]
}</code></pre>
<ul>
  <li>规则每次页面 resume 都会重新套用；插入的控件带固定 tag（<code>aff_add:&lt;插件id&gt;:&lt;规则哈希&gt;</code>），已存在就跳过，<b>不会叠出一排重复按钮</b>。</li>
  <li>插入的控件默认是普通 <code>TextView</code>；要改它的样式直接写在上面的字段里，不需要再写一条 <code>set</code> 规则。</li>
  <li><code>click</code> 里的服务由插件脚本 <code>AFF.registerService</code> 或原生 <code>onRegisterServices</code> 注册；服务没注册时点击无效果。</li>
  <li>插件停用 / 云控下架后规则失效，界面回到原生样子（下次 resume 时不再插入，已插入的随页面重建消失）。</li>
</ul>

<h2 id="image">悬浮图片</h2>
<p>在任意页面的任意位置盖一张图，图片放在插件目录里：</p>
<pre><code>{ "page": "MainActivity",
  "image": { "src": "images/banner.png", "x": 16, "y": 120, "w": 320, "h": 90, "gravity": "top|start" } }</code></pre>
<ul>
  <li><code>x</code> / <code>y</code> / <code>w</code> / <code>h</code> 单位都是 dp；<code>w</code>、<code>h</code> 为 0 时按原图尺寸。</li>
  <li><code>gravity</code> 支持 <code>top</code>、<code>bottom</code>、<code>start</code>、<code>end</code>、<code>center</code> 用 <code>|</code> 组合，缺省 <code>top|start</code>。</li>
  <li>这一层挂在页面最上面，但<b>不接收触摸</b> —— 滑动、点击照样落到下面的真实控件上。</li>
  <li>Compose 页也盖得住（Compose 内部控件遍历不到，但这一层永远在最上面）。</li>
  <li>每次页面回到前台会重建，不会越积越多。</li>
</ul>

<h2 id="icons">替换功能图标</h2>
<pre><code>"icons": { "真实世界生成": "images/icon_real.png" }</code></pre>
<p>键是首页条目的显示标题，值是插件目录内的图片。新版 Compose 列表和旧 View 列表两条路径都生效，尺寸与着色口径跟原生图标一致，换图不会让列表节奏错乱。标题写错就不生效（不会报错）。</p>

<h2 id="example">完整示例</h2>
<pre><code>"contributes": {
  "tabs": [
    { "title": "我的面板", "page": "assets/panel.html", "icon": "ic_nav_all" }
  ],
  "icons": {
    "真实世界生成": "images/icon_real.png",
    "存档转 3D 模型": "images/icon_save.png"
  },
  "ui": [
    { "page": "*", "find": { "text": "全部" },
      "set": { "text": "我的工具", "textColor": "#FF3366" } },

    { "page": "LocalPlayerActivity", "find": { "tag": "slot:title" },
      "set": { "text": "我的播放器", "textSize": 20 } },

    { "page": "MainActivity",
      "image": { "src": "images/banner.png", "x": 16, "y": 120, "w": 320, "h": 90 } }
  ]
}</code></pre>

<h2 id="bluefish">完整示例：蓝色大肥鱼</h2>
<p>前面是分项能力。这里给一个<b>能直接导入、整包跑通</b>的界面定制插件 —— 把工具箱改成「蓝色大肥鱼」：换标题、换页签名、换两个功能图标、首页盖一张横幅。整包 5 个文件，不写一行 Java。</p>

<h3>目录结构</h3>
<pre><code>bluefish/
├── manifest.json
├── assets/
│   └── index.html          # 入口页（必须存在；只做界面定制时放个说明页即可）
└── images/
    ├── banner.png          # 首页横幅
    ├── icon_real.png       # 替换「真实世界生成」的图标
    └── icon_save.png       # 替换「存档转 3D 模型」的图标</code></pre>

<h3>manifest.json</h3>
<pre><code>{
  "id": "com.example.bluefish",
  "name": "蓝色大肥鱼 · 界面定制",
  "version": "1.0.0",
  "entry": "assets/index.html",
  "description": "把工具箱改成蓝色大肥鱼：换标题、换图标、首页加横幅。",
  "author": { "name": "示例作者", "homepage": "https://github.com/151shi23/AshenFlameFoundry" },
  "contributes": {
    "ui": [
      { "page": "*", "find": { "text": "工具箱" },
        "set": { "text": "蓝色大肥鱼" } },
      { "page": "*", "find": { "text": "全部" },
        "set": { "text": "大肥鱼", "textColor": "#2F6BFF" } },
      { "page": "*", "find": { "text": "本地播放器" },
        "set": { "text": "鲸歌播放器" } },
      { "page": "*", "find": { "text": "搜功能、站点、分类（如：皮肤 / 存档 / 光影）" },
        "set": { "text": "搜蓝色大肥鱼的宝贝" } },
      { "page": "MainActivity",
        "image": { "src": "images/banner.png", "x": 16, "y": 120, "w": 320, "h": 90, "gravity": "top|start" } }
    ],
    "icons": {
      "真实世界生成": "images/icon_real.png",
      "存档转 3D 模型": "images/icon_save.png"
    }
  }
}</code></pre>

<h3>每条规则在改什么</h3>
<div class="table-wrap"><table>
<thead><tr><th>规则</th><th>作用页面</th><th>效果</th><th>匹配方式</th></tr></thead>
<tbody>
<tr><td><code>工具箱 → 蓝色大肥鱼</code></td><td>全部</td><td>首页大标题</td><td>Compose 页精确匹配，View 页包含匹配</td></tr>
<tr><td><code>全部 → 大肥鱼</code> + 颜色</td><td>全部</td><td>底部第一个页签名变蓝</td><td>同上；颜色只对 View 页签生效</td></tr>
<tr><td><code>本地播放器 → 鲸歌播放器</code></td><td>全部</td><td>功能卡标题与页签</td><td>精确匹配原文</td></tr>
<tr><td><code>搜索占位 → 搜蓝色大肥鱼的宝贝</code></td><td>全部</td><td>首页搜索框占位文字</td><td>必须整句一致，差一个字不生效</td></tr>
<tr><td><code>image</code> 横幅</td><td>MainActivity</td><td>首页顶部盖一张图，不挡点击</td><td>只盖层，不改布局</td></tr>
<tr><td><code>icons</code> 两条</td><td>首页列表</td><td>两个功能卡换图标</td><td>键是显示标题，写错不报错、不生效</td></tr>
</tbody>
</table></div>

<h3>assets/index.html（入口页）</h3>
<pre><code>&lt;!doctype html&gt;
&lt;meta charset="utf-8"&gt;
&lt;title&gt;蓝色大肥鱼&lt;/title&gt;
&lt;body style="font-family:sans-serif;padding:24px;line-height:1.7"&gt;
  &lt;h2&gt;蓝色大肥鱼 · 界面定制&lt;/h2&gt;
  &lt;p&gt;这个插件只改界面，没有自己的页面功能。&lt;br&gt;
     想关闭定制：到插件中心停用本插件，界面立刻恢复原样。&lt;/p&gt;
&lt;/body&gt;</code></pre>
<p>入口页不需要复杂逻辑：宿主只要求 <code>entry</code> 指向的文件存在。它出现在插件中心与首页卡片里，用户点开能看到说明就够了。</p>

<h3>安装与验证</h3>
<ol class="steps">
  <li>把 <code>bluefish/</code> 里的内容打包成 zip —— <b>manifest.json 必须在 zip 根目录</b>，不能多套一层 <code>bluefish/</code>。</li>
  <li>传到手机 → 插件中心 →「导入插件（.zip）」→ 选中这个包。</li>
  <li><b>重启应用</b>（页签与图标在启动时读取）。</li>
  <li>看效果：首页大标题变成「蓝色大肥鱼」、底部第一个页签变成「大肥鱼」、首页出现横幅、两个功能卡换了图标。</li>
  <li>到插件中心停用 → 界面立刻恢复原文；重新启用 → 恢复定制。</li>
</ol>

<h3>为什么不生效</h3>
<div class="table-wrap"><table>
<thead><tr><th>现象</th><th>原因</th><th>处理</th></tr></thead>
<tbody>
<tr><td>大标题没变，其它改了</td><td><code>find.text</code> 没对上原文（差空格/标点）</td><td>原文是「工具箱」三个字，照抄；Compose 页是精确匹配</td></tr>
<tr><td>图标没换</td><td><code>icons</code> 的键不是首页显示标题</td><td>用功能卡的完整标题，如「真实世界生成」</td></tr>
<tr><td>横幅没出现</td><td><code>page</code> 写成了别名或路径</td><td><code>image</code> 的 <code>page</code> 用 Activity 类名 <code>MainActivity</code></td></tr>
<tr><td>装完没变化</td><td>没重启 / 插件没启用</td><td>重启应用，确认插件中心里是「已启用」</td></tr>
<tr><td>部分文字恢复原样</td><td>插件被云控停用或下架</td><td>停用即失效是设计行为，不是 bug</td></tr>
</tbody>
</table></div>

<h3>升级版：加上 JS 运行时（主题计算 + 事件 + 服务）</h3>
<p>纯声明式只能改字和图标。同一个插件补上 <code>script</code> 后，还能<b>算主题、订阅事件、注册服务</b>：</p>
<pre><code>{
  "id": "com.example.bluefish",
  "name": "蓝色大肥鱼 · 界面定制",
  "version": "1.1.0",
  "entry": "assets/index.html",
  "script": "main.js",
  "contributes": {
    "theme": { "file": "theme.json" },
    "ui": [ ... 同上面的规则 ... ]
  }
}</code></pre>
<pre><code>// theme.json —— 预制字段兜底，script 算出的值会覆盖它们
{ "accent": "#2F6BFF", "script": "theme.js" }

// theme.js —— 宿主 JS 运行时执行，按深浅色给不同强调色
AFF.themeTokens = function () {
  var dark = AFF.theme().dark;
  return { accent: dark ? '#7AA2FF' : '#2F6BFF', radius: 18 };
};

// main.js —— 订阅事件 + 注册服务
AFF.on('app_start', function () { AFF.log('bluefish ready'); });

AFF.registerService('bluefish.greet', function (name) {
  return 'hello ' + (name || 'world');
});</code></pre>
<p>验证：<code>AFF.callService('bluefish.greet','aff')</code> 返回 <code>{"ok":true,"value":"hello aff"}</code>；插件停用后返回 <code>{"ok":false,"code":"DISABLED"}</code>。</p>

<h3>这套做法的边界</h3>
<ul>
  <li>只能改<b>文字、颜色、尺寸、显隐、图标、悬浮图</b>，不能给原生页面加按钮或交互逻辑 —— 这是声明式改写的天花板。</li>
  <li>需要复杂界面就写插件自己的 HTML 页，挂进底部页签（<code>contributes.tabs</code>）。</li>
  <li>改的是<b>显示</b>，不是功能：用户停用插件，一切回到原样。</li>
  <li>JS 运行时同样受云控约束：停用 / 下架 / 总开关关闭 → 运行时销毁，主题与服务立即失效。</li>
</ul>

<h2 id="cloud">云控边界</h2>
<p>这一条不开放，插件改不了：</p>
<ul>
  <li><b>停用即失效</b>：插件被用户停用或被云端关闭/下架后，它声明的页签、<code>ui</code> 规则、<code>icons</code>、悬浮层全部立刻失效，界面回到原生样子。</li>
  <li><b>总开关优先</b>：插件系统总开关关闭时，上面所有能力一起停用。</li>
</ul>
<p>插件可以自己选择不读取云控下发的参数，但绕不过「停用即失效」这条。</p>

<h2 id="limits">限制</h2>
<ul>
  <li>原生界面改写是<b>声明式</b>的：能改外观、文案、位置，不能在原生页里执行插件代码。原生页面没有 WebView 那样的隔离边界，能执行代码等于把宿主交出去 —— 需要复杂交互请写进插件自己的 HTML 页面。</li>
  <li>Compose 页面的内部控件无法按 View 遍历改（Compose 不是 View 树）；这些页面能改的是 <code>image</code> 悬浮层，以及页面主动读取的 <code>slot</code> 配置（如本地播放器的标题、封面、强调色）。</li>
  <li>页签的导航目的地在每次启动时动态生成，进程被杀后恢复现场会退回第一个页签。</li>
  <li>装/卸插件后需要重启应用，页签与图标才会刷新。</li>
</ul>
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
<p class="lead">插件页里用 <code>window.AFFPlugin</code> 调宿主能力。所有方法同步返回（JS 桥线程执行），失败返回错误码 JSON。按场景查的可复制脚本见 <a href="cookbook.html">能力实战手册</a>。</p>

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
<tr><td><code>hostTools()</code></td><td>无</td><td>列出宿主可用功能（本地功能注册表 + 内置 47 个本地功能）：<code>{ok,tools:[{key,title,desc,flag,source}]}</code></td></tr>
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
<tr><td><code>pluginReadFile(relPath)</code></td><td>读取数据目录里的文件；返回 <code>{ok,size,base64}</code> 或 <code>NOT_FOUND / TOO_LARGE</code></td></tr>
<tr><td><code>pluginAssetRead(relPath)</code></td><td>读取安装包内的只读文件（如内容包）；返回 <code>{ok,size,base64}</code></td></tr>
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
PAGES["plugin/quickstart.html"] = {
    "title": "5 分钟做一个插件",
    "desc": "从零做一个能用的网页插件：建目录、写 manifest.json、写入口页调用 window.AFFPlugin、打包 zip、导入手机验证，再逐步加站点、主题与内容包。",
    "plain": "做一个插件就是建一个文件夹：放一个说明文件 manifest.json，再放一个网页文件 index.html。把文件夹压成 zip，传到手机从插件中心导入，首页就多出你的工具。",
    "toc": [("need", "开始前准备"), ("dir", "第 1 步：建目录"), ("manifest", "第 2 步：写 manifest.json"), ("page", "第 3 步：写入口页"), ("zip", "第 4 步：打包 zip"), ("install", "第 5 步：导入手机验证"), ("more", "继续加：界面 / 主题 / 设置 / 导出"), ("next", "下一步")],
    "html": """
<h1>5 分钟做一个插件</h1>
<p class="lead">目标：做一个「便签」插件——能保存文字、弹出宿主提示、复制到剪贴板、并把内容存成下载目录里的文件。全程只用到 HTML + JavaScript。</p>

<h2 id="need">开始前准备</h2>
<ul>
  <li>电脑上任意文本编辑器（VS Code、记事本都行）。</li>
  <li>Python 3（只用来把文件夹压成 zip；用系统压缩工具也行，注意见第 4 步）。</li>
  <li>手机装了工具箱，能进入「关于 → 快捷入口 → 插件中心」。</li>
</ul>

<h2 id="dir">第 1 步：建目录</h2>
<p>新建一个文件夹 <code>my-note-plugin/</code>，里面先放两个文件：</p>
<pre><code>my-note-plugin/
├─ manifest.json
└─ assets/
   └─ index.html</code></pre>
<p><code>assets</code> 只是习惯叫法；入口文件放在哪里都行，只要 <code>manifest.json</code> 的 <code>entry</code> 写得对。</p>

<h2 id="manifest">第 2 步：写 manifest.json</h2>
<pre><code>{
  "id": "com.example.mynote",
  "name": "我的便签",
  "version": "1.0.0",
  "apiVersion": 1,
  "entry": "assets/index.html",
  "description": "保存文字到手机里的小便签",
  "author": { "name": "你的名字" },
  "permissions": ["storage.write", "clipboard"],
  "screenOrientation": "auto",
  "contributes": {
    "tools": [
      { "key": "note", "title": "我的便签", "desc": "记一句话，存到下载目录" }
    ],
    "sites": [
      { "title": "示例站点", "desc": "顺便加到在线工具里", "url": "https://example.com", "cat": "w_sinc" }
    ]
  }
}</code></pre>
<ul>
  <li><code>id</code>：小写字母 / 数字 / 点，至少两段（反向域名写法），不能以 <code>plugin_</code> 开头，不能和内置功能 key 重复。</li>
  <li><code>entry</code>：入口页相对路径，包里必须存在这个文件。</li>
  <li><code>permissions</code>：只写用到的。这里保存文件要 <code>storage.write</code>，写剪贴板要 <code>clipboard</code>；存储、提示、确认框不需要权限。</li>
  <li><code>contributes.tools</code>：每项生成一个首页工具卡 + 关于页快捷入口；<code>key</code> 只是工具标识，最终功能键是 <code>plugin_&lt;id&gt;_&lt;key&gt;</code>。</li>
</ul>

<h2 id="page">第 3 步：写入口页 assets/index.html</h2>
<p>页面运行在 WebView 的 <code>file://</code> 里，<code>window.AFFPlugin</code> 是宿主能力桥，所有方法同步返回（结果是 JSON 字符串或 boolean）。</p>
<pre><code>&lt;!DOCTYPE html&gt;
&lt;html lang="zh-CN"&gt;
&lt;head&gt;
&lt;meta charset="utf-8"&gt;
&lt;meta name="viewport" content="width=device-width, initial-scale=1"&gt;
&lt;title&gt;我的便签&lt;/title&gt;
&lt;style&gt;
  body { margin: 0; padding: 16px; background: #12141a; color: #e8ecf4;
         font-family: system-ui, sans-serif; }
  textarea { width: 100%; height: 120px; margin: 8px 0; padding: 10px;
             background: #1b1f29; color: #e8ecf4; border: 1px solid #2c3342; border-radius: 10px; }
  button { height: 40px; padding: 0 14px; margin: 0 8px 8px 0; border-radius: 9px;
           border: 1px solid #2c3342; background: #2a3346; color: #e8ecf4; }
  #out { white-space: pre-wrap; color: #8fd19e; font-size: 13px; }
&lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;h2&gt;我的便签&lt;/h2&gt;
&lt;textarea id="txt" placeholder="写点什么"&gt;&lt;/textarea&gt;
&lt;div&gt;
  &lt;button onclick="save()"&gt;保存&lt;/button&gt;
  &lt;button onclick="load()"&gt;读取&lt;/button&gt;
  &lt;button onclick="toClip()"&gt;复制&lt;/button&gt;
  &lt;button onclick="exportFile()"&gt;导出文件&lt;/button&gt;
  &lt;button onclick="poke()"&gt;提示&lt;/button&gt;
&lt;/div&gt;
&lt;div id="out"&gt;&lt;/div&gt;
&lt;script&gt;
  var api = window.AFFPlugin;
  function out(s) { document.getElementById('out').textContent = s; }

  function save() {
    var ok = api.storageSet('note', document.getElementById('txt').value);
    out(ok ? '已保存' : '保存失败');
  }
  function load() {
    var r = JSON.parse(api.storageGet('note'));
    document.getElementById('txt').value = r.value || '';
    out('已读取');
  }
  function toClip() {
    out(api.copy(document.getElementById('txt').value) ? '已复制到剪贴板' : '复制失败（检查 clipboard 权限）');
  }
  function exportFile() {
    var text = document.getElementById('txt').value;
    var b64 = btoa(unescape(encodeURIComponent(text)));   // UTF-8 转 base64
    var r = JSON.parse(api.saveFile('notes/' + Date.now() + '.txt', b64));
    out(r.ok ? ('已写入 ' + r.path) : ('写入失败：' + r.code));
  }
  function poke() {
    api.toast('来自我的便签');
    out(JSON.stringify(JSON.parse(api.getInfo()), null, 2));
  }
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;</code></pre>
<div class="callout"><b>base64 小工具</b>：<code>btoa(unescape(encodeURIComponent(str)))</code> 把中文文本安全转成 base64；读回时用 <code>decodeURIComponent(escape(atob(b64)))</code>。</div>

<h2 id="zip">第 4 步：打包 zip</h2>
<p><b>zip 根目录必须直接是 <code>manifest.json</code></b>，不能把外层文件夹一起压进去。用 Python 最稳：</p>
<pre><code>cd my-note-plugin
python -c "import zipfile,os; z=zipfile.ZipFile('../my-note-plugin.zip','w',zipfile.ZIP_DEFLATED); [z.write(os.path.join(r,f), os.path.relpath(os.path.join(r,f),'.').replace(chr(92),'/')) for r,_,fs in os.walk('.') for f in fs]; z.close()"</code></pre>
<p>自检：<code>python -c "import zipfile;print(zipfile.ZipFile('my-note-plugin.zip').namelist())"</code>，第一条应该是 <code>manifest.json</code>。</p>

<h2 id="install">第 5 步：导入手机验证</h2>
<ol class="steps">
  <li>把 <code>my-note-plugin.zip</code> 传到手机（数据线、聊天工具、网盘都行）。</li>
  <li>应用：关于 → 快捷入口 → 插件中心 → 「导入插件（.zip）」→ 选这个 zip。</li>
  <li>弹窗显示「已安装 我的便签 1.0.0」即成功；失败会写明原因（见 <a href="troubleshoot.html">报错与排查</a>）。</li>
  <li>首页会出现「我的便签」卡片；点开就是你的页面。试试点「保存 / 读取 / 复制 / 导出文件 / 提示」。</li>
  <li>导出文件应出现在 <code>Download/MinewaysMobile/插件/我的便签/notes/</code>。</li>
</ol>

<h2 id="more">继续加：界面 / 主题 / 设置 / 导出</h2>
<ul>
  <li><b>改宿主界面</b>：manifest 的 <code>contributes.ui</code> 一条规则就能改任意页面的文字 / 颜色 / 尺寸，或在控件旁插新按钮：
    <code>{ "page": "*", "find": { "text": "工具箱" }, "set": { "text": "我的工具箱" } }</code>；
    插入控件用 <code>"add": { "text": "我的按钮", "click": "url:https://example.com" }</code>。见 <a href="native-ui.html">原生界面改写</a>。</li>
  <li><b>宿主脚本（AFF）</b>：manifest 写 <code>"script": "main.js"</code>，脚本里 <code>AFF.on('export_after', fn)</code> 订阅事件、<code>AFF.registerService(name, fn)</code> 注册服务、<code>AFF.provide(point, id, title, desc)</code> 插条目。见 <a href="host-script.html">宿主 JS 运行时</a>。</li>
  <li><b>设置页加项目</b>：manifest 写 <code>"settings": [{ "key": "glow", "title": "发光描边", "type": "switch", "default": true }]</code>，设置页「插件设置」里就出现开关；脚本用 <code>AFF.getSetting('glow','true')</code> 读值。见 <a href="host-script.html#settings">设置项</a>。</li>
  <li><b>主题自绘背景</b>：主题 JSON 写 <code>"backdrop": "themes/backdrop.html"</code>，用 CSS / Canvas / SVG 画背景与动画，盖在所有页面最上层且不挡触摸。见 <a href="theme.html#backdrop">主题自绘</a>。</li>
  <li><b>导出过程切入</b>：脚本里 <code>AFF.on('export_grid', fn)</code> 用 <code>AFF.readFile / writeFile</code> 改 OBJ / MTL，<code>AFF.on('export_texture', fn)</code> 用 <code>AFF.writeBase64</code> 覆盖贴图，<code>AFF.on('export_options', fn)</code> 返回 <code>{opts}</code> 改写内核选项。见 <a href="host-script.html#export">导出过程切入</a>。</li>
  <li><b>站点</b>：已经写在 <code>contributes.sites</code>，首页「在线工具」里能看到；<code>cat</code> 不填默认 <code>w_sinc</code>。</li>
  <li><b>主题包</b>：放 <code>themes/seed.json</code>，在 manifest 加 <code>"theme": {"file":"themes/seed.json","name":"我的主题"}</code>，导入后在插件中心选它，整个应用界面跟着变。字段见 <a href="theme.html">主题包规范</a>。</li>
  <li><b>内容包</b>：放 <code>data/notes.json</code>，manifest 里写 <code>"content":[{"key":"notes","title":"便签模板","file":"data/notes.json"}]</code>，页面里用 <code>pluginAssetRead('data/notes.json')</code> 读出来。见 <a href="content.html">内容包与插件数据</a>。</li>
  <li><b>页面注入</b>：<code>"inject":[{"pages":["web:*"],"css":"inject/a.css","js":"inject/a.js"}]</code> 可改其它 WebView 页面的样式/行为。见 <a href="inject.html">页面注入指南</a>。</li>
</ul>

<h2 id="next">下一步</h2>
<ul>
  <li>把示例插件从头看一遍：<a href="sample.html">示例插件逐行讲</a>。</li>
  <li>想一次看满全部扩展点：<a href="bluefish.html">实战：蓝色大肥鱼全解</a>（主题令牌 + Canvas 自绘 + 设置项 + 导出切入 + 插槽 + 服务）。</li>
  <li>要调宿主更多能力：<a href="cookbook.html">能力实战手册</a>；完整方法表：<a href="api.html">插件 API 参考</a>。</li>
  <li>要写原生代码（dex / so）：<a href="native.html">原生插件开发指南</a>。</li>
</ul>
""",
}

PAGES["plugin/sample.html"] = {
    "title": "示例插件逐行讲",
    "desc": "仓库 plugin-sample/ 四合一示例的完整拆解：一个网页工具、一个站点、一个主题包、一个内容包、一条注入，以及打包好的 zip 在哪、怎么改。",
    "plain": "示例插件一次演示了四种扩展形态：网页工具、站点、主题包、内容包，还带一条注入。把它解压开照着改，就是最快的学习方式。",
    "toc": [("where", "文件在哪"), ("tree", "目录与清单"), ("page", "入口页 index.html"), ("theme", "主题包 seed.json"), ("content", "内容包 tutorial.json"), ("inject", "注入文件"), ("modify", "改造成自己的插件"), ("repack", "重新打包")],
    "html": """
<h1>示例插件逐行讲</h1>
<p class="lead">示例插件 id 是 <code>com.aff.sample.fourinone</code>，名叫「示例四合一」，同时演示网页功能 + 站点合集 + 主题包 + 内容包 + 页面注入。</p>
<div class="callout"><b>想要更完整的示例？</b>这一页讲的是最小可运行插件（页面 + 主题 + 内容包 + 注入）；<a href="bluefish.html">实战：蓝色大肥鱼全解</a> 把宿主 JS 运行时、自绘背景、设置页项目、导出过程切入、插槽、服务全部走了一遍。</div>

<h2 id="where">文件在哪</h2>
<ul>
  <li>源码目录：应用仓库根目录下的 <code>plugin-sample/</code>。</li>
  <li>打包好的 zip：<code>产物/plugin-sample-fourinone.zip</code>，可直接传到手机导入。</li>
</ul>

<h2 id="tree">目录与清单</h2>
<pre><code>plugin-sample/
├─ manifest.json
├─ assets/index.html
├─ themes/seed.json
├─ data/tutorial.json
└─ inject/sample.css
   inject/sample.js</code></pre>
<p><code>manifest.json</code> 的关键段：</p>
<pre><code>{
  "id": "com.aff.sample.fourinone",
  "name": "示例四合一",
  "version": "1.0.0",
  "apiVersion": 1,
  "entry": "assets/index.html",
  "author": { "name": "AshenFlame Foundry", "homepage": "https://github.com/151shi23/AshenFlameFoundry" },
  "permissions": ["storage.read", "storage.write", "share", "clipboard", "notify", "network"],
  "screenOrientation": "auto",
  "hideSourceBar": false,
  "contributes": {
    "tools": [{ "key": "sample", "title": "示例工具", "desc": "演示 window.AFFPlugin 能力桥的网页插件" }],
    "sites": [{ "title": "示例站点", "desc": "演示站点收录：在首页在线工具里出现", "url": "https://example.com", "cat": "w_sinc" }],
    "theme": { "file": "themes/seed.json", "name": "示例主题" },
    "content": [{ "key": "tutorial", "title": "示例内容包", "file": "data/tutorial.json" }],
    "inject": [{ "pages": ["plugin"], "css": "inject/sample.css", "js": "inject/sample.js" }]
  }
}</code></pre>
<ul>
  <li><code>permissions</code> 六项：选文件、写文件、分享、剪贴板、通知、网络——常用权限一次写全，方便演示；实际插件只写用到的。</li>
  <li><code>tools</code> 的 <code>key</code> 是 <code>sample</code>，最终功能键为 <code>plugin_com_aff_sample_fourinone_sample</code>，首页卡片与关于页快捷入口都会出现。</li>
  <li><code>theme.file</code> / <code>content[].file</code> / <code>inject[].css|js</code> 都是相对插件根目录的路径，安装时会校验文件存在。</li>
</ul>

<h2 id="page">入口页 index.html</h2>
<p>页面分四块卡片，对应能力桥的几类方法：</p>
<div class="table-wrap"><table>
<thead><tr><th>函数</th><th>调用的桥方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>saveNote()</code> / <code>loadNote()</code></td><td><code>storageSet</code> / <code>storageGet</code></td><td>把文本框内容存进插件自己的 SharedPreferences（<code>aff_plugin_com_aff_sample_fourinone</code>），不需要权限</td></tr>
<tr><td><code>demoToast()</code></td><td><code>toast</code></td><td>宿主风格提示</td></tr>
<tr><td><code>demoCopy()</code></td><td><code>copy</code></td><td>写剪贴板，需要 <code>clipboard</code></td></tr>
<tr><td><code>demoShare()</code></td><td><code>share</code></td><td>系统分享文本，需要 <code>share</code></td></tr>
<tr><td><code>demoNotify()</code></td><td><code>notify</code></td><td>独立通知渠道，需要 <code>notify</code></td></tr>
<tr><td><code>demoInfo()</code></td><td><code>getInfo</code> + <code>theme</code></td><td>插件信息与当前主题（含主题包色板）</td></tr>
</tbody>
</table></div>
<p>页面初始化时读取主题并跟随配色：</p>
<pre><code>var t = JSON.parse(api.theme());
if (t.accent) document.documentElement.style.setProperty('--accent', t.accent);
if (t.dark === false) { document.body.style.background = '#f4f6fa'; document.body.style.color = '#141a24'; }</code></pre>
<p>宿主在页面加载完成后还会注入 <code>window.__AFF_THEME__ = {dark:true, accent:'#rrggbb'}</code>，两种方式都能拿到深浅色与强调色。</p>

<h2 id="theme">主题包 themes/seed.json</h2>
<pre><code>{
  "accent": "#4f8cff",
  "background": "#0e1117",
  "surface": "#151a23",
  "textPrimary": "#e8ecf4",
  "textSecondary": "#b7c3d6",
  "textTertiary": "#8a97ab",
  "radius": 12,
  "gap": 12,
  "glassStrength": 0.6,
  "fontSize": 14
}</code></pre>
<p>选中后不仅插件页，宿主的首页、设置、关于等全部界面都会套用这套色板与圆角/间距/字号。字段说明见 <a href="theme.html">主题包规范</a>。</p>

<h2 id="content">内容包 data/tutorial.json</h2>
<pre><code>{
  "title": "示例内容包",
  "items": [
    { "k": "怎么用", "v": "示例插件展示网页工具、站点、主题与内容包四种形态。" },
    { "k": "怎么改", "v": "解压 zip，改 manifest.json 与 assets/index.html，再重新打包导入。" }
  ]
}</code></pre>
<p>插件页里用 <code>pluginAssetRead('data/tutorial.json')</code> 读它：返回 <code>{ok,size,base64}</code>，前端 <code>JSON.parse(decodeURIComponent(escape(atob(r.base64))))</code> 即可。</p>

<h2 id="inject">注入文件</h2>
<ul>
  <li><code>inject/sample.css</code>：这条示例只写了 <code>body::before</code> 占位，页面加载完成后会作为 <code>&lt;style&gt;</code> 追加到插件页。</li>
  <li><code>inject/sample.js</code>：在页面上下文里执行，打印 <code>window.__AFF_THEME__</code>。</li>
  <li>示例里 <code>pages</code> 写的是 <code>["plugin"]</code>，只注入插件页；改成 <code>["web:*"]</code> 就会注入所有内置 WebView 页面（见 <a href="inject.html">页面注入指南</a>）。</li>
</ul>

<h2 id="modify">改造成自己的插件</h2>
<ol class="steps">
  <li>复制整个 <code>plugin-sample/</code> 目录，改名为你的插件目录。</li>
  <li>改 <code>manifest.json</code>：<code>id</code> 换成你的反向域名（必须唯一，且不同于 <code>com.aff.sample.fourinone</code>，否则会被当成覆盖安装），<code>name</code> / <code>version</code> / <code>author</code> / <code>description</code> 一起改。</li>
  <li>改 <code>contributes</code>：保留需要的部分，删掉不需要的（例如不要站点就删 <code>sites</code> 与 <code>inject</code>）。</li>
  <li>改 <code>assets/index.html</code> 的界面与逻辑，按 <a href="cookbook.html">能力实战手册</a> 调需要的桥方法。</li>
  <li>按第 8 节重新打包、导入；同 id 升级直接导入即可覆盖。</li>
</ol>

<h2 id="repack">重新打包</h2>
<p>在插件目录<b>内部</b>打包（保证 <code>manifest.json</code> 在 zip 根）：</p>
<pre><code>cd plugin-sample
python -c "import zipfile,os; z=zipfile.ZipFile('../my-plugin.zip','w',zipfile.ZIP_DEFLATED); [z.write(os.path.join(r,f), os.path.relpath(os.path.join(r,f),'.').replace(chr(92),'/')) for r,_,fs in os.walk('.') for f in fs]; z.close()"</code></pre>
<p>然后插件中心 → 导入插件（.zip）→ 选 <code>my-plugin.zip</code>；成功后可到首页与「关于 → 快捷入口」看到入口，到插件中心顶部看到主题包选项。</p>
""",
}

PAGES["plugin/package.html"] = {
    "title": "目录结构与文件引用",
    "desc": "插件 zip 的规范目录、路径与文件引用规则、大小与编码要求、WebView 加载限制、包内文件怎么读、下载文件写在哪。",
    "plain": "插件就是一个 zip：根目录放 manifest.json，其余文件按清单里的相对路径摆放。路径不许跳出插件目录，zip 根不能多包一层文件夹。",
    "toc": [("tree", "标准目录"), ("rules", "路径与引用规则"), ("limits", "包体积与文件限制"), ("webview", "入口页的加载环境"), ("readasset", "读取包内文件"), ("writes", "写文件的两个去处"), ("encoding", "文本与编码")],
    "html": """
<h1>目录结构与文件引用</h1>
<p class="lead">插件的所有路径都相对 zip 根目录；安装时会逐条校验，越界或缺失直接拒装。</p>

<h2 id="tree">标准目录</h2>
<pre><code>my-plugin.zip
├─ manifest.json           # 必须有，且在 zip 根
├─ assets/                 # 可选：入口页与前端资源
│  ├─ index.html
│  ├─ app.js
│  ├─ style.css
│  └─ img/logo.png
├─ themes/                 # 可选：主题包 JSON
│  └─ seed.json
├─ data/                   # 可选：内容包数据
│  └─ tutorial.json
├─ inject/                 # 可选：注入用 CSS / JS
│  ├─ a.css
│  └─ a.js
├─ classes.dex             # 可选：原生 dex（也可叫 plugin.dex，或根目录任意 *.dex）
├─ plugin.dex
└─ libs/                   # 可选：原生 so（安装时校验 native.libs 里列的每个文件存在）
   └─ libcore.so</code></pre>
<p>目录名没有硬性要求——<code>entry</code>、<code>icon</code>、<code>theme.file</code>、<code>content[].file</code>、<code>inject[].css/js</code>、<code>native.libs</code> 都是相对插件根目录的路径，只要写到真实文件即可。</p>

<h2 id="rules">路径与引用规则</h2>
<ul>
  <li>所有路径使用 <code>/</code> 分隔；安装时会拒绝绝对路径（以 <code>/</code> 开头）与包含 <code>..</code> 的条目（zip slip）。</li>
  <li>路径以 <code>./</code> 开头会被规范化去掉；<code>manifest.json</code>、<code>./manifest.json</code> 都认。</li>
  <li><code>entry</code> 必须是相对路径且不能含 <code>..</code>，包内必须有对应文件。</li>
  <li><code>icon</code> 写了就必须存在；<code>native.libs</code> 列出的每个 so 都必须存在。</li>
  <li><code>theme.file</code> / <code>content[].file</code> / <code>inject[].css|js</code> 缺失时：主题/内容包不会被列出或读取失败；注入按失败计数（连续 3 次熔断）。</li>
  <li>清单里 <code>id</code> 不能与内置本地功能 key 冲突，也不能以 <code>plugin_</code> 开头。</li>
</ul>

<h2 id="limits">包体积与文件限制</h2>
<div class="table-wrap"><table>
<thead><tr><th>项目</th><th>上限</th></tr></thead>
<tbody>
<tr><td>zip 包体积</td><td>2 GB</td></tr>
<tr><td>解压后总体积</td><td>4 GB</td></tr>
<tr><td>zip 条目数（文件 + 目录）</td><td>200000</td></tr>
<tr><td>已安装插件数量</td><td>500 个</td></tr>
<tr><td><code>manifest.json</code> 大小</td><td>1 MB</td></tr>
<tr><td>原生 dex / so 单文件（扫描）</td><td>256 MB；超过会被判为不通过</td></tr>
<tr><td>注入 CSS / JS 单文件</td><td>8 MB</td></tr>
<tr><td>内容包 / 包内资源读取（<code>pluginAssetRead</code>）</td><td>64 MB / 次</td></tr>
<tr><td>下载目录写入（<code>saveFile</code>）</td><td>64 MB / 次（base64 解码后的字节）</td></tr>
</tbody>
</table></div>
<p class="note">条目的体积按 zip 头里记录的大小累加；解压时还会再按实际写出字节校验一次。</p>

<h2 id="webview">入口页的加载环境</h2>
<ul>
  <li>入口页用 <code>file://</code> 加载：WebView 开启 JavaScript、file access、从 file URL 访问与跨域访问、DOM Storage、Database、媒体自动播放；关闭缩放与桌面模式。</li>
  <li><b>相对路径可直接引用包内资源</b>：<code>img/a.png</code>、<code>app.js</code>、<code>style.css</code> 用常规 HTML 标签加载即可。</li>
  <li><b>ES module 注意</b>：<code>&lt;script type="module"&gt;</code> 从 <code>file://</code> 加载可能被 WebView 的 CORS 策略拦截。用普通 <code>&lt;script src=app.js&gt;</code>，或把依赖打成 IIFE 单文件；需要模块语法时也可内联在 <code>&lt;script type="module"&gt;...&lt;/script&gt;</code> 里。</li>
  <li>页面可直接使用 <code>localStorage</code>、<code>IndexedDB</code>、<code>canvas</code>、<code>WebGL</code>、音视频；<code>&lt;input type="file"&gt;</code> 在插件页里可用（宿主处理文件选择）。</li>
  <li>页面自己发起的 XHR / fetch 只适合读包内文件；联网请统一走 <code>AFFPlugin.fetch / fetchWithHeaders</code>（宿主代理、可审计）。</li>
  <li>页面链接不要指向宿主 <code>file://</code> 之外的位置；需要打开外部网页用 <code>AFFPlugin.openUrl(url)</code>。</li>
</ul>

<h2 id="readasset">读取包内文件</h2>
<p>除了用相对路径加载，还可以用桥方法把包内任意文件读成 base64（例如内容包 JSON、配置文件、二进制素材）：</p>
<pre><code>var r = JSON.parse(window.AFFPlugin.pluginAssetRead('data/tutorial.json'));
if (r.ok) {
  var text = decodeURIComponent(escape(atob(r.base64)));
  var json = JSON.parse(text);
}</code></pre>
<ul>
  <li>路径相对<b>插件安装目录</b>（zip 解压后的根）；不能越界（<code>..</code> 会被清洗并在越界时返回 <code>BAD_PATH</code>）。</li>
  <li>文件不存在返回 <code>NOT_FOUND</code>；超过 64 MB 返回 <code>TOO_LARGE</code>。</li>
  <li>包内文件是只读的——安装目录里的文件不能改写。</li>
</ul>

<h2 id="writes">写文件的两个去处</h2>
<div class="table-wrap"><table>
<thead><tr><th>去处</th><th>桥方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td>公共下载目录（用户可见）</td><td><code>saveFile(name, base64)</code></td><td>写到 <code>Download/MinewaysMobile/插件/&lt;插件名&gt;/</code>，<code>name</code> 可带子目录（如 <code>tex/a.png</code>）；需要 <code>storage.write</code> 权限；返回 <code>{ok,path,size}</code></td></tr>
<tr><td>插件专属数据目录（私有）</td><td><code>pluginWriteFile(rel, base64)</code> 等四个方法</td><td>写到 <code>files/plugin_data/&lt;flagId&gt;/</code>，可建子目录、读/列/删；无需权限；适合缓存、配置、数据库文件</td></tr>
</tbody>
</table></div>
<p>读用户选的文件用 <code>pickFile(mime)</code>（需要 <code>storage.read</code>），一次最多 64 MB。详细示例见 <a href="content.html">内容包与插件数据</a>。</p>

<h2 id="encoding">文本与编码</h2>
<ul>
  <li><code>manifest.json</code> 与主题 / 内容 JSON 用 UTF-8。</li>
  <li>zip 条目名用 UTF-8 最稳；Windows 压缩工具若产生 GBK 文件名，个别中文路径可能变化，建议用脚本打包。</li>
  <li>所有传给桥的 base64 都是标准 base64（<code>Base64.NO_WRAP</code> 输出）；空文件也会正常处理。</li>
</ul>
""",
}

PAGES["plugin/cookbook.html"] = {
    "title": "能力实战手册",
    "desc": "window.AFFPlugin 的实战脚本合集：环境信息、宿主工具联动、HTTP 请求与请求头、文件选择与保存、通知确认、剪贴板、数据目录、包内资源、后台任务、定时任务、插件互调、云控读取与错误码对照。",
    "plain": "这一页不讲概念，直接给能复制的脚本：想做哪件事，找到对应小节抄代码就行。所有桥方法都是同步调用，返回 JSON 字符串或 boolean。",
    "toc": [("common", "通用写法与错误码"), ("env", "环境与主题"), ("host", "联动宿主功能"), ("http", "网络请求"), ("files", "选文件、存文件、分享"), ("system", "通知、确认、震动、剪贴板"), ("data", "数据目录与包内资源"), ("native", "调用原生：任务与定时"), ("interop", "插件互调与云控"), ("errors", "错误码对照表")],
    "html": """
<h1>能力实战手册</h1>
<p class="lead">按「要做的事」查脚本。所有方法都定义在 <code>window.AFFPlugin</code> 上，同步执行；返回 JSON 字符串的用 <code>JSON.parse</code> 解。</p>

<h2 id="common">通用写法与错误码</h2>
<pre><code>var api = window.AFFPlugin;

function j(s) { try { return JSON.parse(s); } catch (e) { return { ok: false, code: 'BAD_JSON' }; } }

// 统一处理结果
function call(fn) {
  var r = fn();
  if (typeof r === 'string') r = j(r);
  if (r && r.ok === false) console.warn('调用失败', r.code || r.error);
  return r;
}</code></pre>
<p>权限不足返回 <code>{"ok":false,"code":"PERM_DENIED"}</code>；其余错误码见本页末尾的<a href="#errors">错误码对照表</a>。JSON 字符串结果返回后立刻解析，不要当对象直接取属性。</p>

<h2 id="env">环境与主题</h2>
<pre><code>// 插件自身信息
var info = call(function () { return api.getInfo(); });
// {ok, id, name, version, theme:{dark, accent, text, bg, pluginTheme?}}

// 当前主题（选了主题包时 accent 用主题色）
var t = call(function () { return api.theme(); });
document.documentElement.style.background = t.bg;
document.documentElement.style.color = t.text;
document.documentElement.style.setProperty('--accent', t.accent);

// 设备信息
var dev = call(function () { return api.deviceInfo(); });
// {model, brand, manufacturer, sdk, release, abis, versionName, versionCode, package, dark}</code></pre>

<h2 id="host">联动宿主功能</h2>
<p>宿主内置功能与已装插件的入口都可以查询和打开。返回的 key 可直接传给 <code>openTool</code>：</p>
<pre><code>// 1) 列出宿主可用功能（LocalFeatures 注册表 + 内置 47 个本地功能）
var list = call(function () { return api.hostTools(); });
// {ok:true, tools:[{key:'export', title:'存档导出', desc:'...', flag:'', source:'builtin'}, ...]}
console.log(list.tools.map(function (x) { return x.key + ' · ' + x.title; }).join('\n'));

// 2) 打开「存档转模型」等宿主动能（key 来自 hostTools）
var r1 = call(function () { return api.openTool('export', null); });
if (r1 && r1.code === 'NOT_FOUND') console.warn('该功能当前不可用');

// 3) 带 Intent extras 打开（具体 extra 名以宿主目标页面为准）
call(function () { return api.openTool('storage', '{"from":"plugin"}'); });

// 4) 用系统浏览器打开外部链接
api.openUrl('https://example.com');</code></pre>
<p>常见 key：<code>export</code>（存档转模型）、<code>world</code>（存档格式转换）、<code>plaza</code>（资源广场）、<code>preview</code>（3D 预览）、<code>png2model</code>、<code>skinstudio</code>、<code>storage</code>（存储中心）、<code>plugin_center</code>（插件中心）等；以 <code>hostTools()</code> 实际返回为准。</p>

<h2 id="http">网络请求</h2>
<p>需要 <code>network</code> 权限。支持 http / https，可带自定义请求头；响应与请求体上限 64 MB。</p>
<pre><code>// GET
var g = call(function () { return api.fetch('https://httpbin.org/get', 'GET', ''); });
// {ok:true, status:200, body:'{...}'}
if (g.ok) { var data = JSON.parse(g.body); }

// POST JSON
var body = JSON.stringify({ name: 'note', value: 1 });
var p = call(function () { return api.fetch('https://httpbin.org/post', 'POST', body); });

// 带请求头（Authorization / X-Api-Key / Content-Type 等）
var h = JSON.stringify({
  'Authorization': 'Bearer YOUR_TOKEN',
  'Content-Type': 'application/json'
});
var r = call(function () { return api.fetchWithHeaders('https://example.com/api', 'POST', body, h); });
if (!r.ok) {
  if (r.code === 'PERM_DENIED') console.warn('manifest 里缺 network 权限');
  else if (r.code === 'TOO_LARGE') console.warn('响应超过 64MB');
  else if (r.code === 'ONLY_HTTP') console.warn('只支持 http/https');
  else console.warn('网络错误', r.error);
}</code></pre>
<ul>
  <li>连接超时 30 秒、读取超时 120 秒；自动跟随重定向。</li>
  <li>响应是文本（UTF-8）；二进制请让服务端用 base64 返回，或把文件放到 <code>https</code> 后用插件自己的下载流程。</li>
  <li>请求头 JSON 的键值都会原样作为 HTTP 头；无效 JSON 会被忽略但不报错。</li>
</ul>

<h2 id="files">选文件、存文件、分享</h2>
<pre><code>// 1) 选文件（storage.read）：阻塞等待用户选择，最长 600 秒
var f = call(function () { return api.pickFile('image/*'); });
// 取消：{ok:false, code:'CANCELLED'}；成功：{ok:true, name, size, base64}
if (f.ok) {
  console.log('选了', f.name, f.size, '字节');
  // 2) 另存到公共下载目录（storage.write），name 可带子目录
  var saved = call(function () { return api.saveFile('picked/' + f.name, f.base64); });
  // {ok:true, path:'Download/MinewaysMobile/插件/插件名/picked/a.png', size}
}

// 3) 分享文本（share） / 写剪贴板（clipboard）
api.share('来自插件的文字');
api.copy('要复制的内容');</code></pre>
<p><code>pickFile(mime)</code> 的 mime 传 <code>*/*</code> 可选任意文件；传 <code>image/*</code>、<code>application/json</code> 等可过滤。注意 JS 桥是同步调用，<code>pickFile</code> / <code>confirm</code> 在用户操作前会阻塞桥线程，这是正常的。</p>

<h2 id="system">通知、确认、震动、剪贴板</h2>
<pre><code>// 通知（需要 notify 权限；独立渠道 plugin_<id>；每日最多 2000 条）
api.notify('同步完成', '已更新 12 条记录');

// 确认框（无需权限；同步返回用户选择）
var c = call(function () { return api.confirm('清空缓存', '确定清空本地缓存？'); });
if (c.value) { /* 用户点确定 */ }

// 震动（毫秒，1–5000）
api.vibrate(60);

// 读剪贴板（需要 clipboard 权限，返回纯文本）
var text = api.clipboardGet();
console.log('剪贴板：', text);</code></pre>

<h2 id="data">数据目录与包内资源</h2>
<pre><code>// 包内文件（只读，如内容包 / 配置）：读成 base64
var a = call(function () { return api.pluginAssetRead('data/tutorial.json'); });
if (a.ok) {
  var json = JSON.parse(decodeURIComponent(escape(atob(a.base64))));
}

// 插件数据目录（可写，无需权限，位置 files/plugin_data/<flagId>/）
function toB64(str) { return btoa(unescape(encodeURIComponent(str))); }
function fromB64(b64) { return decodeURIComponent(escape(atob(b64))); }

// 写文件（自动建父目录）
call(function () { return api.pluginWriteFile('state/settings.json', toB64(JSON.stringify({ lang: 'zh' }))); });

// 读文件
var r = call(function () { return api.pluginReadFile('state/settings.json'); });
if (r.ok) { var st = JSON.parse(fromB64(r.base64)); }

// 列目录（最多 5000 条）
var ls = call(function () { return api.pluginListFiles(); });
// {ok:true, files:[{path:'state/settings.json', size:18}, ...]}

// 删除文件或目录
call(function () { return api.pluginDeleteFile('state/old.json'); });
if (r.ok) { /* ... */ }</code></pre>

<h2 id="native">调用原生：任务与定时</h2>
<p>以下两个方法要求插件带 <code>native.service</code>（原生插件），否则返回 <code>NO_NATIVE</code>。方法名与参数会原样传给原生入口的 <code>invoke(method, args)</code>。</p>
<pre><code>// 后台任务：进入任务中心，能看到进度、结果、取消
var job = call(function () { return api.submitJob('整理缓存', 'rebuildIndex', '{"force":true}'); });
if (job.ok) console.log('任务 id', job.id);

// 定时任务：最小 15 分钟；到点后台调用原生入口
var s = call(function () { return api.schedule(60, 'heartbeat', ''); });
if (s.ok) console.log('定时 id', s.id);
// 取消定时
call(function () { return api.unschedule(s.id); });</code></pre>

<h2 id="interop">插件互调与云控</h2>
<pre><code>// 调用另一个插件的原生入口（对方需已安装并启用、带 native.service）
var r = api.callPlugin('com.example.other', 'ping', 'hello');
console.log(r);   // 对方 invoke 返回的字符串；失败返回 {"ok":false,"code":"NOT_FOUND"|"DISABLED",...}

// 读取自己前缀的云控键（plugin_<flagId>_*）
var v = api.cloudGet('plugin_com_example_mynote_banner');
if (v) console.log('云端下发：', v);</code></pre>

<h2 id="errors">错误码对照表</h2>
<div class="table-wrap"><table>
<thead><tr><th>code</th><th>出现的方法</th><th>含义与处理</th></tr></thead>
<tbody>
<tr><td><code>PERM_DENIED</code></td><td>share / copy / clipboardGet / notify / fetch* / pickFile / saveFile / cloudGet</td><td>manifest 的 <code>permissions</code> 没声明对应权限；或 <code>cloudGet</code> 的 key 不是自己前缀</td></tr>
<tr><td><code>ONLY_HTTP</code></td><td>fetch / fetchWithHeaders</td><td>URL 不是 http:// 或 https:// 开头</td></tr>
<tr><td><code>TOO_LARGE</code></td><td>fetch* / pickFile / saveFile / pluginReadFile / pluginAssetRead / pluginWriteFile</td><td>超过 64MB 单次传输上限</td></tr>
<tr><td><code>NETWORK</code></td><td>fetch*</td><td>网络异常，附 <code>error</code> 文本</td></tr>
<tr><td><code>CANCELLED</code></td><td>pickFile</td><td>用户取消选择或 600 秒内未选</td></tr>
<tr><td><code>READ_FAILED</code> / <code>WRITE_FAILED</code></td><td>pickFile / saveFile</td><td>流打开失败（文件被删、权限或存储问题）</td></tr>
<tr><td><code>BAD_NAME</code> / <code>BAD_PATH</code> / <code>BAD_KEY</code> / <code>BAD_ID</code></td><td>saveFile / 数据文件 / openTool / callPlugin</td><td>参数为空或路径非法（含 <code>..</code> 越界）</td></tr>
<tr><td><code>NOT_FOUND</code> / <code>DISABLED</code> / <code>NO_INTENT</code></td><td>openTool / callPlugin / 数据文件读取</td><td>目标不存在、被停用/云端关闭、或目标是网页条目没有本地页面</td></tr>
<tr><td><code>NO_NATIVE</code></td><td>submitJob / schedule</td><td>插件没有声明 <code>native.service</code></td></tr>
<tr><td><code>JOB_DENIED</code></td><td>submitJob</td><td>任务中心被云控关闭或尚未初始化</td></tr>
<tr><td><code>ERROR</code></td><td>多数方法</td><td>宿主内部异常；打 logcat 或 <code>log()</code> 定位</td></tr>
</tbody>
</table></div>
""",
}

PAGES["plugin/theme.html"] = {
    "title": "主题包规范（全局 + 重排 + 外部图片 + 自绘背景）",
    "desc": "主题包完整字段：全局色板、圆角、字体、玻璃、首页区块重排与隐藏、页签强调色、外部背景图（URL 或包内图片）与取值范围、合并顺序。",
    "plain": "主题包不只是换颜色：它能重排首页区块（谁在前谁在后、隐藏哪块）、改圆角/字体/间距/玻璃、给每个页签单独上色，还能引用外部图片当背景（网址或插件包里的图片）。选中后整个应用界面一起变。",
    "toc": [("how", "声明与选择"), ("festival", "新春节庆覆盖（festival 对象）"), ("layout", "首页区块重排与隐藏"), ("bgimage", "外部背景图（URL / 包内图片）"), ("backdrop", "主题自绘背景（HTML / JS）"), ("fields", "全部字段与取值范围"), ("example", "完整示例"), ("global", "全局生效合并顺序"), ("screens", "各个界面能改什么"), ("tips", "建议与限制")],
    "html": """
<h1>主题包规范（全局 + 重排 + 外部图片 + 自绘背景）</h1>
<p class="lead">主题包放在插件里，在插件中心选中后作用于<b>整个应用</b>（Compose 界面与旧 View 页面都走同一份合并后的主题）；除样式外还能重排首页区块、隐藏区块、给页签单独上色、引用外部图片作背景。</p>

<h2 id="how">怎么声明与选择</h2>
<ol class="steps">
  <li>在插件里放一个 JSON，例如 <code>themes/seed.json</code>。</li>
  <li>在 <code>manifest.json</code> 的 <code>contributes</code> 里写：<code>"theme": { "file": "themes/seed.json", "name": "示例主题" }</code>。</li>
  <li>导入插件后，插件中心顶部出现「主题包」区，列出 <code>name · 插件 id</code>，点「使用」启用；再点「取消」恢复。</li>
  <li>启用主题包时，如果主题里写了外部背景图（URL 或包内图片），宿主会先在后台把图片缓存到自己的背景目录，再启用主题。</li>
  <li>启用后插件页可通过 <code>AFFPlugin.theme()</code> 读到 <code>pluginTheme</code> 名称与主题色；宿主页面加载完还会注入 <code>window.__AFF_THEME__</code>。</li>
</ol>
<p>一个插件可以放<b>多套主题</b>：在主 <code>theme</code> 之外再写 <code>"themes": [{ "file": "themes/festival.json", "name": "新春节庆 · 朱砂鎏金" }, …]</code>，插件中心会逐个列出，各自独立启用 / 取消。</p>

<h2 id="festival">新春节庆覆盖（<code>festival</code> 对象）</h2>
<p>主题包 JSON 里可以带一个 <code>"festival"</code> 对象：选中这套主题时，它<b>同时接管宿主的新春主题</b>（强调色 / 鎏金 / 落梅 / 强度 / 图形母题）；取消选择即恢复云控值。云端总闸 <code>newyear_theme=0</code> 仍然是最高优先，插件不能绕过。</p>
<pre><code>{
  "accent": "#D63F35",
  "background": "#0C0A0B",
  "festival": {
    "style": "crimson",
    "accent": "#D63F35",
    "gilt": "#C8A265",
    "petal": 18,
    "wash": 8,
    "intensity": 110,
    "motif": true
  }
}</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>取值</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>style</code></td><td><code>auto</code> / <code>crimson</code> / <code>spring</code> / <code>blue</code></td><td><code>auto</code>（缺省，按窗口自动：春节段走 <code>spring</code>）· 朱砂 · 鎏金 · 春节「灯会 · 金梅」· 回退旧版 2027 蓝</td></tr>
<tr><td><code>accent</code> / <code>accentLight</code></td><td><code>#RRGGBB</code></td><td>朱砂（暗底 / 浅底宣纸两档）；不填沿用出厂</td></tr>
<tr><td><code>gilt</code> / <code>giltLight</code></td><td><code>#RRGGBB</code></td><td>鎏金线色（暗底 / 浅底）</td></tr>
<tr><td><code>flow</code></td><td><code>#RRGGBB</code></td><td>暖金流光色</td></tr>
<tr><td><code>petal</code></td><td>0–32</td><td>落梅 / 金屑粒数，0 = 关</td></tr>
<tr><td><code>wash</code></td><td>0–30</td><td>首页底图暖压百分比</td></tr>
<tr><td><code>intensity</code></td><td>0–150</td><td>节庆强度：决定落梅 / 金屑数量、宫灯呼吸、墨梅摆动幅度；0 = 只剩静态底纹</td></tr>
<tr><td><code>motif</code></td><td>true / false</td><td>回纹角标 / 朱红方印 / 团花窗花 / 墨梅 / 宫灯 开关</td></tr>
<tr><td><code>snow</code></td><td>true / false</td><td>节日落梅独立开关（与主题 <code>snow</code> 同义）</td></tr>
</tbody>
</table></div>
<p><b>春节专属风格（<code>style: spring</code>）</b>：春节段（默认 02-02 ~ 02-20）自动启用，整套配色与母题都和元旦不同 —— 底为朱漆 <code>#120708</code> / 浅杏 <code>#FBF0E4</code>，强调色偏朱橘 <code>#D8352A</code>，金更亮更黄 <code>#E9B84E</code>，流金 <code>#F0C060</code>；图形层换成<b>成串红灯笼</b>（5 盏，中间大两边小）、<b>斗方「福」</b>（45° 菱形朱红金边）、<b>鞭炮串</b>（右上角垂挂）、<b>金梅枝</b>（6 花 4 苞）、<b>双金线 + 等距金点顶沿</b>、<b>朱漆暖幕</b>。插件令牌里的 <code>style</code> 会给出 <code>spring</code>、<code>window</code> 给出 <code>spring</code>；插件页可用 <code>html[data-aff-festival="1"]</code> 再加 <code>--aff-gilt</code> 跟随做出春节版样式。</p>
<p>也可以在插件运行期用能力桥临时改：<code>AFFPlugin.festivalSet('{"accent":"#D63F35","intensity":120}')</code>（传空串清除），或只改强度 <code>AFFPlugin.festivalIntensity(120)</code>（<code>-1</code> 取消覆盖）。临时覆盖只在本次进程有效、不改云控。</p>

<h3>让插件页跟随春节主题</h3>
<p>宿主在插件页 / 在线工具页加载时会注入一组 CSS 变量（样式表 <code>#aff-festival-vars</code>），非节日期间它们回落到常规令牌，<b>页面不用写两套样式</b>：</p>
<div class="table-wrap"><table>
<thead><tr><th>CSS 变量</th><th>含义</th></tr></thead>
<tbody>
<tr><td><code>--aff-accent</code></td><td>强调色（节日 = 朱砂；非节日 = 插件自己设的；未设 = 常规强调色）</td></tr>
<tr><td><code>--aff-gilt</code> / <code>--aff-gilt-hi</code></td><td>鎏金线色 / 金高光</td></tr>
<tr><td><code>--aff-bg</code> / <code>--aff-ink</code></td><td>页面底色（玄黑 / 宣纸）/ 文字色</td></tr>
<tr><td><code>--aff-on-accent</code></td><td>压在强调色实底上的文字色（黑或白，自动算）</td></tr>
<tr><td><code>--aff-flow</code></td><td>流光色</td></tr>
<tr><td><code>--aff-festival</code></td><td><code>"1"</code> = 当前在节庆窗口内，<code>"0"</code> = 常规</td></tr>
</tbody>
</table></div>
<pre><code>.panel { background: var(--aff-bg); color: var(--aff-ink); border: 1px solid var(--aff-gilt); }
.panel button { background: var(--aff-accent); color: var(--aff-on-accent); }
html[data-aff-festival="1"] .banner::after { content: "新春快乐"; }</code></pre>
<p>宿主还会在页面加载后与切换主题时派发 DOM 事件 <code>affthemechange</code>（<code>event.detail</code> 就是令牌对象），也可以在插件页里订阅原生回调：<code>AFFPlugin.festivalOn('change', 'onFestival')</code>（宿主会调 <code>window.__affFestival(tokens, 'onFestival')</code>）。令牌字段：<code>{dark,festival,style,accent,gilt,giltHi,bg,text,flow,onAccent,intensity,petal,motif,window}</code>，也可随时 <code>AFFPlugin.festival()</code> 现取。</p>

<h2 id="layout">首页区块重排与隐藏</h2>
<p>首页由 7 个区块组成，主题包可以<b>完全重排</b>它们的顺序，也可以隐藏任意区块：</p>
<div class="table-wrap"><table>
<thead><tr><th>区块 key</th><th>内容</th></tr></thead>
<tbody>
<tr><td><code>intro</code></td><td>说明条（需要云端下发说明文字才显示）</td></tr>
<tr><td><code>story</code></td><td>故事墙横幅</td></tr>
<tr><td><code>video</code></td><td>视频展示区</td></tr>
<tr><td><code>quick</code></td><td>快捷访问（常用入口）</td></tr>
<tr><td><code>cats</code></td><td>分类栏</td></tr>
<tr><td><code>tools</code></td><td>工具列表（全部工具卡）</td></tr>
<tr><td><code>footer</code></td><td>页脚</td></tr>
</tbody>
</table></div>
<pre><code>{
  "sectionOrder": ["quick", "tools", "cats", "story", "video", "intro", "footer"],
  "sectionHidden": ["video"]
}</code></pre>
<ul>
  <li><code>sectionOrder</code>：数组或逗号分隔字符串（<code>"quick,tools,cats"</code>）都接受；只写你关心的区块即可，<b>没列出的区块按出厂顺序补在后面</b>（不会丢）。写了非法 key 会被忽略，重复项去重。</li>
  <li><code>sectionHidden</code>（也认 <code>hideSections</code>）：数组或逗号分隔字符串，列出的区块整块不渲染。隐藏优先于顺序。</li>
  <li>云控仍可强制隐藏：云控的 <code>ui_hide</code> 与主题包的 <code>sectionHidden</code> 是「且」关系；主题包不能把云控关掉的区块打开。</li>
  <li>搜索态下快捷访问与分类栏本来就会自动让位给搜索结果，这点不变。</li>
  <li>排序作用于现代 Compose 首页（默认）；若云控强制 <code>ui_home=legacy</code> 旧首页，则只看显隐不看顺序。</li>
</ul>

<h2 id="bgimage">外部背景图（URL / 包内图片）</h2>
<p>主题包可以引用一张外部图片作为全应用背景：</p>
<div class="table-wrap"><table>
<thead><tr><th>写法</th><th>例子</th><th>说明</th></tr></thead>
<tbody>
<tr><td>网络图片</td><td><code>"backgroundImage": "https://example.com/bg.jpg"</code></td><td>启用主题时宿主下载并缓存到 <code>files/skin/background/</code>（30 秒连接 / 60 秒读取，最大 30MB，跟随重定向）</td></tr>
<tr><td>插件包内图片</td><td><code>"backgroundImage": "themes/bg.png"</code></td><td>路径相对插件根目录（如 <code>themes/bg.jpg</code>、<code>assets/bg.webp</code>），启用主题时复制到背景目录</td></tr>
</tbody>
</table></div>
<pre><code>{
  "backgroundImage": "https://example.com/wallpaper.jpg",
  "backgroundFit": "crop",
  "backgroundBlur": 0,
  "backgroundDim": 45,
  "backgroundZoom": 110,
  "backgroundParallax": true
}</code></pre>
<ul>
  <li>图片格式：jpg / jpeg / png / webp；会先做图片边界校验（不是真图片会放弃背景图，主题其余字段仍生效）。</li>
  <li>缓存文件名形如 <code>plugin_&lt;flagId&gt;_&lt;hash&gt;.&lt;ext&gt;</code>，同一地址第二次启用直接复用缓存；更换图片地址或包内文件路径会生成新文件。</li>
  <li>下载/复制失败（断网、404、超过 30MB、非图片）时背景图字段整体不生效，界面回落到原背景；其它颜色/布局字段照常生效。</li>
  <li><code>backgroundFit</code>：<code>crop</code> 裁切铺满（默认）/ <code>fit</code> 完整显示 / <code>stretch</code> 拉伸铺满。</li>
  <li><code>backgroundBlur</code> 0–24dp；<code>backgroundDim</code> 0–80（越大越暗，方便看清前景文字）；<code>backgroundZoom</code> 100–150（放大裁切）；<code>backgroundParallax</code> 是否跟随陀螺仪视差。</li>
  <li>背景图会用在首页与各页签屏的公共背板（<code>MwBackdropImage</code>）；玻璃面板会折射/模糊它。</li>
</ul>


<h2 id="backdrop">主题自绘背景（HTML / JS / Canvas 动画）</h2>
<p>预制字段只能改颜色、圆角、布局；要让主题<b>自己画</b>背景、粒子、流光、波浪、雪花，就在主题文件里加 <code>backdrop</code>：</p>
<pre><code>{
  "accent": "#2F6BFF",
  "background": "#0B1424",
  "backdrop": "themes/backdrop.html",
  "backdropOpacity": 1.0
}</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>类型</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>backdrop</code></td><td>string</td><td>相对插件根目录的 <code>.html</code> 或 <code>.js</code>（≤ 512 KB）；空 = 不绘制</td></tr>
<tr><td><code>backdropOpacity</code></td><td>0–1</td><td>整层不透明度，默认 1</td></tr>
</tbody>
</table></div>
<p><b>它是怎么工作的</b>：宿主在每个页面 onResume 时把这一层（一个透明 WebView）盖在窗口最上层，<b>不接收触摸</b> —— 下面的列表、按钮、滑动全部照常，这一层只负责画。页面每次 resume 会比对「插件 id + 文件修改时间 + 深浅色 + 不透明度」的 key，没变就不重建，不会闪；插件被停用 / 卸载 / 云控下架时立刻移除。</p>
<h3>写法 A：HTML（推荐，CSS / Canvas / SVG / WebGL 都能用）</h3>
<pre><code>&lt;!doctype html&gt;
&lt;html&gt;&lt;head&gt;&lt;meta charset="utf-8"&gt;
&lt;meta name="viewport" content="width=device-width,initial-scale=1"&gt;
&lt;style&gt;html,body{margin:0;height:100%;background:transparent;overflow:hidden}&lt;/style&gt;
&lt;/head&gt;&lt;body&gt;
&lt;canvas id="c"&gt;&lt;/canvas&gt;
&lt;script&gt;
var cv = document.getElementById('c'), ctx = cv.getContext('2d');
function resize() { cv.width = innerWidth; cv.height = innerHeight; }
AFF.onResize(resize);
(function loop(t) {
  ctx.clearRect(0, 0, cv.width, cv.height);
  var g = ctx.createLinearGradient(0, 0, 0, cv.height);
  g.addColorStop(0, 'rgba(79,140,255,0.12)');
  g.addColorStop(1, 'rgba(79,140,255,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, cv.width, cv.height);
  requestAnimationFrame(loop);
})();
&lt;/script&gt;
&lt;/body&gt;&lt;/html&gt;</code></pre>
<h3>写法 B：JS（宿主套一层透明空白页再执行你的脚本）</h3>
<pre><code>// themes/backdrop.js —— 自己建元素
var c = document.createElement('canvas');
document.body.appendChild(c);
var ctx = c.getContext('2d');
AFF.onResize(function (w, h) { c.width = w; c.height = h; });
// …绘制逻辑同上</code></pre>
<h3>绘制层里可用的 AFF</h3>
<div class="table-wrap"><table>
<thead><tr><th>成员</th><th>类型</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>AFF.dark</code></td><td>boolean</td><td>当前是否深色</td></tr>
<tr><td><code>AFF.tokens</code></td><td>object</td><td>当前主题令牌：<code>accent / background / surface / textPrimary / textSecondary / radius / gap / name / pluginId</code></td></tr>
<tr><td><code>AFF.setting(key, def)</code></td><td>string</td><td>读取本插件在设置页登记的项（和脚本里 <code>AFF.getSetting</code> 同一份数据）</td></tr>
<tr><td><code>AFF.onResize(fn)</code></td><td>—</td><td>尺寸变化回调，注册时立即以当前宽高调用一次</td></tr>
<tr><td><code>AFF.log(msg)</code> / <code>AFF.toast(msg)</code></td><td>—</td><td>日志 / 轻提示</td></tr>
</tbody>
</table></div>
<h3>JS 主题令牌里也可以指定自绘背景</h3>
<pre><code>// theme.js —— 按深浅色返回不同令牌，同时决定用哪张自绘层
AFF.themeTokens = function () {
  var dark = AFF.theme().dark;
  return {
    accent: dark ? '#4F8CFF' : '#2F6BFF',
    background: dark ? '#0B1424' : '#F2F7FF',
    backdrop: dark ? 'themes/backdrop-dark.html' : 'themes/backdrop-light.html',
    backdropOpacity: 1.0
  };
};</code></pre>
<h3>要点与限制</h3>
<ul>
  <li>背景层盖在界面<b>上面</b>：每帧先 <code>clearRect</code>，只画半透明元素；画不透明大色块会挡住界面。</li>
  <li><code>html, body</code> 必须透明（默认透明，不要设 <code>background:#000</code>）。</li>
  <li>不接收触摸，<code>onclick</code> / 按钮在绘制层里无效；要交互请用插件页或 <code>contributes.ui[].add</code>。</li>
  <li>绘制层运行在隐藏 WebView 里，性能按手机 WebView 算：粒子数控制在几十个以内，省电可监听设置项关闭动画。</li>
  <li>文件只允许在插件目录内（<code>..</code> 与绝对路径被拒绝）；插件停用 / 云控下架 → 立刻移除，界面回到原生。</li>
</ul>

<h2 id="fields">全部字段与取值范围</h2>
<p>颜色写 <code>#RRGGBB</code> 或 <code>#AARRGGBB</code>（<code>#</code> 开头，7 或 9 位）；写错会被忽略并回退到原主题值。数值超出范围会被钳到边界。</p>
<h3>色板与文字</h3>
<div class="table-wrap"><table>
<thead><tr><th>JSON 字段</th><th>类型 / 范围</th><th>作用（宿主令牌）</th></tr></thead>
<tbody>
<tr><td><code>accent</code></td><td>颜色</td><td>强调色（按钮、选中态、链接、进度）</td></tr>
<tr><td><code>accent2</code></td><td>颜色</td><td>强调色渐变第二色</td></tr>
<tr><td><code>background</code> 或 <code>bg</code></td><td>颜色</td><td>页面底色</td></tr>
<tr><td><code>bgTop</code></td><td>颜色</td><td>顶部区域底色</td></tr>
<tr><td><code>surface</code></td><td>颜色</td><td>卡片 / 玻璃面板填充色（可带 alpha）</td></tr>
<tr><td><code>hairline</code></td><td>颜色</td><td>分割线 / 描边</td></tr>
<tr><td><code>textPrimary</code> / <code>textSecondary</code> / <code>textTertiary</code></td><td>颜色</td><td>主 / 次 / 辅助文字色</td></tr>
<tr><td><code>tabAccent0</code>…<code>tabAccent3</code> 或 <code>tabAccents: ["#..","#..","#..","#.."]</code></td><td>颜色（0 = 跟随主题）</td><td>四个页签（全部 / 免费 / 白名单 / 限制）各自的强调色</td></tr>
<tr><td><code>scopeMode</code></td><td><code>all</code> / <code>tabs</code></td><td>主题作用范围：全体，还是只对 <code>scopeTabs</code> 列出的页签生效</td></tr>
<tr><td><code>scopeTabs</code></td><td>逗号串或数组，如 <code>"0,2"</code></td><td>作用页签编号（0 全部 / 1 免费 / 2 白名单 / 3 限制）</td></tr>
</tbody>
</table></div>
<h3>形状、间距与字体</h3>
<div class="table-wrap"><table>
<thead><tr><th>JSON 字段</th><th>类型 / 范围</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>radius</code></td><td>0–32</td><td>面板与卡片圆角（dp）</td></tr>
<tr><td><code>gap</code></td><td>4–28</td><td>工具分组间距（dp）</td></tr>
<tr><td><code>spacing</code></td><td>80–120</td><td>间距密度百分比</td></tr>
<tr><td><code>cardBorder</code></td><td>0–3</td><td>卡片描边宽度（dp）</td></tr>
<tr><td><code>cornerStyle</code></td><td><code>round</code> / <code>pill</code> / <code>squircle</code> / <code>flat</code></td><td>圆角风格</td></tr>
<tr><td><code>cardStyle</code></td><td><code>list</code> / <code>grid</code> / <code>compact</code></td><td>卡片样式</td></tr>
<tr><td><code>gridCols</code></td><td>2–3</td><td>工具卡列数</td></tr>
<tr><td><code>quickCols</code></td><td>3–5</td><td>快捷入口列数</td></tr>
<tr><td><code>fontSize</code></td><td>8–24 或 85–115</td><td>8–24 按 14sp 为基准换算成字体缩放；85–115 直接当缩放百分比</td></tr>
<tr><td><code>fontFamily</code></td><td><code>sans</code> / <code>serif</code> / <code>mono</code> / <code>monospace</code> / <code>rounded</code></td><td>字体族</td></tr>
<tr><td><code>iconTint</code></td><td><code>original</code> / <code>text</code> / <code>accent</code></td><td>图标着色策略</td></tr>
</tbody>
</table></div>
<h3>玻璃与背景</h3>
<div class="table-wrap"><table>
<thead><tr><th>JSON 字段</th><th>类型 / 范围</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>glassStrength</code></td><td>0–1（小数）</td><td>玻璃强度：>0 开玻璃，并推导 <code>blur = 强度×16</code>、<code>refract = 强度×32</code></td></tr>
<tr><td><code>blur</code> / <code>refract</code></td><td>0–24 / 0–48</td><td>单独覆盖玻璃模糊 / 折射；写了优先于 <code>glassStrength</code> 推导</td></tr>
<tr><td><code>glassTint</code></td><td><code>cool</code> / <code>neutral</code> / <code>warm</code></td><td>玻璃色调</td></tr>
<tr><td><code>backgroundImage</code>（或 <code>bgImage</code> / <code>image</code>）</td><td>URL 或包内相对路径</td><td>外部背景图，见上一节</td></tr>
<tr><td><code>backgroundFit</code> / <code>backgroundBlur</code> / <code>backgroundDim</code> / <code>backgroundZoom</code> / <code>backgroundParallax</code></td><td>见上一节</td><td>背景图铺法、模糊、压暗、缩放、视差</td></tr>
</tbody>
</table></div>
<h3>布局重排</h3>
<div class="table-wrap"><table>
<thead><tr><th>JSON 字段</th><th>类型</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>sectionOrder</code></td><td>数组或逗号串</td><td>首页区块顺序（intro / story / video / quick / cats / tools / footer）；未列出的补在后面</td></tr>
<tr><td><code>sectionHidden</code>（或 <code>hideSections</code>）</td><td>数组或逗号串</td><td>隐藏的首页区块</td></tr>
</tbody>
</table></div>
<p class="note">未写的字段保持原主题值。主题包不能替换 App 启动图标（涉及桌面图标与签名体系，不开放）。</p>

<h2 id="example">完整示例</h2>
<pre><code>{
  "accent": "#4f8cff",
  "accent2": "#7aa7ff",
  "background": "#0e1117",
  "bgTop": "#0b0e14",
  "surface": "#151a23",
  "hairline": "#232a36",
  "textPrimary": "#e8ecf4",
  "textSecondary": "#b7c3d6",
  "textTertiary": "#8a97ab",
  "tabAccent0": "#4f8cff",
  "tabAccent1": "#34c759",
  "tabAccent2": "#f59e0b",
  "tabAccent3": "#ef4444",
  "radius": 12,
  "gap": 12,
  "spacing": 100,
  "glassStrength": 0.6,
  "fontSize": 14,
  "fontFamily": "sans",
  "cornerStyle": "round",
  "cardStyle": "list",
  "gridCols": 2,
  "quickCols": 4,
  "cardBorder": 1,
  "iconTint": "accent",
  "glassTint": "cool",
  "sectionOrder": ["quick", "tools", "cats", "story", "video", "intro", "footer"],
  "sectionHidden": ["video"],
  "backgroundImage": "https://example.com/wallpaper.jpg",
  "backgroundFit": "crop",
  "backgroundBlur": 0,
  "backgroundDim": 45,
  "backgroundZoom": 110,
  "backgroundParallax": true
}</code></pre>
<h3>最小示例</h3>
<pre><code>{
  "accent": "#f59e0b",
  "background": "#0f1014",
  "surface": "#1b1d24",
  "textPrimary": "#f5f5f5",
  "textSecondary": "#b9bec9",
  "textTertiary": "#7f8694",
  "radius": 16
}</code></pre>

<h2 id="global">全局生效合并顺序</h2>
<p>宿主每次解析主题（<code>MwSkin.resolve</code>）按这个顺序合并：</p>
<ol class="steps">
  <li><b>基础主题</b>：用户当前皮肤 / 深浅色对应的默认 <code>MwTheme</code>；若用户锁定过强调色或卡片布局，会先按锁定项恢复。</li>
  <li><b>云控主题</b>：云端下发的 <code>accent / radius / glass / motion / flow / blur / refract</code> 覆盖（有值才覆盖）。</li>
  <li><b>主题包</b>：选中的主题包里写了的字段最后覆盖上去（内部走与 <code>MwTheme.toMap()</code> 同名的键与同样的范围校验）。</li>
</ol>
<p>首页区块顺序与页签强调色在构建首页 Spec 时读取合并后的 <code>MwTheme.sectionOrder / sectionHidden / tabAccent0..3</code>；背景图在 <code>MwBackdropImage</code> 按 <code>bgMode=image + bgImage</code> 解码。取消主题包后下一次解析立即回到原主题，无需重启。</p>

<h2 id="screens">各个界面能改什么</h2>
<div class="table-wrap"><table>
<thead><tr><th>界面 / 元素</th><th>可改内容</th></tr></thead>
<tbody>
<tr><td>全部界面（首页、页签屏、设置、关于、工具页等）</td><td>色板、文字色、圆角、间距、字体、字号、玻璃（模糊/折射/色调）、图标着色、卡片样式/列数/描边</td></tr>
<tr><td>首页</td><td>在上面基础上：7 个区块的顺序（<code>sectionOrder</code>）与隐藏（<code>sectionHidden</code>）、背景图（含外部图）、快捷/工具列数</td></tr>
<tr><td>四个页签屏（全部 / 免费 / 白名单 / 限制）</td><td><code>tabAccent0..3</code> 各自的强调色；<code>scopeMode/scopeTabs</code> 可只在某些页签应用主题色板</td></tr>
<tr><td>WebView 页面（在线工具、插件页、Blockbench 等）</td><td>插件页由 <code>window.__AFF_THEME__</code> / <code>AFFPlugin.theme()</code> 跟随；其它宿主 WebView 页面用 <code>contributes.inject</code> 注入 CSS/JS 改样式</td></tr>
<tr><td>启动图标 / 桌面图标 / 启动器入口</td><td>不支持（属于系统与签名体系）</td></tr>
</tbody>
</table></div>

<h2 id="tips">建议与限制</h2>
<ul>
  <li>浅色主题把 <code>bg</code> 写亮、<code>textPrimary</code> 写深色、<code>surface</code> 用带一点透明的白色；深色反过来。文字与背景对比度建议 ≥ 4.5:1。</li>
  <li>使用外部背景图时把 <code>backgroundDim</code> 调到 40–60 能保证前景文字清晰；网络图片建议 ≤ 2MB、长边 ≤ 2560。</li>
  <li>只改 2～3 个关键色（accent / background / surface）最不容易翻车；不要给 <code>accent</code> 选和 <code>background</code> 太接近的颜色。</li>
  <li>一个插件只能声明一个 <code>theme</code>（<code>contributes.theme.file</code>）；多个插件都带主题时，插件中心会全部列出，用户选一个使用。</li>
  <li>主题文件读取上限 512KB；外部背景图上限 30MB；主题的图片缓存在宿主背景目录，不写入插件目录。</li>
  <li>重排只改变顺序与显隐，不改区块内部内容；要让某个区块「不存在」，直接写进 <code>sectionHidden</code>。</li>
</ul>
""",
}
PAGES["plugin/content.html"] = {
    "title": "内容包与插件数据",
    "desc": "内容包（只读数据）与插件专属数据目录（可读写）：声明方式、读取方法、base64 与 UTF-8 编解码、增删列目录示例与上限。",
    "plain": "内容包是跟插件一起打包的只读数据（如教程、词库、模板）；插件数据目录是插件在手机上自己的可写文件夹，用来存配置和缓存。两者都通过 AFFPlugin 读写。",
    "toc": [("content", "内容包：只读数据"), ("data", "插件数据目录：可读写"), ("codec", "base64 与 UTF-8 工具"), ("write", "写入与读取示例"), ("list", "列目录与删除"), ("rules", "路径规则与上限"), ("search", "关于全局搜索")],
    "html": """
<h1>内容包与插件数据</h1>
<p class="lead">插件有两处数据：<b>包内文件</b>（随 zip 安装、只读）与<b>插件数据目录</b>（安装后生成、可读写）。再加上 <code>storageGet/Set</code> 的键值存储，三处各有用途。</p>

<h2 id="content">内容包：只读数据</h2>
<p>在清单里声明 <code>contributes.content</code>，每一项指向包内一个文件（JSON / 文本 / 任意二进制都行）：</p>
<pre><code>"contributes": {
  "content": [
    { "key": "tutorial", "title": "教程合集", "file": "data/tutorial.json" },
    { "key": "phrases", "title": "词库", "file": "data/phrases.txt" }
  ]
}</code></pre>
<p>页面里用 <code>pluginAssetRead(relPath)</code> 读取（相对插件安装根目录）：</p>
<pre><code>var r = JSON.parse(window.AFFPlugin.pluginAssetRead('data/tutorial.json'));
if (r.ok) {
  var text = decodeURIComponent(escape(atob(r.base64)));
  var obj = JSON.parse(text);
  console.log(obj);
} else {
  console.warn('读取失败', r.code);   // NOT_FOUND / TOO_LARGE / BAD_PATH
}</code></pre>
<ul>
  <li>包内文件是只读的：安装目录不能改写；要保存用户修改，复制到插件数据目录或 <code>storageSet</code>。</li>
  <li>也可以直接在入口页用相对路径引用：<code>&lt;script src=data/tutorial.js&gt;</code>、<code>&lt;img src=assets/logo.png&gt;</code>。</li>
  <li>单次读取 ≤ 64MB；读大文件建议拆成多个小文件。</li>
</ul>

<h2 id="data">插件数据目录：可读写</h2>
<p>位置：<code>Android/data/com.mineways/files/plugin_data/&lt;flagId&gt;/</code>（<code>flagId</code> 是插件 id 把非字母数字换成下划线）。<b>无需权限</b>，随插件卸载一起清空。</p>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>说明</th><th>返回</th></tr></thead>
<tbody>
<tr><td><code>pluginWriteFile(relPath, base64)</code></td><td>写文件，自动创建父目录；覆盖同名文件；单次 ≤ 64MB</td><td><code>{ok,size}</code> / <code>{ok:false,code:BAD_PATH|TOO_LARGE}</code></td></tr>
<tr><td><code>pluginReadFile(relPath)</code></td><td>读文件；≤ 64MB</td><td><code>{ok,size,base64}</code> / <code>NOT_FOUND|TOO_LARGE|BAD_PATH</code></td></tr>
<tr><td><code>pluginListFiles()</code></td><td>递归列出所有文件（最多 5000 条）</td><td><code>{ok,files:[{path,size}]}</code></td></tr>
<tr><td><code>pluginDeleteFile(relPath)</code></td><td>删文件或整个子目录</td><td>boolean</td></tr>
<tr><td><code>storageSet/Get/Remove(key)</code></td><td>键值存储（SharedPreferences，适合小配置）</td><td>boolean / <code>{ok,value}</code></td></tr>
</tbody>
</table></div>

<h2 id="codec">base64 与 UTF-8 工具</h2>
<pre><code>function toB64(str) {
  return btoa(unescape(encodeURIComponent(str)));   // 中文安全
}
function fromB64(b64) {
  return decodeURIComponent(escape(atob(b64)));
}
function writeJson(rel, obj) {
  return JSON.parse(window.AFFPlugin.pluginWriteFile(rel, toB64(JSON.stringify(obj))));
}
function readJson(rel) {
  var r = JSON.parse(window.AFFPlugin.pluginReadFile(rel));
  if (!r.ok) return null;
  return JSON.parse(fromB64(r.base64));
}</code></pre>

<h2 id="write">写入与读取示例</h2>
<pre><code>// 保存设置
var res = writeJson('settings.json', { theme: 'dark', pageSize: 20 });
if (!res.ok) console.warn(res.code);

// 读回设置
var st = readJson('settings.json') || { pageSize: 10 };

// 存一份缓存（子目录）
writeJson('cache/list-20261219.json', { items: [1, 2, 3] });

// 小配置也可以用键值存储（不用转 base64）
window.AFFPlugin.storageSet('lastOpened', '2026-12-19');</code></pre>

<h2 id="list">列目录与删除</h2>
<pre><code>var ls = JSON.parse(window.AFFPlugin.pluginListFiles());
if (ls.ok) {
  ls.files.forEach(function (f) { console.log(f.path, f.size); });
}

// 删单个文件或整个子目录
window.AFFPlugin.pluginDeleteFile('cache/list-20261219.json');
window.AFFPlugin.pluginDeleteFile('cache');   // 递归删除 cache 目录</code></pre>

<h2 id="rules">路径规则与上限</h2>
<ul>
  <li>数据目录路径相对插件数据根；<code>..</code> 与绝对路径会被拒绝（<code>BAD_PATH</code>），逐段清洗非法字符。</li>
  <li>单文件 ≤ 64MB；目录层级不建议过深；列表最多 5000 条（超过只返回前 5000 条）。</li>
  <li>数据目录不设总配额，占用受手机剩余空间限制；可在「关于 → 快捷入口 → 存储中心」看应用总占用。</li>
  <li>插件卸载（默认删除数据）会清掉 <code>plugin_data/&lt;flagId&gt;/</code> 与键值存储；需要保留的数据请让用户用 <code>saveFile</code> 另存到下载目录。</li>
</ul>

<h2 id="search">关于全局搜索</h2>
<p>当前内容包可被插件通过 <code>pluginAssetRead</code> 读取，但尚未接入宿主首页的全局搜索（这是后续扩展点）。如果希望内容被用户搜到，可在插件页自己做搜索框，或把简介写进 <code>tools[].desc</code>。</p>
""",
}

PAGES["plugin/inject.html"] = {
    "title": "页面注入指南",
    "desc": "contributes.inject 的匹配规则、可用页面标识、CSS/JS 注入时机与示例、失败熔断与注意事项。",
    "plain": "注入就是往宿主已经打开的网页里塞一段自己的 CSS 或 JS：可以改样式、加按钮、读页面内容。插件页和 16 个内置 WebView 页面都能注入。",
    "toc": [("what", "能注入哪些页面"), ("match", "pages 匹配规则"), ("keys", "页面标识表"), ("example", "配置与代码示例"), ("timing", "执行时机与顺序"), ("limits", "限制与熔断"), ("tips", "注意事项")],
    "html": """
<h1>页面注入指南</h1>
<p class="lead">注入文件写在插件包内，在宿主 WebView 页面加载完成后内联执行。只对 WebView 承载的页面生效；原生 Activity 页面不支持注入（只能用 <a href="theme.html">主题包</a> 与 <a href="manifest.html">overrides</a> 影响外观/文案）。</p>

<h2 id="what">能注入哪些页面</h2>
<ul>
  <li><b>插件页</b>：任何插件自己的入口页，页面标识 <code>plugin</code>。</li>
  <li><b>内置 WebView 宿主页</b>：在线工具、Blockbench、OpenCut、皮肤工作室、粒子编辑器、蓝图查看、动效/小游戏/音乐/社交等 16 个页面，标识为 <code>web:&lt;宿主&gt;</code>。</li>
  <li><b>不在范围内</b>：更新闸门、云控门槛、登录相关页面；原生（非 WebView）页面。</li>
</ul>

<h2 id="match">pages 匹配规则</h2>
<p><code>pages</code> 是字符串数组；省略或空数组 = 匹配所有页面。命中任意一条即注入：</p>
<div class="table-wrap"><table>
<thead><tr><th>写法</th><th>含义</th></tr></thead>
<tbody>
<tr><td><code>*</code></td><td>全部（插件页 + 全部 WebView 宿主页）</td></tr>
<tr><td><code>web:*</code></td><td>全部 WebView 宿主页（不含插件页，除非同时写 <code>plugin</code>）</td></tr>
<tr><td><code>plugin</code></td><td>所有插件页（按当前插件 id 匹配，也会匹配任意插件的 plugin 页）</td></tr>
<tr><td><code>web:blockbench</code></td><td>精确匹配页面标识 <code>web:blockbench</code></td></tr>
<tr><td><code>web:block*</code></td><td>前缀匹配：所有以 <code>web:block</code> 开头的页面标识</td></tr>
<tr><td>你的插件 id</td><td>匹配该插件的插件页</td></tr>
</tbody>
</table></div>

<h2 id="keys">页面标识表</h2>
<div class="table-wrap"><table>
<thead><tr><th>页面</th><th>标识</th></tr></thead>
<tbody>
<tr><td>插件入口页（PluginHostActivity）</td><td><code>plugin</code></td></tr>
<tr><td>在线工具（WebToolActivity）</td><td><code>web:&lt;站点域名&gt;</code>，例如 <code>web:blockbench.net</code>、<code>web:sketchfab.com</code></td></tr>
<tr><td>Blockbench 离线/内置页</td><td><code>web:blockbench</code></td></tr>
<tr><td>视频剪辑 OpenCut</td><td><code>web:opencut</code></td></tr>
<tr><td>皮肤工作室</td><td><code>web:skin</code></td></tr>
<tr><td>粒子编辑器 Snowstorm</td><td><code>web:snowstorm</code></td></tr>
<tr><td>蓝图查看</td><td><code>web:blueprint</code></td></tr>
<tr><td>AR 实景摆放</td><td><code>web:arplace</code></td></tr>
<tr><td>bb 预览 / bb 转 OBJ</td><td><code>web:bbpreview</code> / <code>web:bbtoobj</code></td></tr>
<tr><td>云海列车 / 莱茵终端</td><td><code>web:cloudtrain</code> / <code>web:rhinelab</code></td></tr>
<tr><td>4D 生成 / 小游戏</td><td><code>web:fourdgen</code> / <code>web:minigame</code></td></tr>
<tr><td>音乐 / 社交 / OAuth 页</td><td><code>web:music</code> / <code>web:social</code> / <code>web:oauth</code></td></tr>
</tbody>
</table></div>
<p class="note">在线工具页的标识随域名变化，注入脚本里如果依赖具体站点，可用「<code>web:*</code> + 在 JS 里判断 <code>location.hostname</code>」的方式。</p>

<h2 id="example">配置与代码示例</h2>
<pre><code>"contributes": {
  "inject": [
    { "pages": ["plugin", "web:*"], "css": "inject/a.css", "js": "inject/a.js" }
  ]
}</code></pre>
<p><code>inject/a.css</code>（注入时会作为 <code>&lt;style&gt;</code> 追加到页面 <code>head</code>）：</p>
<pre><code>/* 给页面底部加一条细提示线 */
body::after {
  content: "由我的插件增强";
  display: block;
  text-align: center;
  font-size: 11px;
  opacity: .5;
  padding: 8px 0;
}</code></pre>
<p><code>inject/a.js</code>（包在 <code>(function(){ ... })();</code> 里执行）：</p>
<pre><code>var host = location.hostname || 'file';
console.log('[我的插件] 注入到', host, window.__AFF_THEME__ || null);

// 例：在在线工具页右上角加一个悬浮按钮（仅对某个站点生效）
if (host.indexOf('blockbench') >= 0) {
  var b = document.createElement('button');
  b.textContent = '我的按钮';
  b.style.cssText = 'position:fixed;right:12px;bottom:80px;z-index:99999;padding:8px 12px;';
  b.onclick = function () { alert('来自注入脚本'); };
  document.body.appendChild(b);
}</code></pre>

<h2 id="timing">执行时机与顺序</h2>
<ul>
  <li>宿主在页面的 <code>onPageFinished</code> 回调里按插件安装顺序依次注入；先前注入的先生效，后装的追加在后面。</li>
  <li>SPA 页面切换路由可能不会重新触发 <code>onPageFinished</code>；需要观察路由变化时，注入脚本里自己用 <code>setInterval</code> / <code>MutationObserver</code> / <code>history.pushState</code> 钩子处理。</li>
  <li>JS 注入被包裹成立即执行函数；CSS 以 <code>&lt;style&gt;</code> 节点追加。注入脚本和宿主页共用同一个全局 <code>window</code>，但<b>没有</b> <code>window.AFFPlugin</code>（能力桥只在插件自己的入口页提供）。</li>
  <li>注入页面是宿主的内置页面，不是插件页：不能用 <code>AFFPlugin</code> 调宿主能力，只能操作页面 DOM 与标准 Web API。</li>
</ul>

<h2 id="limits">限制与熔断</h2>
<ul>
  <li>单个注入文件读取上限 <b>8 MB</b>；文件不存在或读取失败计一次失败。</li>
  <li>同一插件的同一条注入连续失败 <b>3 次</b> → 熔断该条注入，不再尝试；插件其余能力（工具、主题、内容包）不受影响。修复后重新安装插件可恢复（失败计数随新版本重置）。</li>
  <li>CSS / JS 内联执行，不做哈希校验；注入内容可改宿主页面外观，请勿伪装宿主界面诱导用户操作。</li>
  <li>插件被停用、云端关闭或卸载后，注入立即停止。</li>
</ul>

<h2 id="tips">注意事项</h2>
<ul>
  <li>不要删除宿主页面的关键节点、不要拦截支付/登录/下载等宿主流程；只做增量增强（加样式、加按钮、读内容）。</li>
  <li>注入脚本里发现异常请自行 <code>try/catch</code>，一次未捕获的错误不会自动熔断，但可能破坏宿主页面。</li>
  <li>尽量用 <code>data-*</code> 或专属 class 前缀，避免和宿主页面样式冲突。</li>
  <li>调试注入脚本时可以先用一个只注入 <code>["plugin"]</code> 的示例，在插件页的 console / <code>console.log</code> 里看到执行结果后再扩大范围。</li>
</ul>
""",
}

PAGES["plugin/native.html"] = {
    "title": "原生插件开发指南",
    "desc": "带 dex / so 的原生插件：manifest.native 字段、入口类契约、独立 :plugin 进程与 AIDL 调用、dex/so 构建、安全扫描红线、超时与崩溃规则。",
    "plain": "网页插件不够用时（比如要跑 JNI 原生库、做大量计算、处理二进制），可以往插件包里放 dex 和 so。宿主会把它放进独立的 plugin 进程运行，崩溃不会拖垮主应用。",
    "toc": [("when", "什么时候需要原生"), ("manifest", "manifest.native 声明"), ("contract", "入口类契约"), ("process", "进程与调用模型"), ("build", "构建 dex 与 so"), ("example", "完整示例"), ("scan", "安全扫描红线"), ("limits", "超时、崩溃与限制"), ("debug", "调试建议")],
    "html": """
<h1>原生插件开发指南</h1>
<p class="lead">原生插件 = 一个带 <code>native</code> 声明的普通插件 + 包内的 dex（和可选的 so）。网页层仍可照常使用；原生入口在独立 <code>:plugin</code> 进程里执行。</p>

<h2 id="when">什么时候需要原生</h2>
<ul>
  <li>要用 JNI / 第三方 so（图像处理、音视频、压缩、算法库等）。</li>
  <li>需要大量计算或二进制处理，JS 性能不够。</li>
  <li>需要接收后台任务（<code>submitJob</code>）、定时任务（<code>schedule</code>）或启动事件 <code>event:app_start</code>。</li>
</ul>
<p>纯 UI、网络请求、文件读写、任务提交与调度，网页层用 <code>window.AFFPlugin</code> 就能完成，不需要写 dex。</p>

<h2 id="manifest">manifest.native 声明</h2>
<pre><code>{
  "id": "com.example.nativeplug",
  "name": "原生示例",
  "version": "1.0.0",
  "entry": "assets/index.html",
  "permissions": [],
  "native": {
    "service": "com.example.nativeplug.Entry",
    "libs": ["libs/libcore.so"],
    "abi": ["arm64-v8a"]
  }
}</code></pre>
<ul>
  <li><code>service</code>：入口类的<b>全限定类名</b>，必须属于插件自己的包，<b>不能</b>以 <code>com.mineways.</code> 开头（否则拒装）。</li>
  <li><code>libs</code>：包内 so 的相对路径列表；安装时逐个校验文件存在。</li>
  <li><code>abi</code>：可选声明；不设白名单，宿主只把插件自己的 <code>lib/</code> 作为库搜索路径，实际能否加载由设备 ABI 与 so 本身决定。</li>
  <li>dex 文件放在插件根目录：<code>classes.dex</code> 或 <code>plugin.dex</code>，或根目录任意 <code>*.dex</code>（都会加入类路径）。</li>
</ul>

<h2 id="contract">入口类契约</h2>
<p>入口类必须提供一个<b>公开静态方法</b>：</p>
<pre><code>public static String invoke(String method, String args)</code></pre>
<ul>
  <li>宿主用反射调用：<code>Class.forName(service, true, pluginClassLoader)</code> → <code>getDeclaredMethod("invoke", String.class, String.class)</code> → <code>invoke(null, method, args)</code>。</li>
  <li><code>method</code> 为空时传空串 <code>""</code>，<code>args</code> 为空时传 <code>""</code>；返回值 <code>null</code> 按空串处理，其余转成字符串返回给调用方。</li>
  <li>抛异常会被捕获并返回 <code>"ERROR: 异常类名: 消息"</code>（取最内层 cause）。</li>
  <li><b>没有 Context 参数</b>：入口类拿不到 Android Context。需要文件/配置/路径时由网页层通过 <code>args</code> 传进来（例如数据目录路径由 JS 侧拼好，或直接让网页层完成文件 I/O）。</li>
  <li>入口类不要 <code>import</code> 或引用 <code>com.mineways.*</code> 的任何类：运行时类加载器会直接拒绝加载宿主包。</li>
</ul>

<h2 id="process">进程与调用模型</h2>
<div class="table-wrap"><table>
<thead><tr><th>环节</th><th>行为</th></tr></thead>
<tbody>
<tr><td>运行进程</td><td><code>:plugin</code> 独立进程（<code>PluginProcessService</code>，<code>android:process=":plugin"</code>）</td></tr>
<tr><td>加载方式</td><td><code>PluginClassLoader extends DexClassLoader</code>：类路径 = 插件目录下全部 <code>*.dex</code>；库搜索路径 = 插件目录下 <code>lib/</code>；父加载器为宿主类加载器但拦截 <code>com.mineways.*</code></td></tr>
<tr><td>IPC</td><td>AIDL：<code>IPluginHost.invoke(String method, String args)</code>；宿主 <code>PluginNative.call(ctx, pluginId, method, args)</code> 负责绑定与调用</td></tr>
<tr><td>绑定等待</td><td>30 秒；绑定失败返回 <code>"ERROR: bind failed"</code>，超时返回 <code>"ERROR: timeout connecting :plugin"</code></td></tr>
<tr><td>单次调用超时</td><td>300 秒；超时后返回错误，不拖垮主进程</td></tr>
<tr><td>类加载器生命周期</td><td><b>每次调用都会新建 ClassLoader</b>：静态变量不会跨调用保留；需要持久化请由网页层存数据目录、或通过 <code>args</code> 传入路径</td></tr>
<tr><td>崩溃影响</td><td>只影响 <code>:plugin</code> 进程；宿主记录崩溃次数（5 分钟内 3 次自动停用该插件）</td></tr>
</tbody>
</table></div>

<h2 id="build">构建 dex 与 so</h2>
<p>先用 Java 8 语法编译，再用 Android SDK 自带 <code>d8</code> 转 dex：</p>
<pre><code># 1) 编译（JDK 17 可以编译到 8 字节码）
javac --release 8 -d out Entry.java

# 2) 转 dex（ANDROID_HOME 指向 Android SDK）
$ANDROID_HOME/build-tools/36.1.0/d8.bat --lib $ANDROID_HOME/platforms/android-34/android.jar \
    --output out out/com/example/nativeplug/Entry.class

# 3) 生成的 out/classes.dex 放到插件根目录</code></pre>
<p>带 so 时用 NDK 或 clang 交叉编译，输出放到 <code>libs/</code> 并把 <code>libs/xxx.so</code> 写进 <code>native.libs</code>：</p>
<pre><code>$ANDROID_NDK_HOME/toolchains/llvm/prebuilt/windows-x86_64/bin/aarch64-linux-android26-clang \
    -shared -fPIC -o libs/libcore.so core.c</code></pre>
<p>入口类里用 <code>System.loadLibrary("core")</code>（去掉 <code>lib</code> 前缀与 <code>.so</code>）；宿主把 <code>库目录/lib</code> 设为库搜索路径，所以 so 必须放在插件目录的 <code>lib/</code> 下（不是 <code>libs/</code>，安装后两者不要混淆：<code>native.libs</code> 里写的是包内路径 <code>libs/libcore.so</code>，解压后也在 <code>libs/</code>；<b>库搜索路径是 <code>lib/</code></b>，所以建议直接把 so 放 <code>lib/libcore.so</code> 并在 <code>native.libs</code> 写 <code>lib/libcore.so</code>）。</p>
<div class="callout"><b>路径建议</b>：so 统一放 <code>lib/</code>，清单写 <code>"libs": ["lib/libcore.so"]</code>；入口类里 <code>System.loadLibrary("core")</code>。这样安装校验与运行时库搜索路径一致，最不容易出错。</div>

<h2 id="example">完整示例</h2>
<pre><code>package com.example.nativeplug;

public final class Entry {

    // 宿主调用：method + args 由网页层 AFFPlugin.submitJob/schedule/callPlugin 或
    // 启动事件 event:app_start 传入
    public static String invoke(String method, String args) {
        if (method == null) method = "";
        if (args == null) args = "";
        switch (method) {
            case "ping":
                return "pong";
            case "echo":
                return args;
            case "sum":
                try {
                    String[] p = args.split(",");
                    long a = Long.parseLong(p[0].trim());
                    long b = Long.parseLong(p[1].trim());
                    return String.valueOf(a + b);
                } catch (Throwable t) {
                    return "ERROR: bad args";
                }
            case "event:app_start":
                // 启动事件：不要做耗时超过 30 秒的事
                return "started";
            default:
                return "ERROR: unknown method " + method;
        }
    }
}</code></pre>
<p>网页层调用：</p>
<pre><code>// 同步（找宿主另一个插件/自身）：callPlugin 是宿主中转，能直接调任何已启用插件的 invoke
// 这里演示用 submitJob 跑后台任务
var r = JSON.parse(AFFPlugin.submitJob('求和', 'sum', '3,4'));
// 任务中心会执行 Entry.invoke("sum", "3,4") 并把返回值写进任务结果</code></pre>

<h2 id="scan">安全扫描红线</h2>
<p>安装时会扫描包内所有 dex / so 字符串（单文件 ≤ 256MB，分块扫描），命中下列任一符号<b>直接拒装</b>并列出命中项：</p>
<div class="table-wrap"><table>
<thead><tr><th>类别</th><th>禁止出现的符号</th></tr></thead>
<tbody>
<tr><td>云控</td><td><code>com/mineways/cloud/CloudFlags</code>、<code>FeatureCatalog</code>、<code>CloudCatalog</code>、<code>FeatureGate</code></td></tr>
<tr><td>更新闸门</td><td><code>UpdateGateActivity</code>、<code>UpdateState</code>、<code>policy.json</code>、<code>releases/latest</code></td></tr>
<tr><td>签名 / 组件开关</td><td><code>setComponentEnabledSetting</code>、<code>GET_SIGNATURES</code>、<code>PackageManager.getPackageInfo</code></td></tr>
<tr><td>宿主核心</td><td><code>MagicLoaderActivity</code>、<code>KgmCore</code>、<code>KgmStreamServer</code>、<code>NeteaseDecryptor</code>、<code>NeteaseSaveExporter</code>、<code>NeteaseWorldScanner</code>、<code>KugouSsa</code></td></tr>
<tr><td>危险反射 / 二次加载</td><td><code>java.lang.Runtime</code>（或 <code>java/lang/Runtime</code>）、<code>DexClassLoader</code>、<code>PathClassLoader</code></td></tr>
</tbody>
</table></div>
<p>运行时另有一层拦截：类加载器拒绝加载 <code>com.mineways.*</code>。因此原生插件里不要引用宿主类，也不要在代码里嵌入这些字符串（即使不调用，扫描命中也会拒装）。</p>

<h2 id="limits">超时、崩溃与限制</h2>
<ul>
  <li>连接等待 30 秒、单次调用超时 300 秒；<code>invoke</code> 在 Binder 线程执行，宿主网页侧同步等待。</li>
  <li>同一插件 5 分钟内崩溃 3 次 → 自动停用（管理页可恢复）；页面加载失败也会计一次失败。</li>
  <li><code>native.service</code> 不能以 <code>com.mineways.</code> 开头；dex 至少有一个（否则运行返回 <code>ERROR: plugin has no dex</code>）。</li>
  <li>没有 Context；每次调用重建类加载器；进程崩溃只影响 <code>:plugin</code>。</li>
</ul>

<h2 id="debug">调试建议</h2>
<ul>
  <li>先用 <code>ping</code> 这样的无副作用方法验证链路（通过 <code>submitJob</code> 提交后到「关于 → 快捷入口 → 任务中心」看结果）。</li>
  <li>异常信息会以 <code>ERROR: ...</code> 字符串返回，不会让宿主崩溃；把返回值显示到插件页面上排查。</li>
  <li>网页层 <code>AFFPlugin.log()</code> 写 logcat，tag 为 <code>MwPlugin:&lt;id&gt;</code>；原生层在 <code>:plugin</code> 进程里默认看不到宿主页面日志，建议把结果都通过返回值带回页面。</li>
</ul>
""",
}

PAGES["plugin/background.html"] = {
    "title": "后台任务、定时与事件钩子",
    "desc": "原生插件接入宿主后台体系：submitJob 任务中心、schedule 定时任务、event:app_start 启动事件与 unschedule 取消，含完整流程、限制与排错。",
    "plain": "网页插件只在页面打开时活着；想让插件在后台干活，就用这三个入口：提交任务到任务中心（立刻在后台跑）、注册定时（到点自动跑）、监听启动事件（应用启动时跑）。它们都调用插件的原生入口。",
    "toc": [("pre", "前提：原生入口"), ("job", "后台任务 submitJob"), ("schedule", "定时任务 schedule"), ("event", "启动事件 event:app_start"), ("cancel", "取消与清理"), ("limits", "限制与行为"), ("debug", "怎么看结果与排错")],
    "html": """
<h1>后台任务、定时与事件钩子</h1>
<p class="lead">三者的共同点：都通过插件清单里的 <code>native.service</code> 调用 <code>public static String invoke(String method, String args)</code>。没有原生入口的插件调用 <code>submitJob / schedule</code> 会得到 <code>NO_NATIVE</code>。</p>

<h2 id="pre">前提：原生入口</h2>
<pre><code>"native": { "service": "com.example.nativeplug.Entry" }</code></pre>
<p>入口实现见 <a href="native.html">原生插件开发指南</a>。下面的 <code>method</code> / <code>args</code> 会原样传给这个入口。</p>

<h2 id="job">后台任务 submitJob</h2>
<pre><code>var r = JSON.parse(AFFPlugin.submitJob('重建索引', 'rebuild', '{"force":true}'));
if (r.ok) console.log('任务 id', r.id);   // 例如 jm3x9k2-0
else console.warn(r.code);                 // NO_NATIVE / JOB_DENIED</code></pre>
<ol class="steps">
  <li>方法在任务中心提交一条任务：<code>kind = plugin_&lt;flagId&gt;</code>，标题是你传的 <code>title</code>（为空则默认「插件名 · 后台任务」）。</li>
  <li>工作线程里先在后台调用 <code>PluginNative.call</code> 执行 <code>invoke(method, args)</code>（进度从 0.05 开始）。</li>
  <li>入口返回后，返回值写入任务的「结果」，进度置 1.0，任务完成；入口抛异常或超时则任务失败，失败原因进任务记录。</li>
  <li>任务出现在「关于 → 快捷入口 → 任务中心」：可看进度 / 结果 / 取消；提交返回的 <code>id</code> 可用来对账。</li>
</ol>
<ul>
  <li><b>取消是协作式的</b>：<code>invoke</code> 执行期间宿主只是打取消标记；等原生调用返回后任务线程检查取消并标记为已取消。原生入口本身不能被打断。</li>
  <li>任务中心受云控总闸控制：总闸关闭时 <code>submitJob</code> 返回 <code>JOB_DENIED</code>。</li>
  <li>任务全局并发由宿主任务中心决定（默认 2）；插件任务与导出 / 转换等任务共享队列。</li>
  <li>本插件任务没有登记「重试 Factory」，因此在任务中心不能点重试，需要重新导回插件页发起。</li>
</ul>

<h2 id="schedule">定时任务 schedule</h2>
<pre><code>// 每 60 分钟调用一次 Entry.invoke("heartbeat", "")
var s = JSON.parse(AFFPlugin.schedule(60, 'heartbeat', ''));
if (s.ok) {
  AFFPlugin.storageSet('sched_id', s.id);
  console.log('定时任务 id', s.id);   // 形如 s1m2n3o4_0
}</code></pre>
<ul>
  <li><b>最小间隔 15 分钟</b>：传小于 15 的值会被钳到 15；单位是分钟。</li>
  <li><b>调度存储</b>：调度表保存在 <code>aff_plugins</code> 的 <code>schedules</code> 里（id、pluginId、method、args、intervalMin）。</li>
  <li><b>触发方式</b>：AlarmManager 一次性闹钟（<code>setAndAllowWhileIdle</code>）；<code>PluginScheduleReceiver</code> 收到广播后在后台线程调用 <code>PluginNative.call</code>，完成后排下一次。若此时插件已被停用或卸载，自动移除该调度。</li>
  <li><b>开机与覆盖安装</b>：系统发送 <code>BOOT_COMPLETED</code> / <code>MY_PACKAGE_REPLACED</code> 后，宿主按原间隔重新排程（从头算一个完整间隔）。</li>
  <li><b>省电影响</b>：系统进入深度休眠时闹钟可能延后触发（Doze 机制），不会丢失，但触发时间不保证精确到分钟。</li>
</ul>

<h2 id="event">启动事件 event:app_start</h2>
<ul>
  <li>应用启动完成插件初始化后（<code>PluginManager.init()</code> 之后），宿主对<b>所有已启用且带原生入口</b>的插件各起一个独立线程，调用 <code>invoke("event:app_start", "")</code>。</li>
  <li>每个插件独立线程、异步执行，不阻塞启动流程；返回值被忽略。</li>
  <li>适合做：轻量预热、检查本地缓存、上报计数等；不要在这里做耗时操作（会占用 <code>:plugin</code> 进程线程），重活请从事件里记录，或由用户操作触发 <code>submitJob</code>。</li>
  <li>目前只有 <code>app_start</code> 一个事件；其它自定义方法可以通过 <code>callPlugin</code> / <code>submitJob</code> 主动触发。</li>
</ul>

<h2 id="cancel">取消与清理</h2>
<pre><code>// 取消定时任务（保存 schedule 返回的 id）
var ok = AFFPlugin.unschedule(savedId);</code></pre>
<ul>
  <li><code>unschedule(id)</code> 从调度表删除并取消 AlarmManager 闹钟，返回是否找到并删除。</li>
  <li>插件停用 / 云端关闭 / 卸载：触发时发现插件不可用会自动清掉调度；卸载还会调用 <code>PluginScheduler.forgetPlugin</code> 一次性清理该插件的全部定时任务。</li>
  <li>后台任务在任务中心里随时可以点取消；卸载插件不会自动取消已提交的在途任务。</li>
</ul>

<h2 id="limits">限制与行为</h2>
<div class="table-wrap"><table>
<thead><tr><th>项目</th><th>值 / 说明</th></tr></thead>
<tbody>
<tr><td>原生调用超时</td><td>300 秒（连接等待 30 秒）</td></tr>
<tr><td>定时最小间隔</td><td>15 分钟</td></tr>
<tr><td>定时数量</td><td>不设硬上限（调度表随 <code>aff_plugins</code> 保存）；每个调度每周期一次调用</td></tr>
<tr><td>任务并发</td><td>任务中心全局并发（默认 2）</td></tr>
<tr><td>启动事件</td><td>每次应用启动派发一次，仅带原生入口且启用的插件</td></tr>
<tr><td>没有原生入口</td><td><code>submitJob / schedule</code> 返回 <code>NO_NATIVE</code></td></tr>
</tbody>
</table></div>

<h2 id="debug">怎么看结果与排错</h2>
<ol class="steps">
  <li><b>任务</b>：任务中心里找标题对应的记录，结果栏就是 <code>invoke</code> 的返回值；失败时显示异常信息。返回 <code>ERROR: ...</code> 表示入口内部出错（看异常类名与消息）。</li>
  <li><b>定时</b>：确认 <code>schedule</code> 返回 <code>ok:true</code>；确认间隔 ≥ 15；确认插件仍启用；省电模式 / 强杀后台可能延迟。可在 <code>invoke</code> 里把执行记录写到由网页层传入的 <code>args</code> 路径（或让入口返回信息，由下一次页面打开时核对）。</li>
  <li><b>事件</b>：入口返回内容不会展示，可在 <code>event:app_start</code> 分支直接用标准 Java 文件 API 写日志（路径写在插件内常量里，例如数据目录绝对路径不可得时由网页先写入配置）。</li>
  <li><b>日志</b>：网页层用 <code>AFFPlugin.log(msg)</code>，logcat tag 为 <code>MwPlugin:&lt;id&gt;</code>；系统日志可在「关于 → 诊断 → 日志记录」查看和复制。</li>
</ol>
""",
}

PAGES["plugin/troubleshoot.html"] = {
    "title": "报错与排查",
    "desc": "插件安装、运行、能力桥、原生与定时阶段的常见报错原文、原因与处理步骤，以及日志与反馈渠道。",
    "plain": "插件出问题分三类：装不上、打不开/调不通、后台不跑。这一页按提示原文对照原因与做法，最后给出取日志和反馈的渠道。",
    "toc": [("install", "安装阶段报错"), ("run", "运行与打开"), ("bridge", "能力桥返回错误码"), ("native", "原生与定时"), ("debug", "排查步骤"), ("feedback", "取日志与反馈")],
    "html": """
<h1>报错与排查</h1>
<p class="lead">先找提示原文，再看原因与处理。安装失败会在弹窗里列出具体原因；运行期桥调用返回 <code>{"ok":false,"code":"..."}</code>。</p>

<h2 id="install">安装阶段报错</h2>
<div class="table-wrap"><table>
<thead><tr><th>提示原文</th><th>原因</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td>安装包超过 2GB 上限或读取失败</td><td>zip 超过 2GB，或系统选择器返回的流读不出来</td><td>精简资源（视频/大素材放网络或下载目录）；换文件管理器重新选择</td></tr>
<tr><td>安装包是空文件</td><td>选到了 0 字节文件</td><td>确认导出/压缩成功、文件大小正常</td></tr>
<tr><td>含敏感调用，已拒装：……</td><td>dex / so 命中安全扫描符号（见 <a href="review.html">安全与审核规范</a>）</td><td>去掉对宿主类与敏感 API 的引用；注意字符串常量也会命中</td></tr>
<tr><td>安装包根目录缺少 manifest.json</td><td>zip 里多包了一层文件夹，或清单名字/位置不对</td><td>在插件文件夹<b>内部</b>打包，确保 zip 第一条是 <code>manifest.json</code></td></tr>
<tr><td>manifest.json 过大</td><td>清单超过 1MB</td><td>把数据移到独立文件，清单只留字段</td></tr>
<tr><td>清单不是合法 JSON：…</td><td>多了逗号、缺引号、注释等</td><td>用 JSON 校验器检查，UTF-8 保存</td></tr>
<tr><td>id 不合法（要求小写字母/数字/点…）</td><td>id 不符合 <code>^[a-z0-9]+(\\.[a-z0-9_-]+)+$</code> 或用了大写</td><td>改成反向域名写法，如 <code>com.example.mytool</code></td></tr>
<tr><td>id 不能以 plugin_ 开头</td><td>与宿主插件投影前缀冲突</td><td>换一个前缀</td></tr>
<tr><td>缺少 name / version 必须是…</td><td>清单缺必填字段或版本不是数字点分</td><td>补 <code>name</code>；版本写 <code>1.0</code> 或 <code>1.0.0</code></td></tr>
<tr><td>apiVersion N 高于本应用支持的 1</td><td>插件按未来接口编写</td><td>把 <code>apiVersion</code> 改为 1 或删除（默认 1）</td></tr>
<tr><td>entry 路径不合法 / 安装包缺少入口文件：…</td><td>entry 含 <code>..</code>、绝对路径，或包内没有该文件</td><td>检查 entry 相对路径与包内实际文件名大小写</td></tr>
<tr><td>清单里的 icon / native.libs 不存在：…</td><td>清单引用了包内没有的文件</td><td>补文件或删掉该引用</td></tr>
<tr><td>安装包含非法路径（zip slip）：…</td><td>zip 条目含 <code>..</code> 或绝对路径/符号链接</td><td>用规范打包脚本重新打包，不要手工塞非常规路径</td></tr>
<tr><td>安装包文件数超过 200000 上限 / 解压后体积超过 4GB 上限</td><td>包内文件太多或解压太大</td><td>减少文件（合并资源）、清理无用文件</td></tr>
<tr><td>已有更高版本 X，降级安装需要强制覆盖</td><td>同 id 新包版本低于已安装版本</td><td>升版本号重新打包；或按界面提示强制覆盖（会替换旧版）</td></tr>
<tr><td>插件数量已达上限（500 个）</td><td>安装数量到顶</td><td>卸载不用的插件</td></tr>
<tr><td>插件 id 与内置功能冲突：…</td><td>id 与本地功能注册表 key 同名</td><td>换 id</td></tr>
<tr><td>native.service 不能指向宿主类</td><td>入口类以 <code>com.mineways.</code> 开头</td><td>用插件自己的包名</td></tr>
<tr><td>插件系统已被云端关闭</td><td>插件总开关被远程关闭</td><td>联系开发者申请恢复；见 <a href="../contribute/contact.html">联系与反馈</a></td></tr>
<tr><td>安装失败：…</td><td>解压/落盘等 I/O 异常</td><td>看冒号后的消息；确认剩余存储空间足够</td></tr>
</tbody>
</table></div>

<h2 id="run">运行与打开</h2>
<div class="table-wrap"><table>
<thead><tr><th>现象 / 提示</th><th>原因</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td>插件不存在或已卸载</td><td>入口指向的插件已被卸载 / 注册表失效</td><td>回插件中心确认已安装并启用</td></tr>
<tr><td>插件已被停用或已被云端关闭</td><td>用户停用、自动停用、云端关闭或命中黑名单</td><td>插件中心查看状态并启用；若显示「云端下架」需联系开发者</td></tr>
<tr><td>缺少插件入口文件：…</td><td>安装后入口文件丢失（清理工具误删）</td><td>重新导入插件包</td></tr>
<tr><td>插件页面加载失败：…</td><td>入口页无法加载（编码/路径/资源缺失）或 WebView 异常</td><td>确认 entry 文件存在且为合法 HTML；连续失败会触发自动停用，修复后重新导入</td></tr>
<tr><td>页面白屏 / 脚本不执行</td><td>用了 ES module 被 file:// CORS 拦截、脚本报错、或 WebView 内核过旧</td><td>改用普通 <code>&lt;script&gt;</code> / 内联脚本；在页面显示 <code>window.onerror</code> 信息；更新系统 WebView</td></tr>
<tr><td>插件反复崩溃已自动停用（5 分钟内 3 次）</td><td>页面加载失败或原生崩溃累计 3 次</td><td>修复后插件中心点启用/恢复；或重新导入新版本</td></tr>
<tr><td>来源条不显示</td><td>清单 <code>hideSourceBar: true</code></td><td>改为 false；来源条用于让用户知道当前是插件页面</td></tr>
</tbody>
</table></div>

<h2 id="bridge">能力桥返回错误码</h2>
<div class="table-wrap"><table>
<thead><tr><th>code</th><th>原因</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td><code>PERM_DENIED</code></td><td>未在 <code>permissions</code> 声明对应权限（share / clipboard / notify / network / storage.read / storage.write），或 <code>cloudGet</code> 的 key 不是 <code>plugin_&lt;flagId&gt;_</code> 前缀</td><td>补声明后重新导入；cloudGet 换自己前缀</td></tr>
<tr><td><code>ONLY_HTTP</code></td><td>fetch 的 URL 不是 http/https 开头</td><td>补协议头</td></tr>
<tr><td><code>TOO_LARGE</code></td><td>单次数据超过 64MB</td><td>分片读写，或改走数据目录 / 下载目录分块</td></tr>
<tr><td><code>NETWORK</code></td><td>连接/读取失败、证书/超时</td><td>看返回的 <code>error</code>；确认 URL 可达与超时（连接 30s / 读取 120s）</td></tr>
<tr><td><code>CANCELLED</code></td><td>pickFile 用户取消，或 600 秒未选择</td><td>正常流程，提示用户重选</td></tr>
<tr><td><code>READ_FAILED</code> / <code>WRITE_FAILED</code></td><td>文件流打不开，或存储空间/权限问题</td><td>确认文件仍在、剩余空间充足</td></tr>
<tr><td><code>BAD_NAME</code> / <code>BAD_PATH</code></td><td>保存名或数据路径为空/非法（含 <code>..</code> 越界）</td><td>只传相对插件数据根的合法路径</td></tr>
<tr><td><code>BAD_KEY</code> / <code>BAD_ID</code></td><td>openTool key 为空，或 callPlugin 的 pluginId 为空</td><td>传非空字符串</td></tr>
<tr><td><code>NOT_FOUND</code></td><td>openTool 的 key 不存在；callPlugin 的目标插件未安装；pluginReadFile/pluginAssetRead 文件不存在</td><td>用 <code>hostTools()</code> 查 key；确认路径拼写与大小写</td></tr>
<tr><td><code>DISABLED</code></td><td>目标功能被云控/本地开关关掉；目标插件被停用</td><td>换目标或等恢复</td></tr>
<tr><td><code>NO_INTENT</code></td><td>openTool 目标是网页条目（没有本地页面）</td><td>网页条目用 <code>openUrl</code> 打开其 URL</td></tr>
<tr><td><code>NO_NATIVE</code></td><td>调用 submitJob / schedule，但插件清单没有 <code>native.service</code></td><td>补 <code>native</code> 并放 dex；或改用网页层直接完成</td></tr>
<tr><td><code>JOB_DENIED</code></td><td>任务中心被云控关闭或尚未初始化</td><td>等任务中心可用再试</td></tr>
<tr><td><code>ERROR</code></td><td>宿主内部异常（文件 IO、JSON 等）</td><td>看 logcat / 日志记录；把复现步骤反馈</td></tr>
</tbody>
</table></div>

<h2 id="native">原生与定时</h2>
<div class="table-wrap"><table>
<thead><tr><th>返回 / 现象</th><th>原因</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td><code>ERROR: bind failed</code> / <code>ERROR: timeout connecting :plugin</code></td><td>无法绑定 <code>:plugin</code> 进程或 30 秒内未连接</td><td>确认宿主版本支持插件进程；稍后重试；看系统是否限制了后台进程</td></tr>
<tr><td><code>ERROR: plugin has no dex</code></td><td>插件目录里没有 <code>*.dex</code></td><td>构建 dex 并放到插件根目录</td></tr>
<tr><td><code>ERROR: not a native plugin</code></td><td>清单没有 <code>native.service</code></td><td>补声明并重新导入</td></tr>
<tr><td><code>ERROR: ClassNotFoundException: 入口类</code></td><td><code>native.service</code> 类名写错、dex 包名不对、或类加载器拒绝了 <code>com.mineways.*</code></td><td>核对全限定类名与 dex 里的包路径；不要引用宿主包</td></tr>
<tr><td><code>ERROR: NoSuchMethodException: invoke</code></td><td>入口类没有 <code>public static String invoke(String, String)</code></td><td>按契约补方法（必须 static、public、两个 String 参数）</td></tr>
<tr><td><code>ERROR: 某异常: …</code></td><td>入口内部抛出异常</td><td>看异常类与消息，加 try/catch 返回可读错误</td></tr>
<tr><td>定时任务不触发</td><td>间隔被钳到 15 分钟但用户预期更短；应用被强杀/系统深度休眠导致延后；插件被停用或卸载</td><td>确认 schedule 返回 ok 与间隔；保持插件启用；接受 Doze 延后；重启/覆盖安装后会自动重排</td></tr>
<tr><td>任务一直是排队中</td><td>任务中心并发被占满，或总闸被关</td><td>等前面的任务完成；关闭其它长任务</td></tr>
<tr><td>点取消后任务还在跑</td><td>取消是协作式：原生 <code>invoke</code> 返回后才退出</td><td>等它返回；设计入口方法时尽量让单次耗时可控</td></tr>
</tbody>
</table></div>

<h2 id="debug">排查步骤</h2>
<ol class="steps">
  <li><b>先看插件中心</b>：状态是「已启用 / 已停用 / 反复崩溃已自动停用 / 插件系统已被云端关闭 / 已被云端下架」，以及崩溃计数。</li>
  <li><b>再复现并看返回</b>：在页面里把每次桥调用的返回值 <code>JSON.stringify</code> 显示出来，对照上面的错误码表。</li>
  <li><b>看任务中心</b>：后台任务的进度、结果、失败原因是直接证据。</li>
  <li><b>看日志</b>：<code>AFFPlugin.log()</code> 写 logcat（tag <code>MwPlugin:&lt;id&gt;</code>）；应用内「关于 → 诊断 → 日志记录」可复制全量日志。</li>
  <li><b>做最小复现</b>：把页面和清单精简到最少代码，确认是哪个字段/哪个方法出的问题。</li>
</ol>

<h2 id="feedback">取日志与反馈</h2>
<ul>
  <li>发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>，主题写「插件问题：插件名」；附：应用版本（关于 → 概览）、插件 id 与版本、复现步骤、返回原文 / logcat 片段。</li>
  <li>能访问 GitHub 时也可以到 <a href="https://github.com/151shi23/AshenFlameFoundry/issues" target="_blank" rel="noopener">Issues</a> 提；插件机制改进建议同样欢迎。</li>
</ul>
""",
}

PAGES["plugin/faq.html"] = {
    "title": "插件开发 FAQ",
    "desc": "插件开发的常见问题：定位与边界、能不能做什么、网页/原生/主题/注入细节、打包升级、调试与分发。",
    "plain": "把开发者最常问的问题集中在这里：插件能做什么、不能做什么、网页里有哪些坑、怎么打包升级、怎么调试和分发。",
    "toc": [("scope", "定位与边界"), ("web", "网页与前端"), ("native", "原生与后台"), ("theme", "主题与注入"), ("pack", "打包与升级"), ("debug", "调试与分发")],
    "html": """
<h1>插件开发 FAQ</h1>
<p class="lead">按主题分组的常见问答。完整机制见 <a href="overview.html">插件机制概览</a> 与各专题页。</p>

<h2 id="scope">定位与边界</h2>
<h3>插件和内置功能有什么区别？</h3>
<p>内置功能随安装包发布、由宿主代码实现；插件是独立的 zip，用户手动导入，能新增工具、站点、主题、内容包、注入，以及带 dex/so 的原生能力。插件不参与宿主签名与云控核心。</p>
<h3>插件到底能做什么、不能做什么？</h3>
<p>能：任意网页界面、调 40+ 宿主能力、读写自己的数据目录、读写下载目录、网络请求（http/https + 自定义头）、打开宿主功能、调其它插件、后台任务、定时任务、启动事件、全局主题、页面注入、原生 dex/so。<br>不能：修改云控 / 更新闸门 / APK 签名、调用网易解密与 KGM 解密核心、替换应用启动图标、绕过权限模型访问未声明能力。完整矩阵见 <a href="overview.html#freedom">最高自由度能力矩阵</a>。</p>
<h3>插件能上架自己的页面/资源吗？</h3>
<p>插件不能直接写资源广场数据；资源投稿仍按 <a href="../advanced/publish-resource.html">上架资源</a> 的流程发邮件或走仓库。插件可以在自己的页面里做本地管理和导出。</p>
<h3>为什么安装时提示「含敏感调用，已拒装」？</h3>
<p>插件包里 dex / so 出现了宿主禁止的符号（云控、闸门、签名、解密核心、危险反射）。即使只是字符串常量也会命中。见 <a href="review.html">安全与审核规范</a>。</p>

<h2 id="web">网页与前端</h2>
<h3>网页里能用 npm / 打包工具吗？</h3>
<p>可以。用 Vite / esbuild 等把代码打成普通脚本（IIFE 或单文件），引用相对路径资源即可；不建议直接发布 <code>type="module"</code>，因为 <code>file://</code> 下模块加载可能被 CORS 拦截。</p>
<h3>为什么 script 里取不到 AFFPlugin？</h3>
<p><code>window.AFFPlugin</code> 只在插件宿主页（PluginHostActivity）注入；页面脚本需在 DOM 就绪后调用。注入到别的宿主页面的脚本没有 AFFPlugin。</p>
<h3>fetch 为什么不能直接调接口？</h3>
<p>页面自己发起的跨域 fetch 受 WebView 同源策略限制；联网请统一走 <code>AFFPlugin.fetch / fetchWithHeaders</code>（宿主代理，需要 <code>network</code> 权限）。</p>
<h3>能读手机里的任意文件吗？</h3>
<p>不能直接读。用户主动选的文件走 <code>pickFile</code>（SAF，≤64MB）；插件自己的数据目录随时读写；公共下载目录只能写自己插件的子目录；包内文件用相对路径或 <code>pluginAssetRead</code>。</p>
<h3>页面状态存在哪？</h3>
<p>三个选择：<code>localStorage</code>（页面级）、<code>storageSet/Get</code>（键值配置）、<code>pluginWriteFile</code> 等（数据目录，任意文件）。后两者卸载插件（默认删数据）会清空。</p>

<h2 id="native">原生与后台</h2>
<h3>原生插件能拿到 Context 吗？</h3>
<p>不能。入口契约只有 <code>invoke(String method, String args)</code>；需要路径/参数时由网页层传 <code>args</code>。真实设备上的文件 I/O 也可以交给网页层用桥方法完成。</p>
<h3>为什么原生入口的静态变量不生效？</h3>
<p>宿主每次调用都会重建 <code>PluginClassLoader</code>，静态状态不跨调用保留。要持久化请在入口里用标准文件 I/O 写文件，或把状态保存在网页层的数据目录后通过 <code>args</code> 传入。</p>
<h3>定时任务最小间隔是多少？能更频繁吗？</h3>
<p>15 分钟；小于 15 的值会被钳到 15。需要更即时请在页面打开时用 <code>submitJob</code> 或直接调用。</p>
<h3>插件能常驻后台服务吗？</h3>
<p>不能自行拉起常驻 Service；后台能力通过任务中心、定时任务（≥15 分钟）与启动事件提供。原生代码在 <code>:plugin</code> 进程中执行。</p>
<h3>为什么调 submitJob 返回 NO_NATIVE？</h3>
<p>插件清单没有 <code>native.service</code>，或没放 dex。纯网页插件不能提交原生任务（网页层的网络/文件操作本身就是即时的）。</p>

<h2 id="theme">主题与注入</h2>
<h3>主题包能改哪些东西？会影响整个应用吗？</h3>
<p>能全局改：强调色/第二强调色、背景、顶部底色、surface、描边、三级文字色、圆角、间距密度、卡片间距、玻璃强度/模糊/折射、字体族/缩放、圆角风格、卡片样式、列数、描边宽度、图标着色、玻璃色调。选中后在 <code>MwSkin.resolve</code> 最后合并，覆盖整个应用界面。见 <a href="theme.html">主题包规范</a>。</p>
<h3>主题包为什么没生效？</h3>
<p>确认三点：<code>contributes.theme.file</code> 指向的文件存在且是合法 JSON；在插件中心点了「使用」；颜色格式是 <code>#RRGGBB</code> 或 <code>#AARRGGBB</code>（写错会被忽略）。</p>
<h3>注入生效范围为什么和预期不同？</h3>
<p><code>pages</code> 按页面标识匹配：<code>plugin</code> 只匹配插件页，<code>web:*</code> 只匹配 WebView 宿主页，<code>*</code> 才全选。在线工具页标识是 <code>web:&lt;域名&gt;</code>。见 <a href="inject.html">页面注入指南</a>。</p>
<h3>一条注入坏了会影响整个插件吗？</h3>
<p>不会。同一条注入连续失败 3 次只熔断该条，插件其它功能照常。重新安装插件可重置失败计数。</p>

<h2 id="pack">打包与升级</h2>
<h3>为什么导入提示「根目录缺少 manifest.json」？</h3>
<p>压缩时把外层文件夹也压进去了。要在插件目录内部全选文件压缩，或用 <a href="quickstart.html#zip">脚本打包</a>，确保 zip 第一条是 <code>manifest.json</code>。</p>
<h3>升级要换 id 吗？</h3>
<p>不要。同 id 直接导入新版本即可覆盖；<code>version</code> 必须不低于旧版（降级需要强制覆盖）。换 id 会被当成另一个新插件。</p>
<h3>升级会丢数据吗？</h3>
<p>不会。用户启用状态与插件数据目录/键值存储保留；定时任务按原记录继续。</p>
<h3>插件包能多大？能装多少个？</h3>
<p>包 2GB、解压 4GB、20 万文件、最多 500 个插件；单次传输 64MB；扫描单文件上限 256MB。见 <a href="package.html#limits">包体积与文件限制</a>。</p>

<h2 id="debug">调试与分发</h2>
<h3>怎么调试插件？</h3>
<p>页面里把返回结果打印到界面；<code>AFFPlugin.log()</code> 写 logcat（tag <code>MwPlugin:&lt;id&gt;</code>）；应用内「关于 → 诊断 → 日志记录」可取全量日志；原生调用结果在任务中心看。插件中心显示崩溃计数与自动停用状态。</p>
<h3>能做插件商店吗？</h3>
<p>当前没有内置商店，第一版只支持本地 zip 导入。分发方式：把 zip 放网盘 / 聊天 / 仓库 Release，让用户在插件中心手动导入。安装时请提醒用户只装可信来源。</p>
<h3>怎么申请收录或反馈问题？</h3>
<p>发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>（主题写「插件合作」或「插件问题」），或到 <a href="https://github.com/151shi23/AshenFlameFoundry/issues" target="_blank" rel="noopener">GitHub Issues</a> 提。</p>
</ul>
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



PAGES["plugin/extend-map.html"] = {
    "title": '扩展点地图与插件宪法',
    "desc": '插件系统能碰什么、不能碰什么：内核与壳层、14 类扩展点、三种编写形态、界面/控件/主题/设置/导出能力对照、云控是唯一硬边界。',
    "plain": '内核锁死（云控、闸门、签名、解密），其余全部可扩展；插件可以不适配云控，但必须服从云控。',
    "toc": [("split", "内核与壳层"), ("constitution", "插件宪法：云控红线"), ("points", "扩展点地图"), ("forms", "三种编写形态"), ("matrix", "能力对照表"), ("gaps", "仍然受限的部分")],
    "html": """
<h1>扩展点地图与插件宪法</h1>
<p class="lead">先看边界，再看能力。这一页回答三个问题：宿主哪些地方插件碰不到？哪些地方插件能接？每一处怎么接？</p>

<h2 id="split">内核与壳层</h2>
<div class="table-wrap"><table>
<thead><tr><th>层</th><th>内容</th><th>插件能不能碰</th></tr></thead>
<tbody>
<tr><td><b>内核（Kernel）</b></td><td>云控（CloudFlags / 云端配置）、更新闸门、APK 签名、网易与 KGM 解密核心、权限模型</td><td><b>永远不能</b>：静态扫描拒装 + 运行时类加载器拦截 + 宿主侧判定</td></tr>
<tr><td><b>壳层（Shell）</b></td><td>界面与主题、首页与页签、功能入口、任意页面任意控件、设置页、导出流程、插件页、站点、内容包、注入、原生服务</td><td>可以，且按下面的扩展点接入</td></tr>
</tbody>
</table></div>
<p>判断标准只有一条：<b>改坏了会不会影响宿主完整性与用户安全</b>。会 → 内核；不会 → 壳层，应该开放。</p>

<h2 id="constitution">插件宪法：云控红线</h2>
<ol>
  <li><b>云控不可覆盖、不可剔除</b>：插件（含原生 dex / so）不能读取、修改、拦截云控逻辑，也不能引用宿主云控类（<code>com.mineways.*</code> 被类加载器拦截）。</li>
  <li><b>可以不"适配"云控，但必须"服从"云控</b>：插件可以完全不读云控下发的参数；但云控的<b>强制关闭 / 停用 / 下架 / 总开关</b>由宿主在每次能力调用前判定，不依赖插件配合。</li>
  <li><b>停用即失效</b>：用户停用或云控停用后，插件页、页签、<code>ui</code> 规则、<code>icons</code>、悬浮层、主题令牌、主题自绘背景、设置页项目、JS 运行时、原生入口、服务注册、插槽条目全部立即失效，界面与行为回到原生样子。</li>
  <li><b>云控下架是删除</b>：命中 <code>plugin_block</code> 的插件会被删除目录、清数据、记入本地黑名单，不会自动回来。</li>
  <li><b>原生入口同样受限</b>：<code>:plugin</code> 进程调用前会检查 <code>PluginManager.enabled()</code>，被停用/下架时返回 <code>ERROR: DISABLED</code>。</li>
</ol>
<p>这五条写进架构，不靠文档约定：任何新扩展点上线前都必须先过这五条。</p>

<h2 id="points">扩展点地图</h2>
<p>宿主能开放的位置一共 14 类，全部已实现；每类都给出声明方式与对应章节。</p>
<div class="table-wrap"><table>
<thead><tr><th>#</th><th>扩展点</th><th>位置 / 能力</th><th>接入方式</th><th>详见</th></tr></thead>
<tbody>
<tr><td>1</td><td><b>事件钩子（异步）</b></td><td>宿主关键节点广播：<code>app_start</code>、<code>export_before</code>、<code>export_after</code></td><td><code>AFF.on(event, fn)</code> / 原生 <code>onEvent(event, args)</code></td><td><a href="host-script.html">宿主 JS 运行时</a></td></tr>
<tr><td>2</td><td><b>导出过程切入（同步）</b></td><td><code>export_options</code>（改写内核选项串）、<code>export_grid</code>（读写 OBJ/MTL）、<code>export_texture</code>（覆盖贴图）；宿主等插件跑完再继续，产物必进 ZIP</td><td><code>AFF.on(...)</code> + <code>AFF.readFile / writeFile / writeBase64</code></td><td><a href="host-script.html#files">导出过程切入</a></td></tr>
<tr><td>3</td><td><b>服务注册表</b></td><td>插件把能力注册成具名服务，其它插件、宿主按钮按名字调用</td><td><code>AFF.registerService(name, fn)</code> / 原生 <code>onRegisterServices</code></td><td><a href="host-script.html#services">服务</a></td></tr>
<tr><td>4</td><td><b>原生界面改写</b></td><td>任意页面任意控件：改文字 / 颜色 / 字号 / 背景 / 圆角 / 显隐 / 透明度 / 尺寸 / 内边距 / 旋转 / 缩放 / 阴影 / 着色 / 点击行为；换图片、悬浮贴图、换首页图标</td><td><code>contributes.ui</code>（<code>find</code> + <code>set</code> / <code>icon</code> / <code>image</code>）</td><td><a href="native-ui.html">原生界面改写</a></td></tr>
<tr><td>5</td><td><b>任意位置插入新控件</b></td><td>在命中的控件旁边插入按钮 / 标签 / 卡片（单个或数组），支持位置（append / prepend / before / after）与点击动作（打开网址 / 调服务 / 关闭页面）</td><td><code>contributes.ui[].add</code></td><td><a href="native-ui.html#add">插入新控件</a></td></tr>
<tr><td>6</td><td><b>UI 插槽</b></td><td>首页 <code>slot:home.bottom</code>、关于页 <code>slot:about.bottom</code>、设置页 <code>slot:settings.extra</code>、任意 Activity 底部 <code>slot:global.bottom</code> / <code>slot:&lt;Activity&gt;.bottom</code></td><td><code>contributes.slots</code> / <code>AFF.provide(...)</code> / 原生 <code>onProvideSlots()</code></td><td><a href="reference.html#slots">插槽列表</a></td></tr>
<tr><td>7</td><td><b>设置页插件项</b></td><td>在「个性化（界面与主题）」设置页出现开关 / 选项 / 输入框 / 按钮；值持久保存，插件用 <code>AFF.getSetting</code> 读</td><td><code>contributes.settings</code> / <code>AFF.defineSetting({...})</code></td><td><a href="host-script.html#settings">设置项</a></td></tr>
<tr><td>8</td><td><b>主题令牌</b></td><td>色板、圆角、间距、字体、玻璃、首页区块重排、背景图、页签配色，全局生效</td><td>主题 JSON（预制字段）或 <code>"script":"theme.js"</code> 由 JS 计算</td><td><a href="theme.html">主题包规范</a></td></tr>
<tr><td>9</td><td><b>主题自绘背景</b></td><td>主题自己画背景与动画：CSS / Canvas 2D / SVG / WebGL，盖在所有页面最上层且不挡触摸</td><td>主题 JSON 写 <code>"backdrop": "themes/backdrop.html"</code>（或 <code>.js</code>），JS 主题可在令牌里返回 <code>backdrop</code></td><td><a href="theme.html#backdrop">主题自绘</a></td></tr>
<tr><td>10</td><td><b>宿主 JS 运行时（AFF）</b></td><td>清单 <code>script</code> 字段：在宿主进程隐藏 WebView 里运行插件脚本，提供 <code>AFF.*</code> 全套能力</td><td><code>manifest.script</code></td><td><a href="host-script.html">AFF 全量 API</a></td></tr>
<tr><td>11</td><td><b>原生插件 v2</b></td><td><code>:plugin</code> 进程：<code>onLoad()</code>、<code>onEvent</code>、<code>onProvideSlots</code>、<code>onRegisterServices</code>、<code>invoke</code> 三级回落</td><td>dex / so 入口类（<code>manifest.native.service</code>）</td><td><a href="native.html">原生插件开发指南</a></td></tr>
<tr><td>12</td><td><b>网页能力桥</b></td><td>插件页 <code>window.AFFPlugin</code> 40+ 方法（文件、网络、通知、任务、定时、宿主工具…）</td><td>插件自己的 <code>entry</code> 页面</td><td><a href="api.html">插件 API 参考</a></td></tr>
<tr><td>13</td><td><b>页面注入 / 内容包 / 站点 / 工具卡 / 页签</b></td><td>CSS/JS 注入宿主 WebView 页面；数据型内容包；收录站点；网页工具卡；底部导航页签（最多 4 个）</td><td><code>contributes.inject / content / sites / tools / tabs</code></td><td><a href="inject.html">页面注入</a> · <a href="content.html">内容包</a></td></tr>
<tr><td>14</td><td><b>定时与后台任务</b></td><td>按周期触发插件脚本、长任务在后台执行</td><td><code>AFFPlugin.schedule</code> / <code>PluginScheduler</code></td><td><a href="background.html">后台任务与定时</a></td></tr>
</tbody>
</table></div>

<h2 id="forms">三种编写形态，能力对等</h2>
<p>同一个效果往往有三条路，选你最顺手的；三条路都受同一套云控约束。</p>
<div class="table-wrap"><table>
<thead><tr><th>形态</th><th>写什么</th><th>能做什么</th><th>适合</th></tr></thead>
<tbody>
<tr><td><b>声明式</b></td><td>JSON 预制字段（<code>contributes.*</code>、主题令牌、设置项）</td><td>换色、改文案、换图标、改控件、插入控件、加插槽、加设置项、加页签、内容包</td><td>不需要逻辑、装完就生效</td></tr>
<tr><td><b>脚本式</b></td><td>JS：<code>manifest.script</code> 或主题 <code>script</code> / <code>backdrop</code>，跑在宿主隐藏 WebView 里</td><td>动态主题、自绘背景与动画、事件响应、导出切入改网格与贴图、服务提供、设置项读写、跨插件调用</td><td>需要计算、动画、流程介入</td></tr>
<tr><td><b>原生式</b></td><td>dex / so：<code>manifest.native.service</code> 入口类</td><td>深度扩展、性能敏感、需要原生库；可提供插槽 / 服务 / 事件</td><td>重逻辑、JNI、复用已有 Java 代码</td></tr>
</tbody>
</table></div>

<h2 id="matrix">能力对照：界面、控件、主题、设置、导出</h2>
<p>逐项对照宿主每一类东西是否"能改"，以及用哪个扩展点改：</p>
<div class="table-wrap"><table>
<thead><tr><th>宿主对象</th><th>能改什么</th><th>扩展点</th></tr></thead>
<tbody>
<tr><td>任意 Activity 的已有控件</td><td>文字、颜色、字号、背景、圆角、显隐、透明度、尺寸、内边距、旋转、缩放、阴影、着色、点击</td><td><code>contributes.ui[].set</code></td></tr>
<tr><td>任意控件旁边</td><td>插入新按钮 / 标签 / 卡片（单个或数组），指定插入位置与点击动作</td><td><code>contributes.ui[].add</code></td></tr>
<tr><td>图片 / 图标</td><td>换 ImageView 图片；按功能标题换首页图标；任意悬浮贴图（带位置、尺寸、对齐）</td><td><code>ui[].icon</code> / <code>icons</code> / <code>ui[].image</code></td></tr>
<tr><td>Compose 页面文案</td><td>精确匹配替换文案（页签名、首页标题、卡片标题）</td><td><code>contributes.ui</code> 的 <code>find.text</code> + <code>set.text</code></td></tr>
<tr><td>首页</td><td>区块顺序重排、隐藏区块、列数、图标尺寸、圆角、间距；末尾加「插件扩展」分组</td><td>主题令牌 + <code>slot:home.bottom</code></td></tr>
<tr><td>关于页</td><td>末尾加「插件扩展」区块；文案替换</td><td><code>slot:about.bottom</code> + <code>ui</code></td></tr>
<tr><td>设置页（个性化 / 界面与主题）</td><td>增加插件设置项（开关 / 选项 / 输入框 / 按钮）；增加入口按钮</td><td><code>contributes.settings</code> / <code>AFF.defineSetting</code> / <code>slot:settings.extra</code></td></tr>
<tr><td>任意页面底部</td><td>全局或按 Activity 名称挂插件条目条</td><td><code>slot:global.bottom</code> / <code>slot:&lt;Activity&gt;.bottom</code></td></tr>
<tr><td>主题</td><td>令牌（颜色、圆角、间距、字体、玻璃、背景图）＋ 自己画的背景与动画层</td><td>主题 JSON / JS 主题 / <code>backdrop</code></td></tr>
<tr><td>导出流程</td><td>启动前改写选项串；核心导出后改写 OBJ/MTL；覆盖贴图；完成后收事件</td><td><code>export_options</code> / <code>export_grid</code> / <code>export_texture</code> / <code>export_after</code></td></tr>
<tr><td>宿主 WebView 页面</td><td>注入 CSS / JS</td><td><code>contributes.inject</code></td></tr>
<tr><td>底部导航</td><td>增加页签（最多 4 个）</td><td><code>contributes.tabs</code></td></tr>
<tr><td>内核（云控 / 闸门 / 签名 / 解密）</td><td><b>不能改</b>，只能服从</td><td>—</td></tr>
</tbody>
</table></div>

<h2 id="gaps">仍然受限的部分</h2>
<p>诚实列出，避免把"现在能做"误当成"全部能做"：</p>
<ul>
  <li><b>内核五项</b>：云控、更新闸门、签名校验、解密核心、权限模型 —— 永不开放。</li>
  <li><b>Compose 页面没有 View 树可遍历</b>：这类页面靠「文案替换 + 主题令牌 + 插槽 + 自绘层 + 设置页项目」组合改；不能像 View 页面那样逐个控件改属性。</li>
  <li><b>宿主内置功能按服务名消费</b>：服务注册表已能跨插件调用、设置页按钮也能调；宿主某个具体功能主动按服务名调用还未接（下一步）。</li>
  <li><b>系统级对象</b>：桌面图标、系统设置、其它 App 不在范围内。</li>
</ul>
""",
}

PAGES["plugin/host-script.html"] = {
    "title": '宿主 JS 运行时（AFF）',
    "desc": 'manifest.script 指定的脚本在宿主进程隐藏 WebView 里执行：AFF 全量 18 个方法（事件、服务、设置项、沙箱文件、主题），同步导出切入，事件列表与限制。',
    "plain": '插件不只能有自己的网页：写一个 script，宿主会替你跑，用来订阅事件、注册服务、读写设置、切入导出、计算主题。',
    "toc": [("what", "它是什么"), ("manifest", "怎么声明"), ("api", "AFF 全量 API"), ("events", "事件列表"), ("export", "导出过程切入"), ("services", "服务注册与调用"), ("settings", "设置项"), ("theme", "JS 主题"), ("limits", "限制与云控")],
    "html": """
<h1>宿主 JS 运行时（AFF）</h1>
<p class="lead">插件不只能有自己的网页：清单写 <code>script</code>，宿主会在进程内用隐藏 WebView 替你跑脚本。事件、服务、设置项、导出切入、沙箱文件，全都通过全局对象 <code>AFF</code> 完成。</p>

<h2 id="what">它是什么</h2>
<ul>
  <li>每个插件一个独立隐藏 WebView，不显示界面、不占焦点。</li>
  <li>全局对象 <code>AFF</code>，底层通过 <code>AFFHost</code> 桥接宿主能力。</li>
  <li>脚本在首次需要时懒加载（应用启动的 <code>app_start</code> 广播也会触发），加载后执行一次；之后靠事件唤醒。</li>
  <li>事件处理函数的参数统一是 <b>JSON 字符串</b>（不是对象），用 <code>JSON.parse(args)</code> 取字段。</li>
  <li><b>云控</b>：插件被停用 / 下架 / 总开关关闭时，运行时立即销毁，后续任何调用直接返回失败；已注册的服务、设置项定义、插槽条目一并清除。</li>
</ul>

<h2 id="manifest">怎么声明</h2>
<pre><code>{
  "id": "com.example.bluefish",
  "name": "蓝色大肥鱼",
  "version": "1.0.0",
  "entry": "assets/index.html",
  "script": "main.js",
  "contributes": { "theme": { "file": "themes/bluefish.json" } }
}</code></pre>
<p><code>script</code> 相对插件根目录，最大 512 KB；<code>entry</code> 仍然必填（插件页入口）。脚本报错只写日志，不会打断宿主。</p>

<h2 id="api">AFF 全量 API</h2>
<p>共 18 个方法，按能力分五组。</p>
<h3>事件</h3>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>返回</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>AFF.on(event, fn)</code></td><td>—</td><td>订阅宿主事件；同一事件可注册多个处理器，按注册顺序执行。异步事件 <code>fn(args)</code> 返回值忽略；<b>同步事件</b>（<code>export_options</code> / <code>export_grid</code> / <code>export_texture</code>）的返回值会被宿主收集，必须返回对象或 <code>null</code>。</td></tr>
<tr><td><code>AFF.off(event)</code></td><td>—</td><td>取消该事件的全部处理器</td></tr>
</tbody>
</table></div>

<h3>基础</h3>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>返回</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>AFF.log(msg)</code></td><td>—</td><td>写 logcat，tag <code>MwPlugin:&lt;id&gt;</code></td></tr>
<tr><td><code>AFF.toast(msg)</code></td><td>—</td><td>宿主风格轻提示（主线程弹出）</td></tr>
<tr><td><code>AFF.info()</code></td><td><code>{ok,id,name,version}</code></td><td>插件自身信息（对象）</td></tr>
<tr><td><code>AFF.theme()</code></td><td><code>{dark:boolean}</code></td><td>当前是否深色模式（对象）</td></tr>
</tbody>
</table></div>

<h3>插槽与服务</h3>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>返回</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>AFF.provide(point, id, title, desc)</code></td><td>—</td><td>往扩展点插槽登记一条（如 <code>slot:about.bottom</code>、<code>slot:settings.extra</code>、<code>slot:global.bottom</code>），宿主页面按启用状态渲染</td></tr>
<tr><td><code>AFF.registerService(name, fn)</code></td><td>—</td><td>注册具名服务；<code>fn(args)</code> 返回字符串（或可 JSON 化的值）。服务名建议带命名空间，如 <code>bluefish.greet</code></td></tr>
<tr><td><code>AFF.callService(name, args)</code></td><td>JSON 字符串</td><td>调用其它插件注册的服务；返回 <code>{"ok":true,"value":...}</code> 或 <code>{"ok":false,"code":"..."}</code></td></tr>
</tbody>
</table></div>

<h3>设置项</h3>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>返回</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>AFF.defineSetting(def)</code></td><td>—</td><td>动态登记一个（或数组）设置项，出现在「个性化（界面与主题）」设置页；字段见下方<a href="#settings">设置项</a></td></tr>
<tr><td><code>AFF.getSetting(key, def)</code></td><td>string</td><td>读取设置项当前值；没存过返回 <code>def</code>。开关项返回 <code>"true"</code> / <code>"false"</code></td></tr>
<tr><td><code>AFF.setSetting(key, value)</code></td><td>—</td><td>写入设置项（立刻持久化到 SharedPreferences）</td></tr>
</tbody>
</table></div>

<h3>沙箱文件（导出切入用）</h3>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>返回</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>AFF.readFile(path)</code></td><td>string / null</td><td>读文本文件（≤ 16 MB）；不在沙箱内或读失败返回 <code>null</code></td></tr>
<tr><td><code>AFF.writeFile(path, text)</code></td><td>boolean</td><td>写文本文件（UTF-8，覆盖）；父目录不存在会自动建</td></tr>
<tr><td><code>AFF.writeBase64(path, b64)</code></td><td>boolean</td><td>写二进制文件，<code>b64</code> 可带 <code>data:image/png;base64,</code> 前缀；用于覆盖贴图</td></tr>
<tr><td><code>AFF.listFiles(dir)</code></td><td>string[]</td><td>列目录下的文件名（数组）</td></tr>
<tr><td><code>AFF.exists(path)</code></td><td>boolean</td><td>路径是否存在</td></tr>
</tbody>
</table></div>
<p><b>沙箱范围</b>只有两处：插件自己的目录（<code>files/plugins/&lt;dir&gt;/</code>）与<b>本次导出目录</b>。其它路径一律拒绝（<code>null</code> / <code>false</code>），越界路径（<code>..</code>、符号链接跳出去）会被 canonical path 校验挡住。导出结束沙箱自动失效。</p>

<h2 id="events">事件列表</h2>
<div class="table-wrap"><table>
<thead><tr><th>事件</th><th>类型</th><th>触发时机</th><th>args / payload</th></tr></thead>
<tbody>
<tr><td><code>app_start</code></td><td>异步</td><td>应用启动后</td><td><code>""</code></td></tr>
<tr><td><code>export_before</code></td><td>异步</td><td>点「开始导出」时（校验之前）</td><td><code>{"dir":"/path/to/world"}</code></td></tr>
<tr><td><code>export_options</code></td><td><b>同步</b></td><td>内核启动前；可返回 <code>{"opts":"新选项串"}</code> 覆盖选项</td><td><code>{"opts":"...","dir":"...","min":[x,y,z],"max":[x,y,z]}</code></td></tr>
<tr><td><code>export_grid</code></td><td><b>同步</b></td><td>核心导出与模组合并之后、打包之前；可改写 OBJ / MTL</td><td><code>{"dir":"...","obj":"...","mtl":"...","tex":"...","ok":true,"min":[...],"max":[...]}</code></td></tr>
<tr><td><code>export_texture</code></td><td><b>同步</b></td><td>与 <code>export_grid</code> 同一时机，专门覆盖贴图</td><td>同上</td></tr>
<tr><td><code>export_after</code></td><td>异步</td><td>导出完成、ZIP 发布之后</td><td><code>{"ok":true,"report":"...","zip":"..."}</code></td></tr>
</tbody>
</table></div>
<pre><code>AFF.on('app_start', function () {
  AFF.log('bluefish loaded, dark=' + AFF.theme().dark);
});

AFF.on('export_after', function (payload) {
  var o = JSON.parse(payload);
  AFF.log('export done ok=' + o.ok + ' zip=' + o.zip);
});</code></pre>

<h2 id="export">导出过程切入（同步事件）</h2>
<p>异步事件只能"知道"，同步事件能"改"。宿主在三个位置等插件跑完再继续导出，单个插件单次处理超时 5 秒。</p>
<ol>
  <li><code>export_options</code>：返回 <code>{ opts: "…" }</code> 覆盖传给内核的选项串（例如追加 <code>;terrain=…</code>、关掉某个效果）。</li>
  <li><code>export_grid</code>：读写导出目录里的 <code>*.obj</code> / <code>*.mtl</code>（重排、变换、删面、追加几何、改材质引用…）。</li>
  <li><code>export_texture</code>：用 <code>AFF.writeBase64</code> 覆盖 <code>tex/</code> 下的 PNG（改贴图、换调色、加水印…）。</li>
</ol>
<pre><code>// ① 改写选项
AFF.on('export_options', function (ev) {
  var o = JSON.parse(ev);
  if (o.opts.indexOf('decimate=1') &gt;= 0) return { opts: o.opts.replace('decimate=1', 'decimate=0') };
  return null;
});

// ② 改网格：给 OBJ 顶部加署名头
AFF.on('export_grid', function (ev) {
  var o = JSON.parse(ev);
  if (!o.ok || !o.obj) return { changed: false };
  var s = AFF.readFile(o.obj);
  if (s === null) return { changed: false };
  AFF.writeFile(o.obj, '# patched by my plugin\n' + s);
  return { changed: true, report: '已改写 OBJ（' + s.length + ' 字符）' };
});

// ③ 改贴图：覆盖第一张 PNG
AFF.on('export_texture', function (ev) {
  var o = JSON.parse(ev);
  var files = AFF.listFiles(o.tex || '');
  for (var i = 0; i &lt; files.length; i++) {
    if (/[.]png$/i.test(files[i])) {
      AFF.writeBase64(o.tex + '/' + files[i], MY_BASE64_PNG);
      return { changed: true, report: '已替换贴图 ' + files[i] };
    }
  }
  return null;
});</code></pre>
<p>处理函数返回值约定：</p>
<div class="table-wrap"><table>
<thead><tr><th>返回字段</th><th>类型</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>changed</code></td><td>boolean</td><td>true 时报告里会多一行 <code>[插件 &lt;id&gt;] 已处理导出产物</code></td></tr>
<tr><td><code>report</code></td><td>string</td><td>自定义报告行，出现在导出结果文本里</td></tr>
<tr><td><code>opts</code></td><td>string</td><td>仅 <code>export_options</code>：覆盖传给内核的选项串</td></tr>
</tbody>
</table></div>
<p>返回 <code>null</code> / 不返回 表示不改。插件抛错只写日志，不影响导出继续。</p>

<h2 id="services">服务注册与调用</h2>
<pre><code>// 插件 A：提供
AFF.registerService('bluefish.greet', function (name) {
  return 'hello ' + (name || 'world');
});

// 插件 B：消费
var r = JSON.parse(AFF.callService('bluefish.greet', 'aff'));
// {"ok":true,"value":"hello aff"}</code></pre>
<p>同一服务名后注册的覆盖先注册的；提供者被停用 / 卸载 / 云控下架后，服务自动失效并返回 <code>DISABLED</code>。宿主在设置页渲染的 <code>button</code> 类型设置项也会按 <code>service</code> 字段调用这里注册的服务。</p>

<h2 id="settings">设置项</h2>
<p>两种声明方式等价：清单 <code>contributes.settings</code>（静态数组）或脚本里 <code>AFF.defineSetting({...})</code>（动态）。登记后出现在两个地方：<b>插件中心里点该插件卡片（或「设置」按钮）进入的「插件设置」页</b>（该插件自己的全部设置项），以及「个性化（界面与主题）」设置页的「插件设置」分组（全部已启用插件汇总）。插件设置页支持 <code>switch / choice / text / number / textarea / slider / button / info</code> 八种控件，改动立刻写入 <code>aff_plugin_settings</code>，并带「恢复默认设置」按钮；停用的插件也能进入查看与预改，启用后生效。带 <code>script</code> 的插件进设置页时会在后台唤醒一次运行时，让 <code>AFF.defineSetting</code> 动态登记的项出现。</p>
<pre><code>{
  "key": "bubbles",            // 必填，插件内唯一
  "title": "气泡动画",          // 显示标题
  "desc": "关闭后只保留静态光晕", // 可选说明
  "type": "switch",            // switch | choice | text | button | info
  "default": true,             // switch 用 true/false，其余用字符串
  "options": [                 // choice 专用；可写字符串数组或 {value,label}
    { "value": "low", "label": "稀疏" },
    { "value": "normal", "label": "适中" }
  ],
  "service": "bluefish.reset"  // button 专用：点击时调用的服务名
}</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>type</th><th>设置页控件</th><th>取值</th></tr></thead>
<tbody>
<tr><td><code>switch</code></td><td>开关</td><td><code>"true"</code> / <code>"false"</code>；脚本里 <code>AFF.getSetting('bubbles','true') === 'true'</code></td></tr>
<tr><td><code>choice</code></td><td>一排单选 chip</td><td>选中项的 <code>value</code>；没写 default 时默认第一个选项</td></tr>
<tr><td><code>text</code></td><td>单行输入框</td><td>输入文本</td></tr>
<tr><td><code>number</code></td><td>数字输入框</td><td>数字文本</td></tr>
<tr><td><code>textarea</code></td><td>多行输入框</td><td>输入文本</td></tr>
<tr><td><code>slider</code></td><td>滑杆（<code>min</code>/<code>max</code>，默认 0~100）</td><td>当前数值字符串</td></tr>
<tr><td><code>button</code></td><td>「执行」按钮（<code>label</code> 可自定义）</td><td>点击调用 <code>service</code> 指向的服务，返回结果以弹窗显示</td></tr>
<tr><td><code>info</code></td><td>只读说明行</td><td>—</td></tr>
</tbody>
</table></div>
<pre><code>AFF.defineSetting({ key: 'hud', title: '导出报告加署名', type: 'switch', default: true });

AFF.on('export_grid', function (ev) {
  if (AFF.getSetting('hud', 'true') !== 'true') return null;
  // …
});

AFF.registerService('bluefish.reset', function () {
  AFF.setSetting('bubbles', 'true');
  AFF.setSetting('density', 'normal');
  return '已恢复默认设置';
});</code></pre>
<p>插件停用 / 卸载 / 云控下架后，它的设置项立刻从设置页消失；已保存的值保留，重新启用后还在。</p>

<h2 id="theme">JS 主题</h2>
<p>主题文件里写 <code>"script": "theme.js"</code>，宿主会执行它并要求返回令牌对象（通过 <code>AFF.themeTokens()</code>）。返回值覆盖同文件里的预制字段：</p>
<pre><code>// theme.json
{ "accent": "#2F6BFF", "script": "theme.js" }

// theme.js
AFF.themeTokens = function () {
  var dark = AFF.theme().dark;
  return {
    accent: dark ? '#7AA2FF' : '#2F6BFF',
    background: dark ? '#0B1424' : '#F2F5FA',
    radius: 18
  };
};</code></pre>
<p>脚本报错时返回 <code>{__error:...}</code>，主题退回预制字段，不影响应用启动。令牌里还可以返回 <code>backdrop</code> 指向自绘背景文件，详见 <a href="theme.html#backdrop">主题自绘</a>。</p>

<h2 id="limits">限制与云控</h2>
<ul>
  <li>隐藏 WebView 只执行脚本，<b>不提供 DOM 界面</b>；要界面请写插件自己的 <code>entry</code> 页面。</li>
  <li>脚本单次执行超时 5 秒；<code>script</code> 上限 512 KB；<code>readFile</code> 单文件上限 16 MB。</li>
  <li>同步事件按插件顺序串行执行，别在里面做长任务（如大量网络请求），否则会拖慢导出。</li>
  <li>停用 / 云控下架 / 总开关关闭 → 运行时销毁，<code>AFF.*</code> 不再可用；服务、设置项定义、插槽条目一并清除。</li>
  <li>不能引用宿主 <code>com.mineways.*</code> 类；云控不可读取或修改。</li>
</ul>
""",
}

PAGES["plugin/reference.html"] = {
    "title": '全量参考：参数 · API · 事件',
    "desc": '一页查全：manifest 16 字段、contributes 字段、ui 规则、settings 项、backdrop 字段、插槽、事件、AFF 18 个 API、原生 v2 接口与错误码。',
    "plain": '写插件时要查的都在这一页：字段、插槽、事件、API、错误码。',
    "toc": [("manifest", "manifest 字段"), ("contributes", "contributes 字段"), ("ui", "ui 规则字段"), ("settings", "settings 项字段"), ("backdrop", "自绘背景字段"), ("slots", "插槽列表"), ("events", "事件列表"), ("aff", "宿主 JS 运行时 AFF"), ("native", "原生 v2 接口"), ("codes", "错误码")],
    "html": """
<h1>全量参考：参数 · API · 事件</h1>
<p class="lead">写插件时查这一页就够了。字段表给类型、必填、默认值；API 给签名、参数、返回与示例；每一项都对应宿主已实现的能力。</p>

<h2 id="manifest">manifest 字段</h2>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>类型</th><th>必填</th><th>默认</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>id</code></td><td>string</td><td>是</td><td>—</td><td>小写字母/数字/点，如 <code>com.aff.bluefish</code>；不能以 <code>plugin_</code> 开头</td></tr>
<tr><td><code>name</code></td><td>string</td><td>是</td><td>—</td><td>显示名</td></tr>
<tr><td><code>version</code></td><td>string</td><td>是</td><td>—</td><td>数字版本，如 <code>1.0.0</code>；同 id 不允许降级</td></tr>
<tr><td><code>apiVersion</code></td><td>int</td><td>否</td><td>1</td><td>高于宿主支持值拒装</td></tr>
<tr><td><code>minAppVersion</code></td><td>int</td><td>否</td><td>0</td><td>最低应用 versionCode（当前仅保存）</td></tr>
<tr><td><code>entry</code></td><td>string</td><td>是</td><td><code>assets/index.html</code></td><td>插件页入口，必须存在</td></tr>
<tr><td><code>script</code></td><td>string</td><td>否</td><td>—</td><td>宿主 JS 运行时入口脚本（≤ 512 KB），见 <a href="host-script.html">AFF</a></td></tr>
<tr><td><code>icon</code></td><td>string</td><td>否</td><td>—</td><td>图标路径；写了就必须存在</td></tr>
<tr><td><code>description</code></td><td>string</td><td>否</td><td>—</td><td>一句话说明</td></tr>
<tr><td><code>author</code></td><td>object</td><td>否</td><td>—</td><td><code>{name, homepage}</code></td></tr>
<tr><td><code>permissions</code></td><td>string[]</td><td>否</td><td>[]</td><td><code>storage.read / storage.write / share / clipboard / notify / network</code></td></tr>
<tr><td><code>native</code></td><td>object</td><td>否</td><td>—</td><td><code>{service, libs[], abi[]}</code>；见原生 v2</td></tr>
<tr><td><code>screenOrientation</code></td><td>string</td><td>否</td><td>auto</td><td><code>auto / portrait / landscape</code></td></tr>
<tr><td><code>hideSourceBar</code></td><td>bool</td><td>否</td><td>false</td><td>true 时插件页不显示来源条</td></tr>
<tr><td><code>depends</code></td><td>string[]</td><td>否</td><td>—</td><td>依赖声明（当前仅保存）</td></tr>
<tr><td><code>contributes</code></td><td>object</td><td>否</td><td>{}</td><td>贡献内容，见下表</td></tr>
</tbody>
</table></div>

<h2 id="contributes">contributes 字段</h2>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>类型</th><th>说明</th><th>详见</th></tr></thead>
<tbody>
<tr><td><code>tools</code></td><td>array</td><td>网页工具卡：<code>{key,title,desc}</code></td><td>—</td></tr>
<tr><td><code>sites</code></td><td>array</td><td>收录站点：<code>{title,desc,url,cat}</code></td><td>—</td></tr>
<tr><td><code>theme</code></td><td>object</td><td>主题包：<code>{file,name}</code>；主题文件可写 <code>"script":"theme.js"</code> 与 <code>"backdrop":"themes/bg.html"</code></td><td><a href="theme.html">主题包</a></td></tr>
<tr><td><code>settings</code></td><td>array</td><td><b>设置页插件项</b>：<code>[{key,title,desc,type,default,options,service}]</code>，见下</td><td><a href="host-script.html#settings">设置项</a></td></tr>
<tr><td><code>content</code></td><td>array</td><td>内容包：<code>[{key,title,file}]</code></td><td><a href="content.html">内容包</a></td></tr>
<tr><td><code>inject</code></td><td>array</td><td>页面注入：<code>[{pages[],css,js}]</code></td><td><a href="inject.html">页面注入</a></td></tr>
<tr><td><code>ui</code></td><td>array</td><td><b>原生界面改写</b>：<code>[{page,find,set,icon,image,add}]</code>，见下</td><td><a href="native-ui.html">原生界面改写</a></td></tr>
<tr><td><code>icons</code></td><td>object</td><td>按功能标题换首页图标：<code>{"标题":"images/x.png"}</code></td><td><a href="native-ui.html#icons">图标</a></td></tr>
<tr><td><code>tabs</code></td><td>array</td><td>底部导航页签：<code>[{title,page,icon}]</code>，最多 4 个</td><td><a href="native-ui.html#tabs">页签</a></td></tr>
<tr><td><code>slots</code></td><td>array</td><td><b>扩展点插槽条目</b>：<code>[{point,id,title,desc,action,url}]</code></td><td><a href="#slots">插槽列表</a></td></tr>
<tr><td><code>overrides</code></td><td>array</td><td>覆盖内置/插件条目标题与描述（云控优先）</td><td>—</td></tr>
</tbody>
</table></div>

<h2 id="ui">contributes.ui 规则字段</h2>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>类型</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>page</code></td><td>string</td><td><code>"*"</code> 全部页面；Activity 简单类名（<code>MainActivity</code> / <code>ExportActivity</code>）；或别名 <code>main / export / local-player / music / plaza / fourd / opencut / brand-scrub</code></td></tr>
<tr><td><code>find</code></td><td>object</td><td>定位命中控件，四选一：<code>tag</code>（前缀匹配 <code>slot:xxx</code>）、<code>text</code>（TextView 文字包含）、<code>id</code>（资源名）、<code>cls</code>（类名包含）</td></tr>
<tr><td><code>set</code></td><td>object</td><td>改已有属性：<code>text / textColor / textSize / bgColor / corner / visible / enabled / alpha / tint / width / height / padding / rotation / scale / elevation / click</code></td></tr>
<tr><td><code>icon</code></td><td>string</td><td>把命中的 ImageView 换成插件目录里的图片</td></tr>
<tr><td><code>image</code></td><td>object</td><td>悬浮贴图：<code>{src,x,y,w,h,gravity}</code>；<code>gravity</code> 如 <code>top|start</code> / <code>center</code> / <code>bottom|end</code></td></tr>
<tr><td><code>add</code></td><td>object / array</td><td><b>在命中控件旁插入新控件</b>：<code>{text,textSize,textColor,bgColor,corner,padding,bold,where,click}</code>；<code>where</code> = <code>append</code>（容器末尾）/ <code>prepend</code>（容器开头）/ <code>before</code> / <code>after</code>（默认：容器 append，普通控件 after）</td></tr>
</tbody>
</table></div>
<p><code>click</code> 三种取值：<code>url:https://…</code>（打开网址）、<code>service:&lt;服务名&gt;</code>（调用插件服务）、<code>close</code>（关闭当前页面）。同一规则每次页面 resume 都会套用，插入的控件按规则哈希去重，不会重复叠加。</p>

<h2 id="pages">页面接管（contributes.pages）</h2>
<p>插件可以把某个内置界面<b>整页替换</b>成自己的网页：</p>
<pre><code>"contributes": {
  "pages": [
    { "target": "ExportActivity", "entry": "pages/override.html", "mode": "override", "priority": 10 }
  ]
}</code></pre>
<p><code>target</code> 写内置 Activity 的简单类名（也认全类名与 <code>export / music / localplayer …</code> 这类别名）；<code>entry</code> 是插件包内 HTML；<code>mode</code> 为 <code>override</code>（整页接管，默认）或 <code>enhance</code>（只登记不接管）；多个插件声明同一目标时取 <code>priority</code> 最大者。<b>回退</b>：插件停用 / 卸载 / 云控下架 / 入口缺失时立刻回落原生页。判定类与插件自身管理页（更新闸门、云控闸门、协议、登录、插件中心/宿主/设置）不在可接管范围内。</p>

<h2 id="slots">声明式组件（contributes.slots / AFF.provideComponent）</h2>
<p>Compose 页面没有 View 树可遍历，插件通过<b>插槽 + 声明式组件 JSON</b> 往里加内容，宿主用原生 Compose 渲染（跟随主题与深浅色）。已预埋的点：<code>slot:home.header</code>、<code>slot:home.afterQuick</code>、<code>slot:home.footer</code>、<code>slot:about.top</code>、<code>slot:about.footer</code>、<code>slot:report.top</code>、<code>slot:settings.top</code>。清单里写：</p>
<pre><code>"slots": [{
  "point": "slot:home.header", "id": "banner", "title": "横幅", "action": "component",
  "icon": "icons/star.svg",
  "component": { "type": "card", "title": "标题", "desc": "说明",
    "children": [ { "type": "progress", "value": 0.68, "label": "进度" },
      { "type": "button", "label": "打开", "primary": true, "action": "url:https://…" } ] }
}]</code></pre>
<p>组件类型：<code>card</code>（默认）、<code>text</code>、<code>button</code>、<code>row</code>、<code>image</code>、<code>progress</code>、<code>switch</code>、<code>spacer</code>；<code>action</code> 支持 <code>url:…</code> / <code>service:…</code> / <code>open:&lt;插件id&gt;[/&lt;页面&gt;]</code>。脚本里可用 <code>AFF.provideComponent(point, id, title, desc, comp)</code> 动态登记。</p>

<h2 id="hooks">管理流程钩子（安装 / 卸载 / 崩溃 / 权限）</h2>
<div class="table-wrap"><table>
<thead><tr><th>事件</th><th>时机</th><th>可返回</th></tr></thead>
<tbody>
<tr><td><code>install_before</code></td><td>安装前</td><td><code>{allow:false,message}</code> 拒绝安装；<code>{force:true}</code> 按强制覆盖处理</td></tr>
<tr><td><code>install_after</code></td><td>安装完成</td><td>—</td></tr>
<tr><td><code>uninstall_before</code></td><td>卸载前</td><td><code>{allow:false,message}</code> 阻止卸载</td></tr>
<tr><td><code>uninstall_after</code></td><td>卸载完成</td><td>—</td></tr>
<tr><td><code>crash</code></td><td>未捕获异常（异步）</td><td>—（参数含 thread/type/message/stack 摘要）</td></tr>
<tr><td><code>permission_before</code></td><td>申请系统权限前</td><td><code>{decision:"allow"|"deny"|"explain", message}</code>；deny 直接拦下不弹系统框，explain 先弹说明再申请</td></tr>
<tr><td><code>permission_result</code></td><td>权限结果回调</td><td>—</td></tr>
</tbody>
</table></div>
<p>插件只能「否决 / 解释 / 记录」，不能伪造系统授权结果；所有钩子受插件启用状态与云控总开关约束，插件停用后立即失效。</p>

<h2 id="pages">页面接管（contributes.pages）</h2>
<p>插件可以把某个内置界面<b>整页替换</b>成自己的网页：</p>
<pre><code>"contributes": {
  "pages": [
    { "target": "ExportActivity", "entry": "pages/override.html", "mode": "override", "priority": 10 }
  ]
}</code></pre>
<p><code>target</code> 写内置 Activity 的简单类名（也认全类名与 <code>export / music / localplayer …</code> 这类别名）；<code>entry</code> 是插件包内 HTML；<code>mode</code> 为 <code>override</code>（整页接管，默认）或 <code>enhance</code>（只登记不接管）；多个插件声明同一目标时取 <code>priority</code> 最大者。<b>回退</b>：插件停用 / 卸载 / 云控下架 / 入口缺失时立刻回落原生页。判定类与插件自身管理页（更新闸门、云控闸门、协议、登录、插件中心/宿主/设置）不在可接管范围内。</p>

<h2 id="slots">声明式组件（contributes.slots / AFF.provideComponent）</h2>
<p>Compose 页面没有 View 树可遍历，插件通过<b>插槽 + 声明式组件 JSON</b> 往里加内容，宿主用原生 Compose 渲染（跟随主题与深浅色）。已预埋的点：<code>slot:home.header</code>、<code>slot:home.afterQuick</code>、<code>slot:home.footer</code>、<code>slot:about.top</code>、<code>slot:about.footer</code>、<code>slot:report.top</code>、<code>slot:settings.top</code>。清单里写：</p>
<pre><code>"slots": [{
  "point": "slot:home.header", "id": "banner", "title": "横幅", "action": "component",
  "icon": "icons/star.svg",
  "component": { "type": "card", "title": "标题", "desc": "说明",
    "children": [ { "type": "progress", "value": 0.68, "label": "进度" },
      { "type": "button", "label": "打开", "primary": true, "action": "url:https://…" } ] }
}]</code></pre>
<p>组件类型：<code>card</code>（默认）、<code>text</code>、<code>button</code>、<code>row</code>、<code>image</code>、<code>progress</code>、<code>switch</code>、<code>spacer</code>；<code>action</code> 支持 <code>url:…</code> / <code>service:…</code> / <code>open:&lt;插件id&gt;[/&lt;页面&gt;]</code>。脚本里可用 <code>AFF.provideComponent(point, id, title, desc, comp)</code> 动态登记。</p>

<h2 id="hooks">管理流程钩子（安装 / 卸载 / 崩溃 / 权限）</h2>
<div class="table-wrap"><table>
<thead><tr><th>事件</th><th>时机</th><th>可返回</th></tr></thead>
<tbody>
<tr><td><code>install_before</code></td><td>安装前</td><td><code>{allow:false,message}</code> 拒绝安装；<code>{force:true}</code> 按强制覆盖处理</td></tr>
<tr><td><code>install_after</code></td><td>安装完成</td><td>—</td></tr>
<tr><td><code>uninstall_before</code></td><td>卸载前</td><td><code>{allow:false,message}</code> 阻止卸载</td></tr>
<tr><td><code>uninstall_after</code></td><td>卸载完成</td><td>—</td></tr>
<tr><td><code>crash</code></td><td>未捕获异常（异步）</td><td>—（参数含 thread/type/message/stack 摘要）</td></tr>
<tr><td><code>permission_before</code></td><td>申请系统权限前</td><td><code>{decision:"allow"|"deny"|"explain", message}</code>；deny 直接拦下不弹系统框，explain 先弹说明再申请</td></tr>
<tr><td><code>permission_result</code></td><td>权限结果回调</td><td>—</td></tr>
</tbody>
</table></div>
<p>插件只能「否决 / 解释 / 记录」，不能伪造系统授权结果；所有钩子受插件启用状态与云控总开关约束，插件停用后立即失效。</p>

<h2 id="icons">图标定义（SVG / 图片 / 外部 URL）</h2>
<p>插件可以用 <b>SVG 矢量</b>、<b>包内图片</b>（png/webp/jpg）或<b>外部图片 URL</b> 定义图标，不再局限于宿主内置的 drawable 名。三种入口：</p>
<div class="table-wrap"><table>
<thead><tr><th>位置</th><th>清单字段</th><th>示例</th></tr></thead>
<tbody>
<tr><td>底部导航栏（内置页签）</td><td><code>contributes.navIcons</code></td><td><code>{ "全部": "icons/all.svg", "免费": "https://…/free.png" }</code></td></tr>
<tr><td>底部导航栏（插件页签）</td><td><code>contributes.tabs[].icon</code></td><td><code>{ "title": "我的面板", "page": "panel.html", "icon": "icons/panel.svg" }</code></td></tr>
<tr><td>首页功能格 / 列表图标</td><td><code>contributes.icons</code></td><td><code>{ "示例工具": "icons/star.svg" }</code></td></tr>
<tr><td>主题包</td><td>主题 JSON 的 <code>icons</code> 对象</td><td><code>"icons": { "全部": "icons/all.svg" }</code></td></tr>
</tbody>
</table></div>
<p><b>图标写法</b>（一个字符串，自动判类型）：内置 drawable 名（<code>ic_nav_all</code>，兼容旧写法）、包内相对路径（<code>icons/x.svg</code> / <code>icons/x.png</code>）、外部 <code>https://…</code>（下载后缓存到 <code>files/plugin_icons/</code>，断网可用上次的）、内联 <code>&lt;svg&gt;…&lt;/svg&gt;</code>、<code>data:image/svg+xml;base64,…</code>。</p>
<p><b>SVG 支持范围</b>（宿主内置渲染器，零第三方依赖）：<code>viewBox</code> / <code>width</code> / <code>height</code>；<code>path</code>（完整 d 语法）；<code>circle / ellipse / rect / line / polyline / polygon</code>；<code>fill</code> / <code>stroke</code> / <code>stroke-width</code> / <code>stroke-linecap</code> / <code>stroke-linejoin</code> / <code>fill-rule</code>；<code>transform</code>（translate / rotate / scale）。渐变、滤镜、文本、use、clipPath 不支持（图标场景用不到，遇到跳过不崩）。</p>
<p>图标统一按当前强调色着色（单色 tint），与内置 vector 图标观感一致；加载失败或未配置时自动退回内置图标，不影响原界面。切换主题或启停插件会清图标缓存并刷新导航栏。</p>
<h2 id="icons">图标定义（SVG / 图片 / 外部 URL）</h2>
<p>插件可以用 <b>SVG 矢量</b>、<b>包内图片</b>（png/webp/jpg）或<b>外部图片 URL</b> 定义图标，不再局限于宿主内置的 drawable 名。三种入口：</p>
<div class="table-wrap"><table>
<thead><tr><th>位置</th><th>清单字段</th><th>示例</th></tr></thead>
<tbody>
<tr><td>底部导航栏（内置页签）</td><td><code>contributes.navIcons</code></td><td><code>{ "全部": "icons/all.svg", "免费": "https://…/free.png" }</code></td></tr>
<tr><td>底部导航栏（插件页签）</td><td><code>contributes.tabs[].icon</code></td><td><code>{ "title": "我的面板", "page": "panel.html", "icon": "icons/panel.svg" }</code></td></tr>
<tr><td>首页功能格 / 列表图标</td><td><code>contributes.icons</code></td><td><code>{ "示例工具": "icons/star.svg" }</code></td></tr>
<tr><td>主题包</td><td>主题 JSON 的 <code>icons</code> 对象</td><td><code>"icons": { "全部": "icons/all.svg" }</code></td></tr>
</tbody>
</table></div>
<p><b>图标写法</b>（一个字符串，自动判类型）：内置 drawable 名（<code>ic_nav_all</code>，兼容旧写法）、包内相对路径（<code>icons/x.svg</code> / <code>icons/x.png</code>）、外部 <code>https://…</code>（下载后缓存到 <code>files/plugin_icons/</code>，断网可用上次的）、内联 <code>&lt;svg&gt;…&lt;/svg&gt;</code>、<code>data:image/svg+xml;base64,…</code>。</p>
<p><b>SVG 支持范围</b>（宿主内置渲染器，零第三方依赖）：<code>viewBox</code> / <code>width</code> / <code>height</code>；<code>path</code>（完整 d 语法）；<code>circle / ellipse / rect / line / polyline / polygon</code>；<code>fill</code> / <code>stroke</code> / <code>stroke-width</code> / <code>stroke-linecap</code> / <code>stroke-linejoin</code> / <code>fill-rule</code>；<code>transform</code>（translate / rotate / scale）。渐变、滤镜、文本、use、clipPath 不支持（图标场景用不到，遇到跳过不崩）。</p>
<p>图标统一按当前强调色着色（单色 tint），与内置 vector 图标观感一致；加载失败或未配置时自动退回内置图标，不影响原界面。切换主题或启停插件会清图标缓存并刷新导航栏。</p>
<h2 id="settings">contributes.settings 项字段</h2>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>类型</th><th>必填</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>key</code></td><td>string</td><td>是</td><td>插件内唯一，值存在 <code>aff_plugin_settings</code> 的 <code>&lt;pluginId&gt;.&lt;key&gt;</code></td></tr>
<tr><td><code>title</code></td><td>string</td><td>否</td><td>设置页显示标题，默认用 key</td></tr>
<tr><td><code>desc</code></td><td>string</td><td>否</td><td>标题下的一行说明</td></tr>
<tr><td><code>type</code></td><td>string</td><td>否</td><td><code>switch</code>（默认）/ <code>choice</code> / <code>text</code> / <code>button</code> / <code>info</code></td></tr>
<tr><td><code>default</code></td><td>bool / string</td><td>否</td><td>默认值；switch 默认 <code>false</code></td></tr>
<tr><td><code>options</code></td><td>array</td><td>否</td><td>choice 专用：<code>["a","b"]</code> 或 <code>[{"value":"a","label":"甲"}]</code></td></tr>
<tr><td><code>service</code></td><td>string</td><td>否</td><td>button 专用：点击时调用的服务名</td></tr>
</tbody>
</table></div>
<p>同样可以用 <code>AFF.defineSetting(def)</code> 在脚本里动态登记（支持单个对象或数组）。</p>

<h2 id="backdrop">主题自绘背景字段</h2>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>类型</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>backdrop</code></td><td>string</td><td>相对插件根目录的 <code>.html</code> 或 <code>.js</code>；HTML 自己写完整页面，JS 由宿主套一层空白页（<code>html,body</code> 透明、<code>overflow:hidden</code>）后执行</td></tr>
<tr><td><code>backdropOpacity</code></td><td>0–1</td><td>整层不透明度，默认 1</td></tr>
<tr><td><code>script</code></td><td>string</td><td>JS 主题：<code>AFF.themeTokens()</code> 返回值里也可以带 <code>backdrop</code> / <code>backdropOpacity</code></td></tr>
</tbody>
</table></div>
<p>绘制层上下文里的 <code>AFF</code>：<code>dark</code>（bool）、<code>tokens</code>（{accent,background,surface,textPrimary,textSecondary,radius,gap,name,pluginId}）、<code>setting(key, def)</code>、<code>log(msg)</code>、<code>toast(msg)</code>、<code>onResize(fn)</code>。详见 <a href="theme.html#backdrop">主题自绘</a>。</p>

<h2 id="slots">插槽列表</h2>
<div class="table-wrap"><table>
<thead><tr><th>插槽</th><th>位置</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>slot:home.bottom</code></td><td>首页</td><td>最后一个分组「插件扩展」</td></tr>
<tr><td><code>slot:about.bottom</code></td><td>关于页</td><td>底部「插件扩展」区块</td></tr>
<tr><td><code>slot:settings.extra</code></td><td>设置页（个性化 / 界面与主题）</td><td>「插件设置」分组里的入口按钮行（点开打开 url 或调服务）</td></tr>
<tr><td><code>slot:global.bottom</code></td><td><b>所有 Activity</b></td><td>任意页面底部的插件条目条（自动挂载，不用页面改代码）</td></tr>
<tr><td><code>slot:&lt;Activity简单类名&gt;.bottom</code></td><td>指定页面</td><td>如 <code>slot:ExportActivity.bottom</code>，只在该页面底部出现</td></tr>
</tbody>
</table></div>
<p>登记方式：清单 <code>contributes.slots</code>，或 JS <code>AFF.provide(point, id, title, desc)</code>，或原生 <code>onProvideSlots()</code> 返回 JSON 数组。条目字段：<code>{point,id,title,desc,action,url}</code>；<code>action</code> 可写 <code>open:page</code> / <code>url:&lt;地址&gt;</code> / <code>service:&lt;服务名&gt;</code>。</p>

<h2 id="events">事件列表</h2>
<div class="table-wrap"><table>
<thead><tr><th>事件</th><th>类型</th><th>触发时机</th><th>payload</th></tr></thead>
<tbody>
<tr><td><code>app_start</code></td><td>异步</td><td>应用启动后</td><td><code>""</code></td></tr>
<tr><td><code>export_before</code></td><td>异步</td><td>点「开始导出」时</td><td><code>{"dir":"/path/to/world"}</code></td></tr>
<tr><td><code>export_options</code></td><td>同步</td><td>内核启动前，可返回 <code>{opts}</code> 覆盖选项</td><td><code>{"opts":"...","dir":"...","min":[x,y,z],"max":[x,y,z]}</code></td></tr>
<tr><td><code>export_grid</code></td><td>同步</td><td>核心导出后、打包前，可改写 OBJ/MTL</td><td><code>{"dir","obj","mtl","tex","ok","min","max"}</code></td></tr>
<tr><td><code>export_texture</code></td><td>同步</td><td>与 export_grid 同时机，可覆盖贴图</td><td>同上</td></tr>
<tr><td><code>export_after</code></td><td>异步</td><td>导出完成、ZIP 发布后</td><td><code>{"ok":bool,"report":"...","zip":"..."}</code></td></tr>
</tbody>
</table></div>
<p>同步事件按插件顺序串行执行（单插件单次 5 秒超时），返回值会被宿主收集：<code>{changed, report}</code> 写进导出报告，<code>{opts}</code> 覆盖选项串。</p>

<h2 id="aff">宿主 JS 运行时 AFF</h2>
<div class="table-wrap"><table>
<thead><tr><th>API</th><th>参数</th><th>返回</th><th>示例</th></tr></thead>
<tbody>
<tr><td><code>AFF.on(ev, fn)</code></td><td><code>ev:string, fn:(payload)=&gt;void|object</code></td><td>—</td><td><code>AFF.on('export_after', fn)</code></td></tr>
<tr><td><code>AFF.off(ev)</code></td><td><code>ev:string</code></td><td>—</td><td><code>AFF.off('app_start')</code></td></tr>
<tr><td><code>AFF.log(msg)</code></td><td>string</td><td>—</td><td><code>AFF.log('hi')</code></td></tr>
<tr><td><code>AFF.toast(msg)</code></td><td>string</td><td>—</td><td><code>AFF.toast('已保存')</code></td></tr>
<tr><td><code>AFF.info()</code></td><td>—</td><td><code>{ok,id,name,version}</code></td><td><code>AFF.info().version</code></td></tr>
<tr><td><code>AFF.theme()</code></td><td>—</td><td><code>{dark:boolean}</code></td><td><code>var dark = AFF.theme().dark</code></td></tr>
<tr><td><code>AFF.provide(point,id,title,desc)</code></td><td>四个 string</td><td>—</td><td><code>AFF.provide('slot:about.bottom','x','标题','说明')</code></td></tr>
<tr><td><code>AFF.registerService(name, fn)</code></td><td><code>name:string, fn:(args)=&gt;string</code></td><td>—</td><td><code>AFF.registerService('p.greet', fn)</code></td></tr>
<tr><td><code>AFF.callService(name, args)</code></td><td>两个 string</td><td>JSON 字符串</td><td><code>JSON.parse(AFF.callService('p.greet','a'))</code></td></tr>
<tr><td><code>AFF.defineSetting(def)</code></td><td>对象或对象数组</td><td>—</td><td><code>AFF.defineSetting({key:'hud',type:'switch'})</code></td></tr>
<tr><td><code>AFF.getSetting(key, def)</code></td><td>两个 string</td><td>string</td><td><code>AFF.getSetting('hud','true')</code></td></tr>
<tr><td><code>AFF.setSetting(key, val)</code></td><td>两个 string</td><td>—</td><td><code>AFF.setSetting('density','high')</code></td></tr>
<tr><td><code>AFF.readFile(path)</code></td><td>string</td><td>string / null</td><td><code>var s = AFF.readFile(ev.obj)</code></td></tr>
<tr><td><code>AFF.writeFile(path, text)</code></td><td>两个 string</td><td>boolean</td><td><code>AFF.writeFile(ev.obj, s)</code></td></tr>
<tr><td><code>AFF.writeBase64(path, b64)</code></td><td>两个 string</td><td>boolean</td><td><code>AFF.writeBase64(png, dataUrl)</code></td></tr>
<tr><td><code>AFF.listFiles(dir)</code></td><td>string</td><td>string[]</td><td><code>AFF.listFiles(ev.tex)</code></td></tr>
<tr><td><code>AFF.exists(path)</code></td><td>string</td><td>boolean</td><td><code>AFF.exists(ev.obj)</code></td></tr>
</tbody>
</table></div>
<p>服务返回统一：<code>{"ok":true,"value":...}</code> 或 <code>{"ok":false,"code":"NO_SERVICE|DISABLED|NO_RUNTIME|ERROR"}</code>。文件方法只允许插件目录与本次导出目录。</p>

<h2 id="native">原生 v2 接口</h2>
<p>入口类（<code>manifest.native.service</code>）可以按需实现以下静态方法，宿主反射调用；都没有时退回 v1 的 <code>invoke</code>：</p>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>签名</th><th>调用时机</th></tr></thead>
<tbody>
<tr><td><code>onLoad</code></td><td><code>public static void onLoad()</code></td><td>类首次加载</td></tr>
<tr><td><code>onEvent</code></td><td><code>public static String onEvent(String event, String args)</code></td><td>宿主事件（<code>event:*</code>）优先走它</td></tr>
<tr><td><code>onProvideSlots</code></td><td><code>public static String onProvideSlots()</code></td><td>首次加载，返回 JSON 数组 <code>[{point,id,title,desc,url}]</code></td></tr>
<tr><td><code>onRegisterServices</code></td><td><code>public static String onRegisterServices()</code></td><td>首次加载，返回 JSON 字符串数组（服务名）</td></tr>
<tr><td><code>invoke</code></td><td><code>public static String invoke(String method, String args)</code></td><td>兜底入口；<code>service:&lt;name&gt;</code> 调服务</td></tr>
</tbody>
</table></div>

<h2 id="codes">错误码</h2>
<div class="table-wrap"><table>
<thead><tr><th>code</th><th>含义</th><th>处理</th></tr></thead>
<tbody>
<tr><td><code>NO_SERVICE</code></td><td>服务名未注册</td><td>检查注册方是否启用、脚本顶层是否调用了 <code>AFF.registerService</code></td></tr>
<tr><td><code>DISABLED</code></td><td>插件被停用 / 云控下架 / 总开关关闭</td><td>停用即失效，不是 bug</td></tr>
<tr><td><code>NO_RUNTIME</code></td><td>JS 运行时未就绪或脚本未加载</td><td>确认清单 <code>script</code> 存在</td></tr>
<tr><td><code>ERROR</code></td><td>插件内部抛错</td><td>看 logcat <code>MwPlugin:&lt;id&gt;</code></td></tr>
<tr><td><code>BAD_JSON</code></td><td>返回不是合法 JSON</td><td>服务函数返回字符串</td></tr>
</tbody>
</table></div>
""",
}

PAGES["plugin/bluefish.html"] = {
    "title": '实战：蓝色大肥鱼全解（主题 · 自绘 · 设置 · 导出）',
    "desc": '官方示例插件 com.aff.bluefish 的完整拆解：清单、JS 主题、Canvas 自绘背景、设置页插件项、导出过程切入、插槽、服务、界面改写，附安装验证清单与改造指南。',
    "plain": '一个插件用满全部扩展点：主题令牌、自绘动画、设置页项目、导出切入、插槽、服务、界面改写，逐文件逐段讲。',
    "toc": [("what", "它做了什么"), ("tree", "目录结构"), ("manifest", "清单逐段讲"), ("theme", "主题与 JS 令牌"), ("backdrop", "自绘背景"), ("script", "main.js 逐段讲"), ("settings", "设置链路"), ("test", "安装与验证"), ("adapt", "改成你自己的")],
    "html": """
<h1>实战：蓝色大肥鱼全解（主题 · 自绘 · 设置 · 导出）</h1>
<p class="lead">这是官方示例插件 <code>com.aff.bluefish</code> 的完整拆解。它把当前插件系统的每一项能力都用了一遍：JS 主题令牌、主题自绘背景（Canvas 动画）、设置页项目、导出过程切入、插槽、界面改写、服务注册。照着改一遍，你就掌握了全部写法。</p>

<h2 id="what">它做了什么</h2>
<div class="table-wrap"><table>
<thead><tr><th>能力</th><th>落在哪个文件</th><th>用到的扩展点</th></tr></thead>
<tbody>
<tr><td>按深浅色计算主题令牌</td><td><code>themes/theme.js</code></td><td>主题 <code>script</code> + <code>AFF.themeTokens()</code></td></tr>
<tr><td>主题自己画背景：上浮气泡 + 顶部冷光</td><td><code>themes/backdrop.html</code></td><td>主题 <code>backdrop</code>（自绘层）</td></tr>
<tr><td>设置页出现 4 个插件项（开关 / 选项 / 输入 / 按钮）</td><td><code>manifest.json</code> → <code>contributes.settings</code>、<code>main.js</code> → <code>AFF.defineSetting</code></td><td>设置页插件项</td></tr>
<tr><td>导出前记录选项；导出后给 OBJ 加署名头；列出贴图</td><td><code>main.js</code></td><td><code>export_options</code> / <code>export_grid</code> / <code>export_texture</code></td></tr>
<tr><td>首页 / 关于页 / 设置页入口</td><td><code>manifest.json</code> → <code>contributes.slots</code>、<code>main.js</code> → <code>AFF.provide</code></td><td>插槽</td></tr>
<tr><td>把「工具箱」「本地播放器」改名</td><td><code>manifest.json</code> → <code>contributes.ui</code></td><td>原生界面改写</td></tr>
<tr><td>提供 <code>bluefish.greet</code> / <code>bluefish.reset</code> 服务</td><td><code>main.js</code></td><td>服务注册表</td></tr>
</tbody>
</table></div>

<h2 id="tree">目录结构</h2>
<pre><code>bluefish/
├─ manifest.json            插件清单：身份、入口、脚本、贡献声明
├─ main.js                  宿主 JS 运行时脚本（AFF）
├─ assets/
│  └─ index.html            插件自己的说明页（插件页入口）
└─ themes/
   ├─ bluefish.json         主题文件：预制令牌 + script + backdrop
   ├─ theme.js              JS 主题：按深浅色返回令牌
   └─ backdrop.html         自绘背景：Canvas 气泡动画</code></pre>
<p>打包时把 <code>bluefish/</code> 目录整体压成 zip（<code>manifest.json</code> 在 zip 根目录），在插件中心导入即可。</p>

<h2 id="manifest">清单逐段讲</h2>
<pre><code>{
  "id": "com.aff.bluefish",
  "name": "蓝色大肥鱼 · 定制主题",
  "version": "1.1.0",
  "apiVersion": 1,
  "minAppVersion": 0,
  "entry": "assets/index.html",
  "script": "main.js",
  "description": "蓝色大肥鱼主题：JS 主题、自绘背景、设置页项目、导出切入、扩展点。",
  "author": { "name": "AshenFlame Foundry", "homepage": "https://github.com/151shi23/AshenFlameFoundry" },
  "permissions": ["storage.read", "storage.write", "share", "clipboard", "notify", "network"],
  "contributes": {
    "theme": { "file": "themes/bluefish.json", "name": "蓝色大肥鱼" },
    "settings": [ ... ],
    "slots": [ ... ],
    "ui": [ ... ]
  }
}</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>为什么这么写</th></tr></thead>
<tbody>
<tr><td><code>id</code></td><td>小写字母/数字/点；<code>com.aff.bluefish</code> 同时是设置项、服务、日志 tag 的命名空间前缀</td></tr>
<tr><td><code>entry</code></td><td>插件页入口，必须有；这里放说明页</td></tr>
<tr><td><code>script</code></td><td>宿主 JS 运行时入口。写了它，<code>main.js</code> 才会在隐藏 WebView 里执行</td></tr>
<tr><td><code>contributes.theme</code></td><td>声明主题包；<code>file</code> 指向主题 JSON，<code>name</code> 是插件中心显示的名字</td></tr>
<tr><td><code>contributes.settings</code></td><td>设置页插件项（静态声明）。也可以全部用 <code>AFF.defineSetting</code> 动态写</td></tr>
<tr><td><code>contributes.slots</code></td><td>往三个插槽各插一条：首页底部、关于页底部、设置页入口</td></tr>
<tr><td><code>contributes.ui</code></td><td>两条文案替换规则：任意页面的「工具箱」「本地播放器」</td></tr>
</tbody>
</table></div>

<h3>settings 段：4 个设置项</h3>
<pre><code>"settings": [
  { "key": "bubbles", "title": "气泡动画", "desc": "主题自绘背景层（Canvas）：关闭后只保留静态光晕",
    "type": "switch", "default": true },
  { "key": "density", "title": "气泡密度", "desc": "每个屏幕同时漂浮的气泡数量",
    "type": "choice", "default": "normal",
    "options": [
      { "value": "low", "label": "稀疏" },
      { "value": "normal", "label": "适中" },
      { "value": "high", "label": "密集" }
    ] },
  { "key": "sign", "title": "首页标题替换为", "desc": "留空则不改",
    "type": "text", "default": "蓝色大肥鱼" },
  { "key": "reset", "title": "恢复蓝色大肥鱼默认设置",
    "type": "button", "service": "bluefish.reset" }
]</code></pre>
<ul>
  <li><code>switch</code> 存的是字符串 <code>"true"</code>/<code>"false"</code>；<code>choice</code> 存选中的 <code>value</code>；<code>text</code> 存输入文本。</li>
  <li><code>button</code> 不存值：点「执行」时宿主调用 <code>service</code> 指定的服务（这里由 <code>main.js</code> 注册），返回值以 toast 显示。</li>
  <li>设置页里这些项出现在「个性化（界面与主题）」最下方的「插件设置」分组，上方分组跳转条里也有「插件设置」。</li>
</ul>

<h3>slots 段：三个入口</h3>
<pre><code>"slots": [
  { "point": "slot:home.bottom",  "id": "bf-home",     "title": "蓝色大肥鱼 · 主题说明", "desc": "点开查看主题配置与使用说明", "action": "open:page" },
  { "point": "slot:about.bottom", "id": "bf-about",    "title": "蓝色大肥鱼主题",       "desc": "JS 主题 + 扩展点示例插件",   "action": "open:page" },
  { "point": "slot:settings.extra","id": "bf-settings","title": "蓝色大肥鱼 · 主题说明页","desc": "设置页里的入口按钮",        "action": "open:page" }
]</code></pre>
<p><code>action</code> 还可以写 <code>url:https://…</code> 或 <code>service:&lt;服务名&gt;</code>。插槽条目在插件停用 / 云控下架时自动消失。</p>

<h3>ui 段：两条界面改写</h3>
<pre><code>"ui": [
  { "page": "*", "find": { "text": "工具箱" }, "set": { "text": "蓝色大肥鱼" } },
  { "page": "*", "find": { "text": "本地播放器" }, "set": { "text": "鲸歌播放器" } }
]</code></pre>
<p>规则在每次页面 resume 时自动套用，页面不用写任何代码。想加按钮就在规则里加 <code>add</code>，见 <a href="native-ui.html#add">插入新控件</a>。</p>

<h2 id="theme">主题：预制字段 + JS 令牌</h2>
<pre><code>// themes/bluefish.json
{
  "accent": "#2F6BFF",
  "background": "#0B1424",
  "surface": "#121C30",
  "textPrimary": "#EAF2FF",
  "textSecondary": "#9FB6D9",
  "textTertiary": "#6C82A6",
  "radius": 18,
  "script": "theme.js",
  "backdrop": "themes/backdrop.html",
  "backdropOpacity": 1.0
}</code></pre>
<ul>
  <li>前 7 个字段是预制令牌：JS 主题不返回时就用它们。</li>
  <li><code>"script": "theme.js"</code>：宿主执行它并取 <code>AFF.themeTokens()</code> 的返回值，覆盖同文件里的预制字段。</li>
  <li><code>"backdrop": "themes/backdrop.html"</code>：主题自绘背景；<code>backdropOpacity</code> 控制整层透明度。</li>
</ul>
<pre><code>// themes/theme.js
AFF.themeTokens = function () {
  var dark = AFF.theme().dark;
  return dark ? {
    accent: '#4F8CFF', background: '#0B1424', surface: '#121C30',
    textPrimary: '#EAF2FF', textSecondary: '#9FB6D9', textTertiary: '#6C82A6', radius: 18
  } : {
    accent: '#2F6BFF', background: '#F2F7FF', surface: '#FFFFFF',
    textPrimary: '#0E1A2B', textSecondary: '#3D5A85', textTertiary: '#7C90AE', radius: 18
  };
};</code></pre>
<p>注意：<code>AFF.theme()</code> 返回对象 <code>{dark:true|false}</code>；令牌函数必须同步返回普通对象；出错时宿主退回预制字段。</p>

<h2 id="backdrop">自绘背景：Canvas 气泡动画</h2>
<p>宿主把 <code>backdrop</code> 指定的页面放在窗口最上层的一层透明 WebView 里 —— <b>不接收触摸</b>，所以下面的列表、按钮、滑动全部照常，这一层只负责画。页面里的 <code>html,body</code> 必须透明（默认就是透明）。</p>
<pre><code>&lt;!doctype html&gt;
&lt;html&gt;&lt;head&gt;&lt;meta charset="utf-8"&gt;
&lt;meta name="viewport" content="width=device-width,initial-scale=1"&gt;
&lt;style&gt;html,body{margin:0;height:100%;background:transparent;overflow:hidden}
canvas{display:block;width:100vw;height:100vh}&lt;/style&gt;
&lt;/head&gt;&lt;body&gt;
&lt;canvas id="c"&gt;&lt;/canvas&gt;
&lt;script&gt;
(function () {
  var cv = document.getElementById('c'), ctx = cv.getContext('2d');
  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  var W = 0, H = 0, bubbles = [], raf = 0, t0 = 0;
  var enabled = AFF.setting('bubbles', 'true') !== 'false';
  var count = AFF.setting('density', 'normal') === 'high' ? 46 : 28;
  var rgb = [79, 140, 255];                 // 由 AFF.tokens.accent 换算而来

  function resize() {
    W = window.innerWidth; H = window.innerHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  function frame(ts) {
    if (!t0) t0 = ts;
    var t = (ts - t0) / 1000;
    ctx.clearRect(0, 0, W, H);
    for (var i = 0; i &lt; bubbles.length; i++) {
      var b = bubbles[i];
      b.y -= b.v; if (b.y &lt; -b.r) { b.y = H + b.r; b.x = Math.random() * W; }
      var x = b.x + Math.sin(t * 0.8 + b.ph) * 18;
      var g = ctx.createRadialGradient(x, b.y, 0, x, b.y, b.r);
      g.addColorStop(0, 'rgba(' + rgb.join(',') + ',' + (b.a * 1.6) + ')');
      g.addColorStop(1, 'rgba(' + rgb.join(',') + ',0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, b.y, b.r, 0, Math.PI * 2); ctx.fill();
    }
    raf = requestAnimationFrame(frame);
  }
  AFF.onResize(function () { resize(); seed(); });
  resize(); seed();
  if (enabled) raf = requestAnimationFrame(frame);
})();
&lt;/script&gt;
&lt;/body&gt;&lt;/html&gt;</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>绘制层里的 AFF</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>AFF.dark</code></td><td>当前是否深色（bool）</td></tr>
<tr><td><code>AFF.tokens</code></td><td>当前主题令牌对象：<code>accent / background / surface / textPrimary / textSecondary / radius / gap / name / pluginId</code></td></tr>
<tr><td><code>AFF.setting(key, def)</code></td><td>读取本插件在设置页登记的项（同步返回字符串）</td></tr>
<tr><td><code>AFF.onResize(fn)</code></td><td>尺寸变化回调；注册时会立刻用当前宽高调一次</td></tr>
<tr><td><code>AFF.log(msg)</code> / <code>AFF.toast(msg)</code></td><td>日志 / 轻提示</td></tr>
</tbody>
</table></div>
<p>要点：</p>
<ul>
  <li>每帧先 <code>clearRect</code>，只画半透明元素 —— 背景层是盖在界面上的，画不透明大色块会挡住界面。</li>
  <li>想省电就按设置项 <code>bubbles</code> 决定是否启动 <code>requestAnimationFrame</code>，关闭时只画静态渐变。</li>
  <li>页面每次 resume 会比对「插件 id + 文件修改时间 + 深浅色 + opacity」的 key，没变就不重建，不闪。</li>
  <li><code>backdrop</code> 也可以直接写 <code>.js</code>：宿主会套一层空白页（透明、<code>overflow:hidden</code>）再执行你的脚本，脚本里自己 <code>document.body.appendChild(canvas)</code>。</li>
</ul>

<h2 id="script">宿主脚本 main.js 逐段讲</h2>
<pre><code>// ① 动态登记一个设置项（和清单 contributes.settings 等价，两种可以混用）
AFF.defineSetting({
  key: 'hud', title: '导出报告加主题署名',
  desc: '开启后 export_grid 切入时会给 OBJ 顶部加一行主题署名',
  type: 'switch', default: true
});

// ② 启动日志
AFF.on('app_start', function () {
  AFF.log('bluefish theme ready, dark=' + AFF.theme().dark);
});

// ③ 导出完成后收事件（异步，参数是 JSON 字符串）
AFF.on('export_after', function (payload) {
  AFF.log('export_after: ' + payload);
});

// ④ 导出选项切入（同步）：返回 {opts:'...'} 可改写选项串；这里只记录
AFF.on('export_options', function (ev) {
  var o = JSON.parse(ev);
  AFF.log('export_options dir=' + o.dir + ' opts=' + o.opts);
  return null;
});

// ⑤ 网格切入（同步）：给 OBJ 顶部加署名头
AFF.on('export_grid', function (ev) {
  var o = JSON.parse(ev);
  if (!o.ok || !o.obj) return { changed: false };
  if (AFF.getSetting('hud', 'true') !== 'true') return { changed: false };
  var s = AFF.readFile(o.obj);
  if (s === null) return { changed: false };
  if (s.indexOf('# bluefish theme') === 0) return { changed: false };
  var ok = AFF.writeFile(o.obj, '# bluefish theme · 蓝色大肥鱼\n' + s);
  return ok ? { changed: true, report: '已给 OBJ 加上主题署名头' }
            : { changed: false, report: 'OBJ 写入失败（沙箱拒绝或磁盘错误）' };
});

// ⑥ 贴图切入（同步）：列一下 tex 目录
AFF.on('export_texture', function (ev) {
  var o = JSON.parse(ev);
  var files = AFF.listFiles(o.tex || '');
  AFF.log('export_texture tex=' + o.tex + ' files=' + files.length);
  return null;
});

// ⑦ 服务：打招呼 + 一键恢复默认设置
AFF.registerService('bluefish.greet', function (name) {
  return 'hello ' + (name || 'world') + ' · 蓝色大肥鱼';
});
AFF.registerService('bluefish.reset', function () {
  AFF.setSetting('bubbles', 'true');
  AFF.setSetting('density', 'normal');
  AFF.setSetting('hud', 'true');
  AFF.setSetting('sign', '蓝色大肥鱼');
  return '已恢复蓝色大肥鱼默认设置';
});

// ⑧ 动态插槽条目（清单里也有一条，这里演示 JS 写法）
AFF.provide('slot:about.bottom', 'bf-runtime', '蓝色大肥鱼 · 运行时', 'JS 主题 + 服务 bluefish.greet');</code></pre>
<p>关键规则：</p>
<ul>
  <li><b>异步事件</b>（<code>app_start</code>、<code>export_before</code>、<code>export_after</code>）的返回值被忽略；<b>同步事件</b>（<code>export_options</code>、<code>export_grid</code>、<code>export_texture</code>）的返回值被宿主收集，用来改写选项、写报告。</li>
  <li>事件参数是 JSON 字符串，先 <code>JSON.parse(ev)</code>。</li>
  <li>文件读写只在两个沙箱里有效：插件自己的目录、本次导出目录。写别的路径返回 <code>false</code>，读返回 <code>null</code>。</li>
  <li><code>export_grid</code> 里先判 <code>s.indexOf(...) === 0</code> 防止重复追加（同一份产物只改一次）。</li>
</ul>

<h2 id="settings">设置项 → 插件脚本 → 自绘层 的完整链路</h2>
<ol class="steps">
  <li>用户在「个性化（界面与主题）」的「插件设置」里拨动「气泡动画」开关。</li>
  <li>设置页把 <code>aff_plugin_settings</code> 里的 <code>com.aff.bluefish.bubbles</code> 写成 <code>"false"</code>。</li>
  <li>插件脚本 <code>AFF.getSetting('bubbles', 'true')</code> 读到 <code>"false"</code>；自绘层 <code>AFF.setting('bubbles', 'true')</code> 也读到同一份值。</li>
  <li>下次页面 resume 时宿主重建自绘层（key 含 <code>backdropOpacity</code> 与文件修改时间；设置变化由页面重新加载时读取），气泡不再启动，只画静态光晕。</li>
  <li>点「恢复蓝色大肥鱼默认设置」→ 宿主调用 <code>bluefish.reset</code> 服务 → 脚本把 4 个设置写回默认值 → 返回文案以 toast 显示。</li>
</ol>

<h2 id="test">安装与验证清单</h2>
<ol class="steps">
  <li>把 <code>bluefish/</code> 压成 zip（<code>manifest.json</code> 在 zip 根目录）。</li>
  <li>打开应用 → 插件中心 → 导入 zip → 启用插件。</li>
  <li>在插件中心顶部「主题包」区点「蓝色大肥鱼」→「使用」。</li>
  <li>回到首页：背景出现缓慢上浮的气泡与顶部冷光，界面照常可点、可滑。</li>
  <li>打开「关于 → 个性化 → 界面与主题」，滑到最底部：出现「插件设置」分组，4 个控件都在。</li>
  <li>关掉「气泡动画」→ 回到首页再进一次 → 只剩静态光晕。</li>
  <li>去导出页导出一次世界：结果报告里出现 <code>[插件 com.aff.bluefish] 已给 OBJ 加上主题署名头</code>，打开 OBJ 第一行是 <code># bluefish theme · 蓝色大肥鱼</code>。</li>
  <li>停用插件：气泡层、设置项、插槽入口、文案替换全部立刻消失。</li>
</ol>

<h2 id="adapt">改成你自己的插件</h2>
<ul>
  <li>换 <code>id</code>（如 <code>com.yourname.skin</code>）与 <code>name</code>；设置项的 key 不用带前缀，宿主按 <code>id + key</code> 存。</li>
  <li>换主题色：改 <code>themes/bluefish.json</code> 的预制字段和 <code>theme.js</code> 的两套返回。</li>
  <li>换自绘背景：改 <code>backdrop.html</code> 的绘制逻辑（CSS 渐变、SVG 动画、Canvas、WebGL 都可以）；记得 <code>html,body{background:transparent}</code>。</li>
  <li>换设置项：在 <code>contributes.settings</code> 里增删条目，脚本里用 <code>AFF.getSetting</code> 读取；要按钮就注册一个服务并在 <code>service</code> 字段填名字。</li>
  <li>换导出切入：保留 <code>export_grid</code> 的读写骨架，把中间的字符串处理换成你的逻辑（比如按方块名删面、替换 mtllib、统一缩放）。</li>
  <li>不想用清单声明，就把 <code>settings</code> / <code>slots</code> 整段删掉，全部改用 <code>AFF.defineSetting</code> / <code>AFF.provide</code>。</li>
</ul>
""",
}

PAGES["plugin/extend.html"] = {
    "title": '扩展能力总览（对标 Blockbench）',
    "desc": '对照 Blockbench 的插件能力表：界面控件、插入新控件、主题自绘、设置页项目、导出过程切入、插槽、服务、原生扩展的完整覆盖与未开放项。',
    "plain": '设计目标是插件能力上限极大：界面、控件、设置、主题、导出五条线全部开放，只守内核完整性红线。',
    "toc": [("map", "能力对照表"), ("detail", "逐项说明"), ("free", "自由度原则"), ("notyet", "未开放 / 替代做法")],
    "html": """
<h1>扩展能力总览（对标 Blockbench 插件）</h1>
<p class="lead">设计目标是「插件能力上限极大、自由度最高」：对照 Blockbench 这类成熟建模器的插件体系，把能扩展的面尽量都开放出来，而不是只给一个受限小沙箱。当前版本已经把界面、控件、设置、主题、导出五条线全部打通。</p>

<h2 id="map">能力对照表</h2>
<div class="table-wrap"><table>
<thead><tr><th>Blockbench 里的能力</th><th>本系统对应能力</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td>自定义对话框 / 面板 / 窗口（HTML UI）</td><td>插件页 WebView，任意 HTML/CSS/JS/Canvas/WebGL/音视频</td><td><code>contributes.tools</code> 入口 + <code>assets/index.html</code>；<a href="quickstart.html">快速上手</a></td></tr>
<tr><td>自定义动作 / 工具栏按钮 / 菜单项</td><td>首页工具卡 + 关于页快捷入口 + <b>任意控件旁插入新按钮/卡片</b>；调宿主动作；调其它插件</td><td><code>contributes.tools</code>、<code>contributes.ui[].add</code>、<code>hostTools()</code>、<code>openTool()</code>、<code>callPlugin()</code>；<a href="native-ui.html#add">插入新控件</a></td></tr>
<tr><td>主题 / 换肤</td><td>主题包全局覆盖：色板、圆角、间距、字体、玻璃、页签强调色、首页重排、外部背景图；<b>还能自己画背景与动画</b></td><td><code>contributes.theme</code> + <code>backdrop</code>；<a href="theme.html">主题包规范</a>、<a href="theme.html#backdrop">主题自绘</a></td></tr>
<tr><td>页面 / DOM 注入（改界面）</td><td>CSS/JS 注入插件页 + 16 个内置 WebView 宿主页</td><td><code>contributes.inject</code>；<a href="inject.html">页面注入指南</a></td></tr>
<tr><td>改宿主原生界面（非网页）</td><td><b>任意页面任意控件</b>：改文字 / 颜色 / 字号 / 背景 / 圆角 / 显隐 / 透明度 / 尺寸 / 内边距 / 旋转 / 缩放 / 阴影 / 着色 / 点击；任意坐标盖图；<b>任意控件旁加新控件</b></td><td><code>contributes.ui</code>（<code>set</code> / <code>add</code> / <code>icon</code> / <code>image</code>）；<a href="native-ui.html">原生界面改写</a></td></tr>
<tr><td>往侧边栏 / 标签栏加面板</td><td>底部导航新增页签（最多 4 个）；首页 / 关于页 / 设置页 / 任意页面底部插槽</td><td><code>contributes.tabs</code> / <code>contributes.slots</code>；<a href="reference.html#slots">插槽列表</a></td></tr>
<tr><td>设置面板 / 偏好项</td><td><b>在宿主设置页（个性化 / 界面与主题）增加插件设置项</b>：开关 / 选项 / 输入框 / 按钮；值持久保存，脚本可读</td><td><code>contributes.settings</code> / <code>AFF.defineSetting</code>；<a href="host-script.html#settings">设置项</a></td></tr>
<tr><td>替换功能图标</td><td>按条目标题换首页图标，两条列表路径都生效</td><td><code>contributes.icons</code>；<a href="native-ui.html#icons">图标</a></td></tr>
<tr><td>修改宿主文案 / 条目标题</td><td>覆盖内置与插件条目的标题、描述；Compose 页文案精确替换</td><td><code>contributes.overrides</code> / <code>ui</code>；<a href="manifest.html">清单规范</a></td></tr>
<tr><td>导出 / 编译流程钩子</td><td><b>导出过程三处切入</b>：启动前改写选项串、核心导出后改写 OBJ/MTL、覆盖贴图；完成后收事件</td><td><code>export_options</code> / <code>export_grid</code> / <code>export_texture</code> / <code>export_after</code>；<a href="host-script.html#export">导出过程切入</a></td></tr>
<tr><td>自定义格式 / 编解码器 / 算法扩展</td><td>网页 JS（任意库）+ 原生 dex / so（JNI、FFmpeg、算法库）</td><td>网页层直接实现，或 <a href="native.html">原生插件</a> + <code>submitJob</code></td></tr>
<tr><td>原生代码 / 原生加速</td><td>任意 dex + so，独立 <code>:plugin</code> 进程，AIDL 调用，单次 300s</td><td><a href="native.html">原生插件开发指南</a></td></tr>
<tr><td>后台任务 / 进度条 / 可取消</td><td>宿主任务中心（进度、结果、取消、通知）</td><td><code>submitJob</code>；<a href="background.html">后台任务与定时</a></td></tr>
<tr><td>定时 / 周期任务</td><td>AlarmManager 定时，最小 15 分钟，开机自动重排</td><td><code>schedule / unschedule</code>；<a href="background.html">后台任务与定时</a></td></tr>
<tr><td>生命周期 / 启动钩子</td><td>启动事件 <code>app_start</code>、导出前后事件、页面加载 <code>onPageFinished</code> 注入时机</td><td><code>AFF.on</code> / <a href="background.html">事件钩子</a></td></tr>
<tr><td>本地存储 / 配置</td><td>键值存储 + 插件专属数据目录（任意文件、子目录、不限总配额）+ 只读内容包 + 设置项存储</td><td><a href="content.html">内容包与插件数据</a></td></tr>
<tr><td>网络请求</td><td>宿主代理 http/https + 自定义请求头，单次 ≤ 64MB</td><td><code>fetch / fetchWithHeaders</code>；<a href="api.html">API 参考</a></td></tr>
<tr><td>文件读写 / 导出</td><td>SAF 选文件（64MB）、写公共下载目录（含子目录，64MB）、分享 / 剪贴板；导出沙箱内读写 OBJ/MTL/贴图</td><td><a href="cookbook.html#files">文件实战</a>、<a href="host-script.html#export">导出切入</a></td></tr>
<tr><td>通知 / 对话框</td><td>独立通知渠道（2000 条/日）、宿主风格确认框、Toast、振动</td><td><a href="api.html">API 参考</a></td></tr>
<tr><td>插件间通信 / 依赖</td><td>服务注册表（<code>AFF.registerService</code> / <code>callService</code>）；<code>callPlugin</code> 宿主中转调用其它插件原生入口；<code>depends</code> 字段（当前仅保存）</td><td><a href="host-script.html#services">服务</a>、<a href="cookbook.html#interop">插件互调</a></td></tr>
<tr><td>首页布局 / 主题排版重排</td><td>主题包 <code>sectionOrder / sectionHidden</code> 重排/隐藏 7 个首页区块；列数、图标尺寸、行高、间距</td><td><a href="theme.html#layout">首页重排</a></td></tr>
</tbody>
</table></div>

<h2 id="detail">逐项说明</h2>
<h3>界面全开放</h3>
<ul>
  <li><b>已有控件</b>：<code>contributes.ui</code> 的 <code>find</code>（tag / text / id / cls）定位，<code>set</code> 改 16 种属性，<code>click</code> 绑定链接 / 服务 / 关闭页面。</li>
  <li><b>新增控件</b>：同一规则里写 <code>add</code>（单个或数组），指定文字、字号、颜色、底色、圆角、内边距、加粗、插入位置与点击动作。</li>
  <li><b>图片与贴图</b>：<code>icon</code> 换 ImageView 图、<code>icons</code> 按标题换首页图标、<code>image</code> 任意坐标悬浮贴图。</li>
  <li><b>插槽</b>：<code>slot:home.bottom</code> / <code>slot:about.bottom</code> / <code>slot:settings.extra</code> / <code>slot:global.bottom</code> / <code>slot:&lt;Activity&gt;.bottom</code>。</li>
  <li><b>页面级</b>：<code>contributes.tabs</code> 加底部页签、<code>contributes.inject</code> 注入宿主 WebView 页面。</li>
</ul>
<h3>主题全开放</h3>
<ul>
  <li>预制字段：色板、圆角、间距、字体、玻璃、页签强调色、首页重排、外部背景图。</li>
  <li>JS 主题：<code>"script": "theme.js"</code> 按深浅色计算令牌。</li>
  <li>自绘背景：<code>"backdrop": "themes/backdrop.html"</code>（或 <code>.js</code>）—— CSS / Canvas / SVG / WebGL 自己画背景与动画，盖在窗口最上层且不挡触摸。</li>
</ul>
<h3>设置页全开放</h3>
<ul>
  <li>清单 <code>contributes.settings</code> 或脚本 <code>AFF.defineSetting({...})</code> 登记项，设置页「插件设置」分组渲染。</li>
  <li>五种类型：<code>switch</code> / <code>choice</code> / <code>text</code> / <code>button</code> / <code>info</code>；按钮可调服务。</li>
  <li>脚本用 <code>AFF.getSetting / setSetting</code> 读写同一份值；停用插件项立刻消失，值保留。</li>
</ul>
<h3>导出流程全开放</h3>
<ul>
  <li><code>export_options</code>（同步）：返回 <code>{opts}</code> 覆盖内核选项串。</li>
  <li><code>export_grid</code>（同步）：<code>AFF.readFile / writeFile</code> 改写 OBJ / MTL。</li>
  <li><code>export_texture</code>（同步）：<code>AFF.writeBase64</code> 覆盖 <code>tex/</code> 下的贴图。</li>
  <li><code>export_before</code> / <code>export_after</code>（异步）：通知、统计、后处理。</li>
</ul>

<h2 id="free">自由度原则</h2>
<ul>
  <li><b>壳层全部可改</b>：界面、控件、设置、主题、导出、页签、图标、文案、WebView 页面、数据内容。</li>
  <li><b>三种形态能力对等</b>：声明式 JSON、脚本式 JS、原生 dex / so，都能接同一套扩展点。</li>
  <li><b>只守完整性红线</b>：云控、更新闸门、APK 签名、解密核心不能被插件篡改（静态扫描拒装 + 运行时类加载器拦截）；云控仍可整体或单个下架插件。</li>
</ul>

<h2 id="notyet">未开放 / 替代做法</h2>
<div class="table-wrap"><table>
<thead><tr><th>做不到</th><th>原因</th><th>替代做法</th></tr></thead>
<tbody>
<tr><td>逐个改 Compose 页面里的控件属性</td><td>Compose 没有 View 树可遍历</td><td>文案精确替换（<code>find.text</code> + <code>set.text</code>）+ 主题令牌 + 插槽 + 自绘背景层 + 设置页项目</td></tr>
<tr><td>宿主内置功能主动按服务名消费</td><td>服务注册表已能跨插件调用、设置页按钮也能调；宿主具体功能尚未接入</td><td>用 <code>contributes.ui[].add</code> 的 <code>click: "service:…"</code> 把按钮挂到宿主界面上自行触发</td></tr>
<tr><td>替换 App 启动图标 / 桌面图标</td><td>属于系统与签名体系</td><td>主题包可换应用内全部色板、背景图与自绘背景</td></tr>
<tr><td>内容包进宿主首页全局搜索</td><td>尚未接入</td><td>插件页自己做搜索；把简介写进 <code>tools[].desc</code> 让首页搜索能搜到工具卡</td></tr>
<tr><td>内置插件商店 / 在线仓库</td><td>第一版未做</td><td>网盘 / 聊天 / 仓库 Release 分发 zip，用户手动导入</td></tr>
<tr><td>依赖检查 depends</td><td>字段已保留，尚未执行依赖校验</td><td>插件运行时用 <code>callService</code> 探测并在页面提示</td></tr>
<tr><td>修改云控 / 更新策略 / 签名 / 解密核心</td><td>完整性红线，永不开放</td><td>无（设计边界）</td></tr>
</tbody>
</table></div>
""",
}


# ───────────────────────────────────────────── 识别当前功能并看教程（协议探测）

PAGES["start/probe.html"] = {
    "title": "识别当前功能并看教程",
    "desc": "在浏览器里点一下，识别 App 当前停留的功能页并跳到对应教程；未运行或不在目标页时静默提示。",
    "plain": "这是文档站与 App 联动的入口页：点按钮尝试唤起 App，App 自检当前功能页，满足条件才跳回文档显示对应教程。",
    "toc": [("how", "怎么用"), ("how-it-works", "怎么判断"), ("limits", "限制")],
    "html": """
<p class="lead">在 App 里打开某个功能（例如「存档转模型」）后切到这个页面，点下面的按钮，文档会自动识别你停在哪一页并打开对应教程。</p>

<div class="callout">
  <b>需要先做两件事</b>：① 安装并启用「教程识别探针」插件；② 在 App 里打开你要看的功能页，再切回浏览器。没做到就不回调，页面会给出提示。
</div>

<p id="probe-status" class="lead">准备就绪。点下面的按钮开始识别。</p>
<p><button class="btn primary" type="button" id="probe-btn">识别当前功能并看教程</button>
<a class="btn" href="../start/what-is.html">直接看「这是什么」</a></p>

<script>
(function () {
  var PLUGIN = 'com.aff.tutorial.probe';
  var CALLBACK = 'https://151shi23.github.io/AshenFlameFoundry-Docs/start/probe-result.html';
  // 通用协议：aff://<插件id>/<action>?参数 —— 宿主只路由，判定全在插件
  var SCHEME = 'aff://' + PLUGIN + '/probe?cb=' + encodeURIComponent(CALLBACK);
  var status = document.getElementById('probe-status');
  var btn = document.getElementById('probe-btn');
  var kick = Date.now();
  window.addEventListener('pageshow', function () {
    // 回调页跳转前，这里先给出等待提示；8 秒内 App 没回调就报未检测到
    setTimeout(function () {
      if (Date.now() - kick < 9000 && document.visibilityState === 'visible') {
        status.textContent = '未检测到运行中的功能：请确认 App 在后台、已启用探针插件，并停留在目标功能页。';
      }
    }, 8000);
  });
  btn.addEventListener('click', function () {
    status.textContent = '正在唤起 App 自检…';
    kick = Date.now();
    window.location.href = SCHEME;
  });
})();
</script>

<h2 id="how-it-works">怎么判断</h2>
<p>网页不能直接读 App 状态。按钮唤起 App 的透明探测页，插件脚本检查「App 是否存活、最后停留的功能页」，只有满足条件才带功能标识跳回回调页；否则静默结束。回调域名白名单由插件清单声明，宿主不认识任何具体功能。</p>

<h2 id="limits">限制</h2>
<ul>
  <li>App 没运行时不会回调，可能短暂拉起进程后立刻退出（无界面）。</li>
  <li>微信 / QQ 内置浏览器通常拦截自定义协议，请点右上角用系统浏览器打开。</li>
  <li>后台进程被系统杀掉后状态丢失，再点不生效。</li>
</ul>
""",
}

PAGES["start/probe-result.html"] = {
    "title": "识别结果 · 对应教程",
    "desc": "App 自检通过后跳回的回调页：读取功能标识，展示对应教程入口。",
    "plain": "这是协议探测的回调页，只有 App 确认当前停留在目标功能页时才会打开。",
    "toc": [("result", "识别结果"), ("more", "没有识别到")],
    "html": """
<p class="lead" id="result-line">正在读取识别结果…</p>
<div id="result-box"></div>

<script>
(function () {
  var params = new URLSearchParams(location.search);
  var ok = params.get('ok') === '1';
  var feature = params.get('feature') || '';
  // 功能名与教程路径由插件清单声明并在回调时带上；网页不维护映射表（插件是唯一数据源）
  var name = params.get('title') || '';
  var href = params.get('tutorial') || '';
  var line = document.getElementById('result-line');
  var box = document.getElementById('result-box');
  if (!ok || !feature) {
    line.textContent = '这次没有识别到可用的功能页。';
    box.innerHTML = '<p>请确认 App 在后台、已启用探针插件，并停留在目标功能页，然后重新点击首页的识别按钮。</p>'
                  + '<p><a class="btn" href="probe.html">返回重试</a></p>';
    return;
  }
  if (!name) name = feature;
  line.textContent = '已识别当前功能：' + name;
  if (href) {
    box.innerHTML = '<div class="callout"><b>当前停留在「' + name + '」</b><br>下面是对应的教程，照着做即可。</div>'
                  + '<p><a class="btn primary" href="' + href + '">打开「' + name + '」教程</a>'
                  + '<a class="btn" href="probe.html">换一个功能</a></p>';
  } else {
    box.innerHTML = '<div class="callout"><b>当前停留在「' + name + '」</b><br>这个功能还没有单独教程页，先从总入口找起。</div>'
                  + '<p><a class="btn primary" href="what-is.html">从「这是什么」开始</a>'
                  + '<a class="btn" href="../local/index.html">按功能查找</a>'
                  + '<a class="btn" href="probe.html">换一个功能</a></p>';
  }
})();
</script>

<h2 id="more">没有识别到？</h2>
<p>回到 <a href="probe.html">识别页</a> 重试；如果一直不生效，检查探针插件是否启用、App 是否还在后台运行，以及是否用了系统浏览器。</p>
""",
}


# ───────────────────────────────────────────── 通用协议联动（links）

PAGES["plugin/links.html"] = {
    "title": "通用协议联动（网页 ↔ App）",
    "desc": "用 contributes.links 让插件响应 aff:// 协议，实现网页唤起 App、自检状态、回调展示——不需要改宿主源码。",
    "plain": "宿主只提供一条通用协议通道，插件自己声明允许的 action、回调白名单与处理脚本，全部判定在插件 JS 里完成。",
    "toc": [("format", "协议格式"), ("declare", "清单声明"), ("js", "脚本接口"), ("example", "完整例子"), ("builtin", "内置插件"), ("limit", "边界")],
    "html": """
<p class="lead">复杂插件经常需要「网页点按钮 → 唤起 App → 自检当前状态 → 跳回网页」这类联动。宿主提供一条<b>通用协议通道</b>，插件只靠清单声明和 JS 就能实现，<b>不需要再改原软件</b>。</p>

<h2 id="format">协议格式</h2>
<pre><code>aff://&lt;插件id&gt;/&lt;action&gt;?参数1=值1&amp;参数2=值2</code></pre>
<ul>
  <li><b>host</b> = 插件 id（宿主据此路由到对应插件，插件停用/下架则不响应）；</li>
  <li><b>path 第一段</b> = action（必须在插件清单 <code>contributes.links[].actions</code> 里声明）；</li>
  <li><b>查询参数</b>原样注入插件 JS（如 <code>cb</code> 回调地址、<code>feature</code> 功能标识，可任意扩展）。</li>
</ul>
<p>宿主另保留 <code>affprobe://probe?plugin=&lt;id&gt;&amp;...</code> 旧格式兼容老插件。</p>

<h2 id="declare">清单声明</h2>
<pre><code>{
  "id": "com.example.myplugin",
  "script": "probe.js",
  "contributes": {
    "links": [{
      "actions": ["probe", "open"],
      "script": "probe.js",
      "hosts": ["example.github.io"],
      "transparent": true,
      "timeout": 8000,
      "features": {
        "ExportActivity": { "title": "存档转模型", "tutorial": "start/flow-model.html" }
      }
    }]
  }
}</code></pre>
<table>
<thead><tr><th>字段</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>actions</code></td><td>允许响应的 action 列表；未声明的 action 直接静默结束。</td></tr>
<tr><td><code>script</code></td><td>处理脚本（相对插件根目录）；缺省用清单顶层 <code>script</code>。</td></tr>
<tr><td><code>hosts</code></td><td>回调域名白名单（支持子域）。带 <code>cb</code> 参数时宿主先校验，防任意网页探测。</td></tr>
<tr><td><code>transparent</code></td><td>是否透明无界面（默认 true）。</td></tr>
<tr><td><code>timeout</code></td><td>兜底结束毫秒数（默认 8000），超时静默 finish。</td></tr>
<tr><td><code>features</code> 等</td><td>任意自定义字段，宿主原样注入 JS 的 <code>decl</code>，由插件自己解释。</td></tr>
</tbody>
</table>

<h2 id="js">脚本接口</h2>
<p>宿主在脚本前注入 <code>window.AFFLinkHost</code>：</p>
<pre><code>{
  state: { alive, foreground, lastActivity, lastAt, fresh },  // 宿主当前状态
  args:  { cb, feature, ...全部查询参数 },                     // 协议参数
  action: "probe",                                             // 当前 action
  decl:  { ...link 声明原文 }                                  // 你自己的配置
}</code></pre>
<p>脚本判定后调用 <code>AFFLink</code> 桥（全部受清单白名单约束）：</p>
<ul>
  <li><code>AFFLink.done(ok, callbackUrl)</code> —— ok 且回调域名在 hosts 内才打开；</li>
  <li><code>AFFLink.openTool(key, argsJson)</code> —— 打开宿主功能页（key 见 hostTools）；</li>
  <li><code>AFFLink.openUrl(url)</code> —— 打开外部 URL（受 hosts 白名单约束）；</li>
  <li><code>AFFLink.close()</code> —— 立即结束，不必等兜底。</li>
</ul>

<h2 id="example">完整例子</h2>
<p>官方示例插件「教程识别探针」用这套机制实现了「文档首页按钮识别当前功能并跳对应教程」：
文档页按钮指向 <code>aff://com.aff.tutorial.probe/probe?cb=&lt;回调页&gt;</code>，插件 <code>probe.js</code> 读
<code>state.lastActivity</code> 与清单里的 <code>features</code> 表，命中就 <code>done(true, 回调页?ok=1&amp;feature=...)</code>。
整个流程宿主只提供通道，功能表、判定、回调页全在插件和网页里——加新功能只改插件 manifest。</p>

<h2 id="builtin">内置插件</h2>
<p>「教程识别探针」已作为<b>内置插件</b>随 App 分发：首次启动或版本升级时自动从 APK 的 <code>assets/builtin_plugins/</code> 解包到 <code>files/plugins/</code> 并注册，无需手动导入 zip。内置插件遵守同一套插件宪法——可以停用、可被云控下架，但不可卸载（插件中心显示为「内置」）。用户数据目录 <code>plugin_data</code> 在升级时保留，版本不降级。</p>

<h2 id="builtin">内置插件</h2>
<p>「教程识别探针」已作为<b>内置插件</b>随 App 分发：首次启动或版本升级时自动从 APK 的 <code>assets/builtin_plugins/</code> 解包到 <code>files/plugins/</code> 并注册，无需手动导入 zip。内置插件遵守同一套插件宪法——可以停用、可被云控下架，但不可卸载（插件中心显示为「内置」）。用户数据目录 <code>plugin_data</code> 在升级时保留，版本不降级。</p>

<h2 id="limit">边界</h2>
<ul>
  <li>网页无法直接读 App 状态，必须由插件在宿主页里自检后再回调。</li>
  <li>App 没运行时仍可能被系统短暂拉起进程，但透明页秒退、无界面、不回调。</li>
  <li>后台进程被系统杀掉后状态丢失，再点不生效。</li>
  <li>微信 / QQ 内置浏览器通常拦截自定义协议，需引导用系统浏览器。</li>
  <li>回调域名必须在清单 hosts 白名单内，否则宿主拒绝打开。</li>
</ul>
""",
}
