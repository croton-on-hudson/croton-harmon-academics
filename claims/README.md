# Superintendent / administrator claims (updated December 22, 2026)

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

**Result:** of the 84 claims, the report discusses the ones about test results. 17 of those were misleading or false, and 4 more were only partly true (rule and list in [`../facts/README.md`](../facts/README.md) and fact F-COMM-CLAIM-01).

**Current list: `claims_v3.csv`**, 84 rows, built by `scripts/claims_v3.py` from `claims_v2.csv`. It covers every board meeting since January 2022 except the December 17, 2026 meeting, which has not been searched (see Known gaps). Verdicts are in [`../trend-adjusted/claims_verdicts.csv`](../trend-adjusted/claims_verdicts.csv) and, for positive claims, in [`positive-claims/catalog.md`](positive-claims/catalog.md).

**Earlier steps, kept as a record. Don't cite them:**

| File | Rows | What it was |
|---|---|---|
| `claims_v1.csv` | 38 | Claims spoken at meetings, before any slides were read |
| `claims_v2.csv` | 51 | Adds what the slides showed (`slide_value`, `transcript_vs_slide`, `slide_source`), 9 slide-only claims and 4 from the positive-claims check. It is the input to v3. It dates the Fall 2026 report "2026-11" (presented October 15, 2026) and the CET deck claims (39, 40) November 5, 2025 (presented November 6); v3 has the right dates |

Claim numbers are the same in all three files. v2 adds 39 to 51 and v3 adds 52 to 84.

## Slide decks used (copies in slides/)

| File | Deck | Presented | Published copy | SHA-256 |
|---|---|---|---|---|
| `slides/cet_nov6.pdf` | CET data deck | November 6, 2025 | [finalsite](https://resources.finalsite.net/images/v1768418291/chufsdorg/ugj17zszsmhayq4vdgpl/SuperintendentsReport-CETDataPresentationNovember6th2025.pdf) | `7d38c7cdef01279a9def72da9250b2b9a05bd78dffdbe59db1a4ecfe35c761dd` |
| `slides/pvc_dec4.pdf` | PVC data deck | December 4, 2025 | [finalsite](https://resources.finalsite.net/images/v1768418291/chufsdorg/yhxbb1fqmbrnninoay9g/SuperintendentsReport-PVCDataPresentationDecember4th2025.pdf) | `90846637f45dcf2c5cedc3a23680abe97cc0835f781cdc47b2c284fdc06c21de` |
| `slides/jan8b.pdf` | CHHS data deck (superintendent's report) | January 8, 2026 | [finalsite](https://resources.finalsite.net/images/v1770059307/chufsdorg/qv7yy6srkklwmydl4a5d/SuperintendentReport-January8th2026.pdf) | `cd7c8c37dee91bf097943cfbb7a9fe8689e07163e9324c5b576f4267ba0db49a` |
| `slides/fall2026.pdf` | Fall 2026 district data report | October 15, 2026 | [finalsite](https://resources.finalsite.net/images/v1793037278/chufsdorg/bmql97skcorxt8q2dhfv/CHUFSDDataReport-Fall2026_v10262026.pdf) | `322cb69f9c2922a332182cc00c0d1765d44110c04f713c2dfb34837bfc381f4e` |

Each copy was checked against the published file on December 22, 2026: the checksums match.

These were found through https://www.chufsd.org/about-our-district/district-data. Each chufsd.org/fs/resource-manager/view/<id> link redirects to resources.finalsite.net, which this project's cloud computer can download directly. The routine 2026 superintendent's reports (February 12, September 3, September 17, October 1, November 5, November 19, December 3), listed at https://www.chufsd.org/about-our-district/office-of-the-superintendent/superintendents-report, contain no academic metrics. Slide values were read from the PDF text layer, and charts were read visually from rendered pages.

Three more 2026 decks are not on the district site but were read later from BoardDocs or croton.news copies: April 9 budget (`croton.news/document/8519`), June 11 math (`/document/7646`) and August 27 US News (`/document/7113`).

## Scope
- Superintendent Stephen Walker's tenure began January 4, 2022 (Patch, November 8, 2021: https://patch.com/new-york/ossining/croton-harmon-names-new-schools-superintendent).
- Board meeting videos come from the YouTube channel @streamchs1645 (streams tab). The full list is in board_videos_list.txt, one video per line: YouTube id, title, length in seconds and the video's address, separated by `|`. The address is `https://www.youtube.com/watch?v=` followed by the id; adding `&t=SECONDS` opens the video at that point, which is how the write-ups link their quotes.

## Data sources and how they were retrieved
1. Video list: yt-dlp 2026.x, `yt-dlp --flat-playlist --print "%(id)s|%(title)s|%(duration)s|https://www.youtube.com/watch?v=%(id)s" https://www.youtube.com/@streamchs1645/streams` (the address column was added on December 26, 2026)
2. Transcripts: https://croton.news/transcript/yt-<VIDEO_ID>. This is a third-party, AI-generated transcript site with speaker labels. **Speaker names can be wrong**, and the generic "Speaker N" labels are unidentified. Retrieved December 21, 2026 with `claims_list.ipynb` (section 1). Quotes are as transcribed. Those the report relies on were checked against the video at the cited timestamp where noted.
3. BoardDocs (go.boarddocs.com), chufsd.org and YouTube captions block this project's cloud computer. YouTube captions of 64 meetings were later saved and searched (see "Known gaps" and `../reappointment/search_captions.py`). `../meetings/scripts/download_captions.py` downloads captions again; on December 26, 2026 it saved the 2022-2023 meetings' captions, which had been lost, into `../meetings/text/captions/` (not committed, because the texts may name teachers). BoardDocs was later read through a desktop browser (see "v3 all-meetings pass"), and the main decks were downloaded from resources.finalsite.net into `slides/`.

## Notebook
`claims_list.ipynb` rebuilds everything here: it downloads and searches the transcripts (optional), builds `claims_v1.csv` and `claims_v2.csv`, and applies the December 21 additions. Then run `python3 scripts/claims_v3.py` to build `claims_v3.csv`.

## Transcript coverage since January 2022

croton.news files some 2026 meetings under a BoardDocs id instead of the YouTube id. The table gives the working address where there is one. Checked December 22, 2026. Three more meetings have transcripts but no video in this list: [June 29, 2026](https://croton.news/transcript/boarddocs-DUWH7Y472F57), [July 16, 2026](https://croton.news/transcript/boarddocs-DUQP9H63692D) and [August 6, 2026](https://croton.news/transcript/boarddocs-DVLGRF450EBC).

"Captions searched" means croton.news has no transcript, so the YouTube automatic captions were searched instead (see [`reappointment/`](../reappointment/README.md#how-the-search-was-done)).

| Video title | ID | Transcript |
|---|---|---|
| CHUFSD Board of Education Work Session 12/17/26 | Ti1UprE_RYI | no (404 on croton.news) |
| CHUFSD Board of Education Regular Meeting 12/3/26 | yC0HurvBcrg | yes ([boarddocs-DZBMJE5B76EA](https://croton.news/transcript/boarddocs-DZBMJE5B76EA)) |
| CHUFSD Board of Education Work Session 11/19/26 | waIUn3Mm3YM | yes ([boarddocs-DZBKJW522927](https://croton.news/transcript/boarddocs-DZBKJW522927)) |
| CHUFSD Board of Education Regular Meeting 11/5/26 | 2-4Ns3qUSeA | yes ([boarddocs-DYTJ4B4B5594](https://croton.news/transcript/boarddocs-DYTJ4B4B5594)) |
| CHUFSD Board of Education Work Session 10/15/26 | KowD7MxfTaw | yes ([boarddocs-DY7L7Q5535C6](https://croton.news/transcript/boarddocs-DY7L7Q5535C6)) |
| CHUFSD Board of Education Work Session 10/15/26 | g9B5iqcyFUE | yes ([boarddocs-DY7L7Q5535C6](https://croton.news/transcript/boarddocs-DY7L7Q5535C6)) |
| CHUFSD Board of Education Regular Meeting 10/1/26 | 0vvFtw4Pyuk | yes ([boarddocs-DXYQYY6B37A0](https://croton.news/transcript/boarddocs-DXYQYY6B37A0)) |
| CHUFSD Board of Education Work Session 9/17/26 | BilOVtaFHaw | yes ([boarddocs-DWXP3Z62B9FE](https://croton.news/transcript/boarddocs-DWXP3Z62B9FE)) |
| CHUFSD Board of Education Regular Meeting 9/3/26 | _zp0ZXQwIt8 | yes |
| CHUFSD Board of Education Work Session 8/27/26 | EEjvJ3ScJ-s | yes |
| CHUFSD Board of Education Regular Meeting 6/11/26 | W5r4TvoAzJY | yes |
| CHUFSD Board of Education Work Session 6/4/26 | WiKJF3I9b8g | yes |
| CHUFSD Board of Education Candidate Forum 5/12/26 | -GtY1hmZU3s | yes |
| CHUFSD Board of Education Regular Meeting 5/7/26 | KPmxBVoOaVo | yes |
| CHUFSD Board of Education Work Session 4/9/26 | Y_KIyzHCnbs | yes |
| CHUFSD Board of Education Regular Meeting 3/12/26 | 3JzGYFFFFFk | yes |
| CHUFSD Board of Education Work Session 2/26/26 | VbgEFwXamTo | yes |
| CHUFSD Board of Education Regular Meeting 2/12/26 | RRwsK3F-BEQ | yes |
| CHUFSD Board of Education Work Session 1/22/26 | p27Z1GdnRl8 | yes |
| CHUFSD Board of Education Regular Meeting 1/8/26 | TzciddgWZcE | yes |
| CHUFSD Board of Education Regular Meeting | eUDigHQncn8 | captions searched |
| CHUFSD Board of Education Work Session | gAnoJissRaQ | captions searched |
| CHUFSD Board of Education Regular Meeting | OCB-OCObhIA | captions searched |
| CHUFSD Board of Education Work Session | OSzQOCgd-nA | captions searched |
| CHUFSD Board of Education Regular Meeting | J1-OB8UuQF8 | captions searched |
| CHUFSD Board of Education Work Session | uSlP_QSKds0 | captions searched |
| CHUFSD Board of Education Regular Meeting | xBCca1hZhGs | captions searched |
| CHUFSD Board of Education Work Session | nhy9LX-eaOo | captions searched |
| CHUFSD Board of Education Business Meeting | P-88M8ja7EA | captions searched |
| CHUFSD Board of Education Work Session | SaOauCiRia8 | captions searched |
| CHUFSD Board of Education Candidate Forum | SK5Pj-lvmAs | captions searched |
| CHUFSD Board of Education Meeting - May 8, 2025 | MqDUuLOvLbQ | yes |
| CHUFSD Board of Education Meeting - April 10, 2025 | cBTo3vCudiQ | yes |
| CHUFSD Board of Education Meeting - March 27, 2025 | awSTEKQyTaU | yes |
| CHUFSD Board of Education Meeting - March 13, 2025 | 53vV66enyG8 | yes |
| CHUFSD Board of Education Meeting - February 27, 2025 | dH6Bg1ukVt8 | yes |
| CHUFSD Board of Education Meeting - February 13, 2025 | zodeWX25CJ8 | yes |
| CHUFSD Board of Education Regular Meeting - January 9, 2025 | 6DBu2fCHQMo | yes |
| CHUFSD Board of Education Regular Meeting - December 5, 2024 | RsiQIof4ZBs | yes |
| CHUFSD Board of Education Work Session - November 21, 2024 | HAT-jdNYwlY | yes |
| CHUFSD Board of Education Work Session - October 24, 2024 | yBgf-6v0tCE | yes |
| CHUFSD Board of Education Regular Meeting - October 10, 2024 | lxE06e6IiXQ | yes |
| CHUFSD Board of Education Work Session - September 19, 2024 | v0IqVG732zQ | captions searched |
| CHUFSD Board of Education Regular Meeting - September 5, 2024 | 80ebI973dlU | captions searched |
| CHUFSD Board of Education Regular Meeting - June 20, 2024 | P87mPkILFtk | captions searched |
| CHUFSD Board of Education Work Session - June 6, 2024 | z7FgousACwc | captions searched |
| CHUFSD Board of Education Work Session - April 16, 2024 | rOm5ov-M1jU | captions searched |
| CHUFSD Board of Education Regular Meeting - April 4, 2024 | URJKEYmqIfw | no captions; minutes read |
| CHUFSD Board of Education Work Session - March 21, 2024 | hcHLXD5_vtE | captions searched |
| CHUFSD Board of Education Regular Meeting - March 7, 2024 | _5VtZF_E6oo | captions searched |
| CHUFSD Board of Education Work Session - February 15, 2024 | VcEJrPb388Q | captions searched |
| CHUFSD Board of Education Work Session - January 18, 2024 | 0B3e1RXr8S8 | captions searched |
| CHUFSD Board of Education Regular Meeting - January 11, 2024 | nOQ29N6LlSk | captions searched |
| CHUFSD Board of Education Regular Meeting - December 7, 2023 | 2jkt6HayZek | captions searched |
| CHUFSD Board of Education Work Session - November 16, 2023 | r013iPHIz4M | captions searched |
| CHUFSD Board of Education Regular Meeting - November 2, 2023 | ORiC6Qr4XHs | captions searched |
| CHUFSD Board of Education Work Session - October 19, 2023 | Xz_xPdxZobI | captions searched |
| CHUFSD Board of Education Regular Meeting - October 5, 2023 | 6QwiN8psAdw | captions searched |
| CHUFSD Board of Education Work Session - September 21, 2023 | tiyblN9sFRo | captions searched |
| CHUFSD Board of Education Regular Meeting - September 7, 2023 | a1eC45PYcgw | captions searched |
| Board of Education Regular Meeting - August 10, 2023 | Azk4gnaXsZo | captions searched |
| Board of Education Special Meeting - July 27, 2023 | SqeNrOuImwo | captions searched |
| Board of Education Business Meeting - June 15, 2023 | We2uHv0MhBQ | captions searched |
| Board of Education Business Meeting - June 1, 2023 | ZBtKXK1Astc | captions searched |
| Board of Education Business Meeting - May 4, 2023 | K46kzT15Cno | captions searched |
| Board of Education Business Meeting - April 13, 2023 | zpZPkR6V4yg | captions searched |
| Board of Education Work Session - March 23, 2023 | ukph4lt6tBo | captions searched |
| Board of Education Business Meeting - March 2, 2023 | msCnU7wCTZ8 | captions searched |
| Board of Education Work Session - February 16, 2023 | dJIuN7Nu4R0 | captions searched |
| Board of Education Business Meeting - February 2, 2023 | ewf4jfPmiTE | captions searched |
| Board of Education Work Session - January 19, 2023 | DsKZMvf7Hb8 | captions searched |
| Board of Education Business Meeting - January 12, 2023 | zZcQT7FZ-aQ | captions searched |
| Board of Education Business Meeting - December 1, 2022 | _6mQ5TOAw0U | captions searched |
| Board of Education Work Session - November 17, 2022 | dClgACR2ajw | captions searched |
| Board of Education Business Meeting - November 3, 2022 | UKXeJTgTzl8 | captions searched |
| Board of Education Work Session - October 20, 2022 | WgWnUeRfPHE | captions searched |
| Board of Education Business Meeting - October 6, 2022 | MwrbOjFfr_w | captions searched |
| Board of Education Business Meeting - September 15, 2022 | 9wHmgjY2t4Q | captions searched |
| Board of Education Business Meeting - September 1, 2022 | XOkG1h0ChuI | captions searched |
| Board of Education Business Meeting - August 18, 2022 | azFXJhYI1lk | captions searched |
| Board of Education Business Meeting - August 4, 2022 | RaddEkRi7T4 | captions searched |
| Board of Education Business Meeting - July 13, 2022 | s2FIWzHzJ4M | captions searched |
| Board of Education Business Meeting - June 16, 2022 | Od598J7lt9U | captions searched |
| Board of Education Work Session - June 2, 2022 | 61ntCZlc2rs | captions searched |
| Board of Education Budget Public Hearing/Business Meeting - May 5, 2022 | CNdXQbF0ono | captions searched |
| Board of Education Work Session Meeting - April 19, 2022 | IyPY1cz6MUU | captions searched |
| Board of Education Business Meeting - April 7, 2022 | SV6qLVv43tc | captions searched |
| Board of Education Special Meeting - March 28, 2022 | dsmJLmEvFN4 | captions searched |
| Board of Education Business Meeting - March 24, 2022 | P5i6yDS7XPs | captions searched |
| Board of Education Business Meeting - March 3, 2022 | KNxwXsUH6tE | captions searched |
| Board of Education Work Session - February 17, 2022 | BiSDBe-K8dM | captions searched |
| Board of Education Business Meeting - February 3, 2022 | bO8TmFJpEf4 | captions searched |
| Board of Education Work Session - January 24, 2022 | e1dMc1P7zss | captions searched |
| Board of Education Business Meeting - January 6, 2022 | ViGebwcmanE | captions searched |

## positive-claims/

`positive-claims/catalog.md` lists every positive claim about scores with a verdict, covering all meetings in `claims_v3.csv`, plus a table of what the district itself acknowledged. `positive_claims_checks.ipynb` produces its numbers: AP scores vs the worldwide and New York averages, Regents ranks in the region, and cohort growth against the state. Its outputs are `croton_ap.json` (Croton AP score counts from the Fall 2026 report) and `ap_vs_global.csv`.

## What the board was told about each summary measure

`board_disclosure_by_measure.csv` (12 rows, December 27, 2026) takes each row of the main report's Good news, Bad news and Mixed news tables and records what the board was told about it, judged against the finding as that row states it, including any decline or shortfall against low-need districts. Not yet used in any write-up.

| Category | Meaning |
|---|---|
| Told in full | The row's finding, including any decline or shortfall, was presented |
| True but partial | True statements, but the decline, shortfall or comparison with low-need districts was left out |
| Understated | The decline was mentioned but made to sound smaller |
| Misleading or false | As rated in `../trend-adjusted/claims_verdicts.csv` and `positive-claims/catalog.md` |
| Not reported | Not found in the claims list or the meeting transcripts |

Columns: `table`, `measure`, `report_section` (the anchor the table row links to), `category`, `claims` (claim numbers in `claims_v3.csv`), `basis` (one-line reason) and `how_checked`. The categories are judgments built from the claims' verdicts and notes. A "not reported" row means no claim in `claims_v3.csv` (every board meeting since January 2022 except December 17, 2026) and no district report found by a term search of the transcripts in `../meetings/text/`; it covers only that record. No row is "told in full".

## v3 all-meetings pass (December 2026)
- `claims_v3.csv` (84 rows) is built by `scripts/claims_v3.py` from `claims_v2.csv`. It fixes the Fall 2026 report date to October 15, 2026 and the CET deck date to November 6, 2025, and adds 33 rows: 69 to 73 from YouTube captions, 74 and 75 from a second search of the 2024-2025 captions on December 24, 2026 (numbers, ranks, awards, college and score terms; most claims found were already listed), and 76 to 83 for entries in the positive-claims catalog that had no row (slide takeaways from the November 6, 2025 CET deck, the January 8, 2026 CHHS deck and the Fall 2026 report, and two spoken statements from April 9 and October 15, 2026), and 84, the May 2026 budget newsletter's credit to the Vision Map (a district publication, not a statement to the board; see the Vision Map chapter).
- BoardDocs read through a desktop browser (CloudFront blocks this project's cloud computer). The meeting list came from `BD-GetMeetingsList?open` (committee A9QMJP5B81AB): 134 meetings since January 2022. Agendas came from `BD-GetAgenda?open`, files from `BD-GetPublicFiles?open`, and text from pdf.js 4.4.168 in a clean BoardDocs tab. 106 agenda items were read, including every Superintendent's Report deck from February 2022 to October 2026.
- croton.news transcripts used: `/transcript/boarddocs-<id>` for DY7L7Q5535C6 (October 15, 2026), DZBKJW522927 (November 19, 2026), DUQP9H63692D, DUWH7Y472F57, DVLGRF450EBC, DWXP3Z62B9FE, DXYQYY6B37A0, DYTJ4B4B5594 and DZBMJE5B76EA (other 2026 meetings). The `/document/<n>` pages hold OCR text of 2026 decks: 8519 (April 9 budget), 7646 (June 11 math) and 7113 (August 27 Superintendent's report).
- Finding: the 2022 to September 2025 Superintendent's Reports are "Points of Tiger Pride" photo decks. Their text has no test or Regents data. The only academic items are the 2022 National Blue Ribbon (October 6, 2022) and the "AP Recognition" slides (October 10, 2024 and June 12, 2025), which are image-only.

## Known gaps
- Speech: croton.news has no transcript for 2022 through September 2024 or for several 2025 meetings. YouTube captions of those meetings were searched for score terms on December 22, 2026, except April 4, 2024, which has none. Thirty meetings from 2022 to June 2025 have no video in the list and were checked in the official minutes only. Captions name few speakers and contain errors. The December 17, 2026 meeting has not been searched.
- Read since: the June 12, 2025 AP Recognition slide (slide 7) shows the 2024 AP School Honor Roll figures in claims 2-4: 88% (105/120), 76% (91/120) and 50% (60/120), all Platinum. The captions of that meeting's video were also read; see [`reappointment/`](../reappointment/README.md).
- Image-only slides: AP Recognition (October 10, 2024), the November 21, 2024 algebra Regents charts, and the April 9, 2026 CET grade 3-4 vs. state chart have not been OCR'd. The "17%/25%" claim on that chart was checked against NYSED data instead: Croton led the state by 16 and 25 points.
- AI transcripts: croton.news speaker labels can be wrong. Check the quotes against video before publishing.
