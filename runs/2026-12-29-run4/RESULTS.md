# Fourth run: what the check did

29 December 2026. The rules are in [PROTOCOL.md](PROTOCOL.md). They were pushed at 05:42 UTC and the pairs at 06:00:36 UTC. The check was first run on a fresh study at 06:00:49 UTC.

## The result

The check is plain code. It looks in a study's text for the name of a cell line that a public register listed as misidentified before the study was published. It is not told which studies were retracted and no model takes part.

62 fresh pairs. In each pair one study was later retracted with a cell-line reason on record, and the other is a study from the same journal and year with nothing on record.

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| **No process** (believe everything) | 0 | 62 | 0 | 62 |
| **Plain review by a model** | 59 | 3 | 53 | 9 |
| **The check** | 27 | 35 | 7 | 55 |

Catch and miss are counted on the 62 retracted studies. False alarm and right are counted on the 62 matched ones.

- **The check passed the test set beforehand.** In 20 pairs exactly one study was flagged. It was the retracted one all 20 times (exact sign test, p below 0.00001). In the other 7 flagged pairs both studies were flagged.
- **Against no process:** 27 of the 62 retracted studies would have been stopped for a cell test before anyone built on them. The price is 7 of 62 matched studies sent for the same test.
- **Against plain review:** the model doubted 59 of the retracted studies, but it also doubted 53 of the matched ones. A reviewer that doubts nearly everything gives no usable signal. It did lean the right way this time (in the 6 pairs where it doubted only one study, it was the retracted one, p = 0.03), and it may have remembered some retractions, since no memory check was made.

## How far this is from the made-up example

The example on the page assumes a check catches a fault at its step 95 times in 100 and raises a false alarm 1 time in 100. Measured here, for the one kind of fault the check covers: 44 in 100 and 11 in 100.

So the example was too generous. The gain is real and it is smaller. The misses show where the gap comes from.

- **10 of the 35 misses** name a listed line, but the study was published before the list was. Without the year rule the count is 37 catches and the same 7 false alarms.
- **25 of the 35 misses** name no line on either list. The lists are from 2017 and the newer register could not be reached from here. Some of these faults may also be of a kind no register holds, such as a mix-up inside one lab.

## What it suggests about how to build the agent

In the third run the model was asked to judge, and it doubted almost everything. Here the model was taken out of the decision. The step that decides is a lookup in a record that someone else made. That is the question "How do you know that happened?" answered by "something separate looked".

That points to a harness more than to a different model: let the agent find what a result depends on, and let an outside record or instrument decide each item where one exists. Where none exists, the item stays a blind spot and is reported as one.

## Group B

Not yet run. The matched studies for group B are still being found.

## What the flags were

Read after the count, by looking at the words around each match. This is my reading and it changes none of the counts above.

- Most flags are real uses of a listed line, mostly gastric and liver cancer lines from the second list (SGC-7901, SMMC-7721, MGC-803, BGC-823).
- A few are false matches on ordinary words. "OE cells" means cells that over-express a gene, "FL cells" cells with a full-length gene, and "clone 16" was an antibody clone. These account for about 2 of the 27 catches and 3 of the 7 false alarms.
- In about 1 more catch the listed line is only cited from another paper, not used.
- The 4 remaining false alarms are matched studies that really did use a listed line. They may be affected in the same way as the retracted ones. They are still counted as false alarms.

## The other counts set beforehand

| | Pairs | Catch | False alarm | Only the retracted one flagged | Only the matched one |
|---|---|---|---|---|---|
| Group A, year rule (the main result) | 62 | 27 | 7 | 20 | 0 |
| Group A, any year | 62 | 37 | 7 | 30 | 0 |
| Group A, stricter filter | 11 | 4 | 2 | 2 | 0 |
| Group A, wider rule | 51 | 23 | 5 | 18 | 0 |
| Third run's 44 pairs, not fresh | 44 | 11 | 3 | 10 | 2 |

The last row is the trial on which three of the matching rules were chosen. It is not a result.

## What this does not show

- **It is partly circular.** A study retracted over its cell lines was often retracted because the line is on a register like this one. The result shows that the warning was on public record before 27 of these studies were published, and that a simple check with no knowledge of the outcome would have raised it. It does not show the check finds faults nobody knew of.
- **A catch is counted when any listed line is named.** Nobody checked that it is the line the retraction was about.
- **Cell lines only.** Nothing here covers reagents, animals, instruments or software.
- **Published write-ups, not a running lab.** The value of adding a check inside a run, in results saved or time lost, is still not measured.
- **62 pairs.** Five retracted studies had no match and were left out. 93 candidates could not be fetched at all, mostly because their journals are not in the open archive.
- **"Nothing on record" is not "sound".**

## Files

- `results.json`: every study, every match and the counts. `rival.json`: the plain review's verdicts. `replies/`: the 124 review texts. `calls.jsonl`: the log of those calls.
- `pairs-A.json`: the pairs and every study turned down. `broken.json`, `not_fetched.json`: the fresh studies.
- `old_pairs.json`: the trial on the third run's pairs.
- `tools/`: the code that found the pairs and made the counts.

The 124 review calls cost $15.03. The check itself cost nothing to run.
