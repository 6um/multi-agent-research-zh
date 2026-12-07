#!/usr/bin/env bash
# Generate a throwaway project from template/ and check it end to end.
# Usage: bash scripts/selftest.sh
set -euo pipefail
repo=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d "${TMPDIR:-/tmp}/mar-selftest.XXXXXX")
trap 'rm -rf "$work"' EXIT

export GIT_AUTHOR_NAME=selftest GIT_AUTHOR_EMAIL=selftest@example.invalid
export GIT_COMMITTER_NAME=selftest GIT_COMMITTER_EMAIL=selftest@example.invalid

echo "== fresh project"
python3 "$repo/scripts/init.py" "$work/demo" --name Demo --prefix demo --git >/dev/null
(cd "$work/demo" && python3 scripts/check_workflow.py)
test -f "$work/demo/.claude/skills/demo-start/SKILL.md"
test -f "$work/demo/.agents/skills/demo-handoff/agents/openai.yaml"
if grep -rIl --exclude-dir=.git -e '__PROJECT__' -e '__PREFIX__' -e '__WORK_LANG__' -e '__OUTPUT_LANG__' "$work/demo"; then
  echo "unfilled placeholders" >&2; exit 1
fi
test -z "$(git -C "$work/demo" status --porcelain)"

echo "== non-empty target is refused"
mkdir "$work/busy" && echo keep > "$work/busy/README.md"
if python3 "$repo/scripts/init.py" "$work/busy" --name Busy >/dev/null 2>&1; then
  echo "init overwrote a non-empty directory" >&2; exit 1
fi

echo "== --existing keeps user files"
python3 "$repo/scripts/init.py" "$work/busy" --name Busy --existing >/dev/null
test "$(cat "$work/busy/README.md")" = keep
test -f "$work/busy/workflow/skills/busy-start.md"

echo "== repo docs links"
python3 "$repo/scripts/check_links.py"

echo "selftest passed"
