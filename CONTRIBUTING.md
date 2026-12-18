# 贡献指南

完整说明见在线版：https://151shi23.github.io/AshenFlameFoundry-Docs/contribute/index.html

联系方式：1871915299@qq.com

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
