"""Writes ai-usage/ai_errors.ipynb. Run: pipenv run python ai-usage/build_notebook.py,
then execute the notebook with nbconvert."""
import nbformat as nbf

md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
cells = [
    md("""# Factual and computational errors by the AI, and who caught them

This notebook counts the factual and computational errors the AI made while producing this project, and whether an AI agent or the person caught each one. It reads `errors.csv`, which was built in three steps:

1. **Extraction.** `extract_logs.py` pulls from the Claude Code conversation logs every message the person typed, the final report of every agent run (reviewers, writers and researchers, including the agents of the full-review workflow), and passages where the main conversation's AI said it had erred.
2. **Classification.** Fifteen classifier agents read those records against the rules in `classification-rules.md` and wrote one row per finding of a factual or computational error. Wording, layout, missing caveats, links and unverifiable items are excluded. Nine passages from the main conversation were classified by hand.
3. **Merging.** Another agent grouped findings of the same underlying error (later review rounds often re-found an error, or two reviewers found it) into one `cluster`.

**Definitions**
- A **finding** is one row: one error reported once by one agent or by the person.
- An **error** is one cluster: one underlying mistake, however many times it was found.
- An error was **caught by the agents** if its first finding came from an agent, and **caught by the person** if the person's message came first.
- **Definite** means the record shows the error against the source or data; **likely** means a well-supported finding that the record doesn't show outright.

**Limits**
- **Coverage:** the local logs start at 3:51 PM New York time on December 22, 2026. Work done before then (from December 21, partly in earlier cloud sessions) is not covered, including several corrections `AI-USAGE.md` lists, such as a mislabeled comparison group.
- **Classification is judgment:** the classifiers read summaries written by the reviewers, not the files themselves. A reviewer's finding was counted unless the record shows it was mistaken or rejected; whether each was then fixed was not traced.
- **What is counted:** errors in agent messages that never reached a file are included, for example a reviewer's mistaken suggestion that a writer caught.
- **Missing records:** some reviewer reports pointed to fuller notes saved elsewhere; only the final reports were read."""),
    code("""import pandas as pd
import matplotlib.pyplot as plt

e = pd.read_csv('errors.csv', parse_dates=['date'])
e['day'] = e['date'].dt.tz_convert('America/New_York').dt.date
AGENT_GROUP = {
    'fact-checker': 'fact-checker', 'notebook-reviewer': 'notebook-reviewer',
    'visual-style-reviewer': 'chart reviewer', 'style-reviewer': 'style reviewer',
    'repo-structure-reviewer': 'structure reviewer', 'report-writer': 'writer',
    'general-purpose': 'other agents', 'fork': 'other agents', 'main-agent': 'other agents',
    'person': 'person'}
e['found_by'] = e['detected_by'].map(AGENT_GROUP)
assert e['found_by'].notna().all()
assert e['id'].is_unique and e['cluster'].notna().all()
print(f'{len(e)} findings, {e.cluster.nunique()} distinct errors')
print(f"logs cover {e.date.min():%Y-%m-%d %H:%M} to {e.date.max():%Y-%m-%d %H:%M} UTC")"""),
    md("## 1. Findings, by who found them and type"),
    code("""t = pd.crosstab(e['found_by'], e['error_type'], margins=True, margins_name='total')
t.sort_values('total', ascending=False)"""),
    md("## 2. Distinct errors, by who caught them first\n\nEach error is credited to its earliest finding. Its type and confidence are those of that finding; an error is `definite` if any of its findings is."),
    code("""first = e.sort_values('date').groupby('cluster').first()
first['confidence'] = e.groupby('cluster')['confidence'].agg(lambda s: 'definite' if (s == 'definite').any() else 'likely')
first['times_found'] = e.groupby('cluster').size()
first['caught_by'] = first['found_by'].where(first['found_by'] == 'person', 'agents')
summary = pd.crosstab(first['caught_by'], first['error_type'], margins=True, margins_name='total')
summary"""),
    code("""pd.crosstab([first['caught_by'], first['error_type']], first['confidence'], margins=True, margins_name='total')"""),
    code("""by_agent = pd.crosstab(first['found_by'], first['error_type'], margins=True, margins_name='total')
by_agent.sort_values('total', ascending=False)"""),
    md("## 3. Errors the person also flagged\n\nErrors the person pointed out, and whether an agent had already found the same error."),
    code("""p = e[e.found_by == 'person']
for c in p.cluster:
    rows = e[e.cluster == c].sort_values('date')
    print(f"- {rows.cluster_label.iloc[0]}  (first found by {rows.found_by.iloc[0]}, {rows.day.iloc[0]}; found {len(rows)} time(s))")"""),
    md("## 4. How often errors were found more than once"),
    code("""first['times_found'].value_counts().sort_index().rename('errors').to_frame()"""),
    md("## 5. Errors caught, by day\n\nDistinct errors by the day (New York time) of their first finding. The count depends on how much was written and reviewed each day, not only on how error-prone the work was."),
    code("""daily = pd.crosstab(first['day'], first['error_type'])
daily['total'] = daily.sum(axis=1)
daily"""),
    code("""ax = daily[['factual', 'computational']].plot.bar(stacked=True, color=['#E87722', '#222222'], figsize=(7, 3.5), rot=0)
ax.set_xlabel(''); ax.set_ylabel('Distinct errors first found')
ax.set_title('Factual and computational errors caught each day')
for s in ['top', 'right']: ax.spines[s].set_visible(False)
plt.tight_layout()"""),
    md("## 6. Where the errors were\n\nThe file or folder that held each error, grouped by top-level folder."),
    code("""first['area'] = first['where'].fillna('').str.extract(r'^([\\w\\-]+)/')[0].fillna('other or message')
first['area'].value_counts().rename('errors').to_frame()"""),
    md("## 7. Computational errors\n\nAll distinct computational errors, for review."),
    code("""pd.set_option('display.max_colwidth', 200)
first[first.error_type == 'computational'][['found_by', 'day', 'confidence', 'cluster_label']].sort_values('day')"""),
    md("## 8. Summary"),
    code("""n = len(first)
a = (first.caught_by == 'agents').sum(); pp = (first.caught_by == 'person').sum()
f = (first.error_type == 'factual').sum(); c = (first.error_type == 'computational').sum()
d = (first.confidence == 'definite').sum()
print(f'{n} distinct errors ({f} factual, {c} computational) from {len(e)} findings.')
print(f'Caught first by the agents: {a} ({a/n:.0%}); by the person: {pp}.')
print(f'Definite: {d}; likely: {n-d}.')"""),
]
nb = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"name": "python3", "display_name": "Python 3"}})
nbf.write(nb, "ai-usage/ai_errors.ipynb")
