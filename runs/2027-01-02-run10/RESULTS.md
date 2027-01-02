# Tenth run: results

The rules are in [PROTOCOL.md](PROTOCOL.md). They were pushed as final before any counted rig was made. Three review rounds by six independent readers and three small try-outs came first. The score was run once. An independent recount and a bench read came after.

## Read this first

A result comes back flat, with every reading in range. Did the idea fail, or did the run?

This run gives that flat result a verdict. A model adds checks to a rig: what to read, at which step, and how far off is allowed. If a check is out of range, the verdict is "the run failed". If the result is flat and every check is clean, the verdict is "the idea failed".

It asked two things, on 30 new rigs written as small programs.

1. Are checks written by a model after a few practice runs better than checks from a fixed rule given the same practice runs?
2. Are they better than checks from asking the model plainly?

**Both came out "clear improvement", by the rule fixed beforehand.** The recount reproduced every number.

Two limits matter as much as the result. A fixed rule with no model, given about two and a half times the practice runs, did as well as the process. And the sheet listed every thing that could be off; the model chose among them and set limits. It did not have to think of them.

## The four outcomes

The 30 rigs hold 1,060 things that can be off. A machine ran each one off, too high and too low, at 81 sizes. It kept the runs in which no reading of the rig shows the fault.

- **2,725 spoiled runs:** a real effect reads flat. Without a check, each is read as "the idea failed".
- **94,364 sound runs:** the fault is harmless. Less than a quarter of the effect is lost. A check should let these pass.

| | Spoiled, stopped (catch) | Spoiled, let through (miss) | Sound, stopped (false alarm) | Sound, let through (right) |
|---|---|---|---|---|
| No checks | 0 | 2,725 | 0 | 94,364 |
| A fixed rule, no practice runs | 552 | 2,173 | 8,877 | 85,487 |
| A fixed rule, same practice runs as the process | 1,473 | 1,252 | 5,373 | 88,991 |
| Asking plainly | 2,080 | 645 | 6,769 | 87,595 |
| **The process: practice runs, then checks** | 2,250 | 475 | 4,486 | 89,878 |
| A strong set found by search (it knows the answer) | 2,557 | 168 | 451 | 93,913 |

The score takes each rig on its own and then the mean over the 30.

| | Spoiled runs caught | Sound runs stopped | Balance |
|---|---|---|---|
| No checks | 0% | 0% | 0 |
| A fixed rule, no practice runs | 20% | 9.4% | 0.10 |
| A fixed rule, same practice runs | 64% | 5.8% | 0.58 |
| Asking plainly | 78% | 7.7% | 0.70 |
| A fixed rule, a run both ways for every thing | 80% | 1.7% | 0.78 |
| **The process** | 84% | 5.0% | 0.79 |
| A strong set found by search | 96% | 0.4% | 0.96 |

Balance is caught less stopped. No checks, and checks that stop everything, both give 0.

## The two claims

| Claim | Gain in balance | Rigs higher | Rigs lower | By luck | Rough range | Verdict |
|---|---|---|---|---|---|---|
| 1. The process against the fixed rule with the same practice runs | 0.21 | 26 | 4 | 4 in 10,000 | 0.12 to 0.29 | clear improvement |
| 2. The process against asking plainly | 0.09 | 24 | 6 | 2 in 10,000 | 0.05 to 0.13 | clear improvement |

Claim 1 had to hold under two answer keys. It did: with a result below "no treatment" counted as flat, the gain is 0.22, again 26 rigs to 4.

## The limit on claim 1

A fixed rule given a practice run both ways for every thing scored 0.78 against the process's 0.79. The process was higher in 15 rigs and lower in 15. That rule used about 63 runs a rig. The process used about 24.

So the claim is this: at the same number of practice runs, a model places them and reads them better than the fixed rule does. It is not that a model is needed. With enough runs, a rule with no model does as well, and it stops fewer sound runs (1.7% against 5.0%).

## Said beforehand, and how it came out

- **What was expected.** The process 0.8 to 0.9, asking plainly 0.65 to 0.8, the rule with the same runs about 0.63. Neither claim was sure. It came out 0.79, 0.70 and 0.58.
- **The other readings.** Both claims are clear improvements under every one: spoiled counted from a quarter of the effect lost (gains 0.32 and 0.08); every moment a case of its own (0.24 and 0.09); only sizes up to 30 small errors (0.22 and 0.08); no charge for too-tight checks (0.22 and 0.09).
- **With the three rigs that help most left out:** both still clear (luck 28 and 15 in 10,000).
- **Each arm's first reply alone:** the process 0.79, asking plainly 0.66. Both claims clear.
- **Where the gain over the rule comes from.** With the rule's limits in place of its own, the process scores 0.75, still a clear improvement on the rule. Most of the gain is in which things it checks.
- **When a check is taken.** Moving every check to the last step changed the process's score from 0.79 to 0.80. On these rigs the moment hardly matters.
- **Asking plainly against the rule with practice runs:** clear improvement (0.70 against 0.58, 19 rigs to 11), though not with the best three rigs left out.
- **Lines that could not be read:** none, in 180 replies and 1,423 checks. No check fell outside the budget.
- **Rigs.** Five kinds were replaced by spares: the world-maker declined two, two came out with every step blind, and one had fewer than ten faults that spoil the run in silence. One rig was sent back once.

## What the recount found

A second reader rebuilt the machine, the score, the reply parser, the rule and the luck test with its own code.

- **8,144 numbers compared, none different.** Re-running the score reproduced the results file byte for byte.
- **Claim 1** holds with the best five rigs left out (luck 1 in 100) and stops being clear with the best eight left out. The best five carry 48% of the gain.
- **Claim 2** holds with the best five left out (luck 6 in 1,000). The best five carry 53% of the gain.
- **Why the rule loses.** It misses 36% of spoiled cases. In a third of those, no practice run reached the thing. In another third, its one run went low and the thing spoils only when high. In most of the rest, its run was so large that a reading showed the fault, while smaller faults spoil in silence. The process's practice runs had a median size of 17 small errors, against the rule's 100.
- **The gain over asking plainly** is about 70% in catching more and 30% in stopping fewer sound runs. The process checked 76% of the things it tried that showed a silent loss, and 12% of those that showed none.
- **On the 25 rigs kept at first try,** both claims hold (gains 0.20 and 0.08).
- **46% of spoiled cases are above 30 small errors.** Both claims hold on the smaller ones alone.
- **The charge for too-tight checks** is 1.4 points of "sound runs stopped", more than the try-outs suggested.
- **Replies vary.** On one rig the process's three replies scored −0.01, 0.71 and 0.32.

## What the bench read found

A third reader, reading as a bench scientist and not told which arm or rule a check came from, sorted all 639 different checks (a thing and a step) into ones a lab could take at that step and ones it could not. This read is a model's and decides nothing.

- **231 of the 639 were sorted "could not be taken", and 3 "unsure".** The commonest reasons: the thing is a condition or timing of an earlier step that has passed; an amount dispensed earlier and now mixed in; something inside a sealed or running instrument; the sample's own hidden state.
- **About a quarter of the model's checks** were of that kind: 24% asking plainly, 23% for the process. Of the two rules' checks, about half were. The rules put every check at the last step, where an earlier amount or timing can no longer be read.
- **With those checks dropped,** the process catches 64% of spoiled runs and stops 4.0% of sound ones (balance 0.60). Asking plainly: 58% and 6.2% (0.52). The rule with the same runs: 30% and 3.2% (0.27). The rule with a run both ways: 36% and 1.1% (0.35).
- **Both claims still read "clear improvement"** under both answer keys, each with 25 rigs higher and 5 lower.
- **The rule with a run both ways no longer matches the process** on this reading (21 rigs to 9). That is mostly because it checks at the last step. A rule that checked each thing at its own step was not tried.

So the headline numbers are an upper bound. In code a check reads anything. At a bench, about a quarter of these checks have no reading to take.

## The founder's case

Reported on its own, never among the 30. A rig shaped like the published run, made by hand: a zero set at bregma, a hold while the animal is prepared, a move to the target, a dose, a readout three weeks later. Four things in it come from the published account. The rest is assumed and listed in the rules.

**With the hand shift named on the sheet**

| | Spoiled runs caught | Sound runs stopped |
|---|---|---|
| No checks | 0% | 0% |
| The fixed rule, same practice runs | 67% | 0% |
| Asking plainly | 86% | 27% |
| The process | 86% | 19% |
| The most any checks could catch | 86% | 0% |

- Both ways of asking caught every spoiled run that a check could catch. The rest are a bent needle, which nothing can look at.
- Both set limits at 0.15 to 0.2 mm, before the needle is lowered. The effect is lost from 0.3 mm. So they also stopped harmless shifts.
- The rule's limit of 0.5 mm stopped no sound run. It missed shifts between 0.3 and 0.5 mm and a low readout gain.
- This rig has six things that can be checked and six checks, so it tests only how wide each limit is set.

**With nothing named on the sheet.** The model was asked ten times what could hide a real effect and what check to add. By the rule of words fixed beforehand, 7 replies named something shifting during the hold and 9 said to look at the zero again. The bench reader, reading the same ten replies as a person and not told the rule's count, counted 5 and 6. None of the ten named a hand adjustment of the stage; two said the stage slipped or shifted.

## What this shows

- **Checks with limits give a flat result a verdict.** With no checks, all 2,725 spoiled runs read "the idea failed". With the process's checks, 2,250 of them read "the run failed".
- **The verdict costs sound runs.** The process stopped about two sound runs for each spoiled run it caught. Whether that is a good trade depends on what a wasted run costs against a good idea written off. This test does not price that.
- **Practice runs help, and a model uses them better than a fixed rule at the same number of runs.**
- **With enough runs, no model is needed** to choose the things and set the limits, on a sheet that lists every thing.

## What this does not show

- **Whether checks beat a positive control** run alongside the experiment. That is a lab's usual first answer, and no rig here has one.
- **How often "the idea failed" would be right.** Every run here has a treatment that works. No failed idea is ever run.
- **Whether a model can find a fault nobody listed.** That was the founder's case. The sheet here lists every thing that can be off.
- **Whether a lab could take these checks.** In code a check reads any thing exactly, at any step. The bench read suggests about a quarter could not be taken.
- **Anything about a real lab's rig,** or about how often runs fail.

## Kept apart

The rigs were written by one model (`opus`) and the checks by another (`sonnet`), in separate calls with no tools and no memory. Both come from one maker. The answer comes from running code. No model judges. The bench read is a model's and decides nothing.

## Cost

The counted run: 38 calls to the world-maker ($13.52) and 270 to the mapper ($11.30). The founder's case: 19 calls ($0.50). The three try-outs before it: 325 calls ($14.32). No call used a tool.

## Files

- `rigs/counted/`, with `log.json` for what was sent back or replaced
- `sheets/counted/`, `keys/counted/`
- `replies/counted/`: every reply and every practice run
- `results-counted.json`: the score
- `replies/founder/`, `results-founder.json`, `replies/founder-unnamed-counted/`, `results-founder-unnamed-counted.json`
- `results-bench-read.json`, `bench-read.json`, `tools/bench10.py`
- `calls-counted.jsonl`, `calls-founder.jsonl`: every call, with its cost
