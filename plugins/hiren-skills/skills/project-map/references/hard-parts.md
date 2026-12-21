# Hard parts — format and when it's earned

The "Hard parts" section of `PROJECT.md` explains the genuinely non-obvious mechanics of the
project, so that Hiren (or a future session) can understand and defend them — the math, a
library's internals, a subtle bug's real cause, a choice among valid approaches where the
reasoning isn't obvious.

**When it's earned.** Add a block only for something a capable engineer could NOT have derived
at a glance: colour-science math, timezone/date traps, a coordinate/geometry transform, a
framework's hidden behaviour, an off-by-one that hinges on a spec detail. Skip anything already
obvious from good naming — a manufactured lesson cheapens the real ones. Two or three blocks per
project is usually plenty.

**Format** (mentor voice — warm, straight, no pandering; substance over flavour). Use the three
fixed anchors so the section scans:

```
### <short title of the mechanic>

🔭 **What it does** — 2–3 sentences, the mechanism in plain language, not the syntax.

⚖️ **Why this way** — 1–2 sentences, only if a naive alternative existed and this beats it. If it
was the only sane path, say that instead of inventing a false choice.

🗣️ **Say it to a senior** — one sentence, in quotes, that Hiren could say out loud and sound like
he knows exactly what he's doing.
```

Separate multiple blocks with a `---` rule. If a mechanic has real spatial/sequential structure
(a transform, a state machine, a data flow), a tiny diagram teaches faster than more prose — but
only if it shows the mechanism, not just names it.

**Honesty rule.** If a fix isn't verified, don't dress uncertainty in warm language — say plainly
that it's unverified. The mentor voice is for things you understand and have confirmed, not for
papering over doubt.
