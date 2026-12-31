---
name: caplan
description: Convert technical text into styled Org mode and recommend whether it belongs in a new file or a first-level section of an existing document.
---

# Caplan

Use this skill when the user wants to turn text into a technical Org document
or decide where such a document belongs in this repository.

1. Read `~/projects/conventions/docs/WritingConventions.org` for the current writing and
   Org mode conventions. If it is unavailable, say so and ask the user to
   provide it rather than guessing its contents.
2. Obtain the source text from the user. Preserve its meaning, technical
   details, qualifications, and existing citations. Do not invent facts,
   sources, or conclusions; flag material ambiguities or missing information.
3. Examine relevant `.org` files in this repository, including their titles
   and first-level headings, and read enough of the best candidates to assess
   their scope. Ignore generated listings and test fixtures as destinations.
4. Convert the text to Org mode using the style guide. Explain technical terms
   for a curious non-specialist, retain useful examples and math, and use a
   diagram when it would clarify the explanation. When references are
   present, keep them as an itemized list under a level-2 `References` heading
   as directed by the guide; include the book reference in the specified
   format for book notes.
   Do not fabricate a diagram, example, or reference that implies unsupported
   facts.
5. Recommend either a new `.org` file with a proposed repository-relative
   path, or a new first-level section in a named existing file. Prefer an
   existing file when the topic fits its scope and can stand as a coherent
   section; prefer a new file when the material has a distinct scope or is
   substantial enough to benefit from independent organization. Give a
   concise reason based on the documents inspected, and mention uncertainty
   or a plausible alternative when appropriate.
6. Show the converted Org text and recommendation to the user. For an
   existing-file recommendation, format the draft as a first-level section
   (`*`), with its subsections and any `References` at level 2. For a new file,
   include a `#+TITLE` and structure the article under a first-level heading
   so that its `References` heading remains at level 2. Preserve any deeper
   heading hierarchy.

Do not create or modify a document until the user approves the destination
and asks for it to be saved. If the user already explicitly requested a
specific destination and a write, follow that instruction while still
providing the recommendation. When saving, preserve existing content and
place the new section at the end unless the user specifies otherwise.

After each Org document update, run both `just check` and `just test` from the
repository root. Fix all issues they report, including issues in other files,
and rerun both commands until they pass. Preserve existing content and user
changes when fixing issues. If a problem cannot be resolved, report the
failure and its cause.

After saving a note and passing both checks, commit the note and any fixes
made for those checks to the repository's default branch, then push the commit
to that branch. Do not include unrelated existing changes in the commit. If
the default branch cannot be used without disturbing existing work, report
the blocker instead of committing elsewhere. Report any push failure.
