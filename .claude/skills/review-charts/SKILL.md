---
name: review-charts
description: Review the charts and visuals in this repository (accuracy against the data and text, whether each clearly shows its trend, legible legends and labels, a consistent palette, and how they fit into the write-ups) using the visual-style-reviewer agent. Use when the user asks to check, polish or restyle charts, figures, legends or visualizations.
argument-hint: "[optional: a chart, notebook or write-up, e.g. reports/charts/charts.ipynb]"
---

Review the visuals in: $ARGUMENTS

1. **Pick the target.** With no argument, review every committed image and where it's embedded. Given a write-up, review the charts embedded in it. Given a notebook, review the charts it draws.
2. **Run the review.** Launch the `visual-style-reviewer` agent with the target. If there are more than about 8 charts, split them across two agents in one message, by folder, so they run in parallel.
3. **Report back.**
   - Lead with a one-line verdict per chart and the counts by severity.
   - List the Must fix and Should fix findings with their concrete fixes.
   - Give the paths of any mock-ups the agent saved.
4. **Offer to apply.** Ask which fixes to apply.
   - **Notebook changes:** make them in the main conversation. Re-run the notebook with the pipenv environment to regenerate the images, then look at the new images before committing.
   - **Captions, alt text and placement in the write-ups:** these go to the `report-writer` agent.
