# Fifth run: two processes stacked

29 December 2026. The rules are in [PROTOCOL.md](PROTOCOL.md), pushed at 06:40 UTC before any reply of the second process was read or counted. Nothing in the prompt or the code was changed afterwards.

## What was built, and why

The first process is the code check of the fourth run. Its misses showed one weakness: its list is old, and a word search cannot read. The second process was built on that. A model reads the study and names any material with a public report against it, with the year of the report. Code then keeps the item only if its name is really in the text and the report is older than the study.

A study is flagged if either process flags it.

## The result on the 62 pairs of the fourth run

These studies had been seen before, so this is not a fresh test. The count is not tuned: the rules were fixed before the replies were read.

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| No process | 0 | 62 | 0 | 62 |
| First process alone (code and two lists) | 27 | 35 | 7 | 55 |
| Second process alone (model names it, code checks it) | 41 | 21 | 6 | 56 |
| **The two stacked** | **45** | **17** | **10** | **52** |

- **The second process earns its place.** Among the studies the first let through, it flagged 18 retracted ones and 3 matched ones. In the pairs where it flagged only one of the two, that was the retracted one 17 times and the matched one twice (p = 0.0007).
- **Stacked, the two catch 45 of 62** where the first alone caught 27. False alarms went from 7 to 10.
- **In 37 pairs the stack flagged only one study. 36 times it was the retracted one.**

## The stacking formula, with the measured numbers

- Catches of the stack = catches of the first + what the second adds among the first's misses: 27 + 18 = 45.
- False alarms of the stack = false alarms of the first + what the second adds among studies the first let through: 7 + 3 = 10.

As two numbers per process, of 100 broken and of 100 sound:

| | Flags, of 100 broken | Flags, of 100 sound |
|---|---|---|
| First process | 44 | 11 |
| Second process, on what the first let through | 51 | 5 |
| The two stacked | 73 | 16 |

Each layer catches a share of what the layer before missed, and each adds some false alarms. So a stack can push misses down a long way, but not to zero for nothing: the false alarms add up too. A new layer is worth adding while it catches clearly more than it wrongly flags.

## The same on the 54 pairs of the third run

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| First process alone | 11 | 43 | 3 | 51 |
| Second process alone | 16 | 38 | 5 | 49 |
| The two stacked | 18 | 36 | 6 | 48 |

Here the second process added 7 catches and 3 false alarms on top of the first, which is too few to tell from chance (p = 0.34). These studies were retracted for errors in materials of many kinds, and most use no listed cell line. The stack still flagged the retracted study alone in 15 pairs and the matched one alone in 3 (p = 0.008).

## The fresh cases

Nine cell-line cases that no earlier run used are in the open archive: one retraction, one correction and seven expressions of concern. Seven could be paired. The pairs were pushed at 06:45 UTC and both processes were run on them once, after that.

| On 7 fresh pairs | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| First process alone | 2 | 5 | 1 | 6 |
| Second process alone | 3 | 4 | 1 | 6 |
| The two stacked | 4 | 3 | 2 | 5 |

Seven pairs cannot pass or fail anything. The stack flagged the case alone in 3 pairs and the matched study alone in 1. That is the same direction as above and no more than that. One of the two false alarms is a false match by the word search ("MDS cell").

## What the stack is still weak at

17 of the 62 retracted studies got past both processes.

| Why | Studies |
|---|---|
| The model named a line, but its report is not older than the study | 5 |
| Nothing was named. Three of these used no cell line at all | 12 |

- **The 5** could not have been caught when they were published. The warning did not exist yet. A check of this kind can only be rerun later, when the record has grown.
- **The 12** have no public record to check against. Whatever went wrong happened inside one lab. Catching these needs the lab's own records, not a published paper and not a public list.

One more thing was tried on these, with code only: does the study say its cells were tested? About nine studies in ten do not say so, retracted and matched alike. So that question separates nothing. It is the same lesson as the third run: a general doubt fits every study, and only a specific claim checked against a separate record gives a signal.

## What this does not show

- **The model may still be remembering.** It named the best-known lines nearly every time they appeared, in retracted and matched studies alike, which is a sign that it flags the line and not the retraction. But for one line, HepG2, it named it in 8 of the 21 retracted studies that use it. That unevenness is not explained.
- **The year is the model's own claim.** Nothing here checks that the report exists or carries that year.
- **The pairs are not alike enough.** The retracted studies use these lines far more often than the matched ones do. One listed line appears in 15 retracted texts and 1 matched text. So the false-alarm numbers are measured on studies that mostly had nothing to flag. Among ordinary studies that do use a flagged line, every one would be flagged, and this test cannot say how many of those are broken.
- **A flag means "names a material with a public report against it".** It does not mean a broken result was stopped.
- **Mostly cell lines, partly circular,** as in the fourth run.
- **Not a fresh test.** The fresh cases are too few to stand in for one.

## Files

- `seen/results.json`: every study with what each process flagged and what the code dropped. `seen/replies/`: the 232 replies. `seen/studies.json`: which study is which.
- `prompts/dated.txt`: the second process's question. `src/blindspot/stack.py`: the code that checks it.
- `fresh.json`, `pairs-fresh.json`, `fresh/`: the nine fresh cases, their pairs, replies and counts.
- `calls.jsonl`: the log of the calls. The 232 calls on the studies already seen cost $14.00 and the 14 on the fresh pairs $0.83.
