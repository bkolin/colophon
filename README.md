# Colophon

**An open-source book-production toolchain.** Manuscript chapters in plain
markdown go in; a print-ready 6×9 paperback interior, a hardcover interior,
and a validated EPUB come out.

> *colophon* (n.) — the note in a book describing how the book was made.

Colophon was extracted from the pipeline that built [*Jury Nullification:
Power, Controversy, and the Future of Citizen
Justice*](https://www.amazon.com/dp/B0HX7Z12TV) by Benjamin Kolin — a real
book, on Amazon in paperback, hardcover, and ebook, whose every page went
through exactly this machinery. Nothing here is speculative tooling; every feature exists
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

## What it looks like

| Chapter opener | Pull quote | Generated index |
|---|---|---|
| ![Chapter opener with drop cap](docs/images/opener.png) | ![Unbreakable pull quote](docs/images/pullquote.png) | ![Folio-aware generated index](docs/images/index.png) |

Every page above is the sample book building itself on a clean machine —
the same output CI produces on every commit.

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
- **`::: center` divs and `.qr` images** — one markdown image serves both
  formats (EPUB embeds the SVG; print swaps in a pre-converted vector PDF),
  built for QR codes that link a printed book to its living web page.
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

## Rituals

Two composite targets bundle the habits that kept the original book honest:

- **`make checkpoint`** — the pre-commit ritual. Verifies every note anchor,
  rebuilds all four formats, then prints a stats block: per-chapter word
  counts and the proof page count, compared against the last committed run
  (`.colophon-state.json`) so a pagination shift is announced, not
  discovered. From the sample book:

  ```
  manuscript:
    01-the-page.md              514
    02-quiet-conventions.md     520
    03-back-of-the-book.md      535
    appendix-a-glossary.md      309
    notes.md                    372
    about-colophon.md           142
    total                     2,392
  pages: 24 (unchanged)
  ```

  When the count moves, the last line becomes
  `pages: 24 (was 22, +2 — spine width and any bound index references may
  be affected)`.

- **`make freeze`** — the publication-eve ritual. Fails on any leftover TK
  marker or bracketed production note, verifies the index is bound, then
  regenerates the index, rebuilds everything, and reports stats.

- **`scripts/lint-prose.py`** — a warn-only prose linter: sentences of 50+
  words (citation abbreviations like *v.* and *U.S.* don't fool it), plus
  opt-in budgets for em-dash density (`--dash-budget 9`) and double-coloned
  sentences (`--double-colon`). It never fails the build unless you ask
  (`--strict`); style is judgment, and the tool only points.

To run the anchor check automatically before every commit:
`git config core.hooksPath hooks`.

## Layout

```
build/       framework: preamble.tex, filters.lua, epub.css
             per-book: metadata.yaml, book.tex, frontmatter.tex,
             epub-frontmatter.md, index-terms.py
manuscript/  your chapters, notes.md, generated index.md
fonts/       EB Garamond + Source Sans 3 (OFL, included)
scripts/     make-index.py, check-anchors.py, check-freeze.py,
             book-stats.py, lint-prose.py
hooks/       opt-in git hooks (git config core.hooksPath hooks)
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

---

*Why "Colophon"? A colophon is the note a well-made book carries about its
own making — typefaces, paper, printer. This toolchain is named for the one
place every book it builds will mention it: the first book it built says
"built with Colophon" in its colophon, which is also this sentence's favorite
sentence.*
