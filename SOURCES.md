# 来源库（SOURCES）

> 检索截止：**2026-12-26（Asia/Shanghai）**。每条列出作者、题名、出处、链接与说明；部分来源附有本地原文/代码。
>
> 已取得再分发许可的原始论文/仓库文件见 [source-files/README.md](source-files/README.md)；覆盖情况见 [source-files/COVERAGE.md](source-files/COVERAGE.md)。

## 来源索引

- **A. 官方状态、规则与题库** — 4 条
- **B. 历史原典：从可计算性到 ETH（1936–2001）** — 29 条
- **C. 现代下界、壁垒与综述（2000–2023）** — 11 条
- **D. AI 相关成果与公开讨论（2022–2025）** — 6 条
- **E. 2026：原始论文、代码、形式化与数据** — 14 条
- **F. 2026：审阅、社区讨论、媒体与状态** — 16 条
- **G. 形式化工具与验证方法** — 3 条

---

## A. 官方状态、规则与题库

- <a id="cook-clay"></a> **cook-clay** — Stephen A. Cook (2000). *The P versus NP Problem*. Clay Mathematics Institute 官方问题说明. [链接](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf). [官方问题说明]
  - 注：问题的标准定义、例子、候选研究方法及当时的状态。
- <a id="clay-rules"></a> **clay-rules** — Clay Mathematics Institute (2018). *Rules for the Millennium Prize Problems*. 2018-09-26 通过；官方规则页. [链接](https://www.claymath.org/millennium-problems/rules/). [官方规则]
  - 注：授奖考虑的三项条件：发表在合格刊物；发表后至少两年；获得全球数学界普遍接受。
- <a id="clay-pnp"></a> **clay-pnp** — Clay Mathematics Institute (2026). *P vs NP — Millennium Problems*. 官方问题页；页面修改日期 2026-12-04，检索于 2026-12-26. [链接](https://www.claymath.org/millennium/p-vs-np/). [官方页面]
  - 注：页面标为 “Unsolved”。该状态为官方页面的记录；未逐篇审查新预印本。
- <a id="formalconjectures-pnp"></a> **formalconjectures-pnp** — Google DeepMind 与 FormalConjectures 社区 (2026). *FormalConjectures/Millennium/PvsNP.lean*. Lean 4 形式化题库，main 分支；检索于 2026-12-26. [链接](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/Millennium/PvsNP.lean). [形式化目标]
  - 注：截至检索日，主定理仍是 `theorem P_ne_NP : P ≠ NP := by sorry`。这是“未解决”的机器可读记录；P≠NP 的证明尚不存在。
  - 本地原文/代码：[PvsNP.lean](source-files/originals/formal-conjectures/FormalConjectures/Millennium/PvsNP.lean) · [LICENSE](source-files/originals/formal-conjectures/LICENSE)

## B. 历史原典：从可计算性到 ETH（1936–2001）

- <a id="turing1936"></a> **turing1936** — Alan M. Turing (1936). *On computable numbers, with an application to the Entscheidungsproblem*. Proceedings of the London Mathematical Society s2-42: 230–265（1936–37）. [链接](https://doi.org/10.1112/plms/s2-42.1.230). [原始论文]
  - 注：图灵机、可计算性与停机问题。P vs NP 的计算模型与“不可能性”直觉的源头之一，与 P vs NP 属于不同问题。
- <a id="godel1956"></a> **godel1956** — Kurt Gödel (1956). *Letter to John von Neumann, 20 March 1956*. 收于 Kurt Gödel: Collected Works, Vol. V（2003），pp. 372–377. [链接](https://rjlipton.com/the-gdel-letter/). [书信/史料]
  - 注：询问判定“公式是否有长度 n 的证明”的最优机器步数，提到线性或二次界及其可能的后果。该信被多篇综述列为 P vs NP 问题的思想来源之一；现代形式陈述出现于后来。另有 CMU 扫描件。
- <a id="cobham1965"></a> **cobham1965** — Alan Cobham (1965). *The intrinsic computational difficulty of functions*. Logic, Methodology and Philosophy of Science（1964 会议），North-Holland，pp. 24–30. [链接](https://doi.org/10.2307/2270886). [会议论文/书目]
  - 注：较早把多项式时间作为“可行计算”的形式判据；链接是 JSL 书评元数据。原文全文未重读。
- <a id="edmonds1965"></a> **edmonds1965** — Jack Edmonds (1965). *Paths, trees, and flowers*. Canadian Journal of Mathematics 17: 449–467. [链接](https://doi.org/10.4153/CJM-1965-045-4). [原始论文]
  - 注：讨论“好算法”与多项式时间，给出最大匹配的多项式时间算法。
- <a id="hartmanis1965"></a> **hartmanis1965** — Juris Hartmanis; Richard E. Stearns (1965). *On the computational complexity of algorithms*. Transactions of the American Mathematical Society 117: 285–306. [链接](https://doi.org/10.1090/S0002-9947-1965-0170805-7). [原始论文]
  - 注：建立时间/空间复杂度类与时间层级定理，使“不同问题具有不同固有复杂度”成为形式理论。
- <a id="savitch1970"></a> **savitch1970** — Walter J. Savitch (1970). *Relationships between nondeterministic and deterministic tape complexities*. Journal of Computer and System Sciences 4(2): 177–192. [链接](https://doi.org/10.1016/S0022-0000(70)80006-X). [原始论文]
  - 注：NSPACE(s) ⊆ DSPACE(s²)（s ≥ log n），推论 PSPACE = NPSPACE；它表明部分非确定性可以确定性地模拟到多项式平方空间。
- <a id="cook1971"></a> **cook1971** — Stephen A. Cook (1971). *The complexity of theorem-proving procedures*. STOC 1971, pp. 151–158. [链接](https://doi.org/10.1145/800157.805047). [原始论文]
  - 注：给出多项式归约与 NP 完全性论证，把 SAT 与 NP 联系起来。原文 Theorem 1 以 DNF 重言式表述；没有给出 P≠NP 的下界。
- <a id="karp1972"></a> **karp1972** — Richard M. Karp (1972). *Reducibility among combinatorial problems*. Complexity of Computer Computations, Plenum, pp. 85–103. [链接](https://doi.org/10.1007/978-1-4684-2001-2_9). [会议论文集论文]
  - 注：用多项式多对一归约给出 21 个 NP 完全问题，使 NP 完全性成为组合优化的通用语言。
- <a id="levin1973"></a> **levin1973** — Leonid A. Levin (1973). *Universal sequential search problems*. Problemy Peredachi Informatsii 9(3): 115–116；英译 Problems of Information Transmission 9(3): 265–266. [链接](https://www.mathnet.ru/eng/ppi914). [原始论文]
  - 注：与 Cook 独立地给出通用的 NP 搜索问题/最优搜索思想；Clay 把 Cook 与 Levin 的贡献并列为 1971 年的独立提出。
- <a id="ladner1975"></a> **ladner1975** — Richard E. Ladner (1975). *On the structure of polynomial time reducibility*. Journal of the ACM 22(1): 155–171. [链接](https://doi.org/10.1145/321864.321877). [原始论文]
  - 注：若 P≠NP，则存在 NP 中既不在 P、也不 NP 完全的问题（NP-intermediate）。
- <a id="bgs1975"></a> **bgs1975** — Theodore Baker; John Gill; Robert Solovay (1975). *Relativizations of the P =? NP question*. SIAM Journal on Computing 4(4): 431–442. [链接](https://doi.org/10.1137/0204037). [原始论文]
  - 注：存在 oracle A 使 P^A=NP^A，也存在 oracle B 使 P^B≠NP^B。说明“相对化”的证明技术本身不足以判定 P vs NP；该结果不涉及 ZFC 独立性。
- <a id="stockmeyer1976"></a> **stockmeyer1976** — Larry J. Stockmeyer (1976). *The polynomial-time hierarchy*. Theoretical Computer Science 3(1): 1–22. [链接](https://doi.org/10.1016/0304-3975(76)90061-X). [原始论文]
  - 注：系统定义多项式层级 PH；P vs NP 之外更精细的结构。
- <a id="rsa1978"></a> **rsa1978** — Ronald L. Rivest; Adi Shamir; Leonard Adleman (1978). *A method for obtaining digital signatures and public-key cryptosystems*. Communications of the ACM 21(2): 120–126. [链接](https://doi.org/10.1145/359340.359342). [原始论文]
  - 注：公钥密码论文。RSA 的困难性属于具体数论假设，与 P≠NP 属于不同层次。
- <a id="valiant1979-algebra"></a> **valiant1979-algebra** — Leslie G. Valiant (1979). *Completeness classes in algebra*. STOC 1979, pp. 249–261. [链接](https://doi.org/10.1145/800135.804419). [原始论文]
  - 注：引入 VP/VNP 等代数复杂度类；后来 VP≠VNP 成为 P vs NP 的代数类比。
- <a id="valiant1979-permanent"></a> **valiant1979-permanent** — Leslie G. Valiant (1979). *The complexity of computing the permanent*. Theoretical Computer Science 8(2): 189–201. [链接](https://doi.org/10.1016/0304-3975(79)90044-6). [原始论文]
  - 注：证明 permanent 的 #P 完全性；在特征 ≠2 的域上 permanent 也是 VNP 完全。特征 2 时 permanent = determinant。
- <a id="karp-lipton1980"></a> **karp-lipton1980** — Richard M. Karp; Richard J. Lipton (1980). *Some connections between nonuniform and uniform complexity classes*. STOC 1980, pp. 302–309. [链接](https://doi.org/10.1145/800141.804678). [原始论文]
  - 注：若 NP⊆P/poly，则 PH 坍缩到 Σ₂^P；说明非一致电路下界与均匀复杂度的关系。
- <a id="ac0-1984"></a> **ac0-1984** — Merrick Furst; James B. Saxe; Michael Sipser (1984). *Parity, circuits, and the polynomial-time hierarchy*. Mathematical Systems Theory 17(1): 13–27（会议版 FOCS 1981）. [链接](https://doi.org/10.1007/BF01744431). [原始论文]
  - 注：与 Ajtai 1983、Håstad 1986 一起建立 PARITY 不在 AC⁰；这是受限电路模型下界，与一般电路下界存在距离。
- <a id="hastad1986"></a> **hastad1986** — Johan Håstad (1986). *Almost optimal lower bounds for small depth circuits*. STOC 1986, pp. 6–20. [链接](https://doi.org/10.1145/12130.12132). [原始论文]
  - 注：切换引理给出 AC⁰ 奇偶性下界；此后 Håstad 等人继续改进相关常数。
- <a id="alon-boppana1987"></a> **alon-boppana1987** — Noga Alon; Ravi B. Boppana (1987). *The monotone circuit complexity of Boolean functions*. Combinatorica 7(1): 1–22. [链接](https://doi.org/10.1007/BF02579196). [原始论文]
  - 注：与 Razborov 1985 独立地给出单调电路计算 CLIQUE 的指数级下界；不能直接推广到非单调电路。
- <a id="tardos1988"></a> **tardos1988** — Éva Tardos (1988). *The gap between monotone and non-monotone circuit complexity is exponential*. Combinatorica 8(1): 141–142. [链接](https://doi.org/10.1007/BF02122563). [原始论文]
  - 注：构造 P 中函数，其单调复杂度相对非单调复杂度指数级更大；解释单调下界为何不能直接变成一般电路下界。
- <a id="toda1991"></a> **toda1991** — Seinosuke Toda (1991). *PP is as hard as the polynomial-time hierarchy*. SIAM Journal on Computing 20(5): 865–877. [链接](https://doi.org/10.1137/0220053). [原始论文]
  - 注：PH ⊆ P^#P；计数比整个多项式层级还强。
- <a id="ip-pspace1992"></a> **ip-pspace1992** — Adi Shamir (1992). *IP = PSPACE*. Journal of the ACM 39(4): 869–877. [链接](https://doi.org/10.1145/146585.146609). [原始论文]
  - 注：交互证明的能力（IP=PSPACE），建立在 Lund–Fortnow–Karloff–Nisan 的算术化技术之上；与 P vs NP 不同的问题。
- <a id="shor1994"></a> **shor1994** — Peter W. Shor (1994). *Algorithms for quantum computation: discrete logarithms and factoring*. FOCS 1994, pp. 124–134. [链接](https://doi.org/10.1109/SFCS.1994.365700). [原始论文]
  - 注：量子计算机可在多项式时间分解整数与求离散对数（BQP）。这破坏 RSA/离散对数等具体假设，但不表明 NP⊆BQP，也没有解决 P vs NP。
- <a id="impagliazzo1995"></a> **impagliazzo1995** — Russell Impagliazzo (1995). *A personal view of average-case complexity*. Structure in Complexity Theory 1995, pp. 134–147. [链接](https://doi.org/10.1109/SCT.1995.514853). [原始论文]
  - 注：“五世界”（Algorithmica、Heuristica、Pessiland、Minicrypt、Cryptomania）是以平均情形复杂度和密码学原语为轴的条件性地图，尚未成为已证明的定理。
- <a id="razborov-rudich1997"></a> **razborov-rudich1997** — Alexander A. Razborov; Steven Rudich (1997). *Natural proofs*. Journal of Computer and System Sciences 55(1): 24–35（STOC 1994）. [链接](https://doi.org/10.1006/jcss.1997.1494). [原始论文]
  - 注：所谓 natural proofs 是一类证明技术；若存在足够强的单向函数/伪随机函数，则自然证明不能给出 P/poly 超多项式下界；其适用范围限于特定假设下的自然证明技术。
- <a id="arora-safra1998"></a> **arora-safra1998** — Sanjeev Arora; Shmuel Safra (1998). *Probabilistic checking of proofs: a new characterization of NP*. Journal of the ACM 45(1): 70–122. [链接](https://doi.org/10.1145/273865.273901). [原始论文]
  - 注：PCP 定理的两篇奠基论文之一（FOCS 1992）。PCP[O(log n), O(1)] 刻画 NP，并催生近似硬度。
- <a id="almss1998"></a> **almss1998** — Sanjeev Arora; Carsten Lund; Rajeev Motwani; Madhu Sudan; Mario Szegedy (1998). *Proof verification and the hardness of approximation problems*. Journal of the ACM 45(3): 501–555. [链接](https://doi.org/10.1145/278298.278306). [原始论文]
  - 注：另一篇 PCP 定理论文，展示 PCP 与近似困难性的联系。
- <a id="ip2001"></a> **ip2001** — Russell Impagliazzo; Ramamohan Paturi (2001). *On the complexity of k-SAT*. Journal of Computer and System Sciences 62(2): 367–375（CCC 1999）. [链接](https://doi.org/10.1006/jcss.2000.1727). [原始论文]
  - 注：形式化 k-SAT 的指数时间假设（ETH）与相关相变；这是 2026 年 10 月被声称否证的对象。
- <a id="ipz2001"></a> **ipz2001** — Russell Impagliazzo; Ramamohan Paturi; Francis Zane (2001). *Which problems have strongly exponential complexity?*. Journal of Computer and System Sciences 63(4): 512–530. [链接](https://doi.org/10.1006/jcss.2001.1774). [原始论文]
  - 注：稀疏化引理与强指数复杂度的基础，后来成为 ETH/SETH 条件性下界的基石。

## C. 现代下界、壁垒与综述（2000–2023）

- <a id="gct2001"></a> **gct2001** — Ketan D. Mulmuley; Milind Sohoni (2001). *Geometric complexity theory I: an approach to the P vs. NP and related problems*. SIAM Journal on Computing 31(2): 496–526. [链接](https://doi.org/10.1137/S009753970038715X). [研究纲领/论文]
  - 注：用代数几何与表示论研究 permanent vs determinant 等下界的 GCT 纲领。它是长期研究计划，尚处于研究纲领阶段。
- <a id="khot2002"></a> **khot2002** — Subhash Khot (2002). *On the power of unique 2-prover 1-round games*. STOC 2002, pp. 767–775. [链接](https://doi.org/10.1145/509907.510017). [原始论文/猜想]
  - 注：提出 Unique Games Conjecture（UGC）；是近似硬度与 CSP 的强假设，与 P vs NP 处于不同层次。
- <a id="dinur2007"></a> **dinur2007** — Irit Dinur (2007). *The PCP theorem by gap amplification*. Journal of the ACM 54(3): Article 12. [链接](https://doi.org/10.1145/1236457.1236459). [原始论文]
  - 注：给出 PCP 定理的间隙放大证明（STOC 2006），使 PCP 定理更易组合与传播。
- <a id="algebrization2009"></a> **algebrization2009** — Scott Aaronson; Avi Wigderson (2009). *Algebrization: a new barrier in complexity theory*. ACM Transactions on Computation Theory 1(1): Article 2（STOC 2008）. [链接](https://doi.org/10.1145/1490270.1490272). [原始论文]
  - 注：把相对化障碍推广到“代数化”技术，说明常见代数化路线不足以判定 P vs NP；讨论限于证明技术边界。
- <a id="aaronson2010-eight"></a> **aaronson2010-eight** — Scott Aaronson (2010). *Eight Signs A Claimed P≠NP Proof Is Wrong*. Shtetl-Optimized 博客. [链接](https://scottaaronson.blog/?p=458). [专家评论]
  - 注：针对 2010 年 Deolalikar 103 页手稿的公开评论；指出其论证对 2-SAT/XOR-SAT 也成立等问题。
- <a id="mitnews2010"></a> **mitnews2010** — Larry Hardesty（MIT News） (2010). *3 questions: P vs. NP*. MIT News（含 Scott Aaronson 访谈）. [链接](https://news.mit.edu/2010/3q-pnp). [机构新闻报道]
  - 注：记录 Deolalikar 声称在数日内被同行发现根本问题、草稿未正式发表的背景。
- <a id="williams2014"></a> **williams2014** — Ryan Williams (2014). *Nonuniform ACC circuit lower bounds*. Journal of the ACM 61(1): Article 2（CCC 2011）. [链接](https://doi.org/10.1145/2559903). [原始论文]
  - 注：证明 NEXP ⊄ ACC⁰，是“算法方法”（非平凡 SAT 算法推出电路下界）的标志性成果；仍远弱于 P≠NP。
- <a id="fghk2016"></a> **fghk2016** — Magnus Gausdal Find; Alexander Golovnev; Edward A. Hirsch; Alexander S. Kulikov (2016). *A better-than-3n lower bound for the circuit complexity of an explicit function*. FOCS 2016, pp. 89–98. [链接](https://doi.org/10.1109/FOCS.2016.19). [原始论文]
  - 注：把一般布尔电路的显式下界推进到约 3.012n−o(n)；仍只是线性下界，远不足以证明 P≠NP。
- <a id="blum2017"></a> **blum2017** — Norbert Blum (2017). *A Solution of the P versus NP Problem（v1）*. arXiv:1708.03486v1. [链接](https://arxiv.org/abs/1708.03486v1). [预印本]
  - 注：P≠NP 预印本；作者后来发布说明，称 Theorem 6 因 Tardos 函数相关错误不成立，并修改了标题。
- <a id="blum-correction2017"></a> **blum-correction2017** — Norbert Blum (2017). *The mistake in “A Solution of the P versus NP Problem”*. 作者主页技术说明 PDF. [链接](https://theory.cs.uni-bonn.de/blum/PvsNP/mistake.pdf). [更正/声明]
  - 注：作者本人发布的说明。
- <a id="gpt4-2023"></a> **gpt4-2023** — Qingxiu Dong; Li Dong; Kaili Xu; Ge Zhou; Yaru Hao; Zhaochen Sui; Furu Wei (2023). *Large Language Model for Science: A Study on P vs. NP*. arXiv:2309.05689. [链接](https://arxiv.org/abs/2309.05689). [预印本]
  - 注：让 GPT-4 生成 97 轮“证明对话”的 pilot 研究；作者称之为 proof schema/启发式。

## D. AI 相关成果与公开讨论（2022–2025）

- <a id="alphatensor2022"></a> **alphatensor2022** — Alhussein Fawzi 等（DeepMind） (2022). *Discovering faster matrix multiplication algorithms with reinforcement learning*. Nature 610: 47–53. [链接](https://doi.org/10.1038/s41586-022-05172-4). [同行评审论文]
  - 注：AlphaTensor：发现固定尺寸张量分解（如 GF(2) 上 4×4 用 47 次乘法，Strassen 49 次）。这是算法上界/构造，与 P vs NP 处于不同层次。
  - 本地原文/代码：[PMC9534758.xml](source-files/originals/open-access/PMC9534758.xml)
- <a id="funsearch2024"></a> **funsearch2024** — Bernardino Romera-Paredes 等（DeepMind） (2024). *Mathematical discoveries from program search with large language models*. Nature 625: 468–475（在线 2023-12-14）. [链接](https://doi.org/10.1038/s41586-023-06924-6). [同行评审论文]
  - 注：FunSearch 用 LLM+程序搜索发现 F₃⁸ 上 512 元 cap set、改进在线装箱启发式；是具体构造/上界，不解决 cap-set 或 P vs NP 猜想。
  - 本地原文/代码：[PMC10794145.xml](source-files/originals/open-access/PMC10794145.xml)
- <a id="alphageometry2024"></a> **alphageometry2024** — Trieu H. Trinh 等（DeepMind） (2024). *Solving olympiad geometry without human demonstrations*. Nature 625: 476–482. [链接](https://doi.org/10.1038/s41586-023-06747-5). [同行评审论文]
  - 注：AlphaGeometry 在 IMO 几何题基准上取得强表现，并由符号引擎产生可检查证明；属于 benchmark/竞赛几何。
  - 本地原文/代码：[PMC10794143.xml](source-files/originals/open-access/PMC10794143.xml)
- <a id="alphaevolve2025"></a> **alphaevolve2025** — Alexander Novikov 等（Google DeepMind） (2025). *AlphaEvolve: A coding agent for scientific and algorithmic discovery*. arXiv:2506.13131. [链接](https://arxiv.org/abs/2506.13131). [预印本/白皮书]
  - 注：LLM 代码进化给出 4×4 复矩阵 48 次标量乘法方案（Strassen 为 49 次）等具体构造；归档时未见期刊同行评审版。
  - 本地原文/代码：[2506.13131.pdf](source-files/originals/arxiv/2506.13131.pdf)
- <a id="alphaproof2025"></a> **alphaproof2025** — Thomas Hubert 等（DeepMind） (2025). *Olympiad-level formal mathematical reasoning with reinforcement learning*. Nature 651: 607–613（在线 2025-11-12）. [链接](https://doi.org/10.1038/s41586-025-09833-y). [同行评审论文]
  - 注：AlphaProof 方法论文；系统在 IMO 2024 获 28/42 银牌，人先把题翻译成 Lean。它是竞赛题形式化证明搜索，与开放性 P vs NP 无关。
  - 本地原文/代码：[PMC12999475.xml](source-files/originals/open-access/PMC12999475.xml)
- <a id="gpt5-erdos2025"></a> **gpt5-erdos2025** — Sébastien Bubeck 等 (2025). *Early science acceleration experiments with GPT-5*. arXiv:2511.16072. [链接](https://arxiv.org/abs/2511.16072). [预印本]
  - 注：记录 GPT-5 协助文献检索等；其“解决 10 个 Erdős 问题”的病毒式说法被作者后续描述为定位已发表解答，另有少量经人工核验的小新结果。
  - 本地原文/代码：[2511.16072.pdf](source-files/originals/arxiv/2511.16072.pdf)

## E. 2026：原始论文、代码、形式化与数据

- <a id="openai-lrl"></a> **openai-lrl** — OpenAI (2026). *Exact Derandomization of Logarithmic Space: L = RL = BPL*. OpenAI Math Release preprint，2026-09-23. [链接](https://github.com/openai/math/blob/main/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf). [预印本/研究制品]
  - 注：声称证明 L=RL=BPL，属于对数空间去随机化，与 P vs NP 没有直接关系。未作独立核验。
  - 本地原文/代码：[README.md](source-files/originals/openai-math/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/README.md) · [paper.pdf](source-files/originals/openai-math/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf)
- <a id="openai-ugc"></a> **openai-ugc** — OpenAI (2026). *The Unique Games Theorem*. OpenAI Math Release preprint，2026-09-23. [链接](https://github.com/openai/math/blob/main/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf). [预印本/研究制品]
  - 注：OpenAI 的 UGC 证明手稿。仅在“同季背景”列示，未作独立核验；与 P vs NP 的证明无关。
  - 本地原文/代码：[README.md](source-files/originals/openai-math/preprints/The-Unique-Games-Theorem-September-23-2026/README.md) · [paper.pdf](source-files/originals/openai-math/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf)
- <a id="alman-vvw-2026"></a> **alman-vvw-2026** — Josh Alman; Virginia Vassilevska Williams (2026). *Truly Subquadratic 3SUM and Truly Subcubic APSP via Triangles in Sparse Lopsided Graphs*. arXiv:2610.06783，提交 2026-10-05. [链接](https://arxiv.org/abs/2610.06783). [预印本/论文]
  - 注：给出 3SUM O(n^1.9992) 与 APSP O(n^2.9995) 确定性算法，证伪 3SUM、APSP、Exact Triangle 等细粒度假设；算法最初由 Anthropic 的 Claude 发现，作者负责理解、简化与扩展。
  - 本地原文/代码：[README.md](source-files/originals/anthropic-formal-math/3sum-apsp/README.md) · [2610.06783.pdf](source-files/originals/arxiv/2610.06783.pdf)
- <a id="oai-announcement"></a> **oai-announcement** — OpenAI (2026). *Working with academic communities to build scientific understanding*. OpenAI 官方研究公告，2026-10-26. [链接](https://openai.com/index/building-scientific-understanding-with-academic-communities/). [机构公告]
  - 注：公布 ETH 证伪、局部光滑猜想、QCD 等结果；称 AI 于 10-16 得到自然语言反证、10-17 在 Lean 完成形式化；说明由 Impagliazzo、Paturi、Williams 领导的独立工作组。
- <a id="oai-eth-lean"></a> **oai-eth-lean** — OpenAI (2026). *Lean formalization scope for “The Exponential Time Hypothesis is False”*. openai/math 仓库 lean/docs/378.md. [链接](https://github.com/openai/math/blob/main/lean/docs/378.md). [形式化范围说明]
  - 注：官方 Lean 证明 ρ(n) 界与多项式空间；论文 Theorem 1.1 的两张量收缩界不在该开发内。Comparator 配置 enable_nanoda:false。
  - 本地原文/代码：[SubexponentialSAT.json](source-files/originals/openai-math/lean/ComparatorChallenges/SubexponentialSAT.json) · [Final.lean](source-files/originals/openai-math/lean/OAI/Algorithms/SubexponentialSAT/SqrtLogSpace/Final.lean) · [378.md](source-files/originals/openai-math/lean/docs/378.md)
- <a id="oai-eth-paper"></a> **oai-eth-paper** — OpenAI (2026). *The Exponential Time Hypothesis is False*. OpenAI Math Release，67 页；标题页日期 17 Oct 2026，revised 25 Oct 2026；GitHub 公开 26 Oct. [链接](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf). [预印本/研究制品]
  - 注：对每个固定 k≥2，确定性计数 #k-CNF：时间 (n+m)^{O_k(1)}·2^{O_k(n log log n/√log n)}；固定密度 m≤Dn 时为 2^{O_{k,D}(n/√log n)}。论文声称否证 ETH、SETH、Gap-ETH、NSETH 等。
  - 本地原文/代码：[README.md](source-files/originals/openai-math/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/README.md) · [paper.pdf](source-files/originals/openai-math/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf)
- <a id="anthropic-eth"></a> **anthropic-eth** — Claude (Anthropic) (2026). *A 2^{o(n)} Time Algorithm for 3-SAT*. anthropics/formal-math，eth/；49 页，日期 2026-10-26；GitHub 提交 2026-10-27 UTC. [链接](https://github.com/anthropics/formal-math/tree/main/eth). [预印本/研究制品]
  - 注：确定性计数 #k-SAT，时间 2^{O(min{k² n log log n/√log n, k m/√log m})}；Lean 覆盖主定理并直接导出 ETHIsFalse，启用 nanoda。论文自述纯渐近，n 需极大才优于穷举。
  - 本地原文/代码：[MainResults.lean](source-files/originals/anthropic-formal-math/eth/MainResults.lean) · [README.md](source-files/originals/anthropic-formal-math/eth/README.md) · [comparator.json](source-files/originals/anthropic-formal-math/eth/comparator.json) · [paper.pdf](source-files/originals/anthropic-formal-math/eth/paper.pdf)
- <a id="anthropic-vp"></a> **anthropic-vp** — Claude (Anthropic) (2026). *VP ≠ VNP over every field*. anthropics/formal-math，vp-vnp/；70 页，Hexagon:2611.00954v1；PR #51 于 2026-11-23 20:04 UTC 提交. [链接](https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md). [预印本/研究制品]
  - 注：HC 在每域、permanent 在特征 ≠2 的域上需要超过 n^{c(log n)^{1/3}} 门；含近似/边界版本。README 明确：论文与 Lean 由 AI 模型撰写，尚无人文数学家检查，且不解决 P vs NP。
  - 本地原文/代码：[NOTICE](source-files/originals/anthropic-formal-math/vp-vnp/NOTICE) · [README.md](source-files/originals/anthropic-formal-math/vp-vnp/README.md) · [Solution.lean](source-files/originals/anthropic-formal-math/vp-vnp/Solution.lean) · [Statement.lean](source-files/originals/anthropic-formal-math/vp-vnp/Statement.lean) · [comparator.json](source-files/originals/anthropic-formal-math/vp-vnp/comparator.json) · [paper.pdf](source-files/originals/anthropic-formal-math/vp-vnp/paper.pdf)
- <a id="oai-vp-first"></a> **oai-vp-first** — OpenAI (2026). *VP and VNP are different*. OpenAI Math Release，2026-11-23 edition，30 页；公开提交于 2026-11-24 01:14 UTC. [链接](https://github.com/openai/math/blob/main/preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf). [预印本/研究制品]
  - 注：对每个域分离 VP 与 VNP，并给显式 VNP 族下界 exp(Ω((log n)^{5/4}))；HC 覆盖所有域，permanent 仅特征 ≠2。11-24 论文对该结果作出扩展。仓库称结果于 11-06 得到。
  - 本地原文/代码：[VPVNP.json](source-files/originals/openai-math/lean/ComparatorChallenges/VPVNP.json) · [ClassSeparation.lean](source-files/originals/openai-math/lean/OAI/Computability/VPVNP/ClassSeparation.lean) · [README.md](source-files/originals/openai-math/preprints/VP-and-VNP-are-different-November-23-2026/README.md) · [paper.pdf](source-files/originals/openai-math/preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf)
- <a id="oai-matrix-9-4"></a> **oai-matrix-9-4** — OpenAI (2026). *The matrix multiplication exponent is nine fourths*. OpenAI Math Release，2026-11-24. [链接](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md). [预印本/研究制品]
  - 注：关于矩阵乘法指数 ω=9/4 的手稿；归档时未独立核验其证明或 Lean。
  - 本地原文/代码：[README.md](source-files/originals/openai-math/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md) · [paper.pdf](source-files/originals/openai-math/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf)
- <a id="oai-vp-circuits"></a> **oai-vp-circuits** — OpenAI (2026). *Circuit lower bounds for Hamiltonian cycle and the permanent*. OpenAI Math Release，2026-11-24，80 页. [链接](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf). [预印本/研究制品]
  - 注：companion paper；报告对 HC（所有域）与 permanent（特征 ≠2）给更强 exp(c(log N)^2/(log log N)^2) 定量界；部分结果未形式化。
  - 本地原文/代码：[README.md](source-files/originals/openai-math/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/README.md) · [paper.pdf](source-files/originals/openai-math/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf)
- <a id="oai-vp-paths"></a> **oai-vp-paths** — OpenAI (2026). *Paths, trees and grids separate Valiant’s hierarchy*. OpenAI Math Release，2026-11-24，21 页. [链接](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf). [预印本/研究制品]
  - 注：在每个域证明 VF ⊊ VBP ⊊ VP ⊊ VNP；与另两篇 11-24 论文扩展 11-23 的首篇结果。
  - 本地原文/代码：[ArithmeticHierarchy.json](source-files/originals/openai-math/lean/ComparatorChallenges/ArithmeticHierarchy.json) · [Strict.lean](source-files/originals/openai-math/lean/OAI/Hierarchy/Strict.lean) · [379.md](source-files/originals/openai-math/lean/docs/379.md) · [README.md](source-files/originals/openai-math/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/README.md) · [paper.pdf](source-files/originals/openai-math/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf)
- <a id="anthropic-formal-math"></a> **anthropic-formal-math** — Anthropic (2026). *anthropics/formal-math repository*. GitHub 仓库 README；检索于 2026-12-26. [链接](https://github.com/anthropics/formal-math). [仓库说明]
  - 注：列出 zeta23、3sum-apsp、eth、vp-vnp 等 Lean 项目；各子项目有独立 pin、README 与 Comparator 配置。
  - 本地原文/代码：[LICENSE-NOTE.md](source-files/originals/LICENSE-NOTE.md) · [LICENSE](source-files/originals/anthropic-formal-math/LICENSE) · [README.md](source-files/originals/anthropic-formal-math/README.md)
- <a id="oai-math-repo"></a> **oai-math-repo** — OpenAI (2026). *openai/math repository README and history*. GitHub；README 说明 756 份手稿/381 个结果家族，约 42% 顶级结果已形式化；检索于 2026-12-26. [链接](https://github.com/openai/math/blob/main/README.md). [仓库说明]
  - 注：自称未公开内部模型产出，平均约 3 小时 ChatGPT Pro thinking compute/结果，约 4000 个问题；称材料为 raw research data，未形式化结果可能有问题。数量与过程均为机构自述，未经独立审计。
  - 本地原文/代码：[LICENSE](source-files/originals/openai-math/LICENSE) · [README.md](source-files/originals/openai-math/README.md) · [history.md](source-files/originals/openai-math/history.md)

## F. 2026：审阅、社区讨论、媒体与状态

- <a id="eth-open-letter"></a> **eth-open-letter** — Russell Impagliazzo; Ramamohan Paturi; Ryan Williams (2026). *ETH Refutation: Examination and Discussion*. ETH: Community Examination and Discussion 博客，2026-10-26. [链接](https://ethdiscussion.blog/2026/10/26/eth-refutation-examination-and-discussion/). [公开信]
  - 注：明确写 “Our involvement should not be taken as certification of the claim.” 发起社区审查，区分检查结果、组织解释与总体认证。
- <a id="fortnow-eth-blog"></a> **fortnow-eth-blog** — Lance Fortnow (2026). *The Exponential Time Refutation*. Computational Complexity 博客，2026-10-28（10-29 更新）. [链接](https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html). [专家评论]
  - 注：作者在文中说未亲自验证证明，并提到 O'Donnell/Kintali 的重构；文章讨论 ETH 与一般 NP、P vs NP 的关系。
- <a id="diaslima"></a> **diaslima** — Fabio Dias; Yvens Lima (2026). *Limits and Constants of OpenAI’s Claimed ETH Refutation*. arXiv:2611.00517. [链接](https://arxiv.org/abs/2611.00517). [预印本/审计]
  - 注：不评估证明正确性；核算常数后指出一般界要 n≈10^32、10^126、10^3517（C=2/3/10）才优于 2^n，说明结果纯渐近。
  - 本地原文/代码：[2611.00517.pdf](source-files/originals/arxiv/2611.00517.pdf)
- <a id="cacm-viola"></a> **cacm-viola** — Emanuele Viola (2026). *What Happened in Fall 2026: AI and P vs NP*. Communications of the ACM，BLOG@CACM，2026-11-17. [链接](https://cacm.acm.org/blogcacm/what-happened-in-fall-2026-ai-and-p-vs-np/). [评论文章]
  - 注：Emanuele Viola 对 2026 年秋季 AI 结果的个人解读；该文为评论，未提出形式化证明。
- <a id="aaronson-vp-blog"></a> **aaronson-vp-blog** — Scott Aaronson (2026). *I’ve been drinking wine in my kitchen*. Shtetl-Optimized 博客，2026-11-24. [链接](https://scottaaronson.blog/?p=10362). [专家评论]
  - 注：称 VP≠VNP 是 P≠NP 的代数类比/“warmup”；解释域/特征 2 与 Lean。个人对 P≠NP 的信心从 95% 调到 96% 属于个人赋予的主观概率。
- <a id="fortnow-vp-blog"></a> **fortnow-vp-blog** — Lance Fortnow (2026). *VP ≠ VNP*. Computational Complexity 博客，2026-11-24. [链接](https://blog.computationalcomplexity.org/2026/11/vp-vnp.html). [专家评论]
  - 注：解释 VP/VNP、permanent/determinant、下界与 GCT；文章写明 VP≠VNP 不解决 P vs NP。
- <a id="oai-pr5"></a> **oai-pr5** — OpenAI (2026). *Add VP != VNP manuscript and Lean（PR #5）*. openai/math pull request #5. [链接](https://github.com/openai/math/pull/5). [发布记录]
  - 注：PR 正文明确说“Lean build and PDF rebuilds were not run”；仓库的 Comparator 启用 Lean 内核但关闭 nanoda（enable_nanoda:false）。
- <a id="issue57-vp"></a> **issue57-vp** — nousentllc（GitHub 用户） (2026). *vp-vnp paper: clarify the polynomial in Lemma K.3 and zero-weight runs in Proposition I.1*. anthropics/formal-math issue #57. [链接](https://github.com/anthropics/formal-math/issues/57). [公开技术问题]
  - 注：提出论文两处表述可更精确；截至检索日 issue 为 open，无维护者回复。
- <a id="pr51-independent-vp"></a> **pr51-independent-vp** — crackergus（独立复跑者） (2026). *Independent reproduction of the VP-VNP formal verification*. anthropics/formal-math PR #51 评论；独立仓库 crackergus/VPvsVNP. [链接](https://github.com/anthropics/formal-math/pull/51). [独立复跑报告]
  - 注：报告于 2026-11-27 复跑官方 Lean build、Comparator、Lean 内核与 nanoda；报告称这属于同一形式化的独立执行。
- <a id="ibm-2026"></a> **ibm-2026** — Sascha Brodsky（IBM Think） (2026). *Could AI solve the riddle at the heart of computing?*. IBM Think，2026-12-03. [链接](https://www.ibm.com/think/news/could-ai-solve-p-vs-np-math-problem). [专家访谈]
  - 注：引述 Fortnow、Williams、Arunachalam、Arora、Aaronson；确认 Clay 仍列未解，且两篇 2026 VP 结果不解决 P vs NP。
- <a id="quanta-vp"></a> **quanta-vp** — Konstantin Kakaes（Quanta Magazine） (2026). *Dual proofs of the longstanding ‘VP versus VNP’ conjecture*. Quanta Magazine，2026-12-03. [链接](https://www.quantamagazine.org/updates/transformation/dual-proofs-of-the-longstanding-vp-versus-vnp-conjecture/). [科学新闻]
  - 注：报道两套声称的 VP≠VNP 证明及 Lean 验证；同时明确其与 P vs NP 的关系仍未知。
- <a id="sigact-sh"></a> **sigact-sh** — Josh Brunner; Erik D. Demaine; Fabian Frei; Timothy Gomez; Markus Hecher; Jeffery Li (2026). *ETH is Dead, Long Live SH*. ACM SIGACT News 57(4): 102–115；arXiv:2611.02650. [链接](https://doi.org/10.1145/3874562.3874570). [专家综述]
  - 注：把 ETH 被否证作为前提，讨论仍可用的更弱假设：SH 与 Weak ETH 等价（排除 2^{n^{1−ε}} 时间 3-SAT），许多下界只需略改指数。
- <a id="fortnow-yearreview"></a> **fortnow-yearreview** — Lance Fortnow (2026). *2026 Complexity Year in Review*. Computational Complexity 博客，2026-12-16. [链接](https://blog.computationalcomplexity.org/2026/12/2026-complexity-year-in-review.html). [年度综述]
  - 注：列出 2026 年的 ETH 证伪、VP≠VNP、UGC、L=RL=BPL、ω=9/4 等结果。
- <a id="meucci-audit"></a> **meucci-audit** — Shiva Meucci (2026). *The Map Is Not the Territory: When Zero-sorry Lean Proofs Quietly Change the Theorem in Claude’s VP≠VNP and OpenAI’s N^{9/4} Releases*. Hexagon:2612.03980v1；记录于 Palomar PALOMAR-2026-12-21-000029. [链接](https://hexagonmath.org/2612.03980v1). [预印本/形式化审计]
  - 注：声称 Anthropic/OpenAI 的 Lean 解码器与论文的拟议机器存在规范保真度差异，并给出形式化记录；截至检索日未见维护者答复或独立复现。
- <a id="quanta-eth"></a> **quanta-eth** — Erica Klarreich（Quanta Magazine） (2026). *Disproof of a Flagship Hypothesis Leaves Computer Scientists Reeling*. Quanta Magazine，2026-12-21. [链接](https://www.quantamagazine.org/disproof-of-a-flagship-hypothesis-leaves-computer-scientists-reeling-20261221/). [科学新闻/访谈]
  - 注：详细解释 ETH 被否证、算法思想、对密码学/精细复杂度和专家信心的影响；明确次指数算法仍不足以证伪 P≠NP。
- <a id="plusmaths-vp"></a> **plusmaths-vp** — Plus Magazine（剑桥大学） (2026). *Maths in a minute: VP versus VNP*. Plus Magazine，2026-12-22. [链接](https://plus.maths.org/maths-minute-vp-versus-vnp). [科普解释]
  - 注：用多项式族和算术电路解释 VP/VNP，并引述专家关于 P vs NP 的表述。

## G. 形式化工具与验证方法

- <a id="comparator"></a> **comparator** — Lean 项目/Comparator 作者 (2026). *Comparator: compare and check theorem statements and proofs*. GitHub；检索于 2026-12-26. [链接](https://github.com/leanprover/comparator). [形式化验证工具]
  - 注：用于比较 Challenge 声明与 Solution 证明；可配置独立内核 nanoda。Anthropic 的部分项目启用，OpenAI 的 VP/ETH 配置关闭。
- <a id="lean4"></a> **lean4** — Lean 项目 (2026). *Lean 4 theorem prover*. lean-lang.org；检索于 2026-12-26. [链接](https://lean-lang.org/). [形式化工具]
  - 注：交互式定理证明器。Lean 核验的是给定形式陈述的证明项；不自动保证形式陈述忠实于自然语言原命题。
- <a id="mathlib"></a> **mathlib** — Mathlib 社区 (2026). *Mathlib: a unified library of mathematics for Lean*. GitHub；检索于 2026-12-26. [链接](https://github.com/leanprover-community/mathlib4). [形式化库]
  - 注：Lean 4 的大型数学库；本研究两套证明均依赖其特定 commit 与工具链版本。

---

## 说明

- 链接为公开访问入口；2026 年的部分材料仍在修订。公开版本与复核记录见 [EVIDENCE.md](EVIDENCE.md)。
- 来源类型已列在每条书目末尾；完整版本、commit、许可与 SHA-256 见 [source-files/manifest.csv](source-files/manifest.csv)。

