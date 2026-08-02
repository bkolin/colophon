#!/usr/bin/env python3
"""Warn-only prose linter: long sentences, plus opt-in style budgets.

Usage: python3 scripts/lint-prose.py [--max-words N] [--dash-budget N]
                                     [--double-colon] [--strict] [file.md ...]

Method: with no file arguments, lints the chapters listed in the Makefile
(CHAPTERS). Paragraphs split on blank lines; headings and fenced ::: div
markers are skipped. The dot in common legal/date abbreviations (v., U.S.,
No., F., Sept., ...) is masked before sentence-splitting so citations do not
read as sentence breaks. Each sentence of --max-words or more (default 50)
is reported as file, approximate source line, word count, and an excerpt.
Sentence length and dash density are editorial judgment, so everything here
is a warning: the run exits 0 unless --strict is given.
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Dots in these never end a sentence; masked (dot -> \x00) before splitting.
ABBREVS = [
    "v.", "vs.", "cf.", "e.g.", "i.e.", "etc.", "et al.",
    "U.S.", "U.K.", "No.", "Nos.", "F.", "S.", "Ct.", "Cir.", "Cal.",
    "Co.", "Corp.", "Inc.", "Ed.", "ed.", "p.", "pp.",
    "Mr.", "Mrs.", "Ms.", "Dr.", "Jr.", "Sr.", "St.",
    "Jan.", "Feb.", "Mar.", "Apr.", "Jun.", "Jul.", "Aug.",
    "Sept.", "Oct.", "Nov.", "Dec.",
]
SENT_END = re.compile(r'(?<=[.!?])[’”")\]]*\s+')


def makefile_words(name):
    """Value of a Makefile variable as a word list (continuations joined)."""
    text = (ROOT / "Makefile").read_text().replace("\\\n", " ")
    m = re.search(rf"^{name}\s*:?=\s*(.*)$", text, flags=re.M)
    return m.group(1).split("#")[0].split() if m else []


def mask(text):
    for a in sorted(ABBREVS, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z]){re.escape(a)}", a.replace(".", "\x00"), text)
    return text


def paragraphs(lines):
    """Yield lists of (lineno, line), split on blank lines."""
    buf = []
    for i, line in enumerate(lines, 1):
        if line.strip():
            buf.append((i, line))
        elif buf:
            yield buf
            buf = []
    if buf:
        yield buf


def sentences(para):
    """Yield (approx_lineno, sentence_text) for one paragraph."""
    offsets, parts, pos = [], [], 0
    for lineno, line in para:
        s = " ".join(line.split())
        offsets.append((pos, lineno))
        parts.append(s)
        pos += len(s) + 1
    text = mask(" ".join(parts))

    def line_at(off):
        ln = offsets[0][1]
        for p, l in offsets:
            if p > off:
                break
            ln = l
        return ln

    start = 0
    for m in SENT_END.finditer(text):
        yield line_at(start), text[start:m.start()].replace("\x00", ".")
        start = m.end()
    if text[start:].strip():
        yield line_at(start), text[start:].replace("\x00", ".")


ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
ap.add_argument("files", nargs="*", help="markdown files (default: Makefile CHAPTERS)")
ap.add_argument("--max-words", type=int, default=50, metavar="N",
                help="report sentences of N words or more (default 50)")
ap.add_argument("--dash-budget", type=int, metavar="N",
                help="warn when a file exceeds N em-dashes per 1000 words "
                     "(off unless given; 9 is a reasonable budget)")
ap.add_argument("--double-colon", action="store_true",
                help="warn on any sentence containing two colons")
ap.add_argument("--strict", action="store_true",
                help="exit 1 if any warnings (default: always exit 0)")
args = ap.parse_args()

files = [Path(a) for a in args.files] or [ROOT / f for f in makefile_words("CHAPTERS")]
if not files:
    sys.exit("no files: pass files as arguments or set CHAPTERS in the Makefile")

warns = 0
for f in files:
    text = f.read_text()
    rel = f.relative_to(ROOT) if f.is_relative_to(ROOT) else f
    for para in paragraphs(text.splitlines()):
        para = [(n, l) for n, l in para
                if not l.lstrip().startswith(("#", ":::"))]
        if not para:
            continue
        for lineno, sent in sentences(para):
            words = len(sent.split())
            if words >= args.max_words:
                print(f"{rel}:{lineno}: {words} words: {sent[:100]}")
                warns += 1
            if args.double_colon and sent.count(":") >= 2:
                print(f"{rel}:{lineno}: two colons: {sent[:100]}")
                warns += 1
    if args.dash_budget is not None:
        dashes, total = text.count("—"), len(text.split())
        rate = dashes * 1000 / total if total else 0
        if rate > args.dash_budget:
            print(f"{rel}: {dashes} em-dashes in {total:,} words "
                  f"({rate:.1f} per 1000, budget {args.dash_budget})")
            warns += 1

print(f"lint-prose: {warns} warning(s) in {len(files)} file(s)")
sys.exit(1 if warns and args.strict else 0)
