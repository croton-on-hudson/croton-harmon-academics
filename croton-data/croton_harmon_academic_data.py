# %% [markdown]
# # Croton-Harmon UFSD academic results, 2016 to 2026
#
# This notebook rebuilds, from public raw files only, every table in `croton_harmon_academic_data.xlsx`.
#
# **What it does**
# 1. Downloads the official NYSED databases (data.nysed.gov) and NAEP results (nationsreportcard.gov) listed in `SOURCES`.
# 2. Records each file's URL, size, SHA-256 and download time in `download_manifest.csv`.
# 3. Extracts the rows for Croton-Harmon (district, CET, PVC, CHHS) and the comparison groups
#    (New York State, Low Need/Resource districts, Westchester County) from each Access database.
# 4. Builds tidy tables, adds statewide year-over-year changes and gaps, flags comparability breaks,
#    and writes CSVs plus one Excel workbook.
#
# **Requirements**: Python 3.10+, pandas, openpyxl, and `mdbtools` (`apt install mdbtools` / `brew install mdbtools`)
# to read the Access databases. About 4 GB of downloads and 15 GB of disk once unzipped.
#
# **Every number keeps its source**: each row has `source_file` (the zip key in `SOURCES`) and `source_table`
# (the Access table it came from). Look up the URL in the `sources` sheet.
#
# Year convention: `year` is the spring of the school year (2026 = 2025-26). Graduation cohorts are labelled
# by the year they entered grade 9, and by the reporting year.

# %%
import os, io, re, json, glob, hashlib, zipfile, subprocess, datetime, urllib.request
from pathlib import Path
import pandas as pd
import numpy as np

CACHE = Path(os.environ.get("NYSED_CACHE", "./nysed_cache"))      # raw downloads and unzipped databases
OUT = Path(os.environ.get("CROTON_OUT", "./output"))              # tables written here
EXTRACT = CACHE / "extracted_rows"                                 # filtered CSVs, one per (database, table)
for p in (CACHE, OUT, EXTRACT):
    p.mkdir(parents=True, exist_ok=True)

# Entity codes (NYSED BEDS codes)
CROTON = {
    "660202030000": "Croton-Harmon UFSD (district)",
    "660202030001": "Carrie E. Tompkins (CET, grades K-4)",
    "660202030002": "Pierre Van Cortlandt (PVC, grades 5-8)",
    "660202030003": "Croton-Harmon High School (CHHS, grades 9-12)",
}
COMPARATORS = {
    "111111111111": "New York State (all public schools)",   # code used in the report card (SRC) databases
    "000000000000": "New York State (all public schools)",   # code used in researcher, graduation and AP/IB files
    "000000000006": "Low Need/Resource districts (NYS peer group)",
    "000066000000": "Westchester County",
}
ROLE = {"660202030000": "district", "660202030001": "CET", "660202030002": "PVC", "660202030003": "CHHS",
        "111111111111": "NYS", "000000000000": "NYS", "000000000006": "LowNeed", "000066000000": "Westchester"}
KEEP_CODES = set(CROTON) | set(COMPARATORS)

# %% [markdown]
# ## 1. Sources
# Each key names one zip on data.nysed.gov. `years` lists the school years we take from that file.

# %%
D = "https://data.nysed.gov/files/"
SOURCES = {
    # Grades 3-8 ELA and math researcher files (used for 2016 and 2017)
    "ASSESS2016": (D + "assessment/15-16/3-8-2015-16.zip", "Grades 3-8 ELA & Math researcher file 2015-16"),
    "ASSESS2017": (D + "assessment/16-17/3-8-2016-17.zip", "Grades 3-8 ELA & Math researcher file 2016-17"),
    # School Report Card (SRC/ESSA) databases. Each holds the report year and usually the prior year.
    "SRC2018": (D + "essa/17-18/SRC2018.zip", "NYS School Report Card database 2017-18"),
    "SRC2019": (D + "essa/18-19/SRC2019.zip", "NYS School Report Card database 2018-19"),
    "SRC2021": (D + "essa/20-21/SRC2021.zip", "NYS School Report Card database 2020-21"),
    "SRC2022": (D + "essa/21-22/SRC2022.zip", "NYS School Report Card database 2021-22"),
    "SRC2023": (D + "essa/22-23/SRC2023.zip", "NYS School Report Card database 2022-23"),
    "SRC2024": (D + "essa/23-24/SRC2024.zip", "NYS School Report Card database 2023-24"),
    "SRC2025": (D + "essa/24-25/SRC2025.zip", "NYS School Report Card database 2024-25"),
    "SRC2026": (D + "essa/25-26/SRC2026.zip", "NYS School Report Card database 2025-26 (assessment release, Group 1)"),
    # Graduation rate databases
    **{f"GRAD20{y[3:]}": (D + f"gradrate/{y}/" + ("gradrate.zip" if int(y[3:]) >= 19 else f"gradrate_20{y[3:]}.zip"),
                          f"NYS graduation rate database {y}") for y in
       ["15-16", "16-17", "17-18", "18-19", "19-20", "20-21", "21-22", "22-23", "23-24", "24-25"]},
    # AP / IB course and assessment databases
    "APIB2019": (D + "apib/1819/APIB19.zip", "AP/IB database 2018-19"),
    "APIB2020": (D + "apib/1920/APIB20.zip", "AP/IB database 2019-20"),
    "APIB2021": (D + "apib/2021/APIB21.zip", "AP/IB database 2020-21"),
    "APIB2022": (D + "apib/2122/APIB22.zip", "AP/IB database 2021-22"),
    "APIB2023": (D + "apib/2223/APIB23.zip", "AP/IB database 2022-23"),
    "APIB2024": (D + "apib/2324/APIB24.zip", "AP/IB database 2023-24"),
    "APIB2025": (D + "apib/2425/APIB25.zip", "AP/IB database 2024-25"),
}
NAEP_API = "https://www.nationsreportcard.gov/DataService/GetAdhocData.aspx"

# %% [markdown]
# ## 2. Download and record checksums

# %%
def sha256(path, buf=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(buf):
            h.update(chunk)
    return h.hexdigest()

def download(key):
    url = SOURCES[key][0]
    dest = CACHE / f"{key}.zip"
    if not dest.exists() or not zipfile.is_zipfile(dest):
        print("downloading", url)
        tmp = dest.with_suffix(".part")
        urllib.request.urlretrieve(url, tmp)
        tmp.rename(dest)
    return dest

manifest_path = OUT / "download_manifest.csv"
# Compare with the last manifest written to OUT, or else the committed copy beside this notebook,
# so the revision check also runs on a fresh clone.
committed_manifest = (Path(__file__).parent if "__file__" in globals() else Path.cwd()) / "download_manifest.csv"
earlier = manifest_path if manifest_path.exists() else committed_manifest
old = pd.read_csv(earlier).set_index("key") if earlier.exists() else None
rows = []
for key in SOURCES:
    p = download(key)
    digest = sha256(p)
    when = (old.loc[key, "downloaded_utc"] if old is not None and key in old.index and old.loc[key, "sha256"] == digest
            else datetime.datetime.fromtimestamp(p.stat().st_mtime, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"))
    if old is not None and key in old.index and old.loc[key, "sha256"] != digest:
        print(f"NOTE: {key} differs from the recorded checksum; NYSED may have revised the file.")
    rows.append(dict(key=key, description=SOURCES[key][1], url=SOURCES[key][0], bytes=p.stat().st_size,
                     sha256=digest, downloaded_utc=when))
manifest = pd.DataFrame(rows)
manifest.to_csv(manifest_path, index=False)
manifest[["key", "bytes", "sha256"]].head()

# %% [markdown]
# ## 3. Extract Croton and comparison rows from the Access databases

# %%
def unzip(key):
    d = CACHE / key
    if not d.exists() or not any(d.iterdir()):
        d.mkdir(exist_ok=True)
        with zipfile.ZipFile(CACHE / f"{key}.zip") as z:
            z.extractall(d)
    return d

def databases(key):
    d = unzip(key)
    files = sorted(glob.glob(str(d / "**/*.mdb"), recursive=True))
    # Prefer .mdb; fall back to .accdb where NYSED only ships .accdb
    accdb = sorted(glob.glob(str(d / "**/*.accdb"), recursive=True))
    stems = {Path(f).stem for f in files}
    files += [f for f in accdb if Path(f).stem not in stems]
    return files

def list_tables(db):
    return [t for t in subprocess.run(["mdb-tables", "-1", db], capture_output=True, text=True).stdout.split("\n") if t.strip()]

def code_column(cols):
    for c in cols:
        if c.upper() in ("ENTITY_CD", "BEDSCODE", "AGGREGATION_CODE"):
            return c
    return None

def table(key, pattern):
    """Croton + comparator rows of the first table in database `key` whose name matches `pattern` (regex, case-insensitive).
    Returns an empty frame if no table matches. Adds source_file and source_table columns."""
    for db in databases(key):
        for t in list_tables(db):
            if re.fullmatch(pattern, t, flags=re.I):
                cache = EXTRACT / f"{key}__{re.sub(r'[^A-Za-z0-9]+', '_', t)}.csv"
                if cache.exists():
                    df = pd.read_csv(cache, dtype=str)
                else:
                    raw = subprocess.run(["mdb-export", db, t], capture_output=True, text=True).stdout
                    df = pd.read_csv(io.StringIO(raw), dtype=str, low_memory=False)
                    cc = code_column(df.columns)
                    df[cc] = df[cc].str.zfill(12)
                    df = df[df[cc].isin(KEEP_CODES)]
                    df.to_csv(cache, index=False)
                df.columns = [c.upper() for c in df.columns]
                cc = code_column(df.columns)
                df = df.rename(columns={cc: "ENTITY_CD"})
                df["source_file"], df["source_table"] = key, t
                return df
    return pd.DataFrame()

def num(s):
    return pd.to_numeric(pd.Series(s).astype(str).str.replace("%", "").str.strip().replace({"s": None, "": None, "-": None, "nan": None}),
                         errors="coerce")

def col(df, *names):
    """First column present among `names` (as numbers); NaN if none exist in this year's layout."""
    for n in names:
        if n in df.columns:
            return num(df[n]).values
    return np.full(len(df), np.nan)

def label(df):
    df["entity_role"] = df["ENTITY_CD"].map(ROLE)
    df["entity"] = df["ENTITY_CD"].map({**CROTON, **COMPARATORS})
    return df

# %% [markdown]
# ## 4. Grades 3-8 ELA and math, by grade and school
#
# * 2016-2017: researcher files (no count of students not tested is published there).
# * 2018 onward: report card databases (include students not tested, so opt-out rates can be computed).
# * Grade "3-8" for 2016-2017 is computed here from the grade-level counts (NYSED publishes it from 2018).
# * `% proficient` = Levels 3 and 4 as a share of students **tested**.
# * Grade 8 math: students who took the Algebra I Regents instead are excluded from `MATH8`; `Combined8Math`
#   includes them (also shown).

# %%
def researcher_3_8(key, year):
    df = table(key, r"3-8_ELA_AND_MATH_REPORT_\d+")
    df = df[df.ENTITY_CD.isin(KEEP_CODES)].copy()
    g = df.ITEM_DESC.str.extract(r"Grade (\d) (ELA|Math)")
    out = pd.DataFrame({
        "year": year, "ENTITY_CD": df.ENTITY_CD, "subject": g[1].str.replace("Math", "Math"),
        "grade": g[0], "assessment": df.ITEM_DESC, "subgroup": df.SUBGROUP_NAME,
        "enrolled": np.nan, "not_tested": np.nan, "tested": num(df.TOTAL_TESTED).values,
        "L1_count": num(df.L1_COUNT).values, "L2_count": num(df.L2_COUNT).values,
        "L3_count": num(df.L3_COUNT).values, "L4_count": num(df.L4_COUNT).values,
        "mean_scale_score": num(df.MEAN_SCALE_SCORE).values,
        "source_file": df.source_file, "source_table": df.source_table})
    out["prof_count"] = out.L3_count + out.L4_count
    # grade 3-8 aggregate from counts
    agg = (out.groupby(["year", "ENTITY_CD", "subject", "subgroup", "source_file", "source_table"], as_index=False)
              [["tested", "L1_count", "L2_count", "L3_count", "L4_count", "prof_count"]].sum(min_count=1))
    agg["grade"], agg["assessment"] = "3-8", "computed: sum of grades 3-8"
    return pd.concat([out, agg], ignore_index=True)

def src_em(key, subject, years=None):
    df = table(key, rf"Annual EM {subject}")
    if df.empty:
        return df
    if years:
        df = df[df.YEAR.isin([str(y) for y in years])]
    a = df.ASSESSMENT_NAME.str.strip()
    def grade_of(name):
        m = re.fullmatch(r"(?:ELA|MATH|Science)(\d)(?:_(\d))?", name, flags=re.I)
        if m:
            return f"{m[1]}-{m[2]}" if m[2] else m[1]
        m = re.fullmatch(r"Regents(?:Math|Science)(\d)", name, flags=re.I)
        if m:
            return f"{m[1]} (Regents takers)"
        m = re.fullmatch(r"Combined(\d)?(?:Math|Science)\s*", name, flags=re.I)
        if m:
            return f"{m[1] or '8'} (combined incl. Regents)"
        return name
    grade = a.map(grade_of)
    out = pd.DataFrame({
        "year": num(df.YEAR).astype(int).values, "ENTITY_CD": df.ENTITY_CD.values, "subject": subject.title() if subject != "ELA" else "ELA",
        "grade": grade.values, "assessment": a.values, "subgroup": df.SUBGROUP_NAME.values,
        "enrolled": col(df, "TOTAL_COUNT"),
        "not_tested": col(df, "NOT_TESTED"), "tested": num(df.NUM_TESTED).values,
        "L1_count": num(df.LEVEL1_COUNT).values, "L2_count": num(df.LEVEL2_COUNT).values,
        "L3_count": num(df.LEVEL3_COUNT).values, "L4_count": num(df.LEVEL4_COUNT).values,
        "L5_count": col(df, "LEVEL5_COUNT"),
        "prof_count": col(df, "NUM_PROF"), "pct_prof_published": col(df, "PER_PROF"),
        "mean_scale_score": col(df, "MEAN_SCORE", "MEAN_SCALE_SCORE"),
        "source_file": df.source_file.values, "source_table": df.source_table.values})
    if out["prof_count"].isna().all():   # 2018 database leaves NUM_PROF blank
        out["prof_count"] = out.L3_count + out.L4_count + out.L5_count.fillna(0)
    return out

# which database supplies which year
SRC_FOR_YEAR = {2018: "SRC2018", 2019: "SRC2019", 2021: "SRC2021", 2022: "SRC2022", 2023: "SRC2023",
                2024: "SRC2024", 2025: "SRC2025", 2026: "SRC2026"}

parts = [researcher_3_8("ASSESS2016", 2016), researcher_3_8("ASSESS2017", 2017)]
for y, k in SRC_FOR_YEAR.items():
    for subj in ("ELA", "MATH"):
        parts.append(src_em(k, subj, [y]))
g38 = pd.concat([p for p in parts if not p.empty], ignore_index=True)
g38["note"] = ""
# NYSED suppresses some 3-8 totals (e.g. district math 2023-24, because the small grade 8 Regents group could be
# identified). Rebuild those from the published grade 3-8 counts and say so.
plain = g38[g38.grade.isin(list("345678"))]
sums = plain.groupby(["year", "ENTITY_CD", "subject", "subgroup"])[["tested", "prof_count"]].sum(min_count=1)
miss = (g38.grade == "3-8") & g38.prof_count.isna() & (g38.year >= 2018)
for i in g38[miss].index:
    k = tuple(g38.loc[i, ["year", "ENTITY_CD", "subject", "subgroup"]])
    if k in sums.index and pd.notna(sums.loc[k, "prof_count"]):
        g38.loc[i, ["tested", "prof_count"]] = sums.loc[k, ["tested", "prof_count"]].values
        g38.loc[i, "note"] = "3-8 total suppressed by NYSED; recomputed here from grade 3-8 counts (excludes grade 8 Regents takers)"
g38["subject"] = g38.subject.replace({"Math": "Math"})
g38.loc[g38.subject.str.upper() == "MATH", "subject"] = "Math"
# 2018-19 databases give tested and not-tested counts but no enrollment total
fill = g38.enrolled.isna() & g38.not_tested.notna() & g38.tested.notna()
g38.loc[fill, "enrolled"] = g38.loc[fill, "tested"] + g38.loc[fill, "not_tested"]
# Consistent 3-8 series: NYSED's report-card MATH3_8 total (2018+) also counts grade 7-8 students who took a
# Regents math exam instead, while NYSED's press releases and the 2016-17 files use grade tests only.
# Build "3-8 (grade tests)" from the six grade-level rows for every year so the series is comparable.
plain = g38[g38.grade.isin(list("345678"))]
gt = (plain.groupby(["year", "ENTITY_CD", "subject", "subgroup"], as_index=False)
           [["enrolled", "not_tested", "tested", "L1_count", "L2_count", "L3_count", "L4_count", "prof_count"]].sum(min_count=1))
src = plain.groupby(["year", "ENTITY_CD", "subject", "subgroup"]).agg(source_file=("source_file", "first"),
                                                                     source_table=("source_table", "first")).reset_index()
gt = gt.merge(src, on=["year", "ENTITY_CD", "subject", "subgroup"])
gt["grade"], gt["assessment"] = "3-8 (grade tests)", "computed: sum of grade 3-8 tests"
# Opt-out share: NYSED counts 8th graders who sat only a Regents math exam as "not tested" on the grade 8 math
# test. They were tested, so for math take grade 8's not-tested count from the combined grade 8 row (grade test
# or Regents) instead. Reading has no Regents alternative and is unchanged.
_k = ["year", "ENTITY_CD", "subgroup"]
_c8 = g38[(g38.subject == "Math") & (g38.assessment == "Combined8Math")].groupby(_k).not_tested.first()
_m8 = plain[(plain.subject == "Math") & (plain.grade == "8")].groupby(_k).not_tested.first()
_adj = (_c8 - _m8).dropna()
_mi = gt.subject == "Math"
_idx = pd.MultiIndex.from_frame(gt.loc[_mi, _k])
_d = _adj.reindex(_idx).values
gt.loc[_mi, "not_tested"] = gt.loc[_mi, "not_tested"] + pd.Series(_d, index=gt.index[_mi]).fillna(0)
assert (_adj <= 0).all(), "combined grade 8 not-tested should never exceed the grade-test count"
gt["note"] = "Excludes grade 7-8 students who took a Regents math exam instead (matches NYSED press-release totals); math not-tested counts grade 8 Regents-only takers as tested"
g38.loc[(g38.grade == "3-8") & (g38.subject == "Math") & (g38.year >= 2018), "note"] = (
    g38.loc[(g38.grade == "3-8") & (g38.subject == "Math") & (g38.year >= 2018), "note"].replace("", "NYSED report-card total; includes grade 7-8 Regents math takers"))
g38 = pd.concat([g38, gt], ignore_index=True)
g38["pct_tested"] = 100 * g38.tested / g38.enrolled
g38["pct_not_tested"] = 100 * g38.not_tested / g38.enrolled
g38["pct_proficient"] = 100 * g38.prof_count / g38.tested
for L in (1, 2, 3, 4):
    g38[f"pct_L{L}"] = 100 * g38[f"L{L}_count"] / g38.tested
g38 = label(g38)
g38 = g38.sort_values(["subject", "grade", "entity_role", "subgroup", "year"]).reset_index(drop=True)
print(g38.query("subgroup=='All Students' and grade=='3-8 (grade tests)' and entity_role in ['district','NYS']")
      .pivot_table(index="year", columns=["subject", "entity_role"], values="pct_proficient").round(1))

# %% [markdown]
# ## 5. Grades 4/5 and 8 science

# %%
sci = []
SCI_SRC = dict(SRC_FOR_YEAR)
for y, k in SCI_SRC.items():
    s = src_em(k, "SCIENCE", [y])
    if not s.empty:
        sci.append(s)
sci = pd.concat(sci, ignore_index=True)
sci["subject"] = "Science"
sci["pct_tested"] = 100 * sci.tested / sci.enrolled
sci["pct_proficient"] = 100 * sci.prof_count / sci.tested
sci = label(sci)

# %% [markdown]
# ## 6. Regents exams (annual results, all test takers in the year)

# %%
reg = []
for y, k in SRC_FOR_YEAR.items():
    df = table(k, r"Annual Regents Exams")
    if df.empty:
        continue
    df = df[df.YEAR == str(y)]
    out = pd.DataFrame({"year": y, "ENTITY_CD": df.ENTITY_CD.values, "exam": df.SUBJECT.values,
                        "subgroup": df.SUBGROUP_NAME.values, "tested": num(df.TESTED).values,
                        "pct_L1": num(df.PER_LEVEL1).values, "pct_L2": num(df.PER_LEVEL2).values,
                        "pct_L3": num(df.PER_LEVEL3).values, "pct_L4": num(df.PER_LEVEL4).values,
                        "pct_L5": col(df, "PER_LEVEL5"),
                        "prof_count": num(df.NUM_PROF).values, "pct_proficient_published": num(df.PER_PROF).values,
                        "source_file": df.source_file.values, "source_table": df.source_table.values})
    reg.append(out)
reg = pd.concat(reg, ignore_index=True)
reg["pct_proficient"] = 100 * reg.prof_count / reg.tested         # Level 3+ (scale score 65+)
# "mastery": Level 5 on 5-level exams, Level 4 on 4-level science exams. NYSED fills PER_LEVEL5 with 0 on 4-level
# exams, so an exam counts as 5-level when any school or district had students at Level 5 that year. (Testing each
# row instead would wrongly fall back to Level 4 wherever no one reached Level 5 on a 5-level exam.)
five_level = reg.groupby(["year", "exam"]).pct_L5.transform(lambda s: (s.fillna(0) > 0).any())
reg["pct_mastery"] = np.where(five_level, reg.pct_L5, reg.pct_L4)
reg = label(reg)

# Exam families: NYSED renamed or replaced most exams between 2018 and 2026. Combine old and new versions taken
# in the same year (counts summed) so a family has one value per year; the per-exam detail stays in regents_annual.
FAMILY = [
    ("Algebra I", r"REG_COMALG1|.*Common Core Algebra I|Regents Algebra I"),
    ("Algebra II", r"REG_COMALG2|.*Common Core Algebra II|Regents Algebra II"),
    ("Geometry", r"REG_COMGEOM|.*Geometry"),
    ("ELA", r"REG_COMENG|.*English Language Art.*"),
    ("Global History", r"REG_(NF_)?GLHIST(_T)?|.*Global History.*"),
    ("US History", r"REG_USHG_RV|.*US History.*"),
    ("Biology / Living Environment", r"REG_LENV|.*Living Environment|.*Life Science: Biology"),
    ("Earth Science", r"REG_ESCI_PS|.*Earth (Sci|and Space).*"),
    ("Chemistry", r"REG_CHEM_PS|.*Chemistry"),
    ("Physics", r"REG_PHYS_PS|.*Physics"),
]
def family(exam):
    for fam, pat in FAMILY:
        if re.fullmatch(pat, exam):
            return fam
    return None
reg["family"] = reg.exam.map(family)
reg["mastery_count"] = reg.pct_mastery / 100 * reg.tested
# NYSED suppresses the counts of small groups. A suppressed exam has no passing count, so leave its students out of
# both the numerator and the denominator; otherwise they would count as failing. tested_suppressed says how many.
reg["tested_known"] = reg.tested.where(reg.prof_count.notna())
reg["tested_mastery_known"] = reg.tested.where(reg.mastery_count.notna())
total = lambda x: x.sum(min_count=1)   # all suppressed -> NaN, not 0
regf = (reg.dropna(subset=["family"])
           .groupby(["year", "ENTITY_CD", "family", "subgroup"], as_index=False)
           .agg(tested=("tested", "sum"), tested_known=("tested_known", total),
                tested_mastery_known=("tested_mastery_known", total),
                prof_count=("prof_count", total), mastery_count=("mastery_count", total),
                exams=("exam", lambda x: " + ".join(sorted(set(x)))), source_file=("source_file", "first"),
                source_table=("source_table", "first")))
regf["tested_suppressed"] = regf.tested - regf.tested_known.fillna(0)
regf["pct_proficient"] = 100 * regf.prof_count / regf.tested_known
regf["pct_mastery"] = 100 * regf.mastery_count / regf.tested_mastery_known   # approximate: published level shares are rounded
regf = label(regf)

# Total cohort Regents (4 years after entering grade 9)
rc = []
for y, k in SRC_FOR_YEAR.items():
    df = table(k, r"Total Cohort Regents Exams")
    if df.empty:
        continue
    out = pd.DataFrame({"report_year": y, "ENTITY_CD": df.ENTITY_CD.values, "cohort": df.COHORT.values,
                        "subject": df.SUBJECT.values, "subgroup": df.SUBGROUP_NAME.values,
                        "cohort_count": num(df.COHORT_COUNT).values, "tested_pct_cohort": num(df["TEST_%COHORT"]).values,
                        "proficient_pct_cohort": num(df["PROF_%COHORT"]).values,
                        "L4_pct_cohort": num(df["LEVEL4_%COHORT"]).values,
                        "exempt": col(df, "TOTAL_EXEMPT"),
                        "source_file": df.source_file.values, "source_table": df.source_table.values})
    rc.append(out)
rc = label(pd.concat(rc, ignore_index=True))

# %% [markdown]
# ## 7. Graduation rates and diploma types

# %%
grad = []
for k in [k for k in SOURCES if k.startswith("GRAD")]:
    df = table(k, r"GRAD_RATE_AND_OUTCOMES.*")
    if df.empty:
        continue
    out = pd.DataFrame({
        "report_year": df.REPORT_SCHOOL_YEAR.values, "ENTITY_CD": df.ENTITY_CD.values,
        "cohort_desc": df.MEMBERSHIP_DESC.values, "subgroup": df.SUBGROUP_NAME.values,
        "cohort_count": num(df.ENROLL_CNT).values, "grad_count": num(df.GRAD_CNT).values,
        "regents_adv_count": num(df.REG_ADV_CNT).values, "regents_count": num(df.REG_CNT).values,
        "local_count": num(df.LOCAL_CNT).values, "dropout_count": num(df.DROPOUT_CNT).values,
        "still_enrolled_count": num(df.STILL_ENR_CNT).values,
        "source_file": df.source_file.values, "source_table": df.source_table.values})
    grad.append(out)
grad = pd.concat(grad, ignore_index=True)
m = grad.cohort_desc.str.extract(r"(\d{4}) Total Cohort - (\d) Year Outcome( - August)?")
grad["cohort_year"], grad["years"], grad["august"] = num(m[0]).values, num(m[1]).values, m[2].notna().values
grad = grad[grad.cohort_year.notna()]
for c in ("grad", "regents_adv", "regents", "local", "dropout", "still_enrolled"):
    grad[f"pct_{c}"] = 100 * grad[f"{c}_count"] / grad.cohort_count
grad["class_of"] = grad.cohort_year + 4
grad = label(grad)

# %% [markdown]
# ## 8. Other measures: college enrollment, chronic absenteeism, CCCR index, accountability

# %%
def stack(pattern, keys=SRC_FOR_YEAR.values()):
    out = [table(k, pattern) for k in keys]
    out = [o for o in out if not o.empty]
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()

pse = stack(r"Postsecondary Enrollment")
# Older databases omit the total columns, so compute every share from the counts
c2 = [c for c in ("NYS_PUB_2_YR_CNT", "NYS_PVT_2_YR_CNT", "OUT_2_YR_CNT") if c in pse.columns]
c4 = [c for c in ("NYS_PUB_4_YR_CNT", "NYS_PVT_4_YR_CNT", "OUT_4_YR_CNT") if c in pse.columns]
n2 = sum(num(pse[c]).fillna(0).values for c in c2)
n4 = sum(num(pse[c]).fillna(0).values for c in c4)
grads = num(pse.TOTAL_GRAD_COUNT).values
pse = pd.DataFrame({"year": num(pse.YEAR).values, "ENTITY_CD": pse.ENTITY_CD.values, "class": pse.MEMBERSHIP_DESC.values,
                    "subgroup": pse.SUBGROUP_NAME.values, "graduates": grads,
                    "pct_any_college": 100 * (n2 + n4) / grads, "pct_4yr": 100 * n4 / grads, "pct_2yr": 100 * n2 / grads,
                    "pct_any_college_published": num(pse.get("PER_TOT_ENROLL", pd.Series([None] * len(pse)))).values,
                    "source_file": pse.source_file.values, "source_table": pse.source_table.values})
pse = label(pse.drop_duplicates(["year", "ENTITY_CD", "class", "subgroup"], keep="last"))

ca = stack(r"ACC (EM|HS) Chronic Absenteeism")
ca = pd.DataFrame({"year": num(ca.YEAR).values, "ENTITY_CD": ca.ENTITY_CD.values, "level": ca.SUBJECT.values,
                   "subgroup": ca.SUBGROUP_NAME.values, "enrollment": num(ca.ENROLLMENT).values,
                   "chronic_absent_rate": num(ca.ABSENT_RATE).values,
                   "source_file": ca.source_file.values, "source_table": ca.source_table.values})
# also pick up the HS tables (stack() returns the first match per database; fetch HS explicitly)
ca_hs = stack(r"ACC HS Chronic Absenteeism")
ca_hs = pd.DataFrame({"year": num(ca_hs.YEAR).values, "ENTITY_CD": ca_hs.ENTITY_CD.values, "level": ca_hs.SUBJECT.values,
                      "subgroup": ca_hs.SUBGROUP_NAME.values, "enrollment": num(ca_hs.ENROLLMENT).values,
                      "chronic_absent_rate": num(ca_hs.ABSENT_RATE).values,
                      "source_file": ca_hs.source_file.values, "source_table": ca_hs.source_table.values})
ca = label(pd.concat([ca, ca_hs]).drop_duplicates(["year", "ENTITY_CD", "level", "subgroup"], keep="last"))

cccr = stack(r"ACC HS CCCR")
cccr = label(pd.DataFrame({"year": num(cccr.YEAR).values, "ENTITY_CD": cccr.ENTITY_CD.values, "subgroup": cccr.SUBGROUP_NAME.values,
                           "cohort": num(cccr.COHORT).values, "cccr_index": num(cccr.INDEX).values,
                           "source_file": cccr.source_file.values, "source_table": cccr.source_table.values})
             .drop_duplicates(["year", "ENTITY_CD", "subgroup"], keep="last"))

acc = stack(r"Accountability Status")
acc = label(pd.DataFrame({"year": num(acc.YEAR).values, "ENTITY_CD": acc.ENTITY_CD.values,
                          "overall_status": acc.OVERALL_STATUS.values,
                          "source_file": acc.source_file.values, "source_table": acc.source_table.values})
            .drop_duplicates(["year", "ENTITY_CD"], keep="last"))

# %% [markdown]
# ## 9. Advanced Placement
# Share of AP exams scored 3 or higher, number of exams, and number of students tested. 2020 AP exams were a
# shortened at-home format (College Board, COVID-19).

# %%
ap = []
for k in [k for k in SOURCES if k.startswith("APIB")]:
    year = int(k[-4:])
    df = table(k, r".*(Assessment|ASSESMENT|Perf Lvl).*")
    if df.empty:
        continue
    df = df[(df.SUBGROUP_NAME == "All Students") & (df.APIB_IND == "AP")]
    if "GRADE_LEVEL" in df.columns and (df.GRADE_LEVEL == "All Grades").any():
        df = df[df.GRADE_LEVEL == "All Grades"]          # 2021+ files also split rows by grade; keep the total
    # Use each entity's "All AP Assessments" total row where it has one (2019-2022), else sum the course rows.
    # Chosen per entity, so an entity without a total row is not dropped.
    has_all = df.ITEM_DESC.str.contains("All AP", na=False)
    ent_all = set(df.loc[has_all, "ENTITY_CD"])
    use = df[(df.ENTITY_CD.isin(ent_all) & has_all) | (~df.ENTITY_CD.isin(ent_all) & ~df.ITEM_DESC.str.contains("All ", na=False))]
    summed = ~use.ENTITY_CD.isin(ent_all)
    L = {i: num(use.get(f"LEVEL{i}_CNT", pd.Series([0] * len(use)))).fillna(0).values for i in range(1, 6)}
    t = pd.DataFrame({"ENTITY_CD": use.ENTITY_CD.values, **{f"L{i}": L[i] for i in L}})
    stu = next((c for c in ("TESTED_STUDENT_CNT", "STUDENT_CNT") if c in use.columns), None)
    t["students"] = num(use[stu]).values if stu else np.nan
    t.loc[summed.values, "students"] = np.nan   # course rows count a student once per exam, so no student count without a total row
    s = t.groupby("ENTITY_CD", as_index=False).sum(min_count=1)
    s["year"], s["source_file"], s["source_table"] = year, k, df.source_table.iloc[0]
    ap.append(s)
ap = pd.concat(ap, ignore_index=True)
ap["exams"] = ap[[f"L{i}" for i in range(1, 6)]].sum(axis=1)
ap["pct_exams_3plus"] = 100 * (ap.L3 + ap.L4 + ap.L5) / ap.exams
ap = label(ap)

# %% [markdown]
# ## 10. NAEP (state and national context; districts are not sampled)

# %%
naep_rows = []
for subj, scale in (("mathematics", "MRPCM"), ("reading", "RRPCM")):
    for grade in (4, 8):
        q = (f"{NAEP_API}?type=data&subject={subj}&grade={grade}&subscale={scale}&variable=TOTAL"
             f"&jurisdiction=NY,NP&stattype=MN:MN,ALC:AB,ALC:AP&Year=2015R3,2017R3,2019R3,2022R3,2024R3")
        cache = CACHE / f"naep_{subj}_{grade}.json"
        if not cache.exists():
            cache.write_bytes(urllib.request.urlopen(q).read())
        for r in json.loads(cache.read_text())["result"]:
            naep_rows.append(dict(year=r["year"], subject=subj, grade=grade, jurisdiction=r["jurisLabel"],
                                  stat={"MN:MN": "mean_scale_score", "ALC:AB": "pct_at_or_above_basic",
                                        "ALC:AP": "pct_at_or_above_proficient"}[r["stattype"]],
                                  value=round(r["value"], 1), source_url=q))
naep = pd.DataFrame(naep_rows).pivot_table(index=["subject", "grade", "year", "source_url"], columns="jurisdiction",
                                           values="value", aggfunc="first").reset_index()
naep_long = pd.DataFrame(naep_rows)
naep_w = naep_long.pivot_table(index=["subject", "grade", "stat", "year"], columns="jurisdiction", values="value").reset_index()
naep_w.columns.name = None
naep_w = naep_w.rename(columns={"New York": "NY", "National public": "US_public"})
naep_w = naep_w.sort_values(["subject", "grade", "stat", "year"])
naep_w["NY_change"] = naep_w.groupby(["subject", "grade", "stat"]).NY.diff()
naep_w["US_change"] = naep_w.groupby(["subject", "grade", "stat"]).US_public.diff()
naep_w["source"] = "NAEP Data Service API, nationsreportcard.gov (query URL in naep_raw)"

# %% [markdown]
# ## 11. Comparability breaks
# Year-over-year changes that cross one of these breaks are flagged in the summary.

# %%
BREAKS = pd.DataFrame([
    # (applies_to, year, note, source, kind) -- kind "break" flags year-over-year changes; "caution" is context only
    ("3-8 ELA & Math", 2018, "Tests cut from three sessions to two and new performance standards; NYSED: 2018 results 'cannot be compared with prior-year results'.",
     "https://www.nysed.gov/news/2023/state-education-department-releases-spring-2018-grades-3-8-ela-math-assessment-results", "break"),
    ("All state tests", 2020, "No grades 3-8 tests and most Regents exams cancelled (COVID-19).",
     "https://www.nysed.gov/news/2023/state-education-department-releases-spring-2021-grades-3-8-ela-and-math-assessment-data", "break"),
    ("3-8 ELA & Math", 2021, "Optional, shortened tests; statewide participation 41.9% (ELA) and 39.9% (math). NYSED: results 'should not be compared to that of previous school years'.",
     "https://www.nysed.gov/news/2023/state-education-department-releases-spring-2021-grades-3-8-ela-and-math-assessment-data", "break"),
    ("3-8 ELA & Math", 2022, "NYSED: may not be appropriate to compare 2021-22 results with prior years because of ongoing COVID-19 impacts.",
     "https://nysed.gov/news/2022/state-education-department-releases-2021-22-final-state-assessment-results", "break"),
    ("3-8 ELA & Math", 2023, "First tests on the Next Generation Learning Standards, with new achievement standards (cut scores). NYSED: scale scores comparable across administrations only since 2023.",
     "https://www.nysed.gov/sites/default/files/key-facts-about-the-2026-state-assessment-results.pdf", "break"),
    ("Science 5 & 8", 2024, "New grade 5 and grade 8 science tests (replacing grade 4 and 8 tests) on new standards; NYSED: comparable only since 2024.",
     "https://www.nysed.gov/sites/default/files/key-facts-about-the-2026-state-assessment-results.pdf", "break"),
    ("Regents science", 2025, "New Earth and Space Sciences and Life Science: Biology Regents replace Earth Science and Living Environment (first given June 2025); both old and new exams appear in 2025-2026 data.",
     "https://www.nysed.gov/sites/default/files/programs/state-assessment/information-booklet-scoring-ess-lsbiology-june-2025.pdf", "break"),
    ("3-8 ELA", 2025, "Statewide ELA proficiency rose 7 points to 53% in 2025 then fell 5 points to 48% in 2026 (preliminary); EdTrust-NY has called for an independent audit of ELA test consistency. Controls for statewide change are essential here.",
     "https://newyork.edtrust.org/edtrust-new-york-calls-for-independent-audit-of-state-ela-assessments-following-significant-year-over-year-fluctuations/", "break"),
    ("Regents / graduation", 2020, "Regents exemptions for June 2020, August 2020, January 2021 and most June/August 2021 exams; affects cohort Regents and diploma data for the classes of 2020-2024.",
     "https://www.nysed.gov/state-assessment/news/august-2025-regents-examination-general-information", "break"),
    ("Regents Algebra I", 2024, "New Next Generation Algebra I Regents first given (June 2024); old Common Core version given to a few students in 2024.", "NYSED SRC2024 database: exam 'Regents Algebra I' appears beside 'Regents Common Core Algebra I'", "break"),
    ("Regents Geometry", 2025, "New Next Generation Geometry Regents first given (June 2025).", "NYSED SRC2025 database: exam 'Regents Geometry' appears", "break"),
    ("Regents Algebra II", 2026, "New Next Generation Algebra II Regents first given (June 2026).", "NYSED SRC2026 database: exam 'Regents Algebra II' appears", "break"),
    ("Regents ELA", 2026, "New Regents English Language Arts exam given in 2026; most Croton students took it (old Common Core exam: 19 takers).", "NYSED SRC2026 database: exam 'Regents English Language Arts' appears", "break"),
    ("Regents Global History", 2026, "Exam renamed/replaced: 'Global History and Geography' in 2026.", "NYSED SRC2026 database", "break"),
    ("Regents Chemistry Physics", 2026, "New Physical Science: Chemistry and Physics Regents in 2026.", "NYSED SRC2026 database", "break"),
], columns=["applies_to", "year", "note", "source", "kind"])
BREAKS.loc[BREAKS.note.str.contains("EdTrust"), "kind"] = "caution"
BREAKS

# %% [markdown]
# ## 12. Summary: Croton vs. New York State, with statewide year-over-year change
#
# For each headline metric and year:
# * `croton`, `nys`, `low_need`, `westchester`: the value for each (All Students).
# * `croton_change`, `nys_change`: change from the previous available year (percentage points).
# * `gap_vs_nys` = croton − nys; `gap_change` = change in that gap. A positive `gap_change` means Croton
#   improved relative to the state trend (the state-adjusted change).
# * `break_flag`: the change crosses a comparability break listed above.

# %%
def series(df, value, filt, idx="year"):
    d = df.query(filt)
    return d.pivot_table(index=idx, columns="entity_role", values=value, aggfunc="first")

def summarize(metric, df, value, filt, applies):
    p = series(df, value, filt)
    out = pd.DataFrame({"metric": metric, "year": p.index})
    for role, col in (("district", "croton"), ("NYS", "nys"), ("LowNeed", "low_need"), ("Westchester", "westchester"),
                      ("CET", "CET"), ("PVC", "PVC"), ("CHHS", "CHHS")):
        out[col] = p[role].values if role in p else np.nan
    if out.croton.isna().all() and "CHHS" in out and out.CHHS.notna().any():
        out["croton"] = out.CHHS
    out["croton_change"] = out.croton.diff()
    out["nys_change"] = out.nys.diff()
    out["gap_vs_nys"] = out.croton - out.nys
    out["gap_change"] = out.gap_vs_nys.diff()
    out["low_need_change"] = out.low_need.diff()
    out["gap_vs_low_need"] = out.croton - out.low_need
    prev = out.year.shift()
    applies = [applies] if isinstance(applies, str) else applies
    br = BREAKS[(BREAKS.kind == "break") & BREAKS.applies_to.isin(applies)].year.tolist()
    out["break_flag"] = [any(pv < b <= y for b in br) if pd.notna(pv) else False for pv, y in zip(prev, out.year)]
    out["source_files"] = ", ".join(sorted(df.query(filt).source_file.unique()))
    return out

T38 = ["3-8 ELA & Math", "All state tests"]
S = []
for subj in ("ELA", "Math"):
    for grade in ["3-8 (grade tests)", "3-8", "3", "4", "5", "6", "7", "8"]:
        glabel = {"3-8": "3-8 (NYSED report-card total)"}.get(grade, grade)
        S.append(summarize(f"{subj} grade {glabel}: % proficient (L3-4)", g38, "pct_proficient",
                           f"subject=='{subj}' and grade=='{grade}' and subgroup=='All Students'", T38))
    S.append(summarize(f"{subj} grades 3-8: % not tested (opt-out)", g38, "pct_not_tested",
                       f"subject=='{subj}' and grade=='3-8 (grade tests)' and subgroup=='All Students'", T38))
S.append(summarize("Math grade 8 incl. Regents takers: % proficient", g38, "pct_proficient",
                   "subject=='Math' and assessment=='Combined8Math' and subgroup=='All Students'", T38))
SCI = ["Science 5 & 8", "All state tests"]
S.append(summarize("Science grade 8 (combined w/ Regents): % proficient", sci, "pct_proficient",
                   "assessment.str.contains('Combined', case=False) and subgroup=='All Students'", SCI))
S.append(summarize("Science grade 4 (to 2022) / grade 5 (from 2024): % proficient", sci, "pct_proficient",
                   "assessment.isin(['Science4','Science5']) and subgroup=='All Students'", SCI))
for fam, _ in FAMILY:
    keys = ["All state tests", "Regents / graduation", f"Regents {fam}"]
    if fam in ("Biology / Living Environment", "Earth Science"):
        keys.append("Regents science")
    if fam in ("Chemistry", "Physics"):
        keys.append("Regents Chemistry Physics")
    S.append(summarize(f"Regents {fam}: % scoring 65+ (all takers incl. grade 8)", regf, "pct_proficient",
                       f"family=='{fam}' and subgroup=='All Students'", keys))
    S.append(summarize(f"Regents {fam}: % at mastery (85+ math/ELA, top level)", regf, "pct_mastery",
                       f"family=='{fam}' and subgroup=='All Students'", keys))
    S.append(summarize(f"Regents {fam}: number tested", regf, "tested",
                       f"family=='{fam}' and subgroup=='All Students'", keys))
gg = grad.query("years==4 and august==False and subgroup=='All Students'").assign(year=lambda d: d.class_of)
for col, lab in (("pct_grad", "4-year graduation rate (June)"), ("pct_regents_adv", "% Regents diploma with Advanced Designation (4-yr cohort)"),
                 ("pct_dropout", "4-year dropout rate")):
    S.append(summarize(f"{lab}, by class of", gg, col, "year==year", ["Regents / graduation"]))
S.append(summarize("% of graduates enrolled in college (fall after graduation), by report year", pse, "pct_any_college", "subgroup=='All Students'", []))
S.append(summarize("% of graduates enrolled in a 4-year college, by report year", pse, "pct_4yr", "subgroup=='All Students'", []))
S.append(summarize("Chronic absenteeism, grades K-8 (%)", ca, "chronic_absent_rate", "level=='38_CA' and subgroup=='All Students'", []))
S.append(summarize("Chronic absenteeism, high school (%)", ca, "chronic_absent_rate", "level=='HS_CA' and subgroup=='All Students'", []))
S.append(summarize("College, Career & Civic Readiness index (0-200)", cccr, "cccr_index", "subgroup=='All Students'", []))
S.append(summarize("AP exams scored 3+ (%)", ap, "pct_exams_3plus", "year==year", []))
S.append(summarize("AP exams taken (count)", ap, "exams", "year==year", []))
summary = pd.concat(S, ignore_index=True)
summary = summary[summary[["croton", "nys", "CET", "PVC", "CHHS"]].notna().any(axis=1)]
summary["caution"] = np.where(summary.metric.str.startswith("ELA grade") & summary.year.isin([2025, 2026]),
                              "Statewide ELA swing (+7 in 2025, -5 in 2026); compare against NYS change, not raw change", "")
summary["walker_era"] = summary.year >= 2022   # Supt. Stephen Walker started Jan 4, 2022 (mid 2021-22)
num_cols = summary.select_dtypes("number").columns
summary[num_cols] = summary[num_cols].round(1)
summary[summary.metric.str.contains("grade 3-8 \\(grade tests\\)")][["metric", "year", "croton", "nys", "croton_change", "nys_change", "gap_change", "break_flag"]]

# %% [markdown]
# ## 13. Write outputs

# %%
# Figures quoted in the data notes below, computed here and pinned with asserts so that a rebuild which changes
# them fails instead of leaving the typed-in text stale.
# (a) Advanced Designation: share of the 4-year (June) cohort, as in the summary sheet (gg from section 12).
_ad = gg.pivot_table(index="year", columns="entity_role", values="pct_regents_adv", aggfunc="first")
AD_2016, AD_LO, AD_HI = _ad.loc[2016, "district"], _ad.loc[2017:, "district"].min(), _ad.loc[2017:, "district"].max()
AD_NYS_LO, AD_NYS_HI = _ad["NYS"].min(), _ad["NYS"].max()
assert (round(AD_2016, 1), round(AD_LO, 1), round(AD_HI, 1)) == (35.8, 0.0, 1.5), (AD_2016, AD_LO, AD_HI)
assert (round(AD_NYS_LO), round(AD_NYS_HI)) == (31, 42), (AD_NYS_LO, AD_NYS_HI)
# (b) PNW BOCES districts with a high school, class of 2025. This extract keeps only Croton and comparator rows, so
# the 17 districts come from ../trend-adjusted/algebra2-question/pnw_advanced_designation_class2025.csv, filtered by
# hand from NYSED's GRAD2025 graduation database (4-year cohort, All Students). Croton's row is checked against gg.
HERE = Path(__file__).parent if "__file__" in globals() else Path.cwd()
_pnw = pd.read_csv(HERE.parent / "trend-adjusted/algebra2-question/pnw_advanced_designation_class2025.csv", dtype=str)
_pnw_pct = 100 * num(_pnw.REG_ADV_CNT).values / num(_pnw.ENROLL_CNT).values
PNW_HS, PNW_LOW_AD = len(_pnw), int((_pnw_pct < 1.5).sum())
_cr = _pnw[_pnw.AGGREGATION_CODE == "660202030000"].iloc[0]
assert (int(_cr.ENROLL_CNT), int(_cr.REG_ADV_CNT)) == tuple(
    gg.query("year == 2025 and entity_role == 'district'")[["cohort_count", "regents_adv_count"]].iloc[0].astype(int))
assert (PNW_LOW_AD, PNW_HS) == (11, 17), (PNW_LOW_AD, PNW_HS)
# (c) 2021 tests taken: share of enrolled students tested, grades 3-8 grade tests (math counts grade 8 Regents-only
# takers as tested, as in section 4).
_t21 = 100 - g38.query("year == 2021 and grade == '3-8 (grade tests)' and subgroup == 'All Students'").pivot_table(
    index="entity_role", columns="subject", values="pct_not_tested", aggfunc="first")
T21_CR_LO, T21_CR_HI = _t21.loc["district"].min(), _t21.loc["district"].max()
T21_NYS_LO, T21_NYS_HI = _t21.loc["NYS"].min(), _t21.loc["NYS"].max()
assert (round(T21_CR_LO), round(T21_CR_HI), round(T21_NYS_LO), round(T21_NYS_HI)) == (87, 89, 42, 42), _t21
# (d) AP exams hidden in Croton's 2024-2025 course-by-grade rows (levels shown as "-"), and the range of its share
# scoring 3+ if every hidden exam scored below 3 or every one scored 3+.
def ap_hidden(year):
    key = f"APIB{year}"
    d = table(key, r".*(Assessment|ASSESMENT|Perf Lvl).*")
    d = d[(d.ENTITY_CD == "660202030000") & (d.SUBGROUP_NAME == "All Students") & (d.APIB_IND == "AP")]
    lv = np.column_stack([num(d[f"LEVEL{i}_CNT"]).values for i in range(1, 6)])
    hid = np.isnan(lv).any(axis=1)
    shown, passed = lv[~hid].sum(), lv[~hid][:, 2:].sum()
    h = num(d.TESTED_STUDENT_CNT).values[hid].sum()
    assert shown == ap.query("year == @year and entity_role == 'district'").exams.iloc[0]
    return int(h), 100 * passed / shown, 100 * passed / (shown + h), 100 * (passed + h) / (shown + h)
APH = {y: ap_hidden(y) for y in (2024, 2025)}
assert {y: (h, round(s, 1), round(lo, 1), round(hi, 1)) for y, (h, s, lo, hi) in APH.items()} == {
    2024: (23, 70.4, 67.5, 71.7), 2025: (41, 84.5, 78.1, 85.7)}, APH
# (e) Double counting in Regents transition years: the exam family's takers in the year both versions ran, against the
# year before (one version), as a rough measure of students counted twice.
def excess(ent, fam, y):
    t = reg[(reg.ENTITY_CD == ent) & (reg.subgroup == "All Students") & (reg.family == fam)].groupby("year").tested.sum()
    return 100 * (t[y] / t[y - 1] - 1)
DUP = {(e, f): excess(e, f, y) for e in ("111111111111", "000000000006", "660202030000")
       for f, y in (("ELA", 2026), ("Biology / Living Environment", 2025))}
DUP_NYS = [DUP[("111111111111", f)] for f in ("ELA", "Biology / Living Environment")]
DUP_LN = [DUP[("000000000006", f)] for f in ("ELA", "Biology / Living Environment")]
assert (round(min(DUP_NYS)), round(max(DUP_NYS)), round(min(DUP_LN)), round(max(DUP_LN))) == (12, 14, 2, 3), DUP
assert max(DUP[("660202030000", f)] for f in ("ELA", "Biology / Living Environment")) <= 0, DUP

NOTES = pd.DataFrame([
    ("Advanced Designation diplomas", f"Croton's share of its 4-year cohort earning a Regents diploma with Advanced Designation fell from {AD_2016:.1f}% (class of 2016) to about {AD_LO:.0f}-{AD_HI:.1f}% for every class since 2017, while the NYS share is {AD_NYS_LO:.0f}-{AD_NYS_HI:.0f}%. "
     "Croton's Regents data show almost no Algebra II Regents takers (1-2 a year) and only 14-33 US History takers a year; Advanced Designation requires Algebra II, so this looks like a local exam policy rather than lower achievement. The high school still teaches the course but does not give the state exam, and most neighboring districts do the same "
     f"({PNW_LOW_AD} of the {PNW_HS} PNW BOCES districts with a high school had 0-1% of the class of 2025). The district has not said why.", "graduation, regents_annual sheets"),
    ("New Biology Regents", "Croton has no 'Life Science: Biology' Regents rows in the 2025 or 2026 data because no class took it yet. PVC 8th graders (about 120 a year) took the Living Environment Regents through 2025 and the state grade 8 science test in 2026. Biology becomes a 9th grade course in 2026-27 (Nov 21, 2024 board meeting). So Croton's grade 8 science results before 2026 are Regents results and 2026 is a different test; don't read the change as a trend.", "regents_annual"),
    ("Suppressed totals", "NYSED suppressed Croton's grades 3-8 math total in 2023 and 2024 and the grade 8 combined math figure in 2023-2024 (small Regents group). The 3-8 total is rebuilt here from grade-level counts and labelled in the 'note' column.", "grades3_8_ela_math"),
    ("Regents annual results", "Annual Regents results count every test taken that year, including grade 8 students at PVC (Algebra I, Living Environment, Earth Science) and retakes, so they are not cohort pass rates. See regents_cohort for 4-year cohort results.", "regents_annual"),
    ("Mastery rates", "Regents mastery shares for exam families combine rounded published level percentages, so they can be off by about 1 point.", "summary"),
    ("Low Need comparison", "NYSED's Low Need/Resource group is the closest published peer group for Croton (which NYSED classifies as Low Need). Westchester County totals are only published in the newer report card files.", "summary"),
    ("2021 results", f"2021 tests were optional; Croton tested {T21_CR_LO:.0f}-{T21_CR_HI:.0f}% of students vs {T21_NYS_LO:.0f}% statewide, so the state average that year reflects a self-selected group.", "summary"),
    ("AP student counts", "The ap_exams 'students' column is filled only where NYSED publishes an 'All AP Assessments' total row (2019-2022 files). From 2023 the files give course rows only, which count a student once per exam, so no student count is given; 'exams' and 'pct_exams_3plus' are right in every year.", "ap_exams"),
    ("AP hidden small groups", f"In the 2024-2025 AP files NYSED hides course-by-grade cells for small groups. For Croton that hides about {APH[2024][0]} exams in 2024 and {APH[2025][0]} in 2025, so its share scoring 3+ could differ by a few points "
     f"(2024: {APH[2024][2]:.1f}-{APH[2024][3]:.1f}% vs {APH[2024][1]:.1f}% shown; 2025: {APH[2025][2]:.1f}-{APH[2025][3]:.1f}% vs {APH[2025][1]:.1f}%). Low-need and state figures are barely affected.", "ap_exams"),
    ("Regents transition years", "When old and new versions of a Regents exam run in the same year, exam families add both versions' counts. A student who sat both is counted twice; NYSED publishes no unduplicated count. Statewide this adds up to about "
     f"{min(DUP_NYS):.0f}-{max(DUP_NYS):.0f}% to English (2026) and Biology/Living Environment (2025) takers (against the year before); in low-need districts about {min(DUP_LN):.0f}-{max(DUP_LN):.0f}%; no overlap is visible for Croton.", "regents_by_family, summary"),
    ("Small groups", "Each Croton grade has about 100-130 test takers, so one student is about 1 point. School-level and subgroup figures are noisier still.", "all"),
    ("NAEP", "NAEP samples states, not districts. Croton has no NAEP score; NY and national figures are context for the statewide trend. 2026 NAEP results are not yet released.", "naep"),
    ("Not yet released", "2025-26 graduation, college enrollment, chronic absenteeism and AP data are not yet in NYSED's downloads (as of Dec 21, 2026).", "all"),
], columns=["topic", "note", "where"])

sheets = {
    "README": pd.DataFrame({"item": [
        "Scope", "Year convention", "Walker tenure", "% proficient", "State-adjusted change", "Comparability",
        "Sources", "Reproduce", "Grade 8 math", "Small numbers"],
        "detail": [
        "Croton-Harmon UFSD (district, CET K-4, PVC 5-8, CHHS 9-12) vs New York State, Low Need/Resource districts and Westchester County, 2016-2026, from public NYSED and NAEP data.",
        "year = spring of school year (2026 = 2025-26). Graduation metrics are labelled by class (cohort entry year + 4).",
        "Supt. Stephen Walker started Jan 4, 2022 (Patch, Nov 8 2021; Daily Voice, Nov 5 2021), so 2022 onward is his tenure; 2022 tests were his first spring.",
        "Share of students tested scoring Level 3 or 4 (Level 3+ for Regents = 65+).",
        "gap_change = (Croton change) - (NYS change). Positive means Croton gained relative to the statewide trend.",
        "See 'comparability' sheet; break_flag marks year-over-year changes that cross a format or standards change.",
        "Every row carries source_file (key in 'sources' sheet) and source_table (Access table name).",
        "Run croton_harmon_academic_data.ipynb; it downloads the files in 'sources', checks SHA-256 against download_manifest.csv, and rebuilds every sheet.",
        "MATH8 excludes accelerated students who took Algebra I Regents; Combined8Math includes them.",
        "Croton grades have about 100-130 students, so one student is roughly 1 point; year-to-year swings of a few points can be noise."]}),
    "summary": summary,
    "grades3_8_ela_math": g38.drop(columns=[c for c in g38.columns if c.endswith("_count") and c not in ("prof_count",)]),
    "science": sci,
    "regents_annual": reg,
    "regents_cohort": rc,
    "graduation": grad,
    "college_enrollment": pse,
    "chronic_absenteeism": ca,
    "cccr_index": cccr,
    "accountability": acc,
    "ap_exams": ap,
    "naep": naep_w,
    "naep_raw": naep_long,
    "comparability": BREAKS,
    "data_notes": NOTES,
    "regents_by_family": regf,
    "sources": manifest,
}
for name, df in sheets.items():
    df.to_csv(OUT / f"{name}.csv", index=False)
with pd.ExcelWriter(OUT / "croton_harmon_academic_data.xlsx", engine="openpyxl") as xw:
    for name, df in sheets.items():
        df.to_excel(xw, sheet_name=name[:31], index=False)
print("wrote", OUT / "croton_harmon_academic_data.xlsx")
