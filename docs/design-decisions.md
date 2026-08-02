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
ships frozen, with its index bound, so you can see the end state. The ritual
was performed by hand for the original book; `make freeze` now performs it,
because a ritual that lives in someone's head is a ritual that gets skipped
once, on the worst possible night.

**`make checkpoint` is the pre-commit ritual as one command.** Anchors
verified, all four formats rebuilt, word counts and proof page count
reported. The point is not the report; the point is that checking became
reflexive. The phrase-keyed apparatus is only trustworthy because
verification costs one command run out of habit — not because anyone is
careful, and not because anyone remembers. The proof page count is compared
against the last run, recorded in a committed `.colophon-state.json`, so a
pagination shift announces itself in the terminal and again in the diff.
Page count is not trivia: it sets the spine width your cover must be built
to, and after freeze it is what every bound index reference stands on.

**The prose linter warns; it never decides.** `lint-prose.py` surfaces
sentences of fifty words and up (masking the dots in *v.*, *U.S.*, *Sept.*
and their kin first, so legal citations don't read as sentence breaks), and
will meter em-dash density or double-coloned sentences if asked. It exits 0
regardless, unless you opt into `--strict`. Sentence length and dash
density are editorial judgment; a fifty-word sentence is sometimes exactly
right. A style tool that fails the build gets its budgets negotiated
upward until it is noise, or gets deleted. One that only points gets read.
CI runs it warn-only for the same reason: visible in the log, never a red X.

**`make freeze` is the publication-eve debris sweep.** Every TK marker and
every bracketed production note (`[verify this quote]`, `[cite]`) is hunted
mechanically before the index is regenerated and everything rebuilds. Eyes
are the wrong tool for this: a human reading proofs has learned to skim past
their own scaffolding, which is precisely what makes it scaffolding. The
sweep also refuses to freeze unless the index exists and is actually bound
into the print targets — because a printed page number is a promise, and
the freeze is the moment the book starts making them.

**The pre-commit hook is opt-in reflexiveness.** `hooks/pre-commit` runs
the anchor checker and blocks the commit if it fails; enabling it is one
line (`git config core.hooksPath hooks`) and deliberately not automatic —
cloning a repository should never conscript your git configuration. But
once enabled, the cheapest check in the toolchain runs at the moment that
matters, without anyone deciding to run it. That is the theme of this whole
section: every guarantee here is a check that became a habit, then a habit
that became a command.
