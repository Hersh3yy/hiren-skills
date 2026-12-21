# Standards: which diagram, which look

Pick the diagram by the question the slide answers. Use the real notation, kept light. Put the diagram type in small text on the slide ("UML sequence diagram"), so a pro can check it and a beginner learns the word.

## Which diagram for which question

| The question | Diagram | Notation that must be right |
|---|---|---|
| What talks to what? | **C4 model**: System Context (level 1), Container (level 2); Component (level 3) only when the code inside one container is the point | Every box: name, `[type: technology]`, one line on what it does. Every arrow: a verb and, at pro level, the protocol ("sends visit, XHR + JSON"). Title says the level and the scope. A legend. |
| In what order do things happen between parts? | **UML sequence diagram** | Lifelines top to bottom, time runs down. Solid arrow with filled head = call or request. Dashed arrow = reply. Activation bar while a part is busy. Number the messages when there are more than four. |
| What is saved and how is it linked? | **Crow's-foot ERD** | Real table names. Primary key marked (PK), foreign keys (FK). Crow's-foot ends: one bar = one, crow's foot = many, circle = optional. Only the columns the story needs. |
| What states can one thing be in? | **UML state machine** | Filled dot = start. Rounded boxes = states. Arrows labelled `event [guard] / action`. Ring dot = end, if there is one. |
| What steps and choices does a process take? | **Flowchart** (ISO 5807 shapes) | Stadium = start or end. Rectangle = step. Diamond = decision, its exits labelled yes / no. Parallelogram = input or output. |
| How is the code shaped (types, inheritance)? | **UML class diagram**, only when the code structure is the point | Three compartments (name, fields, methods), hollow triangle = inherits, dashed hollow triangle = implements, diamond = owns. |
| When does what happen (plans, history)? | **Timeline or roadmap** | Done, now, next, later, with real dates where they exist. |
| How much, compared? | **Bar chart** (see the dataviz skill when it is available) | Axis starts at zero, real numbers labelled on the bars. |

Not every slide needs a diagram. A big number, a short code block or one sentence is often better. Never draw a diagram where a sentence does the job.

## Visual language (the same in every deck)

**Colour means role.** These five do not change between decks; each deck picks its own accent colours for everything else.

| Role | Colour | Hex (light background) |
|---|---|---|
| Person (user, reader, admin) | pink | `#E0457B` |
| Browser and frontend code | violet | `#6A4BE8` |
| Server and backend code | teal | `#0E9E8E` |
| Data store (database, cache, files) | amber | `#E0A100` |
| Outside system (third-party service, other app) | grey | `#7A7F8C` |

For a dark background, lighten each one so it keeps 4.5:1 contrast against the background. Text on a role colour is white or near-black, whichever passes contrast.

**Shapes mean kind.**

- Person: a round head over a rounded body, or a circle.
- Application or container: a rounded rectangle.
- Database: a cylinder.
- Queue or stream: a pipe (a rectangle with a curved end).
- Decision: a diamond.
- Code: a monospaced block with the file path above it.

**Arrows mean flow.**

- Solid line, filled head: a request or call.
- Dashed line, open head: a reply, or something asynchronous.
- Every arrow carries a short verb label ("asks for page", "returns JSON"). No unlabelled arrows.
- Arrows run left to right or top to bottom, in the reading order of the story.

**Type.** One sans for headings and text, one monospace for code. Code at 24 px or larger on a slide, with ligatures off (`font-variant-ligatures: none`), so `->` and `=>` show as typed. File paths in monospace, small, above the code block. A handwriting face (Caveat) only for annotations.

**Annotations.** Hand-placed notes beside code or diagrams (a short line pointing at one token, a margin note, a circled value) instead of generic callout boxes. They are what make a slide look made by a person.

## Two levels

| | Default | `--pro` |
|---|---|---|
| Reader | Smart beginner (Nami, 12) | Working developer |
| Words | Plain word first, real term second | Real terms only |
| Analogies | None by default; one only when a plain description fails, with where it stops being true | None |
| Slides | 10 to 14, or the limit the person sets | 6 to 9 |
| Density | One idea, big text | Code and diagram on one slide, tables allowed |
| Diagrams | Simplified notation, fewer elements, the type named in small text | Full notation: protocols on arrows, PK/FK, guards |
| Questions | Every few slides, in the speaker notes | One check question near the end, on the slide |
| Ending | A question or a game | The decision, or the gotchas |

`--both` builds one artifact for each level. Same facts, same code, same diagrams; only density and words differ. Build the pro deck first (it forces the facts to be exact), then widen it into the default deck.
