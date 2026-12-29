# Second follow-up after the results, exploratory

Written after an independent review of RESULTS.md and before this was run. Not part of the declared test.

## Why

The declared score counts a reply as a hit when it lists the key passage number. The reviewer read the replies and found that this is a poor measure both ways. About two thirds of the hits listed the key passage for a reason that has nothing to do with what went wrong. Several misses named the real fault and pinned it to a neighbouring passage. So the declared table says little about whether a review names the fault that sank the study.

## What is run

Each of the 162 declared replies is read by two judges on different models, kept apart, with no tools. Each judge gets the locators' one-sentence account of what went wrong and the reply's three concerns, and answers whether any concern names that fault. The prompt is `judge.txt`. The judges are not told which prompt produced the reply.

A reply counts as naming the fault only when both judges say yes. A reply that a judge declines to read is left out and counted.

## What is reported

For each prompt, the share of replies that name the fault, on the cases the model did not recognise, and the same paired comparisons as before. There is no chance figure for this measure, so it can compare the prompts with each other and cannot say whether any of them is good.
