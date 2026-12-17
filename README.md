# AshenFlame Foundry 官方文档

AshenFlame Foundry（烬火工具箱）官方使用文档站点。覆盖 50 个本地功能与 132 个在线工具，按源码整理：怎么用、产物在哪、报错怎么解。

- 在线阅读：https://151shi23.github.io/AshenFlameFoundry-Docs/
- 应用仓库：https://github.com/151shi23/AshenFlameFoundry

## 本地生成

```bash
python build.py          # 重新生成全部 HTML / search.json / sitemap.xml / llms.txt
python -m http.server 8000
```

零第三方依赖，需要 Python 3.9+。内容源在 `content.py`，在线工具清单在 `data/web_tools.json`。**不要直接改生成的 HTML**，改内容源后重新跑 `build.py`。

## 结构

| 路径 | 说明 |
|---|---|
| `content.py` | 分类、50 个本地功能条目、全局报错 |
| `data/web_tools.json` | 从应用源码提取的在线站点与分类 |
| `build.py` | 零依赖静态站点生成器 |
| `assets/` | 设计令牌、样式与渐进增强脚本 |
| `tools/*.html` | 每个本地功能的独立文档页 |
| `online/*.html` | 在线工具分类与站点清单 |
| `llms.txt` / `sitemap.xml` / `robots.txt` / `search.json` | AI 抓取与站内搜索索引 |

## 贡献

欢迎提 Issue / PR 修正错误、补充报错处理或为新增功能写页面，规范见 [贡献指南](https://151shi23.github.io/AshenFlameFoundry-Docs/contribute.html) 与 `CONTRIBUTING.md`。

## 署名

- 主开发：151shi23（个人移植开发工具，不属于任何团队与组织）
- 贡献者：AshenFlame·赤犹（测试）、AshenFlame·ZERO寂零（策划与新功能建议）、WINDQI（界面与主题）

## 许可

文档文本与站点代码以 MIT 许可发布；应用本体与素材遵循应用仓库许可及第三方声明。
