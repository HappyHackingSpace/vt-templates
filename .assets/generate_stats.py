#!/usr/bin/env python3
"""Generate stats.json from templates.json."""
import json
from collections import Counter
from datetime import datetime, timezone

STATS = ".assets/stats.json"


def build(templates, previous, now):
    """Return the stats of the templates.

    updated_at is the time of the last change of the numbers or the tags. When
    they are the same as in previous, the stats keep the time of previous, so
    that a run without a change writes the same file.
    """
    stats = {
        "total": len(templates),
        "categories": dict(Counter(t.get("category", "unknown") for t in templates)),
        "tags": sorted({tag for t in templates for tag in t.get("info", {}).get("tags", [])}),
    }
    unchanged = all(previous.get(key) == value for key, value in stats.items())
    stats["updated_at"] = previous["updated_at"] if unchanged and "updated_at" in previous else now
    return stats


def main():
    with open(".assets/templates.json", "r") as f:
        templates = json.load(f)
    try:
        with open(STATS, "r") as f:
            previous = json.load(f)
    except (OSError, ValueError):
        previous = {}

    stats = build(templates, previous, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))

    with open(STATS, "w") as f:
        json.dump(stats, f, indent=2)
        f.write("\n")

    print(f"Generated stats: {stats['total']} templates, {len(stats['categories'])} categories, {len(stats['tags'])} tags")


if __name__ == "__main__":
    main()
