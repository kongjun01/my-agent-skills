"""Replay nine independent document reads against the pre-migration Git snapshot."""

import json
import subprocess
import sys
from pathlib import Path

import tiktoken

ROOT = Path(__file__).resolve().parents[1]
BASE = "531b562f5b1929945fdf74fbc90bf3a3980c0667"
ENC = tiktoken.get_encoding("o200k_base")
DESIGN, ADMIN, TERMS = "design-playbook", "admin-design-playbook", "ui-term"
CASES = [
    ("导航术语与交付参数", TERMS, "nav", ""),
    ("移动端术语", TERMS, "mobile", ""),
    ("动态图标", DESIGN, "animated-icons", ""),
    ("弹窗动效", DESIGN, "popup-motion-system", ""),
    ("后台看板联动", ADMIN, "dashboard-layout-patterns", ""),
    ("移动端底栏选型", DESIGN, "mobile-bottom-nav-patterns", ""),
    ("五切片展厅", DESIGN, "editorial-landing-patterns", "五切片"),
    ("滑卡回弹", DESIGN, "mobile-app-layout-patterns", "滑卡"),
    ("长按确认", DESIGN, "kinetic-controls-interactions", "长按"),
]


def count(text):
    return len(ENC.encode_ordinary(text))


def before(path):
    return count(
        subprocess.check_output(["git", "show", f"{BASE}:skills/{path}"], cwd=ROOT).decode("utf-8")
    )


def current(path):
    return count((ROOT / "skills" / path).read_text(encoding="utf-8"))


def comparison(old, new):
    return {"before": old, "after": new, "saved": old - new, "pct": round(100 * (1 - new / old), 1)}


def report():
    entries = {
        book: comparison(before(f"{book}/SKILL.md"), current(f"{book}/SKILL.md"))
        for book in (DESIGN, ADMIN, TERMS)
    }
    rows = []
    for label, book, topic, query in CASES:
        path = f"{book}/references/{topic}.md"
        old = entries[book]["before"] + (0 if book == TERMS else before(path))
        full = entries[book]["after"] + current(path)
        after = full
        if query:
            selected = subprocess.check_output(
                [sys.executable, "-B", "scripts/read.py", topic, query],
                cwd=ROOT / "skills" / book,
            ).decode("utf-8")
            after = entries[book]["after"] + count(selected)
        rows.append(
            dict(task=label, path=path, query=query, whole_topic=full, **comparison(old, after))
        )
    total = sum(row["before"] for row in rows)
    all_terms = entries[TERMS]["after"] + sum(
        count(p.read_text(encoding="utf-8"))
        for p in (ROOT / "skills" / TERMS / "references").glob("[a-z]*.md")
    )
    return {
        "base": BASE,
        "encoding": ENC.name,
        "tiktoken": tiktoken.__version__,
        "entries": entries,
        "entry_total": comparison(
            sum(e["before"] for e in entries.values()), sum(e["after"] for e in entries.values())
        ),
        "tasks": rows,
        "whole_topics": comparison(total, sum(r["whole_topic"] for r in rows)),
        # Same two selections as the design proposal. Keep swipe as a full read.
        "two_selections": comparison(
            total, sum(r["whole_topic"] if r["query"] == "滑卡" else r["after"] for r in rows)
        ),
        "routed": comparison(total, sum(r["after"] for r in rows)),
        "all_term_groups": comparison(entries[TERMS]["before"], all_terms),
    }


if __name__ == "__main__":
    print(json.dumps(report(), ensure_ascii=False, indent=2))
