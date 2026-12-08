#!/usr/bin/env bash
# Puts this repo's site/skills.json on the website's /learn pages (8 Dec 2026: "deploy automatically").
#
# Run it right after pushing this repo. It copies site/skills.json into the website repo
# (website_repo in ../ai_skills_local.json) as src/skills/skillsData.json, commits only that file as
# "ai-skills sync" and pushes it to main. The website's own deploy workflow then builds and deploys,
# and refuses any "ai-skills sync" commit that changes anything else, so the website's main pages
# never change from here. It uses this Mac's GitHub login (gh), so no token is stored anywhere.
#
#   tools/sync_website.sh            check, commit, push
#   tools/sync_website.sh --dry-run  everything except the push
#
# It works in its own fresh copy of the website's main branch, never in a working copy,
# so whatever is open there is never pushed by accident.
set -euo pipefail

DRY=0
[ "${1:-}" = "--dry-run" ] && DRY=1
HERE="$(cd "$(dirname "$0")/.." && pwd)"
LOCAL="$HERE/../ai_skills_local.json"
WEBSITE_REPO="${WEBSITE_REPO:-$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["website_repo"])' "$LOCAL" 2>/dev/null)}"
[ -n "$WEBSITE_REPO" ] || { echo "No website_repo in $LOCAL, so nothing was pushed."; exit 1; }
FILE="src/skills/skillsData.json"

cd "$HERE"
python3 tools/video_pages.py --check

WORK="${TMPDIR:-/tmp}/ai-skills-sync-$$"
rm -rf "$WORK"
trap 'rm -rf "$WORK"' EXIT
git clone --quiet --depth 1 --branch main "$WEBSITE_REPO" "$WORK"
cd "$WORK"

# The /learn pages must be on main before their data is (the first deploy needs its own yes).
if [ ! -f src/skills/data.js ]; then
  echo "The website's main branch has no /learn pages yet, so nothing was pushed. Deploy feature/skills-page first."
  exit 1
fi

cp "$HERE/site/skills.json" "$FILE"
if git diff --quiet -- "$FILE"; then
  echo "The website already has this data. Nothing to push."
  exit 0
fi
others="$(git status --porcelain | grep -v " $FILE\$" || true)"
if [ -n "$others" ]; then
  echo "Something other than $FILE changed, so nothing was pushed:"
  echo "$others"
  exit 1
fi

git add "$FILE"
GIT_AUTHOR_NAME="ai-skills sync" GIT_AUTHOR_EMAIL="ai-skills-sync@users.noreply.github.com" \
  git commit --quiet -m "Skills data from ai-skills $(git -C "$HERE" rev-parse --short HEAD 2>/dev/null || echo local)"
changed="$(git diff --name-only HEAD~1 HEAD)"
[ "$changed" = "$FILE" ] || { echo "The commit holds more than $FILE: $changed"; exit 1; }
git log -1 --format='Commit: %h by %an: %s'

if [ "$DRY" = 1 ]; then
  echo "Dry run: not pushed."
  exit 0
fi
git push --quiet origin HEAD:main
echo "Pushed. The website deploys on its own (gh run list in the website repo shows it)."
