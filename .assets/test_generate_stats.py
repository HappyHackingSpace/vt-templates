#!/usr/bin/env python3
"""Tests of generate_stats.py. Run: python3 .assets/test_generate_stats.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_stats import build  # noqa: E402

TEMPLATES = [
    {"category": "labs", "info": {"tags": ["xss", "sqli"]}},
    {"category": "cves", "info": {"tags": ["sqli"]}},
]


class BuildTest(unittest.TestCase):
    def test_counts_and_sorted_tags(self):
        stats = build(TEMPLATES, {}, "2026-01-02T00:00:00Z")
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["categories"], {"labs": 1, "cves": 1})
        self.assertEqual(stats["tags"], ["sqli", "xss"])
        self.assertEqual(stats["updated_at"], "2026-01-02T00:00:00Z")

    def test_no_change_keeps_the_time(self):
        first = build(TEMPLATES, {}, "2026-01-02T00:00:00Z")
        self.assertEqual(build(TEMPLATES, first, "2026-01-03T00:00:00Z"), first)

    def test_a_change_sets_the_time(self):
        first = build(TEMPLATES, {}, "2026-01-02T00:00:00Z")
        second = build(TEMPLATES[:1], first, "2026-01-03T00:00:00Z")
        self.assertEqual(second["updated_at"], "2026-01-03T00:00:00Z")


if __name__ == "__main__":
    unittest.main()
