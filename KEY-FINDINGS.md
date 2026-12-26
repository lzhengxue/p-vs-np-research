# 资料条目速览

检索截止：2026-12-26（Asia/Shanghai）

本页列出资料库中若干条目与文件入口。完整叙述见 [REPORT.md](REPORT.md)，事件日期与出处见 [TIMELINE.md](TIMELINE.md)，来源列表见 [SOURCES.md](SOURCES.md)。

## 2026 年公开记录

- **3SUM / APSP（2026-10-05）。** Alman 与 Vassilevska Williams 在 arXiv:2610.06783 给出确定性 3SUM `O(n^{1.9992})` 与 APSP `O(n^{2.9995})` 算法；摘要列出 3SUM、APSP、Exact Triangle、Zero-Weight k-Clique 与若干 Online Matrix–Vector 猜想的否证。论文写明算法最初由 Anthropic 的 Claude 发现。[论文](SOURCES.md#alman-vvw-2026)
- **ETH / SETH（2026-10-26/27）。** OpenAI 的《The Exponential Time Hypothesis is False》（67 页）与 Anthropic/Claude 的《A 2^{o(n)} Time Algorithm for 3-SAT》（49 页）分别给出确定性精确计数算法和 Lean 证明。OpenAI 的界为 `(n+m)^{O_k(1)}·2^{O_k(n log log n/√log n)}`（固定密度时 `2^{O_{k,D}(n/√log n)}`）；Anthropic 的界为 `2^{O(min{k²n log log n/√log n, km/√log m})}`。[OpenAI 论文](SOURCES.md#oai-eth-paper) · [Anthropic 论文](SOURCES.md#anthropic-eth)
- **VP≠VNP（2026-11-23/24）。** Anthropic/Claude 的《VP ≠ VNP over every field》（70 页）与 OpenAI 的《VP and VNP are different》（30 页）及 11 月 24 日后续论文给出算术电路下界。Hamiltonian cycle 多项式覆盖所有域；permanent 下界覆盖特征 ≠2 的域，特征 2 时 permanent 等于 determinant。[Anthropic](SOURCES.md#anthropic-vp) · [OpenAI 首篇](SOURCES.md#oai-vp-first)
- **同期材料。** OpenAI 于 9 月 23 日发布 UGC 与 `L=RL=BPL` 手稿，11 月 24 日发布矩阵乘法指数 `ω=9/4` 等手稿。[UGC](SOURCES.md#openai-ugc) · [L=RL=BPL](SOURCES.md#openai-lrl) · [ω=9/4](SOURCES.md#oai-matrix-9-4)

## 2022–2025 年相关公开成果

- AlphaTensor（Nature 2022）报告 GF(2) 上 4×4 矩阵乘法的 47 次标量乘法方案。[AlphaTensor](SOURCES.md#alphatensor2022)
- FunSearch（Nature 2024；在线 2023-12-14）报告 F₃⁸ 的 512 元 cap set 与装箱启发式。[FunSearch](SOURCES.md#funsearch2024)
- AlphaGeometry（Nature 2024）在 IMO 几何题基准上解出 25/30。[AlphaGeometry](SOURCES.md#alphageometry2024)
- AlphaProof 与 AlphaGeometry 2 在 IMO 2024 获 28/42 分（银牌）。[AlphaProof](SOURCES.md#alphaproof2025)
- AlphaEvolve（2025）报告 4×4 复矩阵乘法的 48 次标量乘法方案等构造。[AlphaEvolve](SOURCES.md#alphaevolve2025)
- GPT-5 科学加速报告（arXiv:2511.16072，2025）记录 Erdős 问题的文献检索与少量经作者核验的新结果。[GPT-5](SOURCES.md#gpt5-erdos2025)

## 文件入口

- [REPORT.md](REPORT.md)：综述正文
- [TIMELINE.md](TIMELINE.md)：64 条时间轴（1936–2026）
- [SOURCES.md](SOURCES.md)：83 条来源
- [EVIDENCE.md](EVIDENCE.md)：公开版本、代码与复核记录
- [GLOSSARY.md](GLOSSARY.md)：术语表
- [source-files/README.md](source-files/README.md)：49 份原文/代码档案
- [data/timeline.json](data/timeline.json)、[data/sources.json](data/sources.json)：机器可读数据
