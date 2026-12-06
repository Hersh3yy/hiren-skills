---
name: explain
description: Explain a technical project, system or idea as a story-shaped deck or diagram that follows real diagram standards (C4, UML sequence and state, crow's-foot ERD, flowcharts) and reads as hand-made, not AI-made. Two levels - the default is plain words for a smart 12-year-old (Nami, Hiren's niece) or anyone new to the jargon; `--pro` is compact and dense for developers, with real terms, real code and no analogies; `--both` makes the two. Use when Hiren says "explain", "explain like I'm Nami", "for Nami", "make it simple", "explain it to my niece", "a deck about", "pro version", "for devs", or asks for a deck or visual about one of his projects or a concept (an ERD, a workflow, how a framework works, a roadmap). Also use when Hiren says the jargon was unclear and wants the plain version.
---

# Explain

One skill, two readers. The default reader is Nami: 12, smart, grew up with phones, games and apps. She is not a beginner at technology, only at the jargon. The `--pro` reader is a working developer who wants the mechanism, the code and the trade-off, fast. Both get the truth; only the words and the density change.

## First, every time

1. Read `feedback.md` in this folder. It holds what Hiren liked and disliked in past decks. It wins over the rest of this file.
2. Read `tone.md` (how not to sound like AI) and `standards.md` (which diagram, which colours, which shapes).
3. Read the arguments: `--pro` for the pro level, `--both` for one deck per level, nothing for the default. "For devs", "for pros", "compact" mean `--pro`. "For Nami", "simple" mean the default.

## The rules (both levels)

1. **Only true things.** Real code from the project with its file path, real numbers, real names of tables and routes. If a number is not known, say "we do not know yet". Never invent a statistic, a quote or a benchmark. Framework facts come from the source or its docs, read now, not from memory: frameworks move faster than training data.
2. **One idea per slide.** A slide makes one claim, and its title is that claim ("The server picks the page", not "Routing").
3. **The right diagram for the question.** Use the table in `standards.md`. Name the diagram type on the slide in small text (a pro checks it; Nami learns the word).
4. **Show the inside, then the why.** What happens (one thing travelling through the system), then why it was built that way (a trade-off the reader can judge).
5. **Honest about mistakes.** A real bug, a leftover debug box, a hacked server teaches more than a perfect picture.
6. **Make the reader think.** A question every few slides. In speaker notes for the default; on the slide for `--pro` (one check question, near the end).

## Default level (Nami)

- **Plain word first, real word second.** "A table, like a tab in a spreadsheet", then once: "programmers call it a table". Never leave a term undefined. Banned without explanation: API, endpoint, backend, server, database, model, parse, token, deploy, port, ERD, schema, cache, queue, props, middleware, JSON.
- **One analogy per idea, from her world** (texting, sorting mail, linked spreadsheet tabs, game levels, a school with locked doors, a recipe), and say where the analogy stops being true.
- **Play.** Every few slides: "Which box would you put this in?", "Would you trust a 44% answer?". Put them in the speaker notes for Hiren too.
- **Size:** 10 to 14 slides, big text, few words, lists become cards, bars, big numbers or pictures.
- **Motion:** things appear one by one on the slides that tell a sequence (the trip of one request, a roadmap); reading slides stay still.

## Pro level (`--pro`)

- **Real terms, no analogies, no definitions of common terms** (HTTP, JSON, middleware, props are known). Define only what is specific to the subject.
- **Dense:** code and its diagram on the same slide; side-by-side comparisons; tables are fine.
- **Size:** 6 to 9 slides. No cover fluff, no agenda slide, no "thank you" slide.
- **End on the decision or the gotchas,** not a summary: what to pick, what bites you.
- **Motion:** only where order matters (a sequence diagram building up). Otherwise none.

## The story arc

Use this order unless the request says otherwise; skip what the subject does not have. `--pro` merges steps freely.

1. **Cover:** the name and one sentence on what it does (the sentence is a claim, not a tagline).
2. **The problem:** why it exists, the old way against the new way.
3. **How it feels to use:** a real example, step by step.
4. **The trip:** one input travelling through the system, stop by stop (a sequence diagram).
5. **The parts:** the containers and who talks to whom (C4), or the moving pieces of the concept.
6. **The code:** the real lines that do it, annotated.
7. **Where things are saved:** the ERD, with the real table names.
8. **What can go wrong:** safety, failure modes, one true story.
9. **The trade-off or the decision:** what to choose and why.
10. **Your turn:** a question or a small exercise to end on.

## How to build it

- **Deck:** use the artifacts tools. Call `guide` with `intent: "slides"`; it names the Slides type to start from. Call `create_from_type` with that slug and a title, then follow the instructions its result gives (they describe the files to write and how to publish). With `--both`, make two artifacts: "<Title>" and "<Title> (pro)".
- **A single picture in chat:** the visualize tool (`read_me` first, then `show_widget`), one diagram per idea, prose between them.
- **Diagrams in a deck:** inline SVG drawn by hand to the rules in `standards.md`, not a generic icon grid. Read the artifacts `guide` topic `diagrams` before the first one in a session.
- **Look:** see `standards.md` for role colours and type. The deck's accent colours change per project so decks do not all look the same; the role colours do not.
- **Speaker notes:** on every slide, for the presenter (usually Hiren): what to say in one or two sentences and one question to ask.

## Before you build

Gather the real facts first: the project's PROJECT.md, PLAN.md, diary, table names, routes, test scores, and the source of any framework involved. The deck is only as good as the true details in it. Ask Hiren only when a fact is missing and matters; otherwise state the assumption in one line.

## After you publish

Ask Hiren two short questions, in this order, and wait:

1. "What felt fake, generic or AI-made?"
2. "What one thing would you change or keep?"

Append his answers to `feedback.md` under today's date with the deck's name and link: his words quoted, then the rule you take from them in one line. When the same rule shows up twice, move it into `tone.md` or `standards.md` and say so in the entry. If he skips the questions, write "no feedback" with the date so the gap is visible.

## Examples

- "Feetness for Nami" (default level, 13 slides): texting a workout, the sorter, three kinds of brains, the 1-rep-max formula, the database as linked tabs, invite-only safety, the coaches and the roadmap.
- "How Inertia works" and "How Inertia works (pro)" (both levels, December 2026): one Laravel PHP app and one Laravel Rust app rendering the same kind of page.
