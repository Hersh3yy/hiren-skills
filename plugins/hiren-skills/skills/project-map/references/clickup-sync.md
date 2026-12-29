# ClickUp mirror

Each project gets one ClickUp list that mirrors its `PROJECT.md` roadmap. You can work from the
repo and push status up, or work from ClickUp and pull down — running the sync makes both sides
agree. It's a reconcile, not a live daemon.

## One-time setup

1. **No token in code.** If a project still has a ClickUp token in its source, rotate it in ClickUp (Settings → Apps → API Token) and move the new one to an env var. Never put it back in code. Project-specific notes go in `../local.md`.
2. **Make the token available.** Either `export CLICKUP_API_KEY=pk_xxx` in your shell, or (what
   Hiren does) a `CLICKUP_API_KEY=pk_xxx` line in `~/Documents/koala/hiren-ninja/.env`, which the
   sync script reads when the variable is not exported. `.env` is not in git: on a new laptop,
   copy that line over (or paste the token from ClickUp → Settings → Apps → API Token).
3. **Make a list per project** in ClickUp (e.g. a "Side projects" Space with a list per repo).
   Grab its list id from the list URL (`.../li/<LIST_ID>`), and record it in `PROJECT.md` near the
   top so the sync always knows where to go:
   ```
   <!-- clickup_list:901234567890 -->
   ```
   (or pass `CLICKUP_LIST_ID` in the environment instead).

## Running it

All koala projects at once (what "update the ClickUps" means at the end of a session):

```bash
bash ~/.claude/skills/project-map/scripts/clickup-sync-all.sh --commit
```

One project:

```bash
node ~/.claude/skills/project-map/scripts/clickup-sync.mjs ./PROJECT.md          # reconcile (default)
node ~/.claude/skills/project-map/scripts/clickup-sync.mjs ./PROJECT.md --dry-run # preview, no writes
node ~/.claude/skills/project-map/scripts/clickup-sync.mjs ./PROJECT.md --push    # doc wins
node ~/.claude/skills/project-map/scripts/clickup-sync.mjs ./PROJECT.md --pull    # ClickUp wins
```

What a run does:
- Every roadmap checkbox under **Roadmap — near future** / **far future** becomes one ClickUp
  task. New items are created and tagged `near` or `later`; the new task id is written back into
  the doc as `<!-- id:.. cu:<taskId> -->` so it's tracked from then on.
- Done-state reconciles. In the default `--sync`, an item done on **either** side (checked `[x]`
  in the doc, or a done/closed status in ClickUp) becomes done on both. `--push` makes the doc
  authoritative; `--pull` makes ClickUp authoritative.
- Items are matched by their stored `cu:` id, or by exact task name the first time (which then
  records the id). So renaming a roadmap line detaches it — edit the text, not the identity, and
  keep the `<!-- id:.. -->` comment.

## Good habits

- Run `--dry-run` first when a lot changed, to see what it would create.
- Run it at the end of a session (after the map's diary entry) so ClickUp reflects the new
  roadmap, and at the start of a session with `--pull` to pull in anything ticked off in ClickUp.
- The all-projects script skips linked git worktrees (they share the main checkout's list) and
  checkouts that are behind their remote. Pull those first, then run it again.
- Read the "created" count before you write. A finished item without a `cu:` id also becomes a new,
  closed task. When only one or two tasks changed, comment on those tasks instead of a full sync.
- One list per repo keeps statuses and tags clean. The script reads the list's own status names,
  so custom ClickUp statuses work as long as one is typed "done"/"closed".

## Limits (honest)

- This is a reconcile you run, not real-time sync. Two people editing both sides between runs can
  conflict; `--sync`'s union-of-done avoids the worst case (nothing silently un-dones).
- It syncs the roadmap checkboxes only — not descriptions, assignees, or subtasks. That's usually
  what you want for a personal map; extend the script if you need more.
