# The renewal method

The assessment engine behind the map. This is what to actually do when renewing a project or
doing a deep re-assessment. It's the method used on two earlier projects; reuse it, don't
reinvent it each time.

## 1. Read the existing docs first

Hiren re-reads his own docs, and old repos accumulate scratch. Before writing anything:
- Read `README*`, `docs/**`, `CONTEXT.md`, every root `*.md`.
- Classify each: **keep** (current), **trash** (AI progress trackers, one-off "✅ fixed"
  narratives, "FINAL round" summaries, weekend-pickup prompts — usually contradict the code),
  **move** (real planning docs that belong in `docs/`).
- Spot-check one claim per "how it works" doc against the code; stale docs lie confidently.
- Propose deletions and moves. Only delete git-tracked files (recoverable), and look at each
  first — never delete something you didn't read.

## 2. Audit the code with read-only agents

Don't read the whole repo yourself. Fan out parallel read-only Explore/general agents, one per
seam the project actually has. Typical seams:
- the core pipeline / request flow (load → process → output, or route → controller → service);
- the component / UI layer (dead components, prop-drilling, state, a11y);
- the data model and persistence;
- any ML / async / integration subsystem.

Give each agent the file list, ask for **file:line evidence**, forbid invented callers, and ask
for a short weaknesses list — no recommendations sprawl. Save each report to the scratchpad; pull
the findings into the map's Issues and roadmap.

## 3. Glossary — keep the code's words

Write or update `CONTEXT.md` as a glossary (the `domain-modeling` skill's format works well). The
rule Hiren cares about: **keep the vocabulary the code and UI already use**; standardise only
where one word means two things or two names mean one thing. Don't impose a clean-slate ontology.

## 4. Adversarial review of the core flow

Send one harsh-but-fair reviewer at the flow that matters most (the one external callers or users
depend on). Ask for: correctness/security bugs with file:line; a design-pattern check against
**refactoring.guru** (name the specific pattern/smell and link it); and a deep-module read (small
interface over real work, or shallow pass-through?). This is where the serious findings come
from. Save it to `docs/adversarial-review.md`.

## 5. Design patterns, honestly

Check the seams against refactoring.guru's catalog and smells. Favour the smallest thing that
works — most seams want a well-named function, not a class. Only introduce a pattern when a second
concrete implementation exists today, or the behaviour is specified. Watch for the codebase's own
speculative patterns (an inert Strategy switch, a Singleton wrapping a broken service) and call
them out.

## 6. The big roadmap artifact (optional, for steered projects)

For a project Hiren will run over many sessions, publish the full roadmap as an Artifact in the
house design system, so it reads as one studio's work:

- **Type:** Fraunces (display) + IBM Plex Sans (body) + IBM Plex Mono (code/data). Museum
  wall-label section headers (a top border + a right-aligned mono meta line).
- **Colour:** off-white ground (`#F4F5F3`/`#F5F5F3`), near-black ink, one accent per project
  (img-clrs = ultramarine `#2B3F9E`; another project = teal `#0E6E5C`). Full light/dark token set.
- **Structure:** tiles for the headline numbers; tracks (A–F) of session-sized items with a
  "done when" line each, no dates; a MoSCoW or backlog table; a diagram only where it shows a
  mechanism prose can't (before/after, a data flow, a state chain) — draw the mechanism, label
  the arrows, `currentColor` + one meaning-carrying hue.

The map `PROJECT.md` is the always-open summary; the artifact is the shareable pitch. Keep
them consistent — the map's near/far roadmap is the artifact's tracks, condensed.

## 7. Kickoff prompt

Write/refresh `docs/session-kickoff.md`: a paste-in block that orients a fresh chat with repo
facts, progress, next steps, and house rules. `PROJECT.md` largely covers this now, but a
dedicated kickoff is still handy for handing to a clean session.

## Principles Hiren holds

- Assess by default; change app code only on an explicit green light.
- `main` only when sure; work on a branch.
- Verify by running code (tests, tinker, a build), not by assertion.
- Prefer deleting to adding; a package that removes hand-rolled code beats one that adds surface.
- Keep packages as current as possible without breaking: take patch/minor updates and security fixes routinely; stage majors behind a test/build check. Note the outdated set in the map's roadmap.
- Right-size the process: weigh a full roadmap + ClickUp mirror against just fixing the thing. Small safe fixes get done (on a branch, with the green light); big stuff becomes tasks. Balanced by default.
- Adapt the assessment to the project type (frontend / backend / data-math / CLI) — see project-types.md.
- Be specific and honest; a red test said plainly beats a green-washed summary.
