# -*- coding: utf-8 -*-
"""静态文档页内容。

正文里的 {p} 会在生成时替换为到站点根目录的相对前缀；
每个页面提供 title / desc / toc / html，其余（导航、面包屑、上下页、JSON-LD）由 build.py 生成。
"""

PAGES = {}

PAGES['start/what-is.html'] = {
    "title": '这是什么',
    "desc": '第一次打开工具箱先看这一页：它是什么、能做什么、不能做什么、本地功能和在线工具有什么区别。',
    "plain": '一句话：它把《我的世界》玩家和创作者常用的文件活——存档转模型、格式转换、做材质包、看模型、做动画——搬到手机上，不用开电脑。',
    "chain": [
        ['一条龙的例子', '基岩版存档 →「<a href="../local/world/bedrock-to-java.html">存档格式转换</a>」转 Java →「<a href="../local/world/save-to-model.html">存档转模型</a>」导出 OBJ →「<a href="../local/model/3d-preview.html">3D 预览</a>」当场看。'],
        ['用上自己的材质', '「<a href="../local/media/bedrock-pack-to-java.html">基岩材质包转 Java</a>」转好资源包后，在「存档转模型」的导出选项里选中它，模型就带上你的材质。'],
        ['耗时任务', '导出、转换、渲染都进「<a href="../local/about/job-center.html">任务中心</a>」：有进度、能取消、切后台不中断。'],
    ],
    "toc": [('can', '它能做什么'), ('cannot', '它不做什么'), ('kinds', '两种功能'), ('next', '接下来看什么')],
    "html": r"""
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

PAGES['start/quickstart.html'] = {
    "title": '5 分钟上手',
    "desc": '从安装到完成第一个任务：选设备、安装、认界面、跑通一次导出，以及遇到问题怎么查。',
    "plain": '这个工具箱可以理解成「手机上的 Minecraft 文件加工厂」：把存档变成 3D 模型、把基岩版存档变成 Java 版、把图片变成模型、把材质包互相转换……原来要在电脑上做的事，手机上点几下就行。',
    "chain": [
        ['第一次串起来用', '安装 →「5 分钟上手」→ 基岩存档先「<a href="flow-convert.html">转 Java</a>」→「<a href="flow-model.html">存档转模型</a>」→「预览模型（自动贴图）」。网易存档先走「<a href="flow-netease.html">解密导出副本</a>」。'],
        ['产物在哪 / 怎么取', 'ZIP 在 <code>Download/MinewaysMobile/</code>；私有产物用页面「分享 / 预览」取出，目录地图见「<a href="storage.html">数据与文件位置</a>」。'],
        ['卡住了', '到「<a href="../errors/index.html">故障排查</a>」按现象查；还不行看「<a href="../contribute/credits.html#contact">联系与反馈</a>」。'],
    ],
    "toc": [('ready', '先确认手机'), ('install', '安装'), ('first', '打开后先看这三处'), ('try', '试一个功能'), ('help', '卡住了怎么办')],
    "html": r"""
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

PAGES['start/install.html'] = {
    "title": '安装、更新与卸载',
    "desc": '系统要求、安装与覆盖、更新闸门与提示怎么处理、覆盖安装会不会丢数据、安装失败与解析包错误、被系统拦截、装完闪退的排查、卸载与清理，全在一页。',
    "plain": '装它和装普通手机软件一样：下载 APK、点开、允许安装。以后出新版直接再装一次覆盖上去就行，不用先卸载，数据也不会丢；装不上、更新弹窗怎么看、卸载会清掉什么，也都写在这一页。',
    "chain": [
        ['装完先跑通一次', '安装后按「<a href="quickstart.html">5 分钟上手</a>」跑一次「<a href="flow-model.html">存档转模型</a>」，能导出就说明核心环境正常。'],
        ['更新下载慢', '更新弹窗打开的是 GitHub 直链；慢时按「<a href="t-slow-download.html">下载慢 / 下载失败</a>」里的镜像链接下载。'],
        ['提示更新', '「更新 全部」只是提示，点「继续使用当前版本」即可；强制更新要装新版才能进。'],
        ['下载慢', '更新按钮用浏览器打开 GitHub 直链；慢时按「<a href="t-slow-download.html">下载慢 / 下载失败</a>」换镜像链接。'],
        ['覆盖后', '同签名直接覆盖，数据不丢；装完建议跑一次「<a href="quickstart.html">5 分钟上手</a>」验证。'],
        ['先拿到完整包', '解析包错误通常是没下完：用「<a href="t-slow-download.html">下载慢 / 下载失败</a>」的镜像链接重下，并核对大小与 SHA256。'],
        ['装不上先查环境', '更新闸门与覆盖安装说明见「<a href="install.html#howto-update">更新提示与覆盖安装</a>」。'],
        ['闪退带日志', '按「<a href="../local/system/log-diagnosis.html">日志诊断</a>」复制日志反馈。'],
    ],
    "toc": [('require', '系统要求'), ('install', '安装与覆盖'), ('gate', '更新闸门'), ('version', '版本号'), ('first-run', '第一次启动会发生什么'), ('howto-update', '更新提示与覆盖安装'), ('install-fail', '安装失败与解析包错误'), ('uninstall', '卸载与清理'), ('faq-install', '安装与更新小问答'), ('quick-check', '安装与更新速查')],
    "html": r"""
<h1>安装、更新与卸载</h1>
<p class="lead">从「装到手机上」到「卸载干净」的全部内容都在这一页：设备要求、安装与覆盖、更新闸门与提示怎么处理、安装失败排查、卸载后会清掉什么。只装应用的用户读这一页就够了。</p>
<div class="callout"><b>这一页包含</b><ul><li>第一台设备能不能装 → <a href="#require">系统要求</a></li><li>怎么安装、以后怎么覆盖升级 → <a href="#install">安装与覆盖</a></li><li>启动时那个更新弹窗怎么看、点哪个 → <a href="#gate">更新闸门</a> 与 <a href="#howto-update">更新提示与覆盖安装</a></li><li>提示「解析包错误」「应用未安装」「签名不一致」→ <a href="#install-fail">安装失败与解析包错误</a></li><li>不想用了怎么卸、卸完什么会没 → <a href="#uninstall">卸载与清理</a></li></ul></div>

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
<p>启动时会读取最新版本说明，按第一行的规则决定怎么处理；更新说明的写法是维护者约定，见 <a href="{p}advanced/release.html#rel-notes">构建、签名与发布 · 写更新说明</a>。</p>
<table>
<thead><tr><th>首行写法</th><th>行为</th></tr></thead>
<tbody>
<tr><td><code>更新 全部</code></td><td>提示更新，可以直接关闭继续用旧版</td></tr>
<tr><td>包含「强更 / 最低 / 停止」等词</td><td>拦截启动，必须更新</td></tr>
</tbody>
</table>
<ul>
  <li>网络不通时会退回读取仓库里的 <code>policy.json</code>；仍然读不到则放行。</li>
  <li>更新检查失败不代表应用坏了，可以照常使用离线功能。</li>
</ul>

<h2 id="version">版本号</h2>
<ul>
  <li>本站对应 <b>v5.61+</b>。</li>
  <li>应用内「关于」页顶部身份卡会显示实际版本号、内置功能数与收录工具数。</li>
</ul>

<h2 id="first-run">第一次启动会发生什么</h2>
<ol class="steps">
  <li><b>引导窗口</b>首次打开若弹出引导窗口，按提示读完后关闭即可，不会反复出现。</li>
  <li><b>版本与数量</b>「关于」页顶部身份卡会显示实际版本号、内置功能数与收录工具数；本站对应 <b>v5.61+</b>。</li>
  <li><b>权限不会一上来全要</b>只有真正用到某个功能时才弹窗申请（相机、通知、Shizuku 等）；拒绝只影响对应功能，详见 <a href="{p}start/permissions.html">权限、Shizuku 与兼容性</a>。</li>
  <li><b>离线也能用</b>导出、转换、建模、修图、预览等本地功能不需要联网；联网只用于在线工具、资源广场、更新检查、公告与开源商店。</li>
</ol>

<h2 id="howto-update">更新提示与覆盖安装</h2>
<p class="lead-inner">启动时如果检测到新版本，会按更新说明的写法给出提示：大多数时候只是提醒，可以直接跳过；只有开发者标记为强制更新时才会拦截启动。</p>

<h3 id="upd-skip">提示更新能不能跳过</h3>
<ul>
  <li>可以。提示更新时直接关闭弹窗或按返回，就能继续用当前版本。</li>
  <li>建议还是尽量更新：新版本通常修复了问题和兼容性。</li>
</ul>

<h3 id="upd-do">怎么更新</h3>
<ol class="steps">
  <li>在更新提示里点下载，会打开新版本的下载链接（GitHub Release）。</li>
  <li>下载慢或打不开：看 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败</a> 与 <a href="{p}start/t-slow-download.html#github">GitHub 访问不了</a>。</li>
  <li>下载完成后直接点安装包安装，<b>不需要先卸载旧版</b>。</li>
  <li>安装失败：看 <a href="{p}start/install.html#install-fail">安装失败与解析包错误</a>。</li>
</ol>

<h3 id="upd-keep">覆盖安装会丢数据吗</h3>
<ul>
  <li><b>不会丢</b>应用设置、任务历史、偏好都保留；公共下载目录 <code>Download/MinewaysMobile/</code> 里的导出文件不受影响。</li>
  <li><b>注意</b>只有「卸载重装」才会清空应用私有目录（<code>files/exports/</code>、<code>files/converted/</code>、日志与任务记录）。遇到安装问题优先覆盖安装或重新下载，不要直接卸载。</li>
  <li>如果确实要卸载（例如签名冲突），先把重要产物通过页面「分享 / 导出」或复制到 <code>Download</code>。</li>
</ul>

<h3 id="upd-after">更新之后</h3>
<ol class="steps">
  <li>打开「关于」页，看顶部身份卡显示的版本号是不是新版。</li>
  <li>首次启动稍慢是正常现象（要重建缓存、检查配置）。</li>
  <li>如果发现某个入口不见了，可能是该功能被临时下架，不是更新弄丢了；恢复后会自动回来。</li>
  <li>更新后遇到问题：带版本号、操作步骤和日志反馈到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ol>

<h3 id="upd-data">覆盖安装、卸载对数据的影响</h3>
<table>
<thead><tr><th>数据放在哪</th><th>覆盖安装（同签名）</th><th>卸载应用</th></tr></thead>
<tbody>
<tr><td>应用设置、偏好、任务历史、插件配置</td><td>保留</td><td>清空</td></tr>
<tr><td>应用私有目录 <code>Android/data/com.mineways/files/</code>（exports、converted、logs、jobs、plugin_data 等）</td><td>保留</td><td>清空</td></tr>
<tr><td>公共下载目录 <code>Download/MinewaysMobile/</code>（导出 ZIP、网易存档、真实世界地图等）</td><td>保留</td><td>保留（不随卸载删除）</td></tr>
<tr><td>已安装插件（<code>files/plugins/</code>）</td><td>保留</td><td>清空，需要重新导入 zip</td></tr>
</tbody>
</table>
<div class="callout"><b>两条原则</b>：能覆盖安装就别卸载——签名相同的版本直接装新版，设置与任务历史都在；如果确实要卸载（例如必须换签名），先把重要产物从页面「分享 / 导出」到 <code>Download/</code> 或电脑。</div>

<h2 id="install-fail">安装失败与解析包错误</h2>
<p class="lead-inner">安装失败大多不是手机坏了，而是包没下完、空间不够、架构不对或者签名对不上。照着提示逐条排查就行。</p>

<h3 id="ins-table">先看提示</h3>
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

<h3 id="ins-steps">通用排查步骤</h3>
<ol class="steps">
  <li><strong>核对文件大小</strong>到文件管理器看安装包大小，和下载页显示的对不上就是没下完。删掉重下。</li>
  <li><strong>留出空间</strong>安装过程需要额外空间，至少留 1 GB 以上。</li>
  <li><strong>重新下载</strong>换 Wi-Fi / 流量，或按 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败</a> 的办法下载。</li>
  <li><strong>允许安装未知应用</strong>系统设置 → 应用 → 特殊权限 → 安装未知应用，给浏览器或文件管理器放行。</li>
  <li><strong>确认不是旧包</strong>如果之前装过别的渠道的同名应用，先备份数据再卸载旧版。</li>
</ol>

<h3 id="ins-block">被系统拦截</h3>
<ul>
  <li><b>纯净模式 / 安全检测（华为、小米、OPPO、vivo 等）</b>按弹窗提示选择「继续安装」「仍要安装」或临时关闭纯净模式；安装完可以再打开。</li>
  <li><b>Play 保护机制</b>提示「未知开发者」时选择「仍然安装」。</li>
  <li><b>安装按钮点不动</b>检查是否开了护眼 / 悬浮窗遮挡了按钮，关掉悬浮球再点。</li>
  <li><b>企业管控 / 学生模式</b>被系统策略禁止安装应用，需要先解除管控。</li>
</ul>

<h3 id="ins-crash">装上了但闪退</h3>
<ol class="steps">
  <li>彻底退出应用（从最近任务划掉）再打开一次。</li>
  <li>到系统设置 → 应用 → 本应用 → 存储，先「清除缓存」再试（不要点「清除数据」，会清掉偏好与任务历史）。</li>
  <li>更新系统 WebView：部分页面依赖系统网页内核，版本太老会白屏或闪退。</li>
  <li>打开「关于 → 诊断与日志」看最近错误；崩溃会记录到 <code>logs/last-error.txt</code>，下次启动可能弹出来。</li>
  <li>还是闪退：把机型和系统版本、操作步骤、日志发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ol>

<h2 id="uninstall">卸载与清理</h2>
<ol class="steps">
  <li><b>普通卸载</b>桌面图标长按 →「卸载」，或在系统设置 → 应用 → 本应用里卸载；也可以先到「关于 → 快捷入口 → 存储中心」确认占用，留下还需要的数据。</li>
  <li><b>卸载前</b>把需要的产物通过页面「分享 / 导出」存到 <code>Download/</code> 或电脑；<code>Download/MinewaysMobile/</code> 里的文件本来就不受卸载影响。</li>
  <li><b>卸载后</b>应用私有目录、任务历史、日志、插件与数据目录会被系统清空；公共下载目录留下；系统闹钟等由系统回收。</li>
  <li><b>想保留数据重装</b>不用卸载：直接选新版本覆盖安装即可（见上表）。</li>
</ol>
<ul>
  <li><b>降级安装</b>同 <code>id</code> 的旧版本需要卸载新版再装（或按维护者提示强制覆盖）；普通用户不建议降级。</li>
  <li><b>换手机</b>设置不能跨机自动同步：把旧机 <code>Download/MinewaysMobile/</code> 与 <code>files/exports/</code> 里要留的文件复制到新机，再装同一版本。</li>
</ul>

<h2 id="faq-install">安装与更新小问答</h2>
<table>
<thead><tr><th>问题</th><th>回答</th></tr></thead>
<tbody>
<tr><td>更新后版本号没变？</td><td>看「关于 → 概览」顶部身份卡的版本号；如果仍是旧的，可能装错了包或没装成功，按本页「安装失败」排查。</td></tr>
<tr><td>更新后入口少了几个？</td><td>多半是该功能被云端临时收起，不是更新弄丢；恢复后入口自动回来，见 <a href="{p}start/faq.html">常见问题</a>。</td></tr>
<tr><td>能不能不更新？</td><td>提示更新（「更新 全部」）可以直接关掉继续用旧版；只有被标记为强制更新的版本才必须装。</td></tr>
<tr><td>为什么安装包是 200 多 MB？</td><td>包内自带原生内核与离线网页工具（Blockbench、皮肤工作室、视频剪辑等），装好后大部分功能无需联网。</td></tr>
<tr><td>电脑 / 苹果 / 32 位手机能装吗？</td><td>不能。只提供 Android 8.0+ 的 64 位 ARM（arm64-v8a）版本。</td></tr>
</tbody>
</table>

<h2 id="quick-check">安装与更新速查</h2>
<table>
<thead><tr><th>你现在的状态</th><th>该看哪一节</th><th>一句话做法</th></tr></thead>
<tbody>
<tr><td>第一次装</td><td><a href="#require">系统要求</a> → <a href="#install">安装与覆盖</a></td><td>确认 Android 8.0+ / 64 位 ARM；下载约 209 MB 的 APK 点开安装，允许「安装未知应用」。</td></tr>
<tr><td>提示要更新</td><td><a href="#gate">更新闸门</a> → <a href="#howto-update">更新提示与覆盖安装</a></td><td>「更新 全部」可直接关掉继续用旧版；要更新就点下载，同签名直接覆盖，不用卸载。</td></tr>
<tr><td>更新后想回退</td><td><a href="#uninstall">卸载与清理</a></td><td>先备份产物，再卸载后装旧版；普通用户不建议降级。</td></tr>
<tr><td>提示「解析包错误」</td><td><a href="#install-fail">安装失败与解析包错误</a></td><td>先核对大小（约 209 MB）和剩余空间，偏小就删掉重下。</td></tr>
<tr><td>提示「签名不一致」</td><td><a href="#install-fail">安装失败与解析包错误</a></td><td>备份 <code>files/exports/</code> 等产物后卸载旧版再装新版。</td></tr>
<tr><td>装完闪退 / 白屏</td><td><a href="#install-fail">安装失败与解析包错误</a></td><td>划掉重进；更新系统 WebView；仍不行到「关于 → 诊断与日志」取日志反馈。</td></tr>
<tr><td>想卸载 / 换手机</td><td><a href="#uninstall">卸载与清理</a></td><td>公共下载目录不随卸载删除；私有目录与插件会被清空，先分享 / 导出。</td></tr>
</tbody>
</table>

""",
}

PAGES['start/ui.html'] = {
    "title": '界面与导航',
    "desc": 'AshenFlame Foundry 的首页页签、搜索、关于页二级菜单、入口规则与主题。',
    "chain": [
        ['联动入口', '「存档转模型」里点「去导出模型」「预览模型（自动贴图）」会直接跳到对应功能并自动带入数据，不用手动复制文件。'],
        ['统一层入口', '任务中心、消息中心、存储中心只在「关于 → 快捷入口」，页面不会重复放；后台任务进度去「<a href="../local/about/job-center.html">任务中心</a>」看。'],
    ],
    "toc": [('tabs', '底部页签'), ('search', '搜索'), ('about', '关于页'), ('entries', '入口规则'), ('theme', '主题')],
    "html": r"""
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

PAGES['start/probe.html'] = {
    "title": '识别当前功能并看教程',
    "desc": '在浏览器里点一下，识别 App 当前停留的功能页并跳到对应教程；未运行或不在目标页时静默提示。',
    "plain": '这是文档站与 App 联动的入口页：点按钮尝试唤起 App，App 自检当前功能页，满足条件才跳回文档显示对应教程。',
    "toc": [('how', '怎么用'), ('how-it-works', '怎么判断'), ('limits', '限制')],
    "html": r"""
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

PAGES['start/probe-result.html'] = {
    "title": '识别结果 · 对应教程',
    "desc": 'App 自检通过后跳回的回调页：读取功能标识，展示对应教程入口。',
    "plain": '这是协议探测的回调页，只有 App 确认当前停留在目标功能页时才会打开。',
    "toc": [('result', '识别结果'), ('more', '没有识别到')],
    "html": r"""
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

PAGES['start/permissions.html'] = {
    "title": '权限、Shizuku 与兼容性',
    "desc": '相机、通知、悬浮窗、存储、无障碍逐项说明；Shizuku 从零安装与授权（无线调试 / 电脑 ADB）、服务停了怎么办、安全提醒；重新授权排查与系统兼容注意。',
    "plain": '只有用到对应功能才会问你要权限；不给也只影响那几个功能。Shizuku 是给少数高级功能临时借权限的，不装照样能用。',
    "chain": [
        ['授权后能串起来', 'Shizuku 授权后：「<a href="flow-netease.html">网易存档解密</a>」提权扫描 → 导出副本 →「<a href="flow-model.html">存档转模型</a>」；「<a href="../local/model/blender-render.html">Blender 渲染</a>」也才有授权去装环境与渲染。'],
        ['本地播放器', '授权后「<a href="../local/media/local-player.html">本地播放器</a>」能扫全盘的 KGM 音乐。'],
        ['不授权', '其它离线功能照常用，不影响导出与转换。'],
        ['网易存档链', '装好并授权后，用「<a href="flow-netease.html">网易存档解密</a>」提权扫描 → 导出副本 →「<a href="flow-model.html">存档转模型</a>」。'],
        ['渲染链', '「<a href="../local/model/blender-render.html">Blender 渲染</a>」的环境安装与渲染需要 Shizuku，教程见「<a href="t-blender.html">Blender 渲染入门</a>」。'],
        ['音乐链', '授权后「<a href="../local/media/local-player.html">本地播放器</a>」能扫描应用私有目录里的音乐。'],
    ],
    "toc": [('perms', '权限清单'), ('shizuku', 'Shizuku 从零安装与授权'), ('reauthorize', '重新授权与排查'), ('compat', '系统兼容'), ('matrix', '权限与功能对照速查')],
    "html": r"""
<h1>权限、Shizuku 与兼容性</h1>
<p class="lead">所有权限只在用到对应功能时才申请；拒绝后其他功能照常使用。这一页讲清四件事：每个权限用在哪、Shizuku 从零怎么装怎么授权、被拒过怎么重新授权、遇到系统限制怎么办。</p>
<div class="callout"><b>这一页包含</b><ul><li>相机 / 通知 / 悬浮窗 / 存储 / 无障碍分别用在哪 → <a href="#perms">权限清单</a></li><li>哪些功能需要 Shizuku、怎么装怎么启动 → <a href="#shizuku">Shizuku 从零安装与授权</a>（含无线调试与电脑 ADB 两种方式）</li><li>被拒绝过怎么重新授权、哪些提示对应什么原因 → <a href="#reauthorize">重新授权与排查</a></li><li>Android 11 看不到 Android/data、WebView 白屏怎么办 → <a href="#compat">系统兼容</a></li></ul></div>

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

<p>Shizuku 让应用以 ADB 权限执行部分操作。以下功能用到它：<b>网易存档提权扫描、Blender 渲染（安装环境 / 执行渲染）、本地播放器全盘扫描、AstrBot 部署、棱镜玩机的一键锁屏 / 写设置、安全守护自愈</b>。不授权只影响这几个功能，其他功能照常使用。</p>
<div class="callout"><b>三步最快路径</b>：① 装好并启动 Shizuku → ② 回到本应用，在需要它的页面弹窗里点允许 → ③ 只授权一次即可；Shizuku 服务被系统停止后重新启动一次，不用重装。下面是完整步骤。</div>

<h2 id="shizuku">Shizuku 从零安装与授权</h2>
<p class="lead-inner">Shizuku 是一个帮你「临时借 ADB 权限」的工具。只有少数功能需要它，不装完全不影响其他功能。</p>

<h3 id="shz-what">它是什么、哪些功能要用</h3>
<p>安卓对应用访问别的应用目录、系统设置管得很严。Shizuku 通过无线调试或电脑 ADB 启动一个服务，让应用在得到你允许后执行少量高权限操作。需要它的功能：</p>
<ul>
  <li>网易存档提权扫描（访问 <code>Android/data</code> 里的存档）</li>
  <li>Blender 渲染（安装环境、执行渲染）</li>
  <li>本地播放器全盘扫描（找深藏在私有目录里的音频）</li>
  <li>AstrBot 机器人部署</li>
  <li>棱镜玩机的一键锁屏、写设置等</li>
  <li>安全守护的部分自愈操作</li>
</ul>

<h3 id="shz-install">第 1 步 · 安装</h3>
<ol class="steps">
  <li>在应用商店搜索「Shizuku」安装（开发者 RikkaApps），或从官方 GitHub 仓库下载安装。</li>
  <li>安装后打开 Shizuku，按首页提示查看服务状态（通常是「未运行」）。</li>
</ol>

<h3 id="shz-start">第 2 步 · 启动服务</h3>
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

<h3 id="shz-auth">第 3 步 · 回到工具箱授权</h3>
<ol class="steps">
  <li>打开需要 Shizuku 的功能（例如「网易存档解密」），页面会弹出授权请求。</li>
  <li>点允许；如果之前拒绝过，到 Shizuku 应用里的「已授权应用」列表里给本应用打开开关。</li>
  <li>回到功能页重试一次即可。</li>
</ol>

<h3 id="shz-stop">服务停了怎么办</h3>
<ul>
  <li>重启手机、关闭无线调试或系统清理后台后，Shizuku 服务会停止——这是正常现象。</li>
  <li>重新打开 Shizuku 再启动一次（无线调试方式通常几秒就好），不需要重装。</li>
  <li>提示「未授权 / 服务未运行」时，先确认 Shizuku 首页显示「正在运行」，再回应用重试。</li>
</ul>

<h3 id="shz-safe">安全提醒</h3>
<ul>
  <li>只从官方渠道（应用商店或 RikkaApps 官方仓库）安装 Shizuku。</li>
  <li>只给信任的应用授权；不用相关功能时可以直接停止 Shizuku 服务。</li>
  <li>Shizuku 只是借权限，不会替应用上传数据；工具箱的本地功能仍然在手机本地处理。</li>
</ul>

<h2 id="reauthorize">重新授权与排查</h2>
<table>
<thead><tr><th>现象</th><th>原因</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td>权限弹窗点了「拒绝」</td><td>系统记住了拒绝，不会再弹</td><td>系统设置 → 应用 → 本应用 → 权限，把对应权限改成「允许」后重试</td></tr>
<tr><td>应用内提示「未授权 / 服务未运行」</td><td>Shizuku 服务没启动，或本应用没在 Shizuku 的已授权列表里</td><td>先确认 Shizuku 首页显示「正在运行」，再到 Shizuku →「使用中的应用程序」里给本应用打开开关</td></tr>
<tr><td>通知栏一直没有任务进度</td><td>Android 13+ 未授予通知权限，或通知被关闭</td><td>系统设置 → 应用 → 本应用 → 通知，允许通知；拒绝通知不影响任务执行</td></tr>
<tr><td>音乐悬浮条不显示</td><td>没有「显示在其他应用上层」权限</td><td>系统设置 → 应用 → 本应用 → 显示在其他应用上层，允许；或只用声音播放</td></tr>
<tr><td>Android 8 / 9 导出文件没出现在下载目录</td><td>未授存储权限，产物退回应用私有目录</td><td>用页面「分享 / 导出」取出，或按系统提示授存储权限后重导</td></tr>
<tr><td>内置网页工具白屏</td><td>系统 WebView 内核太旧</td><td>应用商店更新「Android System WebView」或 Chrome 再试</td></tr>
</tbody>
</table>
<h2 id="compat">系统兼容</h2>
<ul>
  <li>Android 11+ 限制访问 <code>Android/data</code>：选存档时请用系统选择器，或先用「网易存档解密」的 Shizuku 提权扫描 / 手动指定目录。</li>
  <li>个别机型对 <code>Download</code> 子目录写入有额外提示，按提示授权存储即可。</li>
  <li>内置 WebView 工具（Blockbench、皮肤工作室、剪辑等）依赖系统 WebView；白屏时先更新系统 WebView。</li>
</ul>

<h2 id="matrix">权限与功能对照速查</h2>
<table>
<thead><tr><th>功能 / 场景</th><th>需要的权限或能力</th><th>不给会怎样</th></tr></thead>
<tbody>
<tr><td>AR 实景摆放、动作捕捉</td><td>相机</td><td>无法进入画面采集；可改用图片 / 视频导入</td></tr>
<tr><td>任务中心进度、消息中心、音乐后台</td><td>通知</td><td>任务照常跑，只是没有通知</td></tr>
<tr><td>音乐播放器悬浮条</td><td>悬浮窗（显示在其他应用上层）</td><td>只能纯声音播放</td></tr>
<tr><td>网易存档提权扫描、Blender 渲染、全盘音乐扫描、AstrBot、棱镜玩机、安全守护自愈</td><td>Shizuku</td><td>只影响这几个功能，其他照常</td></tr>
<tr><td>串词工具箱、部分扫描 / 下载</td><td>存储 / 所有文件访问（视系统版本）</td><td>用系统选择器或剪贴板替代；Android 8/9 产物退回私有目录</td></tr>
<tr><td>开源商店、基岩版启动器安装</td><td>安装未知应用</td><td>无法在应用内安装 APK</td></tr>
<tr><td>安全守护</td><td>无障碍 / 通知监听</td><td>无法自动检测与自愈</td></tr>
<tr><td>内置网页工具（Blockbench、皮肤工作室、剪辑等）</td><td>系统 WebView（无需授权）</td><td>版本太旧会白屏，更新 WebView 即可</td></tr>
</tbody>
</table>

""",
}

PAGES['start/storage.html'] = {
    "title": '数据与文件位置',
    "desc": '文件位置地图；找不到导出文件时的三步定位法与产物位置速查；为什么文件管理器里找不到、怎么取出应用私有目录文件；空间不足时按顺序清理与常见占用大户。',
    "plain": '找不到刚导出的文件、或者手机空间不够时，都先来这里：先看结果区写的完整路径，再看公共下载目录，最后看应用私有目录；清空间先清缓存，别乱删。',
    "chain": [
        ['产物接力', '「<a href="flow-convert.html">基岩转 Java</a>」把世界写到 <code>converted/world</code>，点「去导出模型」就带到「存档转模型」接着导出；查具体路径看「<a href="storage.html#find">找不到导出的文件</a>」。'],
        ['清理', '「<a href="../local/about/storage-center.html">存储中心</a>」只清缓存，不动产物；旧 ZIP 与转换结果要自己按目录删。'],
        ['从结果区 / 分享取出', '导出成功点「预览模型（自动贴图）」或「分享结果」；私有目录取文件见「<a href="../local/about/storage-center.html">存储中心</a>」。'],
        ['模型怎么用', '找到 ZIP 后看「<a href="t-import-3d.html">导出之后：预览与使用模型</a>」。'],
        ['先清缓存', '「<a href="../local/about/storage-center.html">存储中心</a>」只清缓存，不动导出产物；空间还是不够再按本页手动删旧 ZIP。'],
        ['占用大户', 'Blender 环境、素材包、旧导出与转换结果占空间最多，删之前确认还要不要。'],
        ['删错了', '重要产物删除后无法找回，先按「<a href="storage.html#find">找不到导出的文件</a>」里的路径确认。'],
    ],
    "toc": [('map', '文件位置地图'), ('clean', '清理与迁移'), ('find', '找不到导出的文件？'), ('freespace', '手机空间不足怎么清理'), ('backup', '备份、迁移与「哪些别删」总表')],
    "html": r"""
<h1>数据与文件位置</h1>
<p class="lead">导出成功却不知道文件在哪、手机空间被谁占了、清理时哪些能删哪些不能删——这一页把「文件地图、找文件、清空间」三件事放在一起，照着查就行。</p>
<div class="callout"><b>这一页包含</b><ul><li>各类产物默认落在哪个目录 → <a href="#map">文件位置地图</a></li><li>找不到导出文件时的三步定位法与逐功能速查表 → <a href="#find">找不到导出的文件？</a></li><li>为什么文件管理器里找不到、怎么取出私有目录里的文件 → <a href="#ff-private">怎么取出应用私有目录里的文件</a></li><li>空间不足时按什么顺序清、哪些千万别删 → <a href="#freespace">手机空间不足怎么清理</a></li></ul></div>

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

<h2 id="find">找不到导出的文件？</h2>
<p class="lead-inner">导出成功但不知道文件在哪，先按这三步找，九成都能找到。</p>

<h3 id="ff-three">三步定位法</h3>
<ol class="steps">
  <li><strong>看结果区</strong>导出 / 转换完成后，页面结果区或弹窗里会写出完整路径（例如「已导出 ZIP：…」）。先照着路径找。</li>
  <li><strong>先看公共下载目录</strong><code>内部存储/Download/MinewaysMobile/</code>，文件管理器里直接可见；不少功能的成品都会放到这里。</li>
  <li><strong>再看应用私有目录</strong><code>Android/data/com.mineways/files/</code> 下的 <code>exports/</code>、<code>converted/</code>、<code>convert/</code> 等。Android 11 以后文件管理器默认进不去，回到功能页面点「分享 / 导出」取出，或到「关于 → 快捷入口 → 存储中心」看占用与路径说明。</li>
</ol>

<h3 id="ff-where">产物位置速查</h3>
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

<h3 id="ff-why">为什么文件管理器里找不到</h3>
<ul>
  <li><b>存在应用私有目录</b>Android 11+ 限制了 <code>Android/data</code> 的访问，普通文件管理器看不到；用应用内分享 / 导出。</li>
  <li><b>文件管理器没刷新</b>下拉刷新，或退出文件管理器重进；部分机型要等几秒才显示新文件。</li>
  <li><b>同名文件被覆盖</b>同一功能的同名产物会覆盖旧的；需要保留就先改名或先复制走。</li>
  <li><b>ZIP 在导出时被关掉了</b>导出选项里 ZIP 开关关闭时只生成 <code>files/exports/</code> 里的原始产物，不生成 ZIP。</li>
  <li><b>找错了目录</b>有些功能写到 <code>Download/</code> 下自己的子目录（如 <code>Download/P3D/</code>），不一定在 <code>Download/MinewaysMobile/</code>。</li>
</ul>

<h3 id="ff-private">怎么取出应用私有目录里的文件</h3>
<ul>
  <li><b>首选页面按钮</b>各功能页的「分享」「导出」「打开输出目录」会通过系统分享 / 文件选择器把文件交给你，可以存到网盘、聊天工具或公共目录。</li>
  <li><b>存储中心</b>看得到各目录占用与说明；清缓存只清缓存目录，不会动导出产物。</li>
  <li><b>系统文件选择器</b>部分机型在「选择目录」界面里允许直接进入 <code>Android/data</code>，可以先把文件复制到 <code>Download</code>。</li>
  <li><b>进阶</b>用 Shizuku 提权后的文件管理器，或电脑 ADB 拉取（适合大文件）；普通用户优先用分享按钮。</li>
</ul>

<h2 id="freespace">手机空间不足怎么清理</h2>
<p class="lead-inner">先别乱删。工具箱的「存储中心」会把缓存和产物分开统计，照着清最安全。</p>

<h3 id="fs-look">先看是谁占了空间</h3>
<ol class="steps">
  <li>打开「关于 → 快捷入口 → 存储中心」。</li>
  <li>等「正在统计…」结束，顶部会显示：本机共占用多少（缓存多少 · 产物与数据多少）、可用空间与总空间。</li>
  <li>下面两块清单分别列出「缓存（可清理）」和「产物与数据（不会清理）」的子目录、文件数和大小。</li>
</ol>

<h3 id="fs-order">按顺序清理</h3>
<ol class="steps">
  <li><strong>先清缓存</strong>点「清理缓存 · 大小」，确认后提示「已释放 X」。清理只作用于缓存目录（图片、音频、临时转换、预览缓存），导出产物和下载文件不会被删。</li>
  <li><strong>再清公共下载目录</strong>到 <code>Download/MinewaysMobile/</code>，把已经导入电脑或不再需要的导出 ZIP、地图、网易存档副本删掉。</li>
  <li><strong>清不用的转换结果</strong><code>files/converted/world/</code> 里的旧转换世界、<code>files/exports/</code> 里的旧 OBJ / 贴图，可以重新导出，不需要长期留。</li>
  <li><strong>清下载的素材</strong>音乐缓存、素材包、Blender 环境等，不用了就在对应页面或存储中心说明的目录里删。</li>
  <li><strong>重新扫描</strong>回到存储中心点「重新扫描」看还剩多少。</li>
</ol>

<h3 id="fs-big">常见占用大户</h3>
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

<h3 id="fs-safe">哪些能删、哪些别删</h3>
<ul>
  <li><b>放心删</b>缓存目录、<code>Download/MinewaysMobile/</code> 里已备份的成品、旧转换结果、旧导出。</li>
  <li><b>别乱删</b><code>files/world/world</code>（当前工作世界，删了要重新选存档）、<code>files/jobs/jobs.json</code>（任务历史，删了记录清空）、<code>files/logs/</code>（反馈问题时有用）。</li>
  <li><b>删之前确认</b>原存档还在不在；成品有没有复制到电脑或网盘。</li>
</ul>

<h3 id="fs-move">把文件转移出去</h3>
<ul>
  <li>大文件优先转到电脑：用数据线拷贝 <code>Download/MinewaysMobile/</code>；私有目录里的用页面「分享」发到聊天工具或网盘。</li>
  <li>转移完再回存储中心确认占用下降；缓存会按需重新生成，不影响使用。</li>
</ul>

<h2 id="backup">备份、迁移与「哪些别删」总表</h2>
<table>
<thead><tr><th>想做的事</th><th>动哪里</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td>换手机带走成品</td><td><code>Download/MinewaysMobile/</code> 与 <code>files/exports/</code></td><td>用数据线 / 网盘 / 聊天工具把这两处复制到新机；应用设置随系统备份，不跨机自动同步</td></tr>
<tr><td>只想留模型</td><td><code>Download/MinewaysMobile/</code> 里的 ZIP</td><td>ZIP 已含 OBJ / MTL / 贴图，私有目录的原始产物可清</td></tr>
<tr><td>反馈问题前</td><td><code>files/logs/</code></td><td>先别清日志，到「关于 → 诊断 → 日志记录」复制全量日志</td></tr>
<tr><td>重新选存档前</td><td><code>files/world/world</code></td><td>当前工作世界，删了要重新选存档</td></tr>
<tr><td>清缓存</td><td>缓存目录</td><td>存储中心「清理缓存 · 大小」，不影响导出产物与下载文件</td></tr>
<tr><td>清旧转换结果</td><td><code>files/converted/world/</code>、<code>files/exports/</code></td><td>可重新导出，不需要长期留；删前确认原存档还在</td></tr>
</tbody>
</table>

""",
}

PAGES['start/t-find-save.html'] = {
    "title": '存档目录怎么选',
    "desc": '找不到 level.dat？分不清 Java、基岩和网易存档？这一页教你把目录选对。',
    "plain": '选存档其实就是找到那个「装世界的文件夹」。记住一个标志：里面有一个叫 level.dat 的文件，选到有它的那一层就对了。',
    "chain": [
        ['选对之后', '选到含 <code>level.dat</code> 的那一层：Java 版（有 <code>region/</code>）直接「<a href="flow-model.html">存档转模型</a>」；基岩版（有 <code>db/</code>）先「<a href="flow-convert.html">基岩转 Java</a>」。'],
        ['看不到 Android/data', '用「<a href="flow-netease.html">网易存档解密</a>」的 Shizuku 提权扫描，或把存档复制到 <code>Download/</code> 再选。'],
    ],
    "toc": [('rule', '一句口诀'), ('where', '存档通常在哪'), ('steps', '选择器怎么点'), ('msg', '提示对照'), ('zip', '存档是压缩包怎么办')],
    "html": r"""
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

PAGES['start/flow-model.html'] = {
    "title": '存档转模型：把游戏里的房子变成 3D 模型',
    "desc": 'Java 版存档导出成带贴图 OBJ 的完整教程：选存档、框范围、选项、导出、检查结果与卡住怎么办。',
    "plain": '「存档转模型」说白了就是：把你在《我的世界》里盖的房子、挖的地形，打包成一个 3D 模型文件（OBJ）。有了它，就能在 Blender、Prisma3D 这类软件里打开、做动画，甚至拿去 3D 打印。',
    "chain": [
        ['转格式 → 导出', '基岩存档先在「<a href="flow-convert.html">基岩 → Java 转换</a>」转好，点「去导出模型」自动带入；网易存档先在「<a href="flow-netease.html">网易存档解密</a>」导出副本。'],
        ['导出 → 预览 / 动画 / 编辑', '点「预览模型（自动贴图）」进「<a href="t-import-3d.html">3D 预览与使用</a>」；做动画打开「适配 Prisma3D」，见「<a href="t-prisma.html">Prisma3D 动画</a>」。'],
        ['导出 → 自定义材质', '想换掉方块外观，先按「<a href="t-pack.html">材质包互转与自定义材质</a>」转好资源包，再在导出选项里选中它。'],
    ],
    "toc": [('what', '这篇教程做什么'), ('ready', '开始前准备'), ('steps', '一步一步做'), ('check', '检查做对了没'), ('trouble', '卡住了？'), ('next', '下一步')],
    "html": r"""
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

PAGES['start/flow-convert.html'] = {
    "title": '基岩转 Java：把基岩版存档翻译成 Java 版',
    "desc": '把基岩版世界用内置转换器转成 Java 版，再「去导出模型」直接导出 OBJ 的完整教程与卡住怎么办。',
    "plain": '「基岩版」和「Java 版」是《我的世界》两种不同的存档格式，可以理解成两种方言。导出模型的内核只听得懂 Java 版，所以基岩版存档要先在这里「翻译」一遍，转完就能直接导出模型。',
    "chain": [
        ['转完直接导出', '「去导出模型」把 <code>converted/world</code> 自动带入「<a href="flow-model.html">存档转模型</a>」，接着框范围、点「开始导出 OBJ」即可。'],
        ['结果被覆盖', '<code>converted/world</code> 每次转换都会替换成最新结果；要留旧结果先复制出去，见「<a href="storage.html#find">找不到导出的文件</a>」。'],
        ['任务进度', '转换在后台跑，进度和取消都在「<a href="../local/about/job-center.html">任务中心</a>」。'],
    ],
    "toc": [('what', '这篇教程做什么'), ('ready', '开始前准备'), ('steps', '一步一步做'), ('check', '检查做对了没'), ('trouble', '卡住了？'), ('next', '下一步')],
    "html": r"""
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

PAGES['start/flow-netease.html'] = {
    "title": '网易存档：解密后再导出',
    "desc": '扫描网易版加密存档、解密导出副本、自动设为当前存档，再导出 OBJ 的完整教程与卡住怎么办。',
    "plain": '网易版存档是加了密的，直接打不开。这一步相当于用工具把存档复制一份「能读的副本」出来，原存档不动；之后拿这份副本去导出模型。',
    "chain": [
        ['解密 → 导出', '导出副本后应用已自动设为当前存档：切到「<a href="flow-model.html">存档转模型</a>」直接点「开始导出 OBJ」。'],
        ['扫不到', '用 Shizuku 提权（见「<a href="permissions.html#shizuku">Shizuku 从零安装</a>」）或「手动指定存档文件夹」；两者都在这页里。'],
        ['导出后', '预览与电脑打开见「<a href="t-import-3d.html">导出之后：预览与使用模型</a>」。'],
    ],
    "toc": [('what', '这篇教程做什么'), ('ready', '开始前准备'), ('steps', '一步一步做'), ('check', '检查做对了没'), ('trouble', '卡住了？'), ('next', '下一步')],
    "html": r"""
<h1>网易存档：解密后再导出</h1>
<p class="lead">网易版存档是加密的。先在「网易存档解密」里扫出来、导出成普通存档副本，应用会自动把它设为当前存档，切回「存档转模型」直接导出就行。</p>

<h2 id="what">这篇教程做什么</h2>
<p>扫描本机网易版《我的世界》的存档，把加密的存档复制一份并解密到 <code>Download/MinewaysMobile/网易存档/</code>，同时自动设为「存档转模型」的当前存档。原存档只读不改。</p>

<h2 id="ready">开始前准备</h2>
<ul>
  <li>手机上装有网易版《我的世界》，并且里面有你想要的存档。</li>
  <li>建议装好 <a href="{p}start/permissions.html#shizuku">Shizuku</a>（可选）：Android 11 以后系统会隔离 <code>Android/data</code>，普通扫描扫不到时要用「Shizuku 提权扫描」。</li>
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
<p>完整说明见功能页：<a href="{p}local/world/netease-decrypt.html">网易存档解密</a>；系统冲突看 <a href="{p}start/permissions.html#shizuku">Shizuku 从零安装</a>。</p>

<h2 id="next">下一步</h2>
<ul>
  <li>继续导出模型：<a href="{p}start/flow-model.html">存档转模型（Java 版）</a>。</li>
  <li>导出之后怎么用：<a href="{p}start/t-import-3d.html">导出之后：预览与使用模型</a>。</li>
</ul>
""",
}

PAGES['start/t-import-3d.html'] = {
    "title": '导出之后：预览与使用模型',
    "desc": '导出得到的 ZIP 怎么在手机上预览、在 Prisma3D / Blockbench / Blender 打开，贴图丢了怎么办，模型太大卡顿怎么处理。',
    "plain": '导出的 OBJ 是模型的「形状」，MTL 是「用什么材质」，tex 文件夹是「贴图图片」。三样要放在同一个文件夹里，少一样模型就会变白或者没颜色。',
    "chain": [
        ['导出 → 预览', '导出成功页点「预览模型（自动贴图）」直接进 3D 预览；也能在「<a href="../local/model/3d-preview.html">3D 预览</a>」里选 ZIP。'],
        ['模型 → 动画 / 渲染 / 编辑', '做动画看「<a href="t-prisma.html">Prisma3D</a>」，手机渲染看「<a href="t-blender.html">Blender 渲染入门</a>」，改模型用「<a href="../local/model/blockbench.html">Blockbench</a>」。'],
        ['换材质再导出', '颜色不对时按「<a href="t-pack.html">材质包互转与自定义材质</a>」重新导出一次。'],
    ],
    "toc": [('what', '拿到的是什么'), ('unzip', '第一步：先解压'), ('phone', '手机上怎么看、怎么用'), ('pc', '电脑上打开（Blender 等）'), ('texture', '贴图丢了怎么办'), ('slow', '模型太大 / 打开很卡'), ('next', '下一步')],
    "html": r"""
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

PAGES['start/t-pack.html'] = {
    "title": '材质包互转与自定义材质：用自己的材质导出模型',
    "desc": '把基岩版材质包转成 Java 版，再在「存档转模型 → 导出选项 → 材质与纹理」里选中它，导出就带上自己的材质；也讲了 Java 转基岩的反方向。',
    "plain": '材质包就是替换方块外观的「皮肤包」。导出模型时想用自己喜欢的材质，先把材质包转成 Java 版，再在导出选项里选中它就行。',
    "chain": [
        ['材质包 → 导出模型', '转好的 Java 资源包在「存档转模型 → 导出选项 → 材质与纹理 → 选择资源包(.zip)」里选中，导出就带上你的材质。'],
        ['反方向', 'Java 材质包要放进基岩游戏，用「<a href="../local/media/java-pack-to-bedrock.html">Java 材质包转基岩</a>」。'],
        ['模型后续', '导出完成看「<a href="t-import-3d.html">导出之后：预览与使用模型</a>」。'],
    ],
    "toc": [('what', '这篇教程做什么'), ('ready', '开始前准备'), ('tojava', '第一步：基岩材质包转 Java'), ('use', '第二步：导出时用上它'), ('check', '检查做对了没'), ('trouble', '卡住了？'), ('back', '反方向：Java 转基岩'), ('next', '下一步')],
    "html": r"""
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

PAGES['start/t-png2model.html'] = {
    "title": '图片转模型：把像素画变成 3D 方块模型',
    "desc": '选一张 PNG 像素图，前景像素立成立方体、同色相邻自动合并，输出 .bbmodel / .obj / .mtl / .png 到 Download/MinewaysMobile/png转模型/。',
    "plain": '像素画里每个像素其实就是一个方块。这个功能把图里每个像素立起来变成立体方块，同色的连成一片，得到一个真的 3D 模型，还能用 Blockbench 打开继续改。',
    "chain": [
        ['模型 → 预览 / Blockbench', '产物在 <code>Download/MinewaysMobile/png转模型/</code>，OBJ 用「<a href="../local/model/3d-preview.html">3D 预览</a>」看，bbmodel 用「<a href="../local/model/blockbench.html">Blockbench</a>」继续改。'],
        ['模型 → 其他格式', '需要 GLB、STL 时用「<a href="../local/media/format-convert.html">格式转换</a>」再转一次。'],
        ['模型 → 动画', '做好后用「<a href="t-prisma.html">Prisma3D 动画</a>」让它动起来。'],
    ],
    "toc": [('what', '这篇教程做什么'), ('ready', '先准备图片'), ('steps', '四步转换'), ('use', '产物怎么用'), ('check', '检查做对了没'), ('trouble', '卡住了？'), ('next', '下一步')],
    "html": r"""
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

PAGES['start/t-prisma.html'] = {
    "title": 'Prisma3D 动画：适配导出与工程转模型',
    "desc": '两条路线：把存档导出的模型拿进 Prisma3D 做动画（导出前先开「适配 Prisma3D」）；或用 P3D 工程工具把 .prisma 工程转成 OBJ / Blockbench。',
    "plain": 'Prisma3D 是手机上做 3D 动画的软件。两条路线：① 存档导出的模型要放进 Prisma3D，导出前先打开「适配 Prisma3D」，不然会过曝发白；② Prisma3D 的工程文件能用「P3D 工程工具」转成 OBJ 或 Blockbench 文件。',
    "chain": [
        ['存档 → Prisma3D', '「存档转模型」打开「适配 Prisma3D」导出 → 解压 ZIP → 在 Prisma3D 里导入 OBJ；否则模型发白过曝。'],
        ['Prisma3D → 其它软件', '「<a href="../local/world/p3d-tools.html">P3D 工程工具</a>」把 <code>.prisma</code> 转成 OBJ（含贴图）或 Blockbench 的 <code>.bbmodel</code>，再去 Blender 等软件里用。'],
        ['图片也能做动画', '先用「<a href="t-png2model.html">图片转模型</a>」把像素画变成 OBJ，再导入 Prisma3D。'],
    ],
    "toc": [('what', '两条路线'), ('a', '路线一：存档模型 → Prisma3D'), ('b', '路线二：Prisma3D 工程 → OBJ / Blockbench'), ('check', '检查做对了没'), ('trouble', '卡住了？'), ('next', '下一步')],
    "html": r"""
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

PAGES['start/t-plaza.html'] = {
    "title": '资源广场：找资源、下载限额与用上',
    "desc": '资源广场怎么逛、详情页看什么、下载与预览限额怎么算、下载完的文件在哪和怎么用。',
    "plain": '资源广场是官方整理好的资源商店，分地图、人物、纹理、通用四类。这一页讲清三件事：怎么找到想要的、下载和预览的次数限制怎么算、下完之后文件在哪、怎么用起来。',
    "chain": [
        ['地图 → 模型', '下载的地图解压后找到含 <code>level.dat</code> 的那一层，用「<a href="flow-model.html">存档转模型</a>」导出；基岩版先「<a href="flow-convert.html">转 Java</a>」。'],
        ['模型 / 纹理 → 继续用', 'OBJ 用「<a href="../local/model/3d-preview.html">3D 预览</a>」；材质包配合「<a href="t-pack.html">材质包互转与自定义材质</a>」导出自己的模型。'],
        ['自己也要上架', '按「<a href="../advanced/publish-resource.html">上架资源</a>」投稿。'],
    ],
    "toc": [('what', '资源广场是什么'), ('find', '怎么找'), ('detail', '下载前先看详情'), ('limit', '下载与预览限额（重要）'), ('files', '下载后：文件在哪、怎么用'), ('trouble', '卡住了？'), ('next', '下一步')],
    "html": r"""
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
  <li><b>文件大小</b>对照手机剩余空间（见 <a href="{p}start/storage.html#freespace">空间不足</a>）。</li>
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

PAGES['start/t-blender.html'] = {
    "title": 'Blender 渲染入门：在手机上跑 Blender',
    "desc": '需要 Shizuku；安装渲染环境、选工程、选引擎与分辨率、预检、开始渲染与导出产物，附参数怎么选。',
    "plain": '这个功能是在手机里装一套真的 Blender，把 .blend 工程渲染成图片或视频。第一次用按六步走：授权 → 装环境 → 选工程 → 设参数 → 自检 → 渲染。',
    "chain": [
        ['模型从哪来', '「<a href="flow-model.html">存档转模型</a>」导出的 OBJ、「<a href="t-png2model.html">图片转模型</a>」的 OBJ，或「<a href="t-prisma.html">P3D 工程转出的 OBJ</a>」都能当渲染素材。'],
        ['渲染产物', 'PNG 序列用「序列 → MP4（硬编）」合成视频；要分享到相册用页面的产物/分享入口。'],
        ['失败找谁', '「查看上次崩溃」「复制运行日志」后，按「<a href="../errors/media.html">音视频与渲染报错</a>」对照，或直接反馈。'],
    ],
    "toc": [('what', '这篇教程做什么'), ('ready', '开始前准备'), ('steps', '六步走完'), ('params', '参数怎么选（小白版）'), ('check', '检查做对了没'), ('trouble', '卡住了？'), ('next', '下一步')],
    "html": r"""
<h1>Blender 渲染入门：在手机上跑 Blender</h1>
<p class="lead">在手机本地跑完整 Blender，把 <code>.blend</code> 工程渲染成静帧或视频。第一次用先按这一页的六步走。</p>

<h2 id="what">这篇教程做什么</h2>
<ul>
  <li>在手机里装 Blender 的渲染环境（运行时下载，不进安装包）。</li>
  <li>选一个 <code>.blend</code> 工程或工程文件夹，用 Cycles / EEVEE / Workbench 渲染出图或视频。</li>
</ul>

<h2 id="ready">开始前准备</h2>
<ul>
  <li><b>Shizuku</b>必须安装并运行、给本应用授权（原生程序不能放在应用私有目录）。不会装的看 <a href="{p}start/permissions.html#shizuku">Shizuku 从零安装</a>。</li>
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

PAGES['start/t-slow-download.html'] = {
    "title": '下载慢与 GitHub 访问不了',
    "desc": '安装包与更新下载慢、资源广场限次、Blender 大文件、开源商店限流、在线工具站内下载的处理；GitHub 打不开时用镜像 / 改 DNS / jsDelivr，以及哪些功能不受影响。',
    "plain": '90% 的下载慢是安装包走了 GitHub 直链被限速；换成镜像链接或用多线程下载器即可。GitHub 打不开也不影响离线功能和启动。',
    "chain": [
        ['下载完接着用', '安装包覆盖安装后，按「<a href="quickstart.html">5 分钟上手</a>」跑一次导出，确认环境正常。'],
        ['资源广场限次', '资源广场的下载与预览是分开计数的（默认每 60 分钟 3 次 / 10 次），规则见「<a href="t-plaza.html">资源广场：找资源到用上</a>」。'],
        ['失败反馈', '看「<a href="../local/system/log-diagnosis.html">日志诊断</a>」取日志，或到「<a href="../errors/network.html">网络与在线功能报错</a>」按现象查。'],
        ['离线功能照常用', '导出、转换、建模、修图、剪辑、本地播放器都不依赖 GitHub；只有下载安装包与在线目录需要换线路。'],
        ['下载走镜像', '安装包镜像直链在「<a href="t-slow-download.html">下载慢 / 下载失败</a>」里，能点、能复制。'],
        ['投稿不用 GitHub', '投稿资源、推荐网站直接发邮件，见「<a href="../advanced/publish-resource.html">上架资源</a>」与「<a href="../advanced/publish-resource.html#site">推荐收录在线网站</a>」。'],
    ],
    "toc": [('apk', '一、安装包 / 更新下载慢（最常见）'), ('why', '为什么这几步有用'), ('plaza', '二、资源广场：下载慢 / 被限次'), ('big', '三、Blender 环境等大文件'), ('store', '四、开源商店 / GitHub 文件'), ('site', '五、在线工具站内下载'), ('still', '六、试完还不行'), ('github', 'GitHub 访问不了怎么办'), ('dl-faq', '下载与 GitHub 常见误区')],
    "html": r"""
<h1>下载慢与 GitHub 访问不了</h1>
<p class="lead">先看你下的是哪一类：安装包 / 更新 / 资源广场 / 大文件，还是浏览器里 GitHub 打不开。90% 的情况是「安装包 / 更新」走 GitHub 直链被限速——下面第一条就给完整的镜像链接，照着复制粘贴即可；GitHub 打不开的处理在页面后半。</p>
<h2 id="apk">一、安装包 / 更新下载慢（最常见）</h2>
<p>更新弹窗里的「前往下载更新」会用系统浏览器打开 GitHub 直链。直连慢时，把链接换成镜像地址，或者用多线程下载器抓镜像地址。</p>
<h3>1. 直接复制下面的链接（以 5.83 为例）</h3>
<ul class="dl-links">
  <li><div class="dl-head"><span class="dl-name">镜像 1（优先）</span><a class="btn primary sm" href="https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.83/AshenFlameFoundry-5.83.apk" target="_blank" rel="noopener">直接下载</a></div><code>https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.83/AshenFlameFoundry-5.83.apk</code></li>
  <li><div class="dl-head"><span class="dl-name">镜像 2（备选）</span><a class="btn sm" href="https://ghproxy.net/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.83/AshenFlameFoundry-5.83.apk" target="_blank" rel="noopener">直接下载</a></div><code>https://ghproxy.net/https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.83/AshenFlameFoundry-5.83.apk</code></li>
  <li><div class="dl-head"><span class="dl-name">GitHub 直连（原链接）</span><a class="btn sm" href="https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.83/AshenFlameFoundry-5.83.apk" target="_blank" rel="noopener">直接下载</a></div><code>https://github.com/151shi23/AshenFlameFoundry/releases/download/v5.83/AshenFlameFoundry-5.83.apk</code></li>
</ul>
<p class="note">镜像规则就是「前缀 + 原链接」。以后出了新版本，把链接里的 <code>v5.83</code> 和 <code>AshenFlameFoundry-5.83.apk</code> 换成新版本号即可；也可以在 Release 页面复制新版链接后再加前缀。</p>

<h3>2. 用镜像链接下载</h3>
<ol class="steps">
  <li><strong>长按复制「镜像 1」的整段链接</strong>，粘到手机浏览器地址栏打开。能直接下就开始下；浏览器打不开页面时，看 <a href="{p}start/t-slow-download.html#github">GitHub 访问不了</a>。</li>
  <li><strong>浏览器单线程慢 → 换下载器</strong>装一个支持多线程与断点续传的下载器（ADM、1DM、迅雷等），新建下载 → 粘贴镜像 1 的链接 → 线程数调到 8～16。</li>
  <li><strong>断了不用从头来</strong>镜像支持断点续传（HTTP Range），下载器里点「继续」会从断点接着下；浏览器下载失败则删掉重新开始。</li>
  <li><strong>下完核对大小</strong>文件应约 <b>209 MB</b>。偏小就是没下完，删掉重下。</li>
  <li><strong>覆盖安装</strong>点开 APK 直接安装。与旧版同签名，不用卸载，数据不丢。</li>
</ol>
<div class="callout"><b>5.83 安装包校验值</b><br>大小：<code>209 MB</code>　SHA256：<code>54d3d7be6a7861c95fc85df2fb9b4acb1fb5cb8c64140c6619220e31a6d21a79</code><br>用 MT 管理器 / 文件管理器长按文件看大小；MT 管理器还能点「文件校验 → SHA256」比对，一致说明文件完整。</div>

<h3>3. 对照处理</h3>
<div class="table-wrap"><table>
<thead><tr><th>你遇到的情况</th><th>直接这样做</th></tr></thead>
<tbody>
<tr><td>浏览器里进度一直是 0 / 几 KB 每秒</td><td>换成镜像 1 的链接；或把链接交给多线程下载器</td></tr>
<tr><td>下到一半断了</td><td>下载器里点继续（断点续传）；浏览器则重下镜像 1</td></tr>
<tr><td>下完提示「解析包错误」</td><td>看大小是否 209 MB；偏小删掉重下。仍不行见 <a href="{p}start/install.html#install-fail">安装失败</a></td></tr>
<tr><td>镜像 1 也慢</td><td>换镜像 2；或切 Wi‑Fi / 流量后再试；隔几分钟重试</td></tr>
<tr><td>手机空间不够</td><td>先清出 1 GB 以上空间（见 <a href="{p}start/storage.html#freespace">空间不足</a>），安装包 + 解压安装约需 500 MB</td></tr>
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

<h2 id="github">GitHub 访问不了怎么办</h2>
<p class="lead-inner">打不开 GitHub 不影响离线功能，也不影响应用启动。真正需要处理的只有两件事：下载安装包、在浏览器里看 GitHub 页面。</p>

<h3 id="gh-what">先确认：哪件事做不了</h3>
<div class="table-wrap"><table>
<thead><tr><th>你想做的事</th><th>要处理吗</th><th>直接这样做</th></tr></thead>
<tbody>
<tr><td>下载 / 更新安装包</td><td><b>要</b></td><td>用镜像链接下载，见本页上面「一、安装包 / 更新下载慢」</td></tr>
<tr><td>看更新说明、公告</td><td>不用</td><td>应用内照常显示；失败时用缓存或仓库里的静态配置兜底</td></tr>
<tr><td>逛资源广场</td><td>不用</td><td>目录有镜像与快照兜底，下载会自动在直连和镜像间切换</td></tr>
<tr><td>开源商店</td><td>偶尔</td><td>接口限流时换网络；或在浏览器打开项目 Releases 页下载</td></tr>
<tr><td>投稿资源、推荐网站、提 Issue</td><td>不用</td><td>直接发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a></td></tr>
</tbody>
</table></div>

<h3 id="gh-browser">二、浏览器打不开 GitHub 页面</h3>
<ol class="steps">
  <li><strong>换网络</strong>Wi‑Fi 和流量互换试一次，很多地区换一个就能打开。</li>
  <li><strong>重置网络</strong>开飞行模式 10 秒再关；或换一个浏览器。</li>
  <li><strong>改私人 DNS（可选）</strong>系统设置 → 网络和互联网 → 私人 DNS，填 <code>dns.alidns.com</code> 或 <code>dot.pub</code>；不行改回「自动」。（Android 9 以上才有，路径各品牌略有差异。）</li>
  <li><strong>用镜像打开网页</strong>在地址前加 <code>https://gh-proxy.com/</code>，例如 <code>https://gh-proxy.com/https://github.com/151shi23/AshenFlameFoundry</code>。</li>
  <li><strong>仓库里的文本文件</strong>用 jsDelivr，例如 <code>https://cdn.jsdelivr.net/gh/151shi23/AshenFlameFoundry@main/policy.json</code>（只适合仓库文件，Release 附件不能用）。</li>
</ol>

<h3 id="gh-affect">三、哪些功能不受影响</h3>
<ul>
  <li>启动时的更新检查：会依次尝试 GitHub 接口、仓库 policy.json 和镜像，全部失败按放行处理，照常进。</li>
  <li>公告、更新说明：失败时用上次缓存。</li>
  <li>资源广场：有镜像地址与上一份完整快照兜底。</li>
  <li>所有离线功能：导出、转换、建模、预览、修图、剪辑、本地播放器等，完全不需要 GitHub。</li>
</ul>

<h3 id="gh-dont">四、不要做的事</h3>
<ul>
  <li>不要安装来路不明的「加速器」「破解工具」。</li>
  <li>不要为了访问 GitHub 关闭系统安全校验或改 hosts（需要 root，很快失效）。</li>
  <li>不要因为更新检查失败就卸载重装——检查失败会自动放行，应用照常能用。</li>
</ul>

<h3 id="gh-still">五、还是不行</h3>
<ul>
  <li>把「你要打开哪个链接、什么提示、截图」发到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
  <li>到 <a href="https://www.douyin.com/search/32811719925" target="_blank" rel="noopener">抖音主页</a> 看开发进度与新版本演示，也可以直接留言。</li>
</ul>

<h2 id="dl-faq">下载与 GitHub 常见误区</h2>
<table>
<thead><tr><th>说法</th><th>实际</th></tr></thead>
<tbody>
<tr><td>「换 Wi-Fi 或流量就能重置资源广场次数」</td><td>没用：计数按「同一设备」和「同一公网 IP」各算一份，窗口到了自动恢复</td></tr>
<tr><td>「GitHub 打不开就是手机坏了」</td><td>不是：离线功能完全不受影响，启动时更新检查失败也会放行</td></tr>
<tr><td>「jsDelivr 能下 Release 附件」</td><td>不能：jsDelivr 只适合仓库里的文本文件（如 <code>policy.json</code>）</td></tr>
<tr><td>「下载失败就卸载重装」</td><td>不要：卸载会清掉私有目录与任务历史；先换链接 / 换网络重试</td></tr>
<tr><td>「用加速器 / 改 hosts 更快」</td><td>不建议：来路不明的加速器有风险；改 hosts 需 root 且很快失效</td></tr>
</tbody>
</table>

""",
}

PAGES['start/glossary.html'] = {
    "title": '术语表',
    "desc": '文档里常见名词的通俗解释：存档、level.dat、region、db、OBJ、材质包、Shizuku、arm64、任务中心等。',
    "chain": [
        ['术语串起来', '存档 → 转 Java（基岩版）→ OBJ / MTL / 贴图 → 3D 预览 → 动画 / 渲染；每一步对应一篇核心教程。'],
        ['按词找教程', '「存档转模型」「基岩转 Java」「网易存档解密」是三条主路线，见「<a href="index.html">教程首页</a>」。'],
    ],
    "toc": [('names', '功能名说人话'), ('save', '存档相关'), ('model', '模型与文件'), ('system', '手机与系统'), ('app', '工具箱里的说法')],
    "html": r"""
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

PAGES['start/faq.html'] = {
    "title": '常见问题',
    "desc": '新手最常问的问题：收费吗、要联网吗、会不会改存档、支持什么设备、怎么反馈问题。',
    "chain": [
        ['按问题找教程', '下载慢 / GitHub / 装不上 →「<a href="t-slow-download.html">常见麻烦</a>」；具体报错 →「<a href="../errors/index.html">故障排查</a>」；功能不见了 → 本页云端关闭那条。'],
        ['从入门到熟练', '看「<a href="index.html">教程首页</a>」按入门 → 配置 → 核心教程顺序走。'],
    ],
    "toc": [('basic', '基础'), ('use', '使用'), ('data', '文件与数据'), ('feedback', '问题与反馈')],
    "html": r"""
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
<p>一般只是提示，可以直接关掉继续用旧版；只有开发者标记为强制更新时才会拦截启动。详见 <a href="{p}start/install.html#howto-update">更新提示与覆盖安装</a>。</p>
<h3>下载很慢 / 打不开 GitHub 怎么办？</h3>
<p>看 <a href="{p}start/t-slow-download.html">下载慢 / 下载失败怎么办</a> 和 <a href="{p}start/t-slow-download.html#github">GitHub 访问不了怎么办</a>。离线功能不受影响。</p>
<h3>安装失败 / 找不到导出的文件 / 空间不足？</h3>
<p>分别看 <a href="{p}start/install.html#install-fail">安装失败与解析包错误</a>、<a href="{p}start/storage.html#find">找不到导出的文件</a>、<a href="{p}start/storage.html#freespace">手机空间不足怎么清理</a>。</p>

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
<p>邮箱 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>；也可以到 <a href="{p}contribute/credits.html#contact">联系与反馈</a> 看其他渠道。</p>
""",
}

PAGES['advanced/publish-resource.html'] = {
    "title": '上架资源与推荐收录',
    "desc": '把地图、模型、材质、附加包、皮肤上架到资源广场（Issue 投稿或自己提 PR），以及把好用的在线网站推荐进工具箱收录清单：材料、步骤、发布约束、被拒原因。',
    "plain": '资源广场的资源和在线工具清单都不在安装包里：上架资源是把文件传进独立仓库并登记一条；推荐网站是发邮件让维护者加进在线工具列表。',
    "toc": [('choice', '先选：上架资源还是推荐网站'), ('what', '先搞清楚资源放在哪'), ('prepare', '准备材料'), ('submit', '方式一：投稿 Issue（最简单）'), ('pr', '方式二：自己提 PR（适合批量或频繁更新）'), ('rules', '发布约束'), ('update', '更新已有资源'), ('reject', '常见被拒原因'), ('site', '推荐收录在线网站'), ('pub-checklist', '投稿前检查表')],
    "html": r"""
<h1>上架资源与推荐收录</h1>
<p class="lead">这一页面向资源作者与站长：把你做的地图 / 模型 / 材质 / 皮肤上架到资源广场，或者把好用的在线网站推荐进工具箱收录清单。资源广场里的资源不放在应用安装包里，而是放在一个独立的公开仓库——客户端启动后拉取目录，校验通过才显示，所以「上架资源」= 把文件传到那个仓库、再在目录里登记一条。</p>
<h2 id="choice">先选：上架资源还是推荐网站</h2>
<p>两条路都通过同一套审核，但交付的东西不一样：</p>
<table>
<thead><tr><th>对比</th><th>上架资源（资源广场）</th><th>推荐收录网站（在线工具）</th></tr></thead>
<tbody>
<tr><td>放什么</td><td>地图、模型、材质、附加包、皮肤等文件</td><td>别人做好的网页工具 / 网站链接</td></tr>
<tr><td>放在哪</td><td>独立资源仓库 <code>MinewaysMobile-Resources</code> 的 Release + 目录 JSON</td><td>应用内在线工具清单（维护者统一维护）</td></tr>
<tr><td>怎么提交</td><td>资源广场「投稿」Issue 模板，或自己提 PR</td><td>邮件主题「网站收录推荐」或主仓库 Issue</td></tr>
<tr><td>要准备什么</td><td>压缩包、封面、许可、sha256、分类、作者</td><td>网站名称、https 网址、一句话功能、分类、是否要登录</td></tr>
<tr><td>审核</td><td>维护者审核（或 CI 校验 + 人工合并 PR）</td><td>维护者试用后决定是否收录</td></tr>
</tbody>
</table>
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
<tr><td>资源压缩包</td><td>上传到 Release 的资产；文件名不能含 <code>/</code>、<code>\</code>、<code>..</code>，不超过 180 个字符，可用字母、数字、<code>.</code> <code>_</code> <code>(</code> <code>)</code> <code>-</code>、中文和空格。</td></tr>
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

<h2 id="site">推荐收录在线网站</h2>
<p class="lead-inner">工具箱的「在线工具」是一份人工挑选的网站清单：点开在内置浏览器里打开，不需要安装。清单由维护者统一维护，你只需要把好网站推荐过来。</p>

<h3 id="site-what">在线工具从哪来</h3>
<ul>
  <li>一部分是<b>内置</b>在应用里的站点，安装后就有。</li>
  <li>另一部分由维护者<b>后续补充</b>，应用联网时会自动拿到最新清单，不用更新安装包。</li>
  <li>目前收录 132 个站点，分成 11 类：皮肤、模型、材质、像素画、音乐、自制工具站、建筑规划、命令数据、服务器、免版权素材、中文社区。</li>
</ul>

<h3 id="site-standard">什么样的网站会被收录</h3>
<ul>
  <li>和 Minecraft 创作相关：皮肤、模型、材质、地图、建筑、命令、工具、社区等。</li>
  <li>地址是 <code>https://</code>，手机浏览器能正常打开和使用。</li>
  <li>公开可访问，不需要邀请码或付费才能看到主要内容。</li>
  <li>没有恶意脚本、诱导下载、赌博色情等违规内容。</li>
  <li>尽量是原创或获得授权的站点；搬运站、镜像站一般不收。</li>
</ul>
<p>收录不收费，也不代表合作或背书；维护者保留最终取舍权。</p>

<h3 id="site-how">怎么推荐</h3>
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

<h3 id="site-after">收录之后</h3>
<ul>
  <li>站点会出现在首页「资源」页签和 <a href="{p}online/index.html">在线工具</a> 文档里，点开走内置浏览器。</li>
  <li>站点改域名、改名、改简介：同样发邮件说明，旧链接失效时请一并告知新地址。</li>
  <li>网站打不开：先换网络或浏览器重试；确认是站点本身问题后发邮件反馈。</li>
</ul>

<h3 id="site-remove">更正与下架</h3>
<ul>
  <li>如果你是站长，希望更正信息或从清单里移除，发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a> 说明站点名称与要求即可。</li>
  <li>发现违规或失效站点也欢迎反馈，维护者会核实后处理。</li>
</ul>

<h2 id="pub-checklist">投稿前检查表</h2>
<ul>
  <li><b>资源类</b>：名称不重复；压缩包能正常解压；封面与 3D 预览在同一个 Release；许可协议写明；<code>sha256</code> / <code>size</code> / <code>asset_name</code> 填对；大分类与小分类匹配。</li>
  <li><b>云盘类</b>：<code>third_party=true</code>、<code>attribution</code>、<code>reviewed_at</code> 齐全；<code>provider</code> 在允许列表内；链接无需提取码或已注明。</li>
  <li><b>更新已有资源</b>：新建 Release（旧的不动），更新 <code>items.json</code> 中的 tag / 资产名 / 大小 / sha256 并重新生成 <code>catalog.json</code>。</li>
  <li><b>网站推荐</b>：https 可直开、公开可访问、与 Minecraft 创作相关、无违规内容；写清名称 / 网址 / 一句话功能 / 建议分类 / 是否需登录。</li>
  <li><b>通用</b>：不要搬运未授权作品；不要引用别的 Release 的图；提 PR 说明依据与授权。</li>
</ul>

""",
}

PAGES['advanced/resource-schema.html'] = {
    "title": '资源条目与协议字段',
    "desc": '资源广场数据格式参考：items.json 条目、模型协议对象、15 个大分类与 35 个小分类、云盘字段与校验规则。',
    "toc": [('item', '资源条目 items.json'), ('model', '模型协议对象'), ('cloud', '云盘条目'), ('cats', '大分类与小分类'), ('search', '分类定义 search.json')],
    "html": r"""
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

PAGES['advanced/release.html'] = {
    "title": '构建、签名与发布',
    "desc": '发版全流程：改版本号、写更新说明、构建环境与工程结构、第一次构建与增量原则、常见编译错误、对齐签名与证书管理、出包核验、GitHub Release 发布与自检清单。',
    "plain": '给维护者：改版本号 → 写更新说明 → 配好环境 → 构建 → 对齐签名 → 核验 → 发 Release；签名证书永不更换，否则老用户装不上。',
    "toc": [('rel-bump', '第 1 步 · 改版本号'), ('rel-notes', '第 2 步 · 写更新说明'), ('rel-verify', '第 4 步 · 出包核验'), ('rel-publish', '第 5 步 · 发布 Release'), ('rel-checklist', '发版自检清单'), ('rel-env', '构建环境与编译'), ('rel-sign', '签名与证书管理'), ('rel-faq', '发版常见问题'), ('rel-cmd', '常用命令速查')],
    "html": r"""
<h1>构建、签名与发布</h1>
<p class="lead">这一页给维护者与要自己编译安装包的人看：从一个新版本改号开始，到本地构建、对齐签名、出包核验，再到 GitHub Release 发布的完整流水线。只装应用的用户不需要读。</p>
<div class="callout"><b>流水线一览</b><ol class="steps">
  <li><b>改版本号：</b><code>local.properties</code> 的 <code>versionName</code> / <code>versionCode</code> 与文档站 <code>VERSION_LABEL</code>。</li>
  <li><b>写更新说明：</b>Release 正文与 <code>policy.json</code> 保持一致，首行决定是否强制更新。</li>
  <li><b>准备环境：</b>JDK 17、Android SDK（platform 36 / build-tools 36.1.0）、Gradle、按需 CMake/NDK。</li>
  <li><b>本地构建：</b><code>gradle -Pabi=arm64-v8a :app:assembleRelease --offline</code>，只打 arm64，不动 <code>build</code> / <code>.cxx</code>。</li>
  <li><b>对齐与签名：</b>先 <code>zipalign -f -P 16 4</code> 再 <code>apksigner sign</code>，顺序不能反；证书永不更换。</li>
  <li><b>出包核验：</b>dex 数量、<code>libmasterdsp.so</code>、<code>verify_apk.py</code> 全过，真机覆盖安装一次。</li>
  <li><b>发布：</b>新建 Release（tag = 版本号）、上传签名 APK、核对资产与签名后发布。</li>
</ol></div>
<h2 id="rel-bump">第 1 步 · 改版本号</h2>
<ul>
  <li>工程在 <code>neteasemc/</code>，版本号在 <code>local.properties</code> 的 <code>versionName</code> 与 <code>versionCode</code>（例如 <code>5.61</code> / <code>571</code>）。</li>
  <li>每次发布两个都要加一，<code>versionCode</code> 只能升不能降。</li>
  <li>文档站 <code>build.py</code> 里的 <code>VERSION_LABEL</code> 同步改到新版本。</li>
</ul>

<h2 id="rel-notes">第 2 步 · 写更新说明</h2>
<ul>
  <li>更新说明写在 GitHub Release 正文里，同时把同样内容写进仓库根目录的 <code>policy.json</code>，两处保持一致。</li>
  <li><b>首行写法决定更新行为</b>首行写「更新 全部」表示只提示更新，用户可以关掉继续用旧版；只有确实需要拦截启动时才写强制更新的措辞，并单独说明原因。</li>
  <li>正文用纯文本分段，<b>不要使用反引号、加粗、Markdown 链接</b>等标记——应用内渲染对重复标记处理不好。</li>
  <li>说明里写清楚：新增了什么、修复了什么、有没有需要注意的兼容变化。</li>
</ul>

<h2 id="rel-verify">第 4 步 · 出包核验</h2>
<ul>
  <li>包内 dex 数量正确（当前 16 个），<code>lib/arm64-v8a/libmasterdsp.so</code> 存在。</li>
  <li>运行 <code>python neteasemc/tools/verify_apk.py &lt;apk&gt;</code>，全部命中再发布。</li>
  <li>改过 smali 的版本，额外跑 <code>tools/verify_invoke_args.py</code>、<code>verify_smali_registers.py</code>、<code>verify_packed_dex_native.py</code>、<code>verify_invoke_range.py</code>。</li>
  <li>真机覆盖安装一次，确认能启动、能进首页、更新提示正常。</li>
</ul>

<h2 id="rel-publish">第 5 步 · 发布 Release</h2>
<ol class="steps">
  <li>在 GitHub 仓库新建 Release，tag 用版本号（例如 <code>v5.61</code>）。</li>
  <li>正文粘贴更新说明（与 <code>policy.json</code> 一致）。</li>
  <li>上传签名后的 APK，资产名用 <code>AshenFlameFoundry-&lt;版本&gt;.apk</code>。</li>
  <li>先存草稿，核对资产大小与签名后再发布。</li>
  <li>发布后装一遍旧版 → 触发更新提示 → 下载安装，确认更新链路正常。</li>
</ol>

<h2 id="rel-checklist">发版自检清单</h2>
<ul>
  <li>版本号、<code>versionCode</code>、文档站版本标记都改了。</li>
  <li>Release 正文与 <code>policy.json</code> 一致，首行是「更新 全部」（除非确需强更）。</li>
  <li>APK 已 zipalign、已用正式证书签名、核验脚本全过。</li>
  <li>真机覆盖安装成功，首页、任务中心、资源广场、关于页都能正常打开。</li>
  <li>文档站里与新版本相关的页面（版本号、变更说明）已更新。</li>
</ul>

<h2 id="rel-env">构建环境与编译</h2>
<p class="lead-inner">这一页给要自己编译安装包的人看：工具版本、工程长什么样、怎么出包，以及编译失败时先查哪里。只装应用的用户不需要读。</p>

<h3 id="env-need">需要什么</h3>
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

<h3 id="env-layout">工程结构</h3>
<pre><code>neteasemc/
├─ app/                     # 宿主应用（com.mineways）
│  ├─ src/main/java/com/mineways/   # 功能页面、任务中心、Kit、本地功能层…
│  ├─ src/main/cpp/          # 原生代码（母带 DSP、Chunker、打包等）
│  ├─ src/main/assets/       # 内置网页工具、词库、密钥表
│  └─ build.gradle.kts
├─ .cmake-cache/             # 原生依赖源码缓存（assimp / zstd 等）
├─ tools/                    # verify_apk.py 与各种 smali 校验脚本
└─ local.properties          # 版本号、SDK 路径、签名与构建参数</code></pre>

<h3 id="env-first">第一次构建</h3>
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
  <li>打包完成后按 <a href="{p}advanced/release.html#rel-sign">签名与证书管理</a> 做对齐与签名，再按 <a href="{p}advanced/release.html">版本发布流程</a> 出包。</li>
</ol>

<h3 id="env-incremental">增量构建原则</h3>
<ul>
  <li><b>只改 Java / Kotlin</b>增量编译通常几十秒到一分钟。</li>
  <li><b>改了 <code>cpp/</code>、<code>jniLibs</code> 或原生依赖缓存</b>：需要重编原生库，耗时约两三分钟。</li>
  <li><b>不要随手清 <code>build</code> 或 <code>.cxx</code></b>：清掉之后所有原生库都要从头编译，慢很多，还可能需要重新联网拉依赖。</li>
  <li>调试时可以用 <code>:app:assembleDebug</code> 只做编译检查，不一定每次都出 release 包。</li>
</ul>

<h3 id="env-errors">常见编译错误</h3>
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

<h2 id="rel-sign">签名与证书管理</h2>
<p class="lead-inner">安卓要求每个安装包都有签名；<b>签名证书决定了新版本能不能直接覆盖安装旧版本</b>。证书一旦换掉，用户就必须卸载重装、丢失应用私有数据。</p>

<h3 id="sig-why">为什么签名很重要</h3>
<ul>
  <li>系统只允许「同一个包名 + 同一张证书」的安装包覆盖安装。</li>
  <li>证书不同时，安装会报「签名不一致 / 与已安装应用冲突」，只能先卸载旧版。</li>
  <li>所以正式发版的密钥库（<code>.jks</code>）和密码要长期妥善保管；丢了就再也发不出能覆盖旧版的更新。</li>
</ul>

<h3 id="sig-gen">生成密钥库（只需一次）</h3>
<pre><code>keytool -genkeypair -v -keystore mineways-release.jks -alias mineways \
  -keyalg RSA -keysize 2048 -validity 10000 \
  -storepass &lt;密钥库密码&gt; -keypass &lt;密钥密码&gt;</code></pre>
<ul>
  <li>密钥库、密码、别名都不要提交到公开仓库，也不要写进文档或脚本明文里。</li>
  <li>建议离线备份两份密钥库文件，并单独记住密码。</li>
</ul>

<h3 id="sig-sign">对齐与签名</h3>
<pre><code># 1) 先做 4 字节对齐（-P 16 保留 16KB 页对齐）
zipalign -f -P 16 4 app-release-unsigned.apk aligned.apk

# 2) 用正式证书签名
apksigner sign --ks &lt;你的密钥库.jks&gt; --ks-key-alias &lt;别名&gt; \
  --ks-pass pass:&lt;密钥库密码&gt; --key-pass pass:&lt;密钥密码&gt; \
  --out AshenFlameFoundry-&lt;版本&gt;.apk aligned.apk</code></pre>
<ul>
  <li>顺序不能反：先 <code>zipalign</code> 再 <code>apksigner</code>，签名后再对齐会破坏签名。</li>
  <li>签名完成后不要再改动 APK 内容（包括重命名内部文件、二次压缩）。</li>
  <li>密码不方便写在命令行时，可以交互输入或通过环境变量传入，避免留在命令历史里。</li>
</ul>

<h3 id="sig-verify">验证签名</h3>
<pre><code>apksigner verify --print-certs AshenFlameFoundry-&lt;版本&gt;.apk</code></pre>
<ul>
  <li>输出里会列出证书的 SHA-256 指纹；与上一次发版对比，必须完全一致。</li>
  <li>同时检查包内容：dex 数量、<code>lib/arm64-v8a/libmasterdsp.so</code> 是否存在，以及 <code>python neteasemc/tools/verify_apk.py &lt;apk&gt;</code> 是否全部命中。</li>
</ul>

<h3 id="sig-keep">证书保管与更换</h3>
<ul>
  <li><b>日常</b>密钥库离线保存，不随代码仓库走；团队成员需要发版时走安全渠道传递。</li>
  <li><b>必须更换证书时</b>（例如证书泄露）：在更新说明里明确告知用户「本次需要卸载重装」；卸载前先让用户把重要产物分享或复制到公共目录。</li>
  <li><b>用户遇到签名冲突</b>先备份 <code>files/exports/</code> 等重要产物，再卸载旧版安装新版；<code>Download/MinewaysMobile/</code> 里的文件一般不受卸载影响。</li>
  <li>不要用调试证书（debug keystore）发布正式版：换机器后签名就变了，无法覆盖安装。</li>
</ul>

<h2 id="rel-faq">发版常见问题</h2>
<table>
<thead><tr><th>问题</th><th>原因与处理</th></tr></thead>
<tbody>
<tr><td>用户装新包报「签名不一致」</td><td>发了换了证书的包，或用户之前装的是别的渠道（如正式版 vs 调试版）。同渠道只能同证书覆盖；确需换证书要在更新说明里让用户先备份产物再卸载旧版，见上面「证书保管与更换」。</td></tr>
<tr><td>只改了几行 Java，要不要重编原生？</td><td>不用。只改 Java / Kotlin 增量编译几十秒；动了 <code>cpp/</code>、<code>jniLibs</code> 或原生依赖缓存才需要重编原生（约两三分钟）。</td></tr>
<tr><td>dex 数量变少、启动缺类</td><td>构建时 <code>-PgameDexDir</code> 没传、传成了相对路径、或目录里 dex 没放全；传 dex 目录的绝对路径。</td></tr>
<tr><td>新机上 <code>assembleRelease</code> 拉依赖失败</td><td>离线依赖缓存不在；先联网构建一次填充缓存，再恢复 <code>--offline</code>；CMake 拉不到 assimp / zstd 时设 <code>FETCHCONTENT_SOURCE_DIR_*</code>。</td></tr>
<tr><td>用户下载新版很慢 / 装不上</td><td>让用户看 <a href="{p}start/t-slow-download.html">下载慢与 GitHub 访问不了</a> 与 <a href="{p}start/install.html#install-fail">安装、更新与卸载 · 安装失败</a>；发版侧确认 Release 资产名是 <code>AshenFlameFoundry-&lt;版本&gt;.apk</code> 且大小约 209 MB。</td></tr>
</tbody>
</table>

<h2 id="rel-cmd">常用命令速查</h2>
<pre><code># 构建（只打 arm64，离线）
gradle -Pabi=arm64-v8a :app:assembleRelease --offline

# 原生重编前指定离线依赖源码目录（Windows cmd）
set FETCHCONTENT_SOURCE_DIR_ASSIMP=&lt;工程&gt;/.cmake-cache/assimp-src
set FETCHCONTENT_SOURCE_DIR_ZSTD=&lt;工程&gt;/.cmake-cache/zstd-src

# 对齐（-P 16 保留 16KB 页对齐，顺序不能反）
zipalign -f -P 16 4 app-release-unsigned.apk aligned.apk

# 用正式证书签名
apksigner sign --ks &lt;密钥库.jks&gt; --ks-key-alias &lt;别名&gt; \
  --ks-pass pass:&lt;库密码&gt; --key-pass pass:&lt;密钥密码&gt; \
  --out AshenFlameFoundry-&lt;版本&gt;.apk aligned.apk

# 验证签名指纹与出包核验
apksigner verify --print-certs AshenFlameFoundry-&lt;版本&gt;.apk
python neteasemc/tools/verify_apk.py AshenFlameFoundry-&lt;版本&gt;.apk</code></pre>

""",
}

PAGES['advanced/ui-theme.html'] = {
    "title": '界面主题令牌与新增本地功能',
    "desc": 'MwTokens（Compose）与 MwViews（View）颜色令牌、压在强调色上的文字对比度、界面约定；以及本地功能层：一条声明接入新增 / 下架本地功能（Builder 字段、显示条件、注意事项）。',
    "plain": '开发新功能守住两件事：界面颜色圆角统一走令牌，不要另造一套；入口统一在本地功能注册表加一条声明。',
    "toc": [('tokens', 'MwTokens（Compose）'), ('views', 'MwViews（View）'), ('contrast', '压在强调色上的文字'), ('rules', '界面约定'), ('local-feature', '新增 / 下架本地功能')],
    "html": r"""
<h1>界面主题令牌与新增本地功能</h1>
<p class="lead">开发一个新功能时要守住两件事：界面统一走 <code>com.mineways.ui</code> 的令牌（Compose 用 <code>MwTokens</code>，传统 View 用 <code>MwViews</code>），入口统一走本地功能注册表。前半页讲颜色、圆角、间距与对比度约定，后半页讲怎么用一条声明接入或下架本地功能。</p>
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
  <li>弹窗与提示统一走 <code>FeedbackKit</code>，见 <a href="{p}advanced/jobcenter-dev.html#kit">统一层 Kit</a>。</li>
</ul>

<h2 id="local-feature">新增 / 下架本地功能</h2>
<p class="lead-inner">本地功能层（<code>com.mineways.localfeat</code>）把「入口、图标、点击跳转、云端开关、本地开关」收进一条声明。新增一个本地功能只需要：写页面 + 加一行声明。</p>

<h3 id="lf-why">为什么要有这一层</h3>
<p>以前新增一个本地工具要同时改四处：<code>MainActivity.LOCAL_TOOLS</code> 加行、<code>rows()</code> 里补门禁判断、<code>HomeIndex.iconFor()</code> 加图标分支、<code>HomeIndex.target()</code> 加跳转分支。漏一处就会出现「列表里有但点不进 / 图标是通用扳手 / 关不掉」。现在这些全部由一条声明推导。</p>

<h3 id="lf-files">涉及的文件</h3>
<table>
<thead><tr><th>文件</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>localfeat/LocalFeature.java</code></td><td>一条功能声明（Builder + 不可变字段）</td></tr>
<tr><td><code>localfeat/LocalFeatures.java</code></td><td>注册表：<code>add / all / find / size / on / setEnabled / invalidate</code></td></tr>
<tr><td><code>AndroidManifest.xml</code></td><td>新 Activity 必须在这里注册</td></tr>
<tr><td><code>res/drawable/ic_*.xml</code></td><td>功能图标（矢量图）</td></tr>
</tbody>
</table>

<h3 id="lf-add">新增一个本地功能</h3>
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

<h3 id="lf-builder">Builder 字段说明</h3>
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

<h3 id="lf-state">什么时候显示</h3>
<p>一个本地功能上架需要同时满足：</p>
<ol class="steps">
  <li>出厂开关 <code>enabled</code> 为真（没有调用 <code>disabledByDefault()</code>）；</li>
  <li>本地开关 <code>aff_local_features</code> 里的 <code>on_&lt;key&gt;</code> 为真（默认开）；</li>
  <li>如果绑定了云端开关，该开关为真；</li>
  <li>如果设置了 <code>gate</code>，门禁通过。</li>
</ol>
<p>云端读取异常时按默认值放行，不会因为开关解析失败把功能弄丢。</p>

<h3 id="lf-remove">下架一个本地功能</h3>
<ul>
  <li><b>临时</b>把绑定的云端开关置 0，或运行时调用 <code>LocalFeatures.setEnabled(context, key, false)</code>。</li>
  <li><b>永久</b>删掉声明行，实现类可留可删。</li>
</ul>

<h3 id="lf-notes">注意事项</h3>
<ul>
  <li><code>key</code> 不要重复：重复时后声明的会覆盖前面的。</li>
  <li>目前旧的 47 条功能还在 <code>MainActivity.LOCAL_TOOLS</code> 里，由同一套 <code>HomeIndex</code> 合并展示；新功能一律走注册表。</li>
  <li>关于页「快捷入口」只展示注册表里当前可用的条目；首页列表不重复摆统一层入口。</li>
  <li>加了新功能记得在文档站 <code>catalog/</code> 里补一页，并挂到 <code>structure.py</code> 的对应小分类。</li>
</ul>
""",
}

PAGES['advanced/jobcenter-dev.html'] = {
    "title": '接入任务中心与统一层 Kit',
    "desc": '耗时操作接入 JobCenter（JobSpec / JobContext / 取消 / 重试 / 状态持久化），以及统一层 Kit：FeedbackKit 提示与对话框、ShareKit 复制分享、StorageCenter 占用统计与清缓存、统一约定。',
    "plain": '新功能的两条基础设施：耗时的交给任务中心，弹提示 / 复制 / 分享 / 清空间走统一层 Kit。照着抄代码就行。',
    "toc": [('when', '什么时候该用'), ('api', '核心类'), ('submit', '提交一个任务'), ('cancel', '取消与异常'), ('retry', '重试工厂'), ('state', '状态与持久化'), ('notes', '注意事项'), ('kit', '统一层 Kit')],
    "html": r"""
<h1>接入任务中心与统一层 Kit</h1>
<p class="lead">新功能的两条基础设施：耗时的交给任务中心，弹提示 / 复制 / 分享 / 清空间走统一层 Kit。导出、转换、渲染、转码这类耗时操作统一交给 <code>com.mineways.jobs.JobCenter</code>：排队、进度、通知、取消、历史一次到位，切到后台也不会丢。</p>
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

<h2 id="kit">统一层 Kit</h2>
<p class="lead-inner">三套已经收口的基础能力。新代码直接用它们，不要另写一套 Toast、剪贴板或清理逻辑。</p>

<h3 id="kit-feedback">FeedbackKit · 提示与对话框</h3>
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

<h3 id="kit-share">ShareKit · 复制与分享</h3>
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

<h3 id="kit-storage">StorageCenter · 占用统计与清缓存</h3>
<p>位置：<code>com.mineways.storage.StorageCenter</code>；界面是「关于 → 快捷入口 → 存储中心」。</p>
<div class="table-wrap"><table>
<thead><tr><th>成员</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>scan(Context)</code></td><td>后台扫描缓存与产物目录，返回 <code>Report</code>（缓存 / 产物分项、文件数、大小、可用空间）。</td></tr>
<tr><td><code>clearCache(Context)</code></td><td>只清理缓存目录，返回释放的字节数；导出产物与下载目录不动。</td></tr>
<tr><td><code>format(long bytes)</code></td><td>把字节数格式化成可读大小。</td></tr>
</tbody>
</table></div>

<h3 id="kit-rules">统一约定</h3>
<ul>
  <li>新页面不直接调用 <code>Toast.makeText</code>、<code>AlertDialog.Builder</code>、<code>ClipboardManager</code>；统一走 <code>FeedbackKit</code> / <code>ShareKit</code>。</li>
  <li>对话框颜色与按钮样式跟随主题，不要写死颜色值。</li>
  <li>需要「清空间」的新功能，把目录登记进存储中心的统计规则，而不是另做清理按钮。</li>
  <li>反馈与分享的文案保持一致：复制成功、分享失败等提示由 Kit 统一给出。</li>
</ul>
""",
}

PAGES['plugin/overview.html'] = {
    "title": '插件机制概览',
    "desc": '插件系统全貌：内核与壳层唯一硬边界、19 类扩展点地图、三种编写形态、安装与运行模型、最高自由度能力矩阵、数值上限与上手路线。',
    "plain": '插件就是一个小 zip 包：放一个清单文件和网页（或 dex/so 原生代码），导入后工具箱里就多出你的功能入口、站点、主题，甚至能改宿主界面、整页接管页面、跑后台任务，不用改 App 也不用等发版；唯一不能碰的是云控、更新闸门、签名和解密核心。',
    "html": r"""
<h1>插件机制概览</h1>
<p class="lead">插件系统已经在应用里开放（入口：关于 → 快捷入口 → 插件中心）。设计目标是「能力上限极大、自由度最高」：除篡改宿主完整性的少数核心外，插件几乎能做子应用能做的一切。</p>

<h2 id="what">插件能做什么</h2>
<ul>
  <li>在首页多出工具卡（点开是插件自己的网页，HTML/CSS/JS/WebGL 全开放）。</li>
  <li>在在线工具里多出站点；在插件中心提供主题包；附带任意内容包数据。</li>
  <li>用 <code>window.AFFPlugin</code> 调宿主 70+ 个能力：文件、网络、剪贴板、通知、确认框、宿主工具、设备信息、插件数据目录、四中心数据桥等。</li>
  <li>带 <code>dex/so</code> 的原生插件在独立 <code>:plugin</code> 进程运行，可提交后台任务、注册定时任务、接收启动事件。</li>
  <li>CSS/JS 注入全部 WebView 页面；主题包全局生效；元数据覆盖可改宿主条目标题与描述。</li>
  <li>直接改原生界面：控件改字改色改尺寸、插按钮、盖悬浮图、加底部页签；<b>整页接管</b>任意非保护页面；往 Compose 页面的插槽里放原生渲染的声明式组件。</li>
  <li>参与管理流程：安装 / 卸载前后、未捕获异常、申请系统权限前后都能挂钩子。</li>
</ul>

<h2 id="stage6">5.72+ 主题与结构控制（Stage 1–6）</h2>
<ul>
  <li><b>令牌表（167 项）</b>：主题 JSON 可用设计令牌统一改配色、圆角、字号、间距、玻璃、图标、动效与区块显隐；<code>AFFPlugin.themeSchema()</code> 给出字段表，<code>themeDebug()</code> 给出当前生效值。</li>
  <li><b>组件样式钩子</b>：<code>contributes.styles</code> / 主题 <code>styles</code> 提供 <code>home.topbar / home.search / home.card / nav.bar / dialog / button / sectionBar / empty / badge</code> 九个槽位，支持 <code>remove / replace / add</code>。</li>
  <li><b>底栏可配置</b>：<code>navHidden / navOrder / navTitles / navIcons</code> 与 <code>tabs[].replace / hidden / order</code>；<code>nav.bar = plugin</code> 时宿主隐藏原生底栏，插件页用 <code>hostNav()</code> 自绘 WeUI tabbar。</li>
  <li><b>统一文案引擎</b>：<code>contributes.strings</code> / 主题 <code>strings</code> 按 <code>exact / contains / regex</code> 匹配，支持 <code>{0}/{1..9}/{key}</code> 占位、<code>page</code> 作用域与冲突报告；<code>uiSchema()</code> / <code>uiDebug()</code> 可在插件页调试。</li>
  <li><b>整页接管四中心</b>：任务中心、消息中心、插件中心、存储中心均可由主题包替换为 WeUI 风格页面，下载后自动安装并启用主题；保护名单与失败回落见 <a href="native-ui.html#override">整页接管</a>。</li>
</ul>

<h2 id="constitution">内核与壳层：唯一硬边界</h2>
<p>先看边界，再看能力。判断标准只有一条：<b>改坏了会不会影响宿主完整性与用户安全</b>。会 → 内核，永远不能碰；不会 → 壳层，应该开放。</p>
<table>
<thead><tr><th>层</th><th>内容</th><th>插件能不能碰</th></tr></thead>
<tbody>
<tr><td><b>内核</b></td><td>云控（CloudFlags / 云端配置）、更新闸门、APK 签名、网易与 KGM 解密核心、权限模型的最终裁决</td><td><b>永远不能</b>：静态扫描拒装 + 运行时类加载器拦截 + 宿主侧判定</td></tr>
<tr><td><b>壳层</b></td><td>界面与主题、首页与页签、功能入口、任意页面与控件、设置页、导出流程、插件页、站点、内容包、注入、原生服务、页面接管、管理钩子</td><td>可以，且按下面的扩展点接入</td></tr>
</tbody>
</table>
<ol>
  <li><b>云控不可覆盖、不可剔除</b>：插件（含原生 dex / so）不能读取、修改、拦截云控逻辑，也不能引用宿主云控类（<code>com.mineways.*</code> 被类加载器拦截）。</li>
  <li><b>可以不「适配」云控，但必须「服从」云控</b>：插件可以完全不读云控下发的参数；但云控的<b>强制关闭 / 停用 / 下架 / 总开关</b>由宿主在每次能力调用前判定，不依赖插件配合。</li>
  <li><b>停用即失效</b>：用户停用或云控停用后，插件页、页签、<code>ui</code> 规则、<code>icons</code>、悬浮层、页面接管、插槽条目、主题令牌、主题自绘背景、设置项、JS 运行时、原生入口、服务注册、管理钩子全部立即失效。</li>
  <li><b>云控下架是删除</b>：命中 <code>plugin_block</code> 的插件会被删除目录、清数据、记入本地黑名单，不会自动回来。</li>
  <li><b>原生入口同样受限</b>：<code>:plugin</code> 进程调用前会检查启用状态，被停用 / 下架时返回 <code>ERROR: DISABLED</code>。</li>
</ol>

<h2 id="kinds">扩展形态与扩展点地图</h2>
<p>宿主开放的扩展点全部已实现，按「声明方式」分四类。每类给接入方式与对应章节。</p>
<table>
<thead><tr><th>#</th><th>扩展点</th><th>位置 / 能力</th><th>接入方式</th><th>详见</th></tr></thead>
<tbody>
<tr><td>1</td><td><b>网页功能</b></td><td>首页工具卡 + 关于页快捷入口，点开是插件自己的网页</td><td><code>contributes.tools</code> + <code>entry</code></td><td><a href="quickstart.html">5 分钟做一个插件</a></td></tr>
<tr><td>2</td><td><b>站点合集</b></td><td>在线工具列表新增站点</td><td><code>contributes.sites</code></td><td><a href="manifest.html#contrib">清单规范</a></td></tr>
<tr><td>3</td><td><b>主题包</b></td><td>全局色板 / 圆角 / 字体 / 玻璃、首页区块重排、外部背景图、页签强调色、节庆覆盖；可放多套</td><td><code>contributes.theme / themes</code></td><td><a href="theme.html">主题包规范</a></td></tr>
<tr><td>4</td><td><b>主题自绘背景</b></td><td>CSS / Canvas / SVG / WebGL 自己画背景与动画，盖在最上层且不挡触摸</td><td>主题 JSON 写 <code>"backdrop"</code></td><td><a href="theme.html#backdrop">主题自绘</a></td></tr>
<tr><td>5</td><td><b>内容包</b></td><td>随包分发的只读数据文件 + 插件专属可写数据目录</td><td><code>contributes.content</code> / <code>pluginWriteFile</code> 等</td><td><a href="content.html">内容包与插件数据</a></td></tr>
<tr><td>6</td><td><b>页面注入</b></td><td>CSS / JS 注入插件页与 16 个宿主 WebView 页（<code>web:*</code>）</td><td><code>contributes.inject</code></td><td><a href="inject.html">页面注入指南</a></td></tr>
<tr><td>7</td><td><b>原生界面改写</b></td><td>任意 View 页面的控件改 16 种属性、换图、悬浮贴图、插入 / 替换 / 移除 / 移动控件</td><td><code>contributes.ui</code></td><td><a href="native-ui.html">原生界面改写</a></td></tr>
<tr><td>8</td><td><b>底部导航页签</b></td><td>内置页签之后追加插件页签（最多 4 个），图标支持 SVG / 图片 / URL</td><td><code>contributes.tabs</code></td><td><a href="native-ui.html#tabs">页签</a></td></tr>
<tr><td>9</td><td><b>功能 / 导航图标</b></td><td>按标题换首页功能图标、按页签名换底部导航图标</td><td><code>contributes.icons</code> / <code>navIcons</code></td><td><a href="reference.html#icons">图标定义</a></td></tr>
<tr><td>10</td><td><b>UI 插槽与声明式组件</b></td><td>首页 / 关于 / 年度总结 / 设置页预埋插槽，组件 JSON 由宿主原生 Compose 渲染</td><td><code>contributes.slots[].component</code> / <code>AFF.provideComponent</code></td><td><a href="reference.html#slots">插槽与组件</a></td></tr>
<tr><td>11</td><td><b>页面接管</b></td><td>把任意非保护页面整页替换成插件网页（<code>type:web</code>）或插件原生 View（<code>type:native</code>，继承 <code>aff.api.NativePage</code>）；停用 / 卸载 / 云控下架即回落原生</td><td><code>contributes.pages</code></td><td><a href="native-ui.html#override">页面接管</a></td></tr>
<tr><td>12</td><td><b>设置页插件项</b></td><td>插件设置页 + 设置页「插件设置」分组，8 种控件，值持久保存</td><td><code>contributes.settings</code> / <code>AFF.defineSetting</code></td><td><a href="host-script.html#settings">设置项</a></td></tr>
<tr><td>13</td><td><b>宿主 JS 运行时（AFF）</b></td><td>隐藏 WebView 里跑插件脚本：事件、服务、设置项、导出切入、沙箱文件、主题令牌</td><td><code>manifest.script</code></td><td><a href="host-script.html">宿主 JS 运行时</a></td></tr>
<tr><td>14</td><td><b>导出过程切入</b></td><td><code>export_options</code> 改写选项串、<code>export_grid</code> 改写 OBJ/MTL、<code>export_texture</code> 覆盖贴图</td><td>同步事件 + <code>AFF.readFile / writeFile / writeBase64</code></td><td><a href="host-script.html#export">导出过程切入</a></td></tr>
<tr><td>15</td><td><b>服务注册表</b></td><td>具名服务供其它插件、设置页按钮、插槽动作、界面插入控件按名调用</td><td><code>AFF.registerService</code> / <code>onRegisterServices</code></td><td><a href="host-script.html#services">服务</a></td></tr>
<tr><td>16</td><td><b>管理流程钩子</b></td><td><code>install_before/after</code>、<code>uninstall_before/after</code>、<code>crash</code>、<code>permission_before/result</code></td><td><code>AFF.on(事件, fn)</code></td><td><a href="reference.html#hooks">管理流程钩子</a></td></tr>
<tr><td>17</td><td><b>通用协议联动</b></td><td>网页通过 <code>aff://&lt;插件id&gt;/&lt;action&gt;</code> 唤起 App，插件自检状态后回调</td><td><code>contributes.links</code></td><td><a href="links.html">通用协议联动</a></td></tr>
<tr><td>18</td><td><b>网页能力桥</b></td><td>插件页 <code>window.AFFPlugin</code> 70+ 个方法（存储、文件、网络、通知、任务、定时、宿主工具、数据目录、节庆、四中心数据桥…）</td><td>插件自己的 <code>entry</code> 页面</td><td><a href="api.html">插件 API 参考</a></td></tr>
<tr><td>19</td><td><b>原生插件 v2</b></td><td><code>:plugin</code> 独立进程：<code>onLoad / onEvent / onProvideSlots / onRegisterServices / invoke</code>，后台任务、定时、启动事件</td><td><code>native.service</code> + 包内 dex/so</td><td><a href="native.html">原生插件开发指南</a></td></tr>
</tbody>
</table>

<h3>三种编写形态，能力对等</h3>
<table>
<thead><tr><th>形态</th><th>写什么</th><th>能做什么</th><th>适合</th></tr></thead>
<tbody>
<tr><td><b>声明式</b></td><td>JSON 预制字段（<code>contributes.*</code>、主题令牌、设置项、组件 JSON）</td><td>换色、改文案、换图标、改控件、插入控件、页面接管、加插槽与组件、加设置项、加页签、内容包</td><td>不需要逻辑、装完就生效</td></tr>
<tr><td><b>脚本式</b></td><td>JS：<code>manifest.script</code> 或主题 <code>script</code> / <code>backdrop</code>，跑在宿主隐藏 WebView 里</td><td>动态主题、自绘背景与动画、事件响应、导出切入改网格与贴图、服务提供、设置项读写、管理钩子、跨插件调用</td><td>需要计算、动画、流程介入</td></tr>
<tr><td><b>原生式</b></td><td>dex / so：<code>manifest.native.service</code> 入口类</td><td>深度扩展、性能敏感、需要原生库；可提供插槽 / 服务 / 事件 / 后台任务 / 定时</td><td>重逻辑、JNI、复用已有 Java 代码</td></tr>
</tbody>
</table>

<h2 id="how">安装与运行模型</h2>
<ol class="steps">
  <li><b>安装</b>：在插件中心点「导入插件（.zip）」，选包后做 sha256、敏感符号静态扫描、解压校验，通过才落盘到 <code>files/plugins/&lt;flagId&gt;/</code>。</li>
  <li><b>运行（网页插件）</b>：主进程插件页用 WebView 以 <code>file://</code> 加载入口页，通过 <code>window.AFFPlugin</code> 调用宿主能力。</li>
  <li><b>运行（原生插件）</b>：在独立 <code>:plugin</code> 进程里用受限 <code>DexClassLoader</code> 加载 dex/so，宿主用 AIDL 调用；插件崩溃不影响主应用。</li>
  <li><b>管控</b>：插件系统可被云端关闭、单插件可被云端停用、命中的插件会被远程下架清理。</li>
</ol>

<h2 id="freedom">最高自由度能力矩阵</h2>
<table>
<thead><tr><th>能力面</th><th>插件能做什么</th></tr></thead>
<tbody>
<tr><td>自定义界面</td><td>任意 HTML/CSS/JS：ES module、localStorage、Canvas、WebGL、音视频；插件页 WebView 开启 file 访问与跨域访问</td></tr>
<tr><td>宿主能力桥</td><td><code>window.AFFPlugin</code> 70+ 个方法：存储、文件读写、HTTP(S)、请求头、剪贴板、通知、确认框、宿主工具、插件互调、设备信息、振动、打开链接、主题/节庆、数据目录、四中心数据与操作</td></tr>
<tr><td>原生代码</td><td>任意 dex + so（JNI/OpenCV/FFmpeg/自研引擎），独立进程，AIDL 调用，单次 300 秒；ABI 不设白名单</td></tr>
<tr><td>后台与定时</td><td>任务中心提交（进度/结果/取消/通知）；定时任务最小 15 分钟，开机与覆盖安装自动重排；启动事件 <code>app_start</code></td></tr>
<tr><td>注入宿主页面</td><td>CSS/JS 注入插件页 + 全部 16 个内置 WebView 宿主页（在线工具、Blockbench、OpenCut、皮肤工作室、Snowstorm、蓝图等）</td></tr>
<tr><td>改宿主外观</td><td>主题包全局覆盖：色板、圆角、间距、字体、字号、玻璃、卡片样式、图标着色、首页重排、外部背景图；<b>主题自绘背景</b>（HTML / JS / Canvas 动画）；多套主题与节庆覆盖</td></tr>
<tr><td>改宿主原生界面</td><td><code>contributes.ui</code>：任意 View 页面控件改 16 种属性、换图、悬浮贴图、插入 / 替换 / 移除 / 移动控件、绑定点击动作</td></tr>
<tr><td>替换整页</td><td><code>contributes.pages</code>：任意非保护页面整页接管为插件网页或原生 View（<code>type:native</code> + <code>aff.api.NativePage</code> + <code>dex</code>），支持优先级与 <code>enhance</code> 只登记</td></tr>
<tr><td>Compose 页面加内容</td><td>插槽 + 声明式组件 JSON（card/text/button/row/image/progress/switch/spacer），宿主原生渲染并跟随主题</td></tr>
<tr><td>参与管理流程</td><td><code>install_before</code> 拒绝 / 强制覆盖，<code>uninstall_before</code> 阻止卸载，<code>crash</code> 记录，<code>permission_before</code> 允许 / 拒绝 / 解释</td></tr>
<tr><td>改宿主设置页</td><td>插件设置页（点插件卡片进入）+ 设置页「插件设置」分组：开关 / 选项 / 输入 / 数字 / 多行 / 滑杆 / 按钮 / 说明</td></tr>
<tr><td>改宿主条目与图标</td><td><code>overrides</code> 覆盖标题与描述（云控优先）；<code>icons / navIcons / tabs[].icon</code> 支持 SVG、包内图片、外部 URL</td></tr>
<tr><td>链路联动</td><td><code>contributes.links</code>：<code>aff://</code> 协议唤起、自检状态、白名单回调</td></tr>
<tr><td>自由数据与文件</td><td>插件专属数据目录可建子目录、读写、列目录、删除（64 MB/文件）；SAF 选文件 64 MB；写公共下载目录（含子目录）64 MB</td></tr>
<tr><td>自由网络</td><td><code>fetch</code> / <code>fetchWithHeaders</code>：http/https 均可、自定义请求头、响应 64 MB</td></tr>
</tbody>
</table>

<h2 id="boundary">仍然保留的硬边界</h2>
<ul>
  <li><b>不能碰宿主核心</b>：插件（含原生 dex）引用云控、更新闸门、签名伪装、解密核心的符号会被静态扫描直接拒装；即使漏了，运行时类加载器也会拒绝加载 <code>com.mineways.*</code>。</li>
  <li><b>权限透明</b>：清单声明权限，能力桥每次调用复核；未声明的能力返回 <code>PERM_DENIED</code>。</li>
  <li><b>不绕过签名与更新</b>：插件不能修改 APK 签名、更新策略与更新闸门。</li>
  <li><b>保护页面不可接管</b>：更新闸门、云控闸门、协议与登录类页面、插件宿主 / 设置页、主界面在保护名单内，<code>contributes.pages</code> 无法替换；插件中心自 5.72 起允许接管（停用插件自动回落原生）。</li>
  <li><b>可停用可卸载</b>：停用后入口消失；卸载会清掉插件数据、定时任务与偏好。</li>
</ul>

<h2 id="limits">数值上限</h2>
<ul>
  <li>包 2 GB、解压后 4 GB、20 万个文件；最多安装 500 个插件。</li>
  <li>单次传输 64 MB；原生调用单次 300 秒（连接 30 秒）；通知每日 2000 条；定时最小 15 分钟；任务中心全局并发 2；脚本单次执行 5 秒。</li>
  <li>清单 ≤ 1 MB；JS 脚本 / 主题文件 / 自绘背景 ≤ 512 KB；注入 CSS / JS 单文件 ≤ 8 MB；外部背景图 / 外部图标 2–30 MB。</li>
  <li>原生 ABI 不设白名单（由插件自带 so 与设备实际 ABI 决定）；插件专属数据目录不设总配额。</li>
</ul>

<h2 id="start">从哪开始</h2>
<ul>
  <li>第一次写插件先看 <a href="quickstart.html">5 分钟做一个插件</a>，再对照 <a href="bluefish.html">实战：蓝色大肥鱼全解</a>（主题 + 自绘 + 设置 + 导出 + 插槽全链路）。</li>
  <li>字段、插槽、钩子、事件、错误码一页查全：<a href="reference.html">全量参考</a>。</li>
  <li>照着 <a href="manifest.html">插件清单规范</a> 写 <code>manifest.json</code>；目录与路径规则见 <a href="manifest.html#tree">清单与包结构</a>。</li>
  <li>能力接口见 <a href="api.html">插件 API 参考</a>；生命周期与权限见 <a href="lifecycle.html">生命周期与权限</a>。</li>
  <li>打包和导入见 <a href="manifest.html#publish">打包与发布</a>；示例包在仓库的 <code>plugin-sample/</code>，成品 zip 在 <code>产物/plugin-sample-fourinone.zip</code>。</li>
  <li>有问题发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ul>
""",
}

PAGES['plugin/quickstart.html'] = {
    "title": '5 分钟做一个插件',
    "desc": '从零做便签插件：建目录、写 manifest、写入口页调 AFFPlugin、打包 zip、导入验证；示例四合一逐文件拆解与下一步。',
    "plain": '做一个插件就是建一个文件夹：放一个说明文件 manifest.json，再放一个网页文件 index.html。把文件夹压成 zip，传到手机从插件中心导入，首页就多出你的工具。',
    "html": r"""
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
  <li><b>设置页加项目</b>：manifest 写 <code>"settings": [{ "key": "glow", "title": "发光描边", "type": "switch", "default": true }]</code>，插件设置页与设置页「插件设置」里就出现开关；脚本用 <code>AFF.getSetting('glow','true')</code> 读值。见 <a href="host-script.html#settings">设置项</a>。</li>
  <li><b>主题自绘背景</b>：主题 JSON 写 <code>"backdrop": "themes/backdrop.html"</code>，用 CSS / Canvas / SVG 画背景与动画，盖在所有页面最上层且不挡触摸。见 <a href="theme.html#backdrop">主题自绘</a>。</li>
  <li><b>导出过程切入</b>：脚本里 <code>AFF.on('export_grid', fn)</code> 用 <code>AFF.readFile / writeFile</code> 改 OBJ / MTL，<code>AFF.on('export_texture', fn)</code> 用 <code>AFF.writeBase64</code> 覆盖贴图，<code>AFF.on('export_options', fn)</code> 返回 <code>{opts}</code> 改写内核选项。见 <a href="host-script.html#export">导出过程切入</a>。</li>
  <li><b>站点</b>：已经写在 <code>contributes.sites</code>，首页「在线工具」里能看到；<code>cat</code> 不填默认 <code>w_sinc</code>。</li>
  <li><b>主题包</b>：放 <code>themes/seed.json</code>，在 manifest 加 <code>"theme": {"file":"themes/seed.json","name":"我的主题"}</code>，导入后在插件中心选它，整个应用界面跟着变。字段见 <a href="theme.html">主题包规范</a>。</li>
  <li><b>内容包</b>：放 <code>data/notes.json</code>，manifest 里写 <code>"content":[{"key":"notes","title":"便签模板","file":"data/notes.json"}]</code>，页面里用 <code>pluginAssetRead('data/notes.json')</code> 读出来。见 <a href="content.html">内容包与插件数据</a>。</li>
  <li><b>页面注入</b>：<code>"inject":[{"pages":["web:*"],"css":"inject/a.css","js":"inject/a.js"}]</code> 可改其它 WebView 页面的样式/行为。见 <a href="inject.html">页面注入指南</a>。</li>
  <li><b>整页接管</b>：<code>"pages":[{"target":"ExportActivity","entry":"pages/override.html","mode":"override"}]</code> 把某个内置界面换成自己的网页；停用 / 卸载 / 云控下架立即回落原生。见 <a href="reference.html#pages">页面接管</a>。</li>
  <li><b>插槽与组件</b>：<code>contributes.slots</code> 带 <code>component</code> JSON 可往首页 / 关于 / 年度总结 / 设置页插原生渲染的卡片、按钮、进度条等。见 <a href="reference.html#slots">插槽与声明式组件</a>。</li>
</ul>

<h2 id="sample">示例插件：四合一怎么拆</h2>
<p>仓库里的 <code>plugin-sample/</code>（成品 zip：<code>产物/plugin-sample-fourinone.zip</code>，12 个文件）把主要声明式能力放进了同一个包，可直接导入手机看效果：</p>
<table>
<thead><tr><th>文件</th><th>演示什么</th></tr></thead>
<tbody>
<tr><td><code>manifest.json</code></td><td>tools（网页工具卡）、sites（站点）、theme + themes（两套主题）、content（内容包）、inject、settings（5 种控件）、tabs、icons、navIcons、pages（接管 ExportActivity）、slots（home.header 组件）、script</td></tr>
<tr><td><code>assets/index.html</code></td><td>入口页：调用 <code>storageSet/Get</code>、<code>toast</code>、<code>copy</code>、<code>share</code>、<code>notify</code>、<code>getInfo</code>、<code>theme</code>，并跟随主题色</td></tr>
<tr><td><code>pages/override.html</code></td><td>页面接管用的替换页</td></tr>
<tr><td><code>main.js</code></td><td><code>AFF.defineSetting</code> 动态设置项、<code>AFF.registerService</code>、<code>AFF.provideComponent</code>、<code>install_after / uninstall_before / permission_before</code> 钩子</td></tr>
<tr><td><code>themes/seed.json</code> / <code>themes/festival.json</code></td><td>普通示例主题 / 新春节庆覆盖（festival 对象）</td></tr>
<tr><td><code>data/tutorial.json</code></td><td>内容包，用 <code>pluginAssetRead('data/tutorial.json')</code> 读取</td></tr>
<tr><td><code>icons/*.svg</code></td><td>底部导航（全部 / 免费）、首页功能图标、插件页签图标</td></tr>
<tr><td><code>inject/sample.css</code> / <code>sample.js</code></td><td>只作用于插件页（<code>pages:["plugin"]</code>）的注入</td></tr>
</tbody>
</table>
<ul>
  <li>改造成自己的插件：复制整个 <code>plugin-sample/</code> 目录 → 改 <code>id</code>（必须唯一，否则会当成覆盖安装）、<code>name</code>、<code>version</code>、<code>author</code> → 保留需要的 <code>contributes</code> 段、删掉不要的 → 改页面与脚本 → 按第 4 步重新打包导入。</li>
  <li>完整逐段拆解（含 JS 主题、Canvas 自绘背景、导出切入、设置链路）见 <a href="bluefish.html">实战：蓝色大肥鱼全解</a>。</li>
</ul>

<h2 id="next">下一步</h2>
<ul>
  <li>想一次看满全部扩展点：<a href="bluefish.html">实战：蓝色大肥鱼全解</a>（主题令牌 + Canvas 自绘 + 设置项 + 导出切入 + 插槽 + 服务）。</li>
  <li>字段、插槽、事件、钩子、错误码一页查全：<a href="reference.html">全量参考</a>。</li>
  <li>要调宿主更多能力：<a href="api.html">插件 API 参考</a>（每个桥方法带示例）。</li>
  <li>要写原生代码（dex / so）：<a href="native.html">原生插件开发指南</a>。</li>
</ul>
""",
}

PAGES['plugin/reference.html'] = {
    "title": '全量参考：参数 · API · 事件',
    "desc": '一页查全：manifest 字段、contributes 全表、ui 规则（含 remove/replace/move）、页面接管、插槽与声明式组件、管理钩子、图标定义、设置项、自绘背景、事件、AFF 18 方法、原生 v2 与错误码。',
    "plain": '写插件时要查的都在这一页：字段、插槽、钩子、事件、API、错误码。',
    "html": r"""
<h1>全量参考：参数 · API · 事件</h1>
<p class="lead">写插件时先在这里找入口，再点链接到对应专题页看完整字段表与示例。本页保留插槽点、图标定义、错误码全表与重复字段速查；其余长表已合并到专题页，避免两处维护（插件 API 版本 1）。</p>

<h2 id="manifest">manifest 字段</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="manifest.html#fields">插件清单 · 字段说明</a>；本页只留字段名速查。</p>
<p><code>id</code> · <code>name</code> · <code>version</code> · <code>apiVersion</code> · <code>minAppVersion</code> · <code>entry</code> · <code>assets/index.html</code> · <code>script</code> · <code>icon</code> · <code>description</code> · <code>author</code> · <code>{name, homepage}</code> · <code>permissions</code> · <code>storage.read / storage.write / share / clipboard / notify / network / jobs.read / jobs.write / inbox.read / plugins.read / plugins.manage</code> · <code>native</code> · <code>screenOrientation</code> · <code>auto / portrait / landscape</code> · <code>hideSourceBar</code> · <code>depends</code> · <code>contributes</code></p>
<h2 id="contributes">contributes 字段</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="manifest.html#contrib">插件清单 · contributes 可写什么</a>；本页只留字段名速查。</p>
<p><code>tools</code> · <code>sites</code> · <code>theme</code> · <code>themes</code> · <code>settings</code> · <code>content</code> · <code>inject</code> · <code>ui</code> · <code>icons</code> · <code>navIcons</code> · <code>nav</code> · <code>styles</code> · <code>strings</code> · <code>tabs</code> · <code>slots</code> · <code>pages</code> · <code>links</code> · <code>overrides</code> · <code>probe</code></p>
<h2 id="ui">contributes.ui 规则字段</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="native-ui.html#find">原生界面改写 · 四步定位控件 / 属性 / 编辑</a>；本页只留字段名速查。</p>
<p><code>page</code> · <code>find</code> · <code>set</code> · <code>icon</code> · <code>image</code> · <code>add</code> · <code>remove</code> · <code>replace</code> · <code>move</code></p>
<h2 id="pages">页面接管（contributes.pages）</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="native-ui.html#override">原生界面改写 · 整页接管（contributes.pages）</a>；本页只留字段名速查。</p>
<p><code>target</code> · <code>type</code>（<code>web</code> / <code>native</code>） · <code>entry</code> · <code>class</code> · <code>dex</code> · <code>mode</code> · <code>priority</code></p>
<p>原生 View 接管（<code>type:"native"</code>）的 SPI、<code>NativeBridge</code> 与选择器语法见 <a href="native-ui.html#native-page">原生界面改写 · 原生 View 整页接管</a>。</p>
<h2 id="slots">插槽与声明式组件</h2>
<p>Compose 页面没有 View 树可遍历，插件通过<b>插槽 + 声明式组件 JSON</b> 往里加内容，宿主用原生 Compose 渲染（跟随主题与深浅色）。清单里写：</p>
<pre><code>"slots": [{
  "point": "slot:home.header", "id": "banner", "title": "横幅", "action": "component",
  "icon": "icons/star.svg",
  "component": { "type": "card", "title": "标题", "desc": "说明",
    "children": [ { "type": "progress", "value": 0.68, "label": "进度" },
      { "type": "button", "label": "打开", "primary": true, "action": "url:https://…" } ] }
}]</code></pre>
<p>插槽条目字段：<code>point</code>（点全名，如 <code>slot:home.header</code>）、<code>id</code>、<code>title</code>、<code>desc</code>、<code>action</code>（<code>component</code> / <code>open:page</code> / <code>url:…</code> / <code>service:…</code>）、<code>url</code>、<code>icon</code>、<code>component</code>（组件 JSON，写 <code>component</code> 或 <code>json</code> 都认；写了它 action 自动视为 <code>component</code>）。脚本里可用 <code>AFF.provide(point, id, title, desc)</code> 登记普通条目，或 <code>AFF.provideComponent(point, id, title, desc, comp)</code> 登记组件。</p>
<table>
<thead><tr><th>组件 type</th><th>字段</th></tr></thead>
<tbody>
<tr><td><code>card</code>（默认）</td><td><code>title / desc / icon / action / children[]</code></td></tr>
<tr><td><code>text</code></td><td><code>text</code>（或 <code>title</code>）、<code>size</code>（9–28，默认 13）、<code>color</code>（<code>#RRGGBB</code>）、<code>bold</code></td></tr>
<tr><td><code>button</code></td><td><code>label</code>（或 <code>text</code>）、<code>primary</code>、<code>action</code>、<code>args</code></td></tr>
<tr><td><code>row</code></td><td><code>children[]</code>（等宽横排）</td></tr>
<tr><td><code>image</code></td><td><code>src</code>（图标规格）、<code>height</code>（24–320，默认 96）</td></tr>
<tr><td><code>progress</code></td><td><code>value</code>（0–1）、<code>label</code></td></tr>
<tr><td><code>switch</code></td><td><code>key</code>（读写设置项）、<code>label</code>、<code>default</code></td></tr>
<tr><td><code>spacer</code></td><td><code>height</code>（0–64，默认 8）</td></tr>
</tbody>
</table>
<p><code>action</code> 支持 <code>url:…</code> / <code>service:…</code> / <code>open:&lt;插件id&gt;[/&lt;页面&gt;]</code>。组件 JSON 可以是单个对象或数组。</p>

<h2 id="hooks">管理流程钩子（安装 / 卸载 / 崩溃 / 权限）</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="lifecycle.html#hooks">生命周期与权限 · 管理流程钩子</a>；本页只留字段名速查。</p>
<p><code>install_before</code> · <code>install_after</code> · <code>uninstall_before</code> · <code>uninstall_after</code> · <code>crash</code> · <code>permission_before</code> · <code>permission_result</code></p>
<h2 id="icons">图标定义（SVG / 图片 / 外部 URL）</h2>
<p>插件可以用 <b>SVG 矢量</b>、<b>包内图片</b>（png/webp/jpg）或<b>外部图片 URL</b> 定义图标，不再局限于宿主内置的 drawable 名。四个入口：</p>
<table>
<thead><tr><th>位置</th><th>清单字段</th><th>示例</th></tr></thead>
<tbody>
<tr><td>底部导航栏（内置页签）</td><td><code>contributes.navIcons</code></td><td><code>{ "全部": "icons/all.svg", "免费": "https://…/free.png" }</code></td></tr>
<tr><td>底部导航栏（插件页签）</td><td><code>contributes.tabs[].icon</code></td><td><code>{ "title": "我的面板", "page": "panel.html", "icon": "icons/panel.svg" }</code></td></tr>
<tr><td>首页功能格 / 列表图标</td><td><code>contributes.icons</code></td><td><code>{ "示例工具": "icons/star.svg" }</code></td></tr>
<tr><td>主题包</td><td>主题 JSON 的 <code>icons</code> 对象</td><td><code>"icons": { "全部": "icons/all.svg" }</code></td></tr>
</tbody>
</table>
<p><b>图标写法</b>（一个字符串，自动判类型）：内置 drawable 名（<code>ic_nav_all</code>，兼容旧写法）、包内相对路径（<code>icons/x.svg</code> / <code>icons/x.png</code>）、外部 <code>https://…</code>（下载后缓存到 <code>files/plugin_icons/</code>，2 MB 上限、8 秒超时、失败 60 秒冷静期，断网可用上次的）、内联 <code>&lt;svg&gt;…&lt;/svg&gt;</code>、<code>data:image/svg+xml;base64,…</code>。</p>
<p><b>SVG 支持范围</b>（宿主内置渲染器，零第三方依赖）：<code>viewBox</code> / <code>width</code> / <code>height</code>；<code>path</code>（完整 d 语法）；<code>circle / ellipse / rect / line / polyline / polygon</code>；<code>fill</code> / <code>stroke</code> / <code>stroke-width</code> / <code>stroke-linecap</code> / <code>stroke-linejoin</code> / <code>fill-rule</code>；<code>transform</code>（translate / rotate / scale）与 <code>g</code> 分组。渐变、滤镜、文本、use、clipPath 不支持（遇到跳过不崩）。</p>
<p>图标统一按当前强调色着色（单色 tint），与内置 vector 图标观感一致；加载失败或未配置时自动退回内置图标，不影响原界面。切换主题或启停插件会清图标缓存并刷新导航栏。</p>

<h2 id="settings">contributes.settings 项字段</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="host-script.html#settings">宿主 JS 运行时 · 设置项</a>；本页只留字段名速查。</p>
<p><code>key</code> · <code>title</code> · <code>desc</code> · <code>type</code> · <code>default</code> · <code>options</code> · <code>label</code> · <code>placeholder</code> · <code>service</code></p>
<h2 id="backdrop">主题自绘背景字段</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="theme.html#backdrop">主题包规范 · 主题自绘背景</a>；本页只留字段名速查。</p>
<p><code>backdrop</code> · <code>backdropOpacity</code> · <code>script</code></p>
<h2 id="slotslist">插槽点一览</h2>
<table>
<thead><tr><th>插槽</th><th>位置</th><th>渲染方式</th></tr></thead>
<tbody>
<tr><td><code>slot:home.header</code></td><td>首页，工具列表标题之前</td><td>声明式组件（Compose）</td></tr>
<tr><td><code>slot:home.footer</code></td><td>首页，页脚之前</td><td>声明式组件（Compose）</td></tr>
<tr><td><code>slot:about.top</code></td><td>关于页顶部</td><td>声明式组件（Compose）</td></tr>
<tr><td><code>slot:about.footer</code></td><td>关于页底部</td><td>声明式组件（Compose）</td></tr>
<tr><td><code>slot:report.top</code></td><td>年度总结页顶部</td><td>声明式组件（Compose）</td></tr>
<tr><td><code>slot:settings.top</code></td><td>设置页（个性化 / 界面与主题）顶部</td><td>声明式组件（Compose）</td></tr>
<tr><td><code>slot:settings.extra</code></td><td>设置页「插件设置」入口行</td><td>条目按钮行（点开 url 或调服务）</td></tr>
<tr><td><code>slot:global.bottom</code></td><td>所有 Activity 底部</td><td>插件条目条（自动挂载）</td></tr>
<tr><td><code>slot:&lt;Activity简单类名&gt;.bottom</code></td><td>指定页面底部，如 <code>slot:ExportActivity.bottom</code></td><td>插件条目条（自动挂载）</td></tr>
<tr><td><code>slot:home.bottom</code></td><td>首页末尾「插件扩展」分组</td><td>旧版条目列表（兼容保留）</td></tr>
<tr><td><code>slot:about.bottom</code></td><td>关于页末尾「插件扩展」区块</td><td>旧版条目列表（兼容保留）</td></tr>
</tbody>
</table>
<p>登记方式：清单 <code>contributes.slots</code>，或 JS <code>AFF.provide / AFF.provideComponent</code>，或原生 <code>onProvideSlots()</code> 返回 JSON 数组。条目字段见<a href="#slots">插槽与声明式组件</a>；<code>action</code> 可写 <code>open:page</code> / <code>url:&lt;地址&gt;</code> / <code>service:&lt;服务名&gt;</code>。</p>

<h2 id="events">事件列表</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="host-script.html#events">宿主 JS 运行时 · 事件列表</a>；本页只留字段名速查。</p>
<p><code>app_start</code> · <code>""</code> · <code>export_before</code> · <code>{"dir":"/path/to/world"}</code> · <code>export_options</code> · <code>{"opts":"...","dir":"...","min":[x,y,z],"max":[x,y,z]}</code> · <code>export_grid</code> · <code>{"dir","obj","mtl","tex","ok","min","max"}</code> · <code>export_texture</code> · <code>export_after</code> · <code>{"ok":bool,"report":"...","zip":"..."}</code></p>
<h2 id="aff">宿主 JS 运行时 AFF</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="host-script.html#api">宿主 JS 运行时 · AFF 全量 API</a>；本页只留字段名速查。</p>
<p><code>AFF.on(ev, fn)</code> · <code>ev:string, fn:(payload)=&gt;void|object</code> · <code>AFF.on('export_after', fn)</code> · <code>AFF.off(ev)</code> · <code>ev:string</code> · <code>AFF.off('app_start')</code> · <code>AFF.log(msg)</code> · <code>AFF.log('hi')</code> · <code>AFF.toast(msg)</code> · <code>AFF.toast('已保存')</code> · <code>AFF.info()</code> · <code>{ok,id,name,version}</code> · <code>AFF.info().version</code> · <code>AFF.theme()</code> · <code>{dark:boolean}</code> · <code>var dark = AFF.theme().dark</code> · <code>AFF.provide(point,id,title,desc)</code> · <code>AFF.provide('slot:about.footer','x','标题','说明')</code> · <code>AFF.provideComponent(point,id,title,desc,comp)</code> · <code>AFF.provideComponent('slot:home.header','b','横幅','',{type:'card',title:'你好'})</code> · <code>AFF.registerService(name, fn)</code> · <code>name:string, fn:(args)=&gt;string</code> · <code>AFF.registerService('p.greet', fn)</code> · <code>AFF.callService(name, args)</code></p>
<h2 id="native">原生 v2 接口</h2>
<p>完整字段表、取值、示例与边界已合并到 <a href="native.html#contract">原生插件开发指南 · 入口类契约</a>；本页只留字段名速查。</p>
<p><code>onLoad</code> · <code>public static void onLoad()</code> · <code>onEvent</code> · <code>public static String onEvent(String event, String args)</code> · <code>onProvideSlots</code> · <code>public static String onProvideSlots()</code> · <code>onRegisterServices</code> · <code>public static String onRegisterServices()</code> · <code>invoke</code> · <code>public static String invoke(String method, String args)</code></p>
<h2 id="codes">错误码</h2>
<table>
<thead><tr><th>code</th><th>含义</th><th>处理</th></tr></thead>
<tbody>
<tr><td><code>NO_SERVICE</code></td><td>服务名未注册</td><td>检查注册方是否启用、脚本顶层是否调用了 <code>AFF.registerService</code></td></tr>
<tr><td><code>DISABLED</code></td><td>插件被停用 / 云控下架 / 总开关关闭</td><td>停用即失效，不是 bug</td></tr>
<tr><td><code>NO_RUNTIME</code></td><td>JS 运行时未就绪或脚本未加载</td><td>确认清单 <code>script</code> 存在</td></tr>
<tr><td><code>ERROR</code></td><td>插件内部抛错</td><td>看 logcat <code>MwPlugin:&lt;id&gt;</code></td></tr>
<tr><td><code>BAD_JSON</code></td><td>返回不是合法 JSON</td><td>服务函数返回字符串</td></tr>
<tr><td><code>PERM_DENIED</code></td><td>未声明对应权限（含 jobs.read/write、inbox.read、plugins.read/manage），或 <code>cloudGet</code> 的 key 不是自己前缀</td><td>补 <code>permissions</code>；cloudGet 用 <code>plugin_&lt;flagId&gt;_*</code></td></tr>
<tr><td><code>ONLY_HTTP</code></td><td>URL 不是 http/https 开头</td><td>补协议头</td></tr>
<tr><td><code>TOO_LARGE</code></td><td>单次数据超过 64 MB</td><td>分片读写</td></tr>
<tr><td><code>NETWORK</code></td><td>网络异常</td><td>看返回的 <code>error</code>；连接 30 秒、读取 120 秒</td></tr>
<tr><td><code>CANCELLED</code></td><td>pickFile 被取消或 600 秒未选择</td><td>正常流程</td></tr>
<tr><td><code>READ_FAILED</code> / <code>WRITE_FAILED</code></td><td>文件流打开 / 写入失败</td><td>确认文件仍在、剩余空间足够</td></tr>
<tr><td><code>BAD_NAME</code> / <code>BAD_PATH</code> / <code>BAD_KEY</code> / <code>BAD_ID</code> / <code>BAD_ARGS</code></td><td>参数为空或路径非法（含 <code>..</code> 越界）</td><td>只传合法相对路径与非空参数</td></tr>
<tr><td><code>NOT_FOUND</code> / <code>NO_INTENT</code></td><td>目标不存在 / 网页条目没有本地页面</td><td>用 <code>hostTools()</code> 查 key；网页条目用 <code>openUrl</code></td></tr>
<tr><td><code>NO_NATIVE</code></td><td>调用 submitJob / schedule 但没有 <code>native.service</code></td><td>补 <code>native</code> 并放 dex</td></tr>
<tr><td><code>JOB_DENIED</code></td><td>任务中心被云控关闭或尚未初始化</td><td>等任务中心可用再试</td></tr>
</tbody>
</table>
<p>能力桥 <code>window.AFFPlugin</code> 的全部 70+ 个方法见 <a href="api.html">插件 API 参考</a>。</p>
""",
}

PAGES['plugin/manifest.html'] = {
    "title": '插件清单、目录与打包发布',
    "desc": 'manifest.json 字段与 contributes 全表、标准目录与路径规则、体积上限与加载环境；打包成 zip 的步骤、四合一示例包、导入手机、版本更新与分发反馈。',
    "plain": '清单就是插件的身份证：写明它是谁、入口在哪、要什么权限、往工具箱里加什么。zip 根目录放 manifest.json，其余文件按清单里的相对路径摆，压好 zip 导入手机就装上了。',
    "toc": [('what', '清单是什么'), ('fields', '字段说明'), ('example', '完整示例'), ('rules', '校验与上限'), ('contrib', 'contributes 可写什么'), ('tree', '标准目录'), ('pathrules', '路径与引用规则'), ('limits', '包体积与文件限制'), ('webview', '入口页的加载环境'), ('readasset', '读取包内文件'), ('writes', '写文件的两个去处'), ('publish', '打包与发布'), ('encoding', '文本与编码')],
    "html": r"""
<h1>插件清单、目录与打包发布</h1>
<p class="lead">插件根目录必须有一个 <code>manifest.json</code>，其余文件按清单里的相对路径摆放。这一页覆盖从写清单、摆目录、校验限制到打包成 zip 导入手机的全过程。</p>
<h2 id="what">清单是什么</h2>
<p>每个 zip 的根目录放一个 <code>manifest.json</code>（UTF-8 JSON，≤ 1 MB）。<code>entry</code>、<code>icon</code>、<code>contributes.*.file</code> 等路径都相对插件根目录，最终必须能对应到包里的真实文件。字段的类型、默认值与完整语义见 <a href="reference.html#manifest">全量参考 · manifest</a>，这里只讲怎么用与校验规则。</p>

<h2 id="fields">字段说明</h2>
<table>
<thead><tr><th>字段</th><th>必填</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>id</code></td><td>是</td><td>小写字母 / 数字 / 点，至少两段，如 <code>com.example.skinhelper</code>。不能以 <code>plugin_</code> 或 <code>plugin.</code> 开头，不能与内置功能 key 冲突</td></tr>
<tr><td><code>name</code></td><td>是</td><td>显示名</td></tr>
<tr><td><code>version</code></td><td>是</td><td>数字版本，如 <code>1.0</code> 或 <code>1.0.0</code>；同 id 只允许升或相同，降级要强制</td></tr>
<tr><td><code>apiVersion</code></td><td>否</td><td>默认 1；高于应用支持的值会被拒装</td></tr>
<tr><td><code>minAppVersion</code></td><td>否</td><td>最低应用 versionCode（预留字段，当前仅保存）</td></tr>
<tr><td><code>entry</code></td><td>是</td><td>入口 HTML，如 <code>assets/index.html</code>；不能是绝对路径或含 <code>..</code></td></tr>
<tr><td><code>script</code></td><td>否</td><td>宿主 JS 运行时入口脚本（≤ 512 KB），如 <code>main.js</code>；见 <a href="host-script.html">宿主 JS 运行时</a></td></tr>
<tr><td><code>icon</code></td><td>否</td><td>图标路径；写了就必须存在</td></tr>
<tr><td><code>description</code></td><td>否</td><td>一句话说明</td></tr>
<tr><td><code>author</code></td><td>否</td><td><code>{"name":"作者","homepage":"https://..."}</code></td></tr>
<tr><td><code>permissions</code></td><td>否</td><td>能力声明，见 <a href="api.html">API</a> 与 <a href="lifecycle.html#perm">权限</a></td></tr>
<tr><td><code>native</code></td><td>否</td><td><code>{"service":"插件入口类","libs":["lib/libx.so"],"abi":["arm64-v8a"]}</code>；<code>service</code> 不能以 <code>com.mineways.</code> 开头；ABI 不设白名单</td></tr>
<tr><td><code>screenOrientation</code></td><td>否</td><td><code>auto</code>（默认）/ <code>portrait</code> / <code>landscape</code></td></tr>
<tr><td><code>hideSourceBar</code></td><td>否</td><td>默认 false；true 时插件页不显示来源条</td></tr>
<tr><td><code>hideWatermark</code></td><td>否</td><td><b>v5.67+</b>：默认 false；true 时隐藏宿主界面背景水印（也可写 <code>contributes.hideWatermark</code>），停用插件即恢复</td></tr>
<tr><td><code>depends</code></td><td>否</td><td>依赖声明（当前仅保存，不做依赖检查）</td></tr>
<tr><td><code>contributes</code></td><td>否</td><td>贡献内容：tools / sites / theme / themes / settings / content / inject / ui / icons / navIcons / tabs / slots / pages / links / overrides / probe，逐字段见 <a href="reference.html#contributes">全量参考</a></td></tr>
</tbody>
</table>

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
    "themes": [{ "file": "themes/festival.json", "name": "新春节庆 · 朱砂鎏金" }],
    "settings": [
      { "key": "glow", "title": "发光描边", "desc": "给卡片加一圈发光边", "type": "switch", "default": true },
      { "key": "mode", "title": "配色模式", "type": "choice", "default": "soft",
        "options": [ { "value": "soft", "label": "柔和" }, { "value": "hard", "label": "锐利" } ] }
    ],
    "slots": [
      { "point": "slot:home.header", "id": "skin-banner", "title": "皮肤助手横幅", "action": "component",
        "icon": "icons/star.svg",
        "component": { "type": "card", "title": "皮肤助手", "desc": "一句话说明",
          "children": [ { "type": "button", "label": "打开", "primary": true, "action": "open:com.example.skinhelper" } ] } }
    ],
    "pages": [
      { "target": "ExportActivity", "entry": "pages/override.html", "mode": "override", "priority": 10 }
    ],
    "content": [{ "key": "tutorial", "title": "教程合集", "file": "data/tutorial.json" }],
    "overrides": [{ "target": "save-to-model", "title": "存档转模型（增强）", "desc": "由插件补充说明" }],
    "inject": [{ "pages": ["plugin", "web:*"], "css": "inject/a.css", "js": "inject/a.js" }],
    "tabs": [{ "title": "皮肤面板", "page": "assets/panel.html", "icon": "icons/panel.svg" }],
    "icons": { "真实世界生成": "icons/icon_real.svg" },
    "navIcons": { "全部": "icons/all.svg" },
    "links": [{ "actions": ["probe"], "script": "probe.js", "hosts": ["example.github.io"], "transparent": true, "timeout": 8000 }],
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
  <li><code>entry</code> 不能是绝对路径或含 <code>..</code>；包内必须存在该文件；<code>icon</code> 写了就必须存在。</li>
  <li><code>native.service</code> 不能以 <code>com.mineways.</code> 开头；<code>native.libs</code> 列出的每个 so 都必须存在。</li>
  <li>包大小 ≤ 2 GB、文件数 ≤ 200000、解压后总量 ≤ 4 GB；含 <code>..</code> 或绝对路径的条目（zip slip）→ 拒装。</li>
  <li>最多安装 500 个插件；同 id 降级需要强制覆盖；含敏感符号的 dex/so 直接拒装（见 <a href="review.html">安全与审核规范</a>）。</li>
</ul>

<h2 id="contrib">contributes 可写什么</h2>
<table>
<thead><tr><th>键</th><th>结构</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>tools</code></td><td><code>[{key,title,desc}]</code></td><td>生成网页功能入口，点开进入插件页；功能键 <code>plugin_&lt;id&gt;_&lt;key&gt;</code></td></tr>
<tr><td><code>sites</code></td><td><code>[{title,desc,url,cat}]</code></td><td>在线工具站点；<code>cat</code> 缺省 <code>w_sinc</code></td></tr>
<tr><td><code>theme</code> / <code>themes</code></td><td><code>{file,name}</code> / <code>[{file,name}]</code></td><td>主题包 JSON，可多套；选中后全局生效。见 <a href="theme.html">主题包规范</a></td></tr>
<tr><td><code>settings</code></td><td><code>[{key,title,desc,type,default,…}]</code></td><td>设置页插件项，8 种控件。见 <a href="host-script.html#settings">设置项</a></td></tr>
<tr><td><code>content</code></td><td><code>[{key,title,file}]</code></td><td>内容包文件，插件用 <code>pluginAssetRead</code> 读取</td></tr>
<tr><td><code>overrides</code></td><td><code>[{target,title,desc}]</code></td><td>覆盖内置/插件条目的标题与描述（云控优先级更高）</td></tr>
<tr><td><code>inject</code></td><td><code>[{pages,css,js}]</code></td><td>注入页面；<code>pages</code> 可用 <code>["plugin"]</code>、<code>["web:*"]</code>、<code>["*"]</code>、<code>["web:blockbench"]</code> 等；单文件 ≤ 8 MB。见 <a href="inject.html">页面注入</a></td></tr>
<tr><td><code>tabs</code></td><td><code>[{title,page,icon,replace,hidden,order,fullBleed}]</code></td><td>底部导航页签，最多 4 个；<code>replace</code> 顶替内置页签，<code>hidden/order</code> 控制显隐与排序，<code>fullBleed</code> 不要宿主标题条。见 <a href="native-ui.html#tabs">页签</a></td></tr>
<tr><td><code>ui</code></td><td><code>[{page,find,set,icon,image,add,remove,replace,move}]</code></td><td>原生界面全开放改写。见 <a href="native-ui.html">原生界面改写</a></td></tr>
<tr><td><code>icons</code> / <code>navIcons</code></td><td><code>{"条目标题": "图标规格"}</code> / <code>{"全部": "图标规格"}</code></td><td>换首页功能图标 / 底部导航内置页签图标。见 <a href="reference.html#icons">图标定义</a></td></tr>
<tr><td><code>slots</code></td><td><code>[{point,id,title,desc,action,url,icon,component}]</code></td><td>插槽条目与声明式组件。见 <a href="reference.html#slots">插槽与组件</a></td></tr>
<tr><td><code>pages</code></td><td><code>[{target,type,entry,class,dex,mode,priority}]</code></td><td>整页接管内置界面：<code>type:web</code> 用 <code>entry</code> 网页，<code>type:native</code> 用 <code>class</code> + <code>dex</code>（继承 <code>aff.api.NativePage</code>）。见 <a href="native-ui.html#override">页面接管</a></td></tr>
<tr><td><code>nav</code></td><td><code>{bar,hidden,order,titles,icons}</code></td><td>底栏配置；<code>bar=plugin</code> 隐藏原生底栏由插件自绘。见 <a href="host-bridge.html">宿主桥</a></td></tr>
<tr><td><code>styles</code></td><td><code>{"home.card":{...}, …}</code></td><td>九个组件样式槽位，支持 remove/replace/add；与主题 JSON 的 styles 合并。见 <a href="theme.html#tokens">主题令牌与样式槽位</a></td></tr>
<tr><td><code>strings</code></td><td><code>[{find,replace,match,page}]</code> / object</td><td>统一文案引擎，优先级高于 ui 规则；支持占位符与冲突报告。见 <a href="native-ui.html#find">原生界面改写</a></td></tr>
<tr><td><code>nav</code></td><td><code>{bar,hidden,order,titles,icons}</code></td><td>底栏配置；<code>bar=plugin</code> 隐藏原生底栏由插件自绘。见 <a href="host-bridge.html">宿主桥</a></td></tr>
<tr><td><code>styles</code></td><td><code>{"home.card":{...}, …}</code></td><td>九个组件样式槽位，支持 remove/replace/add；与主题 JSON 的 styles 合并。见 <a href="theme.html#tokens">主题令牌与样式槽位</a></td></tr>
<tr><td><code>strings</code></td><td><code>[{find,replace,match,page}]</code> / object</td><td>统一文案引擎，优先级高于 ui 规则；支持占位符与冲突报告。见 <a href="native-ui.html#find">原生界面改写</a></td></tr>
<tr><td><code>links</code></td><td><code>[{actions,script,hosts,transparent,timeout}]</code></td><td>通用协议联动 <code>aff://</code>。见 <a href="links.html">协议联动</a></td></tr>
<tr><td><code>probe</code></td><td>object</td><td>旧版教程探针声明（兼容保留）</td></tr>
</tbody>
</table>

<h2 id="tree">标准目录</h2>
<pre><code>my-plugin.zip
├─ manifest.json           # 必须有，且在 zip 根
├─ assets/                 # 可选：入口页与前端资源
│  ├─ index.html
│  ├─ app.js
│  └─ style.css
├─ main.js                 # 可选：宿主 JS 运行时脚本（manifest.script）
├─ pages/                  # 可选：页面接管 / 页签用的网页
├─ themes/                 # 可选：主题包 JSON / JS 主题 / 自绘背景
│  ├─ seed.json
│  └─ backdrop.html
├─ data/                   # 可选：内容包数据
├─ inject/                 # 可选：注入用 CSS / JS
├─ icons/                  # 可选：SVG / PNG 图标（navIcons / icons / tabs）
├─ classes.dex             # 可选：原生 dex（根目录任意 *.dex 都会加入类路径）
└─ lib/                    # 可选：原生 so（与 native.libs 写法保持一致）</code></pre>
<p>目录名没有硬性要求——<code>entry</code>、<code>icon</code>、<code>theme.file</code>、<code>content[].file</code>、<code>inject[].css/js</code>、<code>native.libs</code> 都是相对插件根目录的路径，只要写到真实文件即可。</p>

<h2 id="pathrules">路径与引用规则</h2>
<ul>
  <li>所有路径使用 <code>/</code> 分隔；安装时会拒绝绝对路径（以 <code>/</code> 开头）与包含 <code>..</code> 的条目（zip slip）。</li>
  <li>路径以 <code>./</code> 开头会被规范化去掉；<code>manifest.json</code>、<code>./manifest.json</code> 都认。</li>
  <li><code>entry</code> 必须是相对路径且不能含 <code>..</code>，包内必须有对应文件。</li>
  <li><code>icon</code> 写了就必须存在；<code>native.libs</code> 列出的每个 so 都必须存在。</li>
  <li><code>theme.file</code> / <code>content[].file</code> / <code>inject[].css|js</code> 缺失时：主题/内容包不会被列出或读取失败；注入按失败计数（连续 3 次熔断）。</li>
  <li>清单里 <code>id</code> 不能与内置本地功能 key 冲突，也不能以 <code>plugin_</code> 开头。</li>
</ul>

<h2 id="limits">包体积与文件限制</h2>
<table>
<thead><tr><th>项目</th><th>上限</th></tr></thead>
<tbody>
<tr><td>zip 包体积</td><td>2 GB</td></tr>
<tr><td>解压后总体积</td><td>4 GB</td></tr>
<tr><td>zip 条目数（文件 + 目录）</td><td>200000</td></tr>
<tr><td>已安装插件数量</td><td>500 个</td></tr>
<tr><td><code>manifest.json</code> 大小</td><td>1 MB</td></tr>
<tr><td>宿主脚本 <code>script</code> / 主题文件 / 自绘背景</td><td>512 KB</td></tr>
<tr><td>原生 dex / so 单文件（扫描）</td><td>256 MB；超过会被判为不通过</td></tr>
<tr><td>注入 CSS / JS 单文件</td><td>8 MB</td></tr>
<tr><td>内容包 / 包内资源读取（<code>pluginAssetRead</code>）</td><td>64 MB / 次</td></tr>
<tr><td>下载目录写入（<code>saveFile</code>）</td><td>64 MB / 次（base64 解码后的字节）</td></tr>
<tr><td>外部背景图 / 外部图标（下载）</td><td>30 MB / 2 MB</td></tr>
</tbody>
</table>
<p class="note">条目的体积按 zip 头里记录的大小累加；解压时还会再按实际写出字节校验一次。</p>

<h2 id="webview">入口页的加载环境</h2>
<ul>
  <li>入口页用 <code>file://</code> 加载：WebView 开启 JavaScript、file access、从 file URL 访问与跨域访问、DOM Storage、Database、媒体自动播放；关闭缩放与桌面模式，文字缩放固定 100%。</li>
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
<table>
<thead><tr><th>去处</th><th>桥方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td>公共下载目录（用户可见）</td><td><code>saveFile(name, base64)</code></td><td>写到 <code>Download/MinewaysMobile/插件/&lt;插件名&gt;/</code>，<code>name</code> 可带子目录（如 <code>tex/a.png</code>）；需要 <code>storage.write</code> 权限；返回 <code>{ok,path,size}</code></td></tr>
<tr><td>插件专属数据目录（私有）</td><td><code>pluginWriteFile(rel, base64)</code> 等四个方法</td><td>写到 <code>files/plugin_data/&lt;flagId&gt;/</code>，可建子目录、读/列/删；无需权限；适合缓存、配置、数据库文件</td></tr>
</tbody>
</table>
<p>读用户选的文件用 <code>pickFile(mime)</code>（需要 <code>storage.read</code>），一次最多 64 MB。详细示例见 <a href="content.html">内容包与插件数据</a>。</p>

<h2 id="publish">打包与发布</h2>
<p class="lead-inner">插件就是一个 zip：根目录放 <code>manifest.json</code>，其余资源按清单里写的路径摆放。</p>

<h3 id="pub-sample">示例包</h3>
<ul>
  <li>应用仓库里的 <code>plugin-sample/</code> 是源码目录；打包好的四合一示例在 <code>产物/plugin-sample-fourinone.zip</code>。</li>
  <li>它同时演示：网页工具（示例工具）、站点、两套主题（普通示例主题 + 新春节庆覆盖）、内容包、只作用于插件页的注入、5 种设置项控件、插件页签、SVG 图标（navIcons / icons / tabs）、页面接管（<code>pages/override.html</code> 接管 ExportActivity）、首页插槽组件（<code>slots</code> + <code>AFF.provideComponent</code>）与管理流程钩子（<code>main.js</code>），共 12 个文件。</li>
  <li>可以直接导入手机看效果，再改成自己的；新能力（宿主工具、任务、定时、数据目录、节庆令牌）按 <a href="api.html">API</a> 在页面脚本里调用即可。</li>
</ul>

<h3 id="pub-zip">打包步骤</h3>
<ol class="steps">
  <li>新建一个文件夹，按上面的结构放 <code>manifest.json</code> 与资源。</li>
  <li>写清单：<code>id</code> 用反向域名；<code>entry</code> 指向入口 HTML；需要能力就在 <code>permissions</code> 里写。</li>
  <li>在文件夹<b>内部</b>全选所有文件与目录压缩成 zip（不要把外层文件夹一起压进去，<code>manifest.json</code> 必须在 zip 根目录）。</li>
  <li>可选自检：<code>python -c "import zipfile;print(zipfile.ZipFile('my-plugin.zip').namelist())"</code> 确认第一项是 <code>manifest.json</code>。</li>
</ol>

<h3 id="pub-install">导入到手机</h3>
<ol class="steps">
  <li>把 zip 传到手机。</li>
  <li>应用：关于 → 快捷入口 → 插件中心 →「导入插件（.zip）」→ 选包。</li>
  <li>等待安装结果弹窗：成功会显示插件名与版本；失败会写明原因（如敏感符号拒装、zip slip、缺少入口）。</li>
  <li>导入后首页工具卡 / 在线工具站点 / 插件中心主题选项随即出现；带原生入口的插件还会收到 <code>event:app_start</code>。新增底部页签需要重启应用后生效。</li>
</ol>

<h3 id="pub-version">版本与更新</h3>
<ul>
  <li>同 id 新版本直接导入即可覆盖安装（只保留最新版本目录）；降级需要强制覆盖（当前界面会提示「已有更高版本」）。</li>
  <li>升级会保留用户的启用状态与插件存储数据。</li>
  <li>每个插件包会记录 SHA-256，可在插件中心列表中核对版本信息。</li>
</ul>

<h3 id="pub-share">分发与反馈</h3>
<ul>
  <li>没有插件商店：把 zip 放在你能控制的地方（网盘 / 聊天 / 仓库 Release），让用户手动导入。</li>
  <li>安装时提醒用户：只装可信来源的插件——插件页跑在 WebView 里，原生插件还有独立进程，恶意包能在自己范围内做它声明的事。</li>
  <li>需要反馈或申请收录：发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>。</li>
</ul>

<h2 id="encoding">文本与编码</h2>
<ul>
  <li><code>manifest.json</code> 与主题 / 内容 JSON 用 UTF-8。</li>
  <li>zip 条目名用 UTF-8 最稳；Windows 压缩工具若产生 GBK 文件名，个别中文路径可能变化，建议用脚本打包。</li>
  <li>所有传给桥的 base64 都是标准 base64（<code>Base64.NO_WRAP</code> 输出）；空文件也会正常处理。</li>
</ul>
""",
}

PAGES['plugin/api.html'] = {
    "title": '插件 API 参考',
    "desc": 'window.AFFPlugin 70+ 个桥方法全量说明与可复制示例：信息/主题/节庆、存储、文件、网络、宿主工具、插件互调、后台任务定时、数据目录、云控与错误码。',
    "plain": '插件页里用 window.AFFPlugin 调宿主能力，方法都是同步的；按「要做什么」找到对应那一节，抄示例改参数即可。',
    "html": r"""
<h1>插件 API 参考</h1>
<p class="lead">插件页里用 <code>window.AFFPlugin</code> 调宿主能力。共 70+ 个桥方法，全部同步返回（JS 桥线程执行），失败返回错误码 JSON。可复制的场景脚本并入本页各节的示例；插槽、钩子、事件等清单侧字段见 <a href="reference.html">全量参考</a>。</p>

<h2 id="init">怎么用</h2>
<pre><code>var info = JSON.parse(window.AFFPlugin.getInfo());
window.AFFPlugin.storageSet('note', 'hello');
window.AFFPlugin.toast('已保存');
var tools = JSON.parse(window.AFFPlugin.hostTools());

// 统一处理结果
function call(fn) {
  var r = fn();
  if (typeof r === 'string') { try { r = JSON.parse(r); } catch (e) { r = { ok: false, code: 'BAD_JSON' }; } }
  if (r && r.ok === false) console.warn('调用失败', r.code || r.error);
  return r;
}</code></pre>
<p>页面还会收到宿主推送的 <code>window.__AFF_THEME__ = {dark, accent, gilt, bg, flow, onAccent, festival, style, …}</code>（整套节庆令牌），可在自己的页面里跟随深浅色与节庆主题；切换时派发 DOM 事件 <code>affthemechange</code>。主题包 HTML 里还可以直接用注入的 CSS 变量 <code>--aff-accent / --aff-gilt / --aff-bg / --aff-ink / --aff-on-accent</code> 等（见 <a href="theme.html#festival">主题包规范</a>）。</p>
<div class="callout"><b>base64 小工具</b>：<code>btoa(unescape(encodeURIComponent(str)))</code> 把中文文本安全转成 base64；读回时用 <code>decodeURIComponent(escape(atob(b64)))</code>。</div>

<h2 id="basic">基础信息与存储</h2>
<table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>getInfo()</code></td><td>无</td><td>返回 JSON 字符串：<code>{ok,id,name,version,theme}</code></td></tr>
<tr><td><code>theme()</code></td><td>无</td><td>返回当前主题：<code>{dark,accent,text,bg,pluginTheme?,festival,style,gilt,giltHi,flow,onAccent,intensity,petal,motif,window}</code>；选了主题包时 accent 用主题色并带 <code>pluginTheme</code></td></tr>
<tr><td><code>festival()</code></td><td>无</td><td>当前节庆令牌（与 theme() 同源但多一个 <code>ok</code>）</td></tr>
<tr><td><code>festivalOn(ev, cb)</code></td><td>无</td><td>订阅节庆切换：<code>ev</code> 写 <code>'change'</code>，<code>cb</code> 是页面上的函数名（宿主调 <code>window.__affFestival(tokens, cb)</code>）；返回 boolean</td></tr>
<tr><td><code>festivalSet(json)</code></td><td><code>storage.write</code></td><td>临时覆盖节庆令牌（JSON 字符串，空串清除），只在本次进程有效、不改云控；返回 boolean</td></tr>
<tr><td><code>festivalIntensity(v)</code></td><td><code>storage.write</code></td><td>临时改节庆强度 0–150，<code>-1</code> 取消覆盖；返回 boolean</td></tr>
<tr><td><code>hostState()</code></td><td>无</td><td>宿主当前功能页状态：<code>{ok,alive,foreground,lastActivity,lastAt,fresh}</code>，供探测插件自检</td></tr>
<tr><td><code>themeSchema()</code> / <code>themeDebug()</code></td><td>无</td><td>主题令牌表（167 项字段与说明）/ 当前生效令牌快照</td></tr>
<tr><td><code>uiSchema()</code> / <code>uiDebug()</code></td><td>无</td><td>组件样式槽位、底栏 token、文案引擎语义 / 当前生效 styles、文案命中与冲突报告</td></tr>
<tr><td><code>themeSchema()</code> / <code>themeDebug()</code></td><td>无</td><td>主题令牌表（167 项字段与说明）/ 当前生效令牌快照</td></tr>
<tr><td><code>uiSchema()</code> / <code>uiDebug()</code></td><td>无</td><td>组件样式槽位、底栏 token、文案引擎语义 / 当前生效 styles、文案命中与冲突报告</td></tr>
<tr><td><code>storageGet(key)</code></td><td>无</td><td>返回 JSON 字符串：<code>{ok,value}</code>（不存在时 value 为 null）</td></tr>
<tr><td><code>storageSet(key, value)</code></td><td>无</td><td>写入插件自己的偏好（<code>aff_plugin_&lt;flagId&gt;</code>），返回 boolean</td></tr>
<tr><td><code>storageRemove(key)</code></td><td>无</td><td>删除一个键，返回 boolean</td></tr>
<tr><td><code>toast(msg)</code></td><td>无</td><td>宿主风格提示</td></tr>
<tr><td><code>confirm(title, message)</code></td><td>无</td><td>宿主风格确认框，同步返回 <code>{"ok":true,"value":true|false}</code>（最长等 600 秒）</td></tr>
<tr><td><code>log(msg)</code></td><td>无</td><td>写 logcat，tag 为 <code>MwPlugin:&lt;id&gt;</code></td></tr>
</tbody>
</table>
<pre><code>// 确认框（同步返回用户选择）
var c = call(function () { return api.confirm('清空缓存', '确定清空本地缓存？'); });
if (c.value) { /* 用户点确定 */ }

// 节庆：读令牌 + 订阅切换
var f = call(function () { return api.festival(); });
document.documentElement.style.setProperty('--accent', f.accent);
window.onFestival = function (tokens) { console.log('节庆切换', tokens.style, tokens.festival); };
api.festivalOn('change', 'onFestival');</code></pre>

<h2 id="device">文件 / 分享 / 通知 / 系统</h2>
<table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>pickFile(mime)</code></td><td><code>storage.read</code></td><td>系统文件选择器（SAF）；返回 <code>{ok,name,size,base64}</code>（≤ 64 MB，等待最长 600 秒）；取消返回 <code>{"ok":false,"code":"CANCELLED"}</code></td></tr>
<tr><td><code>saveFile(name, base64)</code></td><td><code>storage.write</code></td><td>写 <code>Download/MinewaysMobile/插件/&lt;插件名&gt;/name</code>，<b>name 可带子目录</b>（如 <code>tex/a.png</code>），≤ 64 MB；返回 <code>{ok,path,size}</code></td></tr>
<tr><td><code>share(text)</code></td><td><code>share</code></td><td>系统分享文本，返回 boolean</td></tr>
<tr><td><code>copy(text)</code></td><td><code>clipboard</code></td><td>写入剪贴板，返回 boolean</td></tr>
<tr><td><code>clipboardGet()</code></td><td><code>clipboard</code></td><td>读取剪贴板文本（无内容返回空串）</td></tr>
<tr><td><code>notify(title, body)</code></td><td><code>notify</code></td><td>独立通知渠道 <code>plugin_&lt;flagId&gt;</code>；每日最多 2000 条，超出返回 false</td></tr>
<tr><td><code>vibrate(ms)</code></td><td>无</td><td>振动 1–5000 毫秒，返回 boolean</td></tr>
<tr><td><code>openUrl(url)</code></td><td>无</td><td>用系统浏览器打开 http/https/mailto/tel，返回 boolean</td></tr>
<tr><td><code>deviceInfo()</code></td><td>无</td><td>返回 <code>{ok,model,brand,manufacturer,sdk,release,abis,versionName,versionCode,package,dark}</code></td></tr>
</tbody>
</table>
<pre><code>// 选文件 → 另存到下载目录子目录
var f = call(function () { return api.pickFile('image/*'); });
if (f.ok) {
  var saved = call(function () { return api.saveFile('picked/' + f.name, f.base64); });
  console.log(saved.path, saved.size);
}

// 分享 / 剪贴板 / 通知 / 震动
api.share('来自插件的文字');
api.copy('要复制的内容');
api.notify('同步完成', '已更新 12 条记录');
api.vibrate(60);
var text = api.clipboardGet();

var t = call(function () { return api.theme(); });
document.documentElement.style.background = t.bg;
document.documentElement.style.color = t.text;
document.documentElement.style.setProperty('--accent', t.accent);</code></pre>
<p><code>pickFile(mime)</code> 的 mime 传 <code>*/*</code> 可选任意文件；传 <code>image/*</code>、<code>application/json</code> 等可过滤。JS 桥是同步调用，<code>pickFile</code> / <code>confirm</code> 在用户操作前会阻塞桥线程，这是正常的。</p>

<h2 id="net">网络请求</h2>
<p>需要 <code>network</code> 权限。支持 http / https，可带自定义请求头；响应与请求体上限 64 MB；连接超时 30 秒、读取超时 120 秒；自动跟随重定向。</p>
<table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>fetch(url, method, body)</code></td><td><code>network</code></td><td>宿主代理转发；返回 <code>{ok,status,body}</code>（code 为 2xx/3xx 时 ok 为 true）；错误返回 <code>{"ok":false,"code":"NETWORK"|"TOO_LARGE"|"ONLY_HTTP"}</code></td></tr>
<tr><td><code>fetchWithHeaders(url, method, body, headersJson)</code></td><td><code>network</code></td><td>同上，追加自定义请求头，例如 <code>{"Authorization":"Bearer x","X-Api-Key":"..."}</code></td></tr>
</tbody>
</table>
<pre><code>// GET
var g = call(function () { return api.fetch('https://httpbin.org/get', 'GET', ''); });
if (g.ok) { var data = JSON.parse(g.body); }

// POST JSON + 自定义请求头
var body = JSON.stringify({ name: 'note', value: 1 });
var h = JSON.stringify({ 'Authorization': 'Bearer YOUR_TOKEN', 'Content-Type': 'application/json' });
var r = call(function () { return api.fetchWithHeaders('https://example.com/api', 'POST', body, h); });
if (!r.ok) console.warn(r.code, r.error);</code></pre>
<ul>
  <li>响应是文本（UTF-8）；二进制请让服务端用 base64 返回。</li>
  <li>请求头 JSON 的键值都会原样作为 HTTP 头；无效 JSON 会被忽略但不报错。</li>
</ul>

<h2 id="host">宿主能力与插件互调</h2>
<p>整页接管（<code>fullBleed</code> / <code>contributes.pages</code>）另有一组宿主数据桥：<code>hostTab()</code> / <code>hostHome(tab,cat)</code> / <code>hostAbout()</code> / <code>hostApp()</code> / <code>hostPlaza()</code> / <code>hostPlazaState()</code> / <code>hostPlazaRefresh()</code> / <code>hostPlazaList(query,catsCsv,type,favOnly,page)</code> / <code>hostPlazaItem(id)</code> / <code>hostPlazaCollection(id)</code> / <code>hostPlazaCreator(id)</code> / <code>hostPlazaLibrary()</code> / <code>hostPlazaCacheStats()</code> / <code>hostPlazaCacheClear(scope)</code> / <code>hostRun(action,key,url)</code> / <code>hostRunAsync(action,key,url)</code> / <code>hostNav()</code> / <code>hostSelectTab(index)</code> / <code>hostAi(text)</code>，用来读宿主原生数据、自绘底栏并把点击交回宿主放行；返回字段、动作号、主题槽位与事件契约见 <a href="host-bridge.html">宿主桥与整页接管 API</a>。</p>
<p>原生整页接管（<code>contributes.pages[].type = "native"</code>）通过 <code>aff.api.NativeBridge.call(method, argsJson)</code> 调用同一批宿主桥（<code>argsJson</code> 为参数数组），控件读写用 <code>uiSnapshot / uiClick / uiSetText</code> 等，见 <a href="native-ui.html#native-page">原生 View 整页接管</a>。</p>
<table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>hostTools()</code></td><td>无</td><td>列出宿主可用功能（本地功能注册表 + 内置本地功能）：<code>{ok,tools:[{key,title,desc,flag,source}]}</code></td></tr>
<tr><td><code>openTool(key, argsJson)</code></td><td>无</td><td>打开宿主本地功能；<code>argsJson</code> 作为 Intent extras 合并。返回 <code>{ok}</code> 或 <code>BAD_KEY / NOT_FOUND / DISABLED / NO_INTENT</code></td></tr>
<tr><td><code>callPlugin(pluginId, method, args)</code></td><td>无</td><td>经宿主中转调用其它插件的原生入口，返回其字符串结果；失败返回 <code>BAD_ID / NOT_FOUND / DISABLED</code></td></tr>
</tbody>
</table>
<pre><code>// 1) 列出宿主可用功能，key 可直接传给 openTool
var list = call(function () { return api.hostTools(); });
console.log(list.tools.map(function (x) { return x.key + ' · ' + x.title; }).join('
'));

// 2) 打开宿主功能（带 Intent extras）
var r1 = call(function () { return api.openTool('export', null); });
if (r1 && r1.code === 'NOT_FOUND') console.warn('该功能当前不可用');
call(function () { return api.openTool('storage', '{"from":"plugin"}'); });

// 3) 调另一个插件的原生入口
var r2 = api.callPlugin('com.example.other', 'ping', 'hello');</code></pre>
<p>常见 key：<code>export</code>（存档转模型）、<code>plaza</code>（资源广场）、<code>storage</code>（存储中心）、<code>plugin_center</code>（插件中心）等；以 <code>hostTools()</code> 实际返回为准。用系统浏览器打开外部链接用 <code>openUrl(url)</code>。</p>


<h2 id="plaza-bridge">资源广场数据桥（5.83+）</h2>
<p>权限要求均为「无」，但在云控关闭广场 / 插件停用后所有调用立即返回失败。完整返回字段与示例见 <a href="host-bridge.html#plaza">宿主桥 · 资源广场数据桥</a>；原生接管页用 <code>NativeBridge.call</code> 调用同名方法。</p>
<table>
<thead><tr><th>方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>hostPlaza()</code></td><td>目录元数据：分类、精选、猜你喜欢、排行榜、创作者、合集、收藏 / 可更新 ID、开关 flags、版本与更新时间（只读磁盘快照）</td></tr>
<tr><td><code>hostPlazaRefresh()</code> / <code>hostPlazaState()</code></td><td>后台强制联网同步目录；轮询直到 <code>refreshing=false</code></td></tr>
<tr><td><code>hostPlazaList(query, catsCsv, type, favOnly, page)</code></td><td>列表筛选（30 条/页）；<code>hostPlazaItems</code> 为其旧接口</td></tr>
<tr><td><code>hostPlazaItem(id)</code> / <code>hostPlazaFav(id)</code></td><td>详情（含模型参数 / 协议 / 使用限制）与收藏切换</td></tr>
<tr><td><code>hostPlazaDownload(id)</code> / <code>hostPlazaOpen(id)</code></td><td>后台下载并处理插件安装 / 打开已下载资源</td></tr>
<tr><td><code>hostPlazaCollection(id)</code> / <code>hostPlazaCreator(id)</code></td><td>合集与创作者详情（含资源列表）</td></tr>
<tr><td><code>hostPlazaLibrary()</code> / <code>hostPlazaRemove(id)</code></td><td>资源管家列表（含可更新标记）/ 删除本地资源</td></tr>
<tr><td><code>hostPlazaCacheStats()</code> / <code>hostPlazaCacheClear(scope)</code></td><td>封面 / 预览 / 模型缓存统计与清理（<code>preview / library / all</code>）</td></tr>
</tbody>
</table>

<h2 id="centers">四中心数据与操作桥（5.72+）</h2>
<p>整页接管任务 / 消息 / 插件 / 存储四个中心时，插件页用下列桥读写<b>宿主本来就展示的数据</b>；点击与写操作都经过宿主判定，停用或云控下架立即失效。所有方法返回 JSON 字符串。</p>
<table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>hostJobs()</code></td><td><code>jobs.read</code></td><td>任务列表与 <code>running/queued/history</code> 计数</td></tr>
<tr><td><code>hostJobCancel(id)</code> / <code>hostJobRetry(id)</code> / <code>hostJobRemove(id)</code></td><td><code>jobs.write</code></td><td>取消 / 重试 / 移除任务</td></tr>
<tr><td><code>hostJobClear()</code> / <code>hostJobSelftest()</code></td><td><code>jobs.write</code></td><td>清空历史 / 提交自检任务</td></tr>
<tr><td><code>hostInbox()</code></td><td><code>inbox.read</code></td><td>公告（含已读）+ 最近 12 条任务动态 + 更新状态；只读，不改已读标记</td></tr>
<tr><td><code>hostPlugins()</code></td><td><code>plugins.read</code></td><td>插件 / 主题包 / 页面接管条数 / 云端下架与黑名单</td></tr>
<tr><td><code>hostPluginToggle(id,on)</code> / <code>hostPluginUninstall(id)</code></td><td><code>plugins.manage</code></td><td>启停 / 卸载插件；操作自身时自动回落原生插件中心</td></tr>
<tr><td><code>hostPluginSettings(id)</code> / <code>hostPluginImport()</code></td><td><code>plugins.manage</code></td><td>打开插件设置页 / 弹出系统文件选择器导入 zip 并等待安装结果</td></tr>
<tr><td><code>hostThemeSelect(pid,file)</code> / <code>hostThemeClear()</code></td><td><code>plugins.manage</code></td><td>切换 / 取消主题包，节庆覆盖同步生效并向页面推送新令牌</td></tr>
<tr><td><code>hostStorage()</code> / <code>hostStorageRescan()</code></td><td><code>storage.read</code></td><td>占用与缓存 / 产物清单；首次返回 <code>scanning=true</code> 后轮询到 <code>ready=true</code></td></tr>
<tr><td><code>hostStorageClear()</code></td><td><code>storage.write</code></td><td>后台清理缓存，完成后自动重扫</td></tr>
<tr><td><code>hostBack()</code> / <code>hostFinish()</code> / <code>hostOpenNative(target)</code></td><td>无</td><td>整页接管页返回 / 关闭 / 打开原生页面（仅 jobs、inbox、plugins、storage）</td></tr>
</tbody>
</table>
<pre><code>// 任务中心：提交自检并轮询进度
var j = call(function () { return api.hostJobs(); });
console.log(j.running + ' 个进行中');
call(function () { return api.hostJobSelftest(); });

// 插件中心：导入 zip（阻塞直到用户选完并安装完成）
var r = call(function () { return api.hostPluginImport(); });
if (!r.ok) console.warn(r.code || r.message);

// 存储中心：扫描中轮询
function poll() {
  var s = call(function () { return api.hostStorage(); });
  if (s.ok &amp;&amp; !s.ready) setTimeout(poll, 350);
  else console.log(s.cacheText, s.dataText);
}
poll();</code></pre>
<p>资源广场下载带 <code>plugin</code> / <code>auto-theme</code> 标签的条目会自动安装；带 <code>auto-theme</code> 的还会自动选中该插件的主题包。</p>


<h2 id="jobs">后台任务与定时</h2>
<p>两个方法都要求插件带 <code>native.service</code>（原生插件），否则返回 <code>NO_NATIVE</code>。方法名与参数会原样传给原生入口的 <code>invoke(method, args)</code>。</p>
<table>
<thead><tr><th>方法</th><th>权限</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>submitJob(title, method, args)</code></td><td>无</td><td>提交任务中心；后台调用原生入口，单次 300 秒；返回 <code>{ok,id}</code> 或 <code>NO_NATIVE / JOB_DENIED</code></td></tr>
<tr><td><code>schedule(intervalMin, method, args)</code></td><td>无</td><td>注册定时任务（最小 15 分钟，钳到 15；开机与覆盖安装后自动重排）；返回 <code>{ok,id}</code> 或 <code>NO_NATIVE</code></td></tr>
<tr><td><code>unschedule(id)</code></td><td>无</td><td>取消定时任务，返回 boolean</td></tr>
</tbody>
</table>
<pre><code>// 后台任务：进入任务中心，能看到进度、结果、取消
var job = call(function () { return api.submitJob('整理缓存', 'rebuildIndex', '{"force":true}'); });
if (job.ok) console.log('任务 id', job.id);

// 定时任务（分钟）
var s = call(function () { return api.schedule(60, 'heartbeat', ''); });
if (s.ok) api.storageSet('sched_id', s.id);
call(function () { return api.unschedule(s.id); });</code></pre>
<p>任务在「关于 → 快捷入口 → 任务中心」查看；取消是协作式的（原生调用返回后才标记已取消）。完整机制与限制见 <a href="native.html#background">原生插件开发指南 · 后台任务与定时</a>。</p>


<p>原生侧调度存储、启动事件与排错细节见 <a href="native.html#background">原生插件开发指南</a>；生命周期清理见 <a href="lifecycle.html#bg">生命周期与权限</a>。</p>
<h2 id="files">插件专属数据目录</h2>
<p>位置 <code>Android/data/com.mineways/files/plugin_data/&lt;flagId&gt;/</code>，无需权限，可建子目录，单文件 ≤ 64 MB，不设总配额；随插件卸载一起清空。包内只读文件用 <code>pluginAssetRead</code>。</p>
<table>
<thead><tr><th>方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>pluginWriteFile(relPath, base64)</code></td><td>写入文件（自动建父目录）；返回 <code>{ok,size}</code></td></tr>
<tr><td><code>pluginReadFile(relPath)</code></td><td>读取数据目录里的文件；返回 <code>{ok,size,base64}</code> 或 <code>NOT_FOUND / TOO_LARGE</code></td></tr>
<tr><td><code>pluginAssetRead(relPath)</code></td><td>读取安装包内的只读文件（如内容包）；返回 <code>{ok,size,base64}</code></td></tr>
<tr><td><code>pluginListFiles()</code></td><td>递归列出文件：<code>{ok,files:[{path,size}]}</code>（最多 5000 条）</td></tr>
<tr><td><code>pluginDeleteFile(relPath)</code></td><td>删除文件或目录，返回 boolean</td></tr>
</tbody>
</table>
<pre><code>// 包内只读文件
var a = call(function () { return api.pluginAssetRead('data/tutorial.json'); });
if (a.ok) { var json = JSON.parse(decodeURIComponent(escape(atob(a.base64)))); }

// 数据目录读写（中文安全 base64）
function toB64(str) { return btoa(unescape(encodeURIComponent(str))); }
function fromB64(b64) { return decodeURIComponent(escape(atob(b64))); }
call(function () { return api.pluginWriteFile('state/settings.json', toB64(JSON.stringify({ lang: 'zh' }))); });
var r = call(function () { return api.pluginReadFile('state/settings.json'); });
if (r.ok) { var st = JSON.parse(fromB64(r.base64)); }
call(function () { return api.pluginDeleteFile('state/old.json'); });</code></pre>
<p>更多示例与规则见 <a href="content.html">内容包与插件数据</a>。</p>

<h2 id="cloud">云控读取</h2>
<table>
<thead><tr><th>方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>cloudGet(key)</code></td><td>只允许读取 <code>plugin_&lt;flagId&gt;_*</code> 前缀的键（<code>flagId</code> 是 id 把非字母数字换成下划线），否则返回 <code>{"ok":false,"code":"PERM_DENIED"}</code>；读到空返回空串</td></tr>
</tbody>
</table>
<pre><code>// 读取自己前缀的云控键（plugin_&lt;flagId&gt;_*）
var v = api.cloudGet('plugin_com_example_mynote_banner');
if (v) console.log('云端下发：', v);</code></pre>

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
  <li>清单里写 <code>native.service</code> 为该类全名，dex 放在插件根目录（<code>classes.dex</code>、<code>plugin.dex</code> 或根目录任意 <code>*.dex</code>），so 放 <code>lib/</code> 并在 <code>native.libs</code> 声明。</li>
  <li>类加载器拒绝 <code>com.mineways.*</code> 宿主包；只允许加载插件自己目录下的 <code>lib/</code>。</li>
  <li>入口类还可实现 v2 的 <code>onLoad / onEvent / onProvideSlots / onRegisterServices</code>；完整契约见 <a href="native.html">原生插件开发指南</a>。</li>
</ul>

<h2 id="limits">带上限与限制</h2>
<ul>
  <li>单次传输 ≤ 64 MB；<code>fetch</code> 支持 http/https，单次响应 ≤ 64 MB；通知每日 2000 条；数据目录列表最多 5000 条。</li>
  <li>原生调用单次超时 300 秒（连接 30 秒）；崩溃 5 分钟内 3 次自动停用。</li>
  <li>桥方法都在后台线程同步执行，不要在页面里并发狂调；<code>confirm</code> / <code>pickFile</code> 会阻塞等待用户操作。</li>
  <li>插件被停用 / 云控关闭 / 下架时页面立即失效；错误码全表见 <a href="reference.html#codes">全量参考 · 错误码</a>。</li>
</ul>
""",
}

PAGES['plugin/host-bridge.html'] = {
    "title": '宿主桥与整页接管 API',
    "desc": '插件整页接管宿主页签后怎么取原生数据：hostTab/hostHome/hostAbout/hostApp/hostPlaza* 资源广场数据桥/hostRun/hostAi 与原生 NativeBridge 全量返回字段、动作号、主题九槽与底栏配置、事件契约与调试 API。',
    "plain": '把整个内置页签换成自己的网页之后，怎么拿到宿主原本的数据、把点击交回宿主放行、跟随深浅色与主题包 —— 这一页把新增的桥方法和声明字段一次讲清。',
    "html": r"""
<h1>宿主桥与整页接管 API</h1>
<p class="lead">从 <b>5.64</b> 起，插件可以用 <code>contributes.tabs[]</code> 的 <code>fullBleed</code> 把内置页签整个换成自己的网页，并通过 <code>window.AFFPlugin</code> 读宿主数据、把操作交回宿主。本文只讲这批新增能力；文件、网络、存储等通用方法仍见 <a href="api.html">插件 API 参考</a>。</p>
<div class="callout"><b>先决条件</b>：这些方法与字段属于宿主 5.64+ 的插件系统；旧版本上调用会返回 <code>{"ok":false,"code":"NO_HOST"}</code> 或 <code>METHOD_NOT_FOUND</code>。请在清单的 <code>minAppVersion</code> 里写明最低版本。</div>

<h2 id="tab">页签身份 hostTab()</h2>
<p>一个页面模板服务多个页签时（例如「全部 / 免费 / 白名单功能」共用一份 HTML），用 <code>hostTab()</code> 判断当前是哪一个，不要只靠 URL 参数。</p>
<pre><code>var t = JSON.parse(window.AFFPlugin.hostTab());
// { ok:true, tab:0..4, title:"全部" }
// 普通插件页（PluginHostActivity 打开）返回 tab:-1
var activeTab = Math.max(0, Math.min(2, t.tab));</code></pre>
<ul>
  <li><code>tab</code> 是被顶替的<b>内置页签索引</b>：<code>0</code> 全部、<code>1</code> 免费、<code>2</code> 白名单功能、<code>3</code> 关于、<code>4</code> 资源。</li>
  <li><code>title</code> 是清单里这条页签的显示名。</li>
  <li>WebView 被复用、URL 没重新加载时，<code>?tab=</code> 会滞后；<code>hostTab()</code> 始终是当前值，优先用它。</li>
</ul>

<h2 id="fullbleed">整页接管 fullBleed</h2>
<p>在 <code>contributes.tabs[]</code> 里写 <code>"fullBleed": true</code>（或等价的 <code>"chrome": "none"</code>），宿主就不再画自己的「页签名 + 插件来源」标题条，WebView 铺满内容区，页面从头到尾都是你的。</p>
<pre><code>{
  "id": "com.example.weui.theme",
  "version": "1.0.0",
  "minAppVersion": 564,
  "contributes": {
    "tabs": [
      { "title": "全部",         "page": "pages/home.html", "replace": "all",       "fullBleed": true },
      { "title": "免费",         "page": "pages/home.html", "replace": "free",      "fullBleed": true },
      { "title": "白名单功能",   "page": "pages/home.html", "replace": "whitelist", "fullBleed": true },
      { "title": "关于",         "page": "pages/about.html", "replace": "about",    "fullBleed": true },
      { "title": "资源",         "page": "pages/plaza.html", "replace": "plaza",    "fullBleed": true }
    ]
  }
}</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>fullBleed</code></td><td><code>true</code> 或 <code>chrome:"none"</code>：去掉宿主标题条，页面整页接管；缺省为 <code>false</code>（插件页签外面仍有一行宿主标题）。</td></tr>
<tr><td><code>replace</code></td><td>顶替内置页签：<code>all / free / whitelist / about / plaza</code>。被顶替的内置页签隐藏，点击原内置入口（含「关于」动作）会落到插件页。</td></tr>
<tr><td><code>hidden</code> / <code>order</code></td><td>隐藏某个页签或调整顺序；与主题 JSON 的 <code>navHidden / navOrder</code> 共同组成底栏计划。</td></tr>
<tr><td>数量</td><td><code>contributes.tabs[]</code> 最多 <b>8</b> 条（早期版本是 4 条），超出的忽略。</td></tr>
</tbody>
</table></div>
<p>页面加载时宿主会附上 <code>?tab=&lt;内置索引&gt;&amp;title=&lt;页签名&gt;</code>，并在就绪后挂上 <code>window.AFFPlugin</code>、推入 <code>window.__AFF_THEME__</code>。导航栏、分类 tab、空态、按钮等 UI 由插件自己画；宿主只负责数据放行与主题令牌。</p>

<h2 id="bridge">宿主数据桥</h2>
<p>这批方法都返回 JSON 字符串，统一用 <code>JSON.parse</code> 读。其中 <code>hostHome / hostAbout</code> 需要在宿主主界面上下文（<code>MwUiHost</code>）里调用，普通插件页调用返回 <code>NO_HOST</code>；<code>hostPlaza*</code> 与 <code>hostApp</code> 在任意插件页和原生接管页都可用。<code>hostHome / hostAbout</code> 结果在宿主侧按页签 / 分类缓存，回前台、执行动作或切页后自动失效（<code>hostPlaza*</code> 不走旧缓存）；<code>hostRunAsync / hostSelectTab</code> 是立即返回的异步方法，不阻塞 JS 线程。</p>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>返回</th><th>用途</th></tr></thead>
<tbody>
<tr><td><code>hostTab()</code></td><td><code>{ok,tab,title}</code></td><td>当前页签身份，见上文。</td></tr>
<tr><td><code>hostHome(tab, category)</code></td><td><code>{ok,tab:{…},blocks:[…],labels:{…},ai,…}</code></td><td>首页三档（全部/免费/白名单）的元信息、分组与cells，已按云控过滤；<code>tab</code> 仅 0/1/2，<code>category</code> 为分类下标（越界自动钳到 0）。</td></tr>
<tr><td><code>hostAbout()</code></td><td><code>{ok,meta:{…},sections:[…],blocks:[…]}</code></td><td>关于页身份卡文案、四大分区和全部分组；每块带 <code>section</code> 0..3。</td></tr>
<tr><td><code>hostApp()</code></td><td><code>{ok,name,version,versionCode,dark,accent}</code></td><td>应用显示名 / 版本 / 深浅色 / 主色，用于身份卡。</td></tr>
<tr><td><code>hostPlaza()</code></td><td><code>{ok,enabled,allowCloud,submitUrl,count,version,updatedAt,flags,categories,featured,rankings,creators,collections,recommends,favoriteIds,updateIds,…}</code></td><td>资源广场目录元数据（只读磁盘快照、不联网）。完整字段与配套方法见 <a href="#plaza">资源广场数据桥</a>。</td></tr>
<tr><td><code>hostPlaza*(…)</code></td><td>见 <a href="#plaza">下节</a></td><td><b>v5.83+</b>：<code>hostPlazaState</code> / <code>hostPlazaRefresh</code> / <code>hostPlazaList</code> / <code>hostPlazaItem</code> / <code>hostPlazaCollection</code> / <code>hostPlazaCreator</code> / <code>hostPlazaLibrary</code> / <code>hostPlazaRemove</code> / <code>hostPlazaFav</code> / <code>hostPlazaDownload</code> / <code>hostPlazaOpen</code> / <code>hostPlazaCacheStats</code> / <code>hostPlazaCacheClear</code>。</td></tr>
<tr><td><code>hostRun(action, key, url)</code></td><td><code>{ok}</code> 或错误码</td><td>把点击原样交回宿主放行，见下文动作号。同步返回，会等主线程执行完。</td></tr>
<tr><td><code>hostRunAsync(action, key, url)</code></td><td><code>{ok, queued:true}</code></td><td><b>v5.65+</b>：与 <code>hostRun</code> 同一套放行，但投递主线程后立即返回，不阻塞 WebView 的 JS 线程；插件页点击推荐一律用它。</td></tr>
<tr><td><code>hostNav()</code></td><td><code>{ok, bar, current, currentBase, items:[{index,base,token,title,icon,selected,plugin}]}</code></td><td><b>v5.65+</b>：当前底栏计划与可见页签表；<code>bar:"plugin"</code> 时宿主已隐藏原生底栏，插件页据此自绘 tabbar。</td></tr>
<tr><td><code>hostSelectTab(index)</code></td><td><code>{ok, queued:true}</code></td><td><b>v5.65+</b>：切换底栏页签（<code>items[].index</code>），异步投递，走与原生底栏同一条 <code>selectTab</code>。</td></tr>
<tr><td><code>hostAi(text)</code></td><td><code>{ok}</code> 或 <code>AI_LOCKED</code></td><td>打开全局 AI 浮层并预填文字；受 <code>AiAccess</code> 控制。</td></tr>
</tbody>
</table></div>

<h3 id="host-home">hostHome(tab, category) 的返回</h3>
<pre><code>var d = JSON.parse(window.AFFPlugin.hostHome(tab, 0));
// d.tab    = { title, heroTitle, hint, stats, searchHint, categories:[…] }
// d.labels = { allTools, searchResults, clear, empty, emptySearch, askAi, search }
// d.blocks = [{ title, subtitle, trailing, grid, expandable, cells:[…] }]
// d.ai / d.aiSearch / d.aiCard / d.update = 布尔开关
// 失败：{ ok:false, code:"BAD_TAB"|"NO_HOST" }</code></pre>
<p><code>labels</code> 里的文案已经过主题 <code>strings</code> 规则改写，页面直接显示即可，不要自己写死「全部工具」「搜索结果」等文字。<code>emptySearch</code> 含 <code>%s</code> 占位，替换为查询词。</p>

<h3 id="cell">cell 字段表</h3>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>含义</th></tr></thead>
<tbody>
<tr><td><code>title / sub</code></td><td>主标题 / 副标题；<code>paragraph</code> 是长段落文案。</td></tr>
<tr><td><code>badge / badgeColor</code></td><td>徽标文字与颜色。颜色是 Android 的 <b>AARRGGBB</b> 字符串（如 <code>#FF07C160</code>），不能直接写进 CSS 的 8 位 hex（会被解析成 RRGGBBAA）。</td></tr>
<tr><td><code>value / note / noteColor</code></td><td>右侧值、补充说明及其颜色。</td></tr>
<tr><td><code>actionLabel / primary</code></td><td>行内按钮文案 / 是否主按钮。</td></tr>
<tr><td><code>action / key / url</code></td><td>交给 <code>hostRun</code> 的三个参数；<code>key</code> 是 HomeIndex 条目键。</td></tr>
<tr><td><code>icon / tint / row</code></td><td>图标文件路径、着色；<code>row:true</code> 表示这一行原本带图标。</td></tr>
<tr><td><code>index</code></td><td>在宿主列表中的序号。</td></tr>
</tbody>
</table></div>

<h3 id="host-about">hostAbout() 与 hostPlaza()</h3>
<pre><code>var a = JSON.parse(window.AFFPlugin.hostAbout());
// a.meta = { title, hint, stats }
// a.sections = ["概览","社区","诊断","鸣谢"]（已应用文案规则）
// a.blocks = [{ title, section:0..3, expandable, cells:[…] }]

var p = JSON.parse(window.AFFPlugin.hostPlaza());
// p.featuredTitle / p.featuredWeek / p.featured = [{ id,title,summary,author,cover,typeLabel,sizeText,favorite }, …]
// p.categories / p.rankings / p.creators / p.collections / p.recommends / p.favoriteIds / p.updateIds
// p.submitUrl 非空时可放「投稿」入口，点击用 openUrl(p.submitUrl)
// 完整字段与配套方法见下方「资源广场数据桥（hostPlaza*）」</code></pre>


<h2 id="plaza">资源广场数据桥（hostPlaza*，v5.83+）</h2>
<p>资源广场整页接管（<code>PlazaActivity</code> / <code>PlazaLegacyActivity</code>）以及任意插件页都可以用这套桥：目录自动同步、分类筛选、详情、收藏、下载安装、合集 / 创作者、资源管家与缓存管理。全部返回 JSON 字符串；<b>原生接管页</b>用 <code>NativeBridge.call("方法名", "[参数1,参数2,…]")</code> 调用同一批方法（<code>argsJson</code> 是参数数组，见 <a href="native-ui.html#native-page">原生 View 整页接管</a>）。</p>
<p><code>hostPlaza()</code> 每次直接读磁盘快照（不联网）；要拉最新目录用 <code>hostPlazaRefresh()</code> 后台联网强制同步，再用 <code>hostPlazaState()</code> 轮询到 <code>refreshing=false</code> 后重读元数据与列表。</p>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>返回</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>hostPlaza()</code></td><td><code>{ok,enabled,allowCloud,submitUrl,count,version,updatedAt,refreshing,refreshedAt,refreshError,flags,featuredTitle,featuredWeek,featured,categories,rankings,creators,collections,recommends,favoriteIds,updateIds}</code></td><td>目录元数据。<code>flags</code>：<code>featured/recommend/rankings/collections/creators/categories/library/updates/detail/detailSpecs/detailProtocol</code>；<code>categories</code>：<code>[{id,label,type,tag,level:"big"|"small",parent}]</code>；<code>featured</code>：最多 9 条 itemJson；<code>rankings</code>：<code>[{id,title,kind,window,entries:[itemJson+rank+delta]}]</code>；<code>creators</code>：<code>[{id,name,avatar,bio,github,homepage,official,count}]</code>；<code>collections</code>：<code>[{id,title,summary,kind,creatorId,cover,official,isCreator,count}]</code>；<code>recommends</code>：最多 6 条；<code>favoriteIds</code> / <code>updateIds</code>：字符串数组。</td></tr>
<tr><td><code>hostPlazaRefresh()</code></td><td><code>{ok,queued,already?}</code></td><td>后台线程执行 <code>PlazaCatalog.load(ctx,true)</code> 强制同步远端目录；已有一轮在同步时返回 <code>already:true</code>。</td></tr>
<tr><td><code>hostPlazaState()</code></td><td><code>{ok,refreshing,refreshedAt,error,count,version,updatedAt}</code></td><td>同步状态。轮询到 <code>refreshing=false</code>；<code>error</code> 非空表示本次失败（继续用旧快照）。</td></tr>
<tr><td><code>hostPlazaCats()</code></td><td><code>{ok,items:[{id,label,type}]}</code></td><td>仅大分类（兼容旧页；新代码用 <code>hostPlaza().categories</code>）。</td></tr>
<tr><td><code>hostPlazaList(query, catsCsv, type, favOnly, page)</code></td><td><code>{ok,items,total,hasMore}</code></td><td>列表，每页 30 条。<code>catsCsv</code> 逗号分隔的分类 id（多选）；<code>type</code> 取 <code>all/map/model/texture/other</code>；<code>favOnly</code> 只看收藏；自动按云控 <code>allowCloud</code> 过滤。</td></tr>
<tr><td><code>hostPlazaItems(query, category, page)</code></td><td>同上</td><td>旧接口，等价于 <code>hostPlazaList(query, category, "all", false, page)</code>，保留兼容。</td></tr>
<tr><td><code>hostPlazaItem(id)</code></td><td><code>{ok, …详情}</code></td><td>详情 itemJson + <code>license/licenseName/licenseUrl/updatedAt/tags/gallery/downloadUrl/downloaded/hasUpdate/favorite/attribution/thirdParty/protocolName/protocolUrl/usage/format/software/polygons/bones/animations/allowCommercial/allowModify/requireCredit/provider/source/cloudNote/releaseTag</code>。</td></tr>
<tr><td><code>hostPlazaFav(id)</code></td><td><code>{ok,favorite}</code></td><td>切换收藏。</td></tr>
<tr><td><code>hostPlazaDownload(id)</code></td><td><code>{ok,queued}</code></td><td>后台下载；插件类资源下载后自动走安装；完成后 <code>hostPlazaItem(id).downloaded=true</code>。</td></tr>
<tr><td><code>hostPlazaOpen(id)</code></td><td><code>{ok,installing?}</code></td><td>打开已下载资源（插件自动安装）。错误码：<code>NOT_FOUND / NOT_DOWNLOADED</code>。</td></tr>
<tr><td><code>hostPlazaCollection(id)</code></td><td><code>{ok,id,title,summary,official,items}</code></td><td>合集详情与资源列表。</td></tr>
<tr><td><code>hostPlazaCreator(id)</code></td><td><code>{ok,creator:{…},items}</code></td><td>创作者资料与名下资源。</td></tr>
<tr><td><code>hostPlazaLibrary()</code></td><td><code>{ok,items,totalSize,sizeText}</code></td><td>资源管家；条目含 <code>id/title/type/size/sizeText/releaseTag/path/downloadedAt/version/cover/typeLabel/hasUpdate</code>。</td></tr>
<tr><td><code>hostPlazaRemove(id)</code></td><td><code>{ok}</code></td><td>从资源管家删除本地文件。</td></tr>
<tr><td><code>hostPlazaCacheStats()</code></td><td><code>{ok,cover,preview,models,total,coverText,previewText,modelsText,totalText}</code></td><td>封面 / 预览 / 模型缓存占用。</td></tr>
<tr><td><code>hostPlazaCacheClear(scope)</code></td><td><code>{ok,freed,freedText}</code></td><td><code>scope</code>：<code>"preview"</code> 清预览缓存；<code>"library"</code> 清空已下载资源；<code>"all"</code> 两者都清。</td></tr>
</tbody>
</table></div>
<p><b>itemJson</b>：<code>{id,title,summary,author,creatorId,cover,type,typeLabel,sizeText,version,category,updatedAt,official,favorite}</code>；列表 / 精选 / 推荐 / 合集条目 / 排行条目 / 创作者资源都用这份结构（排行额外带 <code>rank / delta</code>，详情用 <code>hostPlazaItem</code>）。</p>
<pre><code>// 打开资源广场页：先自动同步最新目录，再读元数据与列表
var api = window.AFFPlugin;
api.hostPlazaRefresh();
(function poll() {
  var st = JSON.parse(api.hostPlazaState());
  if (st.refreshing) { setTimeout(poll, 800); return; }
  var meta = JSON.parse(api.hostPlaza());
  var list = JSON.parse(api.hostPlazaList('', '', 'all', false, 0));
  console.log(meta.count, list.total, meta.categories.length, meta.rankings.length);
})();</code></pre>

<h2 id="run">hostRun 动作号</h2>
<p>动作号来自宿主 <code>MwUiHost</code>，页面只传数字，不要自行实现跳转。除 <code>1</code> 需要 <code>key</code> 外，其余动作把 <code>url</code> 原样透传。</p>
<div class="table-wrap"><table>
<thead><tr><th>值</th><th>动作</th><th>参数</th></tr></thead>
<tbody>
<tr><td><code>1</code></td><td>打开条目（走宿主原有放行次序）</td><td><code>key</code> 必填，找不到返回 <code>NOT_FOUND</code></td></tr>
<tr><td><code>2</code></td><td>立即刷新云端配置</td><td>无</td></tr>
<tr><td><code>3</code></td><td>统一登录入口</td><td>无</td></tr>
<tr><td><code>8</code></td><td>打开 cell 自带 URL</td><td><code>url</code></td></tr>
<tr><td><code>9</code></td><td>跳到「关于」页签</td><td>无</td></tr>
<tr><td><code>11 / 12</code></td><td>AI 浮层开合 / 长按功能卡「问 AI」</td><td><code>url=1|0</code> / <code>url=功能标题</code></td></tr>
<tr><td><code>25</code></td><td>顶部「更新」按钮（原版更新页）</td><td>无</td></tr>
</tbody>
</table></div>
<pre><code>function openCell(c) {
  var r = window.AFFPlugin.hostRun(c.action, c.key || '', c.url || '');
  var o = JSON.parse(r);
  if (!o.ok) console.warn('宿主未放行：', o.code);
}
// 问 AI（宿主全局浮层，插件页也能显示）
window.AFFPlugin.hostAi('帮我从这些功能里挑一个');</code></pre>

<h2 id="theme">样式 / 底栏 / 文案 API</h2>
<p>主题包和插件都可以通过清单的 <code>contributes.styles</code> 与主题 JSON 的 <code>styles</code> 控制原生组件；主题优先级更高。合并结果由 <code>PluginUi.styles()</code> 缓存，停用插件或云控关闭后立即失效。</p>

<h3 id="slots">九个样式槽位</h3>
<div class="table-wrap"><table>
<thead><tr><th>槽位</th><th>可写字段</th></tr></thead>
<tbody>
<tr><td><code>home.card</code></td><td>radius, fill, alpha, border, gap, rowHeight, showArrow, showSub, showDividers, titleAlign, iconSide, remove, add, replace</td></tr>
<tr><td><code>home.topbar</code></td><td>height, titleSize, align, actions, remove, add, replace.title</td></tr>
<tr><td><code>home.search</code></td><td>height, style, hint, showIcon, remove</td></tr>
<tr><td><code>nav.bar</code></td><td>height, iconSize, labelSize, labels（另有 style / fullWidth / bg / hairline / mode，见下）</td></tr>
<tr><td><code>dialog</code></td><td>radius, bg, alpha, width（另有 <code>style: "weui"</code> → 公告弹窗按 WeUI dialog 绘制，见下）</td></tr>
<tr><td><code>button</code></td><td>height, radius, textSize, remove</td></tr>
<tr><td><code>sectionBar</code></td><td>style, remove, add</td></tr>
<tr><td><code>empty</code></td><td>title, remove</td></tr>
<tr><td><code>badge</code></td><td>scale</td></tr>
</tbody>
</table></div>
<p>每个槽位还支持受控子键：<code>remove:true</code> 隐藏该组件、<code>replace:{…}</code> 换标题文案、<code>add:[{text:"徽标"}]</code> 追加文本徽标（最多 3 个）。字段清单以 <code>uiSchema()</code> 返回为准，避免文档与代码脱节。</p>

<h3 id="nav">nav.bar 底栏</h3>
<pre><code>"styles": {
  "nav.bar": {
    "style": "flat",          // flat | wechat
    "mode": "plugin",         // host（默认）| plugin：宿主隐藏原生底栏，插件页自绘 tabbar
    "fullWidth": true,
    "bg": "#F7F7F7",          // 浅色 --weui-BG-1；深色写 "#1E1E1E"
    "hairline": true,
    "height": 56,
    "iconSize": 24,
    "labelSize": 10
  }
}</code></pre>
<ul>
  <li><code>flat</code>：贴底纯色 + 0.5dp 发丝线，不画胶囊/滑块，也不抓帧模糊；<code>wechat</code> 保留通栏效果。</li>
  <li><code>mode: "plugin"</code>（或 <code>owner: "plugin"</code>，<b>v5.65+</b>）：整条底栏交给插件自绘 —— 宿主隐藏原生 <code>LiquidGlassNav</code>、页面底部零让位，插件页用 <code>hostNav()</code> 拿页签表自己画（例如 WeUI <code>weui-tabbar</code>），点击走 <code>hostSelectTab(index)</code>。也可在 manifest 写 <code>contributes.nav.bar = "plugin"</code>（或 <code>pluginBar: true</code>），任一处命中即开启；<code>flat / height / bg</code> 等字段在旧宿主（≤5.64）上继续生效。</li>
  <li>底栏页签的身份由 <code>PluginNav</code> 决定：<code>navHidden / navOrder / navTitles / navIcons</code>，可写在主题顶层或 <code>nav</code> 子对象；<b>只有 <code>nav</code> 子对象里的 <code>icons</code> 会被当成 navIcons 读</b>。</li>
  <li>token 用内置索引 <code>all / free / whitelist / about / plaza</code>，也可以是插件页签名或 <code>插件id:标题</code>。</li>
</ul>

<h3 id="pluginbar">插件自绘底栏、首页重定向与切页缓存（v5.65+）</h3>
<p>Stage 4 让「整页接管」真正做到首屏与底栏都无接缝，同时修掉切页 / 点击发卡：</p>
<ul>
  <li><b>首页重定向</b>：内置页签被 <code>replace</code> 后，<code>buildPage</code> 对被顶替的内置目的地一律渲染顶替它的插件页；冷启动 / 进程恢复落在 <code>page_all</code> 时，宿主立即 <code>navigate</code> 到插件页签目的地（不把原生页留在返回栈），首屏就是插件首页。</li>
  <li><b>自绘底栏</b>：<code>contributes.nav.bar = "plugin"</code> / <code>styles["nav.bar"].mode = "plugin"</code> 开启后，原生底栏隐藏；插件页调 <code>hostNav()</code> 拿可见页签（含 <code>selected</code> 与 <code>token</code>）自己画 tabbar，点击调 <code>hostSelectTab(index)</code>。开启 / 关闭会进入 <code>PluginNav.signature()</code>，插件启停或换主题后 <code>recreate()</code> 热切换。</li>
  <li><b>切页不重建 WebView</b>：宿主按页签缓存 <code>PluginTabView</code>，切页只 <code>web.onPause()</code>，回来 <code>web.onResume()</code> 复用同一个页面（不再销毁 / 重载）；<code>affresume</code> 只发给当前挂载的页签。</li>
  <li><b>数据缓存与异步点击</b>：<code>hostHome / hostAbout</code> 结果在宿主侧缓存（<code>hostRun / hostRunAsync / hostSelectTab / 回前台</code> 清空），<code>hostPlaza*</code> 每次直接读磁盘快照与同步状态，不走旧缓存；点击用 <code>hostRunAsync</code> 立即返回，JS 线程不再等主线程跑完 <code>host.run()</code>。</li>
</ul>
<pre><code>// 插件页自绘 WeUI tabbar（节选）
var nav = JSON.parse(window.AFFPlugin.hostNav());
if (nav.bar === 'plugin') {
  // nav.items = [{index, base, token, title, icon, selected}, …]
  // 渲染 &lt;a class="weui-tabbar__item" data-index="…"&gt; 后：
  tabbar.addEventListener('click', function (e) {
    var a = e.target.closest('.weui-tabbar__item');
    if (a) window.AFFPlugin.hostSelectTab(parseInt(a.getAttribute('data-index'), 10));
  });
}
// 点击条目：异步交回宿主，立即返回
window.AFFPlugin.hostRunAsync(1, key, '');</code></pre>

<h3 id="stage5">隐藏水印、公告弹窗微信风格与新年主题兼容（v5.67+）</h3>
<ul>
  <li><b>隐藏背景水印</b>：清单写 <code>"hideWatermark": true</code>（或 <code>contributes.hideWatermark: true</code>）。任一已启用插件声明即隐藏宿主界面背景水印（<code>MainActivity</code> / <code>ExportActivity</code> 均生效），停用插件或云控关闭插件系统后立即恢复。</li>
  <li><b>WeUI 弹窗预设</b>：主题 JSON <code>styles["dialog"].style = "weui"</code> 时，宿主公告弹窗、登录面板以及授权码 / 短信 / 邮箱等子级弹窗统一按 WeUI 原生绘制（公告弹窗：12dp 圆角卡片、标题居中 17sp、灰正文 15sp、底部发丝线 + 文字按钮，主按钮微信绿；≤2 个按钮横排、≥3 个纵排；正文超 45% 屏高才滚动）。旧宿主忽略该字段，仍用原样式。</li>
  <li><b>兼容新年主题</b>：宿主主题 / 新年主题（节庆）切换时会把 <code>__AFF_THEME__</code> 推给常驻插件页（<code>affthemechange</code>）；令牌含 <code>festival / style / accent / festivalAccent / gilt / bg / text</code>。<code>festival=true</code> 时插件页可用 <code>festivalAccent</code>（节庆原始强调色，主题包 accent 覆盖时仍保留）与 <code>gilt / bg / text</code> 自行换色；微信主题 v4.0.2 自动把 <code>--weui-BRAND / --weui-BG-* / --weui-FG-*</code> 覆盖为朱砂 / 鎏金 / 宣纸 / 玄黑，非节庆恢复微信绿。</li>
</ul>
<pre><code>// 插件页兼容新年主题（节选）
window.addEventListener('affthemechange', function (e) {
  var t = e.detail || {};
  if (t.festival) {
    document.documentElement.style.setProperty('--weui-BRAND', t.festivalAccent || t.accent);
    document.documentElement.style.setProperty('--weui-BG-0', t.bg);
  }
});</code></pre>

<h3 id="strings">strings 文案规则</h3>
<p>主题 JSON 的 <code>strings</code>（顶层及 light/dark）或插件的 <code>contributes.strings</code> 可以改写原生文案；<code>hostHome()/hostAbout()</code> 返回的文案已经过这一层，页面不要再写死。</p>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>find</code> / <code>replace</code></td><td>要匹配的原文 / 新文案。</td></tr>
<tr><td><code>match</code></td><td><code>exact</code>（默认）、<code>contains</code>、<code>regex</code>。</td></tr>
<tr><td><code>page</code></td><td>限定生效页面：<code>MainActivity</code> / 别名 / <code>*</code>。</td></tr>
<tr><td>占位符</td><td><code>{0}</code>=原文，<code>{1..9}</code>=正则捕获组，<code>{key}</code>=命名键。</td></tr>
</tbody>
</table></div>
<p>取第一条命中的规则，后续命中的只记为 <code>shadowed</code>，不会叠加。用 <code>uiDebug()</code> 查看命中报告。</p>

<h2 id="debug">调试 API</h2>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>返回要点</th></tr></thead>
<tbody>
<tr><td><code>uiSchema()</code></td><td><code>{ok,styleSlots:[9个],slotFields:{…},nav:{keys,fields},strings:{match,placeholders,fields},systemOn}</code>：能力表，写插件时先读它，别猜字段名。</td></tr>
<tr><td><code>uiDebug()</code></td><td><code>{ok,systemOn,styles:{…},strings:{…},stringRuleCount}</code>：当前生效快照与文案规则命中报告。</td></tr>
<tr><td><code>themeSchema()</code></td><td><code>{ok,tokens:[…]}</code>：主题令牌表。</td></tr>
<tr><td><code>themeDebug()</code></td><td><code>{ok,dark,pluginId,file,name,overlay:{token:value}}</code>：当前主题包与每个令牌最终值。</td></tr>
<tr><td><code>hostState()</code></td><td><code>{ok,alive,foreground,lastActivity,lastAt,fresh}</code>：宿主是否在 foreground、最后停留 Activity。</td></tr>
</tbody>
</table></div>
<pre><code>console.log(JSON.parse(window.AFFPlugin.uiSchema()).styleSlots);
console.log(JSON.parse(window.AFFPlugin.uiDebug()).strings);</code></pre>

<h2 id="events">事件与生命周期</h2>
<ul>
  <li><code>window.AFFPlugin</code> 在 <code>onPageFinished</code> 后注入；页面脚本要监听宿主就绪，不要把桥调用写在同步顶层。</li>
  <li><code>window.__AFF_THEME__ = {dark, accent, …}</code> 由宿主推入；主题/深浅色变化时派发 DOM 事件 <code>affthemechange</code>，<code>event.detail.dark</code> 是最新值。</li>
  <li>从别的页面回到插件页签时派发 <code>affresume</code>；登录、云控刷新后应在这个事件里重新取数。</li>
</ul>
<pre><code>window.addEventListener('affthemechange', function (e) {
  var dark = e.detail &amp;&amp; typeof e.detail.dark === 'boolean'
    ? e.detail.dark : !!(window.__AFF_THEME__ &amp;&amp; window.__AFF_THEME__.dark);
  document.body.setAttribute('data-weui-theme', dark ? 'dark' : 'light');
});
window.addEventListener('affresume', function () { location.reload(); });</code></pre>

<h2 id="example">完整示例：一份 HTML 服务三个页签</h2>
<pre><code>&lt;script&gt;
(function () {
  function api(name) { return function () {
    return JSON.parse(window.AFFPlugin[name].apply(window.AFFPlugin, arguments));
  }; }
  var tab = api('hostTab')().tab;
  var d = api('hostHome')(tab, 0);
  document.title = d.tab.title || '工具';

  var html = '&lt;div class="weui-cells"&gt;';
  (d.blocks[0] &amp;&amp; d.blocks[0].cells || []).forEach(function (c) {
    html += '&lt;a class="weui-cell weui-cell_access" data-key="' + c.key + '"&gt;'
      + '&lt;div class="weui-cell__bd"&gt;' + c.title + '&lt;/div&gt;'
      + '&lt;div class="weui-cell__ft"&gt;&lt;/div&gt;&lt;/a&gt;';
  });
  html += '&lt;/div&gt;';
  document.body.innerHTML = html;

  document.body.addEventListener('click', function (ev) {
    var a = ev.target.closest('[data-key]');
    if (a) api('hostRun')(1, a.getAttribute('data-key'), '');
  });
})();
&lt;/script&gt;</code></pre>

<h2 id="limits">边界与排错</h2>
<ul>
  <li>停用插件、云控下架或 <code>autoDisabled</code> 后页签与主题立即失效；这是宿主硬规则，插件无法绕过。</li>
  <li>更新闸门与 <code>UpdateGateActivity</code> 的第一入口不属于插件能力；需要更新时用 <code>hostRun(25)</code> 交回原版更新页。</li>
  <li>只接管界面，不替换功能名称与文案；文案改写走 <code>strings</code>，页面文案优先用 <code>hostHome()/hostAbout()</code> 返回的 <code>labels</code>。</li>
  <li>桥方法不要并发狂调；<code>hostHome/hostAbout</code> 会切回 UI 线程取数（结果有缓存，4 秒拿不到返回 <code>NO_HOST</code>）；<code>hostPlaza*</code> 只读磁盘快照不联网，联网刷新用 <code>hostPlazaRefresh</code> 并在后台执行、用 <code>hostPlazaState</code> 轮询；点击优先用 <code>hostRunAsync</code> 避免阻塞 JS 线程。</li>
  <li>徽标色是 AARRGGBB，写 CSS 前拆成 <code>#RRGGBB</code> 或 <code>rgba()</code>；近白色建议直接用 WeUI 官方红。</li>
  <li>完整错误码见 <a href="reference.html#codes">全量参考 · 错误码</a>；页签声明字段见 <a href="manifest.html">插件清单</a>，原生改写见 <a href="native-ui.html">原生界面改写与页签</a>。</li>
</ul>
""",
}

PAGES['plugin/host-script.html'] = {
    "title": '宿主 JS 运行时（AFF）',
    "desc": 'manifest.script 在宿主隐藏 WebView 执行：AFF 全量 18 个方法、管理流程钩子、事件与导出切入、服务、设置项（8 种控件）、JS 主题、限制。',
    "plain": '插件不只能有自己的网页：写一个 script，宿主会替你跑，用来订阅事件、参与安装卸载权限流程、读写设置、切入导出、算主题。',
    "html": r"""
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
<p>共 18 个方法，按能力分五组；签名、返回与示例的速查表见 <a href="reference.html#aff">全量参考 · AFF</a>。</p>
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
<tr><td><code>AFF.provide(point, id, title, desc)</code></td><td>—</td><td>往扩展点插槽登记一条普通条目（如 <code>slot:settings.extra</code>、<code>slot:global.bottom</code>、<code>slot:about.footer</code>），宿主按启用状态渲染</td></tr>
<tr><td><code>AFF.provideComponent(point, id, title, desc, comp)</code></td><td>—</td><td>往 Compose 插槽登记一条<b>声明式组件</b>：<code>comp</code> 是组件对象或 JSON 串（card / text / button / row / image / progress / switch / spacer），由宿主原生 Compose 渲染；插槽点与字段见 <a href="reference.html#slots">全量参考 · 插槽与组件</a></td></tr>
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

<h2 id="hooks">管理流程钩子</h2>
<p>除了上表的宿主事件，<code>AFF.on</code> 还能订阅宿主管理流程上的 7 个钩子（安装、卸载、崩溃、权限）；同步钩子返回值决定是否放行，异步钩子只做记录。完整字段、返回值约定见 <a href="reference.html#hooks">全量参考 · 管理流程钩子</a>。</p>
<pre><code>AFF.on('install_before', function (ev) {
  var o = JSON.parse(ev);
  if (o.id === 'com.example.blocked') return { allow: false, message: '这个插件已被本插件拦截' };
  return { allow: true };
});
AFF.on('permission_before', function (ev) {
  var o = JSON.parse(ev);
  if (o.permissions.indexOf('android.permission.CAMERA') &gt;= 0)
    return { decision: 'explain', message: '本功能需要相机权限来扫描材质包。' };
  return { decision: 'allow' };
});
AFF.on('crash', function (ev) { AFF.log('宿主异常：' + ev); });</code></pre>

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
  AFF.writeFile(o.obj, '# patched by my plugin
' + s);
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

PAGES['plugin/theme.html'] = {
    "title": '主题包规范（全局 + 多套 + 节庆 + 自绘背景）',
    "desc": '主题包完整字段：多套 themes、新春节庆 festival、首页重排、外部背景图、自绘背景、全部号值与合并顺序。',
    "plain": '主题包不只是换颜色：它能重排首页区块、隐藏区块、改圆角字体间距玻璃、给每个页签上色、换外部背景图、自己画动画背景，还能整包接管新春节庆。',
    "html": r"""
<h1>主题包规范（全局 + 重排 + 外部图片 + 自绘背景）</h1>
<p class="lead">主题包放在插件里，在插件中心选中后作用于<b>整个应用</b>（Compose 界面与旧 View 页面都走同一份合并后的主题）；除样式外还能重排首页区块、隐藏区块、给页签单独上色、引用外部图片作背景。</p>

<h2 id="official">官方主题包：微信主题 5.7.0 一键下载</h2>
<p>官方参考实现「微信主题」：WeUI 2.6 风格，自带浅色 / 深色两套主题包，并以原生 View 整页接管 30 个宿主页面（首页五个页签、关于页、任务 / 消息 / 插件 / 存储四中心、资源广场、导出、转换、播放器等）。5.7.0 起同步宿主 5.85 的动作捕捉全量增强（前后摄/分辨率/模型档位、倒计时、暂停续录、视频离线导入、实时角度可见度、录制回放、躯干/脚部/三节指骨/表情、关键帧编辑、撤销重做、叠加/裁剪、bbmodel/GIF/MP4/BVH 预览）。需要宿主 <b>5.85+</b>（原生 View 整页接管与资源广场数据桥自 5.83 起，动作捕捉增强需 5.85+）。素材来自 WeUI 2.6.26 / weui-miniprogram 1.3.1（MIT）。</p>
<ul class="dl-links">
  <li><div class="dl-head"><span class="dl-name">文档镜像（推荐）</span><a class="btn primary sm" href="{p}downloads/wechat-theme-5.7.0.zip" download>一键下载 微信主题 5.7.0</a></div><code>{p}downloads/wechat-theme-5.7.0.zip</code></li>
  <li><div class="dl-head"><span class="dl-name">GitHub 源</span><a class="btn sm" href="https://github.com/151shi23/MinewaysMobile-Resources/releases/download/res-theme-wechat-v5.7.0/wechat-theme-5.7.0.zip" target="_blank" rel="noopener">直接下载</a></div><code>https://github.com/151shi23/MinewaysMobile-Resources/releases/download/res-theme-wechat-v5.7.0/wechat-theme-5.7.0.zip</code></li>
</ul>
<p class="note">安装：下载 zip 后打开应用「插件中心 → 导入插件」选择该 zip，装好自动启用主题；也可以直接在「资源广场」搜索「微信主题」更新到最新版（当前 5.7.0）。插件停用 / 卸载或云控下架后立即恢复原生界面。</p>


<h2 id="how">怎么声明与选择</h2>
<ol class="steps">
  <li>在插件里放一个 JSON，例如 <code>themes/seed.json</code>。</li>
  <li>在 <code>manifest.json</code> 的 <code>contributes</code> 里写：<code>"theme": { "file": "themes/seed.json", "name": "示例主题" }</code>。</li>
  <li>导入插件后，插件中心顶部出现「主题包」区，列出 <code>name · 插件 id</code>，点「使用」启用；再点「取消」恢复。</li>
  <li>启用主题包时，如果主题里写了外部背景图（URL 或包内图片），宿主会先在后台把图片缓存到自己的背景目录，再启用主题。</li>
  <li>启用后插件页可通过 <code>AFFPlugin.theme()</code> 读到 <code>pluginTheme</code> 名称与主题色；宿主页面加载完还会注入 <code>window.__AFF_THEME__</code>。</li>
</ol>
<p>一个插件可以放<b>多套主题</b>：在主 <code>theme</code> 之外再写 <code>"themes": [{ "file": "themes/festival.json", "name": "新春节庆 · 朱砂鎏金" }, …]</code>，插件中心会逐个列出，各自独立启用 / 取消。</p>

<h2 id="tokens">主题令牌全表与样式槽位</h2>
<p>主题 JSON 支持 <b>167 个设计令牌</b>（配色 / 圆角 / 间距 / 字体 / 图标 / 玻璃 / 动效 / 区块显隐），浅色与深色可作为 <code>light</code> / <code>dark</code> 子对象分写。插件页可调用 <code>AFFPlugin.themeSchema()</code> 取字段表、<code>themeDebug()</code> 取当前生效值；主题脚本 <code>script</code> 求值后覆盖预制字段，停用即失效。</p>
<p><code>styles</code> 槽位（<code>home.topbar / home.search / home.card / nav.bar / dialog / button / sectionBar / empty / badge</code>）可改原生 Compose 控件与弹层样式，每个槽位支持受控子键 <code>remove / replace / add</code>；<code>nav.bar.mode = plugin</code> 时宿主隐藏原生底栏，由插件页自绘。字段详情用 <code>AFFPlugin.uiSchema()</code> / <code>uiDebug()</code> 查看。</p>
<p><b>弹窗主题化（5.83+）</b>：在 <code>styles["dialog"]</code> 写 <code>"style": "weui"</code>，宿主公告弹窗、登录面板以及授权码 / 短信 / 邮箱等子级弹窗都会按 WeUI 原生风格绘制（12dp 圆角卡片、居中标题、灰正文、发丝分隔线、微信绿主按钮）；任何插件主题都可声明该预设，停用或取消主题立即恢复。也可用 <code>mode: "flat"</code> 等令牌控制通用弹窗。</p>
<pre><code>{
  "accent": "#07C160", "background": "#EDEDED", "surface": "#FFFFFF",
  "radius": 8, "rowHeight": 56, "titleSize": 170,
  "dark": { "background": "#111111", "surface": "#191919" },
  "styles": { "home.card": { "radius": 0, "rowHeight": 56, "showDividers": true },
              "nav.bar": { "mode": "plugin", "height": 56 } },
  "festival": { "style": "crimson", "accent": "#D63F35",
                "accentLight": "#B83A2E", "gilt": "#C8A265",
                "giltLight": "#8A6A2F", "intensity": 100, "motif": true }
}</code></pre>
<p>节庆覆盖同样支持深浅两套颜色：深色用 <code>accent / gilt</code>，浅色用 <code>accentLight / giltLight</code>；选中主题后便生效，取消即恢复云控值。</p>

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
<tr><td><code>AFF.tokens</code></td><td>object</td><td>当前主题令牌：<code>pluginId / name / accent / background / surface / textPrimary / textSecondary / radius / gap</code></td></tr>
<tr><td><code>AFF.pluginId</code></td><td>string</td><td>主题所属插件 id</td></tr>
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
  <li>一个插件可以声明主 <code>theme</code> 加多套 <code>themes</code>，插件中心逐个列出、各自独立启用；同一时刻全局只生效一套（用户选一个使用）。</li>
  <li>主题文件读取上限 512KB；外部背景图上限 30MB；主题的图片缓存在宿主背景目录，不写入插件目录。</li>
  <li>重排只改变顺序与显隐，不改区块内部内容；要让某个区块「不存在」，直接写进 <code>sectionHidden</code>。</li>
</ul>
""",
}

PAGES['plugin/content.html'] = {
    "title": '内容包与插件数据',
    "desc": '内容包（只读）与插件专属数据目录（可读写）：声明、读取、base64 编解码、增删列目录、路径规则与上限。',
    "html": r"""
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

PAGES['plugin/inject.html'] = {
    "title": '页面注入指南',
    "desc": 'contributes.inject 的匹配规则、页面标识表、CSS/JS 注入时机与示例、连续失败 3 次熔断。',
    "html": r"""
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

PAGES['plugin/links.html'] = {
    "title": '通用协议联动（网页 ↔ App）',
    "desc": 'contributes.links 响应 aff:// 协议：协议格式、清单声明、AFFLinkHost/AFFLink 接口、内置探针插件、边界。',
    "html": r"""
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

PAGES['plugin/native-ui.html'] = {
    "title": '原生界面改写与页签',
    "desc": 'contributes.ui 全能力：底部页签、定位控件、改 16 种属性、插入/替换/移除/移动控件、悬浮图片、换图标、整页接管与完整示例。',
    "plain": '不只是网页：插件能往底部导航加页签，改应用里原生页面的字、颜色、尺寸和显隐，能插按钮、替换或摘掉控件，能在任意位置盖图，还能把整个内置页面换成自己的网页。',
    "html": r"""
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
  <li><code>icon</code>：可以是<b>应用内置 drawable 名</b>（如 <code>ic_nav_all</code>），也可以是 <b>SVG 矢量 / 包内图片 / 外部图片 URL</b>（如 <code>icons/panel.svg</code>、<code>https://…/panel.png</code>、内联 <code>&lt;svg&gt;…&lt;/svg&gt;</code>）。写法与支持范围见 <a href="reference.html#icons">全量参考 · 图标定义</a>；加载失败或没填时退回默认图标。</li>
  <li>最多 <b>8 个</b>，超出的忽略 —— 底部导航挤成一排按钮就没法用了。</li>
  <li>只读<b>已启用</b>插件：停用或云端关闭后页签立刻消失，不会留点不动的空壳。</li>
  <li>写 <code>"fullBleed": true</code>（或 <code>"chrome":"none"</code>）可去掉宿主标题条、整页接管；写 <code>"replace": "all|free|whitelist|about|plaza"</code> 可顶替内置页签。取数与交回宿主放行见 <a href="host-bridge.html">宿主桥与整页接管 API</a>。</li>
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

<h2 id="edit">移除、替换、移动控件</h2>
<p>除了改属性和在控件旁插入（<code>add</code>），同一条规则还可以直接对命中控件做结构操作：</p>
<table>
<thead><tr><th>字段</th><th>取值</th><th>作用</th></tr></thead>
<tbody>
<tr><td><code>remove</code></td><td><code>true</code></td><td>把命中的控件从父容器摘掉（不再处理后续规则）</td></tr>
<tr><td><code>replace</code></td><td>object</td><td>用新控件替换命中的控件，字段与 <code>add</code> 完全相同（<code>text / textSize / textColor / bgColor / corner / padding / bold / click</code>）</td></tr>
<tr><td><code>move</code></td><td>string</td><td>在同级容器里移动命中控件：<code>up</code> / <code>down</code> / <code>first</code> / <code>last</code> / <code>before:&lt;文字&gt;</code> / <code>after:&lt;文字&gt;</code>（按文字包含匹配同级控件）</td></tr>
</tbody>
</table>
<pre><code>{
  "ui": [
    { "page": "MainActivity", "find": { "text": "冷门入口" }, "remove": true },
    { "page": "MainActivity", "find": { "text": "旧按钮" },
      "replace": { "text": "新按钮", "bgColor": "#142F6BFF", "corner": 12, "click": "service:my.open" } },
    { "page": "MainActivity", "find": { "text": "本地播放器" }, "move": "first" }
  ]
}</code></pre>
<p>三项都在每次页面 resume 时套用；插件停用 / 云控下架后不再套用，已做的改动随页面重建消失。</p>

<h2 id="override">整页接管（contributes.pages）</h2>
<p>上面的规则都是「在原页面上改」；如果某个内置界面整体不适合改，可以直接<b>整页接管</b>：清单写 <code>contributes.pages</code>，<code>target</code> 写 Activity 简单类名或别名，<code>type</code> 默认 <code>web</code>（<code>entry</code> 写包内 HTML），也可写 <code>type:"native"</code>（<code>class</code> 写继承 <code>aff.api.NativePage</code> 的插件类，<code>dex</code> 写类所在 dex，见下节 <a href="#native-page">原生 View 整页接管</a>）；<code>mode</code> 默认 <code>override</code>（<code>enhance</code> 只登记不接管），多插件冲突按 <code>priority</code> 取最大。插件停用 / 卸载 / 云控下架 / 入口缺失 / 主文档加载失败 / dex 加载异常时立刻回落原生页；<b>保护名单</b>：<code>UpdateGateActivity / CloudGateActivity / LegalActivity / LegalConsentActivity / LoginActivity / PluginHostActivity / PluginSettingsActivity / PluginLinkActivity / PluginProbeActivity / GuardConfirmActivity / MagicLoader / GameActivity / MainActivity</code> 不可接管（<code>PluginCenterActivity</code> 自 5.72 起允许接管）。字段与保护名单全表见 <a href="reference.html#pages">全量参考 · 页面接管</a>。</p>
<p><b>5.72+ 可接管四中心</b>：<code>JobCenterActivity</code>（任务，别名 <code>jobs</code>）、<code>InboxActivity</code>（消息，<code>inbox</code>）、<code>PluginCenterActivity</code>（插件中心，<code>plugins</code>）、<code>StorageCenterActivity</code>（存储，<code>storage</code>）。整页接管模式下宿主不画顶栏与来源条，状态栏 / 导航栏随主题着色，由插件页自绘微信风格导航栏；插件页里可用 <code>hostBack()</code> 返回、<code>hostOpenNative('plugins')</code> 回到原生插件中心。停用自身时宿主自动打开原生插件中心，用户永远能恢复。</p>
<pre><code>"pages": [
  { "target": "ExportActivity", "entry": "pages/override.html", "mode": "override", "priority": 10 },
  { "target": "JobCenterActivity", "entry": "pages/jobs.html", "mode": "override", "priority": 10 },
  { "target": "InboxActivity", "entry": "pages/inbox.html", "mode": "override", "priority": 10 },
  { "target": "PluginCenterActivity", "entry": "pages/plugins.html", "mode": "override", "priority": 10 },
  { "target": "StorageCenterActivity", "entry": "pages/storage.html", "mode": "override", "priority": 10 }
]</code></pre>


<h2 id="native-page">原生 View 整页接管（type: native，5.81+）</h2>
<p>当目标页面是 <b>Compose</b>（无法用 <code>contributes.ui</code> 遍历）或需要完全自定义的原生控件与性能时，可以写一个 Java / Kotlin 类继承 <code>aff.api.NativePage</code>，返回一棵原生 Android View 树，由宿主把目标页面整页替换掉。它运行在主进程，只能通过宿主桥拿数据与操作系统能力，权限与 JS 桥一致；插件停用 / 卸载 / 云控下架 / dex 加载异常立即移除插件 View 并恢复原页面。</p>
<h3 id="native-page-manifest">清单声明</h3>
<pre><code>"pages": [
  { "target": "JobCenterActivity", "type": "native", "class": "com.example.theme.JobsPage",
    "dex": "classes.dex", "mode": "override", "priority": 20 },
  { "target": "PlazaActivity", "type": "native", "class": "com.example.theme.PlazaPage", "dex": "classes.dex" }
]</code></pre>
<div class="table-wrap"><table>
<thead><tr><th>字段</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>target</code></td><td>Activity 简单类名 / 全类名 / 别名（<code>jobs / inbox / plugins / storage</code> 等）；保护名单内的目标直接忽略。</td></tr>
<tr><td><code>type</code></td><td><code>web</code>（默认，<code>entry</code> 接管为 WebView 页面）或 <code>native</code>（<code>class</code> + <code>dex</code>，原生 View 接管）。省略 <code>type</code> 但写了 <code>class</code> 时自动按 <code>native</code> 处理。</td></tr>
<tr><td><code>class</code></td><td>继承 <code>aff.api.NativePage</code> 的完整类名，必须有公开无参构造函数。</td></tr>
<tr><td><code>dex</code></td><td>插件包内 dex 相对路径，默认 <code>classes.dex</code>；根目录任意 <code>*.dex</code> 都会加入类路径，按需拆分。</td></tr>
<tr><td><code>mode</code> / <code>priority</code></td><td><code>override</code> 整页接管（默认）或 <code>enhance</code> 只登记；多个插件命中同一目标取 <code>priority</code> 最大者，同分按启用顺序。</td></tr>
</tbody>
</table></div>
<p>编译时不要打包 <code>aff.api</code>：宿主类加载器已经提供 <code>aff.api.NativePage</code> 与 <code>aff.api.NativeBridge</code>。插件代码只依赖 <code>android.*</code>、<code>java.*</code>、<code>org.json.*</code> 与 <code>aff.api</code>，不要引用宿主 <code>com.mineways.*</code>（类加载器会拦截，且会被扫描拒装）。</p>
<h3 id="native-page-class">页面类骨架</h3>
<pre><code>package com.example.theme;

import aff.api.NativeBridge;
import aff.api.NativePage;
import android.content.Context;
import android.view.View;
import org.json.JSONObject;

public final class JobsPage extends NativePage {
    @Override
    public View onCreateView(Context ctx, NativeBridge bridge) {
        // 返回自己的 View 树；返回 null 或抛异常则保留原生页
        // 数据与动作统一走 bridge.call(...)，例如读取任务：
        String json = bridge.call("hostJobs", "[]");
        ...
        return rootView;
    }

    @Override public void onResume()  { /* 页面恢复，可刷新数据 */ }
    @Override public void onPause()   { /* 页面暂停 */ }
    @Override public void onDestroy() { /* 释放资源 */ }
    @Override public boolean onBackPressed() {
        return false; // 返回 true 表示已消费（如关闭自己的详情层）
    }
}</code></pre>
<h3 id="native-bridge">NativeBridge 接口</h3>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>用途</th></tr></thead>
<tbody>
<tr><td><code>context()</code> / <code>pluginId()</code></td><td>页面 Context 与当前插件 id。</td></tr>
<tr><td><code>call(method, argsJson)</code></td><td>同步调用宿主桥（<code>argsJson</code> 是参数数组，例如 <code>bridge.call("hostPlazaList", "[\"\",\"map\",\"all\",false,0]")</code>）；与 <a href="api.html">AFFPlugin</a> / <a href="host-bridge.html">宿主桥</a> 同名同参，返回 JSON 字符串；无此方法或参数不符返回 <code>{"ok":false,"code":"NO_METHOD"}</code>，异常返回 <code>BRIDGE_ERROR / BAD_ARGS</code>。</td></tr>
<tr><td><code>callAsync(method, argsJson, Callback)</code></td><td>后台线程执行同一调用，回调在主线程；用于下载、目录同步等耗时操作。</td></tr>
<tr><td><code>themeTokens()</code></td><td>当前主题令牌 JSON（颜色 / 圆角 / 字号 / 深浅色等），原生自绘用于跟随主题。</td></tr>
<tr><td><code>toast(msg)</code> / <code>back()</code> / <code>closePage()</code></td><td>提示 / 返回上一页 / 关闭当前页面。</td></tr>
<tr><td><code>openNative(target)</code></td><td>打开宿主原生页面（如 <code>plugins</code> 原生插件中心、<code>plaza</code> 等），走接管放行。</td></tr>
<tr><td><code>pickDocument(mime, Callback)</code></td><td>调起系统文件选择器，回调返回选中文件 URI JSON（普通 Activity 与 Compose 宿主都可用）。</td></tr>
<tr><td><code>runOnUi(r)</code></td><td>把 Runnable 投递到主线程。</td></tr>
</tbody>
</table></div>
<h3 id="native-page-ui">读取原页面控件（可选）</h3>
<p>原生页在接管前仍是宿主原页面，可以用快照与选择器读取 / 操作原控件（适合在自定义页里复用原页面的按钮、表单字段，或先取数据再自绘）：</p>
<div class="table-wrap"><table>
<thead><tr><th>方法</th><th>说明</th></tr></thead>
<tbody>
<tr><td><code>uiSnapshot()</code></td><td>返回当前原页面控件 JSON 数组；每项含 <code>key / seq / type / text / hint / checked / progress / max / enabled / group / label / options / selectedIndex / sub / bgColor / textColor</code>。<code>type</code> 如 <code>button / edit / switch / seek / spinner / text</code> 等。</td></tr>
<tr><td><code>uiClick(selector)</code> / <code>uiLongClick(selector, ms)</code></td><td>点击 / 长按（<code>group:&lt;分组&gt;</code> 点击整组；普通选择器先匹配按钮再匹配任意控件）。</td></tr>
<tr><td><code>uiSetText(selector, text)</code> / <code>uiSetChecked(selector, bool)</code> / <code>uiSetProgress(selector, n)</code></td><td>改输入框 / 开关 / 进度。</td></tr>
<tr><td><code>uiOptions(selector)</code> / <code>uiSelect(selector, value)</code></td><td>读取下拉选项 / 选择下拉项（支持文本或 <code>#index</code>）。</td></tr>
<tr><td><code>borrowOriginal(selector)</code> / <code>returnOriginal(view)</code> / <code>returnAllOriginals()</code></td><td>把原页面某个控件借出来嵌进自己的 View 树，用完归还（页面销毁宿主也会回收）。</td></tr>
<tr><td><code>uiInvoke(methodName, arg)</code> / <code>targetName()</code></td><td>调用被接管 Activity 的无参公共方法 / 取目标 Activity 简单类名。</td></tr>
</tbody>
</table></div>
<p><b>选择器语法</b>：<code>id:&lt;android:id 名&gt;</code>（如 <code>id:search_edit</code>）、<code>seq:&lt;快照序号&gt;</code>、<code>text:&lt;文字&gt;</code>（或裸文字，按包含 / 前缀匹配）、<code>group:&lt;分组名&gt;</code>。列表项需配合 <code>uiSelect</code> 或点击文本。</p>
<pre><code>// 先看原页面有哪些控件
JSONArray snap = new JSONArray(bridge.uiSnapshot());
// 改输入框并点搜索按钮
bridge.uiSetText("id:search_edit", "树屋");
bridge.uiClick("搜索");
// 拿到原页面的列表控件嵌入自己的布局
View list = bridge.borrowOriginal("id:result_list");</code></pre>
<h3 id="native-page-lifecycle">挂载、回退与限制</h3>
<ul>
  <li>宿主在 Activity 创建 / 恢复时替换内容并调用 <code>onCreateView</code>；返回 <code>null</code> 或抛异常视为接管失败，保留原生页；<code>onResume / onPause / onDestroy / onBackPressed</code> 由宿主转发。</li>
  <li>插件停用、卸载、云控下架、入口 dex 缺失 / 加载失败 / 类校验失败时立即移除插件 View 并恢复原生界面；<code>PluginCenterActivity</code> 被接管后若插件不可用，宿主自动打开原生插件中心，用户永远能恢复。</li>
  <li>原生页里不要持有 Activity / View 静态引用；数据与写操作一律用 <code>bridge.call(...)</code>，宿主会按 <code>manifest.permissions</code> 二次复核权限。</li>
  <li>保护名单页（更新闸门、云控闸门、协议 / 登录、插件宿主、主界面等）不可接管；详见上文保护名单。</li>
</ul>
<p><b>完整参考实现</b>：<a href="theme.html#official">微信主题 5.7.0</a>（30 个原生接管页，源码与 dex 都在插件包内，可直接对照）。</p>

<h2 id="bluefish">完整示例：蓝色大肥鱼</h2>
<p>这个插件的完整拆解（清单、主题令牌、Canvas 自绘背景、宿主脚本、设置项链路与验证清单）单独成篇：<a href="bluefish.html">实战：蓝色大肥鱼全解</a>。本节不再重复整段代码。</p>
<h2 id="cloud">云控边界</h2>
<p>这一条不开放，插件改不了：</p>
<ul>
  <li><b>停用即失效</b>：插件被用户停用或被云端关闭/下架后，它声明的页签、<code>ui</code> 规则、<code>icons</code>、悬浮层全部立刻失效，界面回到原生样子。</li>
  <li><b>总开关优先</b>：插件系统总开关关闭时，上面所有能力一起停用。</li>
</ul>
<p>插件可以自己选择不读取云控下发的参数，但绕不过「停用即失效」这条。</p>

<h2 id="limits">限制</h2>
<ul>
  <li>原生界面改写（<code>contributes.ui</code>）是<b>声明式</b>的：能改外观、文案、位置；要执行插件代码做复杂整页交互，用 <a href="#native-page">原生 View 整页接管（type: native）</a> 或插件自己的 HTML 页，二者都在宿主主进程边界内、需通过宿主桥与权限复核，停用即撤销。</li>
  <li>Compose 页面的内部控件无法按 View 遍历改（Compose 不是 View 树）；这些页面能改的是 <code>image</code> 悬浮层，以及页面主动读取的 <code>slot</code> 配置（如本地播放器的标题、封面、强调色）。</li>
  <li>页签的导航目的地在每次启动时动态生成，进程被杀后恢复现场会退回第一个页签。</li>
  <li>新增 / 卸掉底部页签需要重启应用才会刷新；图标、文案与接管规则在页面下次 resume / 启动时生效。</li>
</ul>
""",
}

PAGES['plugin/native.html'] = {
    "title": '原生插件开发指南',
    "desc": '带 dex/so 的原生插件：manifest.native、入口类契约（v1 invoke + v2 静态方法）、:plugin 进程模型、构建、安全红线、后台任务/定时/启动事件。',
    "plain": '网页插件不够用时（要跑 JNI 原生库、做大量计算、处理后端任务），可以往包里放 dex 和 so。宿主把它放进独立的 plugin 进程运行，崩溃不会拖垮主应用。',
    "html": r"""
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


<h2 id="native-page">整页原生界面接管（NativePage）</h2>
<p>如果目标只是把某个原生功能页整页换成自己的 Java / Kotlin View 树（而不是在 <code>:plugin</code> 进程跑后台任务），用 <code>contributes.pages[].type = "native"</code> + 继承 <code>aff.api.NativePage</code>。它与上面 <code>native.service</code> 的 <code>:plugin</code> 原生插件是两回事：<code>NativePage</code> 运行在主进程、由宿主挂载到目标 Activity，停用 / 卸载 / 云控下架立即回落原生页，并且可以调用全部宿主数据桥（<code>hostPlaza*</code>、<code>hostJobs</code> 等）与快照接口。</p>
<pre><code>// manifest.json
"pages": [{ "target": "PlazaActivity", "type": "native", "class": "com.example.theme.PlazaPage",
            "dex": "classes.dex", "mode": "override", "priority": 20 }]

// 插件代码（无需打包 aff.api，宿主提供）
public final class PlazaPage extends aff.api.NativePage {
    @Override
    public android.view.View onCreateView(android.content.Context ctx, aff.api.NativeBridge b) {
        // 返回自己的 View 树；返回 null 则保留原生页
        return myRootView;
    }
}</code></pre>
<p>完整 <code>NativeBridge</code> 接口、控件快照与选择器语法、生命周期与回退规则见 <a href="native-ui.html#native-page">原生界面改写 · 原生 View 整页接管</a>；官方参考实现：<a href="theme.html#official">微信主题 5.7.0</a>（30 个原生接管页）。</p>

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
$ANDROID_HOME/build-tools/36.1.0/d8.bat --lib $ANDROID_HOME/platforms/android-34/android.jar     --output out out/com/example/nativeplug/Entry.class

# 3) 生成的 out/classes.dex 放到插件根目录</code></pre>
<p>带 so 时用 NDK 或 clang 交叉编译，输出放到 <code>libs/</code> 并把 <code>libs/xxx.so</code> 写进 <code>native.libs</code>：</p>
<pre><code>$ANDROID_NDK_HOME/toolchains/llvm/prebuilt/windows-x86_64/bin/aarch64-linux-android26-clang     -shared -fPIC -o libs/libcore.so core.c</code></pre>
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

<h2 id="background">后台任务、定时与事件钩子</h2>
<p>三者都通过 <code>native.service</code> 的 <code>invoke(method, args)</code> 工作；没有原生入口的插件调用 <code>submitJob / schedule</code> 会得到 <code>NO_NATIVE</code>。</p>

<h3 id="bg-job">后台任务 submitJob</h3>
<pre><code>var r = JSON.parse(AFFPlugin.submitJob('重建索引', 'rebuild', '{"force":true}'));
if (r.ok) console.log('任务 id', r.id);
else console.warn(r.code);                 // NO_NATIVE / JOB_DENIED</code></pre>
<ol class="steps">
  <li>在任务中心提交一条任务：<code>kind = plugin_&lt;flagId&gt;</code>，标题是你传的 <code>title</code>（为空则默认「插件名 · 后台任务」）。</li>
  <li>工作线程先调用 <code>PluginNative.call</code> 执行 <code>invoke(method, args)</code>（进度从 0.05 开始）。</li>
  <li>入口返回后，返回值写入任务「结果」，进度置 1.0，任务完成；入口抛异常或超时则任务失败并记录原因。</li>
  <li>任务在「关于 → 快捷入口 → 任务中心」查看进度 / 结果 / 取消；返回的 <code>id</code> 可用来对账。</li>
</ol>
<ul>
  <li><b>取消是协作式的</b>：<code>invoke</code> 执行期间宿主只打取消标记，等原生调用返回后才标记已取消；原生入口本身不能被打断。</li>
  <li>任务中心受云控总闸控制：总闸关闭时 <code>submitJob</code> 返回 <code>JOB_DENIED</code>；全局并发默认 2，与导出 / 转换共用队列。</li>
  <li>插件任务没有登记重试 Factory，任务中心不能点重试，需要重新发起。</li>
</ul>

<h3 id="bg-schedule">定时任务 schedule</h3>
<pre><code>// 每 60 分钟调用一次 Entry.invoke("heartbeat", "")
var s = JSON.parse(AFFPlugin.schedule(60, 'heartbeat', ''));
if (s.ok) {
  AFFPlugin.storageSet('sched_id', s.id);
  console.log('定时任务 id', s.id);         // 形如 s1m2n3o4_0
}
var ok = AFFPlugin.unschedule(s.id);      // 取消</code></pre>
<ul>
  <li><b>最小间隔 15 分钟</b>：小于 15 会被钳到 15；单位是分钟。</li>
  <li><b>调度存储</b>：保存在 <code>aff_plugins</code> 的 <code>schedules</code> 里（id、pluginId、method、args、intervalMin）。</li>
  <li><b>触发方式</b>：AlarmManager 一次性闹钟（<code>setAndAllowWhileIdle</code>）；<code>PluginScheduleReceiver</code> 收到广播后在后台线程调用 <code>PluginNative.call</code>，完成后排下一次。若此时插件已被停用或卸载，自动移除调度。</li>
  <li><b>开机与覆盖安装</b>：系统发 <code>BOOT_COMPLETED</code> / <code>MY_PACKAGE_REPLACED</code> 后，宿主按原间隔重新排程（从头算一个完整间隔）。</li>
  <li><b>省电影响</b>：系统进入深度休眠时闹钟可能延后触发（Doze），不会丢失，但不保证精确到分钟。</li>
  <li>插件停用 / 云端关闭 / 卸载：触发时发现不可用会自动清掉调度；卸载还会调用 <code>PluginScheduler.forgetPlugin</code> 一次性清理该插件的全部定时任务。</li>
</ul>

<h3 id="bg-event">启动事件 event:app_start</h3>
<ul>
  <li>应用启动完成插件初始化后，宿主对<b>所有已启用且带原生入口</b>的插件各起一个独立线程，调用 <code>invoke("event:app_start", "")</code>（类对 <code>onEvent</code> 时走 <code>onEvent("app_start", "")</code>）。</li>
  <li>异步执行、不阻塞启动；返回值被忽略。</li>
  <li>适合轻量预热、检查本地缓存、上报计数；不要在这里做耗时操作，重活由用户操作触发 <code>submitJob</code>。</li>
  <li>其它自定义方法可通过 <code>callPlugin</code> / <code>submitJob</code> 主动触发。</li>
</ul>

<h3 id="bg-debug">怎么看结果与排错</h3>
<ol class="steps">
  <li><b>任务</b>：任务中心找标题对应的记录，结果栏就是 <code>invoke</code> 的返回值；失败时显示异常信息。</li>
  <li><b>定时</b>：确认 <code>schedule</code> 返回 <code>ok:true</code>、间隔 ≥ 15、插件仍启用；省电模式 / 强杀后台可能延迟。可在 <code>invoke</code> 里把执行记录写文件，由下一次页面打开时核对。</li>
  <li><b>事件</b>：入口返回值不会展示，可直接用标准 Java 文件 API 写日志（路径写在插件内常量里，或由网页先写入配置）。</li>
  <li><b>日志</b>：网页层用 <code>AFFPlugin.log(msg)</code>，logcat tag 为 <code>MwPlugin:&lt;id&gt;</code>；系统日志可在「关于 → 诊断 → 日志记录」查看和复制。</li>
</ol>
<table>
<thead><tr><th>项目</th><th>值 / 说明</th></tr></thead>
<tbody>
<tr><td>原生调用超时</td><td>300 秒（连接等待 30 秒）</td></tr>
<tr><td>定时最小间隔</td><td>15 分钟</td></tr>
<tr><td>定时数量</td><td>不设硬上限（调度表随 <code>aff_plugins</code> 保存）</td></tr>
<tr><td>任务并发</td><td>任务中心全局并发（默认 2）</td></tr>
<tr><td>没有原生入口</td><td><code>submitJob / schedule</code> 返回 <code>NO_NATIVE</code></td></tr>
</tbody>
</table>
""",
}

PAGES['plugin/bluefish.html'] = {
    "title": '实战：蓝色大肥鱼全解（主题 · 自绘 · 设置 · 导出）',
    "desc": '官方示例插件 com.aff.bluefish 逐文件拆解：清单、JS 主题、Canvas 自绘、main.js、设置链路、安装验证与改造指南。',
    "html": r"""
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
  var ok = AFF.writeFile(o.obj, '# bluefish theme · 蓝色大肥鱼
' + s);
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

PAGES['plugin/lifecycle.html'] = {
    "title": '生命周期与权限',
    "desc": '插件从导入、校验、安装、钩子、启停、运行到卸载的流程；云端开关与远程下架；崩溃兜底；权限模型。',
    "plain": '插件从导入到卸载的一生：每一步失败都有明确提示，云端随时可以整体或单个关掉它。',
    "html": r"""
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

<h2 id="hooks">管理流程钩子</h2>
<p>安装、卸载、未捕获异常、系统权限申请这四个管理流程都允许已启用插件通过 <code>script</code> 注册的钩子参与：<code>install_before</code> 可拒绝安装或强制覆盖、<code>uninstall_before</code> 可阻止卸载、<code>crash</code> 收到异常摘要、<code>permission_before</code> 可返回 <code>allow / deny / explain</code>（<code>explain</code> 先弹说明再申请，<code>deny</code> 直接拦下不弹系统框）。插件只能否决、解释、记录，不能伪造系统授权结果。事件表与返回值约定见 <a href="reference.html#hooks">全量参考 · 管理流程钩子</a>。</p>

<h2 id="enable">启停与开关</h2>
<ul>
  <li><b>用户启停</b>：插件中心每条有「启用 / 停用」，停用后首页卡片、关于页入口、站点、注入、主题、页面接管、插槽条目、管理钩子一并失效；重新启用恢复。</li>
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
<p>从生命周期角度看：插件停用、云控关闭或卸载时，未执行的任务与定时调度会被清掉；原生入口的 <code>invoke</code> 调用不因页面关闭而中断。</p>
<p>方法签名与调用上限见 <a href="api.html#jobs">插件 API · 后台任务与定时</a>；原生侧实现细节（调度存储、Doze、启动事件）见 <a href="native.html#background">原生插件开发指南 · 后台任务、定时与事件钩子</a>。</p>
<h2 id="crash">崩溃兜底</h2>
<ul>
  <li>同一插件 5 分钟内崩溃 3 次 → 自动停用，管理页显示「反复崩溃已自动停用」，可手动重新启用并清零计数。</li>
  <li>插件页加载失败也会记一次失败。</li>
  <li>注入连续失败 3 次 → 只熔断这条注入，插件其余功能仍可用。</li>
</ul>

<h2 id="remove">卸载与清理</h2>
<ul>
  <li>插件中心点「卸载」并确认（<code>uninstall_before</code> 钩子返回 <code>allow:false</code> 时会被拦下）：删除插件目录、注册表记录、定时任务、插件数据目录（<code>files/plugin_data/&lt;flagId&gt;/</code>）与插件自己的偏好数据（<code>aff_plugin_&lt;id&gt;</code>）。内置插件随 APK 分发，可停用但不可卸载。</li>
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

PAGES['plugin/review.html'] = {
    "title": '安全与审核规范',
    "desc": '静态扫描拒装符号表、运行时类加载拦截、权限最小化、注入与界面改写注意、发布前自查清单。',
    "html": r"""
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

PAGES['plugin/troubleshoot.html'] = {
    "title": '报错与排查 + FAQ',
    "desc": '安装/运行/桥错误码/原生定时排错、页面接管与插槽排错、常见问答（原 FAQ 并入）、取日志与反馈。',
    "plain": '插件出问题分几类：装不上、打不开 / 调不通、后台不跑、界面没变化。按提示原文对照原因与做法，常见疑问也在这一页。',
    "html": r"""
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
<tr><td>id 不合法（要求小写字母/数字/点…）</td><td>id 不符合 <code>^[a-z0-9]+(\.[a-z0-9_-]+)+$</code> 或用了大写</td><td>改成反向域名写法，如 <code>com.example.mytool</code></td></tr>
<tr><td>id 不能以 plugin_ 开头</td><td>与宿主插件投影前缀冲突</td><td>换一个前缀</td></tr>
<tr><td>缺少 name / version 必须是…</td><td>清单缺必填字段或版本不是数字点分</td><td>补 <code>name</code>；版本写 <code>1.0</code> 或 <code>1.0.0</code></td></tr>
<tr><td>apiVersion N 高于本应用支持的 1</td><td>插件按未来接口编写</td><td>把 <code>apiVersion</code> 改为 1 或删除（默认 1）</td></tr>
<tr><td>entry 路径不合法 / 安装包缺少入口文件：…</td><td>entry 含 <code>..</code>、绝对路径，或包内没有该文件</td><td>检查 entry 相对路径与包内实际文件名大小写</td></tr>
<tr><td>清单里的 icon / native.libs 不存在：…</td><td>清单引用了包内没有的文件</td><td>补文件或删掉该引用</td></tr>
<tr><td>安装包含非法路径（zip slip）：…</td><td>zip 条目含 <code>..</code> 或绝对路径/符号链接</td><td>用规范打包脚本重新打包，不要手工塞非常规路径</td></tr>
<tr><td>安装包文件数超过 200000 上限 / 解压后体积超过 4GB 上限</td><td>包内文件太多或解压太大</td><td>减少文件（合并资源）、清理无用文件</td></tr>
<tr><td>已有更高版本 X，降级安装需要强制覆盖</td><td>同 id 新包版本低于已安装版本</td><td>升版本号重新打包；或按界面提示强制覆盖（会替换旧版）</td></tr>
<tr><td>安装已被插件拦截 / 已被插件拦截（卸载时）</td><td>某个已启用插件的 <code>install_before</code> / <code>uninstall_before</code> 钩子返回了 <code>allow:false</code></td><td>看提示里带出的 message；停用那个插件后再装 / 卸</td></tr>
<tr><td>插件数量已达上限（500 个）</td><td>安装数量到顶</td><td>卸载不用的插件</td></tr>
<tr><td>插件 id 与内置功能冲突：…</td><td>id 与本地功能注册表 key 同名</td><td>换 id</td></tr>
<tr><td>native.service 不能指向宿主类</td><td>入口类以 <code>com.mineways.</code> 开头</td><td>用插件自己的包名</td></tr>
<tr><td>插件系统已被云端关闭</td><td>插件总开关被远程关闭</td><td>联系开发者申请恢复；见 <a href="../contribute/credits.html#contact">联系与反馈</a></td></tr>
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
<tr><td>配了 <code>contributes.pages</code> 但点进去还是原生页</td><td>插件停用 / 入口文件缺失 / <code>mode</code> 写成 <code>enhance</code> / <code>target</code> 在保护名单内 / 被更高 <code>priority</code> 的插件抢走</td><td>确认插件已启用、<code>entry</code> 文件存在、<code>mode:"override"</code>；对照 <a href="reference.html#pages">页面接管</a> 的保护名单与优先级</td></tr>
<tr><td>插槽条目 / 声明式组件不显示</td><td><code>point</code> 写错、没写 <code>slot:</code> 前缀、组件 JSON 不合法、或 <code>action</code> 不是 <code>component</code> 且没写 <code>component</code> 字段</td><td>对照 <a href="reference.html#slotslist">插槽点一览</a> 检查点全名；组件写 <code>component</code>（或 <code>json</code>）对象；看 logcat 有无解析错误</td></tr>
<tr><td>设置项 / 按钮类控件点了没反应</td><td><code>button</code> 的 <code>service</code> 没注册或对应插件被停用</td><td>确认脚本顶层调用了 <code>AFF.registerService</code>，或原生入口实现了 <code>onRegisterServices</code></td></tr>
<tr><td>权限弹窗没出现，提示被插件拦截</td><td>某个插件的 <code>permission_before</code> 钩子返回了 <code>decision:"deny"</code>（或 <code>explain</code> 时用户点了取消）</td><td>看提示里的 message；停用对应插件后重试</td></tr>
</tbody>
</table></div>

<h2 id="bridge">能力桥返回错误码</h2>
<div class="table-wrap"><table>
<thead><tr><th>code</th><th>原因</th><th>怎么做</th></tr></thead>
<tbody>
<tr><td><code>PERM_DENIED</code></td><td>未在 <code>permissions</code> 声明对应权限（share / clipboard / notify / network / storage.read / storage.write / jobs.read / jobs.write / inbox.read / plugins.read / plugins.manage），或 <code>cloudGet</code> 的 key 不是 <code>plugin_&lt;flagId&gt;_</code> 前缀</td><td>补声明后重新导入；cloudGet 换自己前缀</td></tr>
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
<tr><td><code>BAD_ARGS</code></td><td>服务调用缺少参数（如服务名为空）</td><td>检查 <code>callService</code> / <code>service:</code> 写法</td></tr>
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

<h2 id="faq">常见问答</h2>
<h3>插件和内置功能有什么区别？</h3>
<p>内置功能随安装包发布、由宿主代码实现；插件是独立 zip，用户手动导入，能新增工具、站点、主题、内容包、注入、原生能力，还能改原生界面、接管页面、参与管理流程。插件不参与宿主签名与云控核心。</p>
<h3>插件到底能做什么、不能做什么？</h3>
<p>能：任意网页界面、调 70+ 个宿主能力、读写自己的数据目录与下载目录、网络请求（http/https + 自定义头）、打开宿主功能、调其它插件、后台任务、定时任务、启动事件、全局主题与自绘背景、页面注入、原生界面改写、整页接管、声明式组件、管理流程钩子、原生 dex/so。<br>不能：修改云控 / 更新闸门 / APK 签名、调用网易解密与 KGM 解密核心、接管保护名单里的页面、替换应用启动图标、伪造系统授权结果、绕过权限模型访问未声明能力。完整矩阵见 <a href="overview.html#freedom">最高自由度能力矩阵</a>。</p>
<h3>网页里能用 npm / 打包工具吗？</h3>
<p>可以。用 Vite / esbuild 等把代码打成普通脚本（IIFE 或单文件），引用相对路径资源即可；不建议直接发布 <code>type="module"</code>，因为 <code>file://</code> 下模块加载可能被 CORS 拦截。</p>
<h3>为什么 script 里取不到 AFFPlugin？</h3>
<p><code>window.AFFPlugin</code> 只在插件宿主页（PluginHostActivity）注入；页面脚本需在 DOM 就绪后调用。注入到别的宿主页面的脚本没有 AFFPlugin。</p>
<h3>fetch 为什么不能直接调接口？</h3>
<p>页面自己发起的跨域 fetch 受 WebView 同源策略限制；联网请统一走 <code>AFFPlugin.fetch / fetchWithHeaders</code>（宿主代理，需要 <code>network</code> 权限）。</p>
<h3>能读手机里的任意文件吗？</h3>
<p>不能直接读。用户主动选的文件走 <code>pickFile</code>（SAF，≤ 64 MB）；插件自己的数据目录随时读写；公共下载目录只能写自己插件的子目录；包内文件用相对路径或 <code>pluginAssetRead</code>。</p>
<h3>页面状态存在哪？</h3>
<p>三个选择：<code>localStorage</code>（页面级）、<code>storageSet/Get</code>（键值配置）、<code>pluginWriteFile</code> 等（数据目录，任意文件）。后两者在卸载插件（默认删数据）时清空。</p>
<h3>原生插件能拿到 Context 吗？静态变量为什么没保留？</h3>
<p>不能：入口契约只有 <code>invoke(String method, String args)</code>，需要路径/参数时由网页层传 <code>args</code>。宿主每次调用都会重建 <code>PluginClassLoader</code>，静态状态不跨调用保留；要持久化请用标准文件 I/O 写文件，或把状态保存在网页层的数据目录后通过 <code>args</code> 传入。</p>
<h3>插件能常驻后台服务吗？</h3>
<p>不能自行拉起常驻 Service；后台能力通过任务中心、定时任务（≥ 15 分钟）与启动事件提供。原生代码在 <code>:plugin</code> 进程中执行。</p>
<h3>主题包为什么没生效？</h3>
<p>确认三点：<code>contributes.theme.file</code>（或 <code>themes[].file</code>）指向的文件存在且是合法 JSON；在插件中心点了「使用」；颜色格式是 <code>#RRGGBB</code> 或 <code>#AARRGGBB</code>（写错会被忽略）。</p>
<h3>注入生效范围为什么和预期不同？</h3>
<p><code>pages</code> 按页面标识匹配：<code>plugin</code> 只匹配插件页，<code>web:*</code> 只匹配 WebView 宿主页，<code>*</code> 才全选。在线工具页标识是 <code>web:&lt;域名&gt;</code>。见 <a href="inject.html">页面注入指南</a>。</p>
<h3>升级要换 id 吗？会丢数据吗？</h3>
<p>不要换 id：同 id 直接导入新版本即可覆盖，<code>version</code> 必须不低于旧版（降级需要强制覆盖）；换 id 会被当成另一个新插件。升级会保留用户的启用状态与插件数据目录/键值存储，定时任务按原记录继续。</p>
<h3>怎么做插件商店 / 怎么分发？</h3>
<p>当前没有内置商店，只支持本地 zip 导入。把 zip 放网盘 / 聊天 / 仓库 Release，让用户在插件中心手动导入，并提醒只装可信来源。资源投稿仍按 <a href="../advanced/publish-resource.html">上架资源</a> 的流程。</p>
<h3>怎么调试插件？</h3>
<p>页面里把返回结果打印到界面；<code>AFFPlugin.log()</code> 写 logcat（tag <code>MwPlugin:&lt;id&gt;</code>）；应用内「关于 → 诊断 → 日志记录」可取全量日志；原生调用结果在任务中心看。插件中心显示崩溃计数与自动停用状态。</p>

<h2 id="feedback">取日志与反馈</h2>
<ul>
  <li>发邮件到 <a href="mailto:1871915299@qq.com">1871915299@qq.com</a>，主题写「插件问题：插件名」；附：应用版本（关于 → 概览）、插件 id 与版本、复现步骤、返回原文 / logcat 片段。</li>
  <li>能访问 GitHub 时也可以到 <a href="https://github.com/151shi23/AshenFlameFoundry/issues" target="_blank" rel="noopener">Issues</a> 提；插件机制改进建议同样欢迎。</li>
</ul>
""",
}

PAGES['contribute/guide.html'] = {
    "title": '贡献指南与写作规范',
    "desc": '怎么改文档：仓库结构、修改一篇文档、新增一篇文档、提 PR 与发布前自检；以及写作规范：以源码为准、可操作、报错三件套、风格与 AI 可抓取约定。',
    "plain": '改文档很简单：改内容源 → python build.py → 本地预览 → 提 PR；写作以源码为准、面向新手、先说做成什么。',
    "toc": [('start', '开始之前'), ('layout', '仓库结构'), ('edit', '修改一篇文档'), ('new', '新增一篇文档'), ('pr', '提交 PR'), ('checklist', '发布前自检'), ('style', '写作规范'), ('cheatsheet', '文档站结构与改稿速记')],
    "html": r"""
<h1>贡献指南与写作规范</h1>
<p class="lead">文档站是纯静态站点，由 <code>build.py</code> 从内容源生成。修文字、补报错、加新页面都只需要改内容源；怎么写才算合格，在后半页「写作规范」。</p>
<h2 id="start">开始之前</h2>
<ul>
  <li>先读 <a href="{p}#style">写作规范</a>：内容以应用源码为准，不照抄旧说明、不凭猜测。</li>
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

<h2 id="style">写作规范</h2>
<p class="lead-inner">目标是让第一次用工具箱的人照着一页就能做成事，遇到报错能直接找到处理办法。</p>


<ul>
  <li><b>以源码为准</b>功能描述、路径、开关名、错误提示必须能在当前源码里对应到（Activity / 常量 / 字符串）。</li>
  <li><b>可操作</b>步骤从用户看到的第一屏写起，写清按钮名称（用「」包住）与预期结果；产物写完整路径或「怎么取出」。</li>
  <li><b>报错写「现象 → 原因 → 做法」</b>现象尽量用源码里的原提示，给出可验证的处理步骤。</li>
  <li><b>风格</b>简体中文、无 emoji、术语统一（「存档转模型」「基岩 ⇄ Java 转换」「任务中心」）；一句话能讲清就不写两句。</li>
  <li><b>HTML</b>正文允许 <code>&lt;code&gt;</code>、<code>&lt;b&gt;</code>、<code>&lt;a&gt;</code>、<code>&lt;table&gt;</code>；不要写脚本或外链样式。</li>
  <li><b>结构稳定</b>已有页面的路径不要改，确需更名时在 PR 里注明并保留跳转。</li>
</ul>

<h3 id="s-ai">AI 可抓取约定</h3>
<ul>
  <li>页面是服务端生成的完整 HTML，正文不依赖 JavaScript；脚本只负责主题、搜索与目录高亮。</li>
  <li><code>llms.txt</code> 按大分类 → 小分类 → 子分类列出全部页面与摘要；<code>search.json</code> 给出标题、分类路径、关键词与 URL；<code>sitemap.xml</code> 与 <code>robots.txt</code> 允许全站抓取。</li>
  <li>每个页面都带 <code>TechArticle</code> 与 <code>BreadcrumbList</code> JSON-LD，层级与页面内面包屑一致；报错页带 <code>FAQPage</code>。</li>
  <li>改版时保持语义标签（<code>main</code> / <code>article</code>、h1 → h2 不乱跳）与上述文件的持续生成。</li>
</ul>

<h2 id="cheatsheet">文档站结构与改稿速记</h2>
<table>
<thead><tr><th>我想改什么</th><th>改哪个文件</th><th>说明</th></tr></thead>
<tbody>
<tr><td>某个功能的步骤 / 报错 / 提示</td><td><code>catalog/&lt;分类&gt;.py</code></td><td>改对应 <code>TOOLS</code> 条目里的字段，不要改生成的 HTML</td></tr>
<tr><td>全局报错速查（安装、权限、存储、网络…）</td><td><code>content.py</code> 的 <code>GLOBAL_ERRORS</code></td><td>每条写 现象 / 原因 / 步骤 / 还不行</td></tr>
<tr><td>静态文档页（教程、开发、贡献、插件）</td><td><code>pages.py</code></td><td><code>title / desc / plain / toc / html</code>；<code>{p}</code> 自动替换成站点根相对前缀</td></tr>
<tr><td>侧栏分组与页面顺序</td><td><code>structure.py</code></td><td>大分类 → 小分类 → 子分类 → 页面</td></tr>
<tr><td>在线工具站点清单</td><td><code>data/web_tools.json</code></td><td>站点按分类 id 归组</td></tr>
<tr><td>旧页面改地址</td><td><code>build.py</code> 的 <code>build_redirects()</code></td><td>加一条 meta-refresh 跳转，别删旧地址</td></tr>
<tr><td>页面 SEO 标题 / 描述</td><td><code>seo.py</code> 的 <code>PAGE_SEO</code></td><td>可选项；不写则用默认拼法</td></tr>
</tbody>
</table>

""",
}

PAGES['contribute/credits.html'] = {
    "title": '署名、许可与联系反馈',
    "desc": '主开发与贡献者名单、署名口径、许可；邮箱与 GitHub 仓库分工、反馈模板四件套、写反馈的小技巧与响应说明。',
    "plain": '谁做了这个项目、怎么联系、反馈问题带什么——都在这页；带齐日志、版本、复现步骤，开发者能直接定位。',
    "toc": [('credits', '主开发与贡献者'), ('rule', '署名口径'), ('license', '许可'), ('contact', '联系与反馈')],
    "html": r"""
<h1>署名、许可与联系反馈</h1>
<p class="lead">这一页分三块：谁做了这个项目（署名与许可）、怎么联系与反馈问题（邮箱 / GitHub / 反馈模板 / 响应说明）。文档署名与应用内「关于」页、GitHub 仓库保持一致。</p>
<h2 id="credits">主开发与贡献者</h2>
<table>
<thead><tr><th>角色</th><th>名字</th><th>说明</th></tr></thead>
<tbody>
<tr><td>开发人员</td><td><a href="https://github.com/151shi23" target="_blank" rel="noopener">151shi123（123）</a></td><td>个人移植开发工具，不属于任何团队与组织；移植（桌面版 Mineways → 安卓）与全部实现均由开发者本人主导。</td></tr>
<tr><td>贡献人员 · 测试</td><td><a href="https://github.com/151shi23/AshenFlameFoundry" target="_blank" rel="noopener">赤犹</a></td><td>测试反馈：找出导出选项失效、3D 预览、0 方块、玻璃漏导、维度错误、选择器三态等多个问题，并给出可复现现象与日志。</td></tr>
<tr><td>贡献人员 · 策划与新功能建议</td><td><a href="https://github.com/ZEROJILING" target="_blank" rel="noopener">ZERO寂零</a></td><td>功能取舍与优先级、方向提案；不少工具入口与改进建议最初来自他的提案。</td></tr>
<tr><td>贡献人员 · 界面与主题</td><td><a href="https://github.com/151shi23/AshenFlameFoundry/pulls" target="_blank" rel="noopener">WINDQI2380570091</a></td><td>浅色主题、Google Sans 字体、设计令牌与连续曲率圆角（PR #1）。</td></tr>
<tr><td>特别感谢</td><td>犟去</td><td>感谢在反馈、测试与建议上的帮助。</td></tr>
<tr><td>特别感谢</td><td>天雨</td><td>感谢在反馈、测试与建议上的帮助。</td></tr>
</tbody>
</table>

<h2 id="rule">署名口径</h2>
<ul>
  <li>开发人员 151shi123（123）个人移植开发工具，不属于任何团队与组织；贡献人员为 WINDQI2380570091、ZERO寂零、赤犹；特别感谢犟去、天雨。</li>
  <li>贡献者按实际贡献列名；合并 PR 后可把自己的名字与说明加进 <code>build.py</code> 的 <code>CONTRIBUTORS</code>。</li>
  <li>应用内「关于 → 社区 → 贡献者」、GitHub 仓库 <code>README.md</code> 与 <code>CONTRIBUTORS.md</code>、本页四处口径逐字一致。</li>
  <li>联系与投稿邮箱：<a href="mailto:1871915299@qq.com">1871915299@qq.com</a>，详见本页「<a href="#contact">联系与反馈</a>」。</li>
</ul>

<h2 id="license">许可</h2>
<ul>
  <li>文档文本与站点代码以 MIT 许可发布，见仓库 <code>LICENSE</code>。</li>
  <li>应用本体及其素材遵循 <a href="https://github.com/151shi23/AshenFlameFoundry" target="_blank" rel="noopener">AshenFlameFoundry</a> 仓库内的许可与第三方声明。</li>
  <li>文档内容依据应用源码与各开源项目（Mineways / Chunker / arnis / Assimp / cubiomes 等）的公开许可整理，仅作使用说明。</li>
</ul>

<h2 id="contact">联系与反馈</h2>
<p class="lead-inner">应用问题、文档纠错、网站推荐、资源投稿、插件合作，都可以通过下面的方式联系。</p>

<h3 id="ct-email">邮箱</h3>
<div class="contact-card">
  <span class="contact-label">开发者邮箱</span>
  <a class="contact-mail" href="mailto:1871915299@qq.com">1871915299@qq.com</a>
  <p>建议在主题里写清类型：应用反馈 / 文档纠错 / 网站收录 / 资源投稿 / 插件机制。</p>
</div>

<h3 id="ct-github">GitHub</h3>
<table>
<thead><tr><th>仓库</th><th>用途</th></tr></thead>
<tbody>
<tr><td><a href="https://github.com/151shi23/AshenFlameFoundry" target="_blank" rel="noopener">151shi23/AshenFlameFoundry</a></td><td>应用本体：功能问题、Bug、功能建议</td></tr>
<tr><td><a href="https://github.com/151shi23/AshenFlameFoundry-Docs" target="_blank" rel="noopener">151shi23/AshenFlameFoundry-Docs</a></td><td>本文档站：错字、过时内容、缺页</td></tr>
<tr><td><a href="https://github.com/151shi23/MinewaysMobile-Resources" target="_blank" rel="noopener">151shi23/MinewaysMobile-Resources</a></td><td>资源广场：资源投稿与数据问题</td></tr>
</tbody>
</table>

<h3 id="ct-template">反馈模板</h3>
<p>发邮件或提 Issue 时，按这四项写最省时间：</p>
<ol class="steps">
  <li><strong>做了什么</strong>在哪个页面、点了哪个按钮、之前选了什么文件。</li>
  <li><strong>看到了什么</strong>页面提示原文、报错文字，或者截图 / 录屏。</li>
  <li><strong>设备信息</strong>手机型号、系统版本、应用版本号（关于页顶部能看到）。</li>
  <li><strong>日志</strong>「关于 → 诊断与日志」复制的全量日志；导出 / 转换失败可以直接分享失败报告。</li>
</ol>

<h3 id="ct-tips">写反馈的小技巧</h3>
<ul>
  <li>先说结论：哪个功能、什么问题，一句话概括。</li>
  <li>能复现的步骤尽量写全，包括选的是哪个文件、点了哪些选项。</li>
  <li>一个反馈只说一件事，方便逐条处理。</li>
  <li>报错提示能复制就复制原文，不要凭印象转述。</li>
</ul>

<h3 id="ct-note">响应说明</h3>
<ul>
  <li>本项目是个人开发维护，回复可能不是即时的；能复现、带日志的反馈会优先处理。</li>
  <li>功能建议不一定会全部实现，但都会看；被采纳的会在更新说明里致谢。</li>
  <li>涉及资源版权、隐私或违规内容的反馈会优先核实。</li>
</ul>
""",
}
