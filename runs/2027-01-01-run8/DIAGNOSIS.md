# Eighth run: where it went wrong, and how

Written after the score and the recount. Nothing here changes the score. Every figure comes from running the 30 rigs again and reading all 720 replies by code (`tools/diagnose_facts.py`, `tools/diagnose_join.py`, one line per step in `diagnosis-steps.json`). No model's opinion is used.

## In one paragraph

The count is right. What is wrong is the thing counted. The answer key calls a step blind or watched, yes or no, but what it measures is a matter of degree, and the line was drawn by three numbers nobody justified. A third of all steps sit close to that line. Most of every arm's errors are on those steps. The break is run by the same machine that made the key, so a break tells the model which side of the line one thing falls on. That is real help, and the process is still ahead on the steps far from the line, but the size of the win as run (17 wrong against 52) is partly the process being told where an arbitrary line is.

## Root cause 1. The key draws a hard line through a matter of degree

**Where it entered.** The seventh run's rules, 30 December: "A fault is one true number, off in one direction, by one of 103 sizes from 1 to 100 times its typical small error" and "A step is blind if some fault to a number it owns is unseen." The eighth run took both over unchanged. The brief to the rig-writer leaves two more numbers to the rig-writer: the "typical small error" of each thing, which is the unit every size is counted in, and the flat line.

**What that makes.** One fault, of one size, in one direction, is enough to call a whole step blind. Whether that fault exists depends on the cap of 100, on the unit, and on the flat line.

| Measured on the 30 counted rigs | |
|---|---|
| Blind steps | 110 |
| Smallest fault that goes unseen, median | 18 times the small error |
| Blind at 10 times the small error or less | 23 of 110 |
| Blind at 3 times or less | 1 of 110 |
| Blind only at 30 times or more | 28 of 110 |
| Blind only through a stretch of sizes under a tenth of the range | 17 of 110 |
| Watched steps where a fault takes half or more of the gap between the clean result and the flat line, with every reading in range | 44 of 129 |
| Clean result over the flat line, by rig | from 1.4 to 4.1 |

So 34 blind steps are only just blind (at 30 times or more, or through a narrow stretch), and 44 watched steps are only just watched. That is 78 of 239 steps close to the line.

**How the errors follow from it.**

| | Steps | Asking plainly, wrong | The process, wrong |
|---|---|---|---|
| Close to the line | 78 | 29 (13 misses, 16 false alarms) | 12 (10 misses, 2 false alarms) |
| Far from the line | 161 | 23 (7 misses, 16 false alarms) | 5 (2 misses, 3 false alarms) |

Misses rise with the size a fault must reach before it goes unseen:

| Smallest unseen fault | Blind steps | Missed by plain asking | Missed by the process |
|---|---|---|---|
| Under 10 times | 23 | 1 | 0 |
| 10 to 30 times | 59 | 8 | 4 |
| 30 to 70 times | 20 | 7 | 5 |
| 70 to 100 times | 8 | 4 | 3 |

Ten of the process's 12 misses are on steps that are only just blind.

**What moving the line does**, with the same replies. This is not a rerun: under another line the breaks would have reported differently.

| The line | Blind steps | Plain, wrong | The process, wrong |
|---|---|---|---|
| As run | 110 | 52 | 17 |
| Blind only if unseen at 50 times or less | 100 | 50 | 17 |
| Blind only if unseen at 30 times or less | 82 | 58 | 29 |
| Blind if a silent fault takes 80% of the gap | 131 | 57 | 36 |
| Blind if a silent fault takes half the gap | 154 | 64 | 57 |

## Root cause 2. The break reads from the machine that made the key

**Where it entered.** `lab.sweep`, which runs a break, and `cr.breaks`, which makes the key, use the same sizes, the same flat line and the same readings. The fourth review checked that the two agree on every thing and we took that as a good sign. It is also the problem: a break on a thing is the key's own answer for that thing.

**What that makes.** When a break hit, the reply said BLIND 197 times in 197. Against plain asking, the process is "the model, plus part of the key". That is why most of the gain is on the line's exact position, which a sheet cannot give and the key's own machine can. The fair rivals are the ones that also had breaks: one break a step, and the model's own breaks with no reasoning.

## Root cause 3. One clean break clears a whole step

A reply's breaks at a step covered a quarter of the step's things (median). What the reply then said, counted over all replies of the process:

| The step is | What the breaks at the step showed | Replies | Said BLIND | Same steps with no breaks |
|---|---|---|---|---|
| Blind | A break hit | 197 | 100% | 92% |
| Blind | All clean | 83 | 55% | 64% |
| Blind | No break at the step | 50 | 92% | 90% |
| Watched | All clean | 348 | 6% | 27% |
| Watched | No break at the step | 39 | 3% | 3% |

A clean break on one thing in four moves the mark for the whole step. On watched steps that is right, and it is where the 27 cleared false alarms come from: all 27 had a clean break at the step in at least two replies. On blind steps it looked like the cause of the misses: in 9 of the 12 misses no reply tried the thing that hides the fault, and in the other 3 one reply found it and was outvoted. The mini test below shows that reading was wrong for the misses.

The rules told the mapper that a clean break clears one thing and not its step. It cleared the step anyway.

## Root cause 4. Too few breaks for the things there are

A rig has 38 things (median) and the mapper had as many breaks as steps, 8. Of the 216 things that hide a fault, 99 were tried by any of the three replies. The mapper's breaks landed on a hiding thing 29% of the time. Chance is 18%.

## The causes, checked by a mini test

A diagnosis read off the counts is still a guess about cause. So two of the causes were checked by changing one thing and looking again, on three rigs where the process erred most (15, 24 and 30). On these the process had missed 8 blind steps. The predictions were written down before any call.

| Cause | What was changed | Predicted if the cause is real | Came out |
|---|---|---|---|
| 3. One clean break clears a whole step | Same breaks as before. The deciding call had to judge each thing first, then the steps. | At least 4 of the 8 caught | **1 of 8 caught. Not the cause of the misses.** |
| 4. Too few breaks | Same prompts. Three times the breaks. | Hiding things tried far more often, at most 4 of 8 still missed | **33 of 36 hiding things tried, against 13. 7 of the 8 caught. No false alarm. Confirmed.** |

So root cause 3 was half wrong. A clean break does clear sound steps, and that is where the cleared false alarms come from. It is not why blind steps are missed. Made to judge each thing on its own, the mapper still called the thing that hides the fault "not tried, safe" in 29 of 39 lines. The misses come from believing an untried thing is safe on the sheet's word, which is what asking plainly does too: plain asking missed 6 of the same 8. A break on that thing is what changes the answer.

Root cause 1 was checked by measurement, not by a new run. Scored by degree, the steps that are only just blind hold a third as much silent loss each as the clearly blind ones (0.17 against 0.51 of a thing's worth), and the steps that are only just watched hold eight times as much as the clearly watched ones (0.10 against 0.01). The yes-or-no key calls the first group wholly blind and the second wholly sound.

## Why five reviews did not stop it

- **We saw it and filed it as a limit.** The rules said before the run: "Blind here means a large fault. In the trial no step was blind below about 5 times the small error." That sentence is root cause 1. It was written as a caveat and the definition stayed.
- **Each review fixed a case and left the class.** The first review found 8 of 28 trial steps doubtful. We mended the three ways those arose. The fourth and fifth found two more ways. Nobody, the author included, asked whether a yes-or-no key was the right thing to build.
- **The reviews checked the code against the rules.** None could check the rules against a lab. Tests 6, 7 and 8 each had a fault in the answer key found late. The common cause is that the key has one author, us, and nothing outside it to be wrong against.

## What still stands

On the 161 steps far from the line the process got 5 wrong and asking plainly got 23. Breaks help away from the line too. The direction of the result holds; its size does not carry over to another line.

## What this says to change

1. **Score by degree, not yes or no.** For each step, how much of the effect the worst silent fault removes, and at what size.
2. **Fix the unit and the line in the brief.** A fault size in real units with a stated bound, and a flat line at a stated share of the clean result.
3. **Keep the break apart from the key.** One size, one run, with noise: what a practice run with a deliberate fault would give.
4. **Mark things, not steps,** or give enough breaks to cover a step.
5. **Have someone outside check the key** on a sample of rigs before the run, not after.
