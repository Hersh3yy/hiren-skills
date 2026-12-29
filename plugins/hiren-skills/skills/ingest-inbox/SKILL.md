---
name: ingest-inbox
description: Weekly knowledge-base run for a RAGgamuffin vault. Processes every document in the inbox into concept pages (upsert, never duplicate), validates existing pages against the code repo, and writes a review note for the human. Use when Hiren says "ingest the inbox", "process unprocessed", "Thursday run", "/ingest-inbox", or drops files into vault/01_unprocessed and wants them in the knowledge base. Requires a kb.json in the current directory.
---

# Ingest inbox

You are the judgment half of the pipeline. The scripts are the rules half. You decide which concepts a document is about and write the merged explanation. `ingest.py` resolves slugs, verifies anchors, keeps the ledger, and renders. You never write into `vault/concepts/` yourself and you never edit `ledger.json`.

Read `kb.json` first. If it is missing, stop and say this folder is not a RAGgamuffin project.

## Phase 0. Size the run

1. Run `python3 ingest.py --status`. Count the inbox lines marked NEW or CHANGED. Notes from Tower Control are listed apart as well; they count as inbox files.
2. If more than 10, process the 10 oldest and say which ones wait for next week.
3. Print the list with file sizes. Files over 20 KB are split by `## ` headings into parts you handle one at a time, upserting after each part.
4. Ask one question: "Process these N files? (yes / trim)". Wait for the answer. This is the cost gate.

## Phase 1. Know what exists

Run `python3 ingest.py --index` once and keep the JSON in mind for the whole run. It lists every concept slug, its name, aliases and one-line definition, plus the rejected list. A concept on the rejected list must never be proposed again under any name.

## Phase 2. One document at a time

For each inbox file:

1. Read it fully.
2. Decide which concepts it is about. A concept is something a colleague would recognise by name in a meeting: a process, an integration, a business entity, a rule, a catalogue. Classes, methods, fields, files and section titles are never concepts; they are anchors. Most short documents are about one to three concepts.
3. For every concept, check the index. If it already exists under any name or alias, use that slug. Read the current page `vault/concepts/<slug>.md` and write the MERGED body: everything the page already said that is still true, plus what the new document adds. This is an upsert. Never write a body that drops knowledge the page already had unless the new document contradicts it, and then record the contradiction in `conflicts` instead of silently picking a side.
4. Anchors: copy code identifiers, class names, file paths, config keys and ticket ids CHARACTER FOR CHARACTER from the document. Before listing one, confirm it exists in the code repo with a grep or the codebase-memory tool. An identifier you cannot confirm still goes in `anchors` if it is verbatim in the document, but add a line to `conflicts` saying it was not found.
5. Write one JSON file to the scratchpad in this exact shape, then run the upsert.

```json
{
  "model": "claude-code",
  "concepts": [
    {
      "slug": "existing-slug-or-empty",
      "name": "Business name as the text uses it",
      "kind": "entity | process | integration | concept | reference",
      "domain": "one of the domains in kb.json",
      "aliases": ["other names the text uses, Dutch or English"],
      "plain": "One sentence. What it is and why it exists. No code words.",
      "explain": "A short paragraph for someone new. An analogy is welcome.",
      "flow": "flowchart TD\n  a[Step] --> b[Step]",
      "anchors": ["ClassName", "app/Path/File.php", "CONFIG_KEY", "ABC-1234"],
      "read_next": ["slug-of-related-concept"],
      "conflicts": ["Sentence describing a contradiction or an unconfirmed claim"],
      "change": "one line for the changelog: what this document added"
    }
  ]
}
```

```bash
python3 ingest.py --from-json <scratch>/<name>.json --source vault/01_unprocessed/<file>.md
```

### Notes from Tower Control

An inbox file whose front matter starts with `source: tower-control` is a note about one finished task, not a document. Hiren wrote its debrief and cockpit notes while working. Treat them as field notes:

- They add what was seen: how something really behaves, a gotcha, a decision. Merge that into the page it belongs to. Most notes touch one or two existing pages. Create a page only when the note explains something a colleague would look up by name.
- When a note contradicts a page or a document, add a line to `conflicts` that names both sides. A note never overrules a document by itself, and a page keeps its text until the code or Hiren settles it.
- `airline_name` is a hint for `domain`, nothing more. `ticket` may go in `anchors` only as its bare id, and only if that id is in the note.
- Plan notes say what was intended, not what is true. Do not write them down as facts.
- A note that teaches nothing lasting is upserted with an empty `concepts` list. That archives it and leaves the pages alone.

Pages may show a section "From the tower (waiting for the next ingest)". `ingest.py --attach` put it there and the upsert of that note removes it. Leave it out of the merged body.

Rules for the fields:

- `flow` only for kind `process` or `integration`, and only when the document describes a sequence. First line must be `flowchart TD`, `flowchart LR` or `sequenceDiagram`. No `style`, `classDef`, `click`, or `<br>`. Node ids are letters and digits only. Labels with spaces go in square brackets. An invalid diagram is dropped by the script, so keep it simple.
- `plain` is the line shown in the index and read aloud by the query assistant. Make it stand alone.
- `read_next` lists slugs from the index, or new slugs from this same run. Unknown slugs render as "suggested", which is fine.
- `change` is the changelog line. "created" for a new page is added automatically; for an update say what changed.

The script prints created, updated, conflicts, dropped anchors and unlocated anchors per file. If it reports an anchor dropped that you believe is real, the anchor was not verbatim in the document; do not fight it.

## Phase 3. Validate against the code

Run `python3 validate.py --json`. It checks every anchor on every page against the repo and marks pages `stale` (an anchored file changed since the last run) or `dead-anchor` (symbol or file gone).

Then, for at most 5 flagged pages, oldest `validated` date first:

1. Read the page and the current contents of its anchored files.
2. Decide per claim: still true, no longer true, cannot tell.
3. Write a JSON as in Phase 2 with `"validated": true` at the top level next to `"model"`, the corrected body, contradictions in `conflicts`, dead anchors removed from `anchors`, and `change` set to `validated against <commit>`.
4. Upsert it with `--source vault/concepts/<slug>.md`.

Pages beyond the cap stay flagged for next week. Say so.

## Phase 4. Hand over

Print the review note path from `python3 ingest.py --review` and a five-line summary: files processed, pages created, pages updated, conflicts, pages still flagged. Tell Hiren that junk pages are deleted with `python3 ingest.py --reject <slug>` so they never come back. Stop. Do not commit.
