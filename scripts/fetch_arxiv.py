#!/usr/bin/env python3
"""
Pure-stdlib arXiv & INSPIRE-HEP helper for E:/arxiv-hep-idea and cloud VMs.
Subcommands: new, recent, batch-meta, paper, search, inspire, filter-cache.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ALLOWED_HOSTS = {"arxiv.org", "export.arxiv.org", "inspirehep.net"}
ALLOWED_CATS = {"hep-ph", "hep-ex", "hep-th", "hep-lat"}
ARXIV_ID_RE = re.compile(r"^(?:\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?$")
ARXIV_ID_EXTRACT_RE = re.compile(r"arXiv:((?:\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?)")
SUBJECT_CODE_RE = re.compile(r"\(([a-z-]+(?:\.[A-Z]{2})?)\)")
VERSION_RE = re.compile(r"^(.*?)(v\d+)$")
DATE_TEXT_RE = re.compile(
    r"(?:Mon(?:day)?|Tue(?:sday)?|Wed(?:nesday)?|Thu(?:rsday)?|Fri(?:day)?|Sat(?:urday)?|Sun(?:day)?),\s+(\d{1,2}\s+[A-Za-z]{3,9}\s+\d{4})"
)

USER_AGENT = "Antigravity-ArXiv-HEP-Helper/1.0 (+https://arxiv.org/help/api)"
BASE_DIR = Path(__file__).resolve().parent.parent
ATOM_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}

_LAST_HOST_REQUEST: dict[str, float] = {}
_HOST_MIN_DELAY = {
    "arxiv.org": 1.5,
    "export.arxiv.org": 3.0,
    "inspirehep.net": 1.0,
}


def _default_cache_path(filename: str) -> str:
    candidate = BASE_DIR / "cache"
    try:
        if candidate.exists():
            writable = os.access(candidate, os.W_OK)
        else:
            writable = os.access(BASE_DIR, os.W_OK)
    except OSError:
        writable = False
    if writable:
        return (candidate / filename).as_posix()
    return (Path(tempfile.gettempdir()) / "arxiv-hep-idea-cache" / filename).as_posix()


def _clean_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def _split_version(arxiv_id: str) -> tuple[str, str | None]:
    m = VERSION_RE.match(arxiv_id.strip())
    if m:
        return m.group(1), m.group(2)
    return arxiv_id.strip(), None


def _parse_listing_date(raw: str) -> str | None:
    m = DATE_TEXT_RE.search(raw or "")
    if not m:
        return None
    for fmt in ("%d %b %Y", "%d %B %Y"):
        try:
            return dt.datetime.strptime(m.group(1), fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def _validate_cats(raw_cats: str) -> list[str]:
    cats = [c.strip() for c in raw_cats.split(",") if c.strip()]
    if not cats:
        raise ValueError("No categories specified.")
    invalid = [c for c in cats if c not in ALLOWED_CATS]
    if invalid:
        raise ValueError(f"Unsupported categories: {invalid}. Allowed: {sorted(ALLOWED_CATS)}")
    return cats


def _validate_arxiv_id(arxiv_id: str) -> str:
    cleaned = arxiv_id.strip()
    if cleaned.lower().startswith("arxiv:"):
        cleaned = cleaned[6:].strip()
    if not ARXIV_ID_RE.match(cleaned):
        raise ValueError(f"Invalid arXiv ID format: {arxiv_id!r}")
    return cleaned


def _http_get(url: str, timeout: int = 30, accept: str | None = None) -> tuple[int, str, str]:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.netloc not in ALLOWED_HOSTS:
        raise ValueError(f"Blocked URL outside allowlist: {url}")

    min_delay = _HOST_MIN_DELAY.get(parsed.netloc, 1.5)
    last_ts = _LAST_HOST_REQUEST.get(parsed.netloc, 0.0)
    wait_for = min_delay - (time.monotonic() - last_ts)
    if wait_for > 0:
        time.sleep(wait_for)

    headers = {"User-Agent": USER_AGENT}
    if accept:
        headers["Accept"] = accept

    last_err: Exception | None = None
    for attempt in range(3):
        req = urllib.request.Request(url, headers=headers, method="GET")
        _LAST_HOST_REQUEST[parsed.netloc] = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                charset = resp.headers.get_content_charset() or "utf-8"
                raw_bytes = resp.read()
                text = raw_bytes.decode(charset, errors="replace")
                return resp.status, text, resp.geturl()
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code in {429, 500, 502, 503, 504} and attempt < 2:
                time.sleep(2.0 * (2**attempt))
                continue
            body_preview = ""
            try:
                body_preview = exc.read(512).decode("utf-8", errors="replace")
            except Exception:
                pass
            raise RuntimeError(f"HTTP {exc.code} for {url}: {body_preview[:200]}") from exc
        except urllib.error.URLError as exc:
            last_err = exc
            if isinstance(exc.reason, socket.gaierror):
                if attempt < 1:
                    time.sleep(0.5)
                    continue
                raise RuntimeError(f"DNS/Network error for {url}: {exc.reason}") from exc
            if attempt < 2:
                time.sleep(2.0 * (2**attempt))
                continue
            raise RuntimeError(f"Network error for {url}: {exc.reason}") from exc
    raise RuntimeError(f"Failed to fetch {url}: {last_err}")


def _check_captcha_or_block(html_text: str, url: str) -> None:
    lower = html_text[:15000].lower()
    markers = ("captcha", "verify you are human", "recaptcha", "cf-turnstile", "hcaptcha")
    if any(m in lower for m in markers) and "<dl" not in lower:
        raise RuntimeError(f"Anti-bot or CAPTCHA challenge detected at {url}")


class ArxivListingParser(HTMLParser):
    """Sequential HTMLParser for arXiv /list/<cat>/new and /list/<cat>/recent pages."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.h3_headers: list[str] = []
        self.entries: list[dict] = []

        self._in_h3 = False
        self._h3_buf: list[str] = []
        self._current_section_raw = ""
        self._current_bucket = "unknown"
        self._current_date_raw = ""
        self._current_date_iso: str | None = None

        self._in_dt = False
        self._dt_buf: list[str] = []
        self._dt_links: list[str] = []
        self._pending_dt: dict | None = None

        self._in_dd = False
        self._dd_cur: dict | None = None
        self._div_depth = 0
        self._active_div: str | None = None
        self._active_div_depth = 0
        self._field_buf: list[str] = []
        self._in_author_a = False
        self._author_buf: list[str] = []
        self._in_abstract_p = False
        self._abstract_buf: list[str] = []
        self._in_descriptor = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        cls = (attr_map.get("class") or "").split()

        if tag == "h3":
            self._in_h3 = True
            self._h3_buf = []
            return

        if tag == "dt":
            self._in_dt = True
            self._dt_buf = []
            self._dt_links = []
            return

        if self._in_dt and tag == "a" and attr_map.get("href"):
            self._dt_links.append(attr_map["href"])
            return

        if tag == "dd":
            self._in_dd = True
            self._div_depth = 0
            self._active_div = None
            self._active_div_depth = 0
            self._dd_cur = {
                "title": "",
                "authors": [],
                "comments": "",
                "subjects_raw": "",
                "abstract": "",
            }
            return

        if not self._in_dd or self._dd_cur is None:
            return

        if tag == "div":
            self._div_depth += 1
            for key in ("list-title", "list-authors", "list-comments", "list-subjects"):
                if key in cls:
                    self._active_div = key
                    self._active_div_depth = self._div_depth
                    self._field_buf = []
                    break
        elif tag == "span" and "descriptor" in cls and self._active_div:
            self._in_descriptor = True
        elif tag == "a" and self._active_div == "list-authors":
            self._in_author_a = True
            self._author_buf = []
        elif tag == "p" and "mathjax" in cls:
            self._in_abstract_p = True
            self._abstract_buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "h3" and self._in_h3:
            self._in_h3 = False
            h3_text = _clean_ws("".join(self._h3_buf))
            self.h3_headers.append(h3_text)
            self._current_section_raw = h3_text
            low = h3_text.lower()
            parsed_date = _parse_listing_date(h3_text)
            if parsed_date:
                self._current_date_iso = parsed_date
                self._current_date_raw = h3_text
            if "new submission" in low:
                self._current_bucket = "new"
            elif "cross-list" in low or "cross list" in low or "cross submission" in low:
                self._current_bucket = "cross"
            elif "replacement" in low:
                self._current_bucket = "replace"
            return

        if tag == "dt" and self._in_dt:
            self._in_dt = False
            dt_text = _clean_ws("".join(self._dt_buf))
            id_match = ARXIV_ID_EXTRACT_RE.search(dt_text)
            arxiv_id_ver = id_match.group(1) if id_match else ""
            if not arxiv_id_ver:
                for href in self._dt_links:
                    m = re.search(r"/abs/([^/?#]+)", href)
                    if m:
                        arxiv_id_ver = m.group(1)
                        break
            base_id, version = _split_version(arxiv_id_ver)
            has_html = any("/html/" in href for href in self._dt_links)
            self._pending_dt = {
                "id": base_id,
                "id_with_version": arxiv_id_ver,
                "version": version or "v1",
                "bucket": self._current_bucket,
                "section_header": self._current_section_raw,
                "announcement_date": self._current_date_iso,
                "is_cross_tag": "[cross-list]" in dt_text.lower(),
                "has_html_link": has_html,
            }
            return

        if not self._in_dd or self._dd_cur is None:
            return

        if tag == "span" and self._in_descriptor:
            self._in_descriptor = False
            return

        if tag == "a" and self._in_author_a:
            self._in_author_a = False
            name = _clean_ws("".join(self._author_buf))
            if name:
                self._dd_cur["authors"].append(name)
            return

        if tag == "p" and self._in_abstract_p:
            self._in_abstract_p = False
            self._dd_cur["abstract"] = _clean_ws("".join(self._abstract_buf))
            return

        if tag == "div":
            if self._active_div and self._div_depth == self._active_div_depth:
                val = _clean_ws("".join(self._field_buf))
                if self._active_div == "list-title":
                    self._dd_cur["title"] = re.sub(r"^Title:\s*", "", val)
                elif self._active_div == "list-comments":
                    self._dd_cur["comments"] = re.sub(r"^Comments:\s*", "", val)
                elif self._active_div == "list-subjects":
                    self._dd_cur["subjects_raw"] = re.sub(r"^Subjects:\s*", "", val)
                self._active_div = None
                self._active_div_depth = 0
            self._div_depth = max(0, self._div_depth - 1)
            return

        if tag == "dd":
            self._in_dd = False
            dt_info = self._pending_dt or {}
            self._pending_dt = None
            dd_info = self._dd_cur
            self._dd_cur = None

            base_id = dt_info.get("id", "")
            if not base_id:
                return
            subjects_raw = dd_info["subjects_raw"]
            subject_codes = SUBJECT_CODE_RE.findall(subjects_raw)
            primary_subject = subject_codes[0] if subject_codes else ""
            id_ver = dt_info.get("id_with_version") or base_id

            entry = {
                "id": base_id,
                "id_with_version": id_ver,
                "version": dt_info.get("version"),
                "bucket": dt_info.get("bucket", "unknown"),
                "announcement_date": dt_info.get("announcement_date"),
                "is_cross_tag": dt_info.get("is_cross_tag", False),
                "title": dd_info["title"],
                "authors": dd_info["authors"],
                "comments": dd_info["comments"],
                "primary_subject": primary_subject,
                "subjects": subject_codes,
                "subjects_raw": subjects_raw,
                "abstract": dd_info["abstract"],
                "abs_url": f"https://arxiv.org/abs/{base_id}",
                "html_url": f"https://arxiv.org/html/{id_ver}",
                "pdf_url": f"https://arxiv.org/pdf/{id_ver}",
            }
            self.entries.append(entry)

    def handle_data(self, data: str) -> None:
        if self._in_h3:
            self._h3_buf.append(data)
        elif self._in_dt:
            self._dt_buf.append(data)
        elif self._in_dd:
            if self._in_abstract_p:
                self._abstract_buf.append(data)
            elif self._in_author_a:
                self._author_buf.append(data)
            elif self._active_div and not self._in_descriptor:
                self._field_buf.append(data)


class HtmlArticleTextParser(HTMLParser):
    """Extract readable plain text from arXiv HTML papers."""

    SKIP_TAGS = {"script", "style", "nav", "header", "footer", "svg", "noscript"}
    BLOCK_TAGS = {
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "p",
        "li",
        "section",
        "article",
        "blockquote",
        "figcaption",
        "tr",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in self.SKIP_TAGS:
            self._skip_depth += 1
            return
        if self._skip_depth > 0:
            return
        if tag in {"h1", "h2", "h3", "h4"}:
            self._chunks.append("\n\n## ")
        elif tag in self.BLOCK_TAGS or tag == "br":
            self._chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in self.SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
            return
        if self._skip_depth > 0:
            return
        if tag in self.BLOCK_TAGS:
            self._chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self._chunks.append(data)

    def get_text(self) -> str:
        raw = html.unescape("".join(self._chunks))
        lines = [_clean_ws(line) for line in raw.splitlines()]
        out: list[str] = []
        blank = False
        for line in lines:
            if not line:
                if not blank and out:
                    out.append("")
                blank = True
            else:
                out.append(line)
                blank = False
        return "\n".join(out).strip()


def _parse_atom_entries(xml_text: str) -> list[dict]:
    root = ET.fromstring(xml_text)
    items: list[dict] = []
    for entry in root.findall("atom:entry", ATOM_NS):
        raw_id = _clean_ws(entry.findtext("atom:id", "", ATOM_NS))
        m = re.search(r"/abs/(.+)$", raw_id)
        id_ver = m.group(1) if m else raw_id
        base_id, version = _split_version(id_ver)

        title = _clean_ws(entry.findtext("atom:title", "", ATOM_NS))
        summary = _clean_ws(entry.findtext("atom:summary", "", ATOM_NS))
        published = _clean_ws(entry.findtext("atom:published", "", ATOM_NS))
        updated = _clean_ws(entry.findtext("atom:updated", "", ATOM_NS))
        comment = _clean_ws(entry.findtext("arxiv:comment", "", ATOM_NS))
        doi = _clean_ws(entry.findtext("arxiv:doi", "", ATOM_NS))
        prim_el = entry.find("arxiv:primary_category", ATOM_NS)
        primary_category = prim_el.attrib.get("term", "") if prim_el is not None else ""
        categories = [
            c.attrib.get("term", "")
            for c in entry.findall("atom:category", ATOM_NS)
            if c.attrib.get("term")
        ]
        authors = [
            _clean_ws(a.findtext("atom:name", "", ATOM_NS))
            for a in entry.findall("atom:author", ATOM_NS)
        ]
        items.append(
            {
                "id": base_id,
                "id_with_version": id_ver,
                "version": version or "v1",
                "title": title,
                "authors": [a for a in authors if a],
                "published": published,
                "updated": updated,
                "primary_category": primary_category,
                "categories": categories,
                "comment": comment,
                "doi": doi,
                "summary": summary,
                "abs_url": f"https://arxiv.org/abs/{base_id}",
                "html_url": f"https://arxiv.org/html/{id_ver}",
            }
        )
    return items


def _save_json(path_str: str | None, data: dict | list) -> None:
    if not path_str:
        return
    out_path = Path(path_str)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _gha_fallback_allowed() -> bool:
    if os.environ.get("GITHUB_ACTIONS", "").lower() == "true":
        return False
    if os.environ.get("ARXIV_NO_GHA_FALLBACK", "").strip().lower() in {"1", "true", "yes"}:
        return False
    return bool(shutil.which("gh") and shutil.which("git"))


def _gha_force_fallback() -> bool:
    if not _gha_fallback_allowed():
        return False
    return os.environ.get("ARXIV_FORCE_GHA_FALLBACK", "").strip().lower() in {"1", "true", "yes"}


def _is_network_error_msg(msg: str) -> bool:
    low = (msg or "").lower()
    markers = (
        "network error",
        "name or service not known",
        "temporary failure in name resolution",
        "nodename nor servname",
        "gaierror",
    )
    return any(m in low for m in markers)


def _ensure_fresh_feed(out_dir: Path, days: int = 5, max_age_hours: float = 3.0) -> tuple[dict, list[str]]:
    filenames = ["latest_new.json", "latest_recent.json", "manifest.json"]
    try:
        extracted = _extract_branch_json_files("arxiv-feed", out_dir, filenames)
        manifest_path = out_dir / "manifest.json"
        new_path = out_dir / "latest_new.json"
        rec_path = out_dir / "latest_recent.json"
        if manifest_path.exists() and new_path.exists() and rec_path.exists():
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            fetched = _parse_iso_utc(str(manifest.get("fetched_at_utc", "")))
            age_ok = (
                fetched is not None
                and (dt.datetime.now(dt.timezone.utc) - fetched).total_seconds() <= max_age_hours * 3600.0
            )
            if (
                age_ok
                and manifest.get("new_exit_code") == 0
                and manifest.get("recent_exit_code") == 0
                and not manifest.get("new_errors")
                and int(manifest.get("days_requested") or 0) >= days
            ):
                return manifest, extracted
    except Exception:
        pass

    _dispatch_and_wait_workflow("arxiv-feed.yml", {"days": str(days)}, timeout_sec=180)
    extracted = _extract_branch_json_files("arxiv-feed", out_dir, filenames)
    manifest_path = out_dir / "manifest.json"
    if not manifest_path.exists():
        raise RuntimeError(f"manifest.json was not found on origin/arxiv-feed after refresh (extracted: {extracted})")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    return manifest, extracted


def _fetch_single_query_via_gha(fields: dict[str, str], expected_filename: str, timeout_sec: int = 240) -> dict:
    tmp_dir = Path(tempfile.mkdtemp(prefix="arxiv-query-auto-"))
    try:
        _dispatch_and_wait_workflow("arxiv-query.yml", fields, timeout_sec=timeout_sec)
        _extract_branch_json_files("arxiv-queries", tmp_dir, filenames=None)
        target_path = tmp_dir / expected_filename
        if not target_path.exists():
            manifest_path = tmp_dir / "query_manifest.json"
            err_detail = manifest_path.read_text(encoding="utf-8") if manifest_path.exists() else "missing result JSON"
            raise RuntimeError(
                f"GitHub Actions bridge did not return {expected_filename}: {err_detail[:500]}"
            )
        return json.loads(target_path.read_text(encoding="utf-8"))
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def cmd_new(args: argparse.Namespace) -> int:
    cats = _validate_cats(args.cats)
    bucket_rank = {"new": 0, "cross": 1, "replace": 2, "unknown": 3}

    per_category: dict[str, dict] = {}
    dedup: dict[str, dict] = {}
    errors: list[dict] = []
    forced = _gha_force_fallback()

    if not forced:
        for cat in cats:
            url = f"https://arxiv.org/list/{cat}/new"
            try:
                status, body, final_url = _http_get(url)
                _check_captcha_or_block(body, final_url)
                parser = ArxivListingParser()
                parser.feed(body)
                parser.close()

                ann_date = None
                ann_header = ""
                for h in parser.h3_headers:
                    if "showing new listings for" in h.lower():
                        ann_header = h
                        ann_date = _parse_listing_date(h)
                        break
                if ann_date is None and parser.entries:
                    ann_date = parser.entries[0].get("announcement_date")

                if "<dt" in body.lower() and not parser.entries:
                    err_msg = f"HTTP {status} returned <dt> tags for {cat}/new but parsed 0 entries (possible HTML layout change)."
                    per_category[cat] = {
                        "status": "parse_error",
                        "url": url,
                        "announcement_date": ann_date,
                        "announcement_header": ann_header,
                        "counts": {"new": 0, "cross": 0, "replace": 0, "total": 0},
                        "error": err_msg,
                    }
                    errors.append({"category": cat, "error": err_msg})
                    continue

                counts = {"new": 0, "cross": 0, "replace": 0}
                for item in parser.entries:
                    b = item["bucket"]
                    if b in counts:
                        counts[b] += 1
                    pid = item["id"]
                    seen_rec = {"category": cat, "bucket": b}
                    if pid not in dedup:
                        item_copy = dict(item)
                        item_copy["seen_in"] = [seen_rec]
                        dedup[pid] = item_copy
                    else:
                        dedup[pid]["seen_in"].append(seen_rec)
                        if bucket_rank.get(b, 9) < bucket_rank.get(dedup[pid]["bucket"], 9):
                            dedup[pid]["bucket"] = b

                per_category[cat] = {
                    "status": "ok",
                    "url": url,
                    "announcement_date": ann_date,
                    "announcement_header": ann_header,
                    "counts": {**counts, "total": len(parser.entries)},
                }
            except Exception as exc:
                err_msg = str(exc)
                per_category[cat] = {"status": "error", "url": url, "error": err_msg}
                errors.append({"category": cat, "error": err_msg})

    all_net_err = len(errors) == len(cats) and all(_is_network_error_msg(e.get("error", "")) for e in errors)
    if (forced or all_net_err) and _gha_fallback_allowed():
        print("[fetch_arxiv] Falling back to GitHub Actions bridge for `new`.", file=sys.stderr)
        tmp_dir = Path(tempfile.mkdtemp(prefix="arxiv-feed-sync-"))
        try:
            manifest, _ = _ensure_fresh_feed(tmp_dir, days=5)
            new_path = tmp_dir / "latest_new.json"
            if not new_path.exists():
                raise RuntimeError("GitHub Actions bridge did not provide latest_new.json.")
            payload = json.loads(new_path.read_text(encoding="utf-8"))
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)
        _save_json(args.out, payload)
        summary = {
            "source": "github_actions_bridge",
            "bridge_fetched_at_utc": manifest.get("fetched_at_utc"),
            "fetched_at": payload.get("fetched_at"),
            "out": args.out,
            "per_category": payload.get("per_category", {}),
            "unique_count": payload.get("unique_count", 0),
            "errors": payload.get("errors", []),
        }
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1 if len(payload.get("errors", [])) == len(cats) else 0

    entries_list = list(dedup.values())
    payload = {
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "requested_categories": cats,
        "per_category": per_category,
        "unique_count": len(entries_list),
        "errors": errors,
        "entries": entries_list,
    }
    _save_json(args.out, payload)

    summary = {
        "fetched_at": payload["fetched_at"],
        "out": args.out,
        "per_category": per_category,
        "unique_count": len(entries_list),
        "errors": errors,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 1 if len(errors) == len(cats) else 0


def cmd_recent(args: argparse.Namespace) -> int:
    cats = _validate_cats(args.cats)
    per_category: dict[str, dict] = {}
    dedup: dict[str, dict] = {}
    errors: list[dict] = []
    forced = _gha_force_fallback()

    if not forced:
        for cat in cats:
            url = f"https://arxiv.org/list/{cat}/recent?skip=0&show={args.show}"
            try:
                status, body, final_url = _http_get(url)
                _check_captcha_or_block(body, final_url)
                parser = ArxivListingParser()
                parser.feed(body)
                parser.close()

                if "<dt" in body.lower() and not parser.entries:
                    err_msg = f"HTTP {status} returned <dt> tags for {cat}/recent but parsed 0 entries."
                    per_category[cat] = {"status": "parse_error", "url": url, "error": err_msg}
                    errors.append({"category": cat, "error": err_msg})
                    continue

                dates_seen: list[str] = []
                filtered: list[dict] = []
                for item in parser.entries:
                    d = item.get("announcement_date") or "unknown"
                    if d not in dates_seen:
                        if len(dates_seen) >= args.days:
                            break
                        dates_seen.append(d)
                    filtered.append(item)

                for item in filtered:
                    pid = item["id"]
                    is_cross = bool(
                        item.get("is_cross_tag")
                        or (item.get("primary_subject") and item["primary_subject"] != cat)
                    )
                    seen_rec = {
                        "category": cat,
                        "announcement_date": item.get("announcement_date"),
                        "is_cross": is_cross,
                    }
                    if pid not in dedup:
                        item_copy = dict(item)
                        item_copy["bucket"] = "cross" if is_cross else "new"
                        item_copy["seen_in"] = [seen_rec]
                        dedup[pid] = item_copy
                    else:
                        dedup[pid]["seen_in"].append(seen_rec)
                        if not is_cross:
                            dedup[pid]["bucket"] = "new"

                per_category[cat] = {
                    "status": "ok",
                    "url": url,
                    "dates_covered": dates_seen,
                    "entry_count": len(filtered),
                }
            except Exception as exc:
                err_msg = str(exc)
                per_category[cat] = {"status": "error", "url": url, "error": err_msg}
                errors.append({"category": cat, "error": err_msg})

    all_net_err = len(errors) == len(cats) and all(_is_network_error_msg(e.get("error", "")) for e in errors)
    if (forced or all_net_err) and _gha_fallback_allowed():
        print("[fetch_arxiv] Falling back to GitHub Actions bridge for `recent`.", file=sys.stderr)
        tmp_dir = Path(tempfile.mkdtemp(prefix="arxiv-feed-sync-"))
        try:
            manifest, _ = _ensure_fresh_feed(tmp_dir, days=args.days)
            rec_path = tmp_dir / "latest_recent.json"
            if not rec_path.exists():
                raise RuntimeError("GitHub Actions bridge did not provide latest_recent.json.")
            payload = json.loads(rec_path.read_text(encoding="utf-8"))
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)
        _save_json(args.out, payload)
        summary = {
            "source": "github_actions_bridge",
            "bridge_fetched_at_utc": manifest.get("fetched_at_utc"),
            "fetched_at": payload.get("fetched_at"),
            "out": args.out,
            "per_category": payload.get("per_category", {}),
            "unique_count": payload.get("unique_count", 0),
            "errors": payload.get("errors", []),
        }
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1 if len(payload.get("errors", [])) == len(cats) else 0

    entries_list = list(dedup.values())
    payload = {
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "requested_categories": cats,
        "days_requested": args.days,
        "per_category": per_category,
        "unique_count": len(entries_list),
        "errors": errors,
        "entries": entries_list,
    }
    _save_json(args.out, payload)

    summary = {
        "fetched_at": payload["fetched_at"],
        "out": args.out,
        "per_category": per_category,
        "unique_count": len(entries_list),
        "errors": errors,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 1 if len(errors) == len(cats) else 0


def cmd_batch_meta(args: argparse.Namespace) -> int:
    raw_ids = [s.strip() for s in args.ids.split(",") if s.strip()]
    ids = [_validate_arxiv_id(i) for i in raw_ids]
    if not ids:
        raise ValueError("No IDs supplied.")

    all_entries: list[dict] = []
    for start in range(0, len(ids), 40):
        chunk = ids[start : start + 40]
        params = urllib.parse.urlencode(
            {"id_list": ",".join(chunk), "start": 0, "max_results": len(chunk)}
        )
        url = f"https://export.arxiv.org/api/query?{params}"
        _, xml_text, _ = _http_get(url, accept="application/atom+xml")
        all_entries.extend(_parse_atom_entries(xml_text))

    payload = {"count": len(all_entries), "entries": all_entries}
    _save_json(args.out, payload)
    if args.out:
        print(json.dumps({"count": len(all_entries), "out": args.out}, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def cmd_paper(args: argparse.Namespace) -> int:
    norm_id = _validate_arxiv_id(args.id)
    base_id, req_ver = _split_version(norm_id)

    def _fallback_paper() -> int:
        print(f"[fetch_arxiv] Falling back to GitHub Actions bridge for `paper {norm_id}`.", file=sys.stderr)
        safe_id = norm_id.replace("/", "_")
        payload = _fetch_single_query_via_gha(
            {"paper_ids": norm_id, "max_chars": str(args.max_chars)},
            f"paper_{safe_id}.json",
            timeout_sec=240,
        )
        _save_json(args.out, payload)
        meta = payload.get("metadata") or {}
        id_ver = meta.get("id_with_version") or norm_id
        summary = {
            "source": "github_actions_bridge",
            "id": meta.get("id", base_id),
            "id_with_version": id_ver,
            "title": meta.get("title", ""),
            "fulltext_source": payload.get("fulltext_source", "abstract_only"),
            "html_status": payload.get("html_status"),
            "total_chars": payload.get("total_chars", 0),
            "truncated": payload.get("truncated", False),
            "html_note": payload.get("html_note", ""),
            "out": args.out,
        }
        if not args.out:
            summary["fulltext"] = payload.get("fulltext", "")
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    if _gha_force_fallback():
        return _fallback_paper()

    params = urllib.parse.urlencode({"id_list": norm_id, "start": 0, "max_results": 1})
    meta_url = f"https://export.arxiv.org/api/query?{params}"
    try:
        _, xml_text, _ = _http_get(meta_url, accept="application/atom+xml")
    except Exception as exc:
        if _is_network_error_msg(str(exc)) and _gha_fallback_allowed():
            return _fallback_paper()
        raise
    entries = _parse_atom_entries(xml_text)
    meta = entries[0] if entries else {"id": base_id, "id_with_version": norm_id, "version": req_ver}

    id_ver = meta.get("id_with_version") or norm_id
    html_candidates = [f"https://arxiv.org/html/{id_ver}"]
    if id_ver != base_id:
        html_candidates.append(f"https://arxiv.org/html/{base_id}")

    fulltext_source = "abstract_only"
    html_status = None
    html_url_used = None
    html_note = ""
    fulltext = ""
    total_chars = 0
    truncated = False

    for hurl in html_candidates:
        try:
            status, body, final_url = _http_get(hurl)
            _check_captcha_or_block(body, final_url)
            html_status = status
            html_url_used = final_url
            parser = HtmlArticleTextParser()
            parser.feed(body)
            parser.close()
            extracted = parser.get_text()
            if len(extracted) >= 500:
                fulltext_source = "arxiv_html"
                total_chars = len(extracted)
                if total_chars > args.max_chars:
                    fulltext = extracted[: args.max_chars] + "\n\n[...truncated...]"
                    truncated = True
                else:
                    fulltext = extracted
                break
            html_note = f"HTML page at {hurl} had only {len(extracted)} extracted chars."
        except Exception as exc:
            html_note = str(exc)

    if fulltext_source == "abstract_only" and _is_network_error_msg(html_note) and _gha_fallback_allowed():
        return _fallback_paper()

    payload = {
        "metadata": meta,
        "fulltext_source": fulltext_source,
        "html_status": html_status,
        "html_url_used": html_url_used,
        "html_note": html_note,
        "total_chars": total_chars,
        "truncated": truncated,
        "fulltext": fulltext,
    }
    _save_json(args.out, payload)

    summary = {
        "id": meta.get("id", base_id),
        "id_with_version": id_ver,
        "title": meta.get("title", ""),
        "fulltext_source": fulltext_source,
        "html_status": html_status,
        "total_chars": total_chars,
        "truncated": truncated,
        "html_note": html_note,
        "out": args.out,
    }
    if not args.out:
        summary["fulltext"] = fulltext
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    def _fallback_search() -> int:
        print("[fetch_arxiv] Falling back to GitHub Actions bridge for `search`.", file=sys.stderr)
        payload = _fetch_single_query_via_gha(
            {"search_query": args.query, "max_results": str(args.max)},
            "search_1.json",
            timeout_sec=240,
        )
        payload["source"] = "github_actions_bridge"
        _save_json(args.out, payload)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if _gha_force_fallback():
        return _fallback_search()

    params = urllib.parse.urlencode(
        {
            "search_query": args.query,
            "start": 0,
            "max_results": args.max,
            "sortBy": args.sort,
            "sortOrder": "descending",
        }
    )
    url = f"https://export.arxiv.org/api/query?{params}"
    try:
        _, xml_text, _ = _http_get(url, accept="application/atom+xml")
    except Exception as exc:
        if _is_network_error_msg(str(exc)) and _gha_fallback_allowed():
            return _fallback_search()
        raise
    entries = _parse_atom_entries(xml_text)
    compact = [
        {
            "id": e["id"],
            "id_with_version": e["id_with_version"],
            "published": e["published"][:10],
            "updated": e["updated"][:10],
            "primary_category": e["primary_category"],
            "title": e["title"],
            "authors": e["authors"][:5],
            "summary": e["summary"][:600],
            "abs_url": e["abs_url"],
        }
        for e in entries
    ]
    payload = {"query": args.query, "count": len(compact), "results": compact}
    _save_json(args.out, payload)
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def cmd_inspire(args: argparse.Namespace) -> int:
    def _fallback_inspire() -> int:
        print("[fetch_arxiv] Falling back to GitHub Actions bridge for `inspire`.", file=sys.stderr)
        payload = _fetch_single_query_via_gha(
            {"inspire_query": args.query, "max_results": str(args.max)},
            "inspire_1.json",
            timeout_sec=240,
        )
        payload["source"] = "github_actions_bridge"
        _save_json(args.out, payload)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if _gha_force_fallback():
        return _fallback_inspire()

    params = urllib.parse.urlencode(
        {
            "q": args.query,
            "size": args.max,
            "sort": args.sort,
            "fields": "titles,arxiv_eprints,earliest_date,citation_count,authors.full_name,abstracts",
        }
    )
    url = f"https://inspirehep.net/api/literature?{params}"
    try:
        _, text, _ = _http_get(url, accept="application/json")
    except Exception as exc:
        if _is_network_error_msg(str(exc)) and _gha_fallback_allowed():
            return _fallback_inspire()
        raise
    data = json.loads(text)
    hits = data.get("hits", {}).get("hits", [])
    results: list[dict] = []
    for hit in hits:
        rec_id = hit.get("id")
        md = hit.get("metadata", {})
        titles = md.get("titles") or []
        title = _clean_ws(titles[0].get("title", "")) if titles else ""
        eprints = md.get("arxiv_eprints") or []
        arxiv_id = eprints[0].get("value", "") if eprints else ""
        abstracts = md.get("abstracts") or []
        abstract = _clean_ws(abstracts[0].get("value", ""))[:500] if abstracts else ""
        authors = [a.get("full_name", "") for a in (md.get("authors") or [])[:5] if a.get("full_name")]
        results.append(
            {
                "inspire_id": rec_id,
                "inspire_url": f"https://inspirehep.net/literature/{rec_id}" if rec_id else "",
                "arxiv_id": arxiv_id,
                "abs_url": f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else "",
                "earliest_date": md.get("earliest_date", ""),
                "citation_count": md.get("citation_count", 0),
                "title": title,
                "authors": authors,
                "abstract": abstract,
            }
        )
    payload = {"query": args.query, "count": len(results), "results": results}
    _save_json(args.out, payload)
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def cmd_filter_cache(args: argparse.Namespace) -> int:
    in_path = Path(args.input)
    data = json.loads(in_path.read_text(encoding="utf-8"))
    entries = data.get("entries", [])

    cats = {c.strip() for c in args.cats.split(",") if c.strip()} if args.cats else set()
    buckets = {b.strip() for b in args.buckets.split(",") if b.strip()} if args.buckets else set()
    keywords = [k.strip().lower() for k in args.keywords.split(",") if k.strip()] if args.keywords else []

    matched: list[dict] = []
    for item in entries:
        seen_cats = {s.get("category") for s in item.get("seen_in", [])}
        if cats and not (seen_cats & cats) and item.get("primary_subject") not in cats:
            continue
        if buckets and item.get("bucket") not in buckets:
            continue
        if keywords:
            haystack = " ".join(
                [
                    item.get("title", ""),
                    item.get("abstract", ""),
                    item.get("comments", ""),
                    item.get("subjects_raw", ""),
                ]
            ).lower()
            if not any(kw in haystack for kw in keywords):
                continue
        if args.brief:
            matched.append(
                {
                    "id": item.get("id"),
                    "version": item.get("version"),
                    "bucket": item.get("bucket"),
                    "primary_subject": item.get("primary_subject"),
                    "subjects": item.get("subjects"),
                    "comments": item.get("comments"),
                    "title": item.get("title"),
                }
            )
        else:
            matched.append(
                {
                    "id": item.get("id"),
                    "version": item.get("version"),
                    "bucket": item.get("bucket"),
                    "primary_subject": item.get("primary_subject"),
                    "subjects": item.get("subjects"),
                    "comments": item.get("comments"),
                    "title": item.get("title"),
                    "abstract": item.get("abstract"),
                    "abs_url": item.get("abs_url"),
                }
            )

    sliced = matched[args.offset : args.offset + args.limit]
    print(
        json.dumps(
            {
                "total_matched": len(matched),
                "offset": args.offset,
                "limit": args.limit,
                "returned": len(sliced),
                "entries": sliced,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


def _run_cmd(cmd: list[str], cwd: Path = BASE_DIR, text: bool = True, timeout: int = 60) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        cwd=str(cwd),
        shell=False,
        capture_output=True,
        text=text,
        encoding="utf-8" if text else None,
        errors="replace" if text else None,
        timeout=timeout,
    )


def _parse_iso_utc(raw: str) -> dt.datetime | None:
    if not raw:
        return None
    try:
        parsed = dt.datetime.fromisoformat(raw.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=dt.timezone.utc)
    return parsed.astimezone(dt.timezone.utc)


def _dispatch_and_wait_workflow(workflow_file: str, fields: dict[str, str], timeout_sec: int = 180) -> dict:
    gh_bin = shutil.which("gh")
    if not gh_bin:
        raise RuntimeError("`gh` CLI not found in PATH; cannot dispatch GitHub Actions workflow.")

    dispatch_time = dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=5)
    dispatch_cmd = [gh_bin, "workflow", "run", workflow_file, "--ref", "main"]
    for key, val in fields.items():
        if val is not None and str(val) != "":
            dispatch_cmd.extend(["-f", f"{key}={val}"])

    proc = _run_cmd(dispatch_cmd, timeout=60)
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or f"exit code {proc.returncode}").strip()
        raise RuntimeError(f"Failed to dispatch {workflow_file}: {detail}")

    run_info: dict | None = None
    find_deadline = time.monotonic() + 45.0
    while time.monotonic() < find_deadline:
        list_proc = _run_cmd(
            [
                gh_bin,
                "run",
                "list",
                "--workflow",
                workflow_file,
                "--event",
                "workflow_dispatch",
                "--limit",
                "5",
                "--json",
                "databaseId,status,conclusion,createdAt,url",
            ],
            timeout=30,
        )
        if list_proc.returncode == 0 and list_proc.stdout.strip():
            try:
                runs = json.loads(list_proc.stdout)
            except json.JSONDecodeError:
                runs = []
            candidates = []
            for r in runs:
                created = _parse_iso_utc(str(r.get("createdAt", "")))
                if created is not None and created >= dispatch_time:
                    candidates.append((created, r))
            if candidates:
                candidates.sort(key=lambda pair: pair[0], reverse=True)
                run_info = candidates[0][1]
                break
        time.sleep(4.0)

    if run_info is None:
        raise RuntimeError(f"Dispatched {workflow_file}, but no matching workflow_dispatch run appeared within 45s.")

    run_id = str(run_info.get("databaseId", ""))
    if not run_id:
        raise RuntimeError(f"Dispatched {workflow_file}, but run databaseId was missing: {run_info}")

    poll_deadline = time.monotonic() + float(timeout_sec)
    latest = run_info
    while True:
        view_proc = _run_cmd(
            [gh_bin, "run", "view", run_id, "--json", "databaseId,status,conclusion,url"],
            timeout=30,
        )
        if view_proc.returncode == 0 and view_proc.stdout.strip():
            try:
                latest = json.loads(view_proc.stdout)
            except json.JSONDecodeError:
                pass
        if latest.get("status") == "completed":
            break
        if time.monotonic() >= poll_deadline:
            raise RuntimeError(
                f"Timed out waiting for {workflow_file} run {run_id} after {timeout_sec}s: {latest.get('url', '')}"
            )
        time.sleep(5.0)

    conclusion = latest.get("conclusion")
    if conclusion != "success":
        raise RuntimeError(
            f"Workflow {workflow_file} failed with conclusion={conclusion}: {latest.get('url', '')}"
        )
    return latest


def _extract_branch_json_files(
    branch: str, out_dir: Path, filenames: list[str] | None = None
) -> list[str]:
    fetch_proc = _run_cmd(
        ["git", "fetch", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}", "--depth=1"],
        timeout=60,
    )
    if fetch_proc.returncode != 0:
        detail = (fetch_proc.stderr or fetch_proc.stdout or f"exit code {fetch_proc.returncode}").strip()
        raise RuntimeError(f"Failed to fetch origin/{branch}: {detail}")

    if filenames is None:
        tree_proc = _run_cmd(["git", "ls-tree", "-r", "--name-only", f"origin/{branch}"], timeout=30)
        if tree_proc.returncode != 0:
            detail = (tree_proc.stderr or tree_proc.stdout or f"exit code {tree_proc.returncode}").strip()
            raise RuntimeError(f"Failed to list files on origin/{branch}: {detail}")
        target_names = [
            name.strip()
            for name in tree_proc.stdout.splitlines()
            if name.strip()
            and "/" not in name.strip()
            and ".." not in name.strip()
            and not name.strip().startswith(".")
            and name.strip().endswith(".json")
        ]
    else:
        target_names = list(filenames)

    out_dir.mkdir(parents=True, exist_ok=True)
    extracted: list[str] = []
    for fname in target_names:
        if "/" in fname or ".." in fname or fname.startswith("."):
            raise ValueError(f"Refusing unsafe filename from branch {branch}: {fname!r}")
        show_proc = _run_cmd(["git", "show", f"origin/{branch}:{fname}"], text=False, timeout=30)
        if show_proc.returncode != 0:
            continue
        dest = out_dir / fname
        dest.write_bytes(show_proc.stdout)
        extracted.append(dest.as_posix())
    return extracted


def cmd_sync_feed(args: argparse.Namespace) -> int:
    run_info: dict | None = None
    if args.refresh:
        run_info = _dispatch_and_wait_workflow(
            "arxiv-feed.yml", {"days": str(args.days)}, timeout_sec=args.timeout
        )

    out_dir = Path(args.out_dir)
    extracted = _extract_branch_json_files(
        "arxiv-feed", out_dir, ["latest_new.json", "latest_recent.json", "manifest.json"]
    )
    new_path = out_dir / "latest_new.json"
    if not new_path.exists():
        raise RuntimeError(f"latest_new.json was not found on origin/arxiv-feed (extracted: {extracted})")

    manifest_path = out_dir / "manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        new_data = json.loads(new_path.read_text(encoding="utf-8"))
        manifest = {
            "fetched_at_utc": new_data.get("fetched_at"),
            "new_per_category": new_data.get("per_category", {}),
            "new_unique_count": new_data.get("unique_count", 0),
            "new_errors": new_data.get("errors", []),
        }

    summary = {
        "source": "origin/arxiv-feed",
        "out_dir": out_dir.as_posix(),
        "refreshed": bool(args.refresh),
        "workflow_run": run_info,
        "extracted_files": extracted,
        "manifest": manifest,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


def cmd_remote_query(args: argparse.Namespace) -> int:
    if not (args.paper_ids.strip() or args.search.strip() or args.inspire.strip()):
        raise ValueError("Provide at least one of --paper-ids, --search, or --inspire.")

    fields = {
        "paper_ids": args.paper_ids.strip(),
        "search_query": args.search.strip(),
        "inspire_query": args.inspire.strip(),
        "max_chars": str(args.max_chars),
        "max_results": str(args.max_results),
    }
    run_info = _dispatch_and_wait_workflow("arxiv-query.yml", fields, timeout_sec=args.timeout)

    out_dir = Path(args.out_dir)
    extracted = _extract_branch_json_files("arxiv-queries", out_dir, filenames=None)

    manifest_path = out_dir / "query_manifest.json"
    manifest: dict | None = None
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    summary = {
        "source": "origin/arxiv-queries",
        "out_dir": out_dir.as_posix(),
        "workflow_run": run_info,
        "extracted_files": extracted,
        "manifest": manifest,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if manifest is None:
        raise RuntimeError(f"query_manifest.json was not found on origin/arxiv-queries (extracted: {extracted})")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="arXiv & INSPIRE-HEP fetcher for arxiv-hep-idea")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_new = sub.add_parser("new", help="Fetch arXiv /list/<cat>/new listings")
    p_new.add_argument("--cats", default="hep-ph,hep-ex,hep-th,hep-lat")
    p_new.add_argument("--out", default=_default_cache_path("latest_new.json"))
    p_new.set_defaults(func=cmd_new)

    p_rec = sub.add_parser("recent", help="Fetch arXiv /list/<cat>/recent listings")
    p_rec.add_argument("--cats", default="hep-ph,hep-ex,hep-th,hep-lat")
    p_rec.add_argument("--days", type=int, default=5)
    p_rec.add_argument("--show", type=int, default=250)
    p_rec.add_argument("--out", default=_default_cache_path("latest_recent.json"))
    p_rec.set_defaults(func=cmd_recent)

    p_bm = sub.add_parser("batch-meta", help="Fetch metadata via export.arxiv.org API")
    p_bm.add_argument("--ids", required=True)
    p_bm.add_argument("--out", default=None)
    p_bm.set_defaults(func=cmd_batch_meta)

    p_pap = sub.add_parser("paper", help="Fetch single paper metadata and HTML full text")
    p_pap.add_argument("--id", required=True)
    p_pap.add_argument("--max-chars", type=int, default=24000)
    p_pap.add_argument("--out", default=None)
    p_pap.set_defaults(func=cmd_paper)

    p_srch = sub.add_parser("search", help="Search arXiv API for prior work")
    p_srch.add_argument("--query", required=True)
    p_srch.add_argument("--max", type=int, default=15)
    p_srch.add_argument("--sort", choices=["relevance", "submittedDate", "lastUpdatedDate"], default="relevance")
    p_srch.add_argument("--out", default=None)
    p_srch.set_defaults(func=cmd_search)

    p_ins = sub.add_parser("inspire", help="Search INSPIRE-HEP literature API")
    p_ins.add_argument("--query", required=True)
    p_ins.add_argument("--max", type=int, default=15)
    p_ins.add_argument("--sort", choices=["mostrecent", "mostcited"], default="mostrecent")
    p_ins.add_argument("--out", default=None)
    p_ins.set_defaults(func=cmd_inspire)

    p_flt = sub.add_parser("filter-cache", help="Filter and page cached arXiv listing JSON")
    p_flt.add_argument("--in", dest="input", default=_default_cache_path("latest_new.json"))
    p_flt.add_argument("--cats", default="")
    p_flt.add_argument("--buckets", default="")
    p_flt.add_argument("--keywords", default="")
    p_flt.add_argument("--offset", type=int, default=0)
    p_flt.add_argument("--limit", type=int, default=40)
    p_flt.add_argument("--brief", action="store_true")
    p_flt.set_defaults(func=cmd_filter_cache)

    p_sync = sub.add_parser("sync-feed", help="Sync cached arXiv feed JSONs from origin/arxiv-feed branch")
    p_sync.add_argument("--out-dir", default="cache")
    p_sync.add_argument("--refresh", action="store_true")
    p_sync.add_argument("--days", type=int, default=5)
    p_sync.add_argument("--timeout", type=int, default=180)
    p_sync.set_defaults(func=cmd_sync_feed)

    p_rq = sub.add_parser("remote-query", help="Run on-demand paper/search/inspire queries via GitHub Actions")
    p_rq.add_argument("--paper-ids", default="")
    p_rq.add_argument("--search", default="")
    p_rq.add_argument("--inspire", default="")
    p_rq.add_argument("--max-chars", type=int, default=30000)
    p_rq.add_argument("--max-results", type=int, default=15)
    p_rq.add_argument("--out-dir", default="cache")
    p_rq.add_argument("--timeout", type=int, default=240)
    p_rq.set_defaults(func=cmd_remote_query)

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
