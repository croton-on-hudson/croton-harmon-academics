# Vision Map

The [Vision Map chapter](vision-map-report.md) describes the Croton-Harmon school district’s strategic plan, the Vision Map. It covers what the poster and the seven-page document set out, how the 2022 planning process led to it, how it was revised in 2025, and how the district uses it in budgets, hiring and programs. It sets the results district leaders have credited to the map against this study’s findings, and follows the Tri-State Consortium’s 2024 review and what came after, including the 2026-27 goals with numeric targets. It closes with what trustees and candidates have said about the map and how it compares with the plans of the other low-need PNW BOCES districts.

## Files

- `vision-map-report.md`: the chapter.
- `images/vision-map-poster.jpg`: the district’s published Vision Map graphic, embedded in the chapter. It matches page 1 of the district’s Vision Map document (October 2024 version) and PDF p.7 of the Tri-State Consortium report (June 2024).
- `scripts/count_mentions.py`: counts the mentions of “vision map” in croton.news transcripts and saved YouTube captions (the 126 and about 95 in the chapter). It downloads the transcripts into `cache/`, which is not committed; the captions are not in the repository (see the script’s header).
- `drafting_period.ipynb`: what was said at board meetings in 2022 and 2023, while the plan was drafted and renamed, about its measures, benchmarks, action plans and accountability. It searches the Whisper transcripts and YouTube captions of the 2022-2023 meetings (`../meetings/text/`, not committed) with patterns it prints, shows each passage with names other than public officials' replaced by [name], and records the chronology read from them (facts F-DIST-OTHR-50 to 54). Quotes are from machine transcripts, checked in both texts but not by ear. Rerun with `pipenv run jupyter nbconvert --to notebook --execute --inplace vision-map/drafting_period.ipynb` from the repository root.

Apart from `drafting_period.ipynb`, no notebook or data file belongs to this chapter. The test results it quotes come from the other chapters and their notebooks: `grades-3-8/`, `high-school/`, `ap/`, `initiatives/` and the claims verdicts in `trend-adjusted/claims_verdicts.csv` (claim numbers from `claims/claims_v3.csv`).

## Sources

- The district’s [Vision Map document](https://resources.finalsite.net/images/v1729100872/chufsdorg/g1cvyvkh6zzsxwct27qy/Croton-Harmon_UFSD_Vision_Map_E_S.pdf), its [2025-26 District Goals poster](https://resources.finalsite.net/images/v1763573531/chufsdorg/chufsdorg/pczf2iinq56s4mxv72ox/CHUFSDVisionandGoals2025-26.pdf), the [October 20, 2022 strategic planning slides](https://resources.finalsite.net/images/v1691421145/chufsdorg/jortd9n8uumu9xg6zdtn/BOEWorkSession102022.pdf), district news posts, the superintendent’s and district goals, budget documents and data presentations, all linked in the chapter.
- Board records on [BoardDocs](https://go.boarddocs.com/ny/chufsd/Board.nsf/Public), 2014-2026: agendas, minutes and attachments, searched and read in a web browser in December 2026.
- The [Tri-State Consortium report, June 5, 2024](https://resources.finalsite.net/images/v1717603356/chufsdorg/wwnhoclxnq8vonu55g0e/Croton-Harmon_Tri-State_Report_06-5-2024.pdf).
- Board meetings from January 2022 to November 2026: YouTube videos, croton.news transcripts (AI-generated, so speaker names can be wrong) and, for 2022-2023, Whisper transcripts and YouTube captions. The mention counts come from a keyword search for “vision map” across every croton.news transcript and the YouTube captions of the 61 board meetings and one candidate forum (May 2025) from January 2022 to December 2025 that croton.news has not transcribed, with `scripts/count_mentions.py`.
- Plans and goals published by the other low-need PNW BOCES districts, and guidance from the National School Boards Association, the New York State School Boards Association, AASA, the Tri-State Consortium and NYSED.

The district’s website and BoardDocs refused automated downloads, so they were read in a web browser. The 2022-23 meetings are covered by Whisper transcripts made from the videos (see `../meetings/`), and their YouTube captions were downloaded on December 26, 2026; the chapter’s “What this chapter can’t say” section lists the remaining gaps.
