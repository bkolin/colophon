# Design decisions

Why Colophon is built the way it is. Each of these was settled during the
production of a real book; where a decision came from a failure, the failure
is described so you don't have to repeat it.

## Pipeline

**pandoc + Tectonic, not LaTeX distribution roulette.** Tectonic is a single
self-contained XeLaTeX engine that fetches the packages it needs and pins
them; a contributor with `pandoc`, `tectonic`, and `make` gets the same PDF
you get. No 4 GB TeX Live install, no "works on my machine" package drift.

**Markdown as the manuscript format, with exactly three extensions.** Fenced
divs (`::: pullquote`, `::: billboard`), spans (`[1848]{.lining}`), and the
`# Chapter N — Title` heading convention. Everything else is vanilla pandoc
markdown. The further a manuscript drifts from plain text, the harder every
future format conversion becomes; three hooks were enough for a 40,000-word
book with a full scholarly apparatus.

**One Lua filter, format-guarded.** All LaTeX transforms live in
`build/filters.lua` behind an `is_latex` check. For EPUB output the filter
deliberately does nothing, so divs and spans keep their classes and CSS takes
over. Same manuscript, two renderers, no forked source.

## Typography

**Real bold, never synthetic.** `FakeBold` renders on screen and in most PDF
viewers, then silently disappears on some print drivers — discovered when a
printed proof came back with every bold invisible. The semibold weight is a
real font file. If you swap typefaces, keep this rule.

**Old-style figures in body text.** They blend into running prose. Lining
figures are opt-in per span, for tables and labels where digits must align
or stand up straight.

**Drop caps with descender awareness.** `lettrine` sets a three-line initial;
J and Q hang tails below their box, so the filter routes them to a variant
that reserves a fourth line of clearance. The lead-in text after the initial
stays in normal casing — small-caps lead-ins read as ornament, and ornament
is rationed here.

**Unbreakable pull quotes.** A pull quote that splits across a page break is
ruined. The environment boxes the whole quote (rules included) in a minipage,
so TeX must move it intact to the next page if it doesn't fit.

**Widows and orphans suppressed by penalty,** not by hand-tuning page breaks.
`nowidow` plus high club/widow penalties, and `\raggedbottom` so the page
would rather end a line short than strand one.

**KDP print PDFs carry no page color.** Cream comes from the paper stock you
choose at the printer. The proof target tints pages cream so screen review
approximates the physical book; the paperback/hardcover targets never do.

## Apparatus

**Phrase-keyed endnotes instead of superscripts.** Numbered notes are brittle
(every insertion renumbers) and speckle the page. Keying each note to a short
verbatim phrase keeps pages clean and notes stable under reordering. The cost
is a new failure mode — edits orphan anchors — which is why the checker
exists and why `make check` should run after every editing pass. The
apparatus is only trustworthy because it is *checked*, not because anyone is
careful.

**The index is generated, and that is the point.** Deciding what deserves an
entry is editorial judgment, so the term list is curated by hand. Everything
downstream — reading the built PDF, mapping absolute pages to printed folios,
collapsing 12, 13, 14 into 12–14 — is mechanical, so a script does it in
seconds. An index this cheap to regenerate is an index that can survive
last-minute edits, which is the reason most indie books lack one.

**The index binds last.** Because it is the final element of the book,
regenerating it never shifts any page it references. Front matter uses roman
folios for the same structural reason: late front-matter changes must not
move arabic page 1.

**Anchor index generation on body text, not headings.** Display headings are
letterspaced (`I N D E X`), which defeats PDF text extraction. Both anchor
strings in `build/index-terms.py` should quote ordinary paragraph text.

## Workflow

**Chapter order lives in the Makefile and only there.** One list, no
numbering tricks inside files, no alphabetical accidents.

**Proof early, print late.** `make proof` is the everyday target: cream
tint, same pagination as print. The paperback and hardcover targets exist
separately so they can diverge (edition lines, gutter adjustments) without
touching the proof loop.

**Page freeze is a ritual, not a moment.** Strip production notes, run the
anchor checker over every chapter, rebuild, regenerate the index, bind it,
rebuild again, and only then trust a page number anywhere. The sample book
ships frozen, with its index bound, so you can see the end state.
