#!/bin/bash
# Copy the private kit into this checkout (git-ignored), re-apply the Codex site override, install the session hook.
# usage: bash cluster/bootstrap.sh <path to ai-research-loop-template clone>
set -e; K=${1:?kit clone path}; cd "$(dirname "$0")/.."
cp -a "$K"/PROCESS.md "$K"/prompts "$K"/templates "$K"/hooks .
cp "$K"/scripts/*.py "$K"/scripts/kit.sh scripts/
cat >> scripts/kit.sh <<'OV'

# SITE OVERRIDE: Codex reads a secret-scanned stdin pack (its bwrap sandbox fails on some hosts). Args: <dir> <outfile> <jsonl>.
cx() { bash scripts/agents/codex_ro.sh "$1" "$2" "Read PROMPT.md and follow it." -m gpt-6.2-astra -c model_reasoning_effort=medium > "$3"; }
OV
python3 scripts/install_hook.py
echo "kit $(git -C "$K" rev-parse --short HEAD) installed; now edit CLAUDE.md project:site and project:kit"
