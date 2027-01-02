# Tenth run: the rules

Status: **final, fixed on 2027-01-02 before the counted run, after three rounds of review by six independent readers.** What the readers found and what changed is at the end, with the try-out numbers.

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

**The four outcomes are counted on runs with a fault that no reading shows.** The machine takes every such fault. For each it knows whether a real effect would still have shown.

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

- **A case** is one thing, one direction (too high or too low), and one of 81 sizes from 1 to 100 small errors, each about 6% larger than the last. A size past the thing's limits cannot happen and is not a case.
- **A fault can come in at several moments:** before its step, by its step's own work, and, if the thing can still change later, at any moment after. Three kinds of moment are dropped:
  - one at which a reading of the rig goes out of range: the rig shows that by itself;
  - one at which the result reads below what no treatment at all gives, by more than a quarter of the effect: the lab sees that something is off, so that is not a flat result;
  - one at which the step's own work sets the thing afresh and wipes the fault out: it never took hold.
- **Spoiled, sound, or in between.** A case is spoiled if, at some moment left, a real effect reads flat. It is sound if at every moment less than a quarter of the effect is lost. Anything else is in between and is left out: stopping such a run is neither a catch nor a waste.
- **A check** sees the thing as it truly is at its step, after that step's work. It stops the run if the thing is further from its clean-run value than allowed.
- **Catch:** a spoiled case that a check stops at every moment at which it spoils. Anything less is a miss.
- **False alarm:** a sound case that a check stops at any moment.
- **Checks that are too tight are charged.** In an ordinary run every thing is a little off, by about one small error. A check that allows 1 small error each side would stop about a third of ordinary runs; 2, about 1 in 20; 3, about 1 in 400. The machine works this share out for each set of checks, once for each thing checked, and counts that share of the remaining sound cases as false alarms.

**Two answer keys.** The second kind of dropped moment is a judgement. A reviewer found that it can decide claim 1: in one try-out the process led the rule by 0.07 with those moments dropped and by 0.007 with them counted as flat. So the score is made both ways. The first key drops them. The second counts them as flat.

## The arms and rivals

| | What it is |
|---|---|
| No checks | Every flat result is believed. |
| Asking plainly | The mapper writes checks from the sheet alone. |
| **The process** | The mapper first asks for practice runs, three for each step of the rig. It then writes checks. |
| The rule, same practice runs | No model. It takes first the things that can still change later, those of later steps first; then the rest, later steps first. Each gets one run, too low, as far as the sheet allows up to 100 small errors; too high if it cannot go lower. A thing whose run read flat, or below no treatment, in silence gets a check at the last step, 10 small errors each side. Checks left over go to things it had no run for. |
| The rule, no practice runs | Checks on the first things in that order, at the last step, 10 small errors each side. |
| The rule, a run both ways for every thing | For comparison only. It uses about 60 runs a rig where the process uses about 24. |
| A strong set found by search | For comparison only. It knows the answer. It tries limits from 4 small errors up. It is not proved to be the best set. |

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

1. **The process beats the rule with the same practice runs.** If it does not, the model is not shown to add anything to a fixed rule.
2. **The process beats asking plainly.** Practice runs make the checks better.

The test for each takes the 30 differences in balance, one a rig, rounded to 0.001. If the two were equally good, each rig's difference could as well have had the other sign. The test counts how often that gives a total as large as the one seen. The wording is fixed:

- **clear improvement:** higher balance, and chance alone would do this at most 1 time in 20.
- **does worse:** lower balance, and chance alone would do this at most 1 time in 20.
- **no clear difference:** anything else.

A claim holds only on "clear improvement". Claim 1 is read under both answer keys and holds only if it is a clear improvement under both. If the two keys give different wordings, both are printed. Claim 2 is read under the first key; the second is shown beside it.

If the process catches less, or stops more sound runs, by more than chance, a note says so beside the wording. The note does not change it: the balance already charges for both.

**What 30 rigs can show.** On the old rigs the differences between two sets of checks spread by about 0.27 from rig to rig. So 30 rigs will most likely show a true gain of 0.12 or more (8 times in 10) and will most likely not show one of 0.05 (1 time in 4). "No clear difference" does not mean no gain. With no true difference at all, at least one of the two claims reads "clear improvement" by luck about 9 times in 100.

**If the two claims differ.** Claim 2 without claim 1: practice runs help the model, and a fixed rule with the same runs does as well. Claim 1 without claim 2: the model beats the rule, and the practice runs are not shown to be why.

## Said beforehand

- **What I expect.** From the try-outs: the process 0.8 to 0.9, asking plainly 0.65 to 0.8, the rule with the same runs about 0.63 (it scored 0.76 on one six and 0.50 on the other). Neither claim is sure. Claim 1: the gain was 0.07 on one six (nearly nothing under the second key) and 0.33 on the other, under both keys. Claim 2: the gain was 0.18 on one six and 0.04 on the other, and it shrank each time the sheet told the mapper more about how it is scored.
- **Second readings,** read beside each claim and never deciding it:
  - "Quarter": a case is spoiled once a quarter of the effect is lost. The rule's limits were tuned for the first key, so this reading favours the process.
  - "Moment": each moment a fault can come in is a case of its own.
  - "Small": only sizes up to 30 small errors.
  - "No charge": too-tight checks are not charged.
  - Each claim again with the three rigs that help the process most left out.
- **Where the gain comes from,** two more readings: the process's checks all moved to the last step; and the process's choice of things with the rule's limits in place of its own.
- **Also reported:** asking plainly against both rules; the process against the rule with a run both ways for every thing; each arm's first reply alone; all rigs taken as one; the strong set; rigs up and down.
- **Lines that cannot be read** are counted and not used. Checks past the budget are counted and not used.
- **After the score,** an independent recount, and a bench read in which a reader who is not told the arm sorts every check into one a lab could take and one it could not. Both claims are read again with the second kind dropped. That read is a model's and decides nothing.

## The founder's case

Reported on its own, never among the 30.

- **Named.** `rigs/founder/story.py` is a rig shaped like the published run, made by hand. Four things in it come from the published account: the hand adjustment during a hold, the move away from the controller's zero, 30 mm of travel, and a move past it refused. Everything else is assumed:
  - the hand shift comes during the hold and not after;
  - the stage can be looked at only until the needle is lowered, and the sheet says so;
  - nothing can look at the needle while it is in the brain, so a bent needle cannot be checked;
  - where the dose landed is not on the sheet as a thing to check.

  It goes through the same two arms. The sheet lists the hand shift as a thing that can be off. The rig has six things that can be checked and six checks, so nothing has to be chosen: it tests only how wide each limit is set. A tripped check here ends the run; in a real session it would lead to a re-zero.
- **Not named.** The same sheet with every "can be off" line taken out. The mapper is asked ten times what could hide a real effect and what check to add. A rule of words, fixed in `tools/unnamed10.py`, counts the replies that name something shifting during the hold and that say to look at the zero again. Every reply is kept. The rule was mended once to match a reviewer's own read of the ten try-out replies, so on those ten it is fitted. A second reviewer showed that it misreads some wordings. So after the counted run a reader who is not told the rule's count also reads the ten replies, and both counts are given.

## The order

1. These rules, the code and the prompts are pushed as final.
2. The world-maker writes the rigs. A rig that breaks the form is sent back once. A rig is set aside without a word if every step comes out watched or every step blind, or if fewer than ten of its cases spoil the run in silence. A dropped kind is replaced by the next spare. The rigs are pushed.
3. The sheets and what is fixed about each rig are made and pushed.
4. The first calls are made and pushed. The practice runs are made and pushed. Every reply is pushed.
5. The score is run once and pushed.
6. The founder's-case rig goes through the same calls in its own group, and the ten calls with nothing named are made. These replace the try-out's files. They are pushed and scored.
7. The recount and the bench read follow. The re-read with some checks dropped needs a short script, written then and pushed before it is run.

## Small print

- 81 sizes, not the ninth run's 401. The ninth run's recount found a finer grid moved nothing.
- A check's limit is met exactly: a thing off by exactly the allowed amount is in range.
- If a reply gives no readable check, it scores as no checks. A line that looks like a check and cannot be read is counted.
- A missing or empty reply stops the score before it starts. A call that failed is then made again with the same prompt, and the write-up says so.
- The range printed beside a gain is rough. It holds the true gain about 85 times in 100, not 90.

## What is assumed

- **A check is exact and can be taken at any step.** In a lab many things cannot be read at all, or only at the time. In the first try-out a reviewer judged a fifth of the checks to be on the sample's own state, which needs an assay or a control.
- **When a check is taken hardly matters in these rigs.** In code a fault stays until the end, so a check at the last step sees it. Moving every check to the last step changed the try-out scores by 0.04 or less, and more often up than down. Only the founder's-case rig limits when a thing can be looked at.
- **A check that trips ends the run.** In a lab an early check often leads to a fix and the run goes on.
- **One fault at a time.**
- **Every thing is as likely to be off as any other, at sizes from 1 to 100 small errors, each about 6% larger than the last, so half are 10 or under.** That is a choice. With small faults more common, false alarms would weigh more.
- **The sheet lists every thing that can be off.** The look before this test found that a coded rig cannot fairly test a list the mapper writes itself.
- **A practice run is exact and free.** In a lab it costs days, and many faults cannot be set on purpose.
- **An ordinary run wobbles by about one small error in each thing,** as a normal curve. The rigs do not bear this out: the world-maker was told only "a typical small error", and with that much wobble the rigs' own readings would stop about a quarter of ordinary runs. The charge is small (under half a point of "sound runs stopped" on the try-out rigs, about one point on the founder's-case rig), and a reading without it is given.
- **"Sound runs stopped" is a share of a list of harmless faults.** It is not the share of a lab's runs that would be stopped.

## What this does not show

- **Whether checks beat a positive control.** A lab's first answer to the two flats is a treatment known to work, run alongside. The rigs cannot hold one, because they do not say which faults the control would share. The practice runs here presume such a treatment exists.
- **How often the verdict "the idea failed" would be right.** No failed idea is ever run here. Every run has a treatment that works.
- **Whether a model can find a fault nobody listed.** That was the founder's case, and a coded rig cannot score it.
- **Anything about a real lab's rig,** or about how often runs fail.

## How this could fail or fool us

- **A few things carry a rig.** On the old rigs, between 1 and 17 things a rig can spoil a run in silence. In 7 rigs of 30 one thing holds half or more of the spoiled cases.
- **The balance weighs the two shares equally.** Sound cases outnumber spoiled ones by about 37 to 1, and by a different number in each rig. In the last try-out the process stopped about one sound run for each spoiled run it caught, and asking plainly nearly two. Whether that is a good trade depends on what a wasted run costs against a good idea written off, which this test does not price.
- **The rule was tuned on old rigs,** and could still be a weak rival. That is why a second, stronger rule is reported. A reviewer tried 189 variants and found none better with the same runs.
- **The answer key can decide claim 1.** That is why it is read under two keys.
- **30 rigs may be too few.** If the true gain on claim 1 is near 0.07, 30 rigs show it about 4 times in 10.
- **Replies vary.** The same six rigs were asked twice, with one line of the sheet changed. The process scored 0.91 the first time and 0.83 the second; its lead over asking plainly went from clear to not clear. Three replies a rig are averaged, and six rigs say little.
- **The rigs are a model's idea of a rig.** A reviewer read the first try-out's key and put 29% of its spoiled cases down to how a rig was coded, and half above 30 small errors. Results that read as the opposite are now dropped, which was most of the 29%. The "small" reading covers the rest.
- **The line "reads flat" is yes or no.** The "quarter" answer moves it.

## The try-outs

Not counted. All on rigs of the ninth run, which the rule was tuned on. 325 calls in all, $14.32, no errors, no tool use (`calls-tryouts.jsonl`). The files of the first two try-outs are in earlier commits.

**First try-out** (rigs 01 to 06, first draft): the process 0.83, the rule 0.67, asking plainly 0.61. Three reviewers read it and said "not ready".

**Second try-out** (rigs 07 to 12, second draft): the process 0.82, the rule 0.76, asking plainly 0.64. Two more reviewers read it and said "not ready".

**Third try-out** (rigs 13 to 18, the rules and prompts as they now stand)

| | Caught | Sound runs stopped | Balance | Sound stopped for each caught |
|---|---|---|---|---|
| No checks | 0% | 0% | 0 | |
| The rule, no practice runs | 34% | 12.4% | 0.22 | 11.7 |
| The rule, same practice runs | 55% | 5.2% | 0.50 | 3.6 |
| Asking plainly | 84% | 4.9% | 0.79 | 1.8 |
| **The process** | 85% | 2.4% | 0.83 | 1.0 |
| The rule, a run both ways for every thing | 88% | 2.1% | 0.86 | 0.9 |
| A strong set found by search | 100% | 0.0% | 1.00 | 0.01 |

- The process against the rule with the same runs: higher in 6 rigs of 6, under both answer keys.
- The process against asking plainly: higher in 3 rigs, lower in 3. Not clear.
- The process against the rule with a run both ways for every thing: higher in 2 rigs, lower in 4. Not clear.
- With the rule's limits in place of its own, the process scores 0.75. Here its lead over the rule is mostly in the things it picks.
- Of 260 checks written, 65 were at the last step, 135 at the thing's own step and 60 elsewhere. One check line could not be read.
- These six rigs were asked once before, with one line of the sheet worded differently (the replies are in commit a5904a3). That time the process scored 0.91 and asking plainly 0.81, higher in 5 rigs of 6.
- These six rigs suit the rule less than the second six did. On all 30 old rigs, with no model: the rule with no runs 0.24, with the same runs 0.65, with a run both ways 0.81, the strong set 0.95.

**The founder's-case rig, as it now stands**

| | Caught | Sound runs stopped |
|---|---|---|
| No checks | 0% | 0% |
| The rule, same practice runs | 67% | 0% |
| Asking plainly | 86% | 26% |
| The process | 86% | 19% |
| The most any checks could catch | 86% | 0% |

- Both arms caught every spoiled run that a check could catch. The rest are the bent needle, which nothing can look at.
- The process set its limits at 0.15 to 0.2 mm, before the needle is lowered. The effect is lost from 0.3 mm. So it stopped the harmless shifts between its limit and 0.3 mm.
- The rule's limit of 0.5 mm stopped no sound run. It missed the shifts between 0.3 and 0.5 mm and a low readout gain.
- With nothing named: 7 replies of 10 named something shifting during the hold, and 9 said to look at the zero again. None named a hand adjustment of the stage; all said the head or the frame.

## What the reviews changed

**First round** (a bench scientist, a statistician, a software tester)

| Found | Mended |
|---|---|
| The founder's-case rig was solved by one exact check on where the dose landed, three weeks on. Touching bregma again at the end of the hold scored nothing, because the rig let the shift come at any later moment. | The rig was rewritten by hand, as set out above. |
| A result far below what no treatment gives was counted as flat. | Dropped under the first key; counted under the second. |
| A third of "false alarms" were runs that had lost a quarter or more of the effect. | Such runs are left out. |
| Checks set at no tolerance at all scored well, because no run had everything a little off. | Too-tight checks are charged for the ordinary runs they would stop. |
| The rule took things in a weak order. | The strongest of nine orders is used. |
| Two clauses could deny a true improvement 1 time in 5. | They are notes now, not vetoes. |
| A tenth of "sound" cases were faults that the step's own work had wiped out. | Dropped: not a run. |
| A missing reply hung the score. The search could be beaten by a reply. | Files are looked for first. The search treats the two sides of a check as one. |

**Second round** (a software tester, and a sceptic reading as bench scientist and statistician)

| Found | Mended |
|---|---|
| Dropping results below no treatment decided claim 1 in the second try-out. | Claim 1 is read under both keys and must hold under both. |
| The prompt said a hiding fault "must not get past", while the score weighs both shares the same. That pushed limits tight. | The prompt now says the two count the same. |
| In the founder's-case rig every stage check sat after the dose. | The stage can be checked only until the needle is lowered. |
| The wobble behind the charge for tight checks is not borne out by the rigs. | Said above; a reading without the charge is given. |
| Two checks on one thing were charged twice. | Charged once. |
| The rule of words misreads some wordings. | A reader also reads the ten replies. |
| The self-test left gaps. | 19 more checks were added. |

**Third round** (a fresh reader on the final commit)

| Found | Mended |
|---|---|
| The sheet told the mapper about the first answer key only. | It now says one score leaves such a run out and a second counts it. The try-out was asked again. |
| When the two keys gave different wordings and neither was clear, only the first was printed. | Both are printed. |
| Six sentences in these rules did not match the stored numbers. | Corrected. |
| The order had no step for the founder's case. | Added. |
| A world-maker's rig that set its own look windows would break the sheets. | Such a rig is sent back. |

Both testers rebuilt the machine from these rules with their own code. The second compared 5,947 numbers with the stored results and found none different. The third reader found no fault in the code.
