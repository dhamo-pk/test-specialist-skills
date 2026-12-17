#!/bin/bash
# Pull the latest skills from GitHub and link any new ones into ~/.claude/skills.
# Run daily by launchd (see install.sh). Never deletes anything.
set -euo pipefail

CLONE="$HOME/.claude/skill-sources/test-specialist-skills"
DEST="$HOME/.claude/skills"

git -C "$CLONE" pull --ff-only --quiet

for dir in "$CLONE"/skills/*/; do
  name=$(basename "$dir")
  if [ ! -e "$DEST/$name" ] && [ ! -L "$DEST/$name" ]; then
    ln -sn "${dir%/}" "$DEST/$name"
    echo "linked new skill: $name"
  fi
done

# Report (do not remove) links into the clone whose skill was renamed or removed upstream.
for link in "$DEST"/*; do
  if [ -L "$link" ] && [ ! -e "$link" ] && [[ "$(readlink "$link")" == "$CLONE"/* ]]; then
    echo "stale link (skill renamed or removed upstream): $link"
  fi
done

echo "$(date '+%F %T') synced to $(git -C "$CLONE" rev-parse --short HEAD)"
