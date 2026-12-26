# How errors were classified

These are the rules the classifiers followed when reading the conversation logs (see `extract_logs.py`) and writing `errors.csv`. Only two kinds of error by the AI are counted.

## What counts

**Factual error:** something the AI wrote (in a write-up, CSV, facts or claims table, chart title or label, notebook text, or a message to the person) that is false against its source or the data. This includes:
- a wrong number, percentage, year, grade, rank, count or rounding
- a wrong name, date, quote, timestamp, page number or link target for a cited source
- a wrong attribution (who said or published something) or a wrong verdict on a claim
- two copies of the same fact that disagree (at least one is wrong)
- a statement the data contradict, such as "in every grade" when one grade went the other way, or a chart title that says the opposite of what the notebook found

**Computational error:** a mistake in code, data handling or method that produced, or would have produced, a wrong number or chart. This includes:
- a bug, wrong filter, wrong denominator, wrong join, double counting or dropped rows
- mislabeled years, grades, schools or student groups in the data
- a wrong comparison group, or a method applied wrongly (a wrong test, interval or weighting)
- saved outputs or charts that don't match what the code produces when re-run
- a chart that plots wrong values

## What doesn't count

Wording, tone, emphasis, clarity, jargon, length, layout and design; missing caveats or context where nothing stated is false; missing sources for true statements; items a reviewer could not check; broken or disallowed links, file naming and repo structure; house-style rules; and a reviewer's suggestion for a better method when the existing one is not wrong. Errors in the district's own claims or in source data are not the AI's errors, and neither are problems in text the person dictated.

A reviewer finding that turned out to be mistaken, or that the record shows was rejected, is not counted.

## Fields in errors.csv

| Field | Meaning |
|---|---|
| `record` | Where in the logs it was found: `agent:<id>` for an agent's final report, `msg:<uuid>` for a person's message, `main:<uuid>` for the main conversation |
| `date` | Date and time of the record (UTC) |
| `detected_by` | `person`, or the agent type that found it (`fact-checker`, `notebook-reviewer`, `visual-style-reviewer`, `style-reviewer`, `repo-structure-reviewer`, `general-purpose`, `report-writer`, `main-agent`) |
| `error_type` | `factual` or `computational` |
| `where` | The file or chart that held the error |
| `summary` | One short sentence on what was wrong (no teachers' names) |
| `severity` | The reviewer's rating where it gave one (`must`, `should`, `consider`), else blank |
| `confidence` | `definite` if the record shows the error against its source or data, `likely` if it is a well-supported finding but not shown outright |
| `key` | A short label for the specific error, used to merge repeat findings of the same error |
