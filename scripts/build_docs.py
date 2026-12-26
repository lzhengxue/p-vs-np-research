#!/usr/bin/env python3
"""Build SOURCES.md, TIMELINE.md and data/timeline.csv from the JSON source of truth.

Run from any directory:
    python3 scripts/build_docs.py
No third-party dependencies are required.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
def load(path: Path):
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"VALIDATION ERROR: {message}")


def validate(sources_doc: dict, timeline_doc: dict) -> None:
    sources = sources_doc["sources"]
    sections = sources_doc["sections"]
    section_ids = {s["id"] for s in sections}
    require(len(section_ids) == len(sections), "duplicate source section ids")

    ids = [s["id"] for s in sources]
    require(len(ids) == len(set(ids)), "duplicate source ids")
    require(all(re.fullmatch(r"[a-z0-9][a-z0-9-]*", i) for i in ids), "source ids must be kebab-case")

    for s in sources:
        for field in ("id", "section", "sort", "authors", "year", "title", "venue", "type", "url"):
            require(field in s and str(s[field]).strip(), f"source {s.get('id')} missing {field}")
        require(s["section"] in section_ids, f"unknown section for {s['id']}")
        require(re.fullmatch(r"\d{4}(-\d{2}-\d{2})?", s["sort"]) is not None, f"bad source sort date {s['id']}: {s['sort']}")
        require(s["url"].startswith(("https://", "http://")), f"bad source URL {s['id']}: {s['url']}")

    eras = timeline_doc["eras"]
    era_ids = [e["id"] for e in eras]
    require(len(era_ids) == len(set(era_ids)), "duplicate era ids")

    events = timeline_doc["events"]
    event_ids = [e["id"] for e in events]
    require(len(event_ids) == len(set(event_ids)), "duplicate event ids")

    source_set = set(ids)
    for e in events:
        for field in ("id", "sort", "date", "era", "title", "summary", "sources"):
            require(field in e and e[field] not in (None, "", []), f"event {e.get('id')} missing {field}")
        require(re.fullmatch(r"\d{4}-\d{2}-\d{2}", e["sort"]) is not None, f"bad event sort date {e['id']}: {e['sort']}")
        require(e["era"] in era_ids, f"event {e['id']} has unknown era {e['era']}")
        for source_id in e["sources"]:
            require(source_id in source_set, f"event {e['id']} references unknown source {source_id}")


def build_sources(sources_doc: dict) -> str:
    sections = sources_doc["sections"]
    sources = sources_doc["sources"]
    archived: dict[str, list[dict]] = {}
    manifest_path = ROOT / "source-files/manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for item in manifest["files"]:
            archived.setdefault(item["source_id"], []).append(item)
    out: list[str] = [
        "# 来源库（SOURCES）",
        "",
        "> 检索截止：**2026-12-26（Asia/Shanghai）**。每条列出作者、题名、出处、链接与说明；部分来源附有本地原文/代码。",
        ">",
        "> 已取得再分发许可的原始论文/仓库文件见 [source-files/README.md](source-files/README.md)；覆盖情况见 [source-files/COVERAGE.md](source-files/COVERAGE.md)。",
        "",
        "## 来源索引",
        "",
    ]
    for sec in sections:
        out.append(f"- **{sec['id']}. {sec['title']}** — {sum(1 for s in sources if s['section'] == sec['id'])} 条")
    out += ["", "---", ""]
    for sec in sections:
        out += [f"## {sec['id']}. {sec['title']}", ""]
        group = sorted((s for s in sources if s["section"] == sec["id"]), key=lambda s: (s["sort"], s["id"]))
        for s in group:
            out.append(
                f"- <a id=\"{s['id']}\"></a> **{s['id']}** — {s['authors']} ({s['year']}). "
                f"*{s['title']}*. {s['venue']}. [链接]({s['url']}). "
                f"[{s['type']}]"
            )
            if s.get("note"):
                out.append(f"  - 注：{s['note']}")
            local_files = archived.get(s["id"], [])
            if local_files:
                links = " · ".join(
                    f"[{Path(f['local_path']).name}]({f['local_path']})"
                    for f in sorted(local_files, key=lambda x: x["local_path"])
                )
                out.append(f"  - 本地原文/代码：{links}")
        out += [""]
    out += [
        "---",
        "",
        "## 说明",
        "",
        "- 链接为公开访问入口；2026 年的部分材料仍在修订。公开版本与复核记录见 [EVIDENCE.md](EVIDENCE.md)。",
        "- 来源类型已列在每条书目末尾；完整版本、commit、许可与 SHA-256 见 [source-files/manifest.csv](source-files/manifest.csv)。",
        "",
    ]
    return "\n".join(out)


def build_timeline(timeline_doc: dict, sources_doc: dict) -> str:
    eras = timeline_doc["eras"]
    events = timeline_doc["events"]
    out: list[str] = [
        "# P vs NP 研究时间轴（TIMELINE）",
        "",
        "> 截止：**2026-12-26（Asia/Shanghai）**。机器可读版本：[timeline.json](data/timeline.json) 与 [timeline.csv](data/timeline.csv)。",
        "> ",
        "> 日期、条目与来源按公开论文、会议、仓库提交或公告记录；同一日期的时区差异见条目文字。",
        "",
        "公开版本与复核记录见 [EVIDENCE.md](EVIDENCE.md)；出处见 [SOURCES.md](SOURCES.md)。",
        "",
        "## 统计",
        "",
        f"- 事件：**{len(events)}** 条",
        f"- 年代分组：**{len(eras)}** 组",
        f"- 来源：**{len(sources_doc['sources'])}** 条",
        "",
        "---",
        "",
    ]
    for era in eras:
        out += [f"## {era['title']}", ""]
        group = sorted((e for e in events if e["era"] == era["id"]), key=lambda e: (e["sort"], e["id"]))
        if not group:
            out += ["_（暂无条目）_", ""]
            continue
        for e in group:
            out += [
                f"<a id=\"{e['id'].lower()}\"></a>",
                f"### {e['id']} · {e['date']} · {e['title']}",
                "",
                e["summary"],
                "",
                "来源：" + " · ".join(f"[{sid}](SOURCES.md#{sid})" for sid in e["sources"]),
                "",
            ]
    out += [
        "---",
        "",
        "## 数据文件",
        "",
        "本页由 [data/timeline.json](data/timeline.json) 与 [data/sources.json](data/sources.json) 生成；CSV 版本见 [data/timeline.csv](data/timeline.csv)。",
        "",
    ]
    return "\n".join(out)


def write_csv(timeline_doc: dict, path: Path) -> None:
    fields = [
        "id",
        "sort",
        "date",
        "era",
        "title",
        "summary",
        "sources",
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for e in sorted(timeline_doc["events"], key=lambda x: (x["sort"], x["id"])):
            row = {k: e[k] for k in fields if k != "sources"}
            row["sources"] = ";".join(e["sources"])
            writer.writerow(row)


def main() -> int:
    sources_doc = load(DATA / "sources.json")
    timeline_doc = load(DATA / "timeline.json")
    validate(sources_doc, timeline_doc)

    sources_md = build_sources(sources_doc)
    timeline_md = build_timeline(timeline_doc, sources_doc)
    (ROOT / "SOURCES.md").write_text(sources_md + "\n", encoding="utf-8")
    (ROOT / "TIMELINE.md").write_text(timeline_md + "\n", encoding="utf-8")
    write_csv(timeline_doc, DATA / "timeline.csv")

    print(f"Built SOURCES.md ({len(sources_doc['sources'])} sources)")
    print(f"Built TIMELINE.md ({len(timeline_doc['events'])} events)")
    print(f"Built data/timeline.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
