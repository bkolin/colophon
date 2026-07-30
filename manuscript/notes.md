# Notes

*These notes are keyed to short phrases from the text, in page order within
each chapter, rather than to superscript numerals — a convention chosen to
keep the book's pages clean of citation clutter. To find the source for a
claim, locate the chapter and the quoted phrase nearest the passage in
question. Every anchor phrase below is verified against the text by
`scripts/check-anchors.py`; edit a chapter and the checker will tell you which
notes need re-keying.*

## Chapter 1 — The Anatomy of a Page

**"How wide should a line of type run":** On the forty-five-to-seventy-five
character measure, see Robert Bringhurst, *The Elements of Typographic Style*
(4th ed. 2012), § 2.1.2 — the standard modern reference, and a book worth
owning whether or not you ever set type.

**"the asymmetry compensates for the paper":** Margin asymmetry descends from
the medieval manuscript grid; Jan Tschichold's reconstruction of the "secret
canon" of page proportion is reprinted in *The Form of the Book* (1991).

## Chapter 2 — Quiet Conventions

**"keeping its current job since roughly the 1470s":** Printed foliation
appears within the first generation of movable type; arabic page numbering was
common in printed books by the 1510s. A demonstration entry: in a real book
this note would cite a history of printing.

**"its figures are old-style":** Old-style (or "text") figures date to the
earliest roman types; lining figures are a nineteenth-century arrival. See
Bringhurst, § 3.2.

**"a sign, an inscription, an advertisement":** The billboard convention in this sample
imitates the display treatment used, for instance, for reproduced signage and
inscriptions in works of narrative history. This note exists to demonstrate an
anchor keyed to text inside a fenced div.

## Chapter 3 — The Back of the Book

**"reserves a fourth line of clearance":** Implemented with the `lettrine`
package's `depth` option; see `build/preamble.tex`, the `\bookdropcapdeep`
command.

**"worse than no note at all":** The maxim is the sample's own; steal it
freely, like everything else in this manuscript (see the copyright page,
which grants exactly that).

**"collapses runs of consecutive pages":** So 12, 13, 14 prints as 12–14 —
an en dash, not a hyphen, because ranges take en dashes. The generator is
`scripts/make-index.py`; the term list it reads is `build/index-terms.py`.
