#!/usr/bin/env bash
# Reconcile ClickUp for every koala project that has a PROJECT.md with a list id.
#
#   bash ~/.claude/skills/project-map/scripts/clickup-sync-all.sh            # sync, show a line per project
#   bash ~/.claude/skills/project-map/scripts/clickup-sync-all.sh --commit   # also commit + push PROJECT.md files that changed
#   bash ~/.claude/skills/project-map/scripts/clickup-sync-all.sh --dry-run  # show what would change
#
# The token comes from CLICKUP_API_KEY or from hiren-ninja/.env (see clickup-sync.mjs).

set -uo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="${KOALA_ROOT:-$HOME/Documents/koala}"
COMMIT=false; EXTRA=()
for arg in "$@"; do
  case "$arg" in
    --commit) COMMIT=true ;;
    *) EXTRA+=("$arg") ;;
  esac
done

for map in "$ROOT"/*/PROJECT.md; do
  dir="$(dirname "$map")"; name="$(basename "$dir")"
  grep -q "clickup_list:" "$map" || { printf "%-28s no ClickUp list, skipped\n" "$name"; continue; }
  # A linked git worktree shares its list with the main checkout: syncing both writes the same tasks twice.
  [ -f "$dir/.git" ] && { printf "%-28s linked worktree, skipped\n" "$name"; continue; }
  # An old PROJECT.md would bring back tasks that were renamed or dropped since.
  git -C "$dir" fetch -q 2>/dev/null
  behind="$(git -C "$dir" rev-list --count 'HEAD..@{upstream}' 2>/dev/null || echo 0)"
  [ "$behind" -gt 0 ] && { printf "%-28s %s commits behind, pull first, skipped\n" "$name" "$behind"; continue; }
  out="$(cd "$dir" && node "$SCRIPT_DIR/clickup-sync.mjs" ./PROJECT.md ${EXTRA[@]+"${EXTRA[@]}"} 2>&1)"
  status=$?
  summary="$(echo "$out" | grep -E "roadmap items" | sed 's/^ *//' || true)"
  if [ $status -ne 0 ]; then printf "%-28s FAILED: %s\n" "$name" "$(echo "$out" | tail -1)"; continue; fi
  printf "%-28s %s\n" "$name" "${summary:-ok}"
  if $COMMIT && ! git -C "$dir" diff --quiet -- PROJECT.md; then
    git -C "$dir" add PROJECT.md \
      && git -C "$dir" commit -q -m "docs: ClickUp reconcile (project-map)" \
      && { git -C "$dir" push -q 2>/dev/null && echo "    committed and pushed on $(git -C "$dir" branch --show-current)" || echo "    committed on $(git -C "$dir" branch --show-current); push failed or no upstream"; }
  fi
done
