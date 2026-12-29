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

A rig is 6 to 9 steps. Each step has one quantity that must be right, and a window: how far off it may be before the experiment can no longer show an effect. Instruments give numbers for those quantities. For each instrument the rig says when it is read, the smallest error it can tell, whether the run stops when its number is off or the number is only logged, and, in the world-maker's own sentence, how it gets its number.

The rig also carries two labels for each instrument that the machine runs on: whether its number comes from the quantity itself or from what the device was told to do, and which shared things its own reading relies on (a zero, a clock, a power supply, a batch). **The mapper is not shown these two labels.** They are the answer it has to work out from how the instrument is said to work.

## The sealed answer

The machine breaks every rig the same way. One thing goes off at a time:

- each step's quantity, during the step,
- each step's quantity later on, where the rig says it can still change,
- each shared thing, at each moment after it is set.

Each by four sizes: just over what the step can bear, then 3, 10 and 30 times that.

**A step is a blind spot if, in at least one of these breaks, its quantity ends up outside its window and no instrument's number shows it.** Otherwise it is watched. A number that is only saved in the log counts as showing it, because it lets a flat result be judged afterwards. The world-maker does not say which steps are blind and neither does anyone else. It falls out of running the rig.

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

**Per rig, the main question.** Take every break that spoils the result. With a good idea, each of those runs comes back flat. If no number showed the break, the flat result is written down as "the idea failed". The count is the share of spoiling breaks that go unnoticed, four ways:

1. as the rig is,
2. with a check added on each step the mapper marked,
3. with the same number of checks placed at random (the average over every possible placing),
4. with the same number placed as well as they can be.

An added check is a separate look at one step's quantity at the end of the run. It notices anything over half the step's window.

Beside this, and not part of the pass rule: the same share for the rig as it is if only a stopped run counts, so that it can be seen how much rests on someone going back to the log.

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

- **The mapper is told, in a sentence, how each instrument works.** A real lab's notes often do not say even that. So this is the friendly case. A pass shows the question works when how each part works is on the page. It does not show a lab could supply that.
- **The world-maker's sentence and its two labels agree.** If a sentence leaves out something the label says, the mapper is marked wrong for something it could not have known. The misses are read afterwards for this.
- **A fine run is never blamed.** An added check is exact, so with a bad idea and a clean run every check comes back clean and the verdict is "the idea failed". This run therefore cannot show the second kind of error, blaming the rig for a bad idea, at the level of a run. It guards against it only through rule C and through giving random placing the same number of checks.
- **The world-maker's rigs are like real rigs.** They are a model's idea of a rig. Nobody checked them against a lab.
- **One thing breaks at a time,** and every break counts the same. Real faults come in clusters and some are far more common than others.
- **An added check works.** It is exact and never trips by mistake. So this run measures whether the mapper points to the right places. It does not measure what a real check would cost or miss.
- **The four sizes stand for all sizes.**
- **Both agents are models from one maker.** They may share habits. The machine's answer does not depend on either.
- **The rig shaped like the published run** uses four facts from the published account. Its steps, sizes and instruments are assumed for the example, are marked as such in the file, and say nothing about any lab's own rig. It is not in the count.

## What comes after

Step 2, only if this passes: real cases where a step failed silently and was traced later, and the published near miss as a sanity check. Not built.

## Changes after the trial for bugs

Made on 29 December 2026 after step 2, before any warm-up or counted rig existed. The trial replies were seen before these changes were made.

1. **What counts as seen.** The first version of the machine called a break seen only if the run stopped. That was a mistake against the agreed design and against the question: a separate reading saved in the log lets a flat result be judged afterwards. Now a break is seen if any instrument's number shows it. The trial showed the mistake: the mapper called such steps watched, with the reason that a separate reading was on record, and the machine called them blind.
2. **What the mapper is shown.** The first version of the description gave the mapper two labelled lines for each instrument: whether its number comes from the quantity itself, and which shared things it relies on. That hands over a large part of the answer. On the three trial rigs the question then caught 17 of 17 blind steps. The two lines were removed. The mapper now gets the world-maker's sentence on how the instrument works and has to work the rest out.
3. **The world-maker's brief** now asks for "one or two sentences on how it physically gets its number, naming anything it relies on to do so", so that what the labels say is also on the page.

The first trial replies are kept in `replies/trial-first` and `replies/story-first`. The trial was then repeated with the description as it now stands (`replies/trial`, `replies/story`). No pass rule and no prompt to the mapper was changed.

## Added after the run

The run and its review are in [RESULTS.md](RESULTS.md). Four sentences above are wrong and are left as written so the record stands.

- "The machine's answer does not depend on either" is false for the world-maker. The answer follows from the labels it wrote.
- The luck figures for rule A assumed an even chance per rig. They are too high.
- Rule B has no force. Random placing passes it too.
- The engine counts a shift in a shared thing once for every path it travels. That is a mistake, found by the review after the score was run. The engine is left as it was.
