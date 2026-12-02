#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${1:-.}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Initializing Publishable Multi-Agent Research Pipeline in: $TARGET_DIR"
mkdir -p   "$TARGET_DIR/.claude/commands"   "$TARGET_DIR/docs"   "$TARGET_DIR/scripts"   "$TARGET_DIR/artifacts/figures"   "$TARGET_DIR/artifacts/tables"   "$TARGET_DIR/paper/sections"

cp "$SCRIPT_DIR/CLAUDE.md" "$TARGET_DIR/CLAUDE.md"
cp "$SCRIPT_DIR/GEMINI.md" "$TARGET_DIR/GEMINI.md"
cp "$SCRIPT_DIR/run-pipeline.sh" "$TARGET_DIR/run-pipeline.sh"
chmod +x "$TARGET_DIR/run-pipeline.sh"

cp "$SCRIPT_DIR/.claude/settings.json" "$TARGET_DIR/.claude/settings.json"
cp "$SCRIPT_DIR/.claude/commands/"*.md "$TARGET_DIR/.claude/commands/"
cp "$SCRIPT_DIR/docs/"*.md "$TARGET_DIR/docs/"
cp "$SCRIPT_DIR/scripts/"*.py "$TARGET_DIR/scripts/"
chmod +x "$TARGET_DIR/scripts/"*.py

cp "$SCRIPT_DIR/artifacts/literature_cache.json" "$TARGET_DIR/artifacts/literature_cache.json"
cp "$SCRIPT_DIR/paper/main.tex" "$TARGET_DIR/paper/main.tex"
cp "$SCRIPT_DIR/paper/references.bib" "$TARGET_DIR/paper/references.bib"
cp "$SCRIPT_DIR/paper/sections/"*.tex "$TARGET_DIR/paper/sections/"

touch "$TARGET_DIR/artifacts/command-history.log"
touch "$TARGET_DIR/artifacts/figures/.gitkeep"
touch "$TARGET_DIR/artifacts/tables/.gitkeep"

if [ ! -d "$TARGET_DIR/.git" ]; then
  git -C "$TARGET_DIR" init -q
  echo "Initialized new git repository."
fi

echo "Done! Next steps:"
echo "  1. Launch 'claude' in $TARGET_DIR"
echo "  2. Press Shift+Tab twice (Plan Mode) -> /lock-protocol <research question>"
echo "  3. Build verified bibliography        -> /curate-lit <topic>"
echo "  4. Run experiments & log artifacts    -> /log-evidence <experiment>"
echo "  5. Clear context (/clear) & red-team  -> /red-team"
echo "  6. Assemble LaTeX manuscript          -> /draft-paper"
echo "  7. Verify, Gemini audit & build PDF   -> bash run-pipeline.sh"
