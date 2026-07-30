# Chapter 2 — Quiet Conventions

Open any novel printed in the last three hundred years and look at the top of
a left-hand page. The book's title is there, in small capitals or italics,
facing the chapter's title on the right — a convention called the running
head, and one this book obeys. The left-hand page is the *verso*, the
right-hand the *recto*, and rectos are always odd-numbered; a chapter that
would otherwise begin on a verso gets a discreet blank page inserted before
it, with no header and no folio, so the opening always lands on the right.

The page number itself is called the folio, and it has been keeping its
current job since roughly the 1470s.^[That footnote marker you just passed is
deliberately absent from this book: Colophon's house apparatus keys endnotes
to short phrases from the text instead, as Chapter 3 explains. This is the
only superscript in the sample, preserved as a specimen.] Front matter takes
lowercase roman numerals; the arabic sequence begins at 1 on the first page of
Chapter 1. That reset is not decoration — the index at the back of a Colophon
book is generated against those arabic folios, which is why the tooling can
regenerate it in seconds after any change.

## Two Kinds of Numerals

The year 1848 sits politely in this sentence because its figures are
old-style, with the 8s standing tall and the 4 dropping below the baseline
like a lowercase letter. Set the same year in lining figures — [1848]{.lining}
— and it stands at attention, all digits capital-height. Body text wants the
first kind; tables, dial positions, and anything that must align vertically
wants the second. In manuscript, the difference is a span with the class
`lining`, and the phrase-keyed note for this passage records where the
convention comes from.

Sometimes a book needs to reproduce text that was originally *displayed* —
a sign, an inscription, an advertisement — where a quotation mark would
misrepresent the experience of seeing it. For that there is the billboard:

::: billboard
SET IN TWELVE POINT ON SEVENTEEN, INSIDE A HAIRLINE BORDER, ON A TINT THAT
SURVIVES DARK MODE. THIS IS HOW A BOOK SHOWS YOU A SIGN.
:::

An ordinary quotation, by contrast, indents and turns italic, the way
scholarly books have done it for generations:

> The conventions of the printed page are a technology so mature that its
> user interface has not needed a redesign in three centuries.

That passage is set as a block quote because it runs long; a shorter phrase
would simply take quotation marks inline. Three levels of quotation — inline,
block, billboard — each answering a different question about how the reader
should hear the words.

---

One more convention, and the quietest of them all: the paragraph you are
reading began flush left because it follows a scene break, exactly as the
first paragraph after a heading does. Indentation marks a *continuation* of
flow, so whenever the flow visibly restarts, the indent stands down. Nobody
taught you this rule. You have been reading by it all your life.
