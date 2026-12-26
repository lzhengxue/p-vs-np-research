#!/usr/bin/env python3
"""Lightweight structural and link validation for this repository.

Checks:
- canonical JSON integrity (unique ids and source references);
- generated docs / CSV exist and event counts agree;
- internal Markdown links point to existing files and local anchors;
- source citations use real SOURCES.md anchors;
- required deliverables exist and unfinished placeholder markers are absent.

External links are not fetched here; do that separately with scripts/check_links.py.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "REPORT.md",
    "KEY-FINDINGS.md",
    "EVIDENCE.md",
    "TIMELINE.md",
    "SOURCES.md",
    "GLOSSARY.md",
    "CITATION.cff",
    "CHANGELOG.md",
    "LICENSE",
    "LICENSE-CODE",
    "data/timeline.json",
    "data/sources.json",
    "data/timeline.csv",
    "research/README.md",
    "source-files/README.md",
    "source-files/COVERAGE.md",
    "source-files/manifest.csv",
    "source-files/manifest.json",
    "source-files/checksums.sha256",
    "source-files/excerpts/KEY-QUOTES.md",
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def strip_inline_markdown(text: str) -> str:
    # A small subset sufficient for this repository's headings.
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("__", "").replace("*", "")
    return text.strip()


def heading_anchors(md: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for line in md.splitlines():
        # Explicit HTML anchors used in generated docs.
        for a in re.findall(r'<a\s+id="([^"]+)"', line):
            anchors.add(a)
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if not m:
            continue
        raw = strip_inline_markdown(m.group(1)).lower()
        # Close approximation of GitHub's heading slugger for our headings.
        slug = "".join(
            ch
            for ch in raw
            if ch in "- " or not unicodedata.category(ch).startswith(("P", "S"))
        )
        slug = slug.replace(" ", "-")
        n = counts.get(slug, 0)
        counts[slug] = n + 1
        anchors.add(slug if n == 0 else f"{slug}-{n}")
    return anchors


def check_internal_links(path: Path, anchors_by_file: dict[str, set[str]]) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    # Markdown inline links. Ignore images and absolute URLs.
    for label, target in re.findall(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", text):
        target = target.strip().strip("<>")
        if not target or target.startswith(("http://", "https://", "mailto:", "ftp:")):
            continue
        split = urlsplit(target)
        if split.scheme:
            continue
        if target.startswith("#"):
            dest_str = str(path.relative_to(ROOT))
            fragment = unquote(split.fragment)
        else:
            dest = (path.parent / unquote(split.path)).resolve()
            if not dest.exists():
                errors.append(f"{path.relative_to(ROOT)}: missing link target {target}")
                continue
            if dest.is_dir():
                continue
            if not dest.is_file():
                errors.append(f"{path.relative_to(ROOT)}: target is not a file {target}")
                continue
            try:
                dest_str = str(dest.relative_to(ROOT))
            except ValueError:
                errors.append(f"{path.relative_to(ROOT)}: target escapes repo {target}")
                continue
            fragment = unquote(split.fragment)
        if fragment:
            if dest_str.endswith(".md"):
                if fragment not in anchors_by_file.get(dest_str, set()):
                    errors.append(f"{path.relative_to(ROOT)}: missing anchor {target}")
            # Anchors into non-markdown are not used in this repo.
            elif dest_str not in ("README.md",) and not dest_str.endswith(".md"):
                errors.append(f"{path.relative_to(ROOT)}: fragment on non-Markdown {target}")
    return errors


def main() -> int:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"required deliverable missing: {rel}")

    try:
        src = json.loads((ROOT / "data/sources.json").read_text(encoding="utf-8"))
        tl = json.loads((ROOT / "data/timeline.json").read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"cannot parse canonical JSON: {exc}")

    sources = src["sources"]
    events = tl["events"]
    sids = [s["id"] for s in sources]
    tids = [e["id"] for e in events]
    if len(sids) != len(set(sids)):
        errors.append("duplicate source ids")
    if len(tids) != len(set(tids)):
        errors.append("duplicate timeline ids")
    for e in events:
        for sid in e.get("sources", []):
            if sid not in set(sids):
                errors.append(f"{e.get('id')} references missing source {sid}")

    # CSV and Markdown counts / sync checks.
    csv_path = ROOT / "data/timeline.csv"
    if csv_path.exists():
        with csv_path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if len(rows) != len(events):
            errors.append(f"CSV has {len(rows)} rows but timeline has {len(events)} events")
        if [r["id"] for r in rows] != [e["id"] for e in sorted(events, key=lambda x: (x["sort"], x["id"]))]:
            errors.append("CSV event ids/order do not match sorted timeline")
    timeline_md = (ROOT / "TIMELINE.md").read_text(encoding="utf-8") if (ROOT / "TIMELINE.md").exists() else ""
    for e in events:
        if f'<a id="{e["id"].lower()}"></a>' not in timeline_md:
            errors.append(f"TIMELINE.md missing anchor for {e['id']}")
    if f"事件：**{len(events)}** 条" not in timeline_md:
        errors.append("TIMELINE.md event count differs from JSON")

    # Collect anchors from every root Markdown file and stream/README docs.
    md_files = sorted((ROOT).glob("*.md")) + [
        ROOT / "research/README.md",
        ROOT / "source-files/README.md",
        ROOT / "source-files/COVERAGE.md",
        ROOT / "source-files/excerpts/KEY-QUOTES.md",
    ]
    anchors_by_file: dict[str, set[str]] = {}
    for p in md_files:
        if not p.is_file():
            continue
        anchors_by_file[str(p.relative_to(ROOT))] = heading_anchors(p.read_text(encoding="utf-8"))

    for p in md_files:
        if p.is_file():
            errors.extend(check_internal_links(p, anchors_by_file))

    # Validate the source archive manifest: every local file exists and hashes match.
    manifest_path = ROOT / "source-files/manifest.json"
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            records = manifest["files"]
            for r in records:
                local = ROOT / r["local_path"]
                if not local.is_file():
                    errors.append(f"manifest file missing: {r['local_path']}")
                    continue
                actual = hashlib.sha256(local.read_bytes()).hexdigest()
                if actual != r["sha256"]:
                    errors.append(f"manifest hash mismatch: {r['local_path']}")
                if r["source_id"] not in set(sids):
                    errors.append(f"manifest source_id missing: {r['source_id']}")
            print(f"Archive manifest: {len(records)} files, hashes verified")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"manifest validation failed: {exc}")

    # Citation anchors and source coverage.
    root_text = "\n".join(
        (ROOT / name).read_text(encoding="utf-8")
        for name in ("README.md", "REPORT.md", "KEY-FINDINGS.md", "EVIDENCE.md", "TIMELINE.md")
        if (ROOT / name).exists()
    )
    cited = set(re.findall(r"SOURCES\.md#([a-z0-9][a-z0-9-]*)", root_text))
    unknown = cited - set(sids)
    if unknown:
        errors.append(f"unknown SOURCES anchors cited in top-level docs: {sorted(unknown)}")
    unused = set(sids) - cited
    if unused:
        # Not fatal: a source can be bibliography-only. Report as a warning.
        print(f"WARN: {len(unused)} sources are not cited by a top-level doc: {sorted(unused)}")

    # Placeholder markers that should never ship.
    for p in md_files:
        if p.is_file():
            txt = p.read_text(encoding="utf-8")
            for marker in ("PRIOR-ART-SUMMARY", "待整合既有项目", "TODO_PLACEHOLDER"):
                if marker in txt:
                    errors.append(f"unfinished placeholder {marker!r} in {p.relative_to(ROOT)}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        print(f"\n{len(errors)} validation error(s)")
        return 1

    print(f"OK: {len(sources)} source records; {len(events)} timeline events; {len(md_files)} Markdown files checked")
    print(f"OK: {len(cited)} distinct source anchors cited by top-level docs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
