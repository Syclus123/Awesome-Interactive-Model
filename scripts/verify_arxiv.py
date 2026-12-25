#!/usr/bin/env python3
"""Verify arXiv citations against the Atom API or the public abstract pages."""
from __future__ import annotations

import argparse
import html
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ENTRIES_DIR = ROOT / "data" / "entries"
NS = {"a": "http://www.w3.org/2005/Atom"}


def extract_id(url: str) -> str | None:
    m = re.fullmatch(r"https?://(?:export\.)?arxiv\.org/abs/(\d{4}\.\d{4,5})(?:v\d+)?", url)
    return m.group(1) if m else None


def normalize_title(title: str) -> str:
    """Tolerate typesetting differences, but compare the whole title."""
    text = unicodedata.normalize("NFKC", html.unescape(title)).casefold()
    text = text.replace(r"\tau", "τ").replace(r"\mu", "μ")
    return re.sub(r"[\W_]+", "", text)


def collect_arxiv() -> dict[str, list[dict]]:
    """Map arxiv_id -> list of entries referencing it."""
    mapping: dict[str, list[dict]] = {}
    for path in sorted(ENTRIES_DIR.glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        items = data if isinstance(data, list) else data.get("entries", [])
        for e in items:
            url = (e.get("links") or {}).get("arxiv")
            if not url:
                continue
            aid = extract_id(url)
            if not aid:
                raise ValueError(f"{e.get('id')}: invalid arXiv URL {url!r}")
            mapping.setdefault(aid, []).append(e)
    return mapping


def fetch_batch(ids: list[str]) -> dict[str, str]:
    """Return arxiv_id -> title."""
    q = ",".join(ids)
    url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(q)}&max_results={len(ids)}"
    req = urllib.request.Request(url, headers={"User-Agent": "AwesomeInteractiveModel/0.1"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        xml = resp.read()
    root = ET.fromstring(xml)
    out = {}
    for entry in root.findall("a:entry", NS):
        id_url = entry.findtext("a:id", default="", namespaces=NS)
        title = " ".join((entry.findtext("a:title", default="", namespaces=NS) or "").split())
        aid = extract_id(id_url)
        if aid:
            out[aid] = title
    return out


def fetch_page(aid: str) -> str:
    """Check the returned paper ID too: an HTTP 200 alone is not evidence."""
    url = f"https://arxiv.org/abs/{aid}"
    req = urllib.request.Request(url, headers={"User-Agent": "AwesomeInteractiveModel/0.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        page = resp.read().decode("utf-8")
    match = re.search(r"<title>\s*\[([\d.]+)(?:v\d+)?\]\s*(.+?)</title>", page, re.S | re.I)
    if not match or match[1] != aid:
        raise ValueError(f"Unexpected abstract page for {aid}")
    return " ".join(html.unescape(match[2]).split())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-size", type=int, default=20)
    parser.add_argument("--sleep", type=float, default=3.0, help="Seconds between requests")
    parser.add_argument(
        "--source", choices=("api", "pages"), default="api",
        help="Use pages for a slower check without the batch API",
    )
    args = parser.parse_args(argv)
    if args.batch_size < 1 or args.sleep < 0:
        parser.error("batch size must be positive and sleep must be nonnegative")

    try:
        mapping = collect_arxiv()
    except (ValueError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1
    ids = sorted(mapping.keys())
    print(f"Found {len(ids)} unique arXiv IDs across entries")

    size = 1 if args.source == "pages" else args.batch_size
    missing = failed = mismatches = 0
    for i in range(0, len(ids), size):
        if i:
            time.sleep(args.sleep)
        batch = ids[i : i + size]
        try:
            if args.source == "api":
                titles = fetch_batch(batch)
            else:
                titles = {batch[0]: fetch_page(batch[0])}
        except (OSError, ET.ParseError, ValueError) as exc:
            failed += len(batch)
            print(f"UNVERIFIED {batch[0]}…{batch[-1]}: {exc}", file=sys.stderr)
            continue
        for aid in batch:
            if not titles.get(aid):
                missing += 1
                print(f"MISSING: {aid} (used by {[e.get('id') for e in mapping[aid]]})")
                continue
            for entry in mapping[aid]:
                title = entry.get("title") or ""
                if normalize_title(title) != normalize_title(titles[aid]):
                    mismatches += 1
                    print(f"TITLE DIFF {aid} ({entry['id']}): {title!r} != {titles[aid]!r}")

    print(f"Retrieved: {len(ids) - missing - failed}/{len(ids)}; missing: {missing}; "
          f"unverified: {failed}; title mismatches: {mismatches}")
    return int(bool(missing or failed or mismatches))


if __name__ == "__main__":
    raise SystemExit(main())
