---
name: review-style
description: Review the writing style of a report, README or catalog in this repository (plain language, neutral tone, consistent terms, house style) using the style-reviewer agent. Use when the user asks to review, edit or polish the writing of a markdown file here.
argument-hint: "[file or section, e.g. staffing/staffing-report.md]"
---

Review the writing in: $ARGUMENTS

1. **Pick the target.** If no file was given, ask which one, and suggest the files changed since the last commit (`git status`, `git diff --stat`). Accept a section name (a heading) to narrow the review.
2. **Run the review.** Launch the `style-reviewer` agent with the file path, the section if any, and a one-line note on the intended reader if the user gave one. For more than one file, launch one agent per file in a single message so they run in parallel.
3. **Report back.** Lead with the counts by severity and the agent's top three changes. Then list the Must fix and Should fix findings with their suggested rewrites. Summarize the Consider items in a line or two unless the user asks for all of them.
4. **Offer to apply.** Ask which fixes to apply, then hand them to the `report-writer` agent; don't edit write-ups in the main conversation.
