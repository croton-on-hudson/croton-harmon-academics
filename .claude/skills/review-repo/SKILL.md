---
name: review-repo
description: Review how this repository is organized for a newcomer (README path, folder READMEs, broken links, orphan or duplicate files, naming, and whether each big finding can be traced from the report to its notebook, data and source) using the repo-structure-reviewer agent. Use when the user asks whether the repo is easy to follow, to clean it up, or to check links.
argument-hint: "[optional: a folder, or a reader in mind, e.g. 'a journalist']"
---

Review the repository's structure. Scope or reader: $ARGUMENTS

1. **Run the review.** Launch the `repo-structure-reviewer` agent. Pass the folder if one was named (otherwise the whole repo), and the intended reader if the user gave one (otherwise a resident or journalist new to the project).
2. **Report back.** Lead with the agent's answer to its 10-minute test, in two or three sentences. Then give the traced-findings table, the broken links, the possibly orphaned files, and the Must fix and Should fix findings.
3. **Offer to act.** Ask which changes to make. Before moving, renaming or deleting any file, `grep -rn` for references to it and list every link that would need updating, including links in the claude.ai copy of the main report. Delete nothing without the user's say-so. Never edit `reports/academic-performance-report.md` (it is locked).
