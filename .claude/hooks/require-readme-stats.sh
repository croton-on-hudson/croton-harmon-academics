#!/bin/bash
# PreToolUse hook: block `git commit` unless AI-USAGE.md and README.md are both
# part of the commit, so the usage stats and their README summary are updated every time.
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
if printf '%s\n' "$staged" | grep -qx 'README.md' && printf '%s\n' "$staged" | grep -qx 'AI-USAGE.md'; then
  exit 0
fi
# A commit of only the rebuilt PDF and the version stamp (CLAUDE.md, "The PDF is rebuilt") needs no stats update
others=$(printf '%s\n' "$staged" | grep -v '^$' | grep -v '^pdf/' | grep -vx 'reports/academic-performance-report.md')
if [ -z "$others" ] && printf '%s\n' "$staged" | grep -q '^pdf/'; then
  changed=$(git diff --cached -U0 -- reports/academic-performance-report.md | grep '^[-+][^-+]' | grep -v '<!-- version -->')
  [ -z "$changed" ] && exit 0
fi
cat <<'EOF'
{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"AI-USAGE.md and README.md must both be in this commit. Before every commit, update AI-USAGE.md (date, hours since the first message, message counts by type, new instruction topics) and the README's summary of it, as CLAUDE.md describes, stage both, then commit."}}
EOF
