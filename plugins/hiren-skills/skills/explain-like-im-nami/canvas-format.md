# The canvas format (Prezi-like)

One large HTML page. The story is laid out in space as a handful of stops, and the view glides and zooms from one stop to the next. Use it when someone asks for it, or when the story is spatial: a journey, a map of a system, a before and after seen from above. It is a web page, so it cannot be downloaded as PowerPoint. Say that when you offer it, and make slides instead when a file is needed.

## How to build one

1. Start from `canvas-template.html`. It is a complete page: stops, a dotted path through them, keyboard, click, swipe, an overview, a stacked layout on phones, and no motion for readers who turned motion off.
2. Each stop is a `<section class="stop" data-x data-y data-scale>`. `data-x` and `data-y` place its top-left corner on the plane in pixels. `data-scale` makes a stop bigger or smaller than the others, which is what makes the camera zoom: a detail drawn at 0.4 feels like looking closer.
3. Lay the stops out so the route itself says something: left to right for a journey, a big overview stop with small detail stops inside or beside it, a loop for a cycle. Keep the path free of crossings.
4. Seven to twelve stops. One idea per stop, the same rules for words, truth and pictures as for slides.
5. Publish it as an ordinary HTML artifact and follow the artifact design guidance for titles, theming and phone widths.

## What to keep from the template

- The stacked layout below 720 px. A zooming canvas is unreadable on a phone.
- The overview key. Readers get lost in space more easily than in a deck.
- The reduced-motion rule. Large moving surfaces make some people ill.
- The address ending in `#3` for the third stop, so a stop can be linked.

## What it is not good for

Dense reference material, anything that will be printed, and readers who will skim. A deck is easier to skim and to hand on.
