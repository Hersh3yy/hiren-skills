# Building the deck with the Slides artifact type

The Slides type brings its own instructions when you create a deck, and they change over time. Where they differ from this page, they win. This page holds what tripped earlier decks.

## Order of work

1. `Artifact` with `action: "quickstart"` and `intent: "slides"`, then create the deck from the type it names.
2. Write the index with the full slide order, the shared stylesheet and the cover, and publish those together.
3. Write the rest three slides at a time and publish as you go.
4. Check for overflow with `preview_deck.py`, fix, publish, then give the link.

## Put the look in one stylesheet

Keep slides to content and put the look in classes in the deck's shared CSS. Two whole decks were built from this small kit:

- `.card` with color variants, `.pill` with variants for the jobs color has (AI, code, the reader, waiting, later).
- `.row`, `.col`, `.grid2`, `.grid3`, `.grid4` for layout.
- `.flow`: a row of cards with arrows between them, with smaller type and padding because five cards in a row are narrow.
- `.rowcard`: a big number beside one sentence, for lists of choices or questions.
- `.uml`: a pinned box with a header, a table name and two attribute lines.
- `.in`: things arrive in reading order when the slide opens.

Arrival without clicks:

```css
.in { animation: rise 500ms both; animation-delay: calc(var(--i) * 110ms); }
@keyframes rise { from { opacity: 0; transform: translateY(28px); } to { opacity: 1; transform: translateY(0px); } }
```

Each element gets its turn with `style="--i:2"`. The plain rule is the finished look, so stills and exports show everything. For a step the presenter paces, use `class="fragment"`. Older decks without a shared stylesheet used `data-build-in`; new decks do not.

## Space is the main risk

Text that runs off a slide is the most common fault, and estimates by eye are wrong. Count before writing, then measure.

- With a footer line, a slide has about 790 px of height inside its margins. An eyebrow, a one-line title and the gaps take about 170 of it.
- Five cards in a row leave about 230 px of text width each. Use short words, 25 px text and 30 px card titles there. A word wider than its box breaks in the middle.
- Four cards in a row leave about 330 px: roughly 24 characters a line at 27 px.
- A card is its padding plus lines times size times line height. When it does not fit, cut words or split the slide. Nothing goes below 24 px.

## Flows

- An arrow between two cards is `<x-shape kind="arrow-right">` as a child of the row, about 40 by 24 px.
- "And round again" is an `arrow-left` shape that stretches under the row, with a short label beside it.

## Class diagram

- Each class is a pinned box with a fixed left, top, width and height: a colored header with the class name, the table name in a monospace face, two lines of attributes.
- Lines are `<x-connector x1 y1 x2 y2 head="end">` in slide coordinates. `route="elbow"` steps around boxes.
- A slide takes at most 24 pinned things, lines included. Eight boxes and seven lines fit. Leave out the `1` and `*` labels at the line ends and say what an arrow means in the "how to read" line.
- Keep everything between 128 and 1792 px across and above 952 px down.
- For a ticket, mark new and changed members with a small pill.

## Sequence diagram

At most six participants across the top in boxes of about 250 px, dashed lifelines, at most eight messages about 70 px apart, each a solid arrow with its label just above it. Returns are dashed. Use short display names in the boxes and put the real class names in the speaker notes.

## Pictures

Upload a screenshot as an asset and use the address that comes back exactly as given. Say on the slide when a screenshot shows demo data.

## The check

```bash
python3 preview_deck.py <deck-root> <out.html>
```

`<deck-root>` is the folder that holds `project/`. Open the page in a browser (through a local static server if the browser will not open local files). The top of the page and the tab title say which slides run past the safe area or hold text wider than its box. Shapes, connectors and uploaded pictures do not draw there; that is expected.

## A look that worked

A starting point, to change with the subject: Outfit for headings and DM Sans for text, an off-white background, white cards with a soft shadow and a 6 px colored bar on top that says what kind of thing the card is, a two-tone gradient on dark slides, and one small drawing on the cover made from the subject itself (progress rings for a training app, a three-point chart for a game with three stats). Pastel-filled cards with hard drop shadows read as a children's book; avoid them.
