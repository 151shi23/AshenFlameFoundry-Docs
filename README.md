# AshenFlame Foundry 文档

AshenFlame Foundry（烬火工具箱）官方文档站点。覆盖 50 个本地功能与 132 个在线工具，按源码整理：新手上路、怎么用、产物在哪、怎么上架资源、报错怎么解。

- 在线阅读：https://151shi23.github.io/AshenFlameFoundry-Docs/
- 应用仓库：https://github.com/151shi23/AshenFlameFoundry
- 联系与投稿：1871915299@qq.com

## 文档结构

| 大分类 | 内容 |
|---|---|
| 新手上路 | 这是什么、5 分钟上手、安装与更新、界面与导航、权限与 Shizuku、Shizuku 从零安装、文件位置、三条上手流程、实用教程（下载慢、GitHub 访问不了、安装失败、更新提示、找不到文件、清空间、存档目录、模型打开）、术语表、常见问题 |
| 功能手册 | 50 个功能，6 个小分类、16 个子分类 |
| 在线工具 | 132 个站点，3 组 11 类 |
| 进阶与发布 | 上架资源（投稿流程）、资源条目与协议字段、推荐收录在线网站、版本发布流程、构建环境与编译、签名与证书管理、本地功能层、任务中心接入、统一层 Kit、界面与主题令牌 |
| 插件开发（预留） | 插件机制概览、清单规范草案、生命周期与权限、API 草案、打包发布、审核规范 |
| 报错排查 | 9 个分组，按现象查原因 |
| 参与贡献 | 贡献指南、写作规范、署名与许可、联系与反馈 |

目录层级（大分类 → 小分类 → 子分类 → 页面）定义在 `structure.py`。

## 本地生成

```bash
python build.py          # 重新生成全部 HTML / search.json / sitemap.xml / llms.txt
python -m http.server 8000
```

零第三方依赖，需要 Python 3.9+。**不要直接改生成的 HTML**，改 `content.py` / `pages.py` / `structure.py` 后重新生成。

## 贡献

欢迎提 Issue / PR 修正错误、补充报错处理或为新增功能写页面，规范见 [https://151shi23.github.io/AshenFlameFoundry-Docs/contribute/index.html](https://151shi23.github.io/AshenFlameFoundry-Docs/contribute/index.html) 与 `CONTRIBUTING.md`。也可以直接发邮件到 1871915299@qq.com。

## 署名

- 主开发：151shi23（个人移植开发工具，不属于任何团队与组织）
- 贡献者：AshenFlame·赤犹（测试）、AshenFlame·ZERO寂零（策划与新功能建议）、WINDQI（界面与主题）

## 许可

文档文本与站点代码以 MIT 许可发布；应用本体与素材遵循应用仓库许可及第三方声明。
