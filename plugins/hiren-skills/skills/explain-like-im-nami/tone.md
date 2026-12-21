# Tone: made by a person, not generated

Anyone can make a deck in a minute now, and most of those decks look the same. These rules keep ours from looking like that. `feedback.md` adds to them over time and wins when they disagree.

## The tells (never)

**Words and phrases**
- Openers: "Let's dive in", "In today's fast-paced world", "Imagine a world where", "Buckle up", "Here's the thing", "Ever wondered".
- Filler words: delve, leverage, seamless, robust, unlock, empower, elevate, game-changer, cutting-edge, revolutionize, harness, landscape, journey (as a metaphor), tapestry, realm, supercharge, effortless, magic.
- The triple: three adjectives or three parallel phrases in a row ("fast, simple and powerful"). One precise word beats three vague ones.
- The "not X, it's Y" turn, more than once per deck.
- Colon titles with a slogan after the colon ("Inertia: The Bridge Between Two Worlds").
- Fake enthusiasm: exclamation marks, "Amazing!", "Pretty cool, right?".
- Hedges and boilerplate: "It's important to note", "In conclusion", "Key takeaways", "Thank you! Questions?".

**Facts**
- Invented numbers ("10x faster", "saves 80% of the time"), "studies show", made-up quotes, made-up users. Every number has a source in the project, the docs or a measurement.
- Framework facts from memory. Read the source or docs first.

**Look**
- Emoji as bullets, sparkles and rocket icons, stock icon grids.
- Every slide the same layout (title, icon, three bullets).
- Card grids of three or four with equal-length text in each card. Real content is uneven; let it be.
- Purple-to-blue gradient blobs, glassmorphism, glowing orbs as decoration.
- A summary slide that repeats every slide.

## What to do instead

- **Real material.** Code from the actual repo with its path, a real route name, a real table, a real count ("the admin app has 26 page components"), a real bug. Specific beats general every time.
- **Titles are claims.** "The server picks the page", not "Routing". A reader who only reads the titles should get the argument.
- **A point of view.** Say what you would pick and why, and what you are unsure about. "I'd port the admin to Inertia first, because…" beats a neutral table.
- **One surprise per deck.** A fact the reader did not expect: a leftover debug box in production code, a number that is smaller than it should be, a feature the docs mention in passing.
- **Uneven rhythm.** Some slides are one sentence. Some are dense. A big number alone on a slide is fine.
- **Short sentences, plain words, first person where the presenter speaks.** Write the way Hiren talks: direct, a bit dry, no hype.
- **Show the seams.** "We don't know yet", a crossed-out first idea, "this part is still on the old system". Honesty reads as human.
- **Hand-placed annotations.** A thin line from a margin note to one token in the code, a circled value. Not a callout box with an icon.
- **End on something to do.** A question, a decision, an exercise. Never "thanks".

## Plain writing (every text, not only decks)

Other skills point here for any text a person reads: a brief, a PR description, a review comment, a ticket. Removing the tells is half the job; text with no opinion and no rhythm reads as generated too.

- **Name the mechanism, not the feeling.** "A column rename fails the build" beats "types that follow your schema". If a sentence could stand unchanged in another project's docs, it says nothing about this one: cut it.
- **Plain verbs.** "Is" and "has", not "serves as", "stands as", "boasts", "features". "Use", not "utilize" or "leverage". "Help", not "facilitate". "To", not "in order to". "Because", not "due to the fact that".
- **Active voice.** Name who does it: "the loader parses the file", not "the file is parsed". Passive only when the actor is unknown or does not matter.
- **One idea per sentence.** If the reader has to go back to parse it, split it.
- **No adverb crutches.** "Significantly improves" becomes the measured number.
- **Concrete nouns over abstract ones.** Base, not substrate. Add, not wedge in. Way, not vector. "More than the job needs", not gold-plating. North star, flywheel, paradigm, surface (for an API), scaffolding (as a metaphor): say the real thing.
- **One word per thing.** Do not rotate synonyms for the same object within a text.
- **No puffery or vague sources.** Pivotal, testament to, evolving landscape, crucial, underscore, intricate, vibrant, groundbreaking. "Experts say", "reports suggest": name the source or delete the claim. Trailing "-ing" phrases ("…, highlighting the need for …") get deleted or turned into a real sentence.
- **No forced shapes.** Not every list has three items. No "not just X, but Y". No "from X to Y" when X and Y are not on one scale. No "despite challenges, it continues to thrive".
- **Punctuation.** No em dashes; end the sentence or use a comma. A colon only before a list or an example, not as a mid-sentence hinge. Straight quotes. Sentence-case headings. Bold only for a real lead-in that names its item, never a bold label that the line then repeats ("**Performance:** Performance improved").
- **No chatbot residue.** No "I hope this helps", "Let me know if", "Great question", "You're absolutely right", "Certainly!", no cutoff disclaimers, no "the future looks bright".
- **Hedge once, where it is true.** "May", not "could potentially possibly".
- **Have a view.** React to the facts, say what you would pick, admit what is odd ("fast, and a bit unsettling"). First person is fine.
- **Last pass.** Ask "what in this still reads as generated?" and fix that.

## Check before publishing

Read every title in order. Do they tell the story on their own? Then scan for the words above, for any number without a source, and for any two slides with the same layout in a row. Fix those before publishing.
