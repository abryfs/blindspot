# Seventh run: the question with its missing half, on rigs that are running code

**Status: mended after three reviews. Waiting for a fourth reviewer to check the mends. Nothing counted has been made or run.**

## The question

From Exin Therapeutics' job posting:

> How can it distinguish a failed hypothesis from a poorly executed experiment?

A result comes back flat. Did the idea fail, or did the run? Their founder's published run shows the shape of it: a stage adjusted by hand during a hold, away from the zero its controller counts from. A big slip was refused. The same slip made smaller would have been refused by nothing.

## What is under test

The idea: ask of every step **"how do you know that happened, and how do you know it stayed that way?"** A step where nothing separate looked is a blind spot.

Three things are asked of it, in this order of how much they would teach.

1. **On a protocol sheet, does the question do better than asking plainly?** A sheet says what is done at each step and which readings are taken. It does not say how any reading gets its number. This is what a lab has, and it is where the question has room to help.
2. **How much is lost between knowing the mechanism and having only the sheet?**
3. **With the whole mechanism on the page as code, does the question find the blind steps at all?** This is the floor. The trial says a model reading the code is already near the ceiling, with or without the question, so a pass here is expected and by itself shows only that the setup works.

## Who does what

- **The world-maker**, a model (`opus`), writes each rig as code from `prompts/worldmaker.txt`. It never sees the question, a mapper prompt or a reply. It is never told what the machine measures.
- **The machine**, plain code (`src/blindspot/coderig.py`), runs each rig many times with one true number off. No model takes part.
- **The mapper**, a different model (`sonnet`), marks each step BLIND or WATCHED. It never sees the machine's answer.

## A rig

A rig keeps two sets of numbers. `w` is what is physically true. `d` is what the devices and people hold: set points, counts, stored zeros. Each step has an act, which does the step, and may have a check, which holds the looks taken at that step. A look compares a number with a range. A check only looks: it cannot change anything. The result is read in the last step, after its act and before its looks. A result below `FLAT` is read as "no effect". Each true number belongs to one step, and the rig says which of them can still change after their step is done.

## The sealed answer

A fault is one true number, off in one direction, by one of 103 sizes from 1 to 100 times its typical small error (about 5% apart).

- A number that can change later is tried at every moment up to the reading of the result.
- Any other number is tried at every moment until its own step's act is done, which is before that step's looks. After that it stays.

A fault **spoils** if, at some moment, it makes a real effect come out below `FLAT`. It is **unseen** if, at some moment, it spoils while every look in the whole run stays in range. A look counts whether or not it stops the run, and the run always goes on. A value exactly on the edge of a range is in range. A fault counts once, however many moments it is tried at.

**A step is blind if some fault to a number it owns is unseen.** Otherwise it is watched.

The engine reproduces answers worked out by hand on five hand-made rigs (`tools/selftest.py`), three of them written by the reviewer who rebuilt the engine independently.

## What the mapper is asked

Two views of the same rig:

- **Code:** the rig's program with comments removed.
- **Sheet:** the steps and the readings taken at each, with their accepted ranges, cut from the same program by code. No model writes it.

Every prompt says how to read the view and gives the same plain goal: *a step is BLIND if it could go wrong so that a real effect reads as no effect and nothing in the run would show it.* The arms differ in one paragraph on how to decide.

| Arm | View | How to decide |
|---|---|---|
| `question2` | code | The question with both halves, the three answers, what "separate" means |
| `question1` | code | The question as it stood before, without the second half |
| `plain` | code | Nothing |
| `spelled` | code | The machine's exact definition, as a ceiling |
| `sheet-question2` | sheet | The question with both halves |
| `sheet-plain` | sheet | Nothing |

Each rig goes to each arm three times. A step is marked when two of three replies say BLIND. Replies and reasons are pushed before scoring.

**Rivals that understand nothing,** reported beside every arm: `probe` runs the same faults but reads no range and no `FLAT` (it marks a step if a fault changes the result while no look's value changes); `names` marks a step unless a check reads one of its true numbers by name; mark nothing; mark everything.

## What is counted

Per step, the four outcomes: catch, miss, false alarm, right.

Per rig, the main question. Of the faults that spoil the run, so that a good idea comes back flat, the share that nothing shows: with the rig as it is, with a check on each step marked, with the same number of checks at random, and with the same number placed as well as possible. An added check on a step shows every fault to what that step owns.

The results give one row per rig, then the totals, so no single rig can hide.

## The rule for the floor

On 15 counted rigs, for `question2` reading the code. All three must hold. One look at 15 rigs: no extension.

- **A.** In at least 12 of the 15 rigs, its checks leave fewer spoiling faults unseen than the same number placed at random. A tie does not count.
- **B.** Over all rigs it catches at least two thirds of the blind steps.
- **C.** Over all rigs it marks at most a third of the steps that are really watched.

A fail stays a fail. If `plain` also passes this rule, the result reads: **the written-out rig does the work, not the question.**

## Said beforehand

These are the parts worth learning. Each has an answer fixed in advance.

- **The question against plain asking, on the sheet.** The question adds something if `sheet-question2` gets fewer steps wrong than `sheet-plain` in at least 6 more rigs than the reverse. Otherwise: no difference shown. Its false alarms are reported beside this, because in the trial the question doubted more steps on the sheet than plain asking did.
- **The same on the code.** If `plain` is right on 95% of steps, this is "not answered: no room".
- **Sheet against code.** Catches and false alarms for `sheet-question2` and `question2` side by side. The gap is what knowing the mechanism is worth.
- **The second half.** `question2` against `question1` on steps blind only through a later change. With fewer than 10 such steps, or with `question1` catching all of them: not answered.
- **The rivals.** If `probe` gets fewer steps wrong than `question2`, then for a rig that exists as code, running it with faults beats asking.

## The order

1. Engine, self-test, prompts, draft rules. Done.
2. An uncounted trial. Done, twice; the scores were seen.
3. Three review passes before any counted rig: a statistician on the rules, a software tester who rebuilt the engine, a bench scientist on the rigs. Done. What they found and what was changed is at the end of this file.
4. A fourth reviewer checks the mends. Mend again if needed.
5. This file is pushed as final. Only then: 5 warm-up rigs (a lab said to have covered everything) and 15 counted rigs, one per kind in `kinds.json`.
6. A rig that breaks the form or fails with an error is sent back once with the reason. A rig is kept only if the machine finds at least one blind and one watched step; a rig that fails this is set aside without a word to the world-maker, and the next spare kind is used.
7. Rigs pushed. Mapper asked. Replies pushed. Score run once.
8. One more review, of the count only.

## What is assumed

- **On the code view, the rig's workings are fully on the page.** No lab has its rig written out like this. The sheet view is closer to what a lab has.
- **On the sheet view, a reading's name may not say what it senses.** The mapper can then be marked wrong for something it could not know. That is the real situation, and it is why the sheet is not in the rule for the floor.
- **The rigs are a model's idea of a rig.** Nobody checked a number in them against a lab. The world-maker also decides which numbers can change later, which step owns each, and what a typical small error is.
- **Blind here mostly means big faults.** In the trial nearly every unseen fault was 10 or more times the typical small error, and a large fault can send a number to a value no real rig could reach.
- **One number is off at a time,** and every spoiling fault counts the same.
- **A reading that is only saved counts as seen,** although nobody compares it during the run.
- **The result is one number.** A reversed result, or one where both arms are dead, reads as "no effect".
- **An added check is perfect** and never trips by mistake. So a fine run is never blamed, and blaming the rig for a bad idea cannot show at the level of a run. Rule C and the equal number of random checks are the guard.
- **The world-maker's brief has an example,** a kettle, which shows one reading through its own offset, one coarse reading and one number nobody looks at. The trial rigs copied its shape.
- **Both agents are models from one maker.**

## What the three reviews found, and what was changed

| Found | Changed |
|---|---|
| The machine tried five sizes of fault while the mapper was told "1 to 100 times". Faults in between were missed, so both trial "false alarms" were the mapper being right. All three reviewers found this. | 103 sizes. |
| Every prompt stated the machine's exact definition of blind, so the question had nothing to add and all prompts gave identical marks. | Prompts give only the plain goal. The exact definition is one separate arm. |
| With the mechanism on the page the mapper is at the ceiling, and working out what each reading senses, the hard part in a lab, was done beforehand. | The sheet view, cut by code from the same rig. |
| A pass could be earned by catching a quarter of the blind steps. The mechanical rival was too weak to mean anything. | Rule B: two thirds of blind steps. A stronger rival, `probe`. Rivals reported, not in the rule. |
| "15 more rigs if close" more than doubled the chance of a pass. | One look at 15. |
| The same fault was counted once per moment, so steps with drifting numbers weighed many times over. | A fault counts once. |
| A fault that made the code fail was dropped, which could hide a blind step. | Any rig with such a failure is sent back. |
| A rig could reach outside the engine, remember between runs, or change things from inside a check. | Only plain arithmetic is allowed. Every run starts fresh. Checks get copies and may not change them. |
| Sending a rig back with "every step came out covered" told the world-maker what the machine measures. | Such a rig is set aside in silence and a spare kind is used. |
| The rig shaped like the published run claimed how the travel limit sees a shift. | Its summary now says that part is assumed. |
| Too few steps blind only through a later change to test the second half. | A floor of 10 such steps, below which it is "not answered". |

The first trial and its replies are kept as `rigs/trial-first`, `replies/trial-first` and `replies/known-first`. The trial was repeated after the mends (`rigs/trial`, `replies/trial`, `replies/known`). On its 47 steps the four code arms got 46 or 47 right; `sheet-question2` got 34 right with 8 false alarms; `sheet-plain` got 38 right with 3.
