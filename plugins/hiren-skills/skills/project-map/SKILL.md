---
name: project-map
description: >-
  Renew, assess, and keep a living PROJECT.md for one of Hiren's side projects. Use this whenever
  Hiren opens a project in ~/Documents/koala (or similar) and wants to (a) understand where it
  stands, (b) plan or update its roadmap, (c) resume work in a fresh chat, or (d) do an
  end-of-session wrap-up. Triggers on: "renew this project", "assess this repo", "where does X
  stand", "update the roadmap", "what's next here", "wrap up this session", "project status",
  "the map", "make the status doc", or starting/ending any working session on a side project.
  It produces and maintains ONE standardized PROJECT.md per repo — the living map of the project:
  status, run steps, issues, guide, near + far roadmap, a "hard parts" section explaining the
  non-obvious mechanics, and a session diary at the bottom — and mirrors the roadmap to ClickUp.
  It assesses on every run and NEVER changes app code without Hiren's explicit green light.
---

# Project map

The goal is one file, `PROJECT.md`, at the root of every side project, with the same shape
everywhere, so Hiren can open any repo and immediately know: what it is, how to run it, what's
wrong, how it works, the hard parts worth understanding, what's next (soon and later), and what
has happened recently. Think of it as a living map of the project — it shows the whole terrain
and what's lurking in it, and it updates each session. It's the first thing a fresh Claude
session should read.

Three hard rules, because they are Hiren's:

1. **No app-code changes without an explicit green light.** This skill assesses, plans, and
   writes docs by default. When you spot a fix, add it to the roadmap and say so — do not touch
   `.js`/`.ts`/`.vue`/`.php`/etc. until Hiren says go. Writing `PROJECT.md` and other docs is always
   fine.
2. **`main` is sacred.** Work happens on a feature branch; merge to `main` only when Hiren is
   sure it works. Record the working branch in the map.
3. **No dangling or half-baked branches.** Hiren is a one-person company; stale branches are
   forgotten work. Every run, list local and remote branches plus unpushed local commits
   (`git branch -a`, `git log origin/main..<branch>`). For each one, decide and say which:
   merge it (still-valid work that merges cleanly and builds), salvage it (copy the few useful
   pieces onto the current branch, then delete), or delete it (superseded by `main`). Check
   whether its files still exist on `main` and try `git merge-tree` before recommending a merge.
   Keep one working branch at a time, and merge it to `main` once it builds and runs.

## Which mode are you in

- **First run on a repo** (no `PROJECT.md` yet) → *Renew*. Do the full assessment, write the map,
  seed the roadmap and (if asked) ClickUp.
- **Repo already has `PROJECT.md`** → *Update*. Re-assess quickly, refresh the roadmap and status,
  append one dated diary entry, sync ClickUp. Never rewrite the diary — it only grows.

## Right-size the process (effort triage)

Before building a full roadmap + ClickUp mirror, weigh the ceremony against just fixing the
thing. A project whose whole problem list is an afternoon of small, safe fixes doesn't need a
15-task backlog — it needs the fixes. So triage:

- **Small + safe + high-confidence** (a data fix, a dead-dep removal, a one-line bug, an obvious
  a11y attribute): fix it now — on a branch, with Hiren's green light — rather than filing a task.
- **Big, risky, or judgment-heavy** (a redesign, a migration, a major upgrade, anything that
  needs a real decision): make it a roadmap task.
- **Default to balanced**: fix the small stuff inline, task the big stuff, and say which is which.

The green-light rule still holds: even "small" code changes wait for Hiren's go. What changes is
that you *propose the split* — "these five I can just fix; these three are real work" — instead of
filing everything as a task by reflex.

## Renew (first run)

1. **Read what's already there first, then consolidate to one readable doc.** Hiren re-reads his
   own docs, so mine them before writing anything new. Read `README*`, any `docs/`, `CONTEXT.md`,
   every root `*.md`. Note which are current and which are stale scratch (AI progress trackers,
   one-off fix narratives, "FINAL" summaries) — propose deleting the trash and moving real planning
   docs into `docs/`, but only delete git-tracked files, and glance at each before removing it.
   **Hiren wants one file to have to read, not a pile of overlapping markdown.** Beyond deleting
   scratch: fold standalone manuals and how-tos (e.g. `USER_MANUAL.md`) into their natural home and
   delete the redundant file — user-facing how-to goes into `README.md` (the public face), and dev
   / cockpit content into `PROJECT.md`. After consolidating, fix any now-dead links (e.g. a README
   that still points at the manual you merged). The end state per repo: `README.md` (public,
   self-contained) + `PROJECT.md` (the cockpit), nothing else at the root unless it earns its keep.
2. **Assess the code — adapt to the project type.** For anything non-trivial, fan out read-only
   audit agents (pipeline, components, backend flow, data model — whatever the project has)
   rather than reading everything yourself. **What you look for changes with the kind of project**
   — a frontend is judged on atomic design, clean CSS, accessibility, SEO and image performance;
   a backend/API on security, validation and data model; a data/math app on grounding the numbers
   against a real source. See `references/project-types.md` for the per-type checklists, and
   `references/renewal-method.md` for the full method: the audit fan-out, a `CONTEXT.md` glossary
   that keeps the code's existing words, an adversarial review of the core flow, and a
   design-pattern check against refactoring.guru.
3. **Run it, honestly.** Find the real run command and confirm it works (tests, build, dev
   server). Where a claim is checkable with a real call (an API, a query), make it — a grounded
   finding beats a code-read guess. Record the exact commands.
4. **Write `PROJECT.md`** from `assets/PROJECT.template.md`. Fill every section with specifics — real
   commands, real file:line issues, the actual architecture. No lorem, no generic filler that
   could belong to any project.
5. **Diagram it (at least one Mermaid).** The **Guide** section must carry at least one Mermaid
   diagram — more where they earn their place — showing the real shape of the project: the
   architecture (modules and what flows between them), the core request/build/data flow, or a
   tricky sequence (e.g. an event round-trip). Draw the actual mechanism, not a generic box chart.
   **It must render without a syntax error** — see `references/mermaid.md` for the safe subset and
   the pitfalls that break Mermaid (unquoted `()`/`/`/`,`/`:` in node labels, `end` as a bare id,
   stray pipes in edge labels). When unsure, keep labels plain and wrap anything with punctuation
   in `"..."`.

6. **Hard parts.** Add the "Hard parts" section: for each genuinely non-obvious mechanic in the
   project — the math, a library's internals, a subtle bug's underlying cause — write a short
   mentor-voice block a capable engineer could use to explain it to a senior. See
   `references/hard-parts.md` for the format and when it's earned (skip the obvious; don't
   manufacture lessons).
7. **Roadmap** — split into *near future* (the next few sessions, ordered, each a sitting) and
   *far future* (backlog: ideas already noted in the old docs, plus what the audit surfaced).
   No dates. Give each item a stable id so ClickUp can track it. Include a **package-currency**
   pass: run `npm/composer outdated`, take patch/minor + security updates routinely, and stage
   major upgrades behind the test/build check — Hiren wants dependencies as current as possible
   without breaking.
8. **Offer the big roadmap artifact.** For a project Hiren will steer over many sessions, offer
   to publish the full visual roadmap as an Artifact in the house design system (see
   `references/renewal-method.md`). The `PROJECT.md` roadmap is the always-open summary; the artifact
   is the pitch.
9. **ClickUp** — if Hiren wants it, mirror the roadmap (see `references/clickup-sync.md`). This
   needs `CLICKUP_API_KEY` in the environment and a list id; if either is missing, don't claim a
   ClickUp project exists — say what's needed and leave **ClickUp** as `not linked` in the map.

## Update (every later session)

1. Re-read `PROJECT.md`. Skim what changed in the repo since the last `Last assessed` date
   (`git log`, the diary's last entry).
2. Refresh **Status**, **Issues**, and the **near-future roadmap**: tick off what's done, drop
   what's stale, add what's new. Keep item ids stable so ClickUp reconciles cleanly. Add a hard-
   parts block for any newly-tricky thing you built or uncovered.
3. Append exactly one entry to the **Diary** at the bottom, newest first, dated, listing what
   actually happened this session (commits, decisions, fixes). The diary is the project's memory
   across chats — terse, factual, honest about what was skipped or left red.
4. Update `Last assessed`.
5. Sync ClickUp if linked: `node scripts/clickup-sync.mjs ./PROJECT.md`. When Hiren says
   "update the ClickUps" (or is about to work from ClickUp on the road), sync every project at
   once: `bash scripts/clickup-sync-all.sh --commit`. The token comes from `CLICKUP_API_KEY` or
   from `hiren-ninja/.env`; never print it.

## The map

Use `assets/PROJECT.template.md` exactly — same headings, same order, in every repo, so Hiren can
open any project and find things in the same place. The section order is deliberate: what it is
→ how to run → what's wrong → how it works → the hard parts → what's next → what happened. Keep
each section tight; link out to `docs/` for depth rather than bloating the map. The **Guide**
carries at least one Mermaid diagram (see step 5 and `references/mermaid.md`) — it must render
clean, so keep node labels plain or quoted.

Each roadmap checkbox carries a hidden id and (once synced) its ClickUp task id, like:

```
- [ ] Fix the paginated API 500 <!-- id:c1 cu:868abc -->
```

`[ ]` vs `[x]` is the done-state that syncs both ways with ClickUp. Don't hand-remove the
`<!-- id:.. -->` comments — the sync depends on them.

## ClickUp mirror

Each project gets a ClickUp list that mirrors its roadmap, so Hiren can work from the repo and
push status up, or work from ClickUp and pull down what's next. It's a reconcile, not magic live
sync: running the sync makes both sides agree. Full details, auth, and the script in
`references/clickup-sync.md` and `scripts/clickup-sync.mjs`. Never hardcode the ClickUp API key —
it comes from the environment.

## Style

Write the map the way Hiren likes: keep the code's own vocabulary (don't rename his domain
words); have an opinion about what matters; be specific (a real number or file:line beats an
adjective); and be honest when something is broken, skipped, or uncertain. This doc is read by a
person who wants the truth fast, and by a future Claude session that needs to continue the work.
