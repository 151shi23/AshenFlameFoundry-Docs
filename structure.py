# -*- coding: utf-8 -*-
"""文档结构定义（大分类 → 小分类 → 子分类 → 页面）。

三个大分类：
- 基础：面向使用者——新手上路、实用教程、功能手册、在线工具、报错排查
- 开发：面向作者与维护者——资源与收录、发版、二次开发、插件开发
- 贡献：面向文档贡献者——文档贡献、关于项目

导航树、面包屑、上一页 / 下一页、目录索引、llms.txt 全部由这份结构生成。
新增文档时：在 pages.py 写页面，再在下面的分组里加一条即可。

约定：
- 子分类分组是 (id, 标题, 一句话说明, [(页面标题, 页面路径), ...])。
"""

# 本地功能：小分类（子分类）→ 功能 slug
LOCAL_SUBS = {
    "world": [
        ("import", "存档导入与转换", "把 Java / 基岩 / 网易存档读进来并互相转换",
         ["save-to-model", "bedrock-to-java", "netease-decrypt"]),
        ("map", "地图与生成", "真实世界、离线种子地图与像素地图",
         ["real-world", "seed-map", "pixelmap"]),
        ("engineer", "工程与修复", "P3D 工程包与损坏文件的处理",
         ["p3d-tools", "file-repair"]),
    ],
    "model": [
        ("preview", "预览与陈列", "在手机上直接看模型、摆进实景、管蓝图",
         ["3d-preview", "ar-place", "blueprint"]),
        ("build", "建模与转换", "图片转模型、模型 / 皮肤 / 资源提取",
         ["png-to-model", "bb-to-obj", "skin-studio", "universal-extract", "ysm-decrypt"]),
        ("anim", "动画与渲染", "动作捕捉、动画制作、粒子与离线渲染",
         ["mocap", "ai-animation", "mineimator", "blender-render", "snowstorm", "blockbench"]),
    ],
    "media": [
        ("convert", "格式与材质包", "通用格式转换与基岩 / Java 材质包互转",
         ["format-convert", "bedrock-pack-to-java", "java-pack-to-bedrock"]),
        ("visual", "图像与视频", "GIF、剪辑标识、剪辑、修图与风景增强",
         ["gif-workbench", "brand-scrub", "opencut", "landscape-enhance", "photocraft"]),
        ("audio", "音频播放", "在线音乐播放器与本地无损播放器",
         ["music-player", "local-player"]),
        ("text", "文本与代码", "串词工具箱与颜色 / 格式代码",
         ["phrase-toolbox", "color-code"]),
    ],
    "play": [
        ("official", "官方资源与商店", "资源广场与开源商店",
         ["plaza", "komi-store"]),
        ("showcase", "演示与小游戏", "云间列车、莱茵生命终端与内置小游戏",
         ["cloud-train", "rhine-lab", "mini-game"]),
    ],
    "system": [
        ("files", "文件与存储", "文件保险箱与稀疏文件制作器",
         ["vault", "sparse-file"]),
        ("diag", "诊断与守护", "日志诊断与安全守护",
         ["log-diagnosis", "security-guard"]),
        ("power", "启动器与玩机", "基岩版启动器、AstrBot 与玩机工具",
         ["magicloader", "astrbot", "gjgjx", "prism"]),
    ],
    "about": [
        ("unified", "统一层功能", "任务中心、消息中心、存储中心：只从「关于 → 快捷入口」进入",
         ["job-center", "inbox", "storage-center"]),
    ],
}

# 在线工具：小分类分组（大分类「基础 · 在线工具」下）→ 站点分类 id
WEB_GROUPS = [
    ("make", "创作与素材", "皮肤、模型、材质、像素与音乐",
     ["w_skin", "w_model", "w_tex", "w_art", "w_music"]),
    ("query", "查询与工具箱", "自制工具站、建筑规划、命令数据与服务器",
     ["w_sinc", "w_build", "w_cmd", "w_serv"]),
    ("community", "素材与社区", "免版权素材站与中文社区",
     ["w_stock", "w_comm"]),
]

# 报错排查：小分类分组 → 全局报错分组（按 GLOBAL_ERRORS 下标）
ERROR_GROUPS = [
    ("startup", "启动与权限", "安装、更新闸门、权限申请与 Shizuku", [
        ("install", "安装与启动", 0),
        ("permission", "权限与 Shizuku", 4),
    ]),
    ("save", "存档与导出", "存档识别、OBJ 导出与基岩 ⇄ Java 转换", [
        ("save-load", "存档识别与加载", 1),
        ("export-obj", "导出 OBJ 与模型", 2),
        ("save-convert", "存档转换（基岩 ⇄ Java）", 3),
    ]),
    ("media", "文件与媒体", "存储、网络与音视频渲染", [
        ("storage", "文件与存储", 5),
        ("network", "网络与在线功能", 6),
        ("media", "音频、视频与渲染", 7),
    ]),
    ("feedback", "反馈", "日志与问题回报", [
        ("logs", "日志与问题回报", 8),
    ]),
]

# ── 基础 · 教程：子分类（文档重点，按「入门 → 配置 → 核心教程 → 常见麻烦 → 词典」组织）
START_SUBS = [
    ("start-guide", "入门", "先认识它，再把软件装到手机上", [
        ("这是什么", "start/what-is.html"),
        ("5 分钟上手", "start/quickstart.html"),
        ("安装与更新", "start/install.html"),
        ("界面与导航", "start/ui.html"),
        ("识别当前功能并看教程", "start/probe.html"),
        ("识别结果 · 对应教程", "start/probe-result.html"),
    ]),
    ("start-setup", "配置", "权限、Shizuku、文件位置、存档目录，一次配好", [
        ("权限与 Shizuku", "start/permissions.html"),
        ("Shizuku 从零安装", "start/t-shizuku.html"),
        ("数据与文件位置", "start/storage.html"),
        ("存档目录怎么选", "start/t-find-save.html"),
    ]),
    ("start-core-save", "核心教程 · 存档变模型", "从存档到 3D 模型：每条路线每一步都写清点哪里、看到什么", [
        ("存档转模型（Java 版）", "start/flow-model.html"),
        ("基岩版：转 Java 再导出", "start/flow-convert.html"),
        ("网易版：解密后导出", "start/flow-netease.html"),
        ("导出之后：预览与使用模型", "start/t-import-3d.html"),
    ]),
    ("start-core-model", "核心教程 · 模型与素材", "用自己的材质包导出、把像素画变成模型、拿去做动画", [
        ("材质包互转与自定义材质", "start/t-pack.html"),
        ("图片转模型：像素画变 3D", "start/t-png2model.html"),
        ("Prisma3D 动画：适配与导入", "start/t-prisma.html"),
    ]),
    ("start-core-more", "核心教程 · 资源与渲染", "找资源到用上，以及在手机上跑 Blender 渲染", [
        ("资源广场：找资源到用上", "start/t-plaza.html"),
        ("Blender 渲染入门", "start/t-blender.html"),
    ]),
    ("start-trouble-install", "常见麻烦 · 下载与安装", "下载慢、GitHub 打不开、装不上、更新提示", [
        ("下载慢 / 下载失败", "start/t-slow-download.html"),
        ("GitHub 访问不了", "start/t-github-access.html"),
        ("安装失败与解析包错误", "start/t-install-fail.html"),
        ("更新提示与覆盖安装", "start/t-update.html"),
    ]),
    ("start-trouble-file", "常见麻烦 · 文件与空间", "找不到文件、手机空间不足", [
        ("找不到导出的文件", "start/t-find-files.html"),
        ("手机空间不足怎么清", "start/t-free-space.html"),
    ]),
    ("start-help", "词典与问答", "看不懂的词、最常见的疑问", [
        ("术语表", "start/glossary.html"),
        ("常见问题", "start/faq.html"),
    ]),
]

# ── 开发 · 资源与收录：子分类
COLLECT_SUBS = [
    ("collect-plaza", "资源广场", "把地图、模型、材质、附加包、皮肤上架到资源广场", [
        ("上架资源（投稿流程）", "advanced/publish-resource.html"),
        ("资源条目与协议字段", "advanced/resource-schema.html"),
    ]),
    ("collect-site", "在线网站", "把你觉得好用的网站推荐给工具箱收录", [
        ("推荐收录在线网站", "advanced/submit-site.html"),
    ]),
]

# ── 开发 · 发版：子分类
RELEASE_SUBS = [
    ("release-flow", "发布", "改版本号、写更新说明、发布 Release", [
        ("版本发布流程", "advanced/release.html"),
    ]),
    ("release-build", "构建与签名", "编译环境、增量构建与证书管理", [
        ("构建环境与编译", "advanced/build-env.html"),
        ("签名与证书管理", "advanced/signing.html"),
    ]),
]

# ── 开发 · 二次开发：子分类
DEV_SUBS = [
    ("dev-feature", "本地功能", "一条声明接入 / 下架本地功能", [
        ("新增 / 下架本地功能", "advanced/local-feature.html"),
    ]),
    ("dev-kit", "任务与 Kit", "后台任务调度与统一提示 / 分享 / 存储层", [
        ("接入任务中心", "advanced/jobcenter-dev.html"),
        ("统一层 Kit", "advanced/kits.html"),
    ]),
    ("dev-ui", "界面", "主题令牌与界面约定", [
        ("界面与主题令牌", "advanced/ui-theme.html"),
    ]),
]

# ── 开发 · 插件开发：子分类
PLUGIN_SUBS = [
    ("plugin-start", "开始", "插件是什么、5 分钟跑通、示例逐行讲、扩展点地图与全量参考", [
        ("插件机制概览", "plugin/overview.html"),
        ("扩展点地图与插件宪法", "plugin/extend-map.html"),
        ("全量参考：参数 · API · 事件", "plugin/reference.html"),
        ("扩展能力总览（对标 Blockbench）", "plugin/extend.html"),
        ("5 分钟做一个插件", "plugin/quickstart.html"),
        ("实战：蓝色大肥鱼全解", "plugin/bluefish.html"),
        ("通用协议联动（网页 ↔ App）", "plugin/links.html"),
        ("示例插件逐行讲", "plugin/sample.html"),
    ]),
    ("plugin-pkg", "清单与包", "manifest 每个字段、目录结构与文件引用规则", [
        ("插件清单规范", "plugin/manifest.html"),
        ("目录结构与文件引用", "plugin/package.html"),
    ]),
    ("plugin-web", "网页插件与能力", "JS 能力桥全量接口、实战脚本、主题包、内容包、页面注入", [
        ("插件 API 参考", "plugin/api.html"),
        ("宿主 JS 运行时（AFF）", "plugin/host-script.html"),
        ("能力实战手册", "plugin/cookbook.html"),
        ("主题包规范（全局生效）", "plugin/theme.html"),
        ("内容包与插件数据", "plugin/content.html"),
        ("页面注入指南", "plugin/inject.html"),
    ]),
    ("plugin-native", "原生插件", "dex / so、原生界面改写、入口契约、后台任务、定时与事件钩子", [
        ("原生界面改写与页签", "plugin/native-ui.html"),
        ("原生插件开发指南", "plugin/native.html"),
        ("后台任务、定时与事件钩子", "plugin/background.html"),
    ]),
    ("plugin-life", "生命周期", "安装、启停、权限、崩溃、卸载", [
        ("生命周期与权限", "plugin/lifecycle.html"),
    ]),
    ("plugin-ship", "发布与排错", "打包发布、审核红线、报错排查、常见问题", [
        ("打包与发布", "plugin/publish.html"),
        ("安全与审核规范", "plugin/review.html"),
        ("报错与排查", "plugin/troubleshoot.html"),
        ("插件开发 FAQ", "plugin/faq.html"),
    ]),
]

# ── 贡献：子分类
CONTRIBUTE_SUBS = [
    ("doc", "文档贡献", "怎么改文档、写作规范", [
        ("贡献指南", "contribute/guide.html"),
        ("写作规范", "contribute/style.html"),
    ]),
    ("project", "关于项目", "署名口径、联系方式与许可", [
        ("署名与许可", "contribute/credits.html"),
        ("联系与反馈", "contribute/contact.html"),
    ]),
]

# 大分类简介（首页与分区索引使用）
SECTION_DESC = {
    "base": "面向使用者：详细分类的教程（重点）、故障排查与解决、50 个功能手册、132 个在线站点。",
    "dev": "面向作者与维护者：上架资源、推荐收录网站、发版构建、二次开发与插件开发。",
    "contribute": "面向文档贡献者：贡献指南、写作规范、署名口径、联系方式与许可。",
}
