# P vs NP 公开研究综述（截至 2026-12-26）

**检索截止：** 2026-12-26（Asia/Shanghai）  
**配套文件：** [TIMELINE.md](TIMELINE.md) · [SOURCES.md](SOURCES.md) · [EVIDENCE.md](EVIDENCE.md) · [GLOSSARY.md](GLOSSARY.md) · [KEY-FINDINGS.md](KEY-FINDINGS.md)

本文整理截至上述日期的 P vs NP 公开研究文献，包括历史论文、会议与期刊文献、作者及机构仓库、官方页面、预印本与公开评论。引用编号对应 [SOURCES.md](SOURCES.md)；事件日期与出处对应 [TIMELINE.md](TIMELINE.md)；公开材料及其核验记录见 [EVIDENCE.md](EVIDENCE.md)。

## 1. 范围与体例

- 时间范围：1936 年至 2026 年 12 月 26 日；主体为 1956 年以后的计算复杂性文献，重点收录 2026 年公开的 ETH/SETH、3SUM/APSP、`VP≠VNP` 及相关材料。
- 来源范围：期刊与会议论文、作者或机构预印本/技术报告、GitHub 仓库与 Lean 工程、官方问题页与规则页、专家博客、访谈和科学媒体报道。原始链接与访问日期见 [SOURCES.md](SOURCES.md)。
- 日期说明：2026 年的部分材料以预印本、研究仓库或机构公告形式发布。公开日期按论文标题页、仓库提交时间或公告日期记录；不同来源的时区差异在时间轴条目中注明。
- 编写方式：历史结果与定义以原始论文或教科书文献为准；2026 年条目同时记录公开文件、提交或版本，以及公开可查的复跑、审阅记录。文中使用“论文声称”“公告称”等表述时，所指为该材料自身的陈述。
- 核验范围：编写期间未重新运行 Lean、Comparator 或 nanoda 构建；相关执行结果取自官方 README、Comparator 配置及公开复现/重放记录。详细记录见 [EVIDENCE.md](EVIDENCE.md)。

## 2. 问题定义

- **P**：存在常数 k，可在 `O(n^k)` 时间内解决的一类判定问题，n 为输入编码长度。
- **NP**：存在多项式时间验证器的判定问题类：对答案为“是”的实例，存在长度多项式的证据，并可在多项式时间内验证。
- **P vs NP**：P 与 NP 是否相等。等价地，3-SAT（或任一 NP 完全问题）是否有多项式时间算法。
- **NP 完全性**：Cook（1971）用多项式归约把 NP 语言归约到 SAT 的变体；Karp（1972）用多项式多对一归约列出 21 个 NP 完全问题；Levin（1973）独立提出通用搜索问题。相关定义与证明见 [Cook 1971](SOURCES.md#cook1971)、[Karp 1972](SOURCES.md#karp1972)、[Levin 1973](SOURCES.md#levin1973)。
- 若 P=NP，则所有 NP 完全问题都有多项式时间判定算法；SAT 的搜索版本也可通过自归约逐位确定满足赋值。若 P≠NP，则 NP 至少包含一个不在 P 中的问题。
- **官方状态页**：Clay Mathematics Institute 的 P vs NP 页面在 2026-12-04 修改，检索日 2026-12-26 显示 “Unsolved”。[clay-pnp](SOURCES.md#clay-pnp) 其 2018 年规则要求合格刊物发表、发表后满两年及全球数学界普遍接受。[clay-rules](SOURCES.md#clay-rules)

## 3. 历史文献

### 3.1 可计算性与多项式时间（1936–1973）

- 1936 年，Turing 用图灵机定义可计算性，并给出停机问题的不可判定性。[turing1936](SOURCES.md#turing1936)
- 1956 年 3 月 20 日，Gödel 在致 von Neumann 的信中询问判定公式是否存在长度 n 的证明所需的最优机器步数，提到线性或二次界的可能性。[godel1956](SOURCES.md#godel1956)
- 1965 年，Cobham、Edmonds 与 Hartmanis–Stearns 的文献分别讨论多项式时间与可行计算、多项式时间算法、时间/空间复杂度类与层级定理。[cobham1965](SOURCES.md#cobham1965) · [edmonds1965](SOURCES.md#edmonds1965) · [hartmanis1965](SOURCES.md#hartmanis1965)
- 1970 年，Savitch 证明 NSPACE(s) ⊆ DSPACE(s²)，因此 PSPACE = NPSPACE。[savitch1970](SOURCES.md#savitch1970)
- 1971–1973 年，Cook、Karp 与 Levin 的工作确立了 NP 完全性、多项式归约与主要组合问题之间的联系。[cook1971](SOURCES.md#cook1971) · [karp1972](SOURCES.md#karp1972) · [levin1973](SOURCES.md#levin1973)

### 3.2 结构、相对化与电路下界（1975–1999）

- 1975 年，Ladner 证明：若 P≠NP，则存在 NP 中既不在 P、也非 NP 完全的问题；Baker–Gill–Solovay 证明存在 oracle A 使 `P^A=NP^A`，也存在 oracle B 使 `P^B≠NP^B`。[ladner1975](SOURCES.md#ladner1975) · [bgs1975](SOURCES.md#bgs1975)
- 1976 年，Stockmeyer 给出多项式层级 PH 的定义。[stockmeyer1976](SOURCES.md#stockmeyer1976)
- 1978 年，Rivest–Shamir–Adleman 发表 RSA 公钥密码方案。[rsa1978](SOURCES.md#rsa1978)
- 1979 年，Valiant 定义了代数复杂度类 VP/VNP，并证明 permanent 的 #P 完全性及其在特征 ≠2 域上的 VNP 完全性。[valiant1979-algebra](SOURCES.md#valiant1979-algebra) · [valiant1979-permanent](SOURCES.md#valiant1979-permanent)
- 1980 年，Karp–Lipton 证明若 NP⊆P/poly，则 PH 坍缩到 Σ₂^P。[karp-lipton1980](SOURCES.md#karp-lipton1980)
- 1981–1987 年，Ajtai、Furst–Saxe–Sipser 与 Håstad 给出 AC⁰ 中 PARITY 的电路下界；Razborov 与 Alon–Boppana 给出单调电路计算 CLIQUE 的指数下界；Tardos 给出单调与非单调复杂度之间的指数间隙。[ac0-1984](SOURCES.md#ac0-1984) · [hastad1986](SOURCES.md#hastad1986) · [alon-boppana1987](SOURCES.md#alon-boppana1987) · [tardos1988](SOURCES.md#tardos1988)
- 1991 年，Toda 证明 PH⊆P^#P；1992 年，Shamir 给出 IP=PSPACE 的证明。[toda1991](SOURCES.md#toda1991) · [ip-pspace1992](SOURCES.md#ip-pspace1992)
- 1994 年，Shor 给出量子多项式时间的整数分解与离散对数算法（BQP）。1995 年，Impagliazzo 以平均情形复杂度和密码学原语为轴整理出“五世界”的条件性图景。[shor1994](SOURCES.md#shor1994) · [impagliazzo1995](SOURCES.md#impagliazzo1995)
- 1997 年，Razborov–Rudich 发表自然证明（natural proofs）结果；1998 年，Arora–Safra 与 Arora–Lund–Motwani–Sudan–Szegedy 的 PCP 定理期刊版发表。[razborov-rudich1997](SOURCES.md#razborov-rudich1997) · [arora-safra1998](SOURCES.md#arora-safra1998) · [almss1998](SOURCES.md#almss1998)

### 3.3 千禧年问题及后续（2000–2023）

- 2000 年 5 月 24 日，Clay Mathematics Institute 公布七个千禧年奖问题，P vs NP 为其中之一。[clay-pnp](SOURCES.md#clay-pnp) · [cook-clay](SOURCES.md#cook-clay)
- 2001 年，Impagliazzo–Paturi 与 Impagliazzo–Paturi–Zane 形式化 ETH 及相关的指数复杂度问题；2001 年，Mulmuley–Sohoni 提出几何复杂性理论（GCT）纲领；2002 年，Khot 提出 Unique Games Conjecture。[ip2001](SOURCES.md#ip2001) · [ipz2001](SOURCES.md#ipz2001) · [gct2001](SOURCES.md#gct2001) · [khot2002](SOURCES.md#khot2002)
- 2007 年，Dinur 给出 PCP 定理的间隙放大证明；2009 年，Aaronson–Wigderson 发表代数化（algebrization）结果。[dinur2007](SOURCES.md#dinur2007) · [algebrization2009](SOURCES.md#algebrization2009)
- 2010 年 8 月，Vinay Deolalikar 向同行发送 103 页的 P≠NP 手稿；数日内出现针对其论证的公开批评；该手稿未在同行评审期刊发表。[aaronson2010-eight](SOURCES.md#aaronson2010-eight) · [mitnews2010](SOURCES.md#mitnews2010)
- 2011/2014 年，Ryan Williams 发表 NEXP⊄ACC⁰；2016 年，Find–Golovnev–Hirsch–Kulikov 将一般布尔电路的显式下界推进到约 3.012n。[williams2014](SOURCES.md#williams2014) · [fghk2016](SOURCES.md#fghk2016)
- 2017 年 8 月 11 日，Norbert Blum 发布 P≠NP 预印本；10 月 11 日，作者发布说明，指出 Theorem 6 中的错误。[blum2017](SOURCES.md#blum2017) · [blum-correction2017](SOURCES.md#blum-correction2017)
- 2023 年 9 月 11 日，Dong 等发表关于 GPT-4 与 P vs NP 的预印本；作者把生成的 97 轮对话描述为 proof schema/启发式方案。[gpt4-2023](SOURCES.md#gpt4-2023)

## 4. 2026 年公开材料

### 4.1 3SUM 与 APSP

2026 年 10 月 5 日，Josh Alman 与 Virginia Vassilevska Williams 在 arXiv 提交论文，给出确定性算法：3SUM 在 `O(n^{1.9992})` 时间、APSP 在 `O(n^{2.9995})` 时间。摘要列出由此推翻的假设：3SUM、APSP、Exact Triangle、Zero-Weight k-Clique，以及三条 hinted Online Matrix–Vector 猜想。论文明确写道，算法最初由 Anthropic 的 Claude 发现；作者随后理解、简化、扩展并撰写论文。[alman-vvw-2026](SOURCES.md#alman-vvw-2026)

3SUM 与 APSP 均属于 P。该论文的结果位于细粒度复杂度的假设层面。[alman-vvw-2026](SOURCES.md#alman-vvw-2026)

### 4.2 ETH/SETH

#### 论文与时间

- **OpenAI，《The Exponential Time Hypothesis is False》**：67 页；标题页日期 2026-10-17，修订 2026-10-25；GitHub 公开提交为 2026-10-26 UTC。作者署名 OpenAI。[oai-eth-paper](SOURCES.md#oai-eth-paper)
- **Anthropic/Claude，《A 2^{o(n)} Time Algorithm for 3-SAT》**：49 页；论文日期 2026-10-26；GitHub 提交 2026-10-27 UTC（美西 10-26）。[anthropic-eth](SOURCES.md#anthropic-eth)
- OpenAI 公告称模型在 10 月 16 日生成自然语言反证，10 月 17 日完成 Lean 形式化；Anthropic 论文称核心算法由内部研究 Claude 模型发现。[oai-announcement](SOURCES.md#oai-announcement) · [anthropic-eth](SOURCES.md#anthropic-eth)

#### 时间界

- OpenAI 的 Theorem 1.1：对每个固定 `k≥2`，确定性精确计数 `#k-CNF`，时间 `(n+m)^{O_k(1)}·2^{O_k(n log log n/√log n)}` 比特操作，空间 `(n+m)^{O_k(1)}` 比特；固定密度 `m≤Dn` 时为 `2^{O_{k,D}(n/√log n)}`。[oai-eth-paper](SOURCES.md#oai-eth-paper)
- Anthropic 的 Theorem 1：确定性计数 `#k-SAT`，时间 `2^{O(min{k²n log log n/√log n, km/√log m})}`，O 中的常数与 k 无关。[anthropic-eth](SOURCES.md#anthropic-eth)
- 两文均称由此否证 ETH；OpenAI 论文还列出 SETH、Gap-ETH、NSETH 与 #ETH 等假设名称。[oai-eth-paper](SOURCES.md#oai-eth-paper)

#### 形式化、复现与公开记录

- OpenAI 的 `lean/docs/378.md` 说明：官方 Lean 覆盖较弱的 ρ(n) 时间界与多项式前缀空间，论文 Theorem 1.1 中最强的两张量收缩界未包含在官方 Lean 开发内；Comparator 配置为 `enable_nanoda:false`。[oai-eth-lean](SOURCES.md#oai-eth-lean)
- Anthropic 的 Lean 工程直接证明主定理并导出 `ETHIsFalse`；`comparator.json` 启用 `nanoda`。公开复现记录包括 Totó Busnello、Carlos Toledo、Nathaniel Jose、Chuhang Ding 等人的报告；不同报告涵盖的范围各有说明。[anthropic-eth](SOURCES.md#anthropic-eth) · [research/README.md](research/README.md)
- 2026-10-26，Russell Impagliazzo、Ramamohan Paturi、Ryan Williams 发布公开信，说明其参与是审查与讨论，并写明 “Our involvement should not be taken as certification of the claim.” 随后设立公开讨论站点与论文库。[eth-open-letter](SOURCES.md#eth-open-letter)
- Lance Fortnow 在 10 月 28 日的博客中列出 O’Donnell、Kintali 的简化重构，并讨论 OpenAI 算法与一般 NP 问题的关系。[fortnow-eth-blog](SOURCES.md#fortnow-eth-blog)
- Quanta Magazine 在 12 月 21 日报道该结果；文章指出新算法仍为次指数，未达到多项式时间。[quanta-eth](SOURCES.md#quanta-eth)
- 两篇论文的期刊版本、仓库修订与公开复现记录列于 [EVIDENCE.md](EVIDENCE.md)。

#### 时间界的量级

Anthropic 论文第 2 页写明：对 `m=5n` 的 3-CNF，其界在 `n>10^{10,000}` 前不优于穷举 `2^n`；仅含 n 的界需 `n>10^{108}`；方法要优于现有算法约需 `n>10^7`；并写明结果“purely asymptotic”。[anthropic-eth](SOURCES.md#anthropic-eth)

Dias–Lima 在 arXiv:2611.00517 中不评估证明正确性，只对常数作核算：将一般界中的隐藏常数记为 C 时，其在 `C=2/3/10` 下约需 `n≈10^{32}/10^{126}/10^{3517}` 才超过穷举；从张量收缩证明中抽取常数后，固定密度界在 `log₂(n+m)>10^9` 前高于 `2^n`。[diaslima](SOURCES.md#diaslima)

#### 与 P vs NP 的关系

OpenAI 论文第 2 页写明：`2^{o(n)}` 的界无法通过一般多项式归约传递，需要 `2^{n^{o(1)}}` 才可推出一般 NP 问题的次指数算法；该结果未给出这种算法。Anthropic 论文第 1 页写明其结果不直接涉及 P vs NP，也不给出实用的 NP 完全问题算法。[oai-eth-paper](SOURCES.md#oai-eth-paper) · [anthropic-eth](SOURCES.md#anthropic-eth)

### 4.3 VP≠VNP

#### 论文与定理

- **Anthropic/Claude，《VP ≠ VNP over every field》**：70 页；2026-11-23 20:04 UTC 提交，PR #51 于 21:43 UTC 合并（北京时间 11-24）；arXiv 之外的 Hexagon 编号 `hexagon:2611.00954v1`。论文与 Lean 4 工程位于 `anthropics/formal-math/vp-vnp/`。[anthropic-vp](SOURCES.md#anthropic-vp)
- **OpenAI，《VP and VNP are different》**：2026-11-23 edition，30 页；GitHub 首次提交 2026-11-24 01:14 UTC。11 月 24 日另发布《Paths, trees and grids separate Valiant’s hierarchy》（21 页）与《Circuit lower bounds for Hamiltonian cycle and the permanent》（80 页），覆盖并加强 11 月 23 日的结果。[oai-vp-first](SOURCES.md#oai-vp-first) · [oai-vp-paths](SOURCES.md#oai-vp-paths) · [oai-vp-circuits](SOURCES.md#oai-vp-circuits)
- Anthropic 的定理：对每个域，Hamiltonian cycle 多项式需要超过 `n^{c(log n)^{1/3}}` 个算术电路门；对特征 ≠2 的域，permanent 也满足同一下界。论文还给出近似/边界版本与闭包分离。特征 2 时 permanent = determinant。[anthropic-vp](SOURCES.md#anthropic-vp)
- OpenAI 首篇给出每个域的边界算术电路下界 `exp(Ω((log n)^{5/4}))`，转移至 HC 与特征 ≠2 的 permanent。11 月 24 日论文给出完整层级 `VF⊊VBP⊊VP⊊VNP`；companion paper 对 HC（所有域）与 permanent（特征 ≠2）给出更强的定量下界。[oai-vp-first](SOURCES.md#oai-vp-first) · [oai-vp-paths](SOURCES.md#oai-vp-paths) · [oai-vp-circuits](SOURCES.md#oai-vp-circuits)
- Anthropic 论文 §1 与 §2.5 写明：`VP≠VNP` 不解决 P vs NP；并引用已知单向关系：适当域上 `VP=VNP` 推出 `P/poly=NP/poly`，以及带 GRH 等条件的结果。[anthropic-vp](SOURCES.md#anthropic-vp)

#### 形式化与公开复核

- Anthropic 的 `vp-vnp/README.md` 写明：论文与 Lean 由 AI 模型撰写，发布时没有人类数学家核对证明；README 同时写明 “This does not settle P vs NP.” `Statement.lean`、`Solution.lean` 与 `comparator.json` 设置了五个最终定理及三公理白名单，并启用 nanoda。[anthropic-vp](SOURCES.md#anthropic-vp)
- 第三方 crackergus/VPvsVNP 在 2026-11-27 复跑 Anthropic 的官方 Lean build，记录 9,032 个 Lake jobs、最终定理的 `#print axioms` 与 Comparator/Lean/nanoda 重放结果；复跑者注明其工作是同一形式化的独立执行，未构成独立形式化或人工语义评审。[pr51-independent-vp](SOURCES.md#pr51-independent-vp)
- 相关工程使用 [Lean 4](SOURCES.md#lean4)、[Mathlib](SOURCES.md#mathlib) 与 [Comparator](SOURCES.md#comparator)；Anthropic 项目位于 [anthropics/formal-math](SOURCES.md#anthropic-formal-math)，OpenAI 项目位于 [openai/math](SOURCES.md#oai-math-repo)。
- OpenAI 的 Comparator 配置 `enable_nanoda:false`；PR #5、#6 的正文写明未运行 Lean 或 LaTeX 构建。第三方 grandchallenge/MATH-PROGRAMME 在 12 月 9 日报告对 `strict_inclusions` 的修改版拆分重放结果，并自标 `NO_CERTIFICATION`。[oai-pr5](SOURCES.md#oai-pr5) · [oai-vp-first](SOURCES.md#oai-vp-first)
- 公开 issue #57（2026-11-26）指出论文 Lemma K.3 与 Proposition I.1 的部分表述可更精确；截至 12 月 26 日该 issue 为 open，未见维护者回复。issue #63、#64 等分别提供了陈述桥接与 flat 情形的公开 Lean 扩展；这些内容未进入同行评审。[issue57-vp](SOURCES.md#issue57-vp)
- Shiva Meucci 的 Hexagon 预印本 `hexagon:2612.03980v1`（2026-12-18/19）以 Lean 形式化记录质疑 Anthropic 的 `Fm.ofTree` 解码器与论文 §I.1 的机器存在差异。截至 2026-12-26，检索范围内未见 Anthropic 维护者公开回应或独立的第三方复现。[meucci-audit](SOURCES.md#meucci-audit)
- 两篇 VP≠VNP 论文的期刊版本、仓库提交与第三方复核记录列于 [EVIDENCE.md](EVIDENCE.md)。

### 4.4 同期发布的其他材料

- OpenAI 在 2026-09-23 的仓库中发布《The Unique Games Theorem》与《Exact Derandomization of Logarithmic Space: L=RL=BPL》等手稿。[openai-ugc](SOURCES.md#openai-ugc) · [openai-lrl](SOURCES.md#openai-lrl)
- OpenAI 在 2026-11-24 发布《The matrix multiplication exponent is nine fourths》等手稿。[oai-matrix-9-4](SOURCES.md#oai-matrix-9-4)
- OpenAI Math 仓库 README 记载 756 份手稿、381 个结果家族，约 42% 的顶级结果附有形式化；并写明多数结果由未公开的内部模型在约 4,000 个问题上生成，每条结果平均使用约 3 小时 ChatGPT Pro thinking compute。该数字为仓库自述。[oai-math-repo](SOURCES.md#oai-math-repo)
- 其他公开评论与访谈包括 Quanta 的 VP≠VNP 报道、Plus Magazine 的科普解释与 IBM Think 对 Fortnow、Williams、Arunachalam、Arora、Aaronson 的采访。[quanta-vp](SOURCES.md#quanta-vp) · [plusmaths-vp](SOURCES.md#plusmaths-vp) · [ibm-2026](SOURCES.md#ibm-2026)

## 5. AI 参与与作者归属

### 5.1 仓库与论文中的署名和说明

- OpenAI 的 `math` 仓库 README 写明：手稿与证明工件由未具名的内部 OpenAI 模型产出；材料被视为 “raw research data”，其中部分未形式化结果可能存在问题。[oai-math-repo](SOURCES.md#oai-math-repo)
- Anthropic 的 ETH README 写明结果为内部研究 Claude 模型发现，论文与 Lean 由 AI 模型撰写；Anthropic 的 VP README 给出相同说明，并写明发布时没有人类数学家核对证明。[anthropic-eth](SOURCES.md#anthropic-eth) · [anthropic-vp](SOURCES.md#anthropic-vp)
- OpenAI 的公告列出由 Russell Impagliazzo、Ramamohan Paturi、Ryan Williams 领导的外部工作组；公告写明该组的角色为解释与审查，且不寻求学术功劳。[oai-announcement](SOURCES.md#oai-announcement)
- 原始论文与 README 未公开发现所用模型的版本名称；Anthropic ETH README 另写明公开的 Claude Opus 5.5 可在高推理强度下重推较弱的 ETH 界，并注明该说明属于可复现性信息。[anthropic-eth](SOURCES.md#anthropic-eth)

### 5.2 2022–2025 年的相关工作

- AlphaTensor（2022，Nature）：用强化学习发现矩阵乘法张量分解；摘要报告 GF(2) 上 4×4 的 47 次标量乘法方案。[alphatensor2022](SOURCES.md#alphatensor2022)
- FunSearch（2023-12 在线，Nature 2024）：LLM 生成程序并结合自动评估，得到 F₃⁸ 上的 512 元 cap set 与装箱启发式。[funsearch2024](SOURCES.md#funsearch2024)
- AlphaGeometry（2024，Nature）：在 IMO 几何题基准上解出 25/30，并由符号引擎输出可检查证明。[alphageometry2024](SOURCES.md#alphageometry2024)
- AlphaProof 与 AlphaGeometry 2（IMO 2024）：AlphaProof 获 28/42 分（银牌）；比赛题目由人翻译为 Lean。方法论文于 2025 年发表于 Nature。[alphaproof2025](SOURCES.md#alphaproof2025)
- AlphaEvolve（2025，arXiv:2506.13131）：代码进化框架；报告 4×4 复矩阵乘法的 48 次标量乘法方案，以及亲吻数等构造。[alphaevolve2025](SOURCES.md#alphaevolve2025)
- GPT-5 科学加速报告（2025，arXiv:2511.16072）：包含用 GPT-5 检索 Erdős 问题已有解答的记录，以及少量经作者核验的新结果。[gpt5-erdos2025](SOURCES.md#gpt5-erdos2025)

## 6. 相关公开项目

- [konard/p-vs-np](https://github.com/konard/p-vs-np)：1986–2016 年的 116 条证明尝试汇编与 Lean/Rocq/Agda 存档；条目多标为 historical sketch。main 分支最近提交 2026-09-29。
- [skyvanguard/p-vs-np](https://github.com/skyvanguard/p-vs-np)：西班牙语 notes、research 目录、Lean 项目与截至 2026 年 12 月的状态记录。
- [bomberJV/p-vs-np-research](https://github.com/bomberJV/p-vs-np-research)：2026 年 11 月对四个 AI 实验室 Lean 证明的第三方重建日志，记录构建范围与失败条目。
- [khanukov/p-np2](https://github.com/khanukov/p-np2)：以 Lean 4 记录研究状态与失败路线。
- [open-goat/pequalnp-proofs](https://github.com/open-goat/pequalnp-proofs)：2026 年 11 月起的公开证明尝试平台；其网站与 README 标注 P vs NP 仍未解决。
- [lean-dojo/LeanMillenniumPrizeProblems](https://github.com/lean-dojo/LeanMillenniumPrizeProblems)：千禧年问题的 Lean 陈述与测试。
- 类关系参考：[Complexity Zoo](https://complexityzoo.net/Complexity_Zoo)、[Timeroot/ZooClasses](https://github.com/Timeroot/ZooClasses)。

访问日期、仓库快照与说明见 [research/README.md](research/README.md) 与 [source-files/README.md](source-files/README.md)。

## 7. 文档、数据与核验记录

- [KEY-FINDINGS.md](KEY-FINDINGS.md)：资料条目速览。
- [TIMELINE.md](TIMELINE.md)：64 条时间轴；机器可读文件为 [data/timeline.json](data/timeline.json) 与 [data/timeline.csv](data/timeline.csv)。
- [SOURCES.md](SOURCES.md)：83 条来源；机器可读文件为 [data/sources.json](data/sources.json)。
- [EVIDENCE.md](EVIDENCE.md)：公开材料、版本与核验记录。
- [GLOSSARY.md](GLOSSARY.md)：术语与定义。
- [source-files/README.md](source-files/README.md)：49 份开放许可原始文件、21 个来源、许可与 SHA-256。
- [source-files/COVERAGE.md](source-files/COVERAGE.md)：83 条来源与本地原文覆盖情况。
- [scripts/build_docs.py](scripts/build_docs.py)、[scripts/validate.py](scripts/validate.py)、[scripts/archive_sources.py](scripts/archive_sources.py)：文档生成、检查与归档脚本。

## 8. 记录限制

- 截止日后公开的材料未纳入。
- 部分历史论文只核到 DOI 元数据、摘要或综述文献；逐条访问情况见来源条目与 [SOURCES.md](SOURCES.md)。
- 2026 年的公开材料处于预印本与研究制品阶段；部分页面在此后可能有修订。
- 编写期间未重新运行 Lean、Comparator、nanoda 或仓库 CI；相关结果从公开仓库配置、README 与复现报告摘录。
- GitHub、出版社与部分网站对自动访问有限制；2026-12-26 的链接检查未覆盖所有页面的正文。访问记录保存在本地 `research/verification/`，不纳入版本库。

## 9. 参考

全部来源按主题列于 [SOURCES.md](SOURCES.md)，时间顺序列于 [TIMELINE.md](TIMELINE.md)。主要来源包括：

- Clay Mathematics Institute, *P vs NP*（页面状态、规则、官方问题说明）。
- Cook (1971), Karp (1972), Levin (1973); Baker–Gill–Solovay (1975); Valiant (1979); Razborov–Rudich (1997); Arora–Safra (1998) 等原始论文。
- OpenAI (2026), *The Exponential Time Hypothesis is False*；Anthropic/Claude (2026), *A 2^{o(n)} Time Algorithm for 3-SAT*。
- Anthropic/Claude (2026), *VP ≠ VNP over every field*；OpenAI (2026), *VP and VNP are different* 及 11 月 24 日后续手稿。
- Alman–Vassilevska Williams (2026), *Truly Subquadratic 3SUM and Truly Subcubic APSP via Triangles in Sparse Lopsided Graphs*。
- 各论文对应的 GitHub 提交、Lean 声明、Comparator 配置与公开复现记录（见 [EVIDENCE.md](EVIDENCE.md)）。
