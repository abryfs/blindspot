# Seventh run: the question with its missing half, on rigs that are running code

**Status: draft under review. Nothing counted has been made or run.** This file becomes the rules when the review passes are done and it is pushed with this line changed.

## The question

From Exin Therapeutics' job posting:

> How can it distinguish a failed hypothesis from a poorly executed experiment?

A result comes back flat. Did the idea fail, or did the run? Their founder's published run shows the shape of it: a stage adjusted by hand during a hold, away from the zero its controller counts from. A big slip was refused. The same slip made smaller would have been refused by nothing.

## The one claim under test

Given how a rig really works, asking of every step **"how do you know that happened, and how do you know it stayed that way?"** finds the steps where a silent fault makes a good idea look failed. It does so better than a mechanical rule that understands nothing, and better than placing checks at random.

## What is new since the sixth run

| The sixth run's fault | What this run does |
|---|---|
| The answer key ran on labels a model wrote, which could disagree with the sentences the mapper read | A rig is a small program. The machine gets the answer by running it. The mapper reads the same program. There are no labels. |
| The engine worked out by arithmetic how an error travels, and counted some errors twice | Nothing is worked out. The rig's own code is run with one number knocked off. |
| The engine was reviewed after the score | Three reviewers attack the rules, the engine and the trial rigs before any counted rig exists. |
| The question did not ask about time | The question has a second half. The old question runs beside it. |
| A rule that read no sentence did nearly as well | A mechanical rule runs beside it, and beating it is part of the pass rule. |

## Who does what

- **The world-maker**, a model (`opus`), writes each rig as code from `prompts/worldmaker.txt`. It never sees the question, the mapper's prompts or a reply.
- **The machine**, plain code (`src/blindspot/coderig.py`), runs each rig many times with one true number knocked off. No model takes part.
- **The mapper**, a different model (`sonnet`), reads the rig's code with comments removed and marks each step.

## A rig

A rig keeps two sets of numbers. `w` is what is physically true. `d` is what the devices and people hold: set points, counts, stored zeros. Each step has an act, which does the step, and may have a check, which holds the looks taken at that step. A look compares a number with a range. The result is read in the last step. A result below `FLAT` is read as "no effect". Each true number belongs to one step, and the rig says which of them can still change after their step is done.

## The sealed answer

The machine knocks one true number off, by 1, 3, 10, 30 or 100 times its typical small error, up or down, at one moment. A number that can change later is knocked at every moment up to the reading of the result. Any other number is knocked only up to the end of its own step.

A knock **spoils** the run if a real effect then comes out below `FLAT`. It is **seen** if any look, at any step, falls out of its range, whether or not that look stops the run.

**A step is blind if some knock to a number it owns spoils the run unseen.** Otherwise it is watched.

## What the mapper is asked

Every prompt gives the same account of how to read a rig, what can go wrong, and what BLIND and WATCHED mean (`prompts/reading.txt`). They differ in one paragraph on how to decide.

- `question2`, the one under test: the question with both halves, the three answers, and what "separate" means.
- `question1`: the question as it stood before, without the second half.
- `plain`: no paragraph at all.

Each rig goes to each prompt three times. A step is marked when two of three replies say BLIND. Replies and reasons are pushed before scoring.

**The mechanical rule** marks a step blind unless some check reads one of its true numbers by name. It understands nothing.

## What is counted

Per step, the four outcomes: catch, miss, false alarm, right.

Per rig, the main question. Of the knocks that spoil the run, so that a good idea comes back flat, the share that nothing shows: with the rig as it is, with a check on each step the mapper marked, with the same number of checks at random, and with the same number placed as well as possible. An added check on a step shows every knock to what that step owns.

## The pass rule

On 15 counted rigs, for `question2`. All three must hold.

- **A.** In at least 12 of the 15 rigs, its checks leave fewer spoiling knocks unseen than the same number placed at random. A tie does not count.
- **C.** Over all rigs it marks at most a third of the steps that are really watched.
- **D.** Over all rigs it gets fewer steps wrong (misses plus false alarms) than the mechanical rule.

If A comes out at 9, 10 or 11 with C and D holding: 15 more rigs, bar 21 of 30. Then, at 17 to 20: 15 more, bar 30 of 45. That is the end. A fail stays a fail.

**Said beforehand, and not part of the pass rule:**

- `question2` will catch more of the steps that are blind only through a later change than `question1` does. If it does not, the second half adds nothing.
- `question2` against `plain` is reported as it comes. In two earlier runs plain asking did as well. If it does again, the wording is not what does the work.

## The order

1. Engine, self-test on hand-made rigs with known answers, prompts and this draft. Done.
2. A trial for bugs on three throwaway rigs and the hand-made rigs. Done; the scores were seen.
3. **Three review passes**, each by a separate reviewer with a different brief: the rules and the pass bar; the engine, rebuilt independently; the rigs and whether the test bears on the question. Their findings and what was changed are listed at the end of this file.
4. Mend. A fourth reviewer checks the mended version. Repeat until a pass finds nothing serious.
5. This file is pushed as final. Only then: warm-up rigs (5, from a lab said to have covered everything) and counted rigs (15 kinds from `kinds.json`, one each). A rig is kept if it runs, keeps the form, and the machine finds at least one blind and one watched step. A rig that fails is sent back once. A kind that fails twice is replaced by the next spare.
6. Rigs pushed. Mapper asked. Replies pushed. Score run once.
7. One more review, of the count only.

## What is assumed

- **The rig's workings are fully on the page, as code.** No lab has its rig written out like this. A pass shows the question works when how each part works is known. It does not show a lab could supply that.
- **The rigs are a model's idea of a rig.** Nobody checked them against a lab.
- **One number is off at a time,** and every spoiling knock counts the same.
- **An added check is perfect** and never trips by mistake. So a fine run is never blamed, and the second kind of error, blaming the rig for a bad idea, cannot show at the level of a run. Rule C and the equal number of random checks are the guard.
- **Both agents are models from one maker.**
- **The world-maker decides which numbers can change later and which step owns each.** The mapper reads the same lists, so the two cannot disagree, but the lists can be wrong about real rigs.
