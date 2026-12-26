#!/usr/bin/env python3
"""Download the report's redistributable primary-source archive.

Only explicitly open-licensed or permissively licensed files are fetched here.
The two main GitHub repositories (openai/math and anthropics/formal-math) are
Apache-2.0. Several arXiv papers and the four Nature articles are CC-licensed
(see the generated manifest for exact licenses). Copyrighted publisher PDFs
and web pages cited by the report are deliberately link-only; the local
research cache under research/raw/ is not redistributed.

Requirements: curl, Python 3.9+. Network access is needed on first run.

    python3 scripts/archive_sources.py

The script writes:
    source-files/originals/...
    source-files/manifest.csv
    source-files/manifest.json
    source-files/checksums.sha256
    source-files/COVERAGE.md
"""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "source-files"
ORIGINALS = ARCHIVE / "originals"
UA = "Mozilla/5.0 (compatible; P-vs-NP-research-archive/1.0)"

ANTHROPIC_COMMIT = "6bb031d7ecd6f25331359cd20e5d4333f389da9b"
OPENAI_COMMIT = "25d68c071b4859f800ddbe07a3d51f37830104d2"
FORMAL_CONJECTURES_COMMIT = "685248b9d6c7d694d8f07fa39723ebd7d4c32768"

ANTHROPIC_FILES = [
    ("LICENSE", "anthropic-formal-math", "Apache-2.0"),
    ("README.md", "anthropic-formal-math", "Apache-2.0"),
    ("eth/README.md", "anthropic-eth", "Apache-2.0"),
    ("eth/paper.pdf", "anthropic-eth", "Apache-2.0"),
    ("eth/MainResults.lean", "anthropic-eth", "Apache-2.0"),
    ("eth/comparator.json", "anthropic-eth", "Apache-2.0"),
    ("vp-vnp/README.md", "anthropic-vp", "Apache-2.0"),
    ("vp-vnp/paper.pdf", "anthropic-vp", "Apache-2.0"),
    ("vp-vnp/Statement.lean", "anthropic-vp", "Apache-2.0"),
    ("vp-vnp/Solution.lean", "anthropic-vp", "Apache-2.0"),
    ("vp-vnp/comparator.json", "anthropic-vp", "Apache-2.0"),
    ("vp-vnp/NOTICE", "anthropic-vp", "Apache-2.0"),
    ("3sum-apsp/README.md", "alman-vvw-2026", "Apache-2.0"),
]

OPENAI_FILES = [
    ("LICENSE", "oai-math-repo", "Apache-2.0"),
    ("README.md", "oai-math-repo", "Apache-2.0"),
    ("history.md", "oai-math-repo", "Apache-2.0"),
    ("lean/docs/378.md", "oai-eth-lean", "Apache-2.0"),
    ("lean/docs/379.md", "oai-vp-paths", "Apache-2.0"),
    ("preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf", "oai-eth-paper", "Apache-2.0"),
    ("preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/README.md", "oai-eth-paper", "Apache-2.0"),
    ("preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf", "oai-vp-first", "Apache-2.0"),
    ("preprints/VP-and-VNP-are-different-November-23-2026/README.md", "oai-vp-first", "Apache-2.0"),
    ("preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf", "oai-vp-paths", "Apache-2.0"),
    ("preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/README.md", "oai-vp-paths", "Apache-2.0"),
    ("preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf", "oai-vp-circuits", "Apache-2.0"),
    ("preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/README.md", "oai-vp-circuits", "Apache-2.0"),
    ("preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf", "openai-ugc", "Apache-2.0"),
    ("preprints/The-Unique-Games-Theorem-September-23-2026/README.md", "openai-ugc", "Apache-2.0"),
    ("preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf", "openai-lrl", "Apache-2.0"),
    ("preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/README.md", "openai-lrl", "Apache-2.0"),
    ("preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf", "oai-matrix-9-4", "Apache-2.0"),
    ("preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md", "oai-matrix-9-4", "Apache-2.0"),
    ("lean/ComparatorChallenges/SubexponentialSAT.json", "oai-eth-lean", "Apache-2.0"),
    ("lean/ComparatorChallenges/VPVNP.json", "oai-vp-first", "Apache-2.0"),
    ("lean/ComparatorChallenges/ArithmeticHierarchy.json", "oai-vp-paths", "Apache-2.0"),
    ("lean/OAI/Computability/VPVNP/ClassSeparation.lean", "oai-vp-first", "Apache-2.0"),
    ("lean/OAI/Hierarchy/Strict.lean", "oai-vp-paths", "Apache-2.0"),
    ("lean/OAI/Algorithms/SubexponentialSAT/SqrtLogSpace/Final.lean", "oai-eth-lean", "Apache-2.0"),
]

ARXIV_FILES = [
    ("2610.06783", "alman-vvw-2026", "CC-BY-4.0", "https://arxiv.org/pdf/2610.06783"),
    ("2611.00517", "diaslima", "CC-BY-SA-4.0", "https://arxiv.org/pdf/2611.00517"),
    ("2506.13131", "alphaevolve2025", "CC-BY-NC-ND-4.0", "https://arxiv.org/pdf/2506.13131"),
    ("2511.16072", "gpt5-erdos2025", "CC-BY-4.0", "https://arxiv.org/pdf/2511.16072"),
]

PMC_XML_FILES = [
    ("PMC9534758", "alphatensor2022", "CC-BY-4.0", "https://doi.org/10.1038/s41586-022-05172-4"),
    ("PMC10794145", "funsearch2024", "CC-BY-4.0", "https://doi.org/10.1038/s41586-023-06924-6"),
    ("PMC10794143", "alphageometry2024", "CC-BY-4.0", "https://doi.org/10.1038/s41586-023-06747-5"),
    ("PMC12999475", "alphaproof2025", "CC-BY-4.0", "https://doi.org/10.1038/s41586-025-09833-y"),
]

FORMAL_CONJECTURES_FILES = [
    ("LICENSE", "formalconjectures-pnp", "Apache-2.0"),
    ("FormalConjectures/Millennium/PvsNP.lean", "formalconjectures-pnp", "Apache-2.0"),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def fetch(url: str, dest: Path) -> None:
    """Fetch a URL with retries, through curl. Skip files already downloaded."""
    if dest.exists() and dest.stat().st_size > 0:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "curl", "-fsSL",
        "--retry", "6", "--retry-all-errors", "--retry-delay", "2",
        "--connect-timeout", "20", "--max-time", "180",
        "-A", UA, "-o", str(dest), url,
    ]
    print(f"GET {url}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0 or not dest.exists() or dest.stat().st_size == 0:
        if dest.exists():
            dest.unlink()
        raise RuntimeError(f"download failed: {url}\n{result.stderr[-800:]}")


def main() -> int:
    sources_doc = json.loads((ROOT / "data/sources.json").read_text(encoding="utf-8"))
    source_ids = {s["id"] for s in sources_doc["sources"]}
    records: list[dict] = []

    def record(source_id: str, rel_path: str, upstream: str, pin: str, license_: str, title: str) -> None:
        if source_id not in source_ids:
            raise ValueError(f"manifest references unknown source id: {source_id}")
        path = ROOT / rel_path
        records.append({
            "source_id": source_id,
            "local_path": rel_path,
            "title": title,
            "upstream_url": upstream,
            "version_or_commit": pin,
            "license": license_,
            "sha256": sha256(path),
            "bytes": path.stat().st_size,
        })

    for rel, source_id, license_ in ANTHROPIC_FILES:
        upstream = f"https://raw.githubusercontent.com/anthropics/formal-math/{ANTHROPIC_COMMIT}/{rel}"
        dest = ORIGINALS / "anthropic-formal-math" / rel
        fetch(upstream, dest)
        record(source_id, str(dest.relative_to(ROOT)), upstream, f"anthropics/formal-math@{ANTHROPIC_COMMIT}", license_, rel)

    for rel, source_id, license_ in OPENAI_FILES:
        upstream = f"https://raw.githubusercontent.com/openai/math/{OPENAI_COMMIT}/{rel}"
        dest = ORIGINALS / "openai-math" / rel
        fetch(upstream, dest)
        record(source_id, str(dest.relative_to(ROOT)), upstream, f"openai/math@{OPENAI_COMMIT}", license_, rel)

    for arxiv_id, source_id, license_, upstream in ARXIV_FILES:
        dest = ORIGINALS / "arxiv" / f"{arxiv_id}.pdf"
        fetch(upstream, dest)
        record(source_id, str(dest.relative_to(ROOT)), upstream, arxiv_id, license_, f"arXiv:{arxiv_id}")

    for pmcid, source_id, license_, doi in PMC_XML_FILES:
        upstream = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
        dest = ORIGINALS / "open-access" / f"{pmcid}.xml"
        fetch(upstream, dest)
        record(source_id, str(dest.relative_to(ROOT)), upstream, f"{pmcid} / {doi}", license_, f"{pmcid} full-text JATS XML")

    for rel, source_id, license_ in FORMAL_CONJECTURES_FILES:
        upstream = f"https://raw.githubusercontent.com/google-deepmind/formal-conjectures/{FORMAL_CONJECTURES_COMMIT}/{rel}"
        dest = ORIGINALS / "formal-conjectures" / rel
        fetch(upstream, dest)
        record(source_id, str(dest.relative_to(ROOT)), upstream, f"google-deepmind/formal-conjectures@{FORMAL_CONJECTURES_COMMIT}", license_, rel)

    # Write folder-level notices.
    (ORIGINALS / "LICENSE-NOTE.md").write_text(
        "# License note for archived primary sources\n\n"
        "Each upstream item in `originals/` retains its own license. This repository's\n"
        "CC BY 4.0 license applies to the original survey text and data, not to these\n"
        "third-party files. See `../manifest.csv` for the license of each file.\n\n"
        "- `openai-math/` and `anthropic-formal-math/`: Apache License 2.0; the\n"
        "  upstream LICENSE files are included. The Anthropic `vp-vnp/NOTICE` is included.\n"
        "- `arxiv/`: arXiv papers under the licenses marked per row. 2506.13131 is\n"
        "  CC BY-NC-ND 4.0 and is included unmodified for non-commercial research use.\n"
        "- `open-access/`: JATS XML full texts from Europe PMC, all CC BY 4.0.\n\n"
        "Publisher PDFs and web pages without an explicit redistribution license are\n"
        "linked from the bibliography rather than copied here.\n",
        encoding="utf-8",
    )
    records.append({
        "source_id": "anthropic-formal-math",
        "local_path": "source-files/originals/LICENSE-NOTE.md",
        "title": "License note for archived primary sources",
        "upstream_url": "local-original",
        "version_or_commit": "1.0.0",
        "license": "CC-BY-4.0",
        "sha256": sha256(ORIGINALS / "LICENSE-NOTE.md"),
        "bytes": (ORIGINALS / "LICENSE-NOTE.md").stat().st_size,
    })
    records.sort(key=lambda r: r["local_path"])

    # manifest.json
    (ARCHIVE / "manifest.json").write_text(
        json.dumps({"generated_at": "2026-12-26", "cutoff": "2026-12-26", "files": records}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    # manifest.csv
    fields = ["source_id", "local_path", "title", "upstream_url", "version_or_commit", "license", "sha256", "bytes"]
    with (ARCHIVE / "manifest.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(records)
    # checksums
    lines = []
    for r in records:
        if r["upstream_url"] != "local-original":
            lines.append(f'{r["sha256"]}  {r["local_path"]}')
    (ARCHIVE / "checksums.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # coverage report for every bibliography source
    by_source: dict[str, list[dict]] = {}
    for r in records:
        by_source.setdefault(r["source_id"], []).append(r)
    included = [s for s in sources_doc["sources"] if s["id"] in by_source]
    missing = [s for s in sources_doc["sources"] if s["id"] not in by_source]
    out = [
        "# 原始文件覆盖清单（COVERAGE）",
        "",
        "> 由 `scripts/archive_sources.py` 生成。收录对象是**可再分发**的原始文档/代码；未收录的以 `SOURCES.md` 的链接与书目为准。",
        "",
        f"- 书目来源：**{len(sources_doc['sources'])}** 条",
        f"- 至少有一份本地原文归档的来源：**{len(included)}** 条",
        f"- 本地原文文件：**{len(records)}** 份",
        "",
        "## 已归档",
        "",
        "| 来源 ID | 文件数 | 本地文件 |",
        "|---|---:|---|",
    ]
    for s in included:
        files = by_source[s["id"]]
        links = "<br>".join(
            f'[{Path(r["local_path"]).name}]({r["local_path"].removeprefix("source-files/")})'
            for r in files
        )
        out.append(f'| [{s["id"]}](../SOURCES.md#{s["id"]}) | {len(files)} | {links} |')
    out += [
        "",
        "## 仅链接/元数据（未随库复制全文）",
        "",
        "这些来源受出版社版权、网站条款、非开放许可或数据规模限制；该资料库不复制其全文。它们仍在 [SOURCES.md](../SOURCES.md) 中有完整 URL 与用途说明，并在相应核验笔记中提供定位/短引文。",
        "",
        "| 来源 ID | 标题 | 类型 | 原始链接 |",
        "|---|---|---|---|",
    ]
    for s in missing:
        out.append(f'| {s["id"]} | {s["title"].replace("|", "–")} | {s["type"]} | [原文]({s["url"]}) |')
    out.append("")
    (ARCHIVE / "COVERAGE.md").write_text("\n".join(out) + "\n", encoding="utf-8")

    print(f"Archived {len(records)} files from {len(included)} sources; {len(missing)} sources are link-only.")
    print("Wrote source-files/manifest.csv, manifest.json, checksums.sha256, COVERAGE.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
