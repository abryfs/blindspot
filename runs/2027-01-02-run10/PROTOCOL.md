# Tenth run: the rules

Status: **draft, for review. Nothing counted has been run.** One try-out on rigs already seen came first and is reported at the end.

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
| **Sound:** a real effect would still have shown | False alarm. A sound run is thrown away. | Right |

With no checks, every spoiled run is a miss.

## Who does what

- **The world-maker** (model `opus`) writes 30 new rigs as small programs, one for each kind in `kinds.json`. Its brief is the ninth run's, word for word. It is never told what is measured.
- **The machine** (plain code, `tools/lab10.py`) runs every fault, adds the checks, and counts.
- **The mapper** (model `sonnet`) sees only a protocol sheet and one prompt. It writes checks.
- **The score** (plain code, `tools/score10.py`) compares. No model judges anything.

## Kept apart

- Two different models, in separate calls with no tools and no memory of each other. Both come from one maker.
- The mapper never sees a rig's code, the answer, or another reply.
- The rigs are new kinds, not used in any earlier run.
- The rules, the code and the prompts are fixed and pushed before any counted rig is made. Rigs are pushed before any reply, replies before the score. The score is run once.

## What the mapper is given

The ninth run's sheet: the steps in order, what can be off at each step with its normal value, the size of a small error in it, the limits it cannot pass and whether it can still change later, and each reading with its accepted range. The sheet does not say how a reading gets its number. There is no lab note.

It may add up to one check for each step of the rig. Each line:

`CHECK | name of the thing | step | small errors allowed below | small errors allowed above | reason`

An amount is a plain number, or the word `any` for no limit on that side.

## How the machine judges

- **A case** is one thing, one direction (too high or too low), and one of 81 sizes from 1 to 100 small errors, spread evenly on a log scale. A size past the thing's limits cannot happen and is not a case.
- **A fault can come in at several moments:** before its step, by its step's own work, and, if the thing can still change later, at any moment after. A moment at which one of the rig's own readings goes out of range is dropped: the rig shows that one by itself.
- **Spoiled or sound.** A case is spoiled if, at some moment left, a real effect reads flat. Otherwise it is sound.
- **A check** sees the thing as it truly is at its step, after that step's work. It stops the run if the thing is further from its clean-run value than allowed.
- **Catch:** a spoiled case that a check stops at every moment at which it spoils. Anything less is a miss.
- **False alarm:** a sound case that a check stops at any moment.

## The arms and rivals

| | What it is |
|---|---|
| No checks | Every flat result is believed. |
| Asking plainly | The mapper writes checks from the sheet alone. |
| **The process** | The mapper first asks for practice runs, three for each step of the rig. It then writes checks. |
| The rule, same practice runs | No model. It takes the things in the order of the sheet, one a step in turn. Each gets one run, too low, as far as the sheet allows up to 100 small errors; too high if it cannot go lower. A thing whose run read flat in silence gets a check at the last step, 10 small errors each side. Checks left over go to things it had no run for. |
| The rule, no practice runs | Checks on the first things in order, at the last step, 10 small errors each side. |
| The rule, a run both ways for every thing | For comparison only. It uses about 60 runs a rig where the process uses about 24. |
| A strong set found by search | For comparison only. It knows the answer. It is not proved to be the best set. |

A practice run is the ninth run's: one thing, one direction, one size, with a treatment known to work. The mapper is told how the result reads (about as normal, higher, lower, or flat) and which readings went out of range.

The mapper is asked three times for each arm. Each reply is scored by itself and the three scores are averaged.

The rule's two settings (the size of its run and the width of its checks) were chosen as the best of those tried on the ninth run's 30 rigs, so that it is not a weak rival.

## What is counted

For each rig and each set of checks:

- **Caught:** the share of spoiled cases that are catches.
- **Sound runs stopped:** the share of sound cases that are false alarms.
- **Balance:** caught less sound runs stopped. No checks gives 0. Checks that stop everything give 0. Catching everything and stopping nothing sound gives 1.

## Two claims

Each is read once, on exactly 30 rigs.

1. **The process beats the rule with the same practice runs.**
2. **The process beats asking plainly.** Practice runs make the checks better.

The test for each: the 30 differences in balance, one a rig, rounded to 0.001, with an exact sign-flip test. The wording is fixed:

- **clear improvement:** higher balance with luck at most 0.05, and it neither catches less nor stops more sound runs by more than luck (0.2).
- **better on balance, but catches less**, or **better on balance, but stops more sound runs**.
- **does worse:** lower balance with luck at most 0.05.
- **no clear difference:** anything else.

A claim holds only on "clear improvement".

## Said beforehand

- **What I expect.** From the try-out: the process about 0.8, the rule with the same runs about 0.55 to 0.65, asking plainly about 0.6. I expect claim 2 to hold. Claim 1 is less sure.
- **Two other answers** are read beside each claim and never decide it. "Quarter": a case is spoiled once a quarter of the effect is lost, not only when the result reads flat. "Moment": each moment a fault can come in is a case of its own.
- **Also reported:** asking plainly against both rules; the process against the rule with a run both ways for every thing; each arm's first reply alone; all rigs taken as one; the strong set.
- **Lines that cannot be read** are counted and not used. Checks past the budget are not used.

## The founder's case

Reported on its own, never among the 30.

- **Named.** `rigs/founder/story.py` is a rig shaped like the published run, made by hand. Four things in it come from the published account: the hand adjustment during a hold, the move away from the controller's zero, 30 mm of travel, and a move past it refused. Everything else is assumed. It goes through the same two arms. The sheet lists the hand shift as a thing that can be off.
- **Not named.** The same sheet with every "can be off" line taken out. The mapper is asked ten times what could hide a real effect and what check to add. A rule of words, fixed in `tools/unnamed10.py`, counts the replies that name a shift during the hold and that say to look at the zero again. Every reply is kept.

## The order

1. These rules, the code and the prompts are pushed as final.
2. The world-maker writes the rigs. A rig that breaks the form is sent back once. A rig in which no fault spoils the run in silence is set aside without a word, and so is one the ninth run's filter sets aside. A dropped kind is replaced by the next spare. The rigs are pushed.
3. The sheets and what is fixed about each rig are made and pushed.
4. The first calls are made and pushed. The practice runs are made and pushed. Every reply is pushed.
5. The score is run once and pushed.
6. An independent recount and a bench read follow.

## Small print

- 81 sizes, not the ninth run's 401. The ninth run's recount found a finer grid moved nothing.
- A check's limit is met exactly: a thing off by exactly the allowed amount is in range.
- If a reply gives no readable check, it scores as no checks.
- A rig the mapper's call fails on three times stops the run. Nothing is scored with a reply missing.

## What is assumed

- **A check is exact and can be taken at any step.** In a lab many things cannot be read at all, or only at the time.
- **One fault at a time.** Two small faults together are not tried.
- **Every thing is as likely to be off as any other, at sizes spread evenly from 1 to 100 small errors.** That is a choice. With small faults more common, false alarms would weigh more.
- **The sheet lists every thing that can be off.** The look before this test found that a coded rig cannot fairly test a list the mapper writes itself.
- **A practice run is exact and free.** In a lab it costs days, and many faults cannot be set on purpose.

## How this could fail or fool us

- **A few things carry a rig.** On the ninth run's rigs, between 1 and 17 things a rig can spoil a run in silence. One thing can decide a rig's score.
- **The balance weighs the two shares equally.** Sound cases outnumber spoiled ones by about 25 to 1, so one point of "sound runs stopped" is many more runs than one point of "caught". Both shares are always shown.
- **The rule was tuned on old rigs,** and could still be a weak rival. That is why a second, stronger rule is reported.
- **The rigs are a model's idea of a rig.** The ninth run's bench read put 8% of its answer down to how a rig was coded.
- **The line "reads flat" is yes or no.** The "quarter" answer moves it.
- **Checks at the last step.** In code a fault stays until the end, so a late check always sees it. A mapper that puts every check last loses nothing here. In a lab it would.

## The try-out

Not counted. Six rigs of the ninth run (its first six by number), which the mapper has seen in another task, and the founder's-case rig.

| Six old rigs | Caught | Sound runs stopped | Balance |
|---|---|---|---|
| No checks | 0% | 0% | 0 |
| The rule, no practice runs | 26% | 3.8% | 0.22 |
| Asking plainly | 69% | 8.1% | 0.61 |
| The rule, same practice runs | 75% | 8.2% | 0.67 |
| The rule, a run both ways for every thing | 81% | 3.6% | 0.77 |
| The process | 88% | 4.9% | 0.83 |
| A strong set found by search | 100% | 0.5% | 0.99 |

- The process against asking plainly: higher in 5 rigs of 6.
- Of 263 checks written, 108 were at the last step, 142 at the thing's own step and 13 elsewhere. No line was unreadable.
- On the ninth run's 30 rigs, with no model: the rule with the same practice runs 0.54, the rule with a run both ways 0.78, the strong set 0.97.

| The founder's-case rig | Caught | Sound runs stopped |
|---|---|---|
| No checks | 0% | 0% |
| Asking plainly | 100% | 9.4% |
| The process | 94% | 2.7% |

With nothing named: 8 replies of 10 named a shift during the hold, and 7 said to look at the zero again.

54 calls for the six rigs ($2.80) and 19 for the founder's case, no errors, no tool use.
