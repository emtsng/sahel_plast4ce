#!/usr/bin/env bash
# Apply Claude commit 90f56f8 via email patch (not on GitHub until push succeeds).
set -euo pipefail
cd "$(dirname "$0")/.."

PATCH="${1:-$HOME/Downloads/sahel-plast4ce-rebrand.patch}"
if [[ ! -f "$PATCH" ]]; then
  echo "Patch not found: $PATCH"
  echo "Save the file from Claude (WhatsApp/email) to Downloads, or run:"
  echo "  $0 /path/to/sahel-plast4ce-rebrand.patch"
  exit 1
fi

git checkout main
git pull origin main
git branch -D claude/rebrand-and-content-fixes 2>/dev/null || true
git checkout -b claude/rebrand-and-content-fixes

if ! git am "$PATCH"; then
  echo ""
  echo "git am failed. To undo partial apply: git am --abort"
  echo "If only conflicts: fix files, then: git add -A && git am --continue"
  exit 1
fi

git log --oneline -3
echo ""
echo "Review the commits above. Then merge to main:"
echo "  git checkout main && git merge claude/rebrand-and-content-fixes && git push origin main"