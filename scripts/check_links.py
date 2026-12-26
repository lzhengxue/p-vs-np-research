#!/usr/bin/env python3
"""Best-effort external link check for data/sources.json.

This is deliberately a warning tool, not a CI gate: many publishers block
automated requests (403/429) or need JavaScript even though pages are valid in
a browser. Results are written to research/verification/link-check.json.
"""

from __future__ import annotations

import concurrent.futures
import json
import ssl
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research/verification/link-check.json"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)


def check(url: str) -> dict:
    started = time.time()
    result = {"url": url, "status": None, "final_url": None, "error": None, "seconds": None}
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=18, context=ssl.create_default_context()) as r:
            result["status"] = r.status
            result["final_url"] = r.geturl()
    except urllib.error.HTTPError as e:
        result["status"] = e.code
        result["final_url"] = e.geturl() if hasattr(e, "geturl") else None
        result["error"] = f"HTTPError: {e.reason}"
    except Exception as e:  # noqa: BLE001 - network diagnostics are the point
        result["error"] = f"{type(e).__name__}: {e}"
    result["seconds"] = round(time.time() - started, 2)
    return result


def main() -> int:
    doc = json.loads((ROOT / "data/sources.json").read_text(encoding="utf-8"))
    urls = sorted({s["url"] for s in doc["sources"]})
    print(f"Checking {len(urls)} unique source URLs (best effort)…")
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(check, urls))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "note": "Best-effort urllib check. 403/429/timeouts do not establish that a page is dead.",
        "results": results,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ok = [r for r in results if r["status"] is not None and 200 <= r["status"] < 400]
    bad = [r for r in results if r not in ok]
    print(f"OK/redirected: {len(ok)}; non-2xx/error: {len(bad)}")
    for r in bad:
        print(f"{r['status'] or 'ERR'} {r['seconds']}s {r['url']} {r['error'] or ''}")
    print(f"Report: {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
