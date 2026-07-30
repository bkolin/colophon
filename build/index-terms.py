# Index configuration — A Field Guide to the Printed Page
#
# BOOK: dist filename slug (dist/<BOOK>-paperback.pdf is the default input).
# FOLIO_ONE_ANCHOR: distinctive BODY text on the first page of Chapter 1
#   (folio 1). NOTES_ANCHOR: distinctive body text on the first Notes page
#   (end of the indexed range). Anchor on body text, never headings —
#   letterspaced display type defeats PDF text extraction.
#
# TERMS — display_form : [match patterns]  (patterns matched per page;
# case-sensitive unless the pattern is all-lowercase, in which case matching
# is case-insensitive). An empty pattern list makes a cross-reference entry,
# emitted without page numbers. Curating this list is editorial judgment;
# everything after it is automated.

BOOK = "field-guide"
FOLIO_ONE_ANCHOR = "the answer to about forty questions"
NOTES_ANCHOR = "in page order within each chapter"

TERMS = {
    "billboards (displayed text)": ["billboard"],
    "colophon (the note)": ["colophon"],
    "drop caps": ["drop cap"],
    "EPUB": ["EPUB"],
    "figures, old-style and lining": ["old-style", "lining"],
    "folios": ["folio"],
    "index, generated": ["index"],
    "lettrine — see drop caps": [],
    "margins": ["margin"],
    "measure": ["measure"],
    "notes, phrase-keyed": ["phrase"],
    "pull quotes": ["pull quote"],
    "recto and verso": ["recto", "verso"],
    "running heads": ["running head"],
    "scene breaks": ["scene break"],
    "widows and orphans": ["widow", "orphan"],
}
