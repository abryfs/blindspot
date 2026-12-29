# Fifth run: a second process built on the first one's misses

29 December 2026. The rules are in [PROTOCOL.md](PROTOCOL.md). An independent reviewer then attacked the result, and this page is written after that review.

## Read this first

The first process was the code check of the fourth run. Its misses had one main cause, so a second process was built to be strong exactly there, and the two were stacked. On the 62 pairs of the fourth run the stack caught 45 retracted studies where the first alone caught 27, with 10 false alarms where the first had 7.

That is a recount, not a new test. Every extra catch is a study the same model had already flagged in the fourth run. Only 7 unused pairs could be found, and they are too few to say anything. What this run does give is a clear picture of what each process is weak at, and so what the next one has to be.

## What the first process is weak at

It missed 35 of the 62 retracted studies.

| Why the first process missed it | Studies |
|---|---|
| The line is on its list, but the study is older than the list | 10 |
| A model could name a line the list does not hold, or that the word search could not read | 16 |
| Nothing was found by code or by model | 9 |

So 26 of 35 misses have one cause: the list is old, and a word search cannot read. What it is strong at: it has no memory, and every flag points to a dated public record.

## The second process

A model reads the study and names any material with a public report against it, with the year of the report. Code then keeps an item only if its name is really written in the text and the report is older than the study. A study is flagged if either process flags it.

## The count, on the 62 pairs of the fourth run

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| No process | 0 | 62 | 0 | 62 |
| First process alone (code and two lists) | 27 | 35 | 7 | 55 |
| Second process alone (model names it, code checks it) | 41 | 21 | 6 | 56 |
| **The two stacked** | **45** | **17** | **10** | **52** |

The second process added 18 catches and 3 false alarms to the first. In 37 pairs the stack flagged only one study, and 36 times it was the retracted one.

The code's two rules did real work on the model. Asked the same question in the fourth run with no rules, the model flagged 52 retracted and 11 matched studies. With the rules it is 41 and 6.

## How to read that count

These points come from the review. Each was recounted.

1. **It is a recount.** All 18 added catches are studies the same model had already flagged in the fourth run, and the second process was designed from those answers. So this table cannot show that the second process works on studies it has not met.

2. **A flag follows the cell line, not the result.** About 50 of the 62 retracted studies use one of the flagged lines, and about 12 of the 62 matched ones. Of the studies that use one, 45 of 50 retracted and 9 of 12 matched were flagged. So the gap between the two columns is mostly a gap in which lines the two groups use. The false-alarm number here cannot be carried to other studies.

3. **What the second process adds is the model's own word.** Nothing checked that a report exists or carries the year the model gave.

   | What is counted | Added catches | Added false alarms | Stack: catches | Stack: false alarms |
   |---|---|---|---|---|
   | As run | 18 | 3 | 45 | 10 |
   | Without the HepG2 flags | 12 | 3 | 39 | 10 |
   | Only lines on the public list, the model's year | 6 | 0 | 33 | 7 |
   | Only lines on the public list, the list's year | 1 | 0 | 28 | 7 |

   The model is uneven. It named HepG2 in 8 of the 21 retracted studies that use it and in none of the matched ones. It named U87 in 3 of 7 studies and U251 in none of 6. It gave the same lines the year 2015 in most replies and 2017 in a few.

4. **The order matters.** The second process alone caught 41 with 6 false alarms. Putting the first on top of it adds 4 catches and 4 false alarms, and three of those four false alarms are word-search mistakes already known from the fourth run. 23 of the first's 27 catches are also the second's.

## What the second process is weak at, and what that points to

| | Strong at | Weak at |
|---|---|---|
| First: code and a list | No memory. Every flag points to a dated record | The list is old. A word search cannot read |
| Second: a model names it, code checks name and date | Reads the study. Knows lines the list lacks | The report and the year are its own word, and it is uneven |
| Next, not built | Code looks up each line the model names in a current, dated record | |

The pattern is the same as before: the next process should be strong where the last one is weak. The second process is weak at proof, so the next one is a lookup of what it names. The model reads, and a record decides. The first process already does the deciding half, with a list that stops in 2017. A current record could not be reached from here.

**What both are weak at.** 17 retracted studies got past both. For 5 the model named a line but gave a report that is not older than the study. For 12 neither process named anything, and three of those used no cell line. The model's silence proves little, as the U251 count shows.

## The stacking formula

- Catches of the stack = the first's catches + what the second adds among the first's misses: 27 + 18 = 45.
- False alarms of the stack = the first's false alarms + what the second adds among studies the first let through: 7 + 3 = 10.

This is arithmetic and it holds for any two processes. What it cannot say is how much a new layer will add. Here the two layers overlap heavily, so most of the stack is one layer. A layer is worth adding only for what it catches that the others miss, set against the false alarms only it raises.

## The 54 pairs of the third run

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| First process alone | 11 | 43 | 3 | 51 |
| Second process alone | 16 | 38 | 5 | 49 |
| The two stacked | 18 | 36 | 6 | 48 |

The second process added 7 catches and 3 false alarms here, which is too few to tell from chance. The first process's own rules were chosen on these studies. Without the 10 pairs that run set aside as recognised, the stack has 17 catches and 6 false alarms on 44 pairs.

## The fresh pairs

Nine cell-line cases that no earlier run used are in the open archive. Six of the seven that could be paired are not retractions: they are five expressions of concern and one correction. The pairs were pushed before either process was run on them.

| On 7 fresh pairs | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| First process alone | 2 | 5 | 1 | 6 |
| Second process alone | 3 | 4 | 1 | 6 |
| The two stacked | 4 | 3 | 2 | 5 |

Seven pairs show nothing either way. Two of the matched studies do no cell-line work at all. In the other five pairs there are 2 catches and 2 false alarms.

## Corrections

- The protocol says the publication-year rule mends the one catch of the fourth run that broke the year rule (r36942). It does not. The article file gives only 2018, so the first process still counts it. Its 27 should be 26. The stack's 45 does not change, because the second process flags that study too.
- The protocol says the replies had not been read when the rules were pushed. All 232 replies were already on disk by then, 17 seconds before the push. They were first counted after it. Files cannot prove they were not read. The prompt and the code have not changed since the first commit.
- A two-letter name such as "KB" can never pass the name rule. Mended, the second process alone has 7 false alarms, not 6. The stack does not change.
- The name rule checks that a line is written in the text, not that the study used it.
- A question tried afterwards with code, "does the study say its cells were tested?", was not set beforehand. About nine studies in ten do not say so, retracted and matched alike, so it separates nothing.

## What holds

- Every table above was recounted by the reviewer from the replies and texts.
- No reply mentions a retraction, and no text sent to the model carries a notice.
- The prompt and code are as first committed.
- The stack's 45 survives the r36942 fix and a shift of one year in the dates.

## Files

- `seen/results.json`: every study with what each process flagged and what the code dropped. `seen/replies/`: the 232 replies. `seen/studies.json`: which study is which.
- `prompts/dated.txt`: the second process's question. `src/blindspot/stack.py`: the code that checks it.
- `fresh.json`, `pairs-fresh.json`, `fresh/`: the nine fresh cases, their pairs, replies and counts.
- `calls.jsonl`: the log of the calls. The 232 calls on the studies already seen cost $14.00 and the 14 on the fresh pairs $0.83.
