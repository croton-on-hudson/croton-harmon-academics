---
name: review-all
description: Run the full review of this repository, or of one write-up and the analysis behind it, with all four reviewers in parallel (style, facts, notebooks, structure) and merge their findings into one prioritized list. Use when the user asks for a full review, a pre-publication check, or "review everything".
argument-hint: "[optional: a write-up to focus on, e.g. wealth/wealth-effect-report.md]"
---

Full review. Focus: $ARGUMENTS

This launches several agents and takes a while. Tell the user how many before starting.

1. **Set the scope.**
   - **A write-up was named:** style and facts for that file; the notebooks its numbers come from (find them through its footnotes and its folder README); structure for its folder plus the root README.
   - **Nothing named:** the main report plus every other write-up listed in the root README's "Start here"; every notebook in the "Notebooks" list; structure for the whole repo. That is a large job (about 15-25 agents). Confirm with the user before starting, and offer a narrower first pass (the main report and the notebooks behind its Bottom line).
   - **The main report** is being edited on claude.ai. Ask whether to review that version; if so, read it with the Claude Docs `read` tool and save it to the session scratchpad first, as in the `fact-check` skill.
2. **Launch the reviewers in one message**, so they run in parallel: `style-reviewer` per write-up, `fact-checker` per write-up (split long ones by section, as the `fact-check` skill describes), `notebook-reviewer` per notebook, and one `repo-structure-reviewer`.
3. **Merge.** When all have finished:
   - Remove duplicates. When two reviewers found the same problem from different sides (a write-up misstates a number and the notebook reviewer found the same mismatch), keep one finding and note both sources.
   - Order by severity, then by how prominent the text is (Bottom line and bold sentences first).
   - Group by file.
4. **Report.** Lead with a short overall verdict: is this ready for the intended readers, and what most needs fixing first? Then counts by severity and kind, then the Must fix list in full, then Should fix. Save the full merged findings, including Consider items and the audit tables, to a markdown file in the session scratchpad and give its full path.
5. **Offer to apply**, in severity order. Facts go to every copy listed in `.claude/review-guide.md`. Never edit `reports/academic-performance-report.md`; give its fixes as a list for the claude.ai document.
