# hiren-skills

Claude Code skills I use every day.

| Skill | What it does |
|---|---|
| `explain-like-im-nami` | Story-shaped explanations with diagrams that follow real standards (C4, UML, crow's-foot ERDs). In chat by default; `--prezi` for a full deck or zooming canvas; `--page` for one markdown page with Mermaid diagrams that reads the same in Obsidian and offline. Plain words by default; `--pro` for a dense developer version; `--both` for both. Learns from feedback after every deck. |
| `visual-professor` | Draws what a session just found: a bar chart of the measurements, a flowchart, a C4 system diagram, a UML sequence diagram, animated where order matters. Keeps a gallery of patterns that worked, so it gets better with every run. |
| `motor-city` | Works one ticket end to end: recognizes it (a tracker key, a link, a paste, a plan step), briefs the business side first, plans, tests, builds, writes the PR text. |
| `clean-code-check` | Checks a change before a commit: every piece where the project's own patterns say, code that reads without its comments, tests that run without the network. Brings a default pattern table; yours goes in `local.md`. |
| `guru-ji` | Explains a dense ticket or plan in brutally simple words, through a strict physics-teacher persona: a plain TLDR, the domain first, one analogy, a required diagram, a short plan. |
| `project-map` | Keeps one living `PROJECT.md` per side project: status, run steps, issues, roadmap, the hard parts, a session diary. Mirrors the roadmap to ClickUp. |
| `harvest` | End-of-session harvest: turns what the session already read into concept pages in a RAGgamuffin knowledge vault. |
| `ingest-inbox` | Weekly run for a RAGgamuffin vault: every document in the inbox becomes concept pages. |
| `sidechain-swami` | Ableton Live teacher: an invented sitar master from the old royal courts, wise and openly critical. Comes with small Python helpers for cutting vocals and chops. |

## Install as a plugin

```
/plugin marketplace add Hersh3yy/hiren-skills
/plugin install hiren-skills@hiren-skills
```

Plugin skills get a prefix: `/hiren-skills:explain`. Updates: `/plugin marketplace update hiren-skills`.

## Use them from a clone (live edits, short names)

```
git clone git@github.com:Hersh3yy/hiren-skills.git ~/Code/hiren-skills
~/Code/hiren-skills/link.sh
```

`link.sh` symlinks each skill folder into `~/.claude/skills`, so `/explain-like-im-nami` works as is and every edit in the clone is live. It skips a skill whose folder in `~/.claude/skills` is a real folder; move that one away first. Update with `git pull`.

## Your own profile: `local.md`

A skill reads `local.md` beside its `SKILL.md` if there is one: your company rules, repos, paths, library locations. `local.md` is gitignored, so it stays on the machine where you wrote it.

## Feedback

`explain-like-im-nami` keeps a log in `skills/explain-like-im-nami/feedback.md`. Issues and pull requests with what felt fake, generic or wrong are welcome.
