#!/usr/bin/env python3
"""Fail if the manuscript still carries pre-publication debris.

Usage: python3 scripts/check-freeze.py

Method: scans every manuscript/*.md line for the standalone word TK
(word-boundary, case-sensitive) and for bracketed production notes —
[anything four chars or longer] that is not pandoc syntax: spans
[1848]{.lining}, links [text](url), and inline footnotes ^[...] are exempt.
Also verifies the index is regenerated and bound: manuscript/index.md must
exist and PRINT_EXTRAS in the Makefile must be non-empty. Every hit prints
as file:line; exits 1 on any. Run via make freeze on publication eve.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TK = re.compile(r"\bTK\b")
NOTE = re.compile(r"(?<!\^)\[(?!\^)[^\]]{4,}\](?![{(])")

fails = 0
for f in sorted((ROOT / "manuscript").glob("*.md")):
    for n, line in enumerate(f.read_text().splitlines(), 1):
        if TK.search(line):
            print(f"{f.relative_to(ROOT)}:{n}: TK marker: {line.strip()[:80]}")
            fails += 1
        for m in NOTE.finditer(line):
            print(f"{f.relative_to(ROOT)}:{n}: production note: {m.group(0)[:80]}")
            fails += 1

mk = (ROOT / "Makefile").read_text().replace("\\\n", " ")
m = re.search(r"^PRINT_EXTRAS\s*:?=\s*(.*)$", mk, flags=re.M)
extras = m.group(1).split("#")[0].split() if m else []
if not extras:
    print("PRINT_EXTRAS is empty in the Makefile — the index is not bound; "
          "run make index, then list manuscript/index.md in PRINT_EXTRAS")
    fails += 1
if not (ROOT / "manuscript/index.md").exists():
    print("manuscript/index.md does not exist — run make index")
    fails += 1

print(f"check-freeze: {'clean' if not fails else f'{fails} problem(s)'}")
sys.exit(1 if fails else 0)
