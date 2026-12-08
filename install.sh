#!/usr/bin/env bash
# Installs skills from this repo into Claude Code.
#
#   ./install.sh                         list the skills in this repo
#   ./install.sh <skill> [<skill>...]    install those skills for you (~/.claude/skills)
#   ./install.sh --all                   install every skill
#   ./install.sh <skill> --project DIR   install into DIR/.claude/skills (one project only)
#
# Installing a skill that is already there replaces it with this repo's version.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$HERE/skills"
DEST="$HOME/.claude/skills"
ALL=0
WANT=()

list_skills() {
  local d
  for d in "$SRC"/*/; do
    [ -f "${d}SKILL.md" ] && basename "$d"
  done
  return 0
}

while [ $# -gt 0 ]; do
  case "$1" in
    --all) ALL=1 ;;
    --project)
      [ $# -ge 2 ] || { echo "--project needs a folder, for example: --project ." >&2; exit 2; }
      mkdir -p "$2"
      DEST="$(cd "$2" && pwd)/.claude/skills"
      shift ;;
    -h|--help) sed -n '2,9p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0 ;;
    -*) echo "Unknown option: $1" >&2; exit 2 ;;
    *) WANT+=("$1") ;;
  esac
  shift
done

AVAILABLE="$(list_skills)"

if [ "$ALL" -eq 0 ] && [ ${#WANT[@]} -eq 0 ]; then
  if [ -z "$AVAILABLE" ]; then
    echo "No skills here yet. The first ones are on the way: run 'git pull' later and try again."
  else
    echo "Skills in this repo:"
    echo "$AVAILABLE" | sed 's/^/  /'
    echo
    echo "Install one:   ./install.sh <skill-name>"
    echo "Install all:   ./install.sh --all"
  fi
  exit 0
fi

if [ "$ALL" -eq 1 ]; then
  if [ -z "$AVAILABLE" ]; then
    echo "No skills here yet. Run 'git pull' later and try again."
    exit 0
  fi
  WANT=()
  while IFS= read -r s; do WANT+=("$s"); done <<< "$AVAILABLE"
fi

mkdir -p "$DEST"
FAILED=0
for s in "${WANT[@]}"; do
  s="${s%/}"
  case "$s" in */*|.*|"") echo "Not a skill name: $s" >&2; FAILED=1; continue ;; esac
  if [ ! -f "$SRC/$s/SKILL.md" ]; then
    echo "No skill called '$s'. Run ./install.sh to see the names." >&2
    FAILED=1
    continue
  fi
  if [ -e "$DEST/$s" ] || [ -L "$DEST/$s" ]; then
    rm -rf "${DEST:?}/$s"
    VERB="Updated"
  else
    VERB="Installed"
  fi
  cp -R "$SRC/$s" "$DEST/$s"
  echo "$VERB $s  ->  $DEST/$s"
done

[ "$FAILED" -eq 0 ] || exit 1
echo
echo "Done. Open Claude Code and ask in your own words. If a skill doesn't show up, type /reload-skills."
