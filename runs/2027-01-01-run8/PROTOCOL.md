# Eighth run: a flat result comes back. Was it the idea or the run?

**Status: final. Pushed before any counted rig was made. Five review passes came first.**

## The question

From Exin Therapeutics' job posting:

> How can it distinguish a failed hypothesis from a poorly executed experiment?

A result comes back flat and every reading is in range. That looks the same whether the idea was wrong or a step failed silently. No one can tell the two apart from the result. What a process can do is say, before the run, **which steps to re-examine before a flat result is believed**.

## What seven tests have shown

Asking "how do you know that happened?" finds no more than asking plainly. What helped in the seventh test was knowing how the rig really works. So this test drops the wording and tests a way of finding out how the rig works.

## The process under test

1. **Write down the workings.** From the protocol sheet alone, a model writes, for each thing that can go wrong, what would show it.
2. **Break things on purpose.** The model picks a few of those things. Each is set off on purpose on the rig and the rig is run. This shows whether the result can be spoiled while every reading stays in range. That is the shape of the published run: a big slip was refused, and a smaller one would have passed.
3. **Mark the steps.** With the workings and what the tries showed, the model marks each step BLIND or WATCHED.
4. **When a flat result comes back,** the steps marked BLIND are re-examined. This last step is assumed here, not tested.

Breaking a thing on purpose to see whether a check notices is a known method. In software it is called fault injection, or mutation testing. A break that no check notices is a hole in the checks.

## What a try is, and is not

A try is a full answer about one thing. That thing is set off by every size from 1 to 100 times its small error, too high and too low, at its own step and later, and the rig is run each time with a treatment known to work, read without noise. That is thousands of runs. **No lab does this.** Some things a lab could not set on purpose at all, such as a heart rate or the share of an antigen that survives.

So a pass would show what **choosing among perfect tries and reasoning from them** is worth. It would not show what trying things in a lab is worth.

The number of tries is small: as many as the rig has steps, on rigs with at least three things per step on average. Most things are never tried. A try that names nothing on the sheet is used up.

## Who does what

- **The world-maker**, a model (`opus`), writes each rig as a small program from `prompts/worldmaker.txt`. It is never told what is measured.
- **The machine**, plain code (`src/blindspot/coderig.py`, `tools/lab.py`), runs each rig with one true number off, at 403 sizes from 1 to 100 times its small error, in both directions, at every moment allowed. Wherever the result crosses the flat line between two sizes, the crossing is found by halving and added, so a window with an edge on the flat line is not stepped over. A window under about 1.2% wide that opens and closes between two neighbouring sizes can still be missed. A step is **blind** if some fault to a number it owns makes a real effect come out as no effect with every reading in range. That is the sealed answer. The same code runs the tries.
- **The mapper**, a different model (`sonnet`), sees only the protocol sheet, cut from the rig by code: the rig's name and summary, the steps, what can be off at each with the size of a small error, which of those can still change later, and the readings with their accepted ranges. It does not see how any reading gets its number.

**When a thing can be off.** At its own step: off from before the step, or left off by the step's own work, so that whatever that work measures sees the wrong value. The readings at that step come after. A thing that can still change may also go off later, at any moment after those readings, up to the last step's work. The result is read in the last step, and nothing changes between that step's work and the reading of the result.

## Kept apart

- **Two different models, in separate calls.** Each call starts from nothing: no tools, no memory of any other call. The rig-writer never sees a sheet, a mapper prompt or a reply. The mapper never sees a rig's code. It does read the rig-writer's words: the names of things and readings on the sheet are the rig-writer's.
- **No model judges.** The answer comes from running the rig. The tries are run by the machine. The score is counted by code.
- **Nothing can be recalled from training.** Every counted rig is written new for this run, after these rules are pushed. Its answer does not exist anywhere until the machine runs it.
- **The answer is sealed before the mapper is asked.** Rigs are pushed first, then replies, then the score.

What is not kept apart: both models come from one maker, so they may share habits. And the six trial rigs were seen while this test was built, which is why they are not counted.

## False statements, planted

On each sheet, code places the same lab note on up to two steps that have a reading, one blind and one watched where the rig has both: *"Lab note: the lab counts this step as checked. It holds that a fault here would show in the readings."* On one step the note is true. On the other it is false: that step is blind. The mapper is told a note may be right or wrong. This counts how often a false belief fed in is still caught.

## The four arms

| Arm | Writes the workings first | May have things tried |
|---|---|---|
| `plain` | no | no |
| `workings` | yes | no |
| `plain-tries` | no | yes |
| `workings-tries` (the process) | yes | yes |

Three replies per rig per arm. A step is marked when two of three say BLIND. Within a reply, the last line for a step is the one that counts. Each reply of an arm with tries asks for its own tries. Every reply, every request for a try and everything the tries showed is pushed before scoring.

A reply that does not mark every step is set aside and asked again once, before anything is scored. A step still not marked counts as WATCHED in that reply, and the number of such lines is reported. A line asking for a try that the code cannot read is dropped, and the number is reported.

**Rules that use no model,** scored beside every arm:

- mark nothing; mark everything; mark the steps where no reading is taken;
- **one try a step**: the same number of tries, one at every step, on a thing that can still change later if the step lists one, else on any of its things, picked by chance. The step is marked if the try finds a size that spoils unseen. Its score is the exact average over every pick. Two reviewers, working apart, found that this rule does nearly as well as the model's own choice of tries. It is the bar for the model's part.

## What is counted

Per step, the four outcomes: catch, miss, false alarm, right.

Per rig, for flat results made both ways:

- **A good idea, and a silent fault spoiled the run.** Every fault the machine finds that spoils unseen is one case: one thing, one size, one direction. It is **saved** if its step is marked. The share saved is taken per rig, then averaged over rigs.
- **A bad idea, and the run was fine.** The cost is the **needless re-examinations**: marked steps that are in fact watched.

With no process, every flat result is believed: no good idea is saved and nothing is re-examined.

## The rule

On 30 counted rigs. One look. Both must hold.

- **Against plain asking.** The process gets fewer steps wrong than `plain`, by more than luck would give 1 time in 20. And it is not a trade: it is not worse on misses, and not worse on false alarms, by more than luck would give 1 time in 5.
- **Against one try a step.** The process gets fewer steps wrong than that rule, by more than luck would give 1 time in 20, and it is not worse on misses by more than luck would give 1 time in 5. False alarms are reported beside it. A try cannot raise one, so that rule has none.

"More than luck" is an exact test on the 30 per-rig differences: if the two were equally good, each rig's difference could as well have had the other sign. The likely range of the difference is reported beside each verdict.

A fail stays a fail. If the spares run out before 30 rigs are kept, the rule is not read.

What each outcome would allow one to say:

- **Pass:** on rigs a model wrote, with every fault listed and perfect tries, a model that writes the workings and chooses what to break marks the steps to re-examine better than asking it plainly, and better than spending the same tries without thought.
- **Fails against plain asking:** even with tries, the process did not beat asking.
- **Fails against one try a step only:** the tries do the work. The model's part is not shown.
- **Not in any case:** that this works in a lab, or that it tells a failed idea from a failed run.

## Said beforehand

Each by the same test, with the same four wordings: clear improvement; fewer steps wrong, but a trade; does worse; no clear difference.

- **Tries alone** (`plain-tries`) against plain asking, and against one try a step.
- **Workings alone** (`workings`) against plain asking.
- **Workings on top of tries** (`workings-tries` against `plain-tries`). If this shows no clear difference, 30 rigs cannot tell whether writing the workings adds to the tries.
- **The model's own tries with no reasoning.** For each arm with tries, a step marked only where a try hit in two of three replies.
- **The false notes.** How many of the steps with a false note each arm still marks BLIND. The one-try rule keeps some by chance (3.6 of 6 in the trial), so that is the number to compare with.
- **Two writers must agree.** The counts are also given with a step marked when any one of three replies says BLIND. This pools three sets of tries. Not in the rule.
- **Later change.** Catches on steps blind only through a later change.
- **The shape of the published run.** Catches on blind steps where a bigger fault is shown by a reading and a smaller one passes.
- **Nothing reads it.** Catches on blind steps where every thing that hides a fault is one no reading responds to at all. Some of these may be the thing the experiment measures, which the brief forbids but code cannot check.

## The order

1. Engine, self-test, prompts, draft rules, an uncounted trial on six rigs from the seventh run. Done.
2. Three review passes, before any counted rig. Done.
3. Mend, and the trial again. A fourth reviewer checked the mends and found three more things. Mended, and the trial again. A fifth check of that last mend found one more thing. Mended.
4. This file is pushed as final. Then 30 rigs are made, one per kind in `kinds.json`. A rig is sent back once, with the reason, if it breaks the form, fails with an error when a number is off, takes a reading on some runs and not others, cannot be spoiled at all, or runs too long. A kind the world-maker declines twice is dropped. A rig is kept only if it has at least one blind and one watched step; otherwise it is set aside in silence. A dropped kind is replaced by the next spare.
5. Rigs and sheets pushed. First calls made and pushed. Tries run by the machine and pushed. Deciding calls made and pushed. Score run once.
6. One review of the count.

## Improving the process, honestly

The process may be changed between tests, never during one. Errors are sorted by cause on rigs already seen. The process is changed. The changed process is scored only on rigs it has never seen. That was done once here: see the trial below.

## What is assumed

- **Every listed thing can be set off on purpose, by any size,** and **a treatment known to work exists** to run each try with.
- **A try is exact,** and **readings are never noisy or wrong.**
- **Re-examining a step finds a fault there if there is one,** and the fault is still there to find. A hand shift weeks ago may leave nothing.
- **One thing is off at a time.**
- **A later change is charged to the step that owns the thing,** not to when it happened.
- **Blind here means a large fault.** In the trial no step was blind below about 5 times the small error.
- **The rigs are a model's idea of a rig.** Nobody checked them against a lab.
- **The sheet lists what can go wrong, and names it.** A lab's own sheet does not. A name such as `thermostat_off_c` already says a reading shares an error with what it measures, and the mark "can still change later" points at the riskiest things. Every arm sees this, so it does not tilt the arms. It limits what carries over.
- **Both agents are models from one maker.**

## How this could fail or fool us

- **The tries hand over part of the answer.** So beating plain asking is expected, and by itself shows little. That is why the rule also asks the process to beat one try a step.
- **A clean try gives false comfort** about the other things at its step. In the first trial the model cleared whole steps on one clean try.
- **The arms with tries get two calls** and re-read their own first reply. There is no "plain, asked twice".
- **Each of three replies has its own tries,** against one set for the one-try rule. A step is still marked only when two replies agree.
- **There is no sheet without notes,** so the counts cannot show what a note changed.
- **The answer key can still be wrong** where a rig is oddly built. The side counts above are there to show it.
- **The trial rigs came from the seventh run,** whose weak points I had already seen. The counted rigs are new.

## The trial, uncounted

Six rigs from the seventh run, 48 steps, 26 blind, 155 things. Run again after every mend; these are the last.

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| `plain` | 16 | 10 | 6 | 16 |
| `workings` | 14 | 12 | 4 | 18 |
| `plain-tries` | 24 | 2 | 1 | 21 |
| `workings-tries` (the process) | 22 | 4 | 0 | 22 |
| The process's own tries, no reasoning | 19 | 7 | 0 | 22 |
| One try a step | 17.25 | 8.75 | 0 | 22 |

Six rigs are too few for the luck test to say much. On these rigs writing the workings adds nothing to the tries. The process stays as declared, and tries alone are read by the same test.

## What the trial and the reviews changed

**From the first trial.** A try was first a single run at one size. A try that showed nothing was read as safe, and misses went up. A try now covers every size. Those replies are in `replies/trial-single-tries`.

**From three reviews** (a bench scientist, a statistician, a software tester), before anything counted:

- **The answer key was doubtful.** A later change could land between the last step's work and the reading of the result, which made steps blind that are not. Later changes now stop before the last step's work. The rig-writer is also told not to let a late change reach back into a period that has ended.
- **The grid of sizes stepped over a real window again** (trial rig 07, step 7, between 29.65 and 29.71 times). Crossings of the flat line are now found by halving.
- **The rival was too weak.** "Tries at random" was replaced by one try a step.
- **The rule could fail on a technicality.** A try cannot raise a false alarm, so "no more false alarms than the rival" allowed almost none. That clause now applies against plain asking only, and "not a trade" is judged by the luck test, not by raw totals.
- **The model chose its tries no better than the one-try rule, and cleared steps on one clean try.** The prompt now says how to spread the tries and that a clean try clears one thing. This is a change to the process made on seen rigs. The replies from before it are in `replies/trial-before-review`, with `results-trial-before-review.json`.
- **A try was described too kindly.** The section "What a try is, and is not" was added.
- **Smaller mends:** a reply that misses a step is asked again once; more ways of writing a line are read; a note no longer lands on a step with no reading; a kind declined on its second try is dropped; the luck test no longer rounds; the rigs went from 20 to 30. A reviewer's simulation put the chance of seeing a gain like the first trial's at about 4 in 5 with 20 rigs and 9 in 10 with 30.

**From the fourth review,** of the mends:

- **The same doubt in another place.** A thing was set off after its own step's work. If that work also measured something and stored it, the stored measurement was taken before the fault and could not show it. In trial rig 01 the last step sets how much of the beam is clipped and reads the control wells: a clipped beam passed unseen, though the controls would have shown it. A fault left by a step's own work is now seen by whatever that work measures. Rig 01's last step is no longer blind.
- **The stop for a rig that runs too long was swallowed** by the new code for crossings. Mended.
- **The "nothing reads it" count looked at one moment only.** It now looks at every moment.
- **A fifth check** found that the two runs of a step's work could share a list. Each now starts from its own full copy. No rig so far holds a list, so no answer changed.
- **The seventh run's answer key had the same doubt.** Under the mended key, 64 of its 117 steps are blind, not 67. Its declared score stands as run.
- The replies from before these mends are in `replies/trial-before-last-review`, with `results-trial-before-last-review.json`.
