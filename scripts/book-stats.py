#!/usr/bin/env python3
"""Print manuscript statistics: per-chapter word counts, total, proof page count.

Usage: python3 scripts/book-stats.py [chapter.md ...]

Method: with no arguments, the chapter list and BOOK slug are parsed from the
Makefile (CHAPTERS, in book order). Word counts are whitespace-token counts of
the markdown source. If dist/<BOOK>-proof.pdf exists, its page count is read
(pypdf if installed, else macOS Quartz) and compared against the last count
recorded in .colophon-state.json at the repo root — a shift is flagged,
because page count drives spine width and, after freeze, any bound index
references — then the state file is updated. The state file is committed so
page-count drift shows up in review, not at the printer.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / ".colophon-state.json"


def makefile_words(name):
    """Value of a Makefile variable as a word list (continuations joined)."""
    text = (ROOT / "Makefile").read_text().replace("\\\n", " ")
    m = re.search(rf"^{name}\s*:?=\s*(.*)$", text, flags=re.M)
    return m.group(1).split("#")[0].split() if m else []


def page_count(pdf):
    try:
        from pypdf import PdfReader
        return len(PdfReader(str(pdf)).pages)
    except ImportError:
        pass
    from Quartz import PDFDocument           # macOS fallback
    from Foundation import NSURL
    doc = PDFDocument.alloc().initWithURL_(NSURL.fileURLWithPath_(str(pdf)))
    if doc is None:
        sys.exit(f"cannot open {pdf}")
    return doc.pageCount()


files = [Path(a) for a in sys.argv[1:]] or [ROOT / f for f in makefile_words("CHAPTERS")]
if not files:
    sys.exit("no chapters: pass files as arguments or set CHAPTERS in the Makefile")

width = max(len(f.name) for f in files)
total = 0
print("manuscript:")
for f in files:
    n = len(f.read_text().split())
    total += n
    print(f"  {f.name:<{width}}  {n:>6,}")
print(f"  {'total':<{width}}  {total:>6,}")

book = (makefile_words("BOOK") or ["book"])[0]
pdf = ROOT / f"dist/{book}-proof.pdf"
if not pdf.exists():
    print(f"pages: no dist/{book}-proof.pdf yet — run make proof")
    sys.exit(0)

pages = page_count(pdf)
state = json.loads(STATE.read_text()) if STATE.exists() else {}
prev = state.get("proof_pages")
if prev is None:
    print(f"pages: {pages} (recorded)")
elif prev == pages:
    print(f"pages: {pages} (unchanged)")
else:
    print(f"pages: {pages} (was {prev}, {pages - prev:+d} — spine width and any "
          f"bound index references may be affected)")
state["proof_pages"] = pages
STATE.write_text(json.dumps(state, indent=2) + "\n")
