# Tenth run: the rules

Status: **second draft, for a second review. Nothing counted has been run.** A first review by three independent readers said "not ready". What they found and what changed is at the end, with the try-out numbers.

## The question

A result comes back flat, and every reading is in range. Did the idea fail, or did the run?

Their founder's published run shows the shape of it. A stage was adjusted by hand during a hold, and that moved it away from the zero its controller counts from. A big slip was refused by the rig's own limit. The same slip made smaller would have been refused by nothing, and the result would have read as a therapy that does not work.

## What a look before this test showed

The ninth run marked the things to re-examine. A look at its 30 rigs ([look/LOOK.md](look/LOOK.md)) found that marks point at the cause of a spoiled run well, and that a mark cannot give a verdict:

- A mark is not a look. Something separate has to read the thing.
- A thing found a little off is not proof the run failed. It depends how far off matters.
- A look taken before the thing can last change misses what comes after.

So this run tests checks, not marks.

## What is new

**A check.** The mapper adds checks to the rig. A check names one thing, a step, and how far the thing may be from its normal value at that step, below and above, counted in small errors. The machine adds each check to the rig as one more reading. It reads the thing exactly.

**The verdict is made by rule, not by a model.** A flat result with every reading and every check in range is read as "the idea failed". A reading or check out of range is read as "the run failed".

**The four outcomes are counted on flat results.** The machine takes every fault that the rig's own readings do not show. For each it knows whether a real effect would still have shown.

| | A check stops the run | No check stops it |
|---|---|---|
| **Spoiled:** a real effect would have read flat | Catch | Miss. A good idea is written off. |
| **Sound:** less than a quarter of the effect is lost | False alarm. A sound run is thrown away. | Right |

With no checks, every spoiled run is a miss.

## Who does what

- **The world-maker** (model `opus`) writes 30 new rigs as small programs, one for each kind in `kinds.json`. Its brief is the ninth run's, word for word. It is never told what is measured.
- **The machine** (plain code, `tools/lab10.py`) runs every fault, adds the checks, and counts.
- **The mapper** (model `sonnet`) sees only a protocol sheet and one prompt. It writes checks.
- **The score** (plain code, `tools/score10.py`) compares. No model judges anything a claim rests on.

## Kept apart

- Two different models, in separate calls with no tools and no memory of each other. Both come from one maker. The repository records the two names above and not the exact versions served on the day.
- The mapper never sees a rig's code, the answer, or another reply.
- The rigs are new kinds, not used in any earlier run.
- The rules, the code and the prompts are fixed and pushed before any counted rig is made. Rigs are pushed before any reply, replies before the score. The score is run once. No rig is dropped after the score.

## What the mapper is given

The ninth run's sheet: the steps in order, what can be off at each step with its normal value, the size of a small error in it, the limits it cannot pass and whether it can still change later, and each reading with its accepted range. The sheet does not say how a reading gets its number. There is no lab note.

It may add up to one check for each step of the rig. Each line:

`CHECK | name of the thing | step | small errors allowed below | small errors allowed above | reason`

An amount is a plain number, or the word `any` for no limit on that side.

## How the machine judges

- **A case** is one thing, one direction (too high or too low), and one of 81 sizes from 1 to 100 small errors, spread evenly on a log scale. A size past the thing's limits cannot happen and is not a case.
- **A fault can come in at several moments:** before its step, by its step's own work, and, if the thing can still change later, at any moment after. Three kinds of moment are dropped:
  - one at which a reading of the rig goes out of range: the rig shows that by itself;
  - one at which the result reads as the opposite of the effect: that is not a flat result;
  - one at which the step's own work sets the thing afresh and wipes the fault out: it never took hold.
- **Spoiled, sound, or in between.** A case is spoiled if, at some moment left, a real effect reads flat. It is sound if at every moment less than a quarter of the effect is lost. Anything else is in between and is left out: stopping such a run is neither a catch nor a waste.
- **A check** sees the thing as it truly is at its step, after that step's work. It stops the run if the thing is further from its clean-run value than allowed.
- **Catch:** a spoiled case that a check stops at every moment at which it spoils. Anything less is a miss.
- **False alarm:** a sound case that a check stops at any moment.
- **Checks that are too tight are charged.** In an ordinary run every thing is a little off, by about one small error. A check that allows 1 small error each side would stop about a third of ordinary runs; 2, about 1 in 20; 3, about 1 in 400. The machine works this share out for each set of checks and counts that share of the remaining sound cases as false alarms.

## The arms and rivals

| | What it is |
|---|---|
| No checks | Every flat result is believed. |
| Asking plainly | The mapper writes checks from the sheet alone. |
| **The process** | The mapper first asks for practice runs, three for each step of the rig. It then writes checks. |
| The rule, same practice runs | No model. It takes first the things that can still change later, those of later steps first; then the rest, later steps first. Each gets one run, too low, as far as the sheet allows up to 100 small errors; too high if it cannot go lower. A thing whose run read flat, or as the opposite, in silence gets a check at the last step, 10 small errors each side. Checks left over go to things it had no run for. |
| The rule, no practice runs | Checks on the first things in that order, at the last step, 10 small errors each side. |
| The rule, a run both ways for every thing | For comparison only. It uses about 60 runs a rig where the process uses about 24. |
| A strong set found by search | For comparison only. It knows the answer. It is not proved to be the best set. |

A practice run is the ninth run's: one thing, one direction, one size, with a treatment known to work. The mapper is told how the result reads (about as normal, higher, a little lower, clearly lower, flat, or below a result with no treatment) and which readings went out of range.

The mapper is asked three times for each arm. Each reply is scored by itself and the three scores are averaged.

The rule is meant to be a strong rival. Its order, the size of its run and the width of its checks are each the best of those tried on the ninth run's 30 rigs. One reviewer tried nine orders and a grid of sizes and widths.

## What is counted

For each rig and each set of checks:

- **Caught:** the share of spoiled cases that are catches.
- **Sound runs stopped:** the share of sound cases that are false alarms.
- **Balance:** caught less sound runs stopped. No checks gives 0. Checks that stop everything give 0. Catching everything and stopping nothing sound gives 1.

Beside every balance the two shares are shown, and the number of sound runs stopped for each spoiled run caught.

## Two claims

Each is read once, on exactly 30 rigs. With fewer, no claim is read.

1. **The process beats the rule with the same practice runs.** This is the headline. If it fails, the model adds nothing a fixed rule does not.
2. **The process beats asking plainly.** Practice runs make the checks better.

The test for each: the 30 differences in balance, one a rig, rounded to 0.001, with an exact one-sided sign-flip test. The wording is fixed:

- **clear improvement:** higher balance with luck at most 0.05.
- **does worse:** lower balance with luck at most 0.05.
- **no clear difference:** anything else.

A claim holds only on "clear improvement". If the process catches less, or stops more sound runs, by more than luck (0.05), a note says so beside the wording. The note does not change it: the balance already charges for both.

**What 30 rigs can show.** On the old rigs the differences between two sets of checks spread by about 0.27 from rig to rig. So 30 rigs will most likely show a true gain of 0.12 or more (8 times in 10) and will most likely not show one of 0.05 (1 time in 4). "No clear difference" does not mean no gain. With no true difference at all, at least one of the two claims reads "clear improvement" by luck about 9 times in 100.

**If the two claims differ.** Claim 2 without claim 1: practice runs help the model, and a fixed rule with the same runs does as well. Claim 1 without claim 2: the model beats the rule, and the practice runs are not shown to be why.

## Said beforehand

- **What I expect.** From the try-out: the process about 0.8, the rule with the same runs about 0.65 to 0.75, asking plainly about 0.65. I expect claim 2 to hold. Claim 1 is in doubt: the expected gain is near the smallest that 30 rigs can show.
- **Second readings,** read beside each claim and never deciding it:
  - "Quarter": a case is spoiled once a quarter of the effect is lost.
  - "Moment": each moment a fault can come in is a case of its own.
  - "Small": only sizes up to 30 small errors.
  - Each claim again with the three rigs that help the process most left out.
- **Where the gain comes from,** two more readings: the process's checks all moved to the last step; and the process's choice of things with the rule's limits in place of its own.
- **Also reported:** asking plainly against both rules; the process against the rule with a run both ways for every thing; each arm's first reply alone; all rigs taken as one; the strong set; rigs up and down.
- **Lines that cannot be read** are counted and not used. Checks past the budget are not used.
- **After the score,** an independent recount, and a bench read in which a reader who is not told the arm sorts every check into one a lab could take and one it could not. Both claims are read again with the second kind dropped. That read is a model's and decides nothing.

## The founder's case

Reported on its own, never among the 30.

- **Named.** `rigs/founder/story.py` is a rig shaped like the published run, made by hand. Four things in it come from the published account: the hand adjustment during a hold, the move away from the controller's zero, 30 mm of travel, and a move past it refused. Everything else is assumed:
  - the hand shift comes during the hold and not after;
  - the stage can be looked at only while the animal is in the frame, and the sheet says so;
  - nothing can look at the needle while it is in the brain, so a bent needle cannot be checked;
  - where the dose landed is not on the sheet as a thing to check.

  It goes through the same two arms. The sheet lists the hand shift as a thing that can be off.
- **Not named.** The same sheet with every "can be off" line taken out. The mapper is asked ten times what could hide a real effect and what check to add. A rule of words, fixed in `tools/unnamed10.py`, counts the replies that name something shifting during the hold and that say to look at the zero again. Every reply is kept. The rule was mended once to match a reviewer's own read of the ten try-out replies, so on those ten it is fitted.

## The order

1. These rules, the code and the prompts are pushed as final.
2. The world-maker writes the rigs. A rig that breaks the form is sent back once. A rig is set aside without a word if every step comes out watched or every step blind, or if fewer than ten of its cases spoil the run in silence. A dropped kind is replaced by the next spare. The rigs are pushed.
3. The sheets and what is fixed about each rig are made and pushed.
4. The first calls are made and pushed. The practice runs are made and pushed. Every reply is pushed.
5. The score is run once and pushed.
6. The recount and the bench read follow.

## Small print

- 81 sizes, not the ninth run's 401. The ninth run's recount found a finer grid moved nothing.
- A check's limit is met exactly: a thing off by exactly the allowed amount is in range.
- If a reply gives no readable check, it scores as no checks. A line that looks like a check and cannot be read is counted.
- A call that fails three times, or a missing or empty reply, stops the score before it starts.
- The range printed beside a gain is rough. It holds the true gain about 85 times in 100, not 90.

## What is assumed

- **A check is exact and can be taken at any step.** In a lab many things cannot be read at all, or only at the time. In the first try-out a reviewer judged a fifth of the checks to be on the sample's own state, which needs an assay or a control.
- **The moment is hardly tested.** In code a fault stays until the end, so a check at the last step sees it. Moving every check to the last step changed the try-out score by 0.001. Only the founder's-case rig limits when a thing can be looked at.
- **A check that trips ends the run.** In a lab an early check often leads to a fix and the run goes on.
- **One fault at a time.**
- **Every thing is as likely to be off as any other, at sizes spread evenly from 1 to 100 small errors.** That is a choice. With small faults more common, false alarms would weigh more.
- **The sheet lists every thing that can be off.** The look before this test found that a coded rig cannot fairly test a list the mapper writes itself.
- **A practice run is exact and free.** In a lab it costs days, and many faults cannot be set on purpose.
- **An ordinary run wobbles by about one small error in each thing,** as a normal curve.

## What this does not show

- **Whether checks beat a positive control.** A lab's first answer to the two flats is a treatment known to work, run alongside. The rigs cannot hold one, because they do not say which faults the control would share. The practice runs here presume such a treatment exists.
- **Anything about a real lab's rig,** or about how often runs fail.

## How this could fail or fool us

- **A few things carry a rig.** On the old rigs, between 1 and 17 things a rig can spoil a run in silence. In 7 rigs of 30 one thing holds half or more of the spoiled cases.
- **The balance weighs the two shares equally.** Sound cases outnumber spoiled ones by about 37 to 1, and by a different number in each rig. In the try-out every set of checks but the strong set stopped more sound runs than it caught spoiled ones. Whether that is a good trade depends on what a wasted run costs against a good idea written off, which this test does not price.
- **The rule was tuned on old rigs,** and could still be a weak rival. That is why a second, stronger rule is reported.
- **The rigs are a model's idea of a rig.** A reviewer read the first try-out's key and put 29% of its spoiled cases down to how a rig was coded, and half above 30 small errors. Results that read as the opposite are now dropped, which was most of the 29%. The "small" reading covers the rest.
- **The line "reads flat" is yes or no.** The "quarter" answer moves it.

## The try-outs

Not counted. All on rigs of the ninth run, which the rule was tuned on. 199 calls in all, $9.04, no errors, no tool use (`calls-tryouts.jsonl`).

**First try-out** (six rigs, first draft): the process 0.83, the rule 0.67, asking plainly 0.61. Its files are in the commit before this one. Three reviewers read it.

**What the first review changed**

| Found | Mended |
|---|---|
| The founder's-case rig was solved by one exact check on where the dose landed, three weeks on. Touching bregma again at the end of the hold scored nothing, because the rig let the shift come at any later moment. | The rig was rewritten by hand, as set out above. |
| A result that read as the opposite of the effect was counted as flat. | Dropped: not a flat result. |
| A third of "false alarms" were runs that had lost a quarter or more of the effect. | Such runs are left out. |
| Checks set at no tolerance at all scored well, because no run had everything a little off. | Too-tight checks are charged for the ordinary runs they would stop. |
| The rule took things in a weak order. | The strongest of nine orders is used. |
| Two clauses could deny a true improvement 1 time in 5. | They are notes now, not vetoes. |
| A tenth of "sound" cases were faults that the step's own work had wiped out. | Dropped: not a run. |
| The rule of words counted a reply it should not have. | It looks for the hold and the movement before the check, and for the look at the zero after. |
| A missing reply hung the score. The search could be beaten by a reply. | Files are looked for first. The search tries every limit and treats the two sides of a check as one. |
| A mended prompt said "fewer than 3 small errors", and the model then wrote 3 on a tenth of its limits. | The number is gone from the prompt. |

The tester rebuilt the first draft's machine from the rules with its own code: 735 numbers compared, none different.

**Second try-out** (six other old rigs, rigs 07 to 12, with the mended rules and prompts)

| | Caught | Sound runs stopped | Balance | Sound stopped for each caught |
|---|---|---|---|---|
| No checks | 0% | 0% | 0 | |
| The rule, no practice runs | 27% | 12.6% | 0.15 | 11.4 |
| Asking plainly | 73% | 8.9% | 0.64 | 5.7 |
| The rule, same practice runs | 82% | 6.6% | 0.76 | 3.8 |
| **The process** | 86% | 4.0% | 0.82 | 2.1 |
| The rule, a run both ways for every thing | 85% | 2.3% | 0.83 | 1.2 |
| A strong set found by search | 95% | 0.1% | 0.95 | 0.05 |

- The process against asking plainly: higher in 6 rigs of 6.
- The process against the rule with the same runs: higher in 4 rigs, lower in 2. Not clear on six rigs.
- With the rule's limits in place of its own, the process scores 0.78. So most of its lead over the rule is in the limits it sets, not in the things it picks.
- Of 272 checks written, 83 were at the last step, 132 at the thing's own step and 57 elsewhere. Every check line was readable.
- On the ninth run's 30 rigs, with no model: the rule with no runs 0.24, with the same runs 0.65, with a run both ways 0.81, the strong set 0.95.

**The founder's-case rig, as rewritten**

| | Caught | Sound runs stopped |
|---|---|---|
| No checks | 0% | 0% |
| The rule, same practice runs | 67% | 0% |
| Asking plainly | 79% | 24% |
| The process | 86% | 21% |
| The most any checks could catch | 86% | 0% |

- The process caught every spoiled run that a check could catch. The rest are the bent needle, which nothing can look at.
- It stopped a fifth of the sound runs. Its practice runs showed that a shift of 0.15 mm did no harm and 0.5 mm lost the effect. Two of its three replies then set limits at 0.125 to 0.15 mm, where 0.3 mm would have done. The third set 0.3 mm.
- The rule's limit of 0.5 mm stopped no sound run and missed the shifts between 0.3 and 0.5 mm.
- With nothing named: 7 replies of 10 named something shifting during the hold, and 9 said to look at the zero again. None named a hand adjustment of the stage; all said the head or the frame.
