# Fifth run: a second process built on what the first is weak at

Written on 29 December 2026. The calls for the second process had been started on studies already seen, but no reply had been read or counted when this was pushed.

## Why

The first process is the code check of the fourth run: a word search for cell lines on two public lists from 2017. On 62 pairs it caught 27 retracted studies and missed 35. The misses sort into three kinds.

| Why the first process missed it | Studies |
|---|---|
| The line is on the list, but the study is older than the list | 10 |
| A model could name a line that the lists do not hold, or that the word search could not read | 16 |
| Nothing was found by code or by model | 9 |

So 26 of the 35 misses come from one weakness: the record is behind, and a word search cannot read. A model is strong at both. In the fourth run's follow-up it caught 52. But it is weak where the code is strong: it used reports newer than the studies, and at least once it simply remembered a retraction.

## The second process

It takes the model's strength and puts the code's discipline on it.

1. **A model reads the study** and names any material that a public report had already shown to be misidentified or contaminated. For each it must give the year of the earliest report it is sure of. The prompt is `prompts/dated.txt`. One call, no tools, the `sonnet` alias.
2. **Code checks what the model said.** A named item counts only if its name is really written in the study's text, and only if the report's year is earlier than the year the study was published.

The model is told not to use anything it knows about what happened to the study later. The date rule is what enforces that: a retraction comes after publication, so it cannot be a report older than the study.

The code is `src/blindspot/stack.py`. The publication year is the earliest one the article file gives, for both processes and both kinds of study. This also mends the one catch in the fourth run that broke the year rule.

## The two stacked

A study is flagged if either process flags it. What is counted, for each process and for the stack, is the four outcomes: catch, miss, false alarm, right.

The stacking formula, to be filled with the measured numbers:

- catches of the stack = catches of the first + what the second catches among the first's misses
- false alarms of the stack = false alarms of the first + what the second adds among studies the first let through

The second process earns its place if, among studies the first did not flag, it flags retracted ones more often than matched ones.

## The studies

**Seen before, 116 pairs.** The 62 group A pairs of the fourth run and the 54 pairs of the third. Nothing in the prompt or the code will be changed after their replies are read, so the count is not tuned on them. But the second process was designed from the fourth run's results on these same group A studies, so this is not a fresh test.

**Fresh, at most 9.** The open archive holds 9 of the 60 cell-line cases that no earlier run used: old retractions, corrections and expressions of concern. Each gets a matched study by the fourth run's rule with two more tests, because a review found that run's pairs not alike enough: the matched study must agree on whether any author is at an institution in China, and on whether the text says "cell line" at least three times. Nine pairs or fewer cannot pass or fail a test. They are reported as counts.

## What is set now

- On the 62 group A pairs: the four outcomes for the first process, the second, and the stack, with an exact sign test on the pairs where only one study is flagged.
- The same on the 54 pairs of the third run and on the fresh pairs.
- For the second process alone among studies the first let through: how many retracted and how many matched studies it flags.

## What could make this look better than it is

- **The model may still be remembering.** The date rule blocks a flag that rests on the retraction itself. It does not stop a model that knows a study was retracted from looking harder for a reason.
- **The year is the model's own claim.** Nothing here checks that the report exists or is from that year.
- **The pairs of the fourth run are not alike enough,** as its review showed. That inflates every count on them, for both processes.
- **Cell lines, mostly.** The question allows any material, but nearly every public report of this kind is about a cell line.
- **Partly circular,** as in the fourth run: a study retracted over a cell line was often retracted because of such a report.

## Added after the run

Two sentences above are wrong and are left as written. The publication-year rule does not mend the fourth run's r36942, and all the replies were already on disk when this was pushed. See "Corrections" in [RESULTS.md](RESULTS.md).
