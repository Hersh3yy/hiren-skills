<!--
  PROJECT.md — the cockpit for this repo. One file to open and know where things stand.
  Maintained by the `project-cockpit` skill. The assessment (status/issues/roadmap) is
  refreshed each session; the Diary at the bottom only grows. App-code changes need a
  green light; main is merged to only when sure.
  Keep the section order and headings identical across every project.
-->

# {{PROJECT_NAME}} — cockpit

**What it is** · {{one honest line}}
**Stack** · {{languages / frameworks / services}}
**Status** · {{🟢 healthy | 🟡 rough | 🔴 broken}} — {{one line why}}
**Repo** · {{remote}} · working on `{{branch}}` (merge to `main` only when sure)
**Hosting** · {{where it runs / deploy target}}
**ClickUp** · {{list URL, or "not linked"}}
**Last assessed** · {{YYYY-MM-DD}}

---

## Run it

```bash
{{exact commands to run locally — install, dev, test, build}}
```
{{one line on any gotcha: env vars needed, a service that must be up, a missing extension}}

## Status

{{2–4 sentences, honest. What works, what doesn't, what's mid-flight.}}

## Issues

{{Known problems, worst first. Cite file:line. Keep it real — this is the fix list.}}

| Sev | Issue | Where |
|---|---|---|
| {{critical/serious/warning}} | {{one line}} | `{{file:line}}` |

## Guide

{{The map a newcomer — or future-you at 1am — needs. Core architecture, the request/build
flow, where the important logic lives, the domain words and what they mean. Link to docs/ for
depth instead of inlining it all.}}

{{At least one Mermaid diagram of the real shape — architecture, core flow, or a tricky
sequence. Must render without a syntax error (quote any label with punctuation). See
references/mermaid.md.}}

```mermaid
flowchart TD
    A["{{module}}"] --> B["{{module}}"]
```

## Hard parts

{{For each genuinely non-obvious mechanic — math, a library's internals, a subtle bug's real
cause. Skip the obvious; two or three is plenty. See references/hard-parts.md.}}

### {{the mechanic}}

🔭 **What it does** — {{2–3 sentences, the mechanism, not the syntax.}}

⚖️ **Why this way** — {{1–2 sentences, only if a naive alternative existed.}}

🗣️ **Say it to a senior** — "{{one sentence Hiren could say and sound like he owns it.}}"

## Roadmap — near future

{{The next few sessions, ordered, each roughly one sitting. No dates.}}

- [ ] {{task}} <!-- id:{{n1}} -->
- [ ] {{task}} <!-- id:{{n2}} -->

## Roadmap — far future

{{Backlog: ideas already noted in old docs + what the audit surfaced. Not scheduled.}}

- [ ] {{idea}} <!-- id:{{f1}} -->
- [ ] {{idea}} <!-- id:{{f2}} -->

---

## Diary

<!-- Newest first. One entry per working session. Terse, factual, honest. Append only. -->

### {{YYYY-MM-DD}} — {{session in a few words}}
- {{what was done / decided / committed}}
- {{what was left red or skipped, and why}}
