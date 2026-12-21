---
name: harvest
description: End-of-session knowledge harvest straight into the knowledge base. Uses what this conversation already read (code, tickets, data, docs) to write finished concept pages in the RAGgamuffin vault, merging with what the vault already knows, so nothing is looked up twice. Keeps only durable, uncoupled knowledge (business flow, who uses it, where it lives in code, rules, gotchas, decisions), never the session's own story. Use when Hiren says "harvest", "/harvest", "save what we learned", "put this in the knowledge base", "end of session", or closes a working session on any project with a kb.json.
---

# Harvest

This session already paid to read the code. Harvest spends that, not new tokens: you write finished concept pages from what is in the conversation, and the scripts check and store them. No inbox round trip, no re-reading on Thursday.

You are the judgment. `ingest.py` is the rules: it resolves slugs and aliases, verifies every anchor against the evidence text and the repo at `origin/master`, renders the page, keeps the changelog and ledger. Never write into `vault/concepts/` or the ledger yourself.

## 1. Find the vault

`kb.json` in the current directory or a parent, else `~/Herd/RAGgamuffin/kb.json`. Below, `RAG` is that folder; run every script from there. If the session's repo is not that kb's `code_repo`, say so and ask before going on.

## 2. Know what exists

```bash
cd RAG && python3 ingest.py --index
```

Note every slug, name and alias. A concept on the `rejected` list is never proposed again under any name.

## 3. Sift the conversation

List facts this session established. Keep a fact only if it is:

- standalone: makes sense without this ticket, branch or chat;
- durable: how things ARE, not what we DID ("a property has no pass date until the notary confirms, so readers must handle null", not "fixed the null check");
- grounded: came from code, data or a document actually read here. Inferred but unconfirmed goes in `conflicts` as an open question;
- not obvious from a class name.

Never keep secrets, tokens, customer names, emails, IBANs, BSNs, addresses, real ids or any production data. Use the shape of data, not data.

If nothing survives, say "Nothing standalone to harvest" and stop.

## 4. Group into concepts and merge

A concept is something a colleague names in a meeting: a process, integration, entity, rule, catalogue. Classes, methods and files are anchors, never concepts. Usually one to three per session.

For each concept that already exists (by slug or alias), read `RAG/vault/concepts/<slug>.md` and write the MERGED body: everything still true on the page plus what this session added. Do not drop existing knowledge unless the session proved it wrong; then say so in `conflicts` and correct the body. A dead anchor you proved wrong goes in `remove_anchors`.

## 5. Write the evidence file

`RAG/vault/03_meta/harvests/<YYYY-MM-DD>-<topic-slug>.md`. This is the source the script verifies anchors against, so every identifier you put in `anchors` must appear in it character for character. Shape:

```markdown
# <topic>
_Harvested <date> from a session on <repo>, context: <one neutral line>._

## Facts
- <fact> (`Identifier` in `app/Path/File.php`)
...
## Open questions
- ...
```

Confirm each identifier first with `git -C <code_repo> grep -l -F -e '<identifier>' origin/master -- '*.php' '*.graphql' '*.js' '*.ts' '*.vue'` unless this session already saw it in that file.

## 6. Write the concept JSON

Scratchpad file, same schema as `/ingest-inbox`:

```json
{"model": "claude-code", "concepts": [{
  "slug": "existing-slug-or-empty",
  "name": "Business name",
  "kind": "entity | process | integration | concept | reference",
  "domain": "one of kb.json domains, or architecture",
  "aliases": ["other names, Dutch or English"],
  "plain": "One sentence, what it is and why it exists, no code words.",
  "explain": "Short paragraph for someone new. Analogy welcome. Gotchas belong here.",
  "flow": "flowchart TD\n  a[Step] --> b[Step]",
  "anchors": ["ClassName", "app/Path/File.php"],
  "remove_anchors": [],
  "read_next": ["slug"],
  "conflicts": [],
  "change": "one changelog line: what this session added"
}]}
```

`flow` only for a real sequence: first line `flowchart TD`, `flowchart LR` or `sequenceDiagram`, no styling, ids letters and digits.

## 7. Show, then store

Show Hiren one line per concept: NEW or UPDATED, slug, the `plain` sentence, and what changed. Ask "Store these?". On yes:

```bash
cd RAG && python3 ingest.py --from-json <json> --source vault/03_meta/harvests/<file>.md
python3 validate.py
```

Report the script's summary line and any dropped or unlocated anchor in plain words. Stop. Do not commit.
