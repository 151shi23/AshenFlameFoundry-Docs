# -*- coding: utf-8 -*-
"""文档结构定义（大分类 → 小分类 → 子分类 → 页面）。

导航树、面包屑、上一页 / 下一页、目录索引、llms.txt 全部由这份结构生成。
新增文档时：在 pages.py 写页面，再在下面的分组里加一条即可。

约定：
- 每个分组是 (id, 标题, 一句话说明, [(页面标题, 页面路径), ...])。
- 「插件开发」是预留分类：页面已建好骨架，等插件机制正式开放后再补细节。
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

# 在线工具：小分类分组（大分类「在线工具」下）→ 站点分类 id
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

# 新手上路：小分类分组
START_GROUPS = [
    ("start-guide", "入门", "先认识它，再动手装", [
        ("这是什么", "start/what-is.html"),
        ("5 分钟上手", "start/quickstart.html"),
        ("安装与更新", "start/install.html"),
        ("界面与导航", "start/ui.html"),
    ]),
    ("start-setup", "配置", "权限、Shizuku、文件位置，一次配好", [
        ("权限与 Shizuku", "start/permissions.html"),
        ("Shizuku 从零安装", "start/t-shizuku.html"),
        ("数据与文件位置", "start/storage.html"),
    ]),
    ("start-flows", "跟着做", "三条最常见的使用路线，照着点就行", [
        ("存档转模型", "start/flow-model.html"),
        ("基岩转 Java", "start/flow-convert.html"),
        ("网易存档", "start/flow-netease.html"),
    ]),
    ("start-trouble", "下载与安装", "下载慢、GitHub 打不开、装不上、更新提示", [
        ("下载慢 / 下载失败", "start/t-slow-download.html"),
        ("GitHub 访问不了", "start/t-github-access.html"),
        ("安装失败与解析包错误", "start/t-install-fail.html"),
        ("更新提示与覆盖安装", "start/t-update.html"),
    ]),
    ("start-files", "文件与模型", "找不到文件、清空间、选存档、打开模型", [
        ("找不到导出的文件", "start/t-find-files.html"),
        ("手机空间不足怎么清", "start/t-free-space.html"),
        ("存档目录怎么选", "start/t-find-save.html"),
        ("模型导出后怎么打开", "start/t-import-3d.html"),
    ]),
    ("start-help", "词典与问答", "看不懂的词、最常见的疑问", [
        ("术语表", "start/glossary.html"),
        ("常见问题", "start/faq.html"),
    ]),
]

# 进阶与发布：小分类分组
ADVANCED_GROUPS = [
    ("adv-collect", "资源与收录", "把资源上架到资源广场，或推荐一个好用的网站", [
        ("上架资源（投稿流程）", "advanced/publish-resource.html"),
        ("资源条目与协议字段", "advanced/resource-schema.html"),
        ("推荐收录在线网站", "advanced/submit-site.html"),
    ]),
    ("adv-release", "发版", "从改版本号到构建、签名出包、写更新说明", [
        ("版本发布流程", "advanced/release.html"),
        ("构建环境与编译", "advanced/build-env.html"),
        ("签名与证书管理", "advanced/signing.html"),
    ]),
    ("adv-dev", "二次开发", "本地功能层、任务中心、统一 Kit 与主题令牌", [
        ("新增 / 下架本地功能", "advanced/local-feature.html"),
        ("接入任务中心", "advanced/jobcenter-dev.html"),
        ("统一层 Kit", "advanced/kits.html"),
        ("界面与主题令牌", "advanced/ui-theme.html"),
    ]),
]

# 插件开发（预留分类）：小分类分组
PLUGIN_GROUPS = [
    ("plugin-start", "开始", "插件机制的方向与边界（预留）", [
        ("插件机制概览", "plugin/overview.html"),
        ("插件清单规范（草案）", "plugin/manifest.html"),
    ]),
    ("plugin-ref", "参考", "生命周期、权限与接口草案", [
        ("生命周期与权限", "plugin/lifecycle.html"),
        ("插件 API 参考（草案）", "plugin/api.html"),
    ]),
    ("plugin-publish", "发布", "打包、发布与审核", [
        ("打包与发布", "plugin/publish.html"),
        ("审核规范", "plugin/review.html"),
    ]),
]

# 参与贡献：小分类分组
CONTRIBUTE_GROUPS = [
    ("doc", "文档贡献", [
        ("贡献指南", "contribute/index.html"),
        ("写作规范", "contribute/style.html"),
    ]),
    ("project", "关于项目", [
        ("署名与许可", "contribute/credits.html"),
        ("联系与反馈", "contribute/contact.html"),
    ]),
]

# 大分类简介（首页与分区索引使用）
SECTION_DESC = {
    "start": "第一次用先看这里：这是什么、怎么装、怎么点，以及三条最常见的使用路线。",
    "local": "50 个本机功能，按 6 个小分类、16 个子分类组织，每项一页。",
    "online": "132 个在线站点，分 3 组、11 类，附原始链接。",
    "advanced": "面向维护者与创作者：上架资源、推荐收录网站、发版流程与二次开发接口。",
    "plugin": "预留分类：插件机制尚未开放，这里先放规划、草案与接入约定。",
    "errors": "按现象查原因：9 个分组覆盖常见报错与处理办法。",
    "contribute": "如何修改文档、写作规范、署名口径、联系方式与许可。",
}
