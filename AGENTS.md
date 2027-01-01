# Files and closed routes

1. One result, one file. A new version of an argument replaces the old one in
   place; git keeps the history. Do not leave an earlier proof in the file, or
   in a second note, once the new one covers it under hypotheses that are no
   stronger.
2. Before opening a note in `notes/`, search for the statement. If a note
   already proves it, edit that note. A note that is only an input to one
   other note is a section of that note.
3. `notes/wilson/` holds calculations not yet carried into a main note. When a
   statement moves to `notes/`, remove it there in the same commit and leave
   the link.
4. Markdown is the only source. Do not commit generated `.tex`; PDFs come from
   `make charge-pdfs` or `make reading-pdfs`.
5. Cite an equation of another note with its file and number. If a cut removes
   a numbered equation that something else cites, leave a permalink to the
   last commit that had it.
6. Every sufficient criterion says which estimate is missing and whether that
   estimate is equivalent to the gap itself. If it is the same missing
   estimate as in another note, say so and link that note.
7. A closed route takes one or two sentences where it was tried: the route,
   the calculation that closes it with its scope, and a permalink. It gets no
   file, section or table of its own. A bound or no-go that a surviving result
   uses stays with that result.
8. A closed route needs a calculation. "Not found" and "not derived" are not
   closed routes. Eliminating a candidate is support and no progress on the
   gap: do not open a note, a ticket or a calculation whose goal is to rule
   something out, unless the owner asks for it.
9. When the priority changes, change `README.md` and `NEXT_STEPS.md` in the
   same commit, and take the previous priority out of the top of both.
10. If a deleted file holds one line worth keeping, save it in an issue and
    cite the issue in the commit message. When in doubt, keep the file.
