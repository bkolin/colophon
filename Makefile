# Colophon — build system
# Targets:
#   make proof      -> dist/$(BOOK)-proof.pdf     (cream tint, review)
#   make paperback  -> dist/$(BOOK)-paperback.pdf (KDP paperback interior)
#   make hardcover  -> dist/$(BOOK)-hardcover.pdf (KDP hardcover interior)
#   make epub       -> dist/$(BOOK).epub
#   make index      -> regenerate manuscript/index.md from the paperback PDF
#   make check      -> verify note anchors against chapter text
#   make all        -> proof + paperback + hardcover + epub
#   make checkpoint -> the pre-commit ritual: anchors verified, all formats
#                      rebuilt, stats reported (word counts, proof page count
#                      vs the last recorded run)
#   make freeze     -> the publication-eve ritual: no TKs, no production
#                      notes, index regenerated and bound, everything rebuilt
#
# Paperback and hardcover share trim (6x9) and interior; they are separate
# targets so they can diverge later (edition line, gutter, page-count rules).
# KDP print interiors must NOT set a page color (cream comes from paper stock).
#
# BOOK is the dist filename slug. Chapter order is defined here and only here.

BOOK     := field-guide
# Per-edition ISBNs (KDP-assigned; leave empty until you have them).
# Injected into the copyright page if build/frontmatter.tex uses \BookISBN.
ISBN_PAPERBACK :=
ISBN_HARDCOVER :=
PANDOC   := pandoc
ENGINE   := tectonic
DIST     := dist
BUILD    := build

CHAPTERS := \
  manuscript/01-the-page.md \
  manuscript/02-quiet-conventions.md \
  manuscript/03-back-of-the-book.md \
  manuscript/appendix-a-glossary.md \
  manuscript/notes.md \
  manuscript/about-colophon.md

# The index is generated at page freeze (make index), then listed here so it
# binds at the very end of the print editions. Clear this until your own page
# freeze; the sample ships frozen, so its index is bound:
PRINT_EXTRAS := manuscript/index.md

# fontspec needs an absolute path to the repo fonts (the TeX engine runs in a
# temp dir); injected before -H files so preamble.tex sees it.
FONTS := -V header-includes='\def\ColophonFonts{$(CURDIR)/fonts/}'

PDF_OPTS := $(BUILD)/metadata.yaml $(CHAPTERS) \
  --from markdown+smart \
  --pdf-engine=$(ENGINE) \
  --top-level-division=chapter \
  --lua-filter=$(BUILD)/filters.lua \
  $(FONTS) \
  -H $(BUILD)/book.tex \
  -H $(BUILD)/preamble.tex \
  -B $(BUILD)/frontmatter.tex

.PHONY: all proof print paperback hardcover epub index check checkpoint freeze clean

all: proof paperback hardcover epub

$(DIST):
	mkdir -p $(DIST)

proof: | $(DIST)
	$(PANDOC) $(PDF_OPTS) $(PRINT_EXTRAS) -V header-includes='\def\CreamProof{1}' \
	  -o $(DIST)/$(BOOK)-proof.pdf

paperback: | $(DIST)
	$(PANDOC) $(PDF_OPTS) $(PRINT_EXTRAS) -M edition=paperback \
	  $(if $(ISBN_PAPERBACK),-V header-includes='\def\BookISBN{$(ISBN_PAPERBACK)}') \
	  -o $(DIST)/$(BOOK)-paperback.pdf

hardcover: | $(DIST)
	$(PANDOC) $(PDF_OPTS) $(PRINT_EXTRAS) -M edition=hardcover \
	  $(if $(ISBN_HARDCOVER),-V header-includes='\def\BookISBN{$(ISBN_HARDCOVER)}') \
	  -o $(DIST)/$(BOOK)-hardcover.pdf

print: paperback

epub: covers/epub-cover.png | $(DIST)
	$(PANDOC) $(BUILD)/metadata.yaml $(BUILD)/epub-frontmatter.md $(CHAPTERS) \
	  --from markdown+smart \
	  --toc --toc-depth=1 \
	  --css=$(BUILD)/epub.css \
	  --epub-cover-image=covers/epub-cover.png \
	  -o $(DIST)/$(BOOK).epub

covers/epub-cover.png: covers/cover.svg
	rsvg-convert -w 1600 -h 2400 covers/cover.svg -o covers/epub-cover.png

# Regenerate manuscript/index.md from the built paperback PDF + term list.
# Run at page freeze; then set PRINT_EXTRAS above so the index binds last.
index: paperback
	python3 scripts/make-index.py

check:
	python3 scripts/check-anchors.py

# Pre-commit ritual: anchors verified, all formats rebuilt, stats reported.
checkpoint: check all
	python3 scripts/book-stats.py

# Publication-eve ritual: no TKs, no bracketed production notes, index
# regenerated and bound at the end of the book, everything rebuilt.
freeze: check
	python3 scripts/check-freeze.py
	$(MAKE) index
	$(MAKE) proof paperback hardcover epub
	python3 scripts/book-stats.py

clean:
	rm -rf $(DIST)
