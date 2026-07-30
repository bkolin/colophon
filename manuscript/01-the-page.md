# Chapter 1 — The Anatomy of a Page

Every page of a printed book is the answer to about forty questions the reader
never hears asked. How wide should a line of type run before the eye loses its
way back to the left margin? How much air belongs between the lines? Where does
the page number sit, and why does it move? A well-made page settles all of this
so quietly that the reader notices nothing at all — which is, inconveniently for
typographers in search of gratitude, the entire point.

This little book exists to make those decisions visible for a moment. It is the
sample manuscript that ships with Colophon, and every one of its pages is a
working demonstration: the paragraph you are reading opened with a three-line
drop cap, the top of this page carries no running head because chapter openers
suppress them, and the first line after this heading was not indented while
every later paragraph is. You are holding the test pattern.

## The Text Block

Start with the rectangle of type itself. This book sets its text block on a
6-by-9-inch page with a wider inner margin than outer — the asymmetry
compensates for the paper that curves down into the binding, so the two blocks
on an open spread appear balanced even though they are not. The measure works
out to roughly sixty-five characters per line, close to the range most book
designers defend, and the leading is loose enough that a descending letter
never brushes the line below.

### Why the numbers are small

Old-style figures — the numerals in this book's body text — have ascenders and
descenders like lowercase letters, so a date sits inside a sentence without
shouting. Their straight-backed cousins, the lining figures, appear only where
alignment matters more than blending in. Chapter 2 shows both in action.

---

A scene break just occurred. In manuscript it is three hyphens on a line; on
the printed page it becomes the short centered rule above this paragraph, the
same rule that decorates chapter openers. One ornament, reused everywhere it
is needed, is a design with a small vocabulary and good manners.

::: pullquote
A well-made page settles its forty questions so quietly that the reader
notices nothing at all.
:::

That was a pull quote — in the source, a fenced div with the class
`pullquote`. In print it is set large and italic between two short rules, and
the whole block is unbreakable: if it cannot fit at the bottom of a page, it
moves to the next one rather than splitting, because a pull quote sawed in
half by a page turn is a small tragedy nobody needs. In the EPUB, the same
div is styled by CSS instead, and your reading device keeps custody of the
fonts.

The rest of the anatomy lesson continues in Chapter 2, which takes up the
conventions so old and so quiet that most readers have never consciously seen
them — beginning with the number at the top of this very page.
