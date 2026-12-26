# 研究记录与本地材料

本目录保存这次资料整理中的检索记录、下载材料说明和核验范围。公开综述见 [REPORT.md](../REPORT.md)，来源见 [SOURCES.md](../SOURCES.md)，公开材料版本与复现记录见 [EVIDENCE.md](../EVIDENCE.md)。

## 公开版本包含的内容

- [REPORT.md](../REPORT.md)、[KEY-FINDINGS.md](../KEY-FINDINGS.md)、[EVIDENCE.md](../EVIDENCE.md) 与 [GLOSSARY.md](../GLOSSARY.md)。
- 由 [data/timeline.json](../data/timeline.json) 与 [data/sources.json](../data/sources.json) 生成的 [TIMELINE.md](../TIMELINE.md)、[SOURCES.md](../SOURCES.md) 与 [data/timeline.csv](../data/timeline.csv)。
- [source-files/](../source-files/README.md) 中的开放许可原文、代码、许可与 SHA-256。
- 文档生成与检查脚本：[scripts/build_docs.py](../scripts/build_docs.py)、[scripts/validate.py](../scripts/validate.py)、[scripts/archive_sources.py](../scripts/archive_sources.py)。

## 本地检索缓存

`research/raw/` 保存约 120 MB 的本地检索材料，包括：

- 历史文献 PDF、文本抽取与索引；
- 2026 年 ETH、VP≠VNP 相关论文、README、Lean 文本、GitHub API/提交/目录快照；
- 3SUM/APSP、AI 与既有项目相关的搜索结果、网页快照和笔记；
- 链接检查与访问记录。

该目录中的下载文件不纳入 Git；目录说明见 [research/raw/README.md](raw/README.md)。`research/raw/local-notes/` 保存本地工作过程中形成的笔记草稿，未作为公开报告的一部分发布。

## 检索与核验范围

- 截止日期：2026-12-26（Asia/Shanghai）。
- 主要入口：arXiv、会议与期刊页面、作者/机构 GitHub 仓库、Clay 官方页面、Google/DeepMind 与 OpenAI/Anthropic 公告、专家博客、科学媒体。
- 已核对：2026 年主要论文与 README 的标题、版本、日期、时间界、形式化文件位置、Comparator 配置与公开 issue/PR；来源 URL、书目和 SHA-256 记录在 [SOURCES.md](../SOURCES.md) 与 [source-files/manifest.csv](../source-files/manifest.csv)。
- 未重新执行：Lean、Comparator、nanoda 或仓库 CI。相关结果来自仓库文档、论文附录与第三方公开记录，具体见 [EVIDENCE.md](../EVIDENCE.md)。
- 2026-12-26 对 83 个来源 URL 做了自动访问检查：48 个返回 2xx/3xx，其余为 403/429/503 或超时。记录保存在本地 `research/verification/link-check.json`，不纳入版本库。
- 1980–1990 年代的部分文献只核到 DOI、摘要或综述文献，逐条情况以来源条目和链接为准。

## 复现命令

```bash
python3 scripts/build_docs.py   # 由 data/*.json 重建 SOURCES.md、TIMELINE.md、data/timeline.csv
python3 scripts/validate.py     # 检查引用、内部链接、JSON 结构与归档哈希
python3 scripts/archive_sources.py  # 重建 source-files 原文归档（需要网络）
python3 scripts/check_links.py  # 外部链接检查（部分站点限制自动访问）
```
