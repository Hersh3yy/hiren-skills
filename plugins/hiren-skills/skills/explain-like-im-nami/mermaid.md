# Mermaid: the same standards, written as code

`standards.md` says which diagram answers which question and what the notation must get right. This file says how to write that in Mermaid. Use it whenever the diagram lands in a markdown file (a vault page, a README, a note) or in a chat that draws Mermaid, and whenever a local model draws. Decks and the canvas keep hand-drawn SVG.

`explain-like-im-nami` and `visual-professor` both use this file. Do not copy it into either.

Every example below was rendered on Mermaid 11.4.1, the build inside Obsidian 1.10.3, and on Mermaid 12.1.0, on 2026-12-24. Write for 11.4.1. The measurements behind the rules are from a test of ten local models on the same date.

## Which Mermaid diagram for which question

| The question | Mermaid diagram |
|---|---|
| What talks to what? (C4) | `flowchart LR` with a `subgraph` as the system boundary |
| In what order do things happen between parts? | `sequenceDiagram` |
| What is saved and how is it linked? | `erDiagram` |
| What states can one thing be in? | `stateDiagram-v2` |
| What steps and choices does a process take? | `flowchart TD` |
| How is the code shaped? | `classDiagram` |
| When does what happen? | `timeline` |
| How much, compared? | `xychart-beta` with `bar` |

How the notation from `standards.md` maps:

- C4: each box holds the name, `[type: technology]` and one line on what it does, split with `<br/>`. Each arrow has a verb, and at pro level the protocol. Do not use `C4Container`: it rendered for 1 of 4 local models, the flowchart form for 3 of 4.
- Sequence: `->>` is a call, `-->>` is a reply. `+` and `-` after the arrow, or `activate` and `deactivate`, draw the activation bar. `autonumber` when there are more than four messages. `alt` / `else` / `end` for outcomes. `actor` for a person.
- ERD: `MEMBER ||--o{ ORDER : places` is one to zero or many, `ORDER ||--|{ ORDER_LINE : has` is one to one or many. Mark `PK` and `FK` after the column: `int member_id FK`. Real table names, only the columns the story needs.
- State: `[*] --> draft` is the start, `signed --> [*]` the end. The label goes after a colon: `draft --> sent: send [has signer] / mail link`.
- Class: `Document <|-- Offer` inherits, `Signer <|.. Offer` implements, `Offer *-- Line` owns. `<<interface>>` goes inside the class.
- Timeline: one line per period, `2026-11 : Order API live`. Real dates where they exist.
- Bars: start the y-axis at zero, `y-axis "rendered" 0 --> 9`. It does not print the values on the bars, so give the numbers in a table beside it. For anything a reader has to check, use a real chart tool.

## Shapes and arrows in a flowchart

- Person, a circle: `user(("Member"))`
- Application or container, a rounded rectangle: `api("Order API")`
- Database, a cylinder: `db[("orders")]`
- Queue, a stadium with the word queue in the label: `jobs(["mail jobs<br/>[queue: Redis]"])`
- Start or end of a process, a stadium: `start(["Message arrives"])`
- Step, a rectangle: `run["Run the command"]`
- Decision, a diamond: `known{"Known command?"}`. Label both exits.
- Input or output, a parallelogram: `read[/"Read the text"/]`
- Request or call, a solid arrow: `a -->|"sends order"| b`
- Reply or something asynchronous, a dashed arrow: `a -.->|"queues mail"| b`

Every arrow carries a short verb. Arrows run in the reading order of the story.

## Role colours

Paste these five lines at the top of a flowchart and tag each node with `:::role`. The text colour on each is the one that passes 4.5:1 contrast.

```mermaid
flowchart LR
  classDef person fill:#E0457B,stroke:#B0305C,color:#111111
  classDef frontend fill:#6A4BE8,stroke:#4A30B8,color:#FFFFFF
  classDef backend fill:#0E9E8E,stroke:#0A7468,color:#111111
  classDef data fill:#E0A100,stroke:#A87900,color:#111111
  classDef outside fill:#7A7F8C,stroke:#575B66,color:#111111

  user(("Member<br/>[person]")):::person
  mail["Mail service<br/>[outside system]"]:::outside
  subgraph shop ["Web shop [system]"]
    web("Shop page<br/>[container: Vue]<br/>shows the basket"):::frontend
    api("Order API<br/>[container: Laravel]<br/>checks and saves orders"):::backend
    db[("orders<br/>[database: Postgres]")]:::data
    jobs(["mail jobs<br/>[queue: Redis]"]):::data
  end
  user -->|"fills basket"| web
  web -->|"sends order, JSON"| api
  api -->|"saves order"| db
  api -.->|"queues mail"| jobs
  jobs -.->|"sends receipt"| mail
```

Role colours work in flowcharts only. In a sequence, state, ER or class diagram, put the role in the name and leave the theme colours alone. Meaning is always also in words.

## Seven syntax rules

These fix most broken diagrams. With them, local models of 7B and larger rendered 44 of 45 diagrams; without them, the most common failure was an unquoted label such as `C[Compressor (sidechain)]`, and the second a participant name with a space.

1. Put every node label in double quotes: `A["Kick drum (track 1)"]`, `B{"Louder than threshold?"}`.
2. Node ids are short plain words or letters without spaces: `A`, `kick`, `api`.
3. Text on an arrow goes like this: `A -->|"yes"| B`.
4. In a sequence diagram, give a participant with a space an alias: `participant AS as Auth Service`.
5. Use `alt` / `else` / `end` for alternative outcomes in a sequence diagram.
6. Draw only the connections the material describes. No extra arrows.
7. No comments, notes or explanations inside the code block.

## Around the diagram

- One line under each diagram in italics: the type and how to read it. "UML sequence diagram. Read top to bottom; a dashed arrow is a reply."
- Write every arrow from the earlier box to the later one. Mermaid lays boxes out by arrow direction, so one arrow written backwards (`viewer --> page` for "the viewer reads the page") pulls a box to the wrong side and crosses the lines. Turn the verb instead: `page -->|"is opened in"| viewer`.
- One diagram answers one question. Eight to ten boxes is the limit before it stops being readable in a note.
- Mermaid only inside the fence. No `<style>`, no inline SVG and no HTML in the page around it: Obsidian's sanitizer removes `<style>` tags, and Msty's keeps only the `svg`, `g` and `path` tags of an inline SVG (both read from the app bundles, not seen on screen).
- When a drawing needs what Mermaid cannot do, save it as a `.svg` file beside the page and embed it as an image.
- Before handing a page over, check every block against the seven rules. Render it when a Mermaid renderer is at hand, and say so when it was not rendered.
- Msty draws Mermaid only when its "Mermaid Diagrams" rendering module is switched on.

## What a local model can and cannot do with this

Measured, three runs per task, with the seven rules as system prompt.

- Models of 12B and larger drew the right structure 9 times out of 9. Models of 7B and 8B rendered almost every diagram but drew the right connections in 4 to 6 of 9, and none of them got an eight-node flow right. Read the arrows before you keep a diagram from a small model.
- Models of 4B and smaller did not improve with the rules.
- A local model given `local-card.md` keeps the story order. It does not pick a useful diagram on its own: the question has to name the diagram.
- A 12B model changed "9 of 9" into "100 percent" and wrote an invented size into a diagram. Check every number against the material.
