# Fourth run: a check that does not know what it is looking for

Written on 29 December 2026, before the check was run on any fresh study.

## Why this run

In the third run a model read each study and judged it. It doubted almost everything, so it could not tell broken studies from sound ones. A narrow question did better, but it was found after looking at the results, and the model may have answered from memory of papers it had already read.

This run changes two things.

1. **The check does not know whether anything is wrong, or what.** It does the same thing to every study and is never told which ones were retracted.
2. **No model decides.** The check is plain code and a public list. Nothing rests on what a model remembers.

## The check

The question is still "How do you know that happened?", put to one material. A study says which cells it used. Did something separate from the study say what those cells are?

There are two steps and they are kept apart.

1. **Read.** Take the text of the study as first published: title, abstract, body, tables and captions.
2. **Check.** Look in that text for the name of any cell line that a public register lists as misidentified. If one is there, and the register dates the report earlier than the year the study was published, the study is flagged.

A flag means "doubt this until the cells are tested". No flag means "believed".

The code is `src/blindspot/lookup.py`. Any piece of text that mentions a retraction, a correction or misidentification is left out before the search, so a notice printed inside an article cannot cause a flag.

## The register

Two public lists, fixed before the run. Each gives a year for every line.

| List | Where it is published | Year used |
|---|---|---|
| ICLAC register of misidentified cell lines, version 8 | Data file of Horbach and Halffman, PLoS One 2017 (archive id PMC5638414, `pone.0186281.s002.xlsx`) | The year of the first report, as the register gives it |
| Cell lines established in China and found misidentified | Table 3 of Huang and others, PLoS One, January 2017 (archive id PMC5249119) | 2017 |

The register's contents are not copied here. `lookup.py` rebuilds them from the two files. Hashes (SHA-256):

- `pone.0186281.s002.xlsx`: `ac20d2e1bb0ccfe55a77271521048ead1f422b8e42adcc618cdaca6c0965c462`
- `pone.0186281.s001.docx`: `3f2874a260ee86cb6bf2db623ad9a95ed580c05a310e3745f4b7136be3ee3af4`
- The article file of PMC5249119: `2f52e8a8c071dfa5bae106cd7e81126204980ec4e7ef3da3a577c8f6048d86d7`
- The list as built, 392 names: `0e3de0129f2cdab709c69ac6b641a936c1b4b3b1090d02af143d561188e5f21c`

How a name is matched:

- Hyphens, spaces, dots and slashes inside a name do not matter. `BGC-823` and `BGC823` are the same.
- A name with no digit in it must keep its capital letters.
- The first paper lists 27 names that are too common to search for alone and 15 that it left out. Both lists are used unchanged. A name of the first kind counts only when "cell" or "cells" follows it.
- Three rules of my own, added after trying the code on the studies of the third run and on nothing else. A name with fewer than four letters and digits counts only with "cell" after it. So does `McCoy`, which is also the name of a culture medium. `HEK` is left out, because it is used as short for HEK293, a different line.

No other names are added. The check knows only what these two lists say.

## The studies

All are fresh: none was used in any earlier run. All come from the Retraction Watch database and the open PubMed Central archive.

**Group A, 67 studies.** Retracted with a cell-line reason on record ("Contamination of Cell Lines/Tissues" or "Error in Cell Lines/Tissues"), published 2008 or later. 12 passed a stricter filter that was tried first: no reason on record that suggests misconduct. 55 came from the wider rule, with any other reasons.

**Group B, 60 studies.** Retracted for a stated error with no cell-line reason and no misconduct reason on record, published 2018 or later, with a title that mentions cells or cancer. The check is not expected to know anything about these. They show what it does when the fault is of another kind.

`broken.json` lists the 127 and `not_fetched.json` the 93 candidates that could not be fetched. Each download was checked against the database by DOI or PubMed id.

**Matched studies.** For each retracted study, one study with nothing on record against it. The rule is the third run's with two more tests, because a review found half of that run's pairs badly matched. The code takes the nearest archive id that is:

- in the same journal, published within a year,
- a research article with a methods section,
- not marked retracted in the archive, not in the Retraction Watch database, and with no linked notice,
- the same on four crude tests of its text: mentions cultured cells or not, laboratory animals or not, the words "cell line" or not, and cancer in the title or abstract or not.

If nothing fits within 6,000 ids on either side, the retracted study is left out. The pairs are written to `pairs.json` and pushed before the check is run.

## What is counted

| | Not flagged | Flagged |
|---|---|---|
| **Matched study, nothing on record** | Right | False alarm |
| **Retracted study** | Miss | Catch |

**Main result: group A, with the year rule.** Among pairs where exactly one of the two studies is flagged, is it more often the retracted one? Exact two-sided sign test. The check passes if catches outnumber false alarms and the test gives p below 0.05.

Also reported, all decided now:

- the same count without the year rule (would today's register flag it?),
- group B,
- group A split into its two parts,
- the same check on the 54 pairs of the third run. These are not fresh and the three rules of my own were chosen on them. On the 44 pairs the third run used, the count was catch 11, miss 33, false alarm 3, right 41. That is a trial of the code, not a result.

**The rival.** The plain review of the third run, by the same reader (the `sonnet` alias), with the same prompt and the same preparation of the text, on every group A pair. DOUBT counts as a flag. No memory check is made this time. If the reader remembers a retraction, that helps the rival.

With no process every study is believed: no catches, no false alarms.

## What could make this look better than it is

- **It is partly circular.** A study retracted over its cell lines was often retracted because the line is on a register like this one. So a catch in group A does not show the check finds faults nobody knew of. With the year rule it shows something narrower: the warning was on public record before the study was published, and a simple check would have raised it. Group B has no such link.
- **A catch is counted when any listed line is named.** Nobody checks that it is the line the retraction was about.
- **A false alarm may be a true problem.** A matched study that names a listed line may be just as affected. It still counts as a false alarm.
- **A name may be mentioned without being used.** Text that mentions misidentification is removed, but a line named for another reason would still flag.
- **"Nothing on record" is not "sound".**
- **Cell lines only.** The check says nothing about reagents, animals, software or anything else, and a register exists for few of those.

## Stopping rule

The check is run once. After the first fresh study is checked, nothing in `lookup.py`, the register or the pairs is changed. Anything tried afterwards is reported separately and labelled.
