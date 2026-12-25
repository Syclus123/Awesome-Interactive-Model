"""Offline checks for the catalog, generated documentation and citation verifier."""
import io
import re
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts import build_readme as builder
from scripts import check_links, verify_arxiv


class CatalogTests(unittest.TestCase):
    def test_published_catalog(self):
        meta = builder.load_yaml(builder.DATA / "sections.yaml")
        sections = meta["sections"]
        leaves = {s["id"] for s in builder.leaf_sections(sections)}
        entries, errors = builder.load_all_entries(leaves)
        self.assertFalse(errors, errors)
        for lang, filename in (("en", "README.md"), ("zh", "README_zh.md")):
            text = builder.build(lang, sections, entries, meta["meta"]["as_of"])
            current = (builder.ROOT / filename).read_text(encoding="utf-8")
            self.assertTrue(text == current, f"Rebuild {filename} with scripts/build_readme.py")
            self.assertLessEqual(len(text.encode("utf-8")), builder.README_LIMIT)
            self.assertNotIn("{{AUTO_", text)
            used = set(re.findall(r"\]\[(im-[\w-]+)\]", text))
            defined = set(re.findall(r"^\[(im-[\w-]+)\]: ", text, re.M))
            self.assertTrue(used)
            self.assertFalse(used - defined)
        for name in check_links.DOCUMENTS:
            self.assertEqual(check_links.check_anchors(builder.ROOT / name), [])

    def test_reject_unsupported_labels(self):
        entry = {
            "id": "example", "name": "Example", "title": "Example", "date": "2026-01",
            "sections": ["dual-open"], "status": "open_weights",
            "links": {"hf": "https://huggingface.co/team/example"},
        }
        sections = {"dual-open", "data-real", "bench-content"}
        self.assertFalse(builder.validate_entry(entry, Path("test.yaml"), sections))
        for change in (
            {"links": {}},
            {"links": {"hf": "https://huggingface.co/team"}},
            {"links": {"hf": "https://huggingface.co/datasets/team/example"}},
            {"sections": ["data-real", "bench-content"]},
            {"sections": ["unknown"]},
            {"sections": ["dual-open", "dual-open"]},
            {"status": "paper_only"},
        ):
            with self.subTest(change=change):
                self.assertTrue(builder.validate_entry({**entry, **change}, Path("test.yaml"), sections))

    def test_dataset_badge_keeps_destination(self):
        url = "https://huggingface.co/datasets/team/example"
        badges = builder.link_badges({"hf": url})
        self.assertIn("HF-Dataset", badges)
        self.assertNotIn("HF-Model", badges)
        self.assertEqual(check_links.extract_urls(badges), [url])


class CitationTests(unittest.TestCase):
    @patch.object(verify_arxiv, "collect_arxiv")
    @patch.object(verify_arxiv, "fetch_batch")
    def test_missing_mismatched_and_unreachable_papers_fail(self, fetch, collect):
        collect.return_value = {"2601.12345": [{"id": "example", "title": "Spoken dialogue systems: a survey"}]}
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            fetch.return_value = {"2601.12345": "Spoken Dialogue Systems — A Survey"}
            self.assertEqual(verify_arxiv.main([]), 0)
            fetch.return_value = {"2601.12345": "Spoken dialogue systems: a benchmark"}
            self.assertNotEqual(verify_arxiv.main([]), 0)
            fetch.return_value = {}
            self.assertNotEqual(verify_arxiv.main([]), 0)
            fetch.side_effect = OSError("rate limited")
            self.assertNotEqual(verify_arxiv.main([]), 0)

    def test_abstract_page_must_match_requested_id(self):
        page = io.BytesIO(b"<title>[2601.12345] A paper</title>")
        with patch("urllib.request.urlopen", return_value=page):
            with self.assertRaises(ValueError):
                verify_arxiv.fetch_page("2601.00001")
