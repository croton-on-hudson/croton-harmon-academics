---
name: fact-check
description: Fact-check a write-up in this repository against its sources (repo data, claims list, district slides, board videos and transcripts, NAEP, College Board, Census, IRS) and against the other copies of each fact, using the fact-checker agent. Use when the user asks to check facts, numbers, quotes, citations or footnotes, or to make sure copies agree.
argument-hint: "[file, section, or sentences to check]"
---

Fact-check: $ARGUMENTS

1. **Pick the target.** If nothing was given, ask what to check, and suggest the files changed since the last commit. The user can name a file, a heading within it, or paste sentences.
2. **Split long files.** A file with more than about 150 lines of findings (the main report has about 600) is too much for one agent to check thoroughly. Split it by its `##` sections into 3-5 groups of roughly equal length, and launch one `fact-checker` agent per group in a single message so they run in parallel. Tell each agent its line range and that the footnotes are at the end of the file. For a shorter file, launch one agent.
3. **What to tell each agent:** the file path, the line range or section, and that it must check every checkable statement in that range, not a sample.
4. **Merge and report.** Combine the agents' findings, drop duplicates, and order them by severity. Lead with: statements checked, Verified, Discrepancy, Unsupported, Unsourced, Cannot check here. Then list each non-Verified finding with its evidence and suggested fix. Offer the full audit table as a file in the scratchpad rather than pasting it.
5. **Offer to apply.** Ask which corrections to make. Changes to write-ups (the reports, sub-reports and catalog) go to the `report-writer` agent with the approved findings; don't edit them in the main conversation. Apply them to every copy of the fact (the guide lists them in `.claude/review-guide.md`). Claim records live in `claims/scripts/claims_v3.py`, which writes `claims/claims_v3.csv`: make record corrections there and re-run it, not in the CSV.
6. **Update the board's record.** For every checked statement that has a row in `facts/facts.csv` or `facts/claim_tags.csv`, record the result: `python3 scripts/sync_board.py stamp ID ... --status <Verified | Needs correction | Cannot verify> --note "<short reason>"` (Discrepancy, Unsupported and Unsourced all map to Needs correction; say which in the note). Offer to add rows to `facts/facts.csv` for checked statements that have none. Then run `python3 scripts/sync_board.py validate`. The board updates when the change is pushed.
