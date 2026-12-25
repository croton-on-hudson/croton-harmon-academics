#!/usr/bin/env python3
"""Keep the GitHub project board in step with the facts and claims in this repository.

The repository is the source of truth. Each row of facts/facts.csv and each claim in
claims/claims_v3.csv (with its verdict in trend-adjusted/claims_verdicts.csv and its tags in
facts/claim_tags.csv) becomes one issue in this repository, on the project board, with
fields and labels worked out from the CSVs. Edits made on the board or to those issues'
titles, bodies or managed labels are overwritten by the next sync. Comments are kept.

Usage (needs the GitHub CLI, `gh`, logged in with the `project` and `repo` scopes):

    python3 scripts/sync_board.py validate          # check the CSVs only; no network
    python3 scripts/sync_board.py setup             # create missing board fields (first run)
    python3 scripts/sync_board.py sync --dry-run    # show what would change
    python3 scripts/sync_board.py sync [--only ID,ID]
    python3 scripts/sync_board.py stamp ID [ID ...] --status Verified [--note TEXT]

`stamp` records a check in the CSV: status, today's date and a fingerprint of the checked
content. If the statement, value or source later changes, the board shows "Needs recheck".

Standard library only, so the GitHub Action can run it without the analysis packages.
"""
import argparse, csv, datetime, hashlib, json, re, subprocess, sys, time
from pathlib import Path

OWNER, REPO, PROJECT_NUMBER = 'croton-on-hudson', 'croton-harmon-academics', 3
ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / 'facts/facts.csv'
CLAIM_TAGS = ROOT / 'facts/claim_tags.csv'
CLAIMS = ROOT / 'claims/claims_v3.csv'
VERDICTS = ROOT / 'trend-adjusted/claims_verdicts.csv'
BLOB = f'https://github.com/{OWNER}/{REPO}/blob/main/'
FOOTER = ('\n\n---\n*Generated from [`{src}`]({blob}{src}) by `scripts/sync_board.py`. '
          'Edits to this text or to the board are overwritten at the next sync, so change the CSV instead. '
          'Comments are welcome: to dispute this item, comment here.*')

# ---------------------------------------------------------------------------
# Board schema. Option order is the order shown on the board.
# ---------------------------------------------------------------------------
STATUS = ['To check', 'Needs recheck', 'Verified', 'Needs correction', 'Cannot verify', 'Disputed']
SELECT = {
    'Kind': ['Fact', 'District claim'],
    'Verdict': ['Accurate', 'Accurate but missing context', 'Partly true', 'Overstated', 'Understated',
                'Misleading', 'Not supported', 'False', 'Cannot verify', 'No checkable claim'],
    'Measure': ['Grades 3-8 proficiency', 'Level 4 (top scores)', 'Regents pass rate', 'Regents mastery', 'AP',
                'Graduation', 'Advanced Designation', 'NAEP', 'Enrollment and test-takers', 'Income and wealth',
                'Staffing', 'Attendance', 'Awards and rankings', 'College admissions', 'Other'],
    'Subject': ['ELA', 'Math', 'Science', 'Social studies', 'Multiple', 'None'],
    'Exam': ['Grades 3-8 state test', 'Algebra I', 'Geometry', 'Algebra II', 'English', 'Global History',
             'US History', 'Biology/Living Environment', 'Earth Science', 'Chemistry', 'Physics',
             'Several Regents', 'AP', 'NAEP', 'None'],
    'School': ['CET', 'PVC', 'CHHS', 'District-wide', 'Outside the district'],
    'Grades': ['3', '4', '5', '6', '7', '8', '3-4', '5-8', '6-8', '3-8', 'High school', 'Multiple', 'n/a'],
    'Student group': ['All students', 'Economically disadvantaged', 'Not economically disadvantaged',
                      'Students with disabilities', 'Other'],
    'Compared with': ['None', 'NY State', 'Low-need districts', 'PNW BOCES districts', 'Nation', 'Worldwide (AP)',
                      "Croton's own past", 'Several'],
    'Statement type': ['One-year level', 'Trend', 'Gap', 'Change in gap (trend-adjusted)', 'Rank', 'Count',
                       'Cohort', 'Context'],
    'Direction': ['Croton gained', 'Croton lost', 'No real change', 'n/a'],
    'Speaker': ['Stephen Walker', 'Laura Dubak', 'Kerri Bianchi', 'Craig Campanaro', 'District (slides or report)',
                'Teacher', 'Unidentified'],
    'Venue': ['Board meeting', 'Work session', 'Slide deck', 'Data report'],
}
TEXT = ['ID', 'Value', 'Source', 'Computed in']
NUMBER = ['First year', 'Last year']
DATE = ['Said on', 'Last checked']
COLORS = {  # colors for options that carry meaning; everything else is gray
    'Status': dict(zip(STATUS, ['GRAY', 'YELLOW', 'GREEN', 'RED', 'PURPLE', 'ORANGE'])),
    'Verdict': dict(zip(SELECT['Verdict'], ['GREEN', 'GREEN', 'YELLOW', 'ORANGE', 'BLUE', 'RED', 'RED', 'RED',
                                            'PURPLE', 'GRAY'])),
    'Direction': {'Croton gained': 'GREEN', 'Croton lost': 'RED', 'No real change': 'BLUE'},
    'Kind': {'Fact': 'BLUE', 'District claim': 'PINK'},
}
APPEARS_IN = {'report': 'reports/academic-performance-report.md', 'catalog': 'claims/positive-claims/catalog.md',
              'initiatives': 'initiatives/initiatives-report.md', 'wealth': 'wealth/wealth-effect-report.md',
              'staffing': 'staffing/staffing-report.md', 'spending': 'spending/spending-report.md', 'ap': 'ap/ap-report.md', 'disadvantaged': 'disadvantaged/economically-disadvantaged-report.md', 'algebra': 'algebra/algebra-report.md', 'high-school': 'high-school/high-school-report.md', 'grades-3-8': 'grades-3-8/grades-3-8-report.md', 'national': 'national/README.md', 'preface': 'reports/preface.md', 'reappointment': 'reappointment/README.md',
              'sex': 'sex/girls-and-boys-report.md', 'courses': 'courses/README.md', 'vision-map': 'vision-map/vision-map-report.md', 'meetings': 'meetings/meeting-language-report.md', 'arts': 'arts/arts-report.md'}
TOPICS = ['covid', 'statewide-rise', 'test-changes', 'algebra-for-all', 'ap-scoring-change', 'wealth', 'staffing',
          'awards', 'college', 'cohort', 'students-with-disabilities', 'economically-disadvantaged', 'initiatives',
          'reappointment', 'sex']
LABEL_COLORS = {'kind': '1d76db', 'school': '0e8a16', 'test': '5319e7', 'regents': 'b392f0', 'subject': 'fbca04',
                'grade': 'c2e0c6', 'compare': 'f9d0c4', 'measure': 'bfdadc', 'topic': 'd4c5f9', 'verdict': 'e99695',
                'in': 'ededed'}
ID_RE = {'fact': re.compile(r'^F-(CET|PVC|CHHS|DIST|NY|COMM)-[A-Z0-9]+-\d{2,}$'),
         'claim': re.compile(r'^C-(CET|PVC|CHHS|DIST|NY|COMM)-[A-Z0-9]+-\d{2,}$')}
HASHED = {'fact': ['statement', 'value', 'source', 'first_year', 'last_year', 'compared_with', 'grades', 'school'],
          'claim': ['quote', 'stated_value', 'verdict', 'verdict_category', 'official_value', 'trend_adjusted']}
MANAGED_LABEL = re.compile(r'^(fact|claim|(school|test|regents|subject|grade|compare|measure|topic|verdict|in):.+)$')


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower().replace('/', ' ')).strip('-')


def split(s):
    return [x.strip() for x in (s or '').split(';') if x.strip()]


# ---------------------------------------------------------------------------
# Reading the CSVs into the desired state
# ---------------------------------------------------------------------------
def read_csv(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def fingerprint(d, kind):
    return hashlib.sha256('\x1f'.join(str(d.get(k, '')) for k in HASHED[kind]).encode()).hexdigest()[:12]


def board_status(d, kind):
    s = d.get('status') or 'To check'
    if s != 'To check' and d.get('check_hash') and d['check_hash'] != fingerprint(d, kind):
        return 'Needs recheck'
    return s


def labels_for(d, kind):
    out = {kind}
    sch = d.get('school', '')
    if sch and sch != 'Outside the district':
        out.add('school:' + ('district' if sch == 'District-wide' else sch))
    exam = d.get('exam', '')
    if exam == 'Grades 3-8 state test': out.add('test:grades-3-8')
    elif exam in ('AP', 'NAEP'): out.add('test:' + exam)
    elif exam and exam != 'None':
        out.add('test:regents')
        if exam != 'Several Regents': out.add('regents:' + slug(exam))
    if d.get('subject') not in ('', 'None', 'Multiple', None): out.add('subject:' + slug(d['subject']))
    for g in split(d.get('grades')):
        if g not in ('n/a', 'Multiple'): out.add('grade:' + ('HS' if g == 'High school' else g))
    cmp = {'NY State': 'state', 'Low-need districts': 'low-need', 'PNW BOCES districts': 'BOCES', 'Nation': 'nation',
           'Worldwide (AP)': 'world', "Croton's own past": 'own-past'}.get(d.get('compared_with'))
    if cmp: out.add('compare:' + cmp)
    if d.get('statement_type') == 'Change in gap (trend-adjusted)': out.add('measure:trend-adjusted')
    if d.get('statement_type') == 'Rank': out.add('measure:rank')
    m = {'Grades 3-8 proficiency': 'proficiency', 'Level 4 (top scores)': 'top-scores', 'Regents pass rate': 'pass-rate',
         'Regents mastery': 'mastery'}.get(d.get('measure'))
    if m: out.add('measure:' + m)
    for t in split(d.get('topics')): out.add('topic:' + t)
    if kind == 'claim' and d.get('verdict_category'): out.add('verdict:' + slug(d['verdict_category']))
    for a in split(d.get('appears_in')): out.add('in:' + a)
    return out


def field_values(d, kind):
    g = split(d.get('grades'))
    v = {
        'ID': d['id'], 'Kind': 'Fact' if kind == 'fact' else 'District claim', 'Status': board_status(d, kind),
        'Measure': d.get('measure'), 'Subject': d.get('subject'), 'Exam': d.get('exam'), 'School': d.get('school'),
        'Grades': g[0] if len(g) == 1 else ('Multiple' if g else ''), 'Student group': d.get('student_group'),
        'Compared with': d.get('compared_with'), 'Last checked': d.get('last_checked'),
    }
    if kind == 'fact':
        v.update({'Statement type': d['statement_type'], 'Direction': d['direction'], 'Value': d['value'],
                  'First year': d['first_year'], 'Last year': d['last_year'], 'Source': d['source'],
                  'Computed in': d['computed_in']})
    else:
        v.update({'Verdict': d['verdict_category'], 'Speaker': d['speaker'], 'Venue': d['venue'],
                  'Value': d['stated_value'], 'Said on': d['said_on'], 'Source': d['video_link'] or d['slide_source']})
    return {k: (x if x is not None else '') for k, x in v.items()}


def load():
    """Return {ID: item} for every fact and claim, plus a list of validation errors."""
    errors, items = [], {}
    facts = read_csv(FACTS)
    tags = {int(r['claim_no']): r for r in read_csv(CLAIM_TAGS)}
    verdicts = {}
    for r in read_csv(VERDICTS):
        for n in r['claim_no'].split('/'):
            verdicts[int(n)] = r
    claim_no_to_id = {n: t['id'] for n, t in tags.items()}
    facts_for_claim = {}
    for f in facts:
        for n in split(f['related_claims']):
            facts_for_claim.setdefault(int(n), []).append(f['id'])

    for f in facts:
        f = dict(f)
        items[f['id']] = dict(kind='fact', row=f, src='facts/facts.csv',
                              related=[claim_no_to_id.get(int(n), f'claim {n}') for n in split(f['related_claims'])])
    for c in read_csv(CLAIMS):
        n = int(c['#'])
        t = tags.get(n)
        if t is None:
            errors.append(f'claim {n} has no row in facts/claim_tags.csv')
            continue
        v = verdicts.get(n, {})
        role = c['role']
        d = dict(t, quote=c['exact_quote'], stated_value=c['stated_value'], metric=c['metric'],
                 meeting=c['meeting'], role='a teacher' if t['speaker'] == 'Teacher' else role,
                 said_on=c['meeting_date'] if re.fullmatch(r'\d{4}-\d{2}-\d{2}', c['meeting_date']) else '',
                 meeting_date=c['meeting_date'], video_link=c['video_link'], transcript_link=c['transcript_link'],
                 slide_value=c['slide_value'], slide_source=c['slide_source'],
                 verdict=v.get('verdict', ''), official_value=v.get('official_value', ''),
                 trend_adjusted=v.get('trend_adjusted', ''), logged_misleading=v.get('log_as_misleading', ''),
                 statement=c['metric'], student_group=t.get('student_group', 'All students'))
        if t['speaker'] == 'Teacher':
            d['speaker_shown'] = 'A teacher'
        else:
            d['speaker_shown'] = c['speaker']
        items[t['id']] = dict(kind='claim', row=d, src='claims/claims_v3.csv', related=facts_for_claim.get(n, []),
                              claim_no=n)
    for n in tags:
        if n not in {int(c['#']) for c in read_csv(CLAIMS)}:
            errors.append(f'facts/claim_tags.csv has claim {n}, which is not in claims/claims_v3.csv')

    seen = set()
    for f in facts:
        if f['id'] in seen: errors.append(f"duplicate ID {f['id']}")
        seen.add(f['id'])
    for t in tags.values():
        if t['id'] in seen: errors.append(f"duplicate ID {t['id']}")
        seen.add(t['id'])
    for iid, it in items.items():
        if not ID_RE[it['kind']].match(iid):
            errors.append(f'{iid}: ID does not follow the pattern {ID_RE[it["kind"]].pattern}')
        fv = field_values(it['row'], it['kind'])
        for name, val in fv.items():
            if name in SELECT and val and val not in SELECT[name]:
                errors.append(f'{iid}: "{val}" is not an option of {name}')
            if name in NUMBER and val and not re.fullmatch(r'\d{4}', str(val)):
                errors.append(f'{iid}: {name} must be a year, got "{val}"')
            if name in DATE and val and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', val):
                errors.append(f'{iid}: {name} must be YYYY-MM-DD, got "{val}"')
        if fv['Status'] not in STATUS:
            errors.append(f'{iid}: status "{fv["Status"]}" is not one of {STATUS}')
        for a in split(it['row'].get('appears_in')):
            if a not in APPEARS_IN: errors.append(f'{iid}: appears_in "{a}" is not one of {list(APPEARS_IN)}')
        for t in split(it['row'].get('topics')):
            if t not in TOPICS: errors.append(f'{iid}: topic "{t}" is not one of {TOPICS}')
        for r in it['related']:
            if r.startswith('claim '): errors.append(f'{iid}: related {r} has no claim ID')
    return items, errors


# ---------------------------------------------------------------------------
# Issue text
# ---------------------------------------------------------------------------
def ref(iid, numbers):
    return f'#{numbers[iid]}' if iid in numbers else iid


def link(path):
    return f'[`{path}`]({BLOB}{path})' if path else ''


def title_for(iid, it):
    r = it['row']
    text = r['statement'] if it['kind'] == 'fact' else f"{r['metric']}: {r['stated_value']}".rstrip(': ')
    t = f'{iid}: {text}'
    return t if len(t) <= 240 else t[:237] + '...'


def body_for(iid, it, numbers):
    r, kind = it['row'], it['kind']
    rel = ', '.join(ref(x, numbers) for x in it['related']) or 'none recorded'
    where = ', '.join(f'[{a}]({BLOB}{APPEARS_IN[a]})' for a in split(r.get('appears_in'))) or 'not recorded'
    status = board_status(r, kind)
    checked = f"{status}" + (f" on {r['last_checked']}" if r.get('last_checked') else '') + \
              (f": {r['check_note']}" if r.get('check_note') else '')
    if kind == 'fact':
        years = '-'.join(x for x in (r['first_year'], r['last_year']) if x) if r['first_year'] != r['last_year'] \
            else r['first_year']
        rows = [('Value', r['value']), ('Years', years), ('Compared with', r['compared_with']),
                ('Source', r['source']), ('Computed in', link(r['computed_in'])), ('Claims it tests', rel),
                ('Appears in', where), ('Check', checked)]
        head = f"**{r['statement']}**"
        extra = f"\n\n{r['notes']}" if r.get('notes') else ''
    else:
        sources = ' · '.join(x for x in (
            f"[video]({r['video_link']})" if r['video_link'] else '',
            f"[transcript]({r['transcript_link']})" if r['transcript_link'] else '',
            r['slide_source']) if x)
        rows = [('Said by', f"{r['speaker_shown']} ({r['role']})" if r['role'] and r['speaker'] != 'Teacher'
                 else r['speaker_shown']),
                ('When', f"{r['meeting_date']}, {r['meeting']}"), ('Stated value', r['stated_value']),
                ('Sources', sources), ('Slide', r['slide_value']), ('Official value', r['official_value']),
                ('Trend-adjusted', r['trend_adjusted']), ('Verdict', f"**{r['verdict_category']}**. {r['verdict']}"),
                ('Logged as misleading', r['logged_misleading']), ('Facts that test it', rel),
                ('Appears in', where), ('Check', checked)]
        quote = r['quote'].strip().strip('"')
        head = f"Claim {it['claim_no']} in [`claims/claims_v3.csv`]({BLOB}claims/claims_v3.csv)." + \
               (f"\n\n> {quote}" if quote else '')
        extra = ''
    table = '\n'.join(f'| {k} | {str(v).replace("|", "/").replace(chr(10), " ")} |' for k, v in rows if v)
    return f"{head}\n\n| | |\n|---|---|\n{table}{extra}" + FOOTER.format(src=it['src'], blob=BLOB)


# ---------------------------------------------------------------------------
# GitHub calls
# ---------------------------------------------------------------------------
def gh(args, payload=None):
    p = subprocess.run(['gh'] + args, input=json.dumps(payload) if payload is not None else None,
                       capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(f"gh {' '.join(args[:3])} failed: {p.stderr.strip()}")
    return json.loads(p.stdout) if p.stdout.strip() else None


def graphql(query, **variables):
    out = gh(['api', 'graphql', '--input', '-'], {'query': query, 'variables': variables})
    if out.get('errors'):
        raise SystemExit('GraphQL error: ' + json.dumps(out['errors'])[:800])
    return out['data']


def rest(method, path, payload=None):
    return gh(['api', '-X', method, path, '--input', '-'] if payload is not None else ['api', '-X', method, path],
              payload)


FIELD_FRAGMENT = 'fields(first:60){nodes{... on ProjectV2FieldCommon{id name dataType} ' \
                 '... on ProjectV2SingleSelectField{options{id name}}}}'


def get_project():
    d = graphql('query($o:String!,$n:Int!){organization(login:$o){projectV2(number:$n){id ' + FIELD_FRAGMENT + '}}}',
                o=OWNER, n=PROJECT_NUMBER)['organization']['projectV2']
    fields = {f['name']: f for f in d['fields']['nodes'] if f}
    return d['id'], fields


def get_items(project_id):
    items, cursor = {}, None
    q = '''query($p:ID!,$c:String){node(id:$p){... on ProjectV2{items(first:100,after:$c){
      pageInfo{hasNextPage endCursor}
      nodes{id content{... on Issue{number repository{nameWithOwner}}}
        fieldValues(first:50){nodes{
          ... on ProjectV2ItemFieldTextValue{text field{... on ProjectV2FieldCommon{name}}}
          ... on ProjectV2ItemFieldNumberValue{number field{... on ProjectV2FieldCommon{name}}}
          ... on ProjectV2ItemFieldDateValue{date field{... on ProjectV2FieldCommon{name}}}
          ... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2FieldCommon{name}}}}}}}}}}'''
    while True:
        page = graphql(q, p=project_id, c=cursor)['node']['items']
        for n in page['nodes']:
            c = n.get('content') or {}
            if c.get('repository', {}).get('nameWithOwner') != f'{OWNER}/{REPO}':
                continue
            vals = {}
            for fv in n['fieldValues']['nodes']:
                if not fv or 'field' not in fv: continue
                name = fv['field']['name']
                vals[name] = fv.get('text') or fv.get('name') or fv.get('date') or fv.get('number')
            items[c['number']] = dict(item_id=n['id'], values=vals)
        if not page['pageInfo']['hasNextPage']:
            return items
        cursor = page['pageInfo']['endCursor']


def get_issues():
    """Every issue labelled fact or claim, keyed by the ID at the start of its title."""
    out = {}
    for label in ('fact', 'claim'):
        page = 1
        while True:
            batch = rest('GET', f'repos/{OWNER}/{REPO}/issues?state=all&labels={label}&per_page=100&page={page}')
            for i in batch:
                m = re.match(r'^([FC]-[A-Z0-9]+-[A-Z0-9]+-\d+):', i['title'])
                if m and 'pull_request' not in i:
                    out[m.group(1)] = i
            if len(batch) < 100: break
            page += 1
    return out


def ensure_labels(wanted, dry):
    have = set()
    page = 1
    while True:
        batch = rest('GET', f'repos/{OWNER}/{REPO}/labels?per_page=100&page={page}')
        have |= {l['name'] for l in batch}
        if len(batch) < 100: break
        page += 1
    for name in sorted(wanted - have):
        prefix = name.split(':')[0] if ':' in name else 'kind'
        print(f'  + label {name}')
        if not dry:
            rest('POST', f'repos/{OWNER}/{REPO}/labels', {'name': name, 'color': LABEL_COLORS.get(prefix, 'ededed')})


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------
def cmd_setup(args):
    project_id, fields = get_project()
    want = [(n, 'SINGLE_SELECT', SELECT[n]) for n in SELECT] + [(n, 'TEXT', None) for n in TEXT] + \
           [(n, 'NUMBER', None) for n in NUMBER] + [(n, 'DATE', None) for n in DATE]
    for name, dtype, options in want:
        if name in fields:
            missing = [o for o in options or [] if o not in {x['name'] for x in fields[name].get('options', [])}]
            if missing:
                print(f'! {name} lacks options {missing}. Add them on the board (Settings > {name}); '
                      'replacing options through the API would clear existing values.')
            continue
        print(f'+ field {name} ({dtype})')
        if args.dry_run: continue
        inp = {'projectId': project_id, 'dataType': dtype, 'name': name}
        if options:
            inp['singleSelectOptions'] = [{'name': o, 'color': COLORS.get(name, {}).get(o, 'GRAY'), 'description': ''}
                                          for o in options]
        graphql('mutation($i:CreateProjectV2FieldInput!){createProjectV2Field(input:$i){projectV2Field{'
                '... on ProjectV2FieldCommon{id}}}}', i=inp)
    st = {o['name'] for o in fields['Status'].get('options', [])}
    if st != set(STATUS):
        print(f'! Status options are {sorted(st)}; expected {STATUS}. Fix them on the board.')
    print('Setup done.')


def gql_value(field, val):
    if field['dataType'] == 'SINGLE_SELECT':
        opt = {o['name']: o['id'] for o in field['options']}.get(val)
        if opt is None: raise SystemExit(f'Option "{val}" missing from board field {field["name"]}; run setup.')
        return '{singleSelectOptionId:%s}' % json.dumps(opt)
    if field['dataType'] == 'NUMBER': return '{number:%s}' % float(val)
    if field['dataType'] == 'DATE': return '{date:%s}' % json.dumps(val)
    return '{text:%s}' % json.dumps(str(val))


def same(field, current, val):
    if current is None or current == '': return val in ('', None)
    if field['dataType'] == 'NUMBER':
        try: return float(current) == float(val)
        except (TypeError, ValueError): return False
    return str(current) == str(val)


def cmd_sync(args):
    items, errors = load()
    if errors:
        print('Fix these in the CSVs first:\n  ' + '\n  '.join(errors))
        sys.exit(1)
    only = set(split((args.only or '').replace(',', ';')))
    if only:
        unknown = only - set(items)
        if unknown: raise SystemExit(f'unknown IDs: {sorted(unknown)}')
    dry = args.dry_run
    project_id, fields = get_project()
    missing = [n for n in list(SELECT) + TEXT + NUMBER + DATE + ['Status'] if n not in fields]
    if missing: raise SystemExit(f'Board is missing fields {missing}; run setup first.')
    issues = get_issues()
    board = get_items(project_id)
    todo = [i for i in items if not only or i in only]
    print(f'{len(items)} items in the CSVs; {len(issues)} issues exist; syncing {len(todo)}'
          + (' (dry run)' if dry else ''))

    ensure_labels(set().union(*(labels_for(items[i]['row'], items[i]['kind']) for i in todo)) if todo else set(), dry)

    # Pass 1: create missing issues so that cross-references have numbers.
    for iid in todo:
        if iid in issues: continue
        print(f'+ issue {iid}')
        if dry: continue
        issues[iid] = rest('POST', f'repos/{OWNER}/{REPO}/issues',
                           {'title': title_for(iid, items[iid]), 'body': '(being generated)',
                            'labels': sorted(labels_for(items[iid]['row'], items[iid]['kind']))})
        time.sleep(1)  # stay well under GitHub's limit on content creation
    numbers = {iid: i['number'] for iid, i in issues.items()}

    # Pass 2: text, labels, state, board membership and fields.
    changed = 0
    for iid in todo:
        it = items[iid]
        issue = issues.get(iid)
        want_title, want_body = title_for(iid, it), body_for(iid, it, numbers)
        want_labels = labels_for(it['row'], it['kind'])
        if issue is None:  # dry run of a new item
            changed += 1
            continue
        cur_labels = {l['name'] for l in issue['labels']}
        patch = {}
        if issue['title'] != want_title: patch['title'] = want_title
        if (issue.get('body') or '').strip() != want_body.strip(): patch['body'] = want_body
        if {l for l in cur_labels if MANAGED_LABEL.match(l)} != want_labels:
            patch['labels'] = sorted({l for l in cur_labels if not MANAGED_LABEL.match(l)} | want_labels)
        if issue['state'] == 'closed': patch['state'] = 'open'
        if patch:
            print(f'~ issue {iid} (#{issue["number"]}): {", ".join(patch)}')
            if not dry: rest('PATCH', f'repos/{OWNER}/{REPO}/issues/{issue["number"]}', patch)
            changed += 1

        entry = board.get(issue['number'])
        if entry is None:
            print(f'  + add #{issue["number"]} to board')
            if dry: continue
            node = issue.get('node_id')
            item_id = graphql('mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c})'
                              '{item{id}}}', p=project_id, c=node)['addProjectV2ItemById']['item']['id']
            entry = dict(item_id=item_id, values={})
        ops = []
        for name, val in field_values(it['row'], it['kind']).items():
            f = fields[name]
            if same(f, entry['values'].get(name), val): continue
            a = f'm{len(ops)}'
            if val in ('', None):
                ops.append(f'{a}:clearProjectV2ItemFieldValue(input:{{projectId:{json.dumps(project_id)},'
                           f'itemId:{json.dumps(entry["item_id"])},fieldId:{json.dumps(f["id"])}}}){{clientMutationId}}')
            else:
                ops.append(f'{a}:updateProjectV2ItemFieldValue(input:{{projectId:{json.dumps(project_id)},'
                           f'itemId:{json.dumps(entry["item_id"])},fieldId:{json.dumps(f["id"])},'
                           f'value:{gql_value(f, val)}}}){{clientMutationId}}')
        if ops:
            print(f'  ~ {iid}: {len(ops)} field(s)')
            if not dry: graphql('mutation{' + ' '.join(ops) + '}')
            changed += 1

    # Rows that were removed from the CSVs: close their issues, keep the history.
    if not only:
        for iid, issue in issues.items():
            if iid in items or issue['state'] == 'closed': continue
            print(f'- close {iid} (#{issue["number"]}): no longer in the CSVs')
            if not dry:
                rest('POST', f'repos/{OWNER}/{REPO}/issues/{issue["number"]}/comments',
                     {'body': 'Closed by the sync: this row was removed from the CSVs.'})
                rest('PATCH', f'repos/{OWNER}/{REPO}/issues/{issue["number"]}',
                     {'state': 'closed', 'state_reason': 'not_planned'})
            changed += 1
    print(f'{"Would change" if dry else "Changed"} {changed} item(s).')


def cmd_validate(args):
    items, errors = load()
    if errors:
        print('\n'.join(errors)); sys.exit(1)
    n = sum(1 for i in items.values() if i['kind'] == 'fact')
    print(f'OK: {n} facts and {len(items) - n} claims.')


def cmd_stamp(args):
    if args.status not in STATUS or args.status in ('To check', 'Needs recheck'):
        raise SystemExit(f'--status must be one of {STATUS[2:]}')
    items, errors = load()
    today = datetime.date.today().isoformat()
    for path in (FACTS, CLAIM_TAGS):
        rows = read_csv(path)
        hit = False
        for r in rows:
            if r['id'] in args.ids:
                it = items[r['id']]
                r.update(status=args.status, last_checked=today, check_hash=fingerprint(it['row'], it['kind']),
                         check_note=args.note if args.note is not None else r.get('check_note', ''))
                hit = True
                print(f"{r['id']}: {args.status} on {today}")
        if hit: write_csv(path, rows)
    unknown = set(args.ids) - set(items)
    if unknown: raise SystemExit(f'unknown IDs: {sorted(unknown)}')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('setup'); s.add_argument('--dry-run', action='store_true'); s.set_defaults(f=cmd_setup)
    s = sub.add_parser('sync'); s.add_argument('--dry-run', action='store_true'); s.add_argument('--only')
    s.set_defaults(f=cmd_sync)
    s = sub.add_parser('validate'); s.set_defaults(f=cmd_validate)
    s = sub.add_parser('stamp'); s.add_argument('ids', nargs='+'); s.add_argument('--status', required=True)
    s.add_argument('--note'); s.set_defaults(f=cmd_stamp)
    a = p.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
