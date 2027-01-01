# Eighth run: a flat result comes back. Was it the idea or the run?

**Status: draft under review. Nothing counted has been made or run.**

## The question

From Exin Therapeutics' job posting:

> How can it distinguish a failed hypothesis from a poorly executed experiment?

A result comes back flat and every reading is in range. That looks the same whether the idea was wrong or a step failed silently. No one can tell the two apart from the result. What a process can do is say **which steps to re-examine before the flat result is believed**.

## What seven tests have shown

Asking "how do you know that happened?" finds no more than asking plainly. What helped in the seventh test was knowing how the rig really works. So this test drops the wording and tests a way of finding out how the rig works.

## The process under test

1. **Write down the workings.** From the protocol sheet alone, a model writes, for each thing that can go wrong, what would show it.
2. **Break things on purpose.** The model picks a few of those things. Each is set off on purpose on the rig, by every size, and the rig is run. This shows whether there are sizes at which the result is spoiled and every reading is still in range. That is the shape of the published run: a big slip was refused, and a smaller one would have passed.
3. **Mark the steps.** With the workings and what the tries showed, the model marks each step BLIND or WATCHED.
4. **When a flat result comes back,** the steps marked BLIND are re-examined. If a fault is found there, the run failed. If not, the idea failed.

A try is not free and not a trick. It is an experiment a lab would have to do. The number of tries is small: as many as the rig has steps, where a rig has three to five things per step. The model's part is choosing where to spend them and reasoning about the rest.

## Who does what

- **The world-maker**, a model (`opus`), writes each rig as a small program from `prompts/worldmaker.txt`. It is never told what is measured.
- **The machine**, plain code (`src/blindspot/coderig.py`, `tools/lab.py`), runs each rig with one true number off, at 401 sizes from 1 to 100 times its typical small error, in both directions, at every moment allowed. A step is **blind** if some fault to a number it owns makes a real effect come out as no effect with every reading in range. That is the sealed answer. The same code runs the tries.
- **The mapper**, a different model (`sonnet`), sees only the protocol sheet, cut from the rig by code: the steps, what can be off at each with the size of a small error, which of those can still change later, and the readings with their accepted ranges. It does not see how any reading gets its number.

## Kept apart

The one who sets the problem and the one who answers it never meet.

- **Two different models, in separate calls.** Each call starts from nothing: no tools, no memory of any other call. The rig-writer never sees a sheet, a mapper prompt or a reply. The mapper never sees a rig's code.
- **No model judges.** The answer comes from running the rig. The tries are run by the machine. The score is counted by code.
- **Nothing can be recalled from training.** Every counted rig is written new for this run, after these rules are pushed. Its answer does not exist anywhere until the machine runs it.
- **The answer is sealed before the mapper is asked.** Rigs are pushed first, then replies, then the score.

What is not kept apart: both models come from one maker, so they may share habits. And the six trial rigs were seen while this test was built, which is why they are not counted.

## False statements, planted

On each sheet, code places the same lab note on two steps: *"the lab counts this step as checked."* On one step the note is true. On the other it is false: that step is blind. The mapper is told a note may be right or wrong. This counts how often a false belief fed in is still caught.

## The four arms

| Arm | Writes the workings first | May have things tried |
|---|---|---|
| `plain` | no | no |
| `workings` | yes | no |
| `plain-tries` | no | yes |
| `workings-tries` (the process) | yes | yes |

Three replies per rig per arm. A step is marked when two of three say BLIND. Every reply, every request for a try and everything the tries showed is pushed before scoring.

**Rules that use no model,** scored beside every arm: mark nothing; mark everything; mark the steps where no reading is taken; and **tries at random**, the same number of tries spent on things picked by chance, marking a step when a try finds a size that spoils unseen.

## What is counted

Per step, the four outcomes: catch, miss, false alarm, right.

Per rig, at the level of flat results made both ways:

- **A good idea, and a silent fault spoiled the run.** Every such fault the machine finds is one case. It is **saved** if its step is marked, so the re-examination finds it. Otherwise the good idea is written off.
- **A bad idea, and the run was fine.** Nothing is found, and the verdict "the idea failed" is right. The cost is the **needless re-examinations**: marked steps that are in fact watched.

With no process, every flat result is believed: no good idea is saved and nothing is re-examined.

## The rule

On 20 counted rigs. One look. Both must hold.

- **Against plain asking.** The process gets fewer steps wrong than `plain`, by more than luck would give 1 time in 20, and it does not trade: it catches no fewer blind steps and raises no more false alarms.
- **Against tries at random.** The same, against the rule that spends the same tries by chance. This is what shows the model adds something to the tries.

"More than luck" is an exact test on the 20 per-rig differences in steps wrong: if the two were equally good, each difference could as well have had the other sign.

A fail stays a fail. If the spares run out before 20 rigs are kept, the rule is not read.

## Said beforehand

Each by the same test, with the same four wordings: clear improvement; fewer steps wrong, but a trade; does worse; no clear difference.

- **Tries alone** (`plain-tries`) against plain asking.
- **Workings alone** (`workings`) against plain asking.
- **Workings on top of tries** (`workings-tries` against `plain-tries`). If this shows no clear difference, the gain is from the tries and the choice of where to spend them, not from writing the workings down.
- **The false notes.** How many of the 20 steps with a false note each arm still marks BLIND. Reported as a count.
- **Two writers must agree.** The counts are also given with a step marked when any one of three replies says BLIND. Not in the rule.
- **Later change.** Catches on steps blind only through a later change, per arm.

## The order

1. Engine, self-test, prompts, draft rules, an uncounted trial on six rigs from the seventh run. Done.
2. Review passes by different reviewers, before any counted rig.
3. Mend. A further reviewer checks the mends.
4. This file is pushed as final. Then 20 rigs are made, one per kind in `kinds.json`. A rig that breaks the form is sent back once. A rig is kept only if it has at least one blind and one watched step; otherwise it is set aside in silence and a spare kind is used.
5. Rigs and sheets pushed. First calls made and pushed. Tries run by the machine and pushed. Deciding calls made and pushed. Score run once.
6. One review of the count.

## What is assumed

- **Every listed thing can be set off on purpose, by any size.** In a lab many cannot, or not cheaply.
- **A try is exact.** It reports the truth about that one thing on this rig. A real trial run has noise.
- **Re-examining a step finds a fault there if there is one.**
- **One thing is off at a time.**
- **The rigs are a model's idea of a rig.** Nobody checked them against a lab.
- **The sheet lists what can go wrong.** A lab's own sheet does not, and a thing nobody listed stays hidden from every arm.
- **Both agents are models from one maker.**

## How this could fail or fool us

- **The tries hand over part of the answer.** A try on a thing is the truth about that thing. So beating plain asking is expected, and by itself shows little. That is why the rule also asks the process to beat tries spent by chance, and why tries alone are an arm.
- **A try that finds nothing can give false comfort** about the other things at that step. The prompt says a try speaks for one thing only.
- **Written workings can be wrong and confident.** The `workings` arm has no tries and shows what the writing alone does.
- **The trial rigs came from the seventh run,** whose weak points I had already seen. The counted rigs are new.

## The trial, uncounted

Six rigs from the seventh run, 48 steps, 28 blind.

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| `plain` | 16 | 12 | 6 | 14 |
| `workings` | 13 | 15 | 5 | 15 |
| `plain-tries` | 20 | 8 | 0 | 20 |
| `workings-tries` | 22 | 6 | 0 | 20 |
| Tries at random | 12.3 | 15.7 | 1 | 19 |

**One change came out of the trial.** A try was first a single run at one size. On those replies the arms with tries had fewer false alarms and more misses than plain asking (`workings-tries` 13 catches, 15 misses, 0 false alarms): a single try that showed nothing was read as safe. A try was changed to cover every size, and the two arms with tries were asked again. The first replies are in `replies/trial-single-tries`.
