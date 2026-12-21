# Mermaid without syntax errors

Every `PROJECT.md` Guide carries at least one Mermaid diagram, and it must render. Mermaid fails
the whole block on one bad character, so follow the safe subset below. When in doubt, keep labels
plain and quote anything with punctuation.

## The rule that prevents most breakage

**Quote any node label that contains punctuation.** Parentheses, slashes, commas, colons, `[]`,
`{}`, `<>`, `&`, backticks, or a leading number inside an *unquoted* label break the parser.

```
BAD:   App[QinipApp (per-frame logic/ui)]
GOOD:  App["QinipApp: per-frame logic then ui"]
```

Wrapping the label in `"..."` makes almost any text safe. Do it by default.

## Flowchart checklist

- Declare a direction: `flowchart TD` (or `LR`). Use `flowchart`, not the older `graph`.
- Node ids are bare identifiers (`A`, `PB`, `worker1`) — no spaces, no punctuation. The *label*
  is the quoted part: `PB["PlaybackEngine: cpal thread"]`.
- Never name a node `end` (lowercase) — it's a reserved word. Use `End`, `done`, `finish`.
- Edge labels: `A -->|"decode then analyze"| B`. Quote the label if it has punctuation; never put
  a raw `|` inside it.
- One statement per line. Don't chain with `;`.
- Avoid literal `"` inside a quoted label; use `#quot;` or rephrase. For a line break in a label
  use `<br/>`.

## Sequence diagram checklist

- `sequenceDiagram`, then `participant X as "Nice Name"` (quote names with punctuation).
- Arrows: `->>` (solid), `-->>` (dashed reply). Message text is free-form but keep punctuation
  light — avoid `:` beyond the one Mermaid uses to start the message, and avoid `;`.
- `activate`/`deactivate` must balance. `alt`/`loop`/`opt` blocks must close with `end`.

## Safe starting patterns

Architecture:

```mermaid
flowchart TD
    UI["UI layer"] --> App["App core"]
    App --> Store["Data store"]
    App -->|"async job"| Worker["Background worker"]
    Worker -->|"results via channel"| App
```

Sequence (an event round-trip):

```mermaid
sequenceDiagram
    participant OS as "Operating system"
    participant App as "App"
    OS->>App: event
    App->>OS: state update
```

## Before you commit the map

Read the diagram back once and check: direction declared, every label with punctuation quoted, no
node called `end`, no raw `|` or unescaped `"` inside labels, every `alt`/`loop`/`opt` closed. If a
renderer is handy, paste it in; otherwise the checklist above catches the common failures.
