# Third run: results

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
