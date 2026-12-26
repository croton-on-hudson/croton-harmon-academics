# Working in this repository

See `README.md` for what the project is, and `.claude/review-guide.md` for house style, data definitions and which copies of a fact must agree.

## Rules

- **Only the `report-writer` agent edits the write-ups:** `reports/academic-performance-report.md`, the sub-reports (`initiatives/initiatives-report.md`, `wealth/wealth-effect-report.md`, `staffing/staffing-report.md`, `spending/spending-report.md`, `ap/ap-report.md`, `disadvantaged/economically-disadvantaged-report.md`, `algebra/algebra-report.md`, `high-school/high-school-report.md`, `grades-3-8/grades-3-8-report.md`, `national/README.md`, `reports/preface.md` (front matter of the PDF), `reports/how-to-read.md` (how to read the comparisons, and the glossary), `sex/girls-and-boys-report.md`, `reappointment/README.md`, `vision-map/vision-map-report.md`, `meetings/meeting-language-report.md`, `arts/arts-report.md`, `courses/README.md`) and `claims/positive-claims/catalog.md`. Researchers and reviewers (fact-checker, style-reviewer, notebook-reviewer, visual-style-reviewer, repo-structure-reviewer) never write to them. They report findings; once the person approves, hand the findings to `report-writer`. Data, CSVs, notebooks and scripts are changed in the main conversation.
- **Commit straight to main.** No branches or pull requests.
- **Facts and claims stay in sync with the project board.** Any change to a fact or claim (its number, wording, source, verdict or tags) goes into `facts/facts.csv`, `facts/claim_tags.csv`, `claims/claims_v3.csv` or `trend-adjusted/claims_verdicts.csv`, never onto the board. Run `python3 scripts/sync_board.py validate` before committing. The Action syncs on push; if it can't run, sync by hand (`sync --dry-run`, then `sync`). A new fact in a write-up gets a new row in `facts/facts.csv`. After checking a fact, record it with `stamp` (see `facts/README.md`).
- **Teachers are never named**, in write-ups, CSVs that feed the board, or issues.
- **The PDF is rebuilt whenever a write-up changes.** The README links to the committed `pdf/croton-harmon-academic-performance.pdf`. Before pushing changes to any write-up, its images or the PDF build files: commit the content, run `python3 scripts/build_pdf.py` (its title page then carries that commit's version), stamp the version with `python3 scripts/stamp_version.py --stamp --commit <content commit>`, and commit `pdf/` and the stamp together with `[skip ci]` so the version Action doesn't stamp a second version. A Claude Code hook and the git pre-push hook (`.githooks/pre-push`; turn it on with `git config core.hooksPath .githooks`) refuse the push while `python3 scripts/build_pdf.py --check` finds the PDF out of date.
- **Python:** use the pipenv environment (`pipenv sync`, then `pipenv run ...`). It lives in `.venv/`.

## Before every commit: update the AI usage stats

`AI-USAGE.md` holds the full count of how the person directed the work, and the README's "How much the person directed the work" section holds a two-sentence summary of it. Both must be current in every commit. A hook blocks `git commit` unless `AI-USAGE.md` and `README.md` are both staged.

1. Count the person's messages since the last update from this project's Claude Code conversation logs (`~/.claude/projects/<this project>/*.jsonl`), and add them to the totals. A message is either an entry of type `user` that the person typed (not a tool result or system text) or an `attachment` of type `queued_command` (a message sent while Claude was working). Answers to Claude's multiple-choice questions arrive as tool results; count them as approval choices, not messages.
2. Sort each new message into one type: **probing question**, **instruction** (scope, methods, content, presentation, workflow) or **correction or reversal**. Approvals and short replies ("I've written it") count toward the total but no type, as `AI-USAGE.md` already does.
3. In `AI-USAGE.md`, update the "Last updated" date and the hours since the first message, the three counts, and the total. Copy the date, hours and counts into the README summary.
4. Add each new instruction to the "The person asked for" list as a short clause, and each new question or correction to its sentence, in `AI-USAGE.md`'s existing style.
5. Stage `AI-USAGE.md` and `README.md` with the rest of the commit.
