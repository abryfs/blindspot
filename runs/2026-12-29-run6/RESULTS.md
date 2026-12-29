# Sixth run: results

29 December 2026. The rules are in [PROTOCOL.md](PROTOCOL.md) and were pushed before any rig existed.

## Read this first

The question, from Exin Therapeutics' job posting: how can it distinguish a failed hypothesis from a poorly executed experiment? This run put the idea, asking "how do you know that happened?" of every step, to 15 rigs built in code.

- **By the rules and the code as pushed, the result is a fail.**
- **An independent review then found a fault in the code that makes the sealed answer.** With that fault mended, the same replies pass by the same rule. With one more reading that is just as fair, they come out "not settled".
- **So this run does not say whether the question works.** The fail is not clean, and a pass would not have been clean either.

It still taught four things, and they are the same however the code is read:

1. **The question does not ask about time.** Every one of its misses is a step where a good reading was taken and the quantity could change afterwards.
2. **Asking plainly does as well as the question.** That is the second time (it was also so in the first run).
3. **A sealed answer made by code is only as good as what the code runs on.** Here it ran on labels a model wrote, and some of those labels disagree with the same model's own sentence.
4. **The test's own engine has to be attacked before the counted run, not after.**

## What was run

| Who | What it did |
|---|---|
| World-maker, a model (`opus`) | Wrote 15 lab rigs: steps, shared things, instruments. Never saw the question. |
| The machine, plain code | Broke every quantity in turn, at four sizes, and recorded whether any instrument's number showed it. A step is blind if it can be spoiled with no number showing it. |
| Mapper, a different model (`sonnet`) | Saw each rig in words and marked every step WATCHED or BLIND. Three replies per rig; a step is marked when two say BLIND. |
| Score, plain code | Compared the two. Run once. |

182 model calls, $7.88, no tools.

## The count, as declared

**The main question.** Take every break that spoils the result. With a good idea, each of those runs comes back flat. If no number shows the break, the good idea is written off. The share written off, averaged over the 15 rigs:

| | Share written off |
|---|---|
| Rigs as they are | 51% |
| The same number of checks, placed at random | 12% |
| Checks where the question pointed | 2% |
| Checks placed as well as possible | 1% |

**Step by step,** 124 steps:

| | Marked blind | Marked watched |
|---|---|---|
| The machine says blind (77) | 69 catches | 8 misses |
| The machine says watched (47) | 18 false alarms | 29 right |

**The rule.**

| Rule | Needed | Came out | |
|---|---|---|---|
| A. Beats random placing, rig by rig | 12 of 15 rigs | 11 | fails |
| B. Cuts the share written off by half | 51% to 26% or less | 2% | holds |
| C. Doubts at most a third of watched steps | 15 of 47 or fewer | 18 | fails |

Verdict by the rule: **fail**. The table for each rig is at the end.

**The warm-up.** On five rigs where the machine found no blind step, the question marked 0 of 39 steps.

**The rival.** Asked plainly, with no question and no three answers: 73 catches, 4 misses, 23 false alarms, 24 right. Share written off 3%. It beat random in 12 of 15 rigs.

## What the review found wrong with the machine

The reviewer wrote its own engine from the words of the rules and got the same numbers as the score, step for step. So the code does what it says. Three things it does are doubtful, and the first is a plain mistake of mine.

1. **A shift in a shared thing is counted once for every path it travels.** If step 4 follows a zero and also follows step 1, which follows the same zero, a shift of 1.5 in the zero becomes 3.0 at step 4. A later instrument that relies on that zero subtracts it once and "sees" the rest. So the machine calls steps watched that are not. Four of the question's false alarms are this.
2. **A shared thing set during a step is never shifted before that step,** although the mapper is told its error carries in. Two more false alarms are this.
3. **A later change is tried only straight after the step.** If it may happen at any later moment, six more steps are blind.

I recounted the first myself and got the reviewer's figures. The second and third are the reviewer's counts.

| How the machine is read | Catch | Miss | False alarm | Right | Rule A | Rule C | Verdict by the same rule |
|---|---|---|---|---|---|---|---|
| As pushed | 69 | 8 | 18 | 29 | 11 | 18 of 47, fails | fail |
| A shift counted once | 73 | 8 | 14 | 29 | 12 | 14 of 43, holds | pass |
| And the second point mended | 75 | 8 | 12 | 29 | 12 | 12 of 41, holds | pass |
| And a later change at any moment | 77 | 12 | 10 | 25 | 10 | 10 of 35, holds | not settled |

Rule B holds in every row. The declared verdict stays a fail, because that is what the rules and the code as pushed gave. But a fail that turns on a mistake in the test is not evidence about the question.

The reviewer also varied the other choices in the code: the four sizes, how fine an added check is, two-of-three replies, ties, the weight of each break. None of them changes the verdict or moves the main figures much.

## What holds, however the machine is read

**The question's misses are all one kind.** Twelve steps are blind only because the quantity can change after its reading.

| Blind steps | The question caught | Plain asking caught |
|---|---|---|
| The 12 blind only through a later change | 4 | 11 |
| The other 65 | 65 | 62 |

In five of the question's eight misses the mapper wrote the weakness down itself, for example "although it cannot see later power drift", and still answered WATCHED. The three answers have no place for a look that was good but too early. "How do you know that happened?" does not ask whether it stayed that way. This pattern was found after the run, so it is a lead, not a result.

**The question and plain asking do not differ overall.** 98 of 124 steps right against 97. The spread between single replies to one prompt is wider than the gap between the two prompts.

**The marks are far from chance.** Marking the same number of steps at random would give about 31 false alarms. The question gave 18.

**None of the 18 false alarms is a plain misreading.** The reviewer read all 26 disagreements. Six false alarms are the machine's faults above. Three are places where the world-maker's sentence contradicts its own label, and one of the eight misses is the same. Five are steps the machine calls watched only because a later instrument on another step would show the error. Three are final readouts whose only number comes from the device doing the step. One is a logged reading the mapper would not count.

## What cannot be said

- **That the question failed, or that it passed.** This run cannot tell.
- **That the drop from 51% to 2% shows understanding.** A rule that reads no sentence at all does nearly as well: mark a step if it has no instrument, or follows a shared thing, or can change later and is only read at the time. It gives 65 catches, 22 false alarms and 3% written off, and beats random in 14 of 15 rigs. The rigs are too easy on this count.
- **That the warm-up shows much.** 36 of its 39 instrument sentences say outright that the instrument is independent. One rig is named "Independently checked HPLC purity rig". It shows the mapper does not doubt a step that announces it is covered. The no-reading rule marks 18 of those 39 steps, so the mapper does better than that rule there.
- **That the sealed answer is independent of the models.** The rules file said the machine's answer "does not depend on either" agent. That is false for the world-maker. The answer follows from its labels, its timings and its lists of what follows what. In a sample of 30 steps where mapper and machine agreed, the reviewer found two or three doubtful labels, so roughly one label in ten.
- **That the mapper worked it out from how each instrument is said to work.** The world-maker knew the names of the hidden labels and wrote them into its sentences. 35 of 38 instruments labelled "commanded" say so in plain words.

## What a next test needs

1. The engine is attacked by an independent reviewer before the counted run.
2. One party does not write both the sentence the mapper reads and the label the machine runs on.
3. The world-maker is not told the machine's field names.
4. The mapper is told what counts as a look: a reading only saved in the log, and a later reading on another step.
5. The question gets its missing half, **"and how do you know it stayed that way?"**, as a new test on fresh rigs.
6. The rule that reads no sentence runs beside it as a rival. Beating that is the bar.

## Corrections to the rules file

- "The machine's answer does not depend on either" is false, as above.
- Rule B has no force. Random placing of the same number of checks passes it too, and so does marking every step.
- The luck figure for rule A is wrong. It assumed an even chance per rig. With the number of steps the mapper marked, the reviewer puts the chance of 12 of 15 at about 1 in 270, and two rigs could not be won at all because every step was marked.
- The first change after the trial, counting a logged reading as seen, moved the answer towards what the mapper had said in the trial. The reviewer recounted without it: 20 misses and 10 false alarms, still a fail. The second change made the mapper's job harder. The third made it easier.
- "No pass rule and no prompt to the mapper was changed" is true of the two prompt files and the thresholds. The description the mapper received did change, and so did the definition of blind.
- The first trial's replies were missing from the repository. They are now in `replies/trial-first`.

## Each rig

Shares are of result-spoiling breaks that no number shows.

| Rig | Steps | Blind | Marked | Catch | Miss | False alarm | Right | As it is | Where it pointed | At random |
|---|---|---|---|---|---|---|---|---|---|---|
| 01. Stereotaxic injection | 8 | 6 | 7 | 6 | 0 | 1 | 1 | 78% | 0% | 9% |
| 02. Automated patch-clamp | 8 | 6 | 4 | 3 | 3 | 1 | 1 | 54% | 12% | 27% |
| 03. Two-photon imaging | 8 | 4 | 5 | 2 | 2 | 3 | 1 | 22% | 9% | 8% |
| 04. Light through an implanted fibre | 8 | 4 | 8 | 4 | 0 | 4 | 0 | 59% | 0% | 0% |
| 05. qPCR on a liquid handler | 9 | 7 | 7 | 7 | 0 | 0 | 2 | 42% | 0% | 9% |
| 06. Transfection in an incubator | 7 | 4 | 6 | 4 | 0 | 2 | 1 | 62% | 0% | 9% |
| 07. ELISA plate assay | 9 | 8 | 9 | 8 | 0 | 1 | 0 | 48% | 0% | 0% |
| 08. Cell sorting | 8 | 4 | 4 | 3 | 1 | 1 | 3 | 48% | 4% | 24% |
| 09. Protein expression and purification | 9 | 4 | 5 | 4 | 0 | 1 | 4 | 73% | 0% | 27% |
| 10. Operant test with dosing | 8 | 6 | 6 | 6 | 0 | 0 | 2 | 79% | 0% | 9% |
| 11. Cleared tissue, light-sheet | 9 | 4 | 4 | 4 | 0 | 0 | 5 | 20% | 0% | 11% |
| 12. Cloning and colony picking | 8 | 6 | 6 | 6 | 0 | 0 | 2 | 85% | 0% | 21% |
| 13. Mass spectrometry prep and run | 9 | 6 | 6 | 4 | 2 | 2 | 1 | 26% | 10% | 9% |
| 14. Automated western blot | 8 | 6 | 6 | 6 | 0 | 0 | 2 | 52% | 0% | 13% |
| 15. Microfluidic tissue chip | 8 | 2 | 4 | 2 | 0 | 2 | 4 | 19% | 0% | 9% |

The rigs were written by a model from a one-line kind of rig. They describe no real lab. `rigs/story.json` is a rig shaped like the published run, used only in the uncounted trial; four facts in it come from the published account and the rest is assumed.

## Files

- [PROTOCOL.md](PROTOCOL.md), the rules, with the changes after the trial listed at its end
- `rigs/`, every rig as the world-maker wrote it, and `rigs/counted/log.json`, which were sent back and why
- `replies/`, every mapper reply with its reasons
- `results-counted.json`, `results-warm_up.json`, the score as it was run
- `prompts/`, `tools/`, `kinds.json`, and the engine in `src/blindspot/rig.py`, left as it was when the score was run
- `calls.jsonl`, every model call and its cost
