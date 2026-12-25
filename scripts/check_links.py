#!/usr/bin/env python3
"""Check local documentation links and optionally probe source URLs."""
from __future__ import annotations

import argparse
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS = ("README.md", "README_zh.md", "docs/survey.md", "docs/survey_zh.md")


def extract_anchors(text: str) -> set[str]:
    return set(re.findall(r'<a id="([^"]+)"></a>', text))


def extract_urls(text: str) -> list[str]:
    return [
        url for url in re.findall(r"\]\((https?://[^\s)]+)\)", text)
        if not url.startswith("https://img.shields.io/")
    ]


def check_anchors(path: Path) -> list[str]:
    if not path.is_file():
        return [f"Missing document: {path.name}"]
    text = path.read_text(encoding="utf-8")
    errors = []
    anchors = {path.resolve(): extract_anchors(text)}
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if "://" in link:
            continue
        file, _, fragment = link.partition("#")
        target = (path.parent / file).resolve() if file else path.resolve()
        if not target.is_file():
            errors.append(f"{path.name}: missing target {link}")
        elif fragment:
            if target not in anchors:
                anchors[target] = extract_anchors(target.read_text(encoding="utf-8"))
            if fragment not in anchors[target]:
                errors.append(f"{path.name}: missing anchor {link}")
    return errors


def probe(url: str, timeout: float = 10.0) -> int | None:
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": "AwesomeIM-LinkCheck/0.1"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status
        except urllib.error.HTTPError as exc:
            # Some publishers reject HEAD even for a public article.
            if method == "GET" or exc.code not in (403, 405, 500, 501, 502):
                return exc.code
        except OSError:
            if method == "GET":
                return None
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--http", action="store_true", help="Probe external URLs (slow)")
    parser.add_argument("--limit", type=int, default=50)
    args = parser.parse_args()

    paths = [ROOT / name for name in DOCUMENTS]
    errors = [error for path in paths for error in check_anchors(path)]

    if args.http and not errors:
        urls = dict.fromkeys(
            url for path in paths for url in extract_urls(path.read_text(encoding="utf-8"))
        )
        for u in list(urls)[: args.limit]:
            code = probe(u)
            if code in (404, 410):
                errors.append(f"MISSING {code}: {u}")
            elif code is None or code >= 400:
                errors.append(f"UNVERIFIED {code}: {u}")
            else:
                print(f"OK  {code}: {u[:80]}")

    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        return 1
    print("Documentation link checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
