# 原始文档档案（SOURCE FILES）

> 本目录收录综述引用的原始论文、官方仓库文件、形式化声明与可读全文。
>
> **收录原则：** 只把**明确允许再分发**的文件纳入 Git；版权归原作者，各文件保留原许可。受出版社版权、网站条款、非开放许可或仓库体积限制的材料，保留 URL、版本/commit 与核验笔记，不擅自打包全文。

## 目录与数量

| 路径 | 内容 | 文件数 |
|---|---|---:|
| [originals/openai-math/](originals/openai-math/) | `openai/math` 在 commit `25d68c071b4859f800ddbe07a3d51f37830104d2` 的相关原始文件：ETH、VP≠VNP、UGC、L=RL=BPL、ω=9/4 的论文/README、官方 Lean 范围说明、相关 Lean 声明与 Comparator 配置、仓库 README/history/LICENSE（Apache-2.0） | 25 |
| [originals/anthropic-formal-math/](originals/anthropic-formal-math/) | `anthropics/formal-math` 在 commit `6bb031d7ecd6f25331359cd20e5d4333f389da9b` 的 ETH、VP≠VNP 论文/README、最终陈述、Comparator 配置、NOTICE 等（Apache-2.0） | 13 |
| [originals/arxiv/](originals/arxiv/) | 4 篇开放许可 arXiv 原文：3SUM/APSP（CC BY 4.0）、ETH 常数审计（CC BY-SA 4.0）、AlphaEvolve（CC BY-NC-ND 4.0）、GPT-5 报告（CC BY 4.0） | 4 |
| [originals/open-access/](originals/open-access/) | 4 篇 Nature 相邻成果的开放全文 JATS XML（均为 CC BY 4.0）：AlphaTensor、FunSearch、AlphaGeometry、AlphaProof | 4 |
| [originals/formal-conjectures/](originals/formal-conjectures/) | `google-deepmind/formal-conjectures` 的 LICENSE 与 `PvsNP.lean`（Apache-2.0；截至 2026-12-26，主定理仍为 `by sorry`） | 2 |
| [manifest.csv](manifest.csv) / [manifest.json](manifest.json) | 49 份文件的来源、上游 URL、版本/commit、许可、SHA-256、字节数 | — |
| [checksums.sha256](checksums.sha256) | 可复核的 SHA-256 列表（不含本档案的说明文件） | 48 |
| [COVERAGE.md](COVERAGE.md) | 83 条书目的归档覆盖情况：21 个来源有本地原文；62 个来源仅链接/元数据 | — |
| [originals/LICENSE-NOTE.md](originals/LICENSE-NOTE.md) | 原始文件的许可说明 | 1 |
| [excerpts/KEY-QUOTES.md](excerpts/KEY-QUOTES.md) | 受版权保护/网页来源的短引文与精确定位，便于核对措辞 | — |

## 版本与指纹

- 两个 GitHub 仓库的内容以截止日可确认的 commit 固定：`openai/math@25d68c07…`、`anthropics/formal-math@6bb031d7…`、`google-deepmind/formal-conjectures@685248b9…`。上游仍可继续更新；该档案是可复现的**时间点快照**。
- 每份文件的完整 SHA-256、字节数、上游 URL 和许可见 [manifest.csv](manifest.csv)。校验命令：

  ```bash
  shasum -a 256 -c source-files/checksums.sha256
  ```

- 复现下载：`python3 scripts/archive_sources.py`（已存在则跳过；只抓取这里列出的开放许可文件）。

## 未收录全文的材料

- 报告引用的很多论文（ACM、SIAM、Springer、Elsevier、Nature 等）受出版社版权或站点条款约束；即使能在浏览器阅读，公开再分发仍须另行核对许可。
- 若干早期论文、博客、通讯、官方页面没有明确开放许可。它们仍保留在 [SOURCES.md](../SOURCES.md)；部分短引文与定位见 [excerpts/KEY-QUOTES.md](excerpts/KEY-QUOTES.md)。
- `openai/math` 全仓库约 **1.15 GB**（截至 2026-12-26；756 份手稿、381 个结果家族），其中大部分文件不属于本次综述的引用范围。这里只固定被引用的论文与相关形式化文件，完整仓库的 URL 与 commit 已记录。
- **本地研究缓存（内容不随 Git 分发）：** 工作区的 [`research/raw/`](../research/raw/README.md) 保存了研究过程中下载的额外文档、网页、API JSON 与原始检查材料（约 120 MB；包括受版权保护但不公开再分发的 PDF 副本），供本地阅读与复核。除说明文件外，它被 `.gitignore` 排除；其中许多文件因版权/许可或体积限制不会出现在 GitHub。

## 许可

- `openai-math/`、`anthropic-formal-math/`、`formal-conjectures/`：**Apache License 2.0**。上游 LICENSE 已随目录收录；Anthropic 的 `vp-vnp/NOTICE` 也已保留。
- `arxiv/2610.06783.pdf`、`arxiv/2511.16072.pdf`：**CC BY 4.0**；`arxiv/2611.00517.pdf`：**CC BY-SA 4.0**；`arxiv/2506.13131.pdf`：**CC BY-NC-ND 4.0**（原样收录、非商业研究使用）。
- `open-access/*.xml`：**CC BY 4.0**（Europe PMC JATS 全文）。
- 本资料库原创的报告、时间轴与数据：**CC BY 4.0**（见 [`../LICENSE`](../LICENSE)）；脚本：**MIT**（见 [`../LICENSE-CODE`](../LICENSE-CODE)）。第三方文件不因被收录而改成本资料库的许可。

## 引用与定位

- 每条来源的完整链接与说明：[SOURCES.md](../SOURCES.md)。
- 公开版本、代码文件与复核记录：[EVIDENCE.md](../EVIDENCE.md)。
- 检索范围与本地材料：[research/README.md](../research/README.md)。

_截止日期：2026-12-26（Asia/Shanghai）。_
