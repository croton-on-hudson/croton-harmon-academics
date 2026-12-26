#!/bin/bash
# PreToolUse hook: block `git push` when the committed PDF is older than the write-ups it is built from
# (python3 scripts/build_pdf.py --check), so the README's PDF link always gives the current report.
input=$(cat)
cmd=$(printf '%s' "$input" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))')
case "$cmd" in
  *"git push"*) ;;
  *) exit 0 ;;
esac
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
if python3 scripts/build_pdf.py --check >/dev/null 2>&1 && git diff --quiet HEAD -- pdf/; then
  exit 0
fi
cat <<'JSON'
{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"The PDF is out of date or not committed. Commit the content, rebuild with python3 scripts/build_pdf.py (so its title page carries that commit's version), stamp the version (python3 scripts/stamp_version.py --stamp --commit <content commit>), commit pdf/ and the stamp with [skip ci], then push."}}
JSON
