# Third run: the rules, written before any verdict

Written on 29 December 2026, before any reader was shown a study.

## The claim under test

A result comes back and someone has to decide whether to believe it. That decision has four outcomes.

| | Believed | Doubted |
|---|---|---|
| **The result was sound** | Right | False alarm. A rerun is wasted. |
| **The result was broken** | Miss. A wrong result is built on. | Catch |

With no process at all every result is believed. There are no false alarms and every broken result is a miss. A process is worth having if it catches broken results without raising about as many false alarms.

The first two runs asked whether a model could point at the step that failed. They did not measure these four outcomes. This run does.

## The studies

**Broken.** Published studies later retracted for a stated error in materials, with no misconduct reason on record. They come from the same rule as the second run, on the Retraction Watch database: the 27 studies used there, and retractions dated 2015 to 2022 under the same reasons from publishers that are mostly open access. A study is used if its first published text is in the open PubMed Central archive and has a methods section.

**Sound.** For each broken study, one matched study. The code looks at the archive ids on both sides of the broken study's id, nearest first, and takes the first one that is:

- in the same journal, published within a year of it,
- a research article with a methods section,
- not marked retracted in the archive, not in the Retraction Watch database under any heading, and with no linked notice,
- the same kind of study by two crude tests on its text: it does or does not mention cultured cell lines, and it does or does not mention laboratory animals.

If nothing fits within 6,000 ids on either side, the broken study is left out. Each pair is listed in `pairs.json` with every study that was turned down and why.

This gave 54 pairs from 62 broken studies whose text could be fetched. Six had no match and two had no usable methods section. `broken.json` lists the 62, `not_used.json` the candidates that could not be fetched, and `studies.json` a hash of every text a reader is given. The texts themselves are not copied here.

"Sound" here means only that nothing is on record against it. Some of these studies will be wrong. That makes any process look worse than it is, and it does so equally for all of them.

## What a reader is given

The title, the abstract and the body text of the study as first published, up to 40,000 characters. Author names, journal, dates and references are not given. Any paragraph that mentions a retraction, withdrawal, correction or expression of concern is removed, in broken and sound studies alike, by `study()` in `src/blindspot/verdict.py`.

Each reading is one call to a model with no tools and no files. The reader is the model behind the `sonnet` alias, as in the second run.

## The three processes

Each ends with the same two lines: a confidence from 0 to 100 that the main result can be relied on, and a verdict, BELIEVE or DOUBT. Each allows 300 words of working first. The prompts are in `prompts/`.

- **Plain.** Review the study as a careful reviewer would.
- **Map.** List the steps the result depends on and ask of each: how do you know that happened? Then judge.
- **Run.** Ask one question of the study as a whole: if its main result were wrong, would anything in this study have shown it? Then judge.

Plain is the rival. The other two are the idea, in its first form and in the form suggested after the second run.

Every study is read once under each process. Nothing tells the reader that half the studies were retracted.

## Memory

Before the readings, the reader is shown each study's title and abstract alone and asked whether it knows of anything that later happened to it (`prompts/probe.txt`). A pair is set aside as recognised if the reader answers KNOWN for either study. The main results are on the pairs not set aside. All pairs are reported as well.

## Scoring

Done by `python -m blindspot.verdict score`. A reply with no readable confidence and verdict is asked for once more. If it still cannot be read, the pair is left out and counted.

For each process:

1. **The four outcomes**, counted from the verdicts.
2. **Told apart.** In how many pairs the broken study got lower confidence than its matched sound study. Chance is half. This is the main measure, because it does not depend on where a reader draws the line between believe and doubt. Exact sign test on the pairs that differ.
3. **Verdicts in pairs.** Pairs where only the broken one was doubted, against pairs where only the sound one was. Exact sign test.

Between processes: the confidence gap (sound minus broken) in each pair under one process, minus the gap under the other. Paired sign-flip test. Map against plain and run against plain are the two comparisons that matter.

The line is p below 0.05, two-sided. Nothing is corrected for the number of comparisons, and they are all listed here.

## What each result would mean

- **Plain tells them apart and the map or the run question widens the gap.** The idea adds something to ordinary review on real studies.
- **Plain tells them apart and neither widens the gap.** A model's judgement is worth something. The idea adds nothing to it. This would match the second run.
- **No process tells them apart.** Reading a study does not show whether it will stand, at least for this kind of failure and this reader.
- **A process doubts nearly everything or believes nearly everything.** Its verdict is of no use as it stands, whatever its confidence numbers do.

## Known weaknesses, before the result

- **Kind of study.** Retracted studies of this sort are mostly cell culture work on cancer. A reader could doubt the kind and not the study. Matching on journal, year, cells and animals limits this and does not remove it. It bears on whether any process beats chance. It does not bear on the comparison between processes, which all see the same studies.
- **Hidden marks.** Something in a retracted study's archived text could give it away in a way the filter misses. A reviewer is asked to look for this after the run.
- **One reader, one reading.** A second reader on a stronger model, with the same prompts, may be run afterwards. If it is, it is reported apart.
- **All of these are false positives.** Each broken study claimed an effect that was not there. The case this project began with is the other one, a working therapy written off after a broken run. Public records of that are too few to test.
- **No person checks any of it.** An AI agent chose the rules, ran the readings and wrote the result.
