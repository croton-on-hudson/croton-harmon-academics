#!/bin/bash
# PreToolUse hook: block `git commit` unless README.md is part of the commit,
# so the "How much the person directed the work" stats are updated every time.
input=$(cat)
cmd=$(printf '%s' "$input" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))')
case "$cmd" in
  *"git commit"*) ;;
  *) exit 0 ;;
esac
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
staged=$(git diff --cached --name-only)
case "$cmd" in *" -a"*|*"--all"*) staged="$staged
$(git diff --name-only)";; esac
if printf '%s\n' "$staged" | grep -qx 'README.md'; then
  exit 0
fi
cat <<'EOF'
{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"README.md is not in this commit. Before every commit, update the README's 'How much the person directed the work' section (date, hours since the first message, message counts by type, new instruction topics) as CLAUDE.md describes, stage README.md, then commit."}}
EOF
