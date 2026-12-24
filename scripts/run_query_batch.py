#!/usr/bin/env python3
"""
Batch runner for on-demand arXiv paper/search and INSPIRE-HEP queries.
Intended for GitHub Actions (.github/workflows/arxiv-query.yml) using pure stdlib.
Reads inputs strictly from environment variables.
"""

from __future__ import annotations

import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ARXIV_ID_RE = re.compile(r"^(?:\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?$")
BASE_DIR = Path(__file__).resolve().parent.parent
FETCH_SCRIPT = BASE_DIR / "scripts" / "fetch_arxiv.py"


def _normalize_id(raw: str) -> str:
    cleaned = raw.strip()
    if cleaned.lower().startswith("arxiv:"):
        cleaned = cleaned[6:].strip()
    return cleaned


def _parse_int(raw: str, default: int, min_val: int, max_val: int) -> int:
    raw = (raw or "").strip()
    if not raw:
        return default
    try:
        val = int(raw)
    except ValueError:
        return default
    return max(min_val, min(max_val, val))


def _split_multi(raw: str, sep: str) -> list[str]:
    return [part.strip() for part in (raw or "").split(sep) if part.strip()]


def _run_fetch(args: list[str], timeout_sec: int = 120) -> subprocess.CompletedProcess[str]:
    cmd = [sys.executable, str(FETCH_SCRIPT), *args]
    return subprocess.run(
        cmd,
        cwd=str(BASE_DIR),
        shell=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout_sec,
    )


def main() -> int:
    out_dir = Path(os.environ.get("OUT_DIR", "/tmp/arxiv-query-out").strip() or "/tmp/arxiv-query-out")
    out_dir.mkdir(parents=True, exist_ok=True)

    paper_ids_raw = os.environ.get("INPUT_PAPER_IDS", "")
    search_raw = os.environ.get("INPUT_SEARCH_QUERY", "")
    inspire_raw = os.environ.get("INPUT_INSPIRE_QUERY", "")
    max_chars = _parse_int(os.environ.get("INPUT_MAX_CHARS", ""), 30000, 1000, 200000)
    max_results = _parse_int(os.environ.get("INPUT_MAX_RESULTS", ""), 15, 1, 50)

    paper_ids = [_normalize_id(p) for p in _split_multi(paper_ids_raw, ",")]
    search_queries = _split_multi(search_raw, "||")
    inspire_queries = _split_multi(inspire_raw, "||")

    manifest: dict = {
        "fetched_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "max_chars": max_chars,
        "max_results": max_results,
        "files": [],
        "papers": [],
        "searches": [],
        "inspires": [],
        "errors": [],
    }

    total_tasks = 0
    failed_tasks = 0

    for pid in paper_ids:
        total_tasks += 1
        if not ARXIV_ID_RE.match(pid):
            err = f"Invalid arXiv ID format: {pid!r}"
            manifest["papers"].append({"id": pid, "status": "error", "error": err})
            manifest["errors"].append({"type": "paper", "id": pid, "error": err})
            failed_tasks += 1
            continue

        safe_id = pid.replace("/", "_")
        fname = f"paper_{safe_id}.json"
        out_path = out_dir / fname
        try:
            proc = _run_fetch(
                ["paper", "--id", pid, "--max-chars", str(max_chars), "--out", str(out_path)]
            )
            if proc.returncode != 0 or not out_path.exists():
                err = (proc.stderr or proc.stdout or f"exit code {proc.returncode}").strip()[:500]
                manifest["papers"].append({"id": pid, "status": "error", "error": err})
                manifest["errors"].append({"type": "paper", "id": pid, "error": err})
                failed_tasks += 1
                continue
            summary = json.loads(proc.stdout) if proc.stdout.strip() else {}
            manifest["files"].append(fname)
            manifest["papers"].append(
                {
                    "id": summary.get("id", pid),
                    "id_with_version": summary.get("id_with_version", pid),
                    "file": fname,
                    "status": "ok",
                    "fulltext_source": summary.get("fulltext_source", ""),
                    "html_status": summary.get("html_status"),
                    "total_chars": summary.get("total_chars", 0),
                    "truncated": summary.get("truncated", False),
                }
            )
        except Exception as exc:
            err = str(exc)[:500]
            manifest["papers"].append({"id": pid, "status": "error", "error": err})
            manifest["errors"].append({"type": "paper", "id": pid, "error": err})
            failed_tasks += 1

    for idx, query in enumerate(search_queries, start=1):
        total_tasks += 1
        fname = f"search_{idx}.json"
        out_path = out_dir / fname
        try:
            proc = _run_fetch(
                ["search", "--query", query, "--max", str(max_results), "--out", str(out_path)]
            )
            if proc.returncode != 0 or not out_path.exists():
                err = (proc.stderr or proc.stdout or f"exit code {proc.returncode}").strip()[:500]
                manifest["searches"].append({"index": idx, "query": query, "status": "error", "error": err})
                manifest["errors"].append({"type": "search", "index": idx, "query": query, "error": err})
                failed_tasks += 1
                continue
            data = json.loads(out_path.read_text(encoding="utf-8"))
            manifest["files"].append(fname)
            manifest["searches"].append(
                {
                    "index": idx,
                    "query": query,
                    "file": fname,
                    "status": "ok",
                    "count": data.get("count", 0),
                }
            )
        except Exception as exc:
            err = str(exc)[:500]
            manifest["searches"].append({"index": idx, "query": query, "status": "error", "error": err})
            manifest["errors"].append({"type": "search", "index": idx, "query": query, "error": err})
            failed_tasks += 1

    for idx, query in enumerate(inspire_queries, start=1):
        total_tasks += 1
        fname = f"inspire_{idx}.json"
        out_path = out_dir / fname
        try:
            proc = _run_fetch(
                ["inspire", "--query", query, "--max", str(max_results), "--out", str(out_path)]
            )
            if proc.returncode != 0 or not out_path.exists():
                err = (proc.stderr or proc.stdout or f"exit code {proc.returncode}").strip()[:500]
                manifest["inspires"].append({"index": idx, "query": query, "status": "error", "error": err})
                manifest["errors"].append({"type": "inspire", "index": idx, "query": query, "error": err})
                failed_tasks += 1
                continue
            data = json.loads(out_path.read_text(encoding="utf-8"))
            manifest["files"].append(fname)
            manifest["inspires"].append(
                {
                    "index": idx,
                    "query": query,
                    "file": fname,
                    "status": "ok",
                    "count": data.get("count", 0),
                }
            )
        except Exception as exc:
            err = str(exc)[:500]
            manifest["inspires"].append({"index": idx, "query": query, "status": "error", "error": err})
            manifest["errors"].append({"type": "inspire", "index": idx, "query": query, "error": err})
            failed_tasks += 1

    manifest_path = out_dir / "query_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))

    if total_tasks > 0 and failed_tasks == total_tasks:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
