"""Pull the records needed to count the AI's factual and computational errors
out of the Claude Code conversation logs.

Reads the logs from both places they are kept (the live copy under
~/.claude/projects and the never-pruned copy in logs/, which is gitignored),
takes the union by file name, and writes four JSON files to ai-usage/work/
(gitignored, because the logs quote meeting text and may name people):

  person_messages.json  every message the person typed, with the end of the
                        AI message just before it for context
  reviewer_reports.json the final report of every reviewer agent run
  other_agents.json     the final report of every other agent run
                        (general-purpose, fork, report-writer)
  self_corrections.json passages where the main conversation's AI said it had
                        made a mistake (found by keyword, then classified by hand)

These are the inputs to the hand classification in errors.csv.
Run: pipenv run python ai-usage/extract_logs.py
"""
import glob
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = "-Users-foobarstein-Documents-croton-croton-schools-croton-harmon-academics"
SOURCES = [os.path.join(REPO, "logs", PROJECT), os.path.expanduser(f"~/.claude/projects/{PROJECT}")]
OUT = os.path.join(REPO, "ai-usage", "work")
REVIEWERS = {"fact-checker", "notebook-reviewer", "visual-style-reviewer", "style-reviewer", "repo-structure-reviewer"}
WORKFLOW_ROLES = {"facts": "fact-checker", "nb": "notebook-reviewer", "charts": "visual-style-reviewer",
                  "style": "style-reviewer", "structure": "repo-structure-reviewer"}

# Phrases with which the AI owns up to its own mistake in the main conversation.
SELF_RE = re.compile(
    r"\b(I was wrong|my mistake|my error|I made an error|I made a mistake|I mislabel|I miscount|"
    r"I misread|I misstated|I got (?:that|this|it) wrong|was wrong:|that was wrong|"
    r"(?:an?|the) (?:error|bug|mistake) in (?:my|the|our)|I introduced|I had (?:the|it) wrong|"
    r"correction:|I need to correct|I should correct|turned out to be wrong|was incorrect|is incorrect|"
    r"mislabeled|miscomputed|off by one|double[- ]counted)",
    re.I,
)


def union_files(pattern):
    """Map relative path -> absolute path, preferring the larger copy."""
    files = {}
    for src in SOURCES:
        for f in glob.glob(os.path.join(src, pattern)):
            rel = os.path.relpath(f, src)
            if rel not in files or os.path.getsize(f) > os.path.getsize(files[rel]):
                files[rel] = f
    return files


def text_of(content):
    if isinstance(content, str):
        return content
    return "".join(c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text")


def load(path):
    rows = []
    with open(path) as fh:
        for line in fh:
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return rows


def person_text(raw):
    t = re.sub(r"<(system-reminder|ide_selection|ide_opened_file)>.*?</\1>", "", raw, flags=re.S).strip()
    if not t:
        return None
    if t.startswith(("<task-notification", "<artifact-content", "<local-command", "<command-", "[Request interrupted")):
        return None
    if "summarized conversation" in t[:400] or "session is being continued" in t[:300]:
        return None
    return t


def main():
    os.makedirs(OUT, exist_ok=True)
    person, selfc = [], []
    for rel, path in sorted(union_files("*.jsonl").items()):
        session = rel[:-6]
        prev_ai = ""
        for x in load(path):
            kind = x.get("type")
            if x.get("isSidechain"):
                continue
            if kind == "user" and not x.get("isMeta"):
                c = x["message"]["content"]
                if isinstance(c, list) and any(i.get("type") == "tool_result" for i in c if isinstance(i, dict)):
                    continue
                t = person_text(text_of(c))
                if t:
                    person.append(dict(session=session, uuid=x["uuid"], ts=x.get("timestamp"), text=t, prev_ai=prev_ai[-700:]))
            elif kind == "attachment" and x.get("attachment", {}).get("type") == "queued_command":
                a = x["attachment"]
                t = person_text(text_of(a.get("prompt") or a.get("content") or ""))
                if t:
                    person.append(dict(session=session, uuid=x["uuid"], ts=x.get("timestamp"), text=t, prev_ai=prev_ai[-700:], queued=True))
            elif kind == "assistant":
                t = text_of(x["message"]["content"])
                if t.strip():
                    prev_ai = t
                    for m in SELF_RE.finditer(t):
                        s, e = max(0, m.start() - 500), min(len(t), m.end() + 500)
                        selfc.append(dict(session=session, uuid=x["uuid"], ts=x.get("timestamp"), match=m.group(0), text=t[s:e]))
                        break
    # Drop duplicate person messages (same text and time appear in both copies of a resumed session).
    seen, uniq = set(), []
    for p in sorted(person, key=lambda p: p["ts"] or ""):
        k = (p["ts"], p["text"])
        if k not in seen:
            seen.add(k)
            uniq.append(p)
    person = uniq

    reviewers, others = [], []
    agent_files = union_files("*/subagents/*.jsonl")
    agent_files.update(union_files("*/subagents/workflows/*/*.jsonl"))  # agents run inside workflows
    for rel, path in sorted(agent_files.items()):
        meta_path = path[:-6] + ".meta.json"
        meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {}
        msgs = [x for x in load(path) if x.get("type") in ("user", "assistant")]
        if not msgs:
            continue
        final = ""
        for x in reversed(msgs):
            if x["type"] == "assistant" and text_of(x["message"]["content"]).strip():
                final = text_of(x["message"]["content"])
                break
        rec = dict(
            session=rel.split("/")[0],
            agent=os.path.basename(path)[:-6],
            type=meta.get("agentType", "unknown"),
            description=meta.get("description"),
            ts=msgs[0].get("timestamp"),
            prompt=text_of(msgs[0]["message"]["content"])[:1500],
            final=final,
        )
        if rec["type"] == "workflow-subagent":  # the full-review workflow's reviewers, named by task
            prefix = (rec["description"] or "").split(":")[0]
            rec["type"] = WORKFLOW_ROLES.get(prefix, rec["type"])
        (reviewers if rec["type"] in REVIEWERS else others).append(rec)

    for name, data in [("person_messages", person), ("reviewer_reports", reviewers),
                       ("other_agents", others), ("self_corrections", selfc)]:
        data.sort(key=lambda r: r.get("ts") or "")
        json.dump(data, open(os.path.join(OUT, f"{name}.json"), "w"), indent=1)
        print(f"{name}: {len(data)} records, {sum(len(r.get('final', r.get('text', ''))) for r in data):,} characters")
    first = person[0]["ts"] if person else None
    print("first person message in logs:", first)
    write_batches(person, reviewers, others)


# Report-writer runs mostly describe fixes they were handed, so only their paragraphs that
# mention an error are sent for classification (to catch errors the writer found on its own).
ERROR_WORDS = re.compile(r"wrong|incorrect|error|mismatch|disagree|did(?:n't| not) match|miscount|mislabel|"
                         r"bug|off by|stale|double[- ]count|contradict|should (?:have been|be) \d", re.I)
BATCH_CHARS = 240_000


def write_batches(person, reviewers, others):
    """Split the records into files of about 60,000 words for the classifiers."""
    bdir = os.path.join(OUT, "batches")
    os.makedirs(bdir, exist_ok=True)
    for f in glob.glob(os.path.join(bdir, "*.md")):
        os.remove(f)
    agent_blocks = []
    for r in reviewers + others:
        body = r["final"]
        if r["type"] == "report-writer":
            paras = [p for p in re.split(r"\n\s*\n", body) if ERROR_WORDS.search(p)]
            if not paras:
                continue
            body = "\n\n".join(paras)
        agent_blocks.append(
            f"=== RECORD agent:{r['agent']} | type: {r['type']} | date: {r['ts']} | task: {r['description']}\n"
            f"--- task given (start) ---\n{r['prompt'][:600]}\n--- final report ---\n{body}\n")
    batches, cur = [], ""
    for b in agent_blocks:
        if cur and len(cur) + len(b) > BATCH_CHARS:
            batches.append(cur)
            cur = ""
        cur += b + "\n"
    if cur:
        batches.append(cur)
    for i, b in enumerate(batches, 1):
        with open(os.path.join(bdir, f"agents_{i:02d}.md"), "w", encoding="utf-8") as fh:
            fh.write(b)
    with open(os.path.join(bdir, "person.md"), "w", encoding="utf-8") as fh:
        for p in person:
            fh.write(f"=== RECORD msg:{p['uuid']} | date: {p['ts']}\n--- AI said just before (end) ---\n"
                     f"{p['prev_ai']}\n--- PERSON ---\n{p['text']}\n\n")
    print(f"batches: {len(batches)} agent batches, 1 person batch")


if __name__ == "__main__":
    main()
