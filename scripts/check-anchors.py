#!/usr/bin/env python3
"""Verify that every phrase-keyed note anchor still appears verbatim in its chapter.

Usage: python3 scripts/check-anchors.py

The notes file (manuscript/notes.md) keys each endnote to a short verbatim
phrase from the chapter text:  **"the phrase":** note body...
Editing a chapter can silently orphan those anchors; this checker catches it.
Run it after every editing pass. Exits nonzero if any anchor is orphaned.

Convention: notes sections are headed "## Chapter N — Title" or
"## Appendix X — Title"; chapter files are manuscript/NN-*.md and appendix
files manuscript/appendix-x-*.md. Whitespace is normalized on both sides, so
anchors may wrap across source lines.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
notes = (MS / "notes.md").read_text()

def squash(s):
    return re.sub(r"\s+", " ", s)

def chapter_file(kind, label):
    if kind == "Chapter":
        hits = sorted(MS.glob(f"{int(label):02d}-*.md"))
    else:
        hits = sorted(MS.glob(f"appendix-{label.lower()}-*.md"))
    return hits[0] if hits else None

sections = re.split(r"^## ", notes, flags=re.M)[1:]
total = orphans = 0
for sec in sections:
    heading = sec.splitlines()[0]
    m = re.match(r"(Chapter|Appendix) (\w+)", heading)
    if not m:
        print(f"!! unrecognized notes heading: {heading}"); orphans += 1; continue
    f = chapter_file(m.group(1), m.group(2))
    if f is None:
        print(f"!! no manuscript file found for: {heading}"); orphans += 1; continue
    text = squash(f.read_text())
    keys = re.findall(r'\*\*"([^"]+)":\*\*', sec)
    bad = [k for k in keys if squash(k) not in text]
    total += len(keys); orphans += len(bad)
    status = "ok" if not bad else "ORPHANED: " + "; ".join(f'"{k}"' for k in bad)
    print(f"{f.name}: {len(keys)} anchors — {status}")

print(f"\n{total} anchors checked, {orphans} orphaned")
sys.exit(1 if orphans else 0)
