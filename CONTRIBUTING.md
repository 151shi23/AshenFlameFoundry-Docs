# 贡献指南

完整说明见在线版：https://151shi23.github.io/AshenFlameFoundry-Docs/contribute.html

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
