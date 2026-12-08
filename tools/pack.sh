#!/usr/bin/env bash
# Builds downloads/<skill>.zip for every skill (or the ones named), for upload in the Claude app.
# Each ZIP holds one folder named like the skill, with SKILL.md inside it.
#
#   tools/pack.sh              pack every skill
#   tools/pack.sh <skill>...   pack only these
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT/skills"
mkdir -p "$ROOT/downloads"

NAMES=("$@")
if [ ${#NAMES[@]} -eq 0 ]; then
  for d in */; do [ -f "${d}SKILL.md" ] && NAMES+=("${d%/}"); done
fi
if [ ${#NAMES[@]} -eq 0 ]; then echo "No skills to pack yet."; exit 0; fi

for s in "${NAMES[@]}"; do
  [ -f "$s/SKILL.md" ] || { echo "No skill called '$s'" >&2; exit 1; }
  declared="$(sed -n 's/^name:[[:space:]]*//p' "$s/SKILL.md" | head -1 | tr -d '"'"'"'\r')"
  if [ -n "$declared" ] && [ "$declared" != "$s" ]; then
    echo "Folder '$s' and the name in its SKILL.md ('$declared') differ; the Claude app refuses that. Fix it first." >&2
    exit 1
  fi
  rm -f "$ROOT/downloads/$s.zip"
  zip -r -X -q "$ROOT/downloads/$s.zip" "$s" -x '*.DS_Store' -x '*/__pycache__/*' -x '*.pyc'
  echo "downloads/$s.zip"
done
