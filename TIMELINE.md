# P vs NP 研究时间轴（TIMELINE）

> 截止：**2026-12-26（Asia/Shanghai）**。机器可读版本：[timeline.json](data/timeline.json) 与 [timeline.csv](data/timeline.csv)。
> 
> 日期、条目与来源按公开论文、会议、仓库提交或公告记录；同一日期的时区差异见条目文字。

公开版本与复核记录见 [EVIDENCE.md](EVIDENCE.md)；出处见 [SOURCES.md](SOURCES.md)。

## 统计

- 事件：**64** 条
- 年代分组：**5** 组
- 来源：**83** 条

---

## 前史与奠基（1936–1973）

<a id="t001"></a>
### T001 · 1936 · 图灵：可计算数与停机问题

图灵机模型与可计算性、不可判定性为后来用“机器步数”测量问题难度提供了基础。它本身属于可计算性理论，与 P vs NP 不同。

来源：[turing1936](SOURCES.md#turing1936)

<a id="t002"></a>
### T002 · 1956-03-20 · 哥德尔致冯·诺依曼的信：复杂度的早期先声

哥德尔问：判定一个公式是否有长度 n 的证明，需要多少步？他提到线性或二次界，并把有限组合搜索与穷举联系起来。此信属于前现代先声，与现代 P vs NP 的正式陈述有层次差别。

来源：[godel1956](SOURCES.md#godel1956)

<a id="t003"></a>
### T003 · 1965 · Cobham：用多项式时间刻画“可行计算”

Cobham 把多项式时间作为可行计算的形式标准；P 类概念的早期来源之一。

来源：[cobham1965](SOURCES.md#cobham1965)

<a id="t004"></a>
### T004 · 1965 · Edmonds：好算法与路径、树、花

Edmonds 清晰讨论“为何要避免穷举”，给出最大匹配的多项式时间算法；与 Cobham 同时期把多项式时间确立为“好算法”的标准。

来源：[edmonds1965](SOURCES.md#edmonds1965)

<a id="t005"></a>
### T005 · 1965 · Hartmanis–Stearns：复杂度类与时间层级

建立时间/空间复杂度类与时间层级定理，使“不同问题具有不同固有复杂度”成为形式理论。

来源：[hartmanis1965](SOURCES.md#hartmanis1965)

<a id="t006"></a>
### T006 · 1970 · Savitch 定理：PSPACE = NPSPACE

NSPACE(s) ⊆ DSPACE(s²)，因此 PSPACE = NPSPACE。该结果表明部分非确定性可确定性地模拟到多项式平方空间。

来源：[savitch1970](SOURCES.md#savitch1970)

<a id="t007"></a>
### T007 · 1971 · Cook：定理证明的复杂度与 NP 完全性

Cook 用多项式归约把 NP 与 SAT 的变体联系起来；原文 Theorem 1 以 DNF 重言式表述，现代教材通常用 SAT。论文没有给出 P≠NP 的下界，但把问题变成了标准数学问题。

来源：[cook1971](SOURCES.md#cook1971)

<a id="t008"></a>
### T008 · 1972 · Karp：21 个 NP 完全问题

Karp 用多项式多对一归约证明 21 个组合问题是 NP 完全，使 NP 完全性成为算法、优化与运筹学的通用语言。

来源：[karp1972](SOURCES.md#karp1972)

<a id="t009"></a>
### T009 · 1973 · Levin 独立提出通用搜索问题

Levin 在苏联独立给出通用 NP 搜索问题及最优搜索思想。Clay 官方说明把 Cook 与 Levin 的工作并列为独立提出。

来源：[levin1973](SOURCES.md#levin1973)

## 结构、下界与壁垒（1975–1999）

<a id="t010"></a>
### T010 · 1975 · Ladner 定理：若 P≠NP，则存在 NP 中间问题

若 P≠NP，则在 P 与 NP 完全之间还有 NP 问题。它说明 P vs NP 的结构比二分更复杂；该定理为条件性结果。

来源：[ladner1975](SOURCES.md#ladner1975)

<a id="t011"></a>
### T011 · 1975 · Baker–Gill–Solovay：相对化障碍

存在 oracle A 使 P^A=NP^A，也存在 oracle B 使 P^B≠NP^B。该结果表明相对化证明技术不能单独判定 P vs NP。

来源：[bgs1975](SOURCES.md#bgs1975)

<a id="t012"></a>
### T012 · 1976 · Stockmeyer：多项式层级 PH

定义多项式层级 PH，用于描述 P vs NP 之外更细的复杂度结构。

来源：[stockmeyer1976](SOURCES.md#stockmeyer1976)

<a id="t013"></a>
### T013 · 1978 · RSA 公钥密码

RSA 把公钥密码建立在数论困难假设上。它与 P vs NP 处于不同层次；后来 Shor 算法在量子模型下破坏了 RSA 的假设，仍未解决 P vs NP。

来源：[rsa1978](SOURCES.md#rsa1978)

<a id="t014"></a>
### T014 · 1979 · Valiant：代数复杂度类 VP 与 VNP

Valiant 建立以算术电路计算多项式为基础的代数复杂度理论；VP≠VNP 成为 P vs NP 的代数类比，两者属于不同计算模型。

来源：[valiant1979-algebra](SOURCES.md#valiant1979-algebra)

<a id="t015"></a>
### T015 · 1979 · Valiant：permanent 的 #P 完全性与代数困难性

permanent 的 #P 完全性及 VNP 完全性（特征 ≠2 的域）确立了 permanent 与 polynomial-size determinant 的表征困难；特征 2 时 permanent=determinant。

来源：[valiant1979-permanent](SOURCES.md#valiant1979-permanent)

<a id="t016"></a>
### T016 · 1980 · Karp–Lipton：非一致性与 PH 坍缩

若 NP⊆P/poly，则 PH 坍缩到 Σ₂^P。它把布尔电路下界与均匀复杂度结构联系起来。

来源：[karp-lipton1980](SOURCES.md#karp-lipton1980)

<a id="t017"></a>
### T017 · 1984 · AC⁰ 下界：PARITY 不在常数深度小电路内

Furst–Saxe–Sipser（与 Ajtai 1983 独立）证明 PARITY∉AC⁰；Håstad 1986 用切换引理给出近乎最优界。它只限制常数深度电路，不限制一般电路。

来源：[ac0-1984](SOURCES.md#ac0-1984) · [hastad1986](SOURCES.md#hastad1986)

<a id="t018"></a>
### T018 · 1986 · Håstad 切换引理

切换引理给出 AC⁰ 奇偶性下界；该引理用于若干电路下界证明。

来源：[hastad1986](SOURCES.md#hastad1986)

<a id="t019"></a>
### T019 · 1987 · 单调电路下界：CLIQUE 需要指数规模

Razborov 1985 与 Alon–Boppana 1987 证明单调电路计算 CLIQUE 需要指数规模。由于单调模型限制极强，这一路下界无法直接给一般电路的 P vs NP 证明。

来源：[alon-boppana1987](SOURCES.md#alon-boppana1987)

<a id="t020"></a>
### T020 · 1988 · Tardos：单调与非单调复杂度的指数间隙

Tardos 构造 P 中的函数，其单调复杂度相对非单调复杂度指数级更大。该结果给出单调与非单调电路复杂度之间的间隙。

来源：[tardos1988](SOURCES.md#tardos1988)

<a id="t021"></a>
### T021 · 1991 · Toda 定理：PH ⊆ P^#P

整个多项式层级都可归约到计数问题 #P；计数在结构上很强，但 #P 与 P 的关系不同于 P vs NP。

来源：[toda1991](SOURCES.md#toda1991)

<a id="t022"></a>
### T022 · 1992 · IP = PSPACE

交互证明可刻画 PSPACE（Lund–Fortnow–Karloff–Nisan 的算术化路线；Shamir 1992 的简化证明）。这是非相对化证明技术的胜利，但没有判定 P vs NP。

来源：[ip-pspace1992](SOURCES.md#ip-pspace1992)

<a id="t023"></a>
### T023 · 1994 · Shor：量子多项式时间分解与离散对数

Shor 算法在量子计算模型下多项式时间分解整数、求离散对数（BQP）。它威胁 RSA/离散对数等具体密码假设，但不表明 NP⊆BQP，也未证明 P=NP。

来源：[shor1994](SOURCES.md#shor1994)

<a id="t024"></a>
### T024 · 1995 · Impagliazzo：平均情形复杂度的“五世界”

Algorithmica、Heuristica、Pessiland、Minicrypt、Cryptomania 是以平均情形复杂度和密码学原语为轴的条件性地图，尚未成为已证明的定理。

来源：[impagliazzo1995](SOURCES.md#impagliazzo1995)

<a id="t025"></a>
### T025 · 1997 · Razborov–Rudich：自然证明障碍

如果足够强的单向函数/伪随机函数存在，那么自然证明类技术无法给出 P/poly 超多项式下界；该结果界定了这类证明技术的适用条件。

来源：[razborov-rudich1997](SOURCES.md#razborov-rudich1997)

<a id="t026"></a>
### T026 · 1998 · PCP 定理：NP = PCP[O(log n), O(1)]

Arora–Safra 与 Arora–Lund–Motwani–Sudan–Szegedy 证明 PCP 定理：每个 NP 证明都能以常数查询、对数随机位概率性检查。它催生大量近似硬度结果，与 P vs NP 不同。

来源：[arora-safra1998](SOURCES.md#arora-safra1998) · [almss1998](SOURCES.md#almss1998)

## 千禧年问题与现代下界（2000–2023）

<a id="t027"></a>
### T027 · 2000-05-24 · Clay 千禧年问题；P vs NP 成为百万美元悬赏问题

Clay Mathematics Institute 将 P vs NP 列为七个千禧年问题之一。2018 年修订的奖金规则要求合格刊物发表、两年等待期和全球数学界普遍接受。

来源：[clay-pnp](SOURCES.md#clay-pnp) · [clay-rules](SOURCES.md#clay-rules) · [cook-clay](SOURCES.md#cook-clay)

<a id="t029"></a>
### T029 · 2001 · Mulmuley–Sohoni：GCT 研究纲领

几何复杂性理论（GCT）试图用代数几何与表示论分离 permanent 与 determinant，进而研究 P vs NP。它是长期路线，尚处于研究纲领阶段。

来源：[gct2001](SOURCES.md#gct2001)

<a id="t028"></a>
### T028 · 2001 · ETH：指数时间假设被形式化

Impagliazzo–Paturi（以及随后的 Zane 等）把 3-SAT 至少需要 2^{Ω(n)} 时间的直觉形式化。ETH ⇒ P≠NP；2026 年 10 月，两套 AI 生成的算法/Lean 声称否证 ETH（见 T048–T054）。

来源：[ip2001](SOURCES.md#ip2001) · [ipz2001](SOURCES.md#ipz2001)

<a id="t030"></a>
### T030 · 2002 · Khot：Unique Games Conjecture

唯一游戏猜想（UGC）是近似硬度与约束满足问题的强假设。据 2026 年复杂性年度回顾，OpenAI 随后声称证明 UGC；该证明未作独立核验。

来源：[khot2002](SOURCES.md#khot2002)

<a id="t031"></a>
### T031 · 2007 · Dinur：间隙放大的 PCP 证明

Dinur 给出更组合、可迭代的 PCP 定理证明（STOC 2006；JACM 2007），使 PCP 技术更易传播与拓展。

来源：[dinur2007](SOURCES.md#dinur2007)

<a id="t032"></a>
### T032 · 2008/2009 · Aaronson–Wigderson：代数化作为新壁垒

“代数化”把相对化障碍推广到允许低次代数扩张 oracle 的证明技术。

来源：[algebrization2009](SOURCES.md#algebrization2009)

<a id="t033"></a>
### T033 · 2010-08-06 · Deolalikar 发布 103 页 P≠NP 手稿；随后出现公开批评

Vinay Deolalikar 向同行发送 103 页草稿；随后公开讨论指出其论证对 2-SAT、XOR-SAT 等也成立，以及有限模型论部分的问题。该手稿未在同行评审期刊发表。

来源：[aaronson2010-eight](SOURCES.md#aaronson2010-eight) · [mitnews2010](SOURCES.md#mitnews2010)

<a id="t034"></a>
### T034 · 2011/2014 · Ryan Williams：NEXP ⊄ ACC⁰

通过“非平凡 SAT 算法推出电路下界”的算法方法，Williams 证明 NEXP 不在 ACC⁰ 中（CCC 2011；JACM 2014）。该结果给出 NEXP 与 ACC⁰ 的分离。

来源：[williams2014](SOURCES.md#williams2014)

<a id="t035"></a>
### T035 · 2016 · 一般布尔电路的显式线性下界：约 3.012n

Find–Golovnev–Hirsch–Kulikov 把一般布尔电路的显式下界从约 3n 改进到约 3.012n−o(n)。这只是线性下界，凸显一般电路下界为什么难以推到超多项式。

来源：[fghk2016](SOURCES.md#fghk2016)

<a id="t036"></a>
### T036 · 2017-08-11 · Norbert Blum 发布 P≠NP 预印本；作者发布更正

Blum 的预印本受到公开讨论；约两个月后，作者发布技术说明，称 Theorem 6 由于 Tardos 函数相关错误不成立，并修改了论文标题/版本。

来源：[blum2017](SOURCES.md#blum2017) · [blum-correction2017](SOURCES.md#blum-correction2017)

<a id="t037"></a>
### T037 · 2023-09-11 · GPT-4 P vs NP pilot：proof schema

作者让 GPT-4 生成 97 轮“证明对话”，并将该工作定位为 proof schema/研究议程。

来源：[gpt4-2023](SOURCES.md#gpt4-2023)

## AI 相关成果与公开讨论（2022–2025）

<a id="t038"></a>
### T038 · 2022-10-05 · AlphaTensor：用强化学习发现矩阵乘法方案

AlphaTensor 发现固定尺寸的矩阵乘法张量分解，例如 GF(2) 上 4×4 用 47 次标量乘法（Strassen 49 次）。这是具体算法构造，与 P vs NP 证明处于不同层次。

来源：[alphatensor2022](SOURCES.md#alphatensor2022)

<a id="t039"></a>
### T039 · 2023-12-14（在线） · FunSearch：LLM 程序搜索找到新的组合构造

FunSearch 在 F₃⁸ 上找到 512 元 cap set，并改进在线装箱启发式；论文发表于 Nature 625（2024）。它展示自动发现可验证构造，但未解决 cap-set 或 P vs NP 猜想。

来源：[funsearch2024](SOURCES.md#funsearch2024)

<a id="t040"></a>
### T040 · 2024-01-17 · AlphaGeometry：奥林匹克几何的符号证明

AlphaGeometry 在 IMO 几何题基准上解出 25/30，并由符号演绎引擎产生可检查证明。这是竞赛几何 benchmark，与开放问题 P vs NP 无关。

来源：[alphageometry2024](SOURCES.md#alphageometry2024)

<a id="t041"></a>
### T041 · 2024-07-25 · AlphaProof 与 AlphaGeometry 2：IMO 2024 银牌

DeepMind 的 AlphaProof 系统在 IMO 2024 获 28/42 分（银牌）；题目先由人翻译为 Lean，系统给出形式化证明。它说明形式化证明搜索的能力提升，但不涉及原创的 P vs NP 猜想。

来源：[alphaproof2025](SOURCES.md#alphaproof2025)

<a id="t042"></a>
### T042 · 2025-05-14 · AlphaEvolve：代码进化与 4×4 复矩阵 48 次乘法

AlphaEvolve 由 LLM 生成/进化程序，在 4×4 复矩阵乘法找到 48 次标量乘法的方案，并给出亲吻数等构造；这些属于固定尺寸构造，未给出下界。

来源：[alphaevolve2025](SOURCES.md#alphaevolve2025)

<a id="t043"></a>
### T043 · 2025-10 · GPT-5 与 Erdős 问题：文献检索报告

GPT-5 相关报告称找到 10 个 Erdős 问题中多数已有解答；文中另有 4 项作者核验的新结果。Bloom 等人在公开讨论中对相关宣传提出批评。

来源：[gpt5-erdos2025](SOURCES.md#gpt5-erdos2025)

## 2026 年 9–12 月：公开材料

<a id="t044"></a>
### T044 · 2026-09-23 · OpenAI 同批手稿：UGC 证明与 L=RL=BPL

OpenAI 的 openai/math 同日公布《The Unique Games Theorem》和《Exact Derandomization of Logarithmic Space: L=RL=BPL》等手稿；这些材料未纳入本库的独立核验。

来源：[openai-ugc](SOURCES.md#openai-ugc) · [openai-lrl](SOURCES.md#openai-lrl) · [fortnow-yearreview](SOURCES.md#fortnow-yearreview)

<a id="t045"></a>
### T045 · 2026-10-05 · 3SUM 与 APSP：确定性次二次/次三次算法

Alman 与 Vassilevska Williams 给出 3SUM 的 O(n^1.9992) 算法和 APSP 的 O(n^2.9995) 算法；摘要列出 3SUM、APSP、Exact Triangle 等假设被推翻。论文称算法最初由 Anthropic 的 Claude 发现，作者负责理解、简化、扩展与撰写。

来源：[alman-vvw-2026](SOURCES.md#alman-vvw-2026)

<a id="t046"></a>
### T046 · 2026-10-16 · OpenAI 称内部模型得到 ETH 反证

OpenAI 公告称其模型在 10 月 16 日找到 ETH 的自然语言反证。模型名称/版本未公开；这是机构时间线，独立公众无法回放内部发现过程。

来源：[oai-announcement](SOURCES.md#oai-announcement)

<a id="t047"></a>
### T047 · 2026-10-17 · OpenAI 称 ETH 结果在 Lean 中形式化

OpenAI 称在发现次日形式化。lean/docs/378.md 说明：官方 Lean 覆盖较弱的 ρ(n) 时间界与多项式空间；论文 Theorem 1.1 的两张量收缩界不在该开发内。

来源：[oai-announcement](SOURCES.md#oai-announcement) · [oai-eth-lean](SOURCES.md#oai-eth-lean)

<a id="t048"></a>
### T048 · 2026-10-26 · OpenAI 公布 67 页《The Exponential Time Hypothesis is False》

对每个固定 k≥2，给出确定性精确计数 #k-CNF 的算法，时间 (n+m)^{O_k(1)}·2^{O_k(n log log n/√log n)}，固定密度时 2^{O_{k,D}(n/√log n)}。它声称否证 ETH、SETH、Gap-ETH、NSETH 等；算法仍为次指数，仍超多项式。

来源：[oai-eth-paper](SOURCES.md#oai-eth-paper) · [oai-announcement](SOURCES.md#oai-announcement)

<a id="t049"></a>
### T049 · 2026-10-26 · Impagliazzo–Paturi–Williams 发起公开审查并说明参与范围

Impagliazzo、Paturi 与 Williams 发起公开讨论与论文库；公开信写明 “Our involvement should not be taken as certification of the claim.”

来源：[eth-open-letter](SOURCES.md#eth-open-letter)

<a id="t050"></a>
### T050 · 2026-10-27 UTC（美西 10-26） · Anthropic 单独公布 Claude 的 49 页 ETH 论文

《A 2^{o(n)} Time Algorithm for 3-SAT》给出确定性计数 #k-SAT 的 2^{O(min{k² n log log n/√log n, k m/√log m})} 算法，附 Lean 4 开发（直接证明主定理并导出 ETHIsFalse）。论文自述纯渐近：m=5n 时要 n>10^{10,000} 才优于穷举。

来源：[anthropic-eth](SOURCES.md#anthropic-eth)

<a id="t051"></a>
### T051 · 2026-10-28 · Fortnow 评 2026 年 ETH 结果

Fortnow 在 10-28 的博客中写明未亲自验证证明，并提到 O’Donnell、Kintali 的简化重构；文中说明 2^{o(n)} 算法与一般 NP 问题的关系。

来源：[fortnow-eth-blog](SOURCES.md#fortnow-eth-blog)

<a id="t052"></a>
### T052 · 2026-10-31 · ETH 算法界的常数估计

Dias–Lima 不评估证明正确性，只对常数作核算：一般界在 C=2/3/10 时约需 n≈10^32、10^126、10^3517 才优于 2^n；固定密度张量收缩界在 log₂(n+m)>10^9 前高于穷举。论文本身称结果为纯渐近。

来源：[diaslima](SOURCES.md#diaslima)

<a id="t053"></a>
### T053 · 2026-11-17 · Viola 在 CACM 发表评论

Emanuele Viola 在 CACM 博客中讨论 2026 秋季结果与其 P=NP 看法；该文属个人评论。

来源：[cacm-viola](SOURCES.md#cacm-viola)

<a id="t054"></a>
### T054 · 2026-11-23 UTC（北京时间 11-24） · Anthropic 发布 Claude 的《VP ≠ VNP over every field》及 Lean 证明

对 Hamiltonian cycle 多项式在所有域、permanent 在特征 ≠2 的域给出下界（超过 m^{c(log m)^{1/3}} 门），并声称 VP⊊VNP 及近似/边界版本；70 页，附 324 个 Lean 文件。README 明说论文与 Lean 由 AI 撰写、无人类数学家检查，且不解决 P vs NP。

来源：[anthropic-vp](SOURCES.md#anthropic-vp) · [fortnow-vp-blog](SOURCES.md#fortnow-vp-blog) · [aaronson-vp-blog](SOURCES.md#aaronson-vp-blog)

<a id="t055"></a>
### T055 · 2026-11-24 UTC · OpenAI 发布《VP and VNP are different》及三篇后续论文

首篇给出显式 VNP 族的 exp(Ω((log n)^{5/4})) 边界电路下界；11-24 的《Paths, trees and grids...》给出每个域上的 VF⊊VBP⊊VP⊊VNP，companion 将 HC/permanent（特征≠2）的定量界加强到 exp(c(log N)^2/(log log N)^2)。仓库称结果于 11-06 得到。

来源：[oai-vp-first](SOURCES.md#oai-vp-first) · [oai-vp-paths](SOURCES.md#oai-vp-paths) · [oai-vp-circuits](SOURCES.md#oai-vp-circuits)

<a id="t056"></a>
### T056 · 2026-11-24 · OpenAI 同日发布矩阵乘法指数、张量几何等手稿

OpenAI 还发布《The matrix multiplication exponent is nine fourths》等；Fortnow 在年度回顾中将其列入 2026 年结果。它们不属于 P vs NP 的解答，仅作背景记录。

来源：[oai-matrix-9-4](SOURCES.md#oai-matrix-9-4) · [fortnow-yearreview](SOURCES.md#fortnow-yearreview)

<a id="t057"></a>
### T057 · 2026-11-26 · VP≠VNP 形式化的公开技术讨论

GitHub issue #57 提出论文 Lemma K.3 与 Proposition I.1 的部分表述可更精确；截至检索日 issue 为 open。另有 #63/#64 的陈述桥接与 flat 情形拓展。

来源：[issue57-vp](SOURCES.md#issue57-vp)

<a id="t058"></a>
### T058 · 2026-11-28 · 第三方独立复跑 Anthropic 的 VP≠VNP Lean 项目

crackergus 在 11-27 复跑官方 Lean 4.33.1 build，报告五条最终定理只依赖 propext/Classical.choice/Quot.sound，Comparator、Lean 内核、nanoda 与原生 ARM64 nanoda 均接受。复跑者明确限定为同一形式化的独立执行，未构成独立形式化或完整的人类语义评审。

来源：[pr51-independent-vp](SOURCES.md#pr51-independent-vp)

<a id="t059"></a>
### T059 · 2026-12-03 · Quanta 与 IBM 对 2026 年结果的报道

Quanta 报道两套 VP≠VNP 证明，并写明其与 P vs NP 的关系仍未知；IBM 采访 Fortnow、Williams、Arora、Aaronson 等，讨论两项结果及 P vs NP 的解决时间。

来源：[quanta-vp](SOURCES.md#quanta-vp) · [ibm-2026](SOURCES.md#ibm-2026)

<a id="t060"></a>
### T060 · 2026-12-15 · ACM SIGACT News：ETH is Dead, Long Live SH

文章以 ETH 被否证为前提，讨论更弱的 SH/Weak ETH 假设与许多 ETH-based 下界的调整。

来源：[sigact-sh](SOURCES.md#sigact-sh)

<a id="t061"></a>
### T061 · 2026-12-16 · Fortnow 发表 2026 年度综述

回顾 2026 年的 VP≠VNP、ETH、UGC、L=RL=BPL、ω=9/4 等结果，并讨论 P vs NP 的开放状态与解决时间。

来源：[fortnow-yearreview](SOURCES.md#fortnow-yearreview)

<a id="t062"></a>
### T062 · 2026-12-18/19 · Meucci 预印本讨论 Lean 解码器与论文机器的对应关系

Shiva Meucci 的 Hexagon 预印本质疑 Anthropic 的 Fm.ofTree 解码器与论文 §I.1 的机器存在差异，并讨论 OpenAI 的 N^{9/4} 形式化；截至截止日未见维护者公开回应。

来源：[meucci-audit](SOURCES.md#meucci-audit)

<a id="t063"></a>
### T063 · 2026-12-21 · Quanta 报道 ETH 结果及后续讨论

Quanta 报道 ETH 被否证后的学界讨论，引述专家的主观概率与对后续研究的评论，并说明 2^{o(n)} 算法与 P vs NP 的关系。

来源：[quanta-eth](SOURCES.md#quanta-eth)

<a id="t064"></a>
### T064 · 2026-12-26 · 检索截止：Clay 页面状态与当时公开材料

Clay 官方 P vs NP 页面（2026-12-04 修改）在检索日仍标 “Unsolved”；FormalConjectures 的 P_ne_NP 仍为 sorry。2026 年的 ETH 算法与 VP≠VNP 论文列于本时间轴与 [SOURCES.md](SOURCES.md)。

来源：[clay-pnp](SOURCES.md#clay-pnp) · [clay-rules](SOURCES.md#clay-rules) · [formalconjectures-pnp](SOURCES.md#formalconjectures-pnp) · [fortnow-yearreview](SOURCES.md#fortnow-yearreview) · [ibm-2026](SOURCES.md#ibm-2026)

---

## 数据文件

本页由 [data/timeline.json](data/timeline.json) 与 [data/sources.json](data/sources.json) 生成；CSV 版本见 [data/timeline.csv](data/timeline.csv)。

