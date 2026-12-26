# 本地研究缓存（research/raw）

> **该目录中的下载文件不在 Git 版本库中。** 此处只有说明文件随仓库分发；其余文件保存在工作区本地，供阅读、复核与故障排查。

公开检索与撰写截止：**2026-12-26（Asia/Shanghai）**。

## 内容

2026-12-26 的工作区缓存约 **120 MB**，包括：

- `history-sources/`、`history-index/`：历史核验中下载的论文、原始 PDF、文本抽取与索引。
- `eth-*`：OpenAI/Anthropic ETH 论文 PDF、README、Lean 文本、GitHub API/提交/目录快照。
- `vpvnp-*`：VP≠VNP 论文/README、核心陈述、Comparator 配置、PR/issue 评论与独立复报材料。
- `ai-*`：AI 贡献核验所读的论文、项目 README、检索日志与第三方时间线。
- `prior-art-*`：既有 GitHub 项目的 README、搜索快照、仓库树/提交记录、Shoal API JSON 等。
- `current-*`：Quanta、IBM、OpenAI 公告、VSA 评论等公开页面的本地文本/HTML 快照。

## 为什么不在 GitHub 上

这里的很多文件是出版社论文、新闻网页或没有明确再分发许可的站点内容。它们可以在本地阅读，但**不能因为能够公开访问就被视为允许在公共仓库再分发**。因此：

- GitHub 版只包含**开放许可/宽松许可**的原文与代码，见 [source-files/README.md](../../source-files/README.md)、[COVERAGE.md](../../source-files/COVERAGE.md)。
- 完整来源目录与链接见 [SOURCES.md](../../SOURCES.md)；关键判断的证据层级见 [EVIDENCE.md](../../EVIDENCE.md)。
- 本地缓存是工作过程中形成的检查材料，并非另一个权威来源；引用时应回到原文并核对版本/日期。

## 校验与重建

- 生成文档：`python3 scripts/build_docs.py`
- 校验结构、内部链接与开放档案哈希：`python3 scripts/validate.py`
- 重建开放原文档案：`python3 scripts/archive_sources.py`
- 重建此本地缓存不属于一键保证（部分页面受反爬/地区限制）；其文件清单可现场查看。

_本地缓存的存在与大小仅为工作区状态记录；它们不是公开交付物，也不随 Git 克隆。_
