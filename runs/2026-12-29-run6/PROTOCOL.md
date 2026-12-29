# Sixth run: the main question, on rigs we control

Written on 29 December 2026, before any rig was made and before any model was asked anything. The rules were talked through with the project's owner on a call the same day and are written down here so they cannot be bent afterwards.

## The question

It comes from a job posting by Exin Therapeutics:

> How can it distinguish a failed hypothesis from a poorly executed experiment?

A result comes back flat. Did the idea fail, or did the run? Their founder's published run shows the shape of it. A stage was adjusted by hand during a hold, which moved it away from the zero its controller counts from. The next move came out at 34 mm on a 30 mm rig and was refused, and the agent read that refusal correctly. That is the system working. The case this project is about is the same slip made smaller: nothing is refused, every part reports success, and a flat result reads as an idea that failed.

The idea under test is one question, asked of every step before a run: **how do you know that happened?** A step where nothing separate looked is a blind spot.

Tests 1 to 3 put that question to written methods and it marked most steps. Tests 4 and 5 drifted to a lookup against a list of known faults. This run goes back to the question itself.

## Who does what

Three parties, kept apart.

- **The world-maker**, a model (`opus`). It describes rigs, one call per rig, from the brief in `prompts/worldmaker.txt`. It never sees the question, the mapper's prompts or any mapper reply.
- **The machine**, plain code (`src/blindspot/rig.py`). It turns a rig into a small simulation, breaks each quantity in turn, and records whether the result is spoiled and whether anything stops the run. Its record is the sealed answer. No model takes part.
- **The mapper**, a different model (`sonnet`). It sees a rig as described by code and one prompt. It never sees the machine's answer, the world-maker's brief or the other rigs.

A third model set this up and can see everything. It writes no rig for the count and marks no step.

## A rig

A rig is 6 to 9 steps. Each step has one quantity that must be right, and a window: how far off it may be before the experiment can no longer show an effect. Instruments give numbers for those quantities. For each instrument the rig says when it is read, whether its number comes from the quantity itself or from what the device was told to do, which shared things its own reading relies on (a zero, a clock, a power supply, a batch), the smallest error it can tell, and whether the run stops when its number is off or the number is only logged.

## The sealed answer

The machine breaks every rig the same way. One thing goes off at a time:

- each step's quantity, during the step,
- each step's quantity later on, where the rig says it can still change,
- each shared thing, at each moment after it is set.

Each by four sizes: just over what the step can bear, then 3, 10 and 30 times that.

**A step is a blind spot if, in at least one of these breaks, its quantity ends up outside its window and nothing stops the run.** Otherwise it is watched. The world-maker does not say which steps are blind and neither does anyone else. It falls out of running the rig.

## What the mapper is asked

`prompts/question.txt` is the question as the README already states it: the question, the three answers, and the paragraph on what "separate" means. Nothing was added to fit this test. The mapper replies one line per step: WATCHED or BLIND, and its reason.

`prompts/plain.txt` is the rival. It asks only whether something could go wrong at each step in a way nothing would show. It is reported beside the question and is not part of the pass rule.

Each rig is put to each prompt three times. A step counts as marked when at least two of the three replies say BLIND. A step with no line in a reply counts as WATCHED in that reply.

The mapper's replies, with its reasons, are saved and pushed before any scoring. The reasons are read afterwards. They cannot change the score.

## What is counted

**Per step, the four outcomes.**

| | Marked blind | Marked watched |
|---|---|---|
| The machine says blind | catch | miss |
| The machine says watched | false alarm | right |

"No process" marks nothing: every blind step is a miss.

**Per rig, the main question.** Take every break that spoils the result. With a good idea, each of those runs comes back flat. If nothing stopped the run, the flat result is written down as "the idea failed". The count is the share of spoiling breaks that go unnoticed, four ways:

1. as the rig is,
2. with a check added on each step the mapper marked,
3. with the same number of checks placed at random (the average over every possible placing),
4. with the same number placed as well as they can be.

An added check is a separate look at one step's quantity at the end of the run. It notices anything over half the step's window.

## The pass rule

On 15 counted rigs, all three must hold. Failing any one is a fail.

- **A.** In at least 12 of the 15 rigs, the mapper's checks leave fewer spoiling breaks unnoticed than the same number placed at random. A tie does not count.
- **B.** Averaged over the rigs, the mapper's checks cut the unnoticed share to half or less of what it is with the rig as it is.
- **C.** It does not doubt everything: over all 15 rigs, it marks at most a third of the steps the machine shows to be watched.

**A close call.** If A comes out at 9, 10 or 11 with B and C holding, 15 more rigs are made and the bar is 21 of 30. If that comes out at 17 to 20, 15 more, and the bar is 30 of 45. That is the end. There is no stopping early because it looks good.

**A fail stays a fail.** It is written down with the mapper's reasons. If the question or the prompt is changed, that is a new test on fresh rigs.

These numbers are choices, made now. By luck alone a mapper would clear 12 of 15 about 1 time in 57, 21 of 30 about 1 in 47, and 30 of 45 about 1 in 56.

## The order

1. This file, the code, the prompts and the list of rig kinds (`kinds.json`) are pushed.
2. **A trial for bugs.** The rig shaped like the published run (`rigs/story.json`) and two trial rigs go through every stage. It is not counted. If the code or a prompt has to change, the change is listed at the end of this file and pushed before step 3.
3. **The warm-up.** Five rigs from a lab said to have covered everything. The machine keeps only rigs where it finds no blind spot. The mapper is asked about them. If it marks more than a third of their steps, it is marking out of habit, and that is reported beside the result.
4. **The counted rigs.** Fifteen kinds, one rig each. A rig is kept only if it fits the form and the machine finds at least one blind step and at least one watched step. A rig that fails is sent back to the world-maker once with the reason. A kind that fails twice is replaced by the next spare kind. The kept rigs are pushed before the mapper sees any.
5. The mapper is asked. Its replies are pushed.
6. The score is run once.
7. An independent reviewer is told to attack the result. Its findings go in the results.

## What is assumed

Said plainly, because each of these could be wrong.

- **The rig tells the mapper how each instrument gets its number.** A real lab's notes often do not. So this is the friendly case. A pass shows the question works when the facts are on the page. It does not show a lab could supply them.
- **The world-maker's rigs are like real rigs.** They are a model's idea of a rig. Nobody checked them against a lab.
- **One thing breaks at a time,** and every break counts the same. Real faults come in clusters and some are far more common than others.
- **An added check works.** It is exact and never trips by mistake. So this run measures whether the mapper points to the right places. It does not measure what a real check would cost or miss.
- **The four sizes stand for all sizes.**
- **Both agents are models from one maker.** They may share habits. The machine's answer does not depend on either.
- **The rig shaped like the published run** uses four facts from the published account. Its steps, sizes and instruments are assumed for the example, are marked as such in the file, and say nothing about any lab's own rig. It is not in the count.

## What comes after

Step 2, only if this passes: real cases where a step failed silently and was traced later, and the published near miss as a sanity check. Not built.
