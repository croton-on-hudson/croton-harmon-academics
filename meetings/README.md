# What Croton-Harmon's Board of Education talked about

How often did Croton-Harmon Board of Education meetings, 2022-2026, mention test scores, "Tiger" and other topics, and did that change around the superintendent's June 2025 reappointment? Words about test scores came up rarely until autumn 2024 and much more often after the vote, while "Tiger" came up about as often throughout. The write-up is [What Croton-Harmon's Board of Education talked about](meeting-language-report.md); its summary is in the [main report](../reports/academic-performance-report.md#board-meetings-tiger-came-up-more-often-than-test-scores-until-mid-2025-talk-about-test-scores-began-rising-in-autumn-2024).

This folder holds counts of selected words and phrases in the text of the board's meetings, January 2022 to December 2026, one row per meeting. The counts cover "tiger", words about test scores (test scores, proficiency, Regents, rankings and similar), "vision map", "north star" and some other candidate terms, two families of words (academic subjects, tests and achievement; social-emotional wellbeing) and eight themes. The text is Whisper's transcription of each meeting's video wherever possible, so rates are comparable across the period. Meetings without it use croton.news transcripts or YouTube captions; these sources were checked against Whisper on the 10 meetings that have both; no adjustment was needed, so their raw counts are used.

## Files

| File | What it is |
|---|---|
| `meeting_language.ipynb` | The analysis. It lists the meetings, loads the text, counts the terms, checks the counts against the earlier analyses, calibrates the other sources against Whisper, estimates the meetings without Whisper text, compares the same seasons before and after the vote and writes the files below. |
| `scripts/transcribe_whisper.py` | Downloads a meeting's audio from YouTube and transcribes it with Whisper, writing `text/whisper/VIDEO_ID.txt` (see "How to reproduce"). |
| `text/` | The meeting texts: `text/whisper/` (Whisper transcripts) and `text/captions/` (YouTube automatic captions), one `VIDEO_ID.txt` per video. Not committed, because the texts may name teachers. |
| `data/input_manifest.csv` | Every text file the notebook was run on: video id, source (`whisper` or `captions`), size in bytes and SHA-256 checksum. The notebook compares it with the files present and prints any difference. |
| `data/meeting_language.csv` | One row per meeting: every video in `../claims/board_videos_list.txt` dated 2022 to 2026, plus each croton.news Board of Education transcript that has no video in that list. Columns: date, school year, video id, title, meeting type, text source used (`whisper`, `transcript`, `captions` or `none`) and where it came from, whether the meeting is `estimated` (no Whisper text) and from which source, whether it counts toward totals, minutes, words, the count of each term (scaled by the calibration factors for estimated meetings) and rates per minute and per 10,000 words. Meetings with no text have empty counts. The first and last school years are partial and labelled "2021-22 (Jan–Jun)" and "2026-27 (Jul–Dec)". |
| `data/meeting_language_summary.csv` | Totals and rates by school year, for all meetings, and before and after the June 12, 2025 reappointment vote, also with the estimated meetings left out. |
| `data/source_agreement.csv` | For each meeting with more than one source (croton.news transcript, Whisper, captions), each term counted in every text it has. |
| `data/calibration_factors.csv` | For each term, theme, family and subgroup, and each source compared with Whisper: the model used, dispersion, overlapping meetings, counts in each source, the factor (Whisper ÷ other, as a rate per word) with its 95% interval, p-value, rank correlation across meetings, and the factor applied (1 where the factor is not distinguishable from 1 or rests on fewer than 20 mentions). |
| `data/estimated_meetings.csv` | Each estimated meeting's raw counts, the factor used and the scaled count, with the range from the factor's interval. |
| `data/sensitivity_to_factors.csv` | Headline rates by school year and before and after the vote, with every applied factor at its point estimate, low end and high end. |
| `data/single_vs_mixed_sources.csv` | The same headline rates on the single-source basis and on the earlier mixed-source basis (croton.news transcript, then Whisper, then captions, unscaled). |
| `data/precision_labels.csv` | Hand labels for the sampled matches of each word family, subgroup, theme and part of the test-score words, and for the fresh validation samples: sample, meeting (video id or transcript URL), character position, matched words, whether the match is in the intended sense (1 or 0) and a short reason. It holds no meeting text. |
| `data/precision.csv` | For each sample: matches in all texts, matches sampled and labelled, genuine matches and precision. Samples named `validation: ...` are the fresh validation samples drawn with a second seed. |
| `data/meeting_themes.csv` | One row per board meeting with text: the count of each academic and wellbeing subgroup, each family total and each theme (scaled for estimated meetings). |
| `data/theme_summary.csv` | Tidy table of theme and subgroup mentions, words, minutes and rates (pooled, and the median of meetings with at least 2,000 words) by school year, for all meetings, and before and after the vote, also with the estimated meetings left out. |
| `data/theme_ratios.csv` | Ratios of mentions by period: tiger to test-score words, tiger to academics, spirit to academics, wellbeing to academics, test-score words to academics. |
| `data/academic_terms.csv` | Mentions and rate of each academic term, all board meetings with text. |
| `data/academic_groups.csv` | Mentions and rate of each group of academic subjects and of tests (each term in exactly one group), all board meetings with text; drawn in `charts/academic_breakdown.png` (the chapter's Chart 4). |
| `data/arts_terms_by_period.csv` | "Art" and "music" mentions and rates by school year and before and after the vote; read by `../arts/arts_analysis.ipynb` for the arts chapter. |
| `data/phrases_before_after.csv` | Two- and three-word phrases in Whisper text before and after the vote, with counts, rates and a log ratio, sorted by the log ratio and then the phrase. Phrases containing a person's name or title are left out. |
| `data/phrases_school_vs_village.csv` | The same for the 2026 school board transcripts against the 2026 village Board of Trustees transcripts on croton.news. |
| `data/events.csv` | Hand-made list of events (the reappointment vote, trustee elections and seatings, the assistant superintendent's appointment and start) with date, type of date, source URL, notes, whether the event is marked on the charts, and when the BoardDocs source was checked. |
| `data/event_windows.csv` | Theme rates in the six months before and after each pair of marked events, with the number of meetings on each side. |
| `data/themes_by_half_year.csv` | Theme rates by half year (January-June, July-December), to compare the same season across years. |
| `data/same_season_before_after.csv` | For each theme, "tiger" and "vision map": rates in autumns (July-December) and springs (January-June) before and after the vote, their ratios, and the season-adjusted rates and ratio (the average of the autumn and spring rates). |
| `data/ratios_by_half_year.csv` | Mentions of tiger, words about test scores and academic words by half year, with rates per 10,000 words and the tiger ratios. |
| `charts/themes_over_time.png` | Rates of five themes at each board meeting, with each half year's pooled rate and the marked events. |
| `charts/tiger_vs_test_scores.png` | "Tiger" and words about test scores per 10,000 words, by half year, with the marked events. |
| `charts/themes_before_after.png` | Season-adjusted rate of each theme and of "vision map" before and after the vote, on a log scale. |
| `charts/academic_breakdown.png` | Rate of each academic subject and test with at least 10 mentions. |

## Sources and definitions

- **Whisper transcripts**, the primary source, were made locally by `scripts/transcribe_whisper.py` from every meeting video whose audio could be downloaded: mlx-whisper 0.4.3 with the model `mlx-community/whisper-large-v3-turbo` (OpenAI's Whisper large-v3-turbo), language `en`, `condition_on_previous_text=False` and the default temperature settings. Each is a file `text/whisper/VIDEO_ID.txt` with lines `[seconds] text`.
- **YouTube automatic captions** are files `text/captions/VIDEO_ID.txt` in the same format. YouTube now blocks caption downloads, so these are the files saved earlier.
- **croton.news transcripts** are downloaded and cached with the code in `../vision-map/scripts/count_mentions.py`. The cache is `../vision-map/cache/croton-news/` and is not in the repository.
- **Source used and estimates.** Whisper text where it exists; otherwise the croton.news transcript, else the captions, with each count multiplied by a calibration factor. The factors come from a Poisson or negative binomial regression with meeting fixed effects (statsmodels), fitted to the meetings that have Whisper text and another source; the method is described in the notebook's section 11. In December 2026, 52 of the 96 board meetings with text had Whisper text (YouTube refused the audio of the other videos); the 10 overlapping meetings showed no factor distinguishable from 1, so the other 44 meetings use their raw counts. Whisper downloads are being retried: new files in `text/whisper/` are picked up on the next run, and the fixed figures checked by the notebook's asserts are then printed with what changed instead of asserted.
- **Term definitions** are imported from `../reappointment/count_mentions.py` (`TIGER`, `PROGRAM`) and `../vision-map/scripts/count_mentions.py` (the vision map patterns). The words about test scores are a narrower version (`RESULTS_THEME`, notebook section 2) of `TERMS` in `../reappointment/search_captions.py`: it drops "annual report", "year over year", "high-performing", "niche" and "academic rigor", keeps "Blue Ribbon" only for the school award, and requires a word boundary before every part, after the precision check found those parts mostly in other senses. `TERMS` itself is unchanged and is still used to reproduce the reappointment count, so the published figures there stand. The notebook's section 2 defines the other terms.
- **Dates** for videos whose titles carry no date are listed in the notebook's section 3, each with its evidence.
- **Word families and themes** are defined in the notebook's section 10, and their precision samples are in section 14, with the guards against false matches, how each pattern was narrowed after its precision sample, and a fresh validation sample of the narrowed patterns.
- **Short texts.** Meetings with under 2,000 words of text are left out of per-meeting dots, means and medians, and kept in pooled rates.
- **Superintendent reviews and goals**: the yearly review summaries, 2021-22 to 2025-26, and the 2023-24 and 2026-27 goals, are the district's posted PDFs, linked in the chapter and listed under `SUPT_REVIEWS` in `../sources_other.csv`. They were read by hand; the notebook doesn't process them.
- **Events** come from BoardDocs minutes and agenda items and croton.news transcripts, as cited in `data/events.csv`.
- **Left out of totals:** the May 2025, April 23, 2026 and May 12, 2026 candidate forums, and a 25-second fragment of the October 15, 2026 video.

## How to reproduce

From the repository root:

```
pipenv sync
cd meetings
../.venv/bin/jupyter nbconvert --to notebook --execute --inplace meeting_language.ipynb
```

- The notebook reads the texts from `text/whisper/` and `text/captions/`, which are not committed. It checks them against `data/input_manifest.csv` and prints any file that is missing, added or changed, without stopping. After reviewing an addition, run once with `MEETING_WRITE_MANIFEST=1` to rewrite the manifest.
- `MEETING_CAPTIONS` and `MEETING_WHISPER` override the caption and Whisper folders (one or more folders each, separated by `:`). A file changed in the last 60 seconds (`MEETING_MIN_FILE_AGE`) is skipped as possibly still being written.
- `MEETING_REFRESH_SITEMAP=1` downloads the croton.news sitemap again, so that transcripts posted since the last run are included. Transcript pages already in the cache are never downloaded again.
- **Whisper transcripts.** `python meetings/scripts/transcribe_whisper.py VIDEO_LIST` transcribes each video in `VIDEO_LIST` (one YouTube id per line, or `../claims/board_videos_list.txt` as it is) into `text/whisper/`, skipping videos already done. It needs mlx-whisper (Apple silicon), yt-dlp, node and ffmpeg, which are not in the Pipfile because the notebook only reads the transcripts. The script's docstring gives the options.
- The notebook asserts that it reproduces `../reappointment/count_mentions.csv` exactly (23 meetings, cut at the vote) and the transcript and caption counts in `../vision-map/scripts/count_mentions.py`. Other asserts fix the headline totals for the December 2026 inputs. The chart titles are fixed text, with asserts that fail if the figures they state stop holding. When new texts are added, review the changed totals and the figures written in the notebook's text, and then update those asserts.
- **Precision samples.** The samples are drawn with a fixed seed, so a run with the same files draws the same matches. When files are added, some newly drawn matches have no label: the notebook prints how many, and leaves them out of the precision. To label them, run with `MEETING_SHOW_CONTEXT=1`, which writes each unlabelled match with its surrounding text to `text/precision_contexts.tsv` (not committed; `MEETING_CONTEXT_FILE` sets another path) and never to the notebook, then add a row for each to `data/precision_labels.csv` and run again.
