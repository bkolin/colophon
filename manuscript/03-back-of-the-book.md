# Chapter 3 — The Back of the Book

Justice for the reader's page demands one more thing, and this chapter's
opening word was chosen to demonstrate it: a drop cap built from a *J* hangs
its tail below the three lines it occupies, so Colophon's deep variant
reserves a fourth line of clearance rather than letting the descender collide
with the text. The same courtesy extends to *Q*. It is a small thing. Books
are made of small things.

The larger business of this chapter is the apparatus that lives behind the
final chapter — notes, sources, and the index — and the machinery Colophon
provides for each.

## Notes Without Numbers

This book's endnotes are keyed to short phrases rather than superscript
numerals. Flip to the Notes section and you will find, under each chapter
heading, entries that begin with a quoted phrase in bold — the anchor — 
followed by the citation or comment it supports. The pages stay clean; the
scholarship stays available; the reader who wants sources knows exactly
where to look.

The system has one obvious failure mode: edit a sentence, and the phrase that
anchored its note may no longer exist. Colophon ships a checker for exactly
this. Run it and every anchor in the notes file is verified to appear
verbatim in its chapter; any orphaned anchor is reported by name. The check
runs in under a second, which means it can run after every edit, which means
the apparatus and the text cannot silently drift apart. A note keyed to a
sentence that no longer exists is worse than no note at all.

## The Index Problem

Most self-published books have no index, and the reason is not laziness. An
index points at page numbers, page numbers are not final until the book is,
and a hand-built index dies with the next edit that reflows a paragraph. So
authors skip it, and readers of their nonfiction pay the price forever after.

Colophon's answer is to make the index disposable. A term list — plain
Python, one display form and its match patterns per line — is kept by hand,
because deciding *what deserves indexing* is editorial judgment no script
should exercise. Everything mechanical after that judgment is automated: the
generator reads the built PDF, maps absolute pages to printed folios, finds
every term's appearances, collapses runs of consecutive pages, and writes the
index as ordinary manuscript markdown. Rebuild the book, regenerate the
index, and the whole cycle costs less time than finding a pencil. Because
the index binds at the very end of the book, regenerating it never shifts
any page it references.

---

::: pullquote
Make the index disposable, and it will always be correct.
:::

That is the whole philosophy of the back of the book, and very nearly the
whole philosophy of this toolchain: the author owns every decision that
requires judgment, and a script owns every consequence that follows from it.
The appendix that follows gathers the vocabulary this book has been using;
the notes stand behind its claims; the index knows where everything is. The
front of a book makes promises. The back of the book is where they are kept.
