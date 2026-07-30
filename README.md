# Colophon

**An open-source book-production toolchain.** Manuscript chapters in plain
markdown go in; a print-ready 6×9 paperback interior, a hardcover interior,
and a validated EPUB come out.

> *colophon* (n.) — the note in a book describing how the book was made.

Colophon was extracted from the pipeline that built *Jury Nullification:
Power, Controversy, and the Future of Citizen Justice* by Benjamin Kolin — a
real book, sold in the usual places, whose every page went through exactly
this machinery. Nothing here is speculative tooling; every feature exists
because a shipping book needed it.

## Quickstart

```sh
git clone https://github.com/bkolin/colophon
cd colophon
make all
```

That builds the included sample book, *A Field Guide to the Printed Page* —
a short manuscript whose chapters demonstrate and explain every feature of
the toolchain — into `dist/` as proof PDF, paperback PDF, hardcover PDF, and
EPUB. Open the proof PDF first; it is the sample book's own documentation.
In other words: this repo includes a book-building book, for building books.

**Requirements:** [pandoc](https://pandoc.org) 3.x,
[Tectonic](https://tectonic-typesetting.github.io) (a self-contained XeLaTeX
engine; it downloads what it needs on first run), `rsvg-convert` (librsvg)
for the EPUB cover, and Python 3.9+. Optional: `pypdf` for the index
generator, `epubcheck` to validate EPUBs.

## Making it your book

1. Replace the files in `manuscript/` with your chapters, one file per
   chapter, each opening `# Chapter N — Title` (appendices:
   `# Appendix A — Title`).
2. List them in order in the `Makefile` (`CHAPTERS`), and set `BOOK` to your
   filename slug.
3. Put your title/author in `build/metadata.yaml`, your running head in
   `build/book.tex`, and your front matter in `build/frontmatter.tex` and
   `build/epub-frontmatter.md`.
4. `make all`.

## What you get

- **Book typography as reviewable code.** Drop caps (with descender
  clearance for J and Q), small-caps running heads, designed chapter openers,
  scene breaks, run-in section heads — all in `build/preamble.tex`, all
  commented.
- **Unbreakable pull quotes** (`::: pullquote`) and **billboard boxes** for
  displayed text (`::: billboard`), styled for print in TeX and for EPUB in
  CSS from the same markup.
- **Old-style figures** in body text, with `[1848]{.lining}` spans where
  lining figures must align.
- **Real bold.** The semibold is an actual font file, not synthetic
  emboldening — synthetic bold renders on screen and silently vanishes on
  some print drivers.
- **Phrase-keyed endnotes.** Notes anchor to short verbatim phrases from the
  text instead of superscript numerals, keeping pages clean.
  `make check` verifies every anchor still exists after you edit — the
  apparatus cannot silently drift from the text.
- **A disposable index.** You curate the term list (editorial judgment);
  `make index` reads the built PDF, maps printed folios, and regenerates the
  index in seconds (mechanical consequence). Because the index binds last,
  regenerating never shifts a page it references.
- **KDP-ready output.** 6×9 trim, mirrored margins, no page color in print
  PDFs (cream comes from paper stock; the proof build tints it for review),
  separate paperback/hardcover targets, dark-mode-safe EPUB CSS that defers
  fonts to the reading device.

## Layout

```
build/       framework: preamble.tex, filters.lua, epub.css
             per-book: metadata.yaml, book.tex, frontmatter.tex,
             epub-frontmatter.md, index-terms.py
manuscript/  your chapters, notes.md, generated index.md
fonts/       EB Garamond + Source Sans 3 (OFL, included)
scripts/     make-index.py, check-anchors.py
covers/      cover.svg -> EPUB cover (print covers are made separately
             to your printer's spine-width spec)
dist/        output (gitignored)
```

## Licensing

Code and styling MIT; fonts OFL 1.1 (unmodified, license texts in `fonts/`);
the sample manuscript CC0 — see `LICENSE` for the map.

## Support

Colophon is maintained casually, in the sense that a book was shipped with
it and then it was shared. Issues and PRs are welcome; promises are not made.
