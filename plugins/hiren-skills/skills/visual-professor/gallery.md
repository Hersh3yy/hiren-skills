# Gallery: patterns that worked

Read before building. Newest first inside each pattern. Each pattern: the question it answers, how it was built, the numbers that worked, the traps. Add to it after every run.

Slides are 1920×1080 with 128 px margins, so the content area is 1664×824. A title (52 px) plus the diagram-type line (24 px monospace) takes about 125 px; a pinned diagram host of 610 to 640 px fits under it.

## Bars with a verdict column

**Answers:** how fast, how big, compared, when the numbers alone would mislead.
**First used:** 2026-12-20, "Local models on a 16 GB Air (pro)", slide 2.

- A CSS grid: name, one bar column per measure, then a column of words saying what each row actually did. The words are the point; the bars support them.
- Bars are `<div>`s with a pixel width worked out from one scale per column (8 px per token a second, 24 px per GB), 30 px tall, one hue, the value in text after the bar. Never two measures on one axis: two columns, two scales.
- Arrival animation: a `clip-path: inset(0 100% 0 0)` to `inset(0 0 0 0)` wipe with `opacity:0` in the first frame, 600 ms, staggered 120 ms a row. Animating width or `scaleX` is not reliable in Slides.
- Trap: a model that failed to load gets a sentence under the chart, never an empty or zero bar.

## Name decoder

**Answers:** what does this long name (a model file, a package, a route, a branch) consist of?
**First used:** 2026-12-20, same deck, slide 4.

- The name split into chips in large monospace on one grid row; under each chip, one short note. Column widths follow the notes, so they are uneven on purpose.
- Below a rule: a small table of the suffixes other people add, and one hand-written line with a pick.
- Trap: a chip's note that guesses. If a part of the name was not looked up, say "not checked" in the speaker notes and keep it off the slide.

## Pipeline with a travelling dot

**Answers:** how does one thing get from the outside into the running system?
**First used:** 2026-12-20, same deck, slide 3.

- Five boxes of 296×260 at lefts 0, 342, 684, 1026, 1368; straight connectors in the 46 px gaps at the boxes' mid-height.
- The dot: one `<svg>` the size of the row, listed before the boxes so they paint over it, holding a circle with `<animateMotion path="M0 0 L1072 0" dur="6s" repeatCount="indefinite">`. The circle's own `cx`/`cy` is the path's start, and the path begins at `M0 0`. The dot shows only in the gaps, which reads as "hopping" between stages.
- Underneath, use the spare height for a second small picture (here: six file sizes as bars).

## Flowchart pinned to the slide

**Answers:** what do I do, and where do I choose?
**First used:** 2026-12-20, same deck, slide 5.

- Diamonds need a group (`<div data-group>` holding the shape and its one-line label), and groups only work pinned to the slide, so the whole flowchart is pinned to the slide in canvas pixels: diagram area x 128 to 1792, y 240 to 940. Title and type line are pinned too.
- A 320×120 diamond holds 12 characters at 24 px. Start and end are stadiums (`border-radius:60px`).
- Yes and no labels sit beside the line, 12 px clear of it.
- Trap: "A question comes up" wrapped out of a 280 px stadium. Break a two-line label yourself with `<br>` and drop the tall `line-height`.

## C4 on a nine-box grid

**Answers:** what runs where, and what leaves the machine?
**First used:** 2026-12-20, same deck, slide 6.

- Host 1664×640. Person at the left edge, the app next to it, then two columns of containers at lefts 860 and 1384. Outside systems get a dashed border and grey, and sit where their arrow is short.
- Every box: name, `[type]` in monospace, one real detail (a file name, a size on disk).
- A route that would cross a box is drawn as three straight segments through the gap between columns, only the last with a head.
- Labels are one or two words; a label must be at least 8 px from every line and box, so the gap sets the label's length. A 140 px gap holds about seven characters.
- A legend row under the diagram, colours named in words.

## Staged sequence

**Answers:** in what order do the parts talk, and where is the wait?
**First used:** 2026-12-20, same deck, slide 7.

- Five lifelines centred at 140, 500, 860, 1200, 1524; heads 260×64; messages every 65 px from y 120. Activation bars are 16 px wide; arrows start and end on the bar's edge, not the lifeline's centre.
- Calls solid with a filled head, replies dashed with an open head, every message numbered.
- Each message's line and label share a class with `animation: appear 380ms both; animation-delay: calc(var(--i) * 300ms)`, opacity only. Eight messages finish in under three seconds.
- Labels get the slide's background colour and 6 px side padding, so the lifelines they cross do not strike through the text.

## Decision slide

**Answers:** what do I pick, and what can still bite?
**First used:** 2026-12-20, same deck, slide 8.

- Left: a three-column table (when, what, size) with "not checked" where that is the truth. Right: a short numbered list of what can still go wrong. Bottom: one dark band with a check question whose answer needs a measurement.

## Checking the result

- `preview_deck.py <deck folder> <output folder>` builds contact sheets (four slides an image) with the system Chrome and draws stand-ins for connectors, diamonds and icons. It shows wraps and overflow; it does not show the editor's exact line breaks. Animations are frozen at their end state.
