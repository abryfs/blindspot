# Third run: results

> **Read this first.** An independent review, run after this page was written, found that every number here reproduces and that the record is in order. It also found that some sentences say more than the numbers support, and that the reader had named the real fault in many broken studies while its verdict ignored it. A follow-up on that point gave the first result in this project that separates broken from sound. The text below is left as first written. The corrections and the follow-up are in [After review](#after-review) at the end.

29 December 2026. The rules are in [PROTOCOL.md](PROTOCOL.md) and were pushed before any study was read.

## In short

No process told the broken studies from the sound ones. Plain review did not, the map did not, and the question about the whole study did not. Each of them doubted nearly every study it read, broken or sound.

## What was run

54 pairs. Each pair is a published study later retracted for a stated error in its materials, and a study from the same journal and year, of the same kind, with nothing on record against it. A model read each study as first published and gave a verdict, BELIEVE or DOUBT, and a confidence from 0 to 100. It did this three ways: as a plain review, with the map, and with one question about the whole study.

Ten pairs were set aside before the readings because the reader said it knew of something that later happened to one of the two studies. The results below are on the other 44.

## The four outcomes

| Process | Broken, doubted (catch) | Broken, believed (miss) | Sound, doubted (false alarm) | Sound, believed |
|---|---|---|---|---|
| No process, believe everything | 0 | 44 | 0 | 44 |
| Plain review | 36 | 8 | 43 | 1 |
| The map | 38 | 6 | 43 | 1 |
| The whole-study question | 34 | 10 | 42 | 2 |

Every process catches most of the broken studies, and it does so by doubting almost everything. Plain review doubted 43 of the 44 sound studies. A verdict that is nearly always DOUBT carries no information about which result to doubt. The protocol named this outcome in advance: "its verdict is of no use as it stands".

## Told apart

This was the main measure. In each pair, did the broken study get lower confidence than its matched sound one? Chance is half.

| Process | Broken got less / more / the same | Told apart | p |
|---|---|---|---|
| Plain review | 17 / 23 / 4 | 43% | 0.43 |
| The map | 18 / 21 / 5 | 47% | 0.75 |
| The whole-study question | 17 / 25 / 2 | 41% | 0.28 |

None is above chance. All three sit a little below it. For plain review the 95% range on the pairs that differ runs from 29% to 58%, so a reader that was right in two pairs out of three is ruled out, and a small real effect is not.

Mean confidence was 35 for broken studies and 30 for sound ones under plain review, 36 and 31 with the map, 38 and 30 with the whole-study question.

## With the idea against without it

| Comparison | Change in the confidence gap | Pairs for / against | p |
|---|---|---|---|
| The map against plain review | +0.8 points | 24 / 17 | 0.70 |
| The whole-study question against plain review | −2.9 points | 16 / 27 | 0.09 |

Neither form of the idea widened the gap between sound and broken. The confidence numbers under the three processes move together (correlation 0.89), so the process changed little about what the reader concluded.

## One result that went the wrong way

Counting only pairs where the two verdicts differed: under plain review there were seven, and in all seven the reader believed the broken study and doubted the sound one (p = 0.016). Under the whole-study question it was 10 against 2 (p = 0.039). This was not predicted. With all 54 pairs it is 8 against 2 and 11 against 4, and neither passes the line. It rests on a handful of pairs out of several tests, and the confidence numbers do not show it clearly. It is reported because it is there.

## Why, as far as the replies show

This part was looked at after the result and is not a declared test.

The map asks of each step: how do you know that happened? Counting the answers in the 85 maps that could be read by code, the reader marked 32% of steps as watched in the broken studies and 31% in the sound ones. About two steps in three were blind spots in both. In 41 pairs where both maps could be read, the sound study had more watched steps in 15 and the broken one in 20.

So the question gets the same answer for a study that was later retracted and for one that was not. Nearly every step in a published study is reported by the people who did it, with nothing separate looking. That is as true of studies that stood as of studies that fell.

## What this means

1. On published text, a model cannot tell which studies have a hidden materials error. Three runs now point the same way.
2. The idea does not change that. With the map or without it, the verdicts and the confidence are nearly the same.
3. The question is not wrong about what it sees. It finds that most steps have nothing separate looking at them. It finds this everywhere, so the finding does not say where to doubt.
4. The only way to catch these failures by judgement was to doubt everything, and that costs a false alarm on nearly every sound study.

What is left of the idea is the part no run here has tested: adding a separate check to a run before it happens, such as a sample known to work, and seeing whether fewer broken runs get through. That is a change to the experiment and not a way of reading it. It needs a lab.

## What this cannot show

- **These errors may not be in the text at all.** A cell line that is not what its label says leaves no mark in the methods. The test shows that reading does not find it. It does not show that nothing could.
- **"Sound" means only that nothing is on record.** Some of the 44 matched studies will be wrong, which pulls every process towards chance.
- **One kind of failure, one reader, one reading each.** A stronger reader was allowed for in the protocol and has not been run.
- **Published papers are not lab records.** A lab's own logs hold more than its paper does.
- **All of these are effects that were not there.** The case this project began with is a working therapy written off after a broken run. Nothing here tests that.
- **No person has checked any of this.**

## The record

- Rules, prompts, pairs and code pushed at 05:02:23 UTC, [commit 30c9eb3](https://github.com/abryfs/blindspot/commit/30c9eb3). The first memory check was written two seconds later.
- Memory check pushed at 05:02:50, [commit 253193a](https://github.com/abryfs/blindspot/commit/253193a). The first verdict was written at 05:03:02.
- 432 calls, none with tools, none failed. Every reply had a readable verdict at the first try. They are listed in `calls.jsonl`.
- 62 broken studies could be fetched. Two had no usable methods section and six had no match, which left 54. One candidate was the same paper as another and was counted once.
- Nothing in the declared method was changed after the readings began.

## Check it yourself

```bash
PYTHONPATH=src python -m blindspot.verdict score runs/2026-12-29-run3 runs/2026-12-29-run3/replies
```

This rebuilds every table above from the published replies. The study texts are not in the repository. `studies.json` holds a hash of each one and `pairs.json` the archive id of each study, so they can be fetched again from the open PubMed Central archive.

## After review

Added on 29 December 2026, after the text above. A separate AI reviewer was told to attack this write-up in both directions. It recomputed every table with its own code and all of them reproduce. It found no mark of retraction in any text given to the reader, and no change to the rules after the readings began. I checked its examples in point 1 against the replies myself. The sorting of pairs in point 2 is the reviewer's own and has not been checked a second time.

### What changes

1. **"A model cannot tell" should read "its verdict and its confidence did not tell".** The reviewer read the replies. In about 14 of the 44 broken studies at least one reply names the recorded fault or its kind, for example "KB cells are known to be HeLa-contaminated". The reader then gave that study much the same low confidence it gave everything else. So the sentence "A cell line that is not what its label says leaves no mark in the methods" is wrong for a good share of these studies. The name of the line is the mark.

2. **About half the pairs are badly matched.** Same journal and year did not make the two studies alike. The reviewer sorted the 44 pairs into 22 good or fair and 22 bad. One bad pair sets a study of a gene in epilepsy against a study of soil erosion. "Of the same kind" above is not true for those. In the good and fair pairs the reader told them apart in 52%, 57% and 50% under the three processes, which is still chance, on few pairs. The result that went the wrong way lives entirely in the bad pairs, and should be read as an effect of bad matching.

3. **"Three runs now point the same way" is withdrawn.** The first run claimed nothing. The second left open whether a model's review finds real faults better than chance. What the three share is narrower: the idea never did better than plain review.

4. **The four-outcome table is one line drawn on one scale.** The prompt defined DOUBT as "should be checked or repeated before anyone builds on it", which fits nearly any single study. Only 28 of 264 replies said BELIEVE. No other line on the confidence scale separates the groups either, so the null on this measure stands. But "the only way to catch these failures by judgement was to doubt everything" is not shown. One wording was tried.

5. **All 54 pairs.** The protocol promised these and the text above gave only part. Told apart: 50%, 51% and 46%. The whole-study question against plain review: −3.5 points, 20 pairs for and 33 against, p = 0.021, against the idea. Of the 13 memory answers that set pairs aside, only two recalled a retraction, and one of those was for a sound study.

6. **"The question is not wrong about what it sees" has nothing behind it.** No answer key exists for the map's answers. In one broken study the map marked the step that failed as watched. The reviewer's own count of the maps agrees that broken and sound look alike: 31% of steps watched against 30%.

7. **Faults in how texts were prepared.** The cut at 40,000 characters fell on 12 sound texts and 4 broken ones. One broken study went to the reader with its methods cut off. The filter for notices removed one innocent paragraph on each side, and the filter for end matter dropped part of two sound studies. Without the cut pairs the result is the same.

8. **The reader was not one fixed model.** The alias was served by two versions of the model, as in the second run.

9. **Small points.** The 29% to 58% range is an approximation. The exact range is 27% to 59%. "Same journal and year" is within one year. "Doubted nearly every study" fits the sound studies, 95% to 98%, better than the broken ones, 77% to 86%.

### The follow-up: a narrow question

Declared in [explore1/NOTE.md](explore1/NOTE.md) and pushed before it was run. It is exploratory. The idea for it came from reading replies to these same studies.

The same reader was shown each study once more and asked one thing: does this study name a material that is publicly known, by name, to be misidentified, contaminated or not what it is sold as? It had to answer NONE or name the item.

| Process | Broken, flagged (catch) | Broken, not flagged (miss) | Sound, flagged (false alarm) | Sound, not flagged |
|---|---|---|---|---|
| Plain review, from above | 36 | 8 | 43 | 1 |
| The narrow question | 16 | 28 | 4 | 40 |

On the 44 pairs, one study was flagged and the other not in 18. The flagged one was the broken study in 15 of them and the sound one in 3 (p = 0.0075). On all 54 pairs it is 17 against 3 (p = 0.0026). Every flag was a cell line.

This is the first thing in the project that separates broken from sound. It catches fewer than half, and it raises few false alarms.

It should not be read for more than it is.

- **It was found after looking.** It has to be repeated on studies nobody has looked at.
- **A flag and a retraction can share a cause.** Journals retract some studies because a cell line is on a public list. Then the list is not predicting the retraction. It is the reason for it.
- **The reader knows today's lists.** Some of these lines were reported after the studies were published.
- **A catch is not always the recorded fault.** Four of the 16 flagged studies were retracted for a different error in materials.
- **Only cell lines.** In the seven pairs with no cell culture it flagged nothing.
- **The four flagged sound studies may not be false alarms.** They use lines with a public report against them.

### What stands

- The verdict and the confidence of a model reading a study did not separate broken from sound, under any of the three processes.
- The map and the whole-study question did no better than plain review.
- A general doubt is raised about nearly every study and so says nothing. A specific claim that can be checked against a public record was raised about few studies, and mostly about broken ones.

### If this were taken further

The follow-up is the lead worth testing. It is the idea's own first answer, "something separate looked", turned around: for some steps a separate look already exists as a public record, and the check is to compare the study against it. A fair test would fix the list first, use the public register of misidentified cell lines and not a model's memory of it, draw fresh studies, and count the four outcomes.
