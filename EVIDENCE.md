# 公开材料与核验记录

检索截止：2026-12-26（Asia/Shanghai）。文件列出主要条目在截止日的公开版本、代码/形式化文件、公开复核记录与审阅状态。

## 1. 条目记录

| 条目 | 公开文件与版本 | 形式化 / 代码 | 公开复核记录 | 截止日检索情况 |
|---|---|---|---|---|
| P vs NP 官方状态 | Clay 页面修改日期 2026-12-04；检索日显示 “Unsolved”。[clay-pnp](SOURCES.md#clay-pnp) | [FormalConjectures 的 PvsNP.lean](SOURCES.md#formalconjectures-pnp) 以 `sorry` 结尾 | — | 未见改变官方状态的公告 |
| ETH：OpenAI | 《The Exponential Time Hypothesis is False》，67 页；标题页日期 10-17、修订 10-25；GitHub 10-26 UTC。[oai-eth-paper](SOURCES.md#oai-eth-paper) | 官方 Lean 覆盖较弱的 ρ(n) 界与多项式前缀空间；Comparator `enable_nanoda:false`。[oai-eth-lean](SOURCES.md#oai-eth-lean) | 公开讨论站点、第三方复现/桥接与简化报告。[eth-open-letter](SOURCES.md#eth-open-letter) | 检索范围未见期刊同行评审版本或撤稿/勘误 |
| ETH：Anthropic | 《A 2^{o(n)} Time Algorithm for 3-SAT》，49 页；10-26 日期，GitHub 10-27 UTC。[anthropic-eth](SOURCES.md#anthropic-eth) | Lean 证明主定理并导出 `ETHIsFalse`；Comparator 启用 nanoda | 第三方复跑、陈述桥接与改进记录（见仓库各 issue/复现帖） | 检索范围未见期刊同行评审版本或撤稿/勘误 |
| VP≠VNP：Anthropic | 《VP ≠ VNP over every field》，70 页；PR #51 于 2026-11-23 20:04 UTC 提交，21:43 UTC 合并。[anthropic-vp](SOURCES.md#anthropic-vp) | Lean 5 个最终定理；Comparator 启用 nanoda；依赖标准三公理 | 2026-11-27 第三方复跑报告；issue #57、#63、#64 等公开讨论；Meucci 预印本 [meucci-audit](SOURCES.md#meucci-audit) | 检索范围未见期刊同行评审版本；截至截止日未见维护者对 Meucci 质疑的公开回应 |
| VP≠VNP：OpenAI | 《VP and VNP are different》（2026-11-23 edition，30 页）；11-24 另有三篇后续论文。[oai-vp-first](SOURCES.md#oai-vp-first) | 类分离/层级定理有 Lean；Comparator `enable_nanoda:false`；PR #5/#6 正文写明未运行构建 | 第三方部分重放；部分定量结果位于官方 Lean 覆盖之外 | 检索范围未见期刊同行评审版本 |
| 3SUM / APSP | Alman–Vassilevska Williams，arXiv:2610.06783，2026-10-05。[alman-vvw-2026](SOURCES.md#alman-vvw-2026) | 论文附录含完整算法；未见形式化 | 自 arXiv 公开后有多篇后续算法论文引用该结果 | arXiv 预印本；未见期刊版本 |
| UGC、L=RL=BPL、ω=9/4 | OpenAI 2026-09-23 与 11-24 的研究手稿。[openai-ugc](SOURCES.md#openai-ugc) · [openai-lrl](SOURCES.md#openai-lrl) · [oai-matrix-9-4](SOURCES.md#oai-matrix-9-4) | 仓库含部分 Lean 文件 | 未逐项核验 | 研究手稿；检索范围未见期刊同行评审版本 |
| AI 相关成果（2022–2025） | AlphaTensor、FunSearch、AlphaGeometry、AlphaProof、AlphaEvolve、GPT-5 报告等 [alphatensor2022](SOURCES.md#alphatensor2022) · [funsearch2024](SOURCES.md#funsearch2024) · [alphageometry2024](SOURCES.md#alphageometry2024) · [alphaproof2025](SOURCES.md#alphaproof2025) · [alphaevolve2025](SOURCES.md#alphaevolve2025) · [gpt5-erdos2025](SOURCES.md#gpt5-erdos2025) | 论文/预印本；具体评估器或 Lean 证明等 | 多篇经同行评审；AlphaEvolve 与 GPT-5 报告为预印本 | 各条见来源库 |

## 2. 公开事项记录

- 2026-10-26，Russell Impagliazzo、Ramamohan Paturi 与 Ryan Williams 的公开信写明 “Our involvement should not be taken as certification of the claim.” 并邀请社区审查。[eth-open-letter](SOURCES.md#eth-open-letter)
- Lance Fortnow 在 2026-10-28 的博客中写明未亲自验证证明，并列出 O’Donnell、Kintali 的简化重构。[fortnow-eth-blog](SOURCES.md#fortnow-eth-blog)
- Quanta 于 2026-12-21 报道 ETH 结果；文中说明新算法仍为次指数，不提供多项式时间算法。[quanta-eth](SOURCES.md#quanta-eth)
- Anthropic 的 VP README 写明论文与 Lean 由 AI 模型撰写，且 “no human mathematician has checked the proof”；文件同时写明 “This does not settle P vs NP.” [anthropic-vp](SOURCES.md#anthropic-vp)
- OpenAI Math 仓库 README 写明材料属于 “raw research data”；仓库统计 756 份手稿、381 个结果家族，约 42% 的顶级结果附有形式化。[oai-math-repo](SOURCES.md#oai-math-repo)
- Anthropic ETH README 写明：公开的 Claude Opus 5.5 可在高推理强度下由压缩描述重推较弱的 ETH 界（`O(2^{δn})`）；该条为目标区分的可复现性说明。[anthropic-eth](SOURCES.md#anthropic-eth)

## 3. 本次核验的执行范围

- 已读取并逐项核对 2026 年两篇 ETH 论文、两套 VP≠VNP 主论文及后续论文的公开 PDF/README，核对 GitHub 提交、目录、Comparator 配置和部分 issue/PR。
- 未重新运行 Lean、Comparator 或 nanoda；上述运行结果均来自仓库文档、论文附录或第三方公开日志。
- 2026-12-26 对 83 个来源 URL 做了自动访问检查：48 个返回 2xx/3xx，其余为 403/429/503 或超时；ACM、Nature、SIAM、博客与 GitHub 的自动访问限制是其中一部分。检查记录保存在本地 `research/verification/link-check.json`。
- 历史文献中，部分只核到 DOI 元数据、摘要或综述文献，未重读原文。逐条信息以来源条目与链接为准。
- GitHub 仓库中的文字由 `python3 scripts/build_docs.py` 从 `data/*.json` 生成；`python3 scripts/validate.py` 检查内部链接、引用锚点及归档文件 SHA-256。

## 4. 相关文件

- [SOURCES.md](SOURCES.md)：83 条来源与链接。
- [TIMELINE.md](TIMELINE.md)：时间轴与出处。
- [source-files/README.md](source-files/README.md)：49 份开放许可原文与代码、来源 commit 与许可。
- [source-files/COVERAGE.md](source-files/COVERAGE.md)：来源与本地原文覆盖表。
- [research/README.md](research/README.md)：本地检索缓存及复核说明。
