---
name: fact-check
description: Fact-check a write-up in this repository against its sources (repo data, claims list, district slides, board videos and transcripts, NAEP, College Board, Census, IRS) and against the other copies of each fact, using the fact-checker agent. Use when the user asks to check facts, numbers, quotes, citations or footnotes, or to make sure copies agree.
argument-hint: "[file, section, or sentences to check]"
---

Fact-check: $ARGUMENTS

1. **Pick the target.** If nothing was given, ask what to check, and suggest the files changed since the last commit. The user can name a file, a heading within it, or paste sentences.
2. **The main report.** If the target is `reports/academic-performance-report.md`, tell the user the repo copy may be behind the version on claude.ai (see the README), and ask which one to check. For the claude.ai version, read it with the Claude Docs `read` tool and save the text to a file in the session scratchpad. Give the agent that path, and say that its footnotes and links point into this repo.
3. **Split long files.** A file with more than about 150 lines of findings (the main report has about 600) is too much for one agent to check thoroughly. Split it by its `##` sections into 3-5 groups of roughly equal length, and launch one `fact-checker` agent per group in a single message so they run in parallel. Tell each agent its line range and that the footnotes are at the end of the file. For a shorter file, launch one agent.
4. **What to tell each agent:** the file path, the line range or section, and that it must check every checkable statement in that range, not a sample.
5. **Merge and report.** Combine the agents' findings, drop duplicates, and order them by severity. Lead with: statements checked, Verified, Discrepancy, Unsupported, Unsourced, Cannot check here. Then list each non-Verified finding with its evidence and suggested fix. Offer the full audit table as a file in the scratchpad rather than pasting it.
6. **Offer to apply.** Ask which corrections to make. Apply them to every copy of the fact (the guide lists them in `.claude/review-guide.md`), except `reports/academic-performance-report.md`, which is locked. Corrections for it go to the user as a list for the claude.ai document.
7. **Update the board's record.** For every checked statement that has a row in `facts/facts.csv` or `facts/claim_tags.csv`, record the result: `python3 scripts/sync_board.py stamp ID ... --status <Verified | Needs correction | Cannot verify> --note "<short reason>"` (Discrepancy, Unsupported and Unsourced all map to Needs correction; say which in the note). Offer to add rows to `facts/facts.csv` for checked statements that have none. Then run `python3 scripts/sync_board.py validate`. The board updates when the change is pushed.
