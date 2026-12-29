---
name: explain-like-im-nami
description: Explain a technical project, system, ticket or idea in plain, story-shaped words, with diagrams that follow real standards (C4, UML sequence and state, crow's-foot ERD). By default the answer stays in chat: short prose and one or two inline diagrams. `--prezi` (or "presentation", "deck", "slides", "canvas") makes the expanded version, a full story deck or a zooming canvas. `--page` writes one markdown page with Mermaid diagrams. Two levels - the default is plain words for a smart reader who does not know the jargon; `--pro` is compact and dense for working developers, with real terms, real code and no analogies; `--both` gives the two. Use this whenever someone says "explain", "explain like I'm Nami", "for Nami", "make it simple", "pro version", "for devs", "compact", "explain it to a kid", "I don't get the jargon", asks for a fun, visual or animated deck, a "prezi-like" or zooming presentation, or a deck for people outside the team such as a brainstorm or a kickoff, even if nobody mentions Nami.
---

# Explain like I'm Nami

Nami is 12, smart, and grew up with phones, games and apps. She is not a beginner at technology, only at the jargon. She likes color, movement and a presentation that reads like a story. She is the inspiration for this skill and its test: if Nami would follow it and stay curious, so will the colleague from another team, the designer, and the person who built the thing and is too close to it.

Treat the reader as clever. Simplify the words, never the truth.

## First, every time

1. Read `feedback.md`. It holds what Hiren liked and disliked in past decks, and it wins over the rest of this file.
2. Read `tone.md` (how not to sound generated) and `standards.md` (which diagram for which question, role colours, shapes, arrows). Before writing any Mermaid, read `mermaid.md` too: the same standards as Mermaid code.
3. If `local.md` sits beside this file, read it: the user's own company words, examples and work feedback. It is not part of the shared skill.
4. Read the arguments. `--pro` gives the pro level, `--both` gives one deck per level, nothing gives the default. "For devs", "for pros", "compact", "concise" mean `--pro`. "For Nami", "simple" mean the default.
5. Pick the size. `--prezi`, "presentation", "deck", "slides", "canvas" or "prezi" mean the expanded version, a presentation. `--page`, "vault page" or "markdown page" mean one markdown file. Without any of them, answer in chat. See "Pick the format".

## Two levels

The facts, the code and the diagrams are the same at both levels. Only the words and the density change.

- **Default.** Everything below applies as written.
- **`--pro`**, for a working developer who wants the mechanism, the code and the trade-off, fast:
  - Real terms, no analogies, and no definitions of common terms (HTTP, JSON, enum, pagination). Define only what is specific to the subject.
  - Dense: code and its diagram on the same slide, side-by-side comparisons, tables are fine.
  - 6 to 9 slides. No agenda slide, no "thank you" slide.
  - Full diagram notation: protocols on arrows, PK and FK marked, guards on transitions.
  - One check question near the end, on the slide. End on the decision or the gotchas, not on a summary.
  - Motion only where order matters.
  - The story still holds: open on what the reader wants to do, bring the trouble in early, and write every title as a claim.
- **`--both`**: write the pro version first, because it forces the facts to be exact, then widen it into the default one. In chat: two sections, pro first. As a presentation: two artifacts, "<Title>" and "<Title> (pro)".

The slide counts and slide rules in this file apply to the presentation. In chat, keep the story and the diagram rules and drop the rest.

## Start with the reader

Who reads changes what goes in. Work it out from the request; ask only when you cannot tell, and otherwise say in one line what you assumed.

- A curious kid: playful questions, examples from games, school and texting. No code.
- A non-technical adult (a creative, a stakeholder, a client): no code and no file names. They want to know what exists, what cannot change, what is open, and what is asked of them.
- The builder or a teammate: plain words and, small underneath, the real names of files, tables and classes. They have to find things afterwards, so every plain word must lead to a real one. End the deck with a short appendix of the handful of files to keep open, one line each on what to look for there.

Business words the reader already uses at work stay as they are, even in another language: a trainee at a Dutch lender knows the Dutch words for a final offer, a guarantor and a direct-debit mandate, so do not translate them; explain only technical jargon.

When one request has two readers, make two decks. A deck for the owner and a deck for a brainstorm with outsiders share facts but not much else.

## Tell a story, not a tour

A tour of parts is forgotten by the next morning. A story with a tension gets retold. So before any outline, write the tension in one sentence: someone wanted something, something stood in the way, something changed or is still unsolved. If you cannot write that sentence yet, keep reading the material; the deck is not ready to be outlined.

Then order the slides by what the reader needs next, not by how the system is built:

1. Open on a person and what they want.
2. Real life before anything technical: what happens between people (and their money or data) in three to five steps. A deck that opens on a raw data string loses its reader on slide one.
3. Show it working with one real example.
4. Bring the trouble in early: what is wrong, missing or surprising. This is what makes the reader want the inside.
5. Open the hood only as far as the trouble needs explaining. What happens first, then why it was built that way, as a trade-off the reader can judge.
6. End on what the reader can now do, and a question back to them. Add a "what's next" plan only when it is asked for.

Write each title as a sentence of the story. Someone who reads only the titles should get the whole of it.

For a project or an epic:

- Spend real time on the "before", but tell it as what people experienced (every line built its own, nobody could see who had signed). Leave the old code's internals out: a diagram of a code path the reader will never work on confuses more than it explains.
- Explain why the work exists as problems turned into requirements, one arrow per pair, leading straight into the design slide. A meta slide about why it became an epic or a project reads as filler.
- Make each "before" problem concrete with one real case from the old code: what was stored, and what that meant for the office. "One link per file" leaves trainees guessing; "one row per offer in the signatures table, with one signed_at, so a guarantor's signature could not be stored" does not.
- Say plainly what is shared and what stays per product. Trainees misread "keeps its own" as "some documents become shared".
- In a sequence diagram, the first arrow is the real trigger (a status change, a cron, a click), drawn from the actor who causes it. Steps that start "by themselves" make trainees ask what starts them.
- Show how cheap the next extension is with one real example: the actual config entry or interface, and the real size of the change it took (lines, files, commit).
- Keep to any slide limit the person sets; move detail into speaker notes rather than adding slides. A file appendix may sit outside the limit.

`story-arcs.md` has worked orders for a whole project, for one ticket or change, and for a brainstorm with non-technical people. Use them as starting points and drop what the subject does not have.

## Plain words, and an analogy only when it earns its place

Say the plain thing first and the real word second, once: "a table, like one tab in a spreadsheet; programmers call it a table". Never leave a term unexplained. The usual suspects: API, endpoint, backend, server, database, model, parse, classify, token, deploy, port, schema, cache, queue.

Use the words the team and the code use, one word per concept, and keep it across the deck: "documents" not "papers", "financing line" not "line", "sign request" not "round" when the code says SignRequest. A homemade shorthand reads as a hidden analogy and makes readers ask what it means.

Default to no analogy. Describe the real thing in plain words: "a check that runs before any AI sees the message" needs no doorman. An analogy is a second thing to learn, and a reader who has to find the real thing later is slowed down by story names that exist nowhere in the system. One reader of an early deck asked where the "label maker" was. It was a metaphor for a function, and that question is the failure this rule prevents.

Reach for an analogy only when a plain description fails: the mechanism is abstract and has no visible behaviour, or the reader has no footing at all. Then use one, once, say where it stops being true, and give the real name straight after. Do not rename the system's parts with story words, do not carry the analogy across the deck, and never run two.

When the subject itself is a metaphor, such as a game layer or a brand world, that is content, not an analogy. Still give one table that maps each of its words to real life and to what exists today.

## Only true things

- Framework facts come from the source or its docs, read now, not from memory: frameworks move faster than training data.
- Use real figures from the material: scores, counts, dates, prices. When a number is not known, write "we do not know yet". Mark estimates as estimates. Never invent a statistic to make a slide exciting.
- Quote people in their own words and say they are theirs.
- Be honest about mistakes and safety. A real story (a server that was broken into, an AI that guessed wrong) is more interesting than a perfect picture and explains why the design is the way it is.
- Keep real people's private details out of examples: names, e-mail addresses, account numbers, health details. The exception is a deck made only for the person they belong to.

## Show it

- Aim for about half the slides being pictures: one thing travelling through the system stop by stop, a before and after, a diagram of what is saved, a timeline or a road map.
- One idea per slide. Big type, few words. Turn lists into cards, bars, big numbers or a drawing.
- Give color a job and keep it: for example one color for "an AI does this" and another for "ordinary code does this".
- Use a UML diagram when two or more stored things or several calls are involved: a class diagram for what is saved and how it connects, a sequence diagram for who calls whom in what order, a state diagram for statuses that change. Always put one "how to read this" line under the title, and name the diagram type in small text (a pro checks it; Nami learns the word). A state diagram says whose status it is in its title and where that status is stored (for example `sign_requests.status`), gives each box a plain meaning, and marks a value the code never reaches instead of drawing it as normal. Leave out states that exist only in memory.
- Let the reader play: every few slides a question or a small game ("which box would you put this in?", "would you trust a 44% answer?"). Put the same question in the speaker notes.
- Speaker notes on every slide: what to say in one or two sentences, and one question to ask.

## Pick the format

Chat is the default. Make a presentation only when the request asks for one: `--prezi`, "presentation", "deck", "slides", "canvas", "prezi", or a deck for other people (a kickoff, a brainstorm). Write a page only when the request asks for one: `--page`, "vault page", "markdown page".

**Chat (default).** The same story, short, in the reply itself:

- Open with the tension in one sentence. For a ticket, say what it does as a one-line user story first.
- Real life before anything technical, in three to five steps.
- The trouble, then the mechanism only as far as the trouble needs.
- One or two diagrams that follow `standards.md`: inline SVG with the visualize tool where it exists, else Mermaid that follows `mermaid.md`, else ASCII. A bug or one small concept gets at most one.
- End on what the reader can now do, and one question back.
- No slides, no speaker notes, no artifact. When the subject is clearly too big for chat, answer it anyway in short form and offer `--prezi` in one line.

**`--prezi`, the expanded version.** A presentation, as the rest of this file describes:

- Slides, the default presentation. A deck that can be paged through, presented and downloaded as PowerPoint or PDF. Build it with the Slides artifact type: call the artifacts `guide` with `intent: "slides"`, then `create_from_type` with the slug it names; `slides-build.md` has what to watch for. Diagrams in a deck are inline SVG drawn by hand to `standards.md`; read the `guide` topic `diagrams` before the first one in a session.
- Canvas, the zooming one. One large HTML page with the story laid out in space; the view glides and zooms from stop to stop. Choose it when it is asked for ("canvas", "zooming", "one big map") or when the story is spatial, like a journey or a map of a system, and nobody needs a PowerPoint file. It cannot be downloaded as slides, so say that when you offer it. `canvas-format.md` and `canvas-template.html`.

When the format of a presentation is in doubt, make slides.

**`--page`, one markdown file.** For a lesson or explainer that has to live in a vault and read the same in Obsidian, in a local chat app and with no network:

- Write one `.md` file into the folder the request names. When it names none, use the pages folder `local.md` gives, else ask once. Never publish an artifact for a page.
- The same story order as chat, with room for more: each heading is a sentence of the story, and each section is a few short paragraphs.
- Two to four diagrams, each a Mermaid block that follows `mermaid.md`, each answering one question. Under each, one line in italics: the diagram type and how to read it.
- Plain markdown only: headings, lists, tables, code fences, standard links. No inline SVG, no HTML, no `<style>`, no plugin syntax.
- Code and commands in fences with the file path on the line above.
- End with the question back to the reader, then one short "Sources" list: where each number and name came from, and what was not verified.
- The two levels apply as in chat: `--pro` is denser and uses full notation.
- Offline, a local model can do a smaller version of this from `local-card.md`. That file is for pasting into a local chat app, not for reading here.

## The look

Modern and warm, never childish. One dark tone, one light tone and two accents. Confident type, generous space, soft depth. Pick the palette from the subject so two decks never look alike. Let things arrive in reading order when a slide opens, without needing a click, because most decks are read alone; keep click steps for a reveal that matters when presenting live.

## Before you build

Gather the real facts first: the project's own documents (PROJECT.md, PLAN.md, a diary), the names in the code, test results, the history of what happened, real examples of input and output. The presentation is only as good as the true details in it.

## Before you hand it over

In chat, run the `tone.md` check and say what you assumed. For a page, do the same, check every Mermaid block against the rules in `mermaid.md`, and say whether the blocks were rendered or only read. For a presentation, all of these:


- Read the titles alone. Do they tell the story?
- Count the analogies. Zero or one.
- Check every number against where it came from.
- For slides, check that nothing runs off a slide: `preview_deck.py` builds one local page and reports it.
- Run the check at the end of `tone.md`: banned words, any number without a source, two slides with the same layout in a row.
- Say in a line or two what you assumed and what you could not verify.

## After you publish

This is for presentations. After a chat answer or a page, ask nothing; when Hiren reacts to it anyway, log his words the same way.

Ask Hiren two short questions, in this order, and wait:

1. "What felt fake, generic or AI-made?"
2. "What one thing would you change or keep?"

Append his answers to `feedback.md` under today's date with the deck's name and link: his words quoted, then the rule you take from them in one line. When the same rule shows up twice, move it into `tone.md`, `standards.md` or this file, and say so in the entry. If he skips the questions, write "no feedback" with the date so the gap is visible.

## Examples

- "Feetness for Nami" (default level, 13 slides): texting a workout, the sorter, three kinds of brains, the 1-rep-max formula, the database as linked tabs, invite-only safety, the coaches and the roadmap.
- "How Inertia works" and "How Inertia works (pro)" (both levels, December 2026): one Laravel PHP app and one Laravel Rust app rendering the same kind of page.
