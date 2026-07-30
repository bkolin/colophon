#!/usr/bin/env python3
"""Generate manuscript/index.md from the built print PDF + build/index-terms.py.

Usage: python3 scripts/make-index.py [dist/<book>-paperback.pdf]

Method: extracts text per PDF page, maps absolute pages to printed folios (by
locating the page containing FOLIO_ONE_ANCHOR = folio 1), matches each term's
patterns within the main text + appendices range (ends at the page containing
NOTES_ANCHOR), collapses runs (12, 13, 14 -> 12-14), and writes a two-level
markdown index. Because the index is bound at the very end of the book,
regenerating and rebuilding does not shift any page it references.

Anchors and the term list live in build/index-terms.py. Anchor on distinctive
BODY text, not headings — letterspaced display type defeats text extraction.

Cross-reference entries ("X — see Y") have empty pattern lists and are emitted
without page numbers.

PDF text extraction uses pypdf if installed (any platform), else falls back to
macOS Quartz. Either way, ligature glyphs are normalized before matching.
"""
import sys, re, importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location("terms", ROOT / "build/index-terms.py")
terms_mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(terms_mod)
TERMS = terms_mod.TERMS
FOLIO_ONE_ANCHOR = terms_mod.FOLIO_ONE_ANCHOR
NOTES_ANCHOR = terms_mod.NOTES_ANCHOR
PDF = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / f"dist/{terms_mod.BOOK}-paperback.pdf"

LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl",
             "ﬃ": "ffi", "ﬄ": "ffl", "ﬅ": "st", "ﬆ": "st"}

def deligature(t):
    for k, v in LIGATURES.items():
        t = t.replace(k, v)
    # collapse line breaks so anchor phrases and multi-word patterns match
    # even when they wrap; hyphenation at a wrap can still defeat a match,
    # so prefer anchors made of short words
    return re.sub(r"\s+", " ", t)

def extract_pages(pdf):
    try:
        from pypdf import PdfReader
        return [deligature(p.extract_text() or "") for p in PdfReader(str(pdf)).pages]
    except ImportError:
        pass
    from Quartz import PDFDocument           # macOS fallback
    from Foundation import NSURL
    doc = PDFDocument.alloc().initWithURL_(NSURL.fileURLWithPath_(str(pdf)))
    if doc is None:
        sys.exit(f"cannot open {pdf}")
    return [deligature(doc.pageAtIndex_(i).string() or "")
            for i in range(doc.pageCount())]

pages = extract_pages(PDF)
try:
    ch1 = next(i for i, t in enumerate(pages) if FOLIO_ONE_ANCHOR in t)
    notes_start = next(i for i, t in enumerate(pages) if i > ch1 and NOTES_ANCHOR in t)
except StopIteration:
    sys.exit("anchor text not found in PDF — update FOLIO_ONE_ANCHOR / "
             "NOTES_ANCHOR in build/index-terms.py")
offset = ch1  # absolute index of folio 1 is ch1; folio = absolute - offset + 1


def folio(abs_idx):
    return abs_idx - offset + 1


def collapse(nums):
    nums = sorted(set(nums)); out = []
    i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if i == j else f"{nums[i]}–{nums[j]}")
        i = j + 1
    return ", ".join(out)


entries = {}
for display, patterns in TERMS.items():
    if not patterns:
        entries[display] = None  # cross-reference
        continue
    hits = []
    for i in range(ch1, notes_start):
        text = pages[i]
        for p in patterns:
            if (p.lower() in text.lower()) if p.islower() else (p in text):
                hits.append(folio(i)); break
    if hits:
        entries[display] = collapse(hits)

# emit
def sort_key(k):
    return re.sub(r"[^A-Za-z]", "", k).lower()

out = ["# Index", "",
       "*Page references are to the print edition.*", ""]
current_letter = ""
for display in sorted(entries, key=sort_key):
    letter = sort_key(display)[:1].upper()
    if letter != current_letter:
        out.append(f"\n**{letter}**\n")
        current_letter = letter
    if entries[display] is None:
        out.append(f"{display}")
    else:
        out.append(f"{display}, {entries[display]}")
    out.append("")

(ROOT / "manuscript/index.md").write_text("\n".join(out))
matched = sum(1 for v in entries.values() if v)
xrefs = sum(1 for v in entries.values() if v is None)
missed = [k for k, p in TERMS.items() if p and k not in entries]
print(f"index: {matched} entries with pages, {xrefs} cross-references, "
      f"{len(missed)} terms with no hits")
for m in missed:
    print("  no hits:", m)
print(f"range: folios 1..{folio(notes_start-1)} (absolute {ch1+1}..{notes_start})")
