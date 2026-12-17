#!/bin/bash
# One-time setup on a Mac: clone the skills, link them into ~/.claude/skills,
# and schedule a daily sync with launchd. Safe to run again.
set -euo pipefail

REPO_URL="https://github.com/dhamo-pk/test-specialist-skills.git"
SRC="$HOME/.claude/skill-sources"
CLONE="$SRC/test-specialist-skills"
DEST="$HOME/.claude/skills"
SYNC="$SRC/sync-test-specialist-skills.sh"
LABEL="local.test-specialist-skills.sync"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
LOG="$HOME/Library/Logs/test-specialist-skills-sync.log"

mkdir -p "$SRC" "$DEST" "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
[ -d "$CLONE/.git" ] || git clone --quiet "$REPO_URL" "$CLONE"

# Copy (not link) the sync script, so a pull can never change what launchd runs.
cp "$(dirname "$0")/sync.sh" "$SYNC"
chmod 700 "$SYNC"

# Point links that already target a copy of these skills at the clone; skip anything else.
for dir in "$CLONE"/skills/*/; do
  name=$(basename "$dir")
  target="$DEST/$name"
  if [ -L "$target" ] && [[ "$(readlink "$target")" == */test-specialist-skills/skills/"$name" ]]; then
    ln -sfn "${dir%/}" "$target"
  elif [ ! -e "$target" ] && [ ! -L "$target" ]; then
    ln -sn "${dir%/}" "$target"
  else
    echo "skipped $name: $target exists and is not one of these skills"
  fi
done

cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$SYNC</string></array>
  <key>StartCalendarInterval</key><dict><key>Hour</key><integer>9</integer><key>Minute</key><integer>0</integer></dict>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict>
</plist>
EOF

launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Installed. Daily sync at 09:00 (and at login). Log: $LOG"
