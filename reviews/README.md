# reviews/

The open review record. Each report was written by a fresh AI instance (Claude Opus 5.5, Anthropic) that never saw the drafting and was given only the manuscript, the research record, the reference audit and the venue's norms: an editor, a domain referee (R1), a methods and sources referee (R2) and a hostile sceptic (R3). They are simulated peer review, not review by human experts.

- `round01-*`: editor, R1, R2, R3 reports on v02; the editor's decision (major revision); the author's point-by-point response (v03).
- `round02-*`: editor, R1, R3 reports on v03; decision (major, narrow); response (v04).
- `round03-*`: R2's re-check of v04 and the editor's closure decision (accept after desk fixes); the desk-fix log (v05).
- `error-check-v05.md` and `error-check-v05-triage.md`: a final error check of v05 by a fresh reader with no access to the record (modelled on the open Black Spatula approach), and the triage of each finding (v06).

These are public copies: names of private individuals are replaced by their role, and internal file paths and the coordinating agent's name are replaced (see `../record/REDACTIONS.md`). Otherwise the text is unedited.
