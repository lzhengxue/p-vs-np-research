# P vs NP 公开研究综述（截至 2026-12-26）

本仓库整理截至 2026-12-26 的 P vs NP 公开研究材料，时间范围覆盖 1936–2026 年，内容包括历史论文、会议与期刊文献、作者及机构仓库、官方页面、预印本、访谈和科学媒体报道。资料以原始论文、作者或机构仓库、会议与期刊文献为主。

## 文档

| 文件 | 内容 |
|---|---|
| [REPORT.md](REPORT.md) | 综述正文：问题定义、历史文献、2026 年公开材料、AI 参与、相关项目与记录限制 |
| [KEY-FINDINGS.md](KEY-FINDINGS.md) | 按日期列出的资料条目与文件入口 |
| [EVIDENCE.md](EVIDENCE.md) | 公开版本、形式化文件、复现记录与检索情况 |
| [TIMELINE.md](TIMELINE.md) | 64 条时间轴（1936–2026） |
| [SOURCES.md](SOURCES.md) | 83 条来源的书目、链接、类型与说明 |
| [GLOSSARY.md](GLOSSARY.md) | 术语与定义 |
| [research/README.md](research/README.md) | 检索范围、本地材料与复核记录 |
| [source-files/README.md](source-files/README.md) | 49 份开放许可原始文件与说明 |
| [source-files/COVERAGE.md](source-files/COVERAGE.md) | 83 条来源与本地原文的覆盖对照 |

## 目录结构

```text
.
├── REPORT.md / KEY-FINDINGS.md / EVIDENCE.md
├── TIMELINE.md / SOURCES.md / GLOSSARY.md
├── data/
│   ├── sources.json          # 来源条目
│   ├── timeline.json         # 时间轴数据
│   └── timeline.csv          # CSV 版本
├── source-files/
│   ├── originals/            # 开放许可的论文、README、Lean 文件等
│   ├── excerpts/             # 原文摘录
│   ├── manifest.csv          # 上游 URL、commit、许可、SHA-256
│   └── COVERAGE.md           # 来源覆盖表
├── research/
│   ├── README.md             # 检索记录与本地材料说明
│   └── raw/README.md         # 本地缓存说明（下载文件不入 Git）
└── scripts/                  # 文档生成与检查脚本
```

## 数据与来源

- 来源 **83 条**，时间轴事件 **64 条**（1936–2026），本地原文归档 **49 份**，来自 **21 个来源**。
- `data/sources.json` 与 `data/timeline.json` 为数据文件；[SOURCES.md](SOURCES.md)、[TIMELINE.md](TIMELINE.md) 与 `data/timeline.csv` 由脚本生成。
- `source-files/` 中的 OpenAI Math、Anthropic formal-math、FormalConjectures 文件按 Apache-2.0 收录；arXiv 与 Europe PMC 文件按其各自开放许可收录。逐文件许可、commit 与 SHA-256 见 [manifest.csv](source-files/manifest.csv) 与 [checksums.sha256](source-files/checksums.sha256)。
- 其余来源的全文受出版许可或网站条款约束，以书目、链接和短引文列于 [SOURCES.md](SOURCES.md) 与 [source-files/excerpts/KEY-QUOTES.md](source-files/excerpts/KEY-QUOTES.md)。
- 工作区的 [research/raw/](research/raw/README.md) 保存本地检索缓存；下载文件不纳入版本库。

## 相关公开项目

- [konard/p-vs-np](https://github.com/konard/p-vs-np)：1986–2016 年证明尝试汇编及 Lean/Rocq/Agda 存档。
- [skyvanguard/p-vs-np](https://github.com/skyvanguard/p-vs-np)：西班牙语 notes、research 目录与 Lean 项目。
- [bomberJV/p-vs-np-research](https://github.com/bomberJV/p-vs-np-research)：2026 年 11 月四个 AI 实验室 Lean 证明的第三方重建日志。
- [khanukov/p-np2](https://github.com/khanukov/p-np2)：以 Lean 4 记录研究状态与失败路线。
- [open-goat/pequalnp-proofs](https://github.com/open-goat/pequalnp-proofs)：2026 年 11 月起的公开证明尝试平台。
- 类关系与规范陈述：[Complexity Zoo](https://complexityzoo.net/Complexity_Zoo)、[Timeroot/ZooClasses](https://github.com/Timeroot/ZooClasses)、[lean-dojo/LeanMillenniumPrizeProblems](https://github.com/lean-dojo/LeanMillenniumPrizeProblems)。

## 生成与检查

```bash
python3 scripts/build_docs.py   # 生成 SOURCES.md、TIMELINE.md、data/timeline.csv
python3 scripts/validate.py     # 检查引用、内部链接、归档文件哈希
```

## 引用与许可

引文元数据见 [CITATION.cff](CITATION.cff)。正文、时间轴与数据采用 [CC BY 4.0](LICENSE)，脚本采用 [MIT](LICENSE-CODE)。`source-files/originals/` 中的第三方文件保留各自许可，详见 [source-files/README.md](source-files/README.md)。

_检索截止：2026-12-26（Asia/Shanghai）。_
