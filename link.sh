#!/bin/sh
# Link every skill in this repo into ~/.claude/skills, so edits here are live
# and the names stay short (/motor-city, not /hiren-skills:motor-city).
# Run once per laptop after cloning. Safe to run again.
set -e
repo="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$HOME/.claude/skills"
for dir in "$repo"/plugins/hiren-skills/skills/*/; do
  name="$(basename "$dir")"
  target="$HOME/.claude/skills/$name"
  if [ -e "$target" ] && [ ! -L "$target" ]; then
    echo "skip $name: $target is a real folder, move it away first"
    continue
  fi
  ln -sfn "${dir%/}" "$target"
  echo "linked $name"
done
