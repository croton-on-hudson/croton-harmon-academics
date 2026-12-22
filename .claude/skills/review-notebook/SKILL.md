---
name: review-notebook
description: Review the analysis in one or more of this repository's Jupyter notebooks or analysis scripts (methods, statistics, reproducibility, and whether the write-ups match the results) using the notebook-reviewer agent, which re-runs them in a scratch copy. Use when the user asks to review, check or re-run a notebook or the analysis behind a finding.
argument-hint: "[notebook path(s), a folder, or 'all']"
---

Review the analysis in: $ARGUMENTS

1. **Pick the targets.**
   - A path: review that notebook or script.
   - A folder: review every `.ipynb` and `.py` in it.
   - `all`: every notebook in the root README's "Notebooks" list, plus `claims/scripts/claims_v3.py` and the scripts in `initiatives/scripts/`.
   - A finding ("the Algebra I adjustment"): find the notebook that produces it from the folder READMEs, and confirm the choice with the user.
   - Nothing: ask, and suggest notebooks changed since the last commit.
2. **Run the review.** Launch one `notebook-reviewer` agent per notebook, all in a single message so they run in parallel. Tell each agent the notebook path and its step number in the README's run order. Notebooks that need the NYSED Access databases or other downloads will be reviewed partly statically; that's expected.
3. **Report back.** Lead with the reproducibility table (merged across agents) and counts by severity. Then list Must fix and Should fix findings, keeping method problems (analysis) separate from write-ups that misstate results (fact).
4. **Offer to act.** Ask which fixes to make. Changes to write-ups (the reports, sub-reports and catalog) go to the `report-writer` agent with the approved findings; don't edit them in the main conversation. A notebook change that alters a number means the write-ups citing that number need updating too; list them. Re-run a changed notebook in place only when the user asks.
