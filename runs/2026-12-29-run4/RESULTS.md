# Fourth run: what the check did

29 December 2026. The rules are in [PROTOCOL.md](PROTOCOL.md). They were pushed at 05:42 UTC and the pairs at 06:00:36 UTC. The check was first run on a fresh study at 06:00:49 UTC.

## Read this first

An independent review followed the first version of this page. Every number reproduced and the rules were shown to have been fixed first. But the review found that the pairs are not alike enough, so **the direction of the result holds and its size is overstated**. Three of my first sentences are withdrawn. The corrections, and one follow-up run that the review called for, are under "After review" below.

## The result

The check is plain code. It looks in a study's text for the name of a cell line that a public register listed as misidentified before the study was published. It is not told which studies were retracted and no model takes part.

62 fresh pairs. In each pair one study was later retracted with a cell-line reason on record, and the other is a study from the same journal and year with nothing on record.

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| **No process** (believe everything) | 0 | 62 | 0 | 62 |
| **Plain review by a model** | 59 | 3 | 53 | 9 |
| **The check** | 27 | 35 | 7 | 55 |

Catch and miss are counted on the 62 retracted studies. False alarm and right are counted on the 62 matched ones.

- **The check passed the test set beforehand.** In 20 pairs exactly one study was flagged. It was the retracted one all 20 times (by an exact sign test, the chance of a split that uneven if a flag fell on either study equally often is below 0.00001). In the other 7 flagged pairs both studies were flagged.
- **Against no process:** 27 of the 62 retracted studies named a line that was already on the public list when they were published. So did 7 of the 62 matched studies.
- **Against plain review:** the model doubted 59 of the retracted studies, but it also doubted 53 of the matched ones. A reviewer that doubts nearly everything gives no usable signal. It did lean the right way this time (in the 6 pairs where it doubted only one study, it was the retracted one, p = 0.03), and it may have remembered some retractions, since no memory check was made.

## How far this is from the made-up example

The example on the page assumes a check catches a fault at its step 95 times in 100 and raises a false alarm 1 time in 100. Measured here, for the one kind of fault the check covers: 44 in 100 and 11 in 100.

So the example was too generous. These two pairs of numbers are also not the same kind of thing, as the review explains below. The misses show part of where the gap comes from.

- **10 of the 35 misses** name a listed line, but the study was published before the list was. Without the year rule the count is 37 catches and the same 7 false alarms.
- **25 of the 35 misses** name no line on either list. I have not shown why. The lists are from 2017, and three of the 25 studies used no cell line at all.

## What it suggests

In the third run the model was asked for a general judgement and it doubted almost everything. Here a narrow question with a checkable answer gave a signal. The follow-up under "After review" shows the narrow question matters more than who answers it.

## Group B

Group B is 43 fresh pairs where the study was retracted for some other stated error, with no cell-line reason on record. Its pairs were pushed at 06:29 UTC and the check was run on them once, after that.

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| The check, group B | 5 | 38 | 3 | 40 |

In 5 pairs only the retracted study was flagged and in 3 only the matched one. That is no better than chance (p = 0.73), as expected. The check knows about one kind of fault and says nothing about the others.

Group B is also a second yardstick for group A. These are retracted studies on cells and cancer from the same years, and 5 of 43 name a listed line (12 in 100). In group A it was 27 of 62 (44 in 100). This comparison was not set beforehand.

## The other counts set beforehand

| | Pairs | Catch | False alarm | Only the retracted one flagged | Only the matched one |
|---|---|---|---|---|---|
| Group A, year rule (the main result) | 62 | 27 | 7 | 20 | 0 |
| Group A, any year | 62 | 37 | 7 | 30 | 0 |
| Group A, stricter filter | 11 | 4 | 2 | 2 | 0 |
| Group A, wider rule | 51 | 23 | 5 | 18 | 0 |
| Group B, year rule | 43 | 5 | 3 | 5 | 3 |
| Group B, any year | 43 | 5 | 3 | 5 | 3 |
| Third run's 44 pairs, not fresh | 44 | 11 | 3 | 10 | 2 |

The last row is the trial on which three of the matching rules were chosen. It is not a result.

## After review

A separate AI reviewer recounted everything with its own code and attacked the conclusions.

**What held.** All the counts in both tables. The rules, the list and the pairs were pushed before the check ran and nothing changed afterwards. No matched study is in the retraction database. No text sent to the model's review carried a sign of retraction.

**What did not.**

1. **The pairs are not alike.** Same journal, year and four crude tests did not make them so. 52 of the retracted studies come from institutions in China against 27 of the matched ones. 33 are on gastric or liver cancer against 5. About a dozen matched studies do not use cell lines in any real way. The second list is a list of lines established in China, and 17 of the 27 catches rest on it. So part of the gap is the pairing. In the fairest subset the reviewer could build (both studies from China, the matched one really using cell lines) there are 17 pairs: 8 catches, 4 false alarms, and 4 pairs to 0 where only one study was flagged, which is too few to pass a test (p = 0.125). In no subset was the matched study flagged alone.
2. **A catch is "names a listed line", not "a broken result stopped".** My first version said 27 studies "would have been stopped" at a "price" of 7. No cell test was run and nobody tied the listed line to the retraction. Those words are withdrawn.
3. **"The gain is real" was not measured.** Half the studies in this sample are retracted. In ordinary reading nearly every flag would land on a study that was never retracted. Whether such a study is affected is a fair question, and this test does not answer it.
4. **51 of the 62 retractions carry other reasons too,** such as images, data or signs of a paper mill. In the 11 pairs without them the count is 4 catches and 2 false alarms.
5. **One catch breaks the year rule.** For `r36942` the code used the year of the printed issue, 2018. The study first appeared in September 2017. By the stated rule it is a miss: 26 catches, and 19 pairs to 0.
6. **Not every flag is a real use.** "OE cells" means cells that over-express a gene, "FL cells" cells with a full-length gene, and "clone 16" was an antibody. Two catches only cite a listed line from other work. Real uses are 24 of the 27 catches and 4 of the 7 false alarms. The 4 matched studies that really used a listed line may be affected just as the retracted ones are.
7. **Three group A studies used no cell line** (bacteria, plants, a registry method). No list of cell lines could catch them.
8. **The text is the current archive copy,** not the text as first published. Notice sentences were filtered out, and the reviewer found that turning the filter off changes no match.
9. **"A harness more than a different model" was not tested,** and it is withdrawn. The check was built for cell lines and the model's review was a general one. The follow-up below is the fair comparison.
10. Smaller points. The model's review was weak but not empty: it gave the retracted study the lower confidence in 33 pairs and the higher in 17. The `sonnet` alias was answered by two model versions. The protocol says `pairs.json` where the file is `pairs-A.json`. The script that counts the review was written after its replies came in, though the rule it applies was set before.

### Follow-up: the model with the narrow question

Declared in [explore1/NOTE.md](explore1/NOTE.md) before it was run. The same model was given each of the 124 studies with the narrow question from the third run: does this study name a material publicly known to be misidentified or contaminated?

| On the same 62 pairs | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| The model, general review | 59 | 3 | 53 | 9 |
| The model, narrow question | 52 | 10 | 11 | 51 |
| The code check | 27 | 35 | 7 | 55 |

- **The narrow question is what works.** Asked of the model it caught 52 and raised 11 false alarms. In 43 pairs it flagged only one study, and 42 times that was the retracted one.
- **The model caught about twice what the code did.** It knows more lines than two lists from 2017 hold, and it reads a name written in any form. It flagged all 4 matched studies that really used a listed line and none of the 3 false matches on ordinary words.
- **The model's count is not clean.** It is not held to the year rule, so it used reports that came out after a study was published. One of its flags says outright that the study was retracted, so it remembered at least one of these papers. It may have remembered more. The code check has neither fault, which is what it was built for.
- **The next test follows from this.** Let the model name the materials, and let code look each name up in a current, dated register and apply the year rule. That would keep memory out of the decision and still use the model's reading. It has not been run.

### The formula, from these counts

Each process comes down to two numbers: of 100 broken results how many it flags, and of 100 sound results how many it flags.

| | Flags, of 100 broken | Flags, of 100 sound | Times more often on a broken one |
|---|---|---|---|
| The model, general review | 95 | 85 | 1.1 |
| The code check | 44 | 11 | 3.9 |
| The model, narrow question | 84 | 18 | 4.7 |

- Broken results that get through = the share of results that are broken × (1 − the first number).
- Reruns wasted = the share that are sound × the second number.
- When the two numbers are about equal the process tells nothing, however much it catches.

The made-up example on the page assumed 95 and 1. With 44 and 11 in their place the same example goes from 20% of working therapies written off to 15%, where the assumed numbers gave 16% to 4%.

These numbers are rough for the reasons above: one kind of fault, pairs that are not alike, and a sample that is half retracted by design. The share of results that are broken in a working lab is not known.

One more weakness found while writing this: the word search does not know some unusual hyphen characters. Two retracted studies name listed lines that it missed for that reason. The count is left as it was run.

## What this does not show

- **It is partly circular.** A study retracted over its cell lines was often retracted because the line is on a register like this one. The result shows that the warning was on public record before 27 of these studies were published, and that a simple check with no knowledge of the outcome would have raised it. It does not show the check finds faults nobody knew of.
- **A catch is counted when any listed line is named.** Nobody checked that it is the line the retraction was about.
- **Cell lines only.** Nothing here covers reagents, animals, instruments or software.
- **Published write-ups, not a running lab.** The value of adding a check inside a run, in results saved or time lost, is still not measured.
- **62 pairs in group A and 43 in group B.** Five retracted studies in group A and 17 in group B had no match and were left out. 93 candidates could not be fetched at all, mostly because their journals are not in the open archive.
- **"Nothing on record" is not "sound".**

## Files

- `results.json`: every study, every match and the counts. `rival.json`: the plain review's verdicts. `replies/`: the 124 review texts. `calls.jsonl`: the log of those calls.
- `pairs-A.json`, `pairs-B.json`: the pairs and every study turned down. `broken.json`, `not_fetched.json`: the fresh studies.
- `old_pairs.json`: the trial on the third run's pairs.
- `explore1/`: the follow-up with the narrow question, its replies and counts.
- `tools/`: the code that found the pairs and made the counts.

The 124 review calls cost $15.03 and the 124 follow-up calls $7.52. The check itself cost nothing to run.
