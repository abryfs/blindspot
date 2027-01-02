# Eighth run: what came out

## Read this first

The question was: a result comes back flat. Can a process say, before the run, which steps to re-examine, and do it better than asking a model plainly?

The process: a model reads a protocol sheet, writes down how the rig works, picks a few things to break on purpose, and marks each step blind or watched from what the breaks show.

- **It passed its declared rule.** On 30 new rigs the process got 17 of 239 steps wrong. Asking plainly got 52. Breaking one thing at every step without thought got 61.
- **Most of the gain is fewer false alarms.** Sound steps wrongly doubted fell from 32 to 5. Blind steps caught rose from 90 to 98.
- **Breaking things does the work.** Breaks alone, with no written workings, also clearly beat both rivals. Whether writing the workings adds anything on top is not shown.
- **A planted false note did not fool it.** In 27 of 30 rigs the process still marked the step a false lab note vouched for.

What this does not show: that it works in a lab, or that it tells a failed idea from a failed run on a real rig. A break here is a perfect answer about one thing, over thousands of runs with a treatment known to work. No lab gets that.

The rules were pushed before any counted rig was made (`PROTOCOL.md`). Five review passes came before the run. The score was run once. An independent recount afterwards reproduced every number: 0 of 2,213 differ.

## What was run

- A model (`opus`) wrote 30 rigs as small programs, one per kind of lab rig. It was never told what is measured.
- A machine, plain code, ran each rig with one true number off, at every size and moment, and recorded which steps can spoil the result with no reading out of range. That is the sealed answer: 110 blind steps in 239.
- A different model (`sonnet`) saw only a protocol sheet cut from each rig, and marked each step BLIND or WATCHED. Three replies per rig per arm, majority of three. In two arms it first asked for tries, the machine ran them, and it then decided.
- Scoring was by code. No model judged anything.

## The four outcomes

A blind step marked is a catch. A blind step not marked is a miss. A watched step marked is a false alarm. A watched step not marked is right.

| | Catch | Miss | False alarm | Right | Steps wrong |
|---|---|---|---|---|---|
| Asking plainly | 90 | 20 | 32 | 97 | 52 |
| Workings only | 93 | 17 | 33 | 96 | 50 |
| Breaks only | 92 | 18 | 8 | 121 | 26 |
| **The process: workings and breaks** | **98** | **12** | **5** | **124** | **17** |
| The process's own breaks, no reasoning | 66 | 44 | 0 | 129 | 44 |
| No model: one break a step | 48.65 | 61.35 | 0 | 129 | 61.35 |
| No model: mark nothing | 0 | 110 | 0 | 129 | 110 |
| No model: mark everything | 110 | 0 | 129 | 0 | 129 |

## With the process and without it

A flat result comes back. Two things could be true.

| | A good idea was spoiled by a silent fault: share of such faults whose step is marked, so re-examining finds it | The idea was bad and the run was fine: steps re-examined for nothing, per rig |
|---|---|---|
| No process: the flat result is believed | 0% | 0 |
| Re-examine every step | 100% | 4.3 |
| No model: one break a step | 46% | 0 |
| Asking plainly | 90% | 1.07 |
| The process | 95% | 0.17 |

## The declared rule

| Declared beforehand | Came out | Reads |
|---|---|---|
| Against asking plainly: fewer steps wrong, by more than luck gives 1 time in 20 | 17 against 52. Fewer wrong in 18 rigs, more in 1. Luck: 1 in about 65,000 | Holds |
| And not a trade: not more misses, not more false alarms | 12 against 20 misses, 5 against 32 false alarms | Holds |
| Against one break a step: fewer steps wrong, by more than luck | 17 against 61.35. Fewer wrong in 26 rigs, more in 4 | Holds |
| And not more misses | 12 against 61.35 | Holds |
| The rule | | **Pass** |

Likely range of the difference with other rigs of the same kind: 24 to 47 fewer steps wrong than asking plainly, 34 to 55 fewer than one break a step.

## Said beforehand

| | Came out | Reads |
|---|---|---|
| Breaks alone against asking plainly | 26 wrong against 52 | Clear improvement |
| Breaks alone against one break a step | 26 against 61.35 | Clear improvement |
| Workings alone against asking plainly | 50 against 52 | No clear difference |
| Workings on top of breaks | 17 against 26, luck 0.08 | No clear difference: 30 rigs cannot tell |
| False notes still marked BLIND, of 30 | Plain 24, workings 26, breaks 26, the process 27. One break a step: 12.9 | |
| True notes left WATCHED, of 30 | Plain 21, workings 21, breaks 27, the process 28 | |
| Marked when any one of three says BLIND | Plain 98 / 12 / 47 / 82. The process 102 / 8 / 15 / 114 | |
| Blind only through a later change, 28 steps | Plain 19, the process 22, one break a step 14.6 | |
| The shape of the published run, 24 steps | Plain 18, the process 20, one break a step 9.9 | |
| Nothing reads it, 44 steps | Plain 40, the process 43, one break a step 14.9 | |

## Where the gain came from

From the recount, which read the replies against the rig code.

- **27 of the 35 fewer wrong steps are false alarms cleared.** In all 27, a break at that step came back clean in at least two replies. In about 21 the break was on the very thing plain asking had worried about.
- **The 8 more catches are 10 gained and 2 lost.** Six of the ten were shown directly by a break.
- **A break that hits is always believed.** 197 of 197 replies that saw a break spoil the result unseen said BLIND.
- **A clean break still gives false comfort.** On blind steps where a reply's own breaks came back clean, it said WATCHED 37 times in 83.
- **The model chose its breaks better than the rule.** One reply's own breaks hit 62 to 68 blind steps. One break a step hits 48.65.
- **Plain asking's errors are mostly about size.** A sheet says a reading exists. It does not say how big a fault that reading would let through. A break does.

## What the errors are made of

| | Cause | Count |
|---|---|---|
| The process, 12 misses | The thing that hides the fault was never tried | 9 |
| | Tried and found in one reply, outvoted by the other two | 3 |
| The process, 5 false alarms | Named an untried thing that nothing reads, but the fault is too weak to spoil the result | 5 |
| Asking plainly, 20 misses | Trusted a later reading to show a later change | 9 |
| | Trusted a reading whose range is too loose | 6 |
| | Judged the fault too small to matter | 5 |
| Asking plainly, 32 false alarms | Nothing reads the thing, but the fault cannot spoil the result | 13 |
| | A reading is there but loose, and the fault still cannot spoil the result | 9 |
| | The fault is weak, or a reading shows it | 10 |

## What does not stand or cannot be said

- **The answer key is doubtful on at least 17 of the 110 blind steps.** The recount read 41 blind steps against the rig code. Eight are blind only near the top of the range of sizes, three through a window under 2% wide, three through a reading coded so that it cannot respond, and three for other reasons. Nine of the process's 12 misses sit on these steps. Without them the table reads: plain 83 / 10 / 32 / 97, the process 90 / 3 / 5 / 124, and the rule still passes. The other 69 blind steps were not read.
- **One break a step was a weaker bar here than in the trial.** The new rigs list 4.9 things per step, against 3.2 in the trial, so one break covers less. The model's own breaks with no reasoning (44 wrong) are a fairer measure of what the breaks alone give.
- **The process had three sets of breaks, the rule one.** On the first reply alone the process scores 94 / 16 / 12 / 117. The rule still passes.
- **Nothing is shown about writing the workings.** The wording turns to "clear improvement" if one rig is dropped or the doubtful steps are left out, and stays "no clear difference" otherwise.
- **The gain is not mostly better finding of blind steps.** Plain asking already caught 90 of 110. The gain is mostly in not doubting sound steps.
- **"No effect" here means an effect about halved.** The flat line sits near half the clean result.
- **Some calls were served by more than one model version.** 76 of the 573 counted calls report two, spread evenly over the arms.
- **Nothing about a lab.** Every fault was listed on the sheet, every break was exact, and the rigs are a model's idea of a rig.

The verdicts held in every variation the recount tried: dropping any one rig, dropping any three, using only the first reply, marking on any one reply, leaving out the steps with a note, and leaving out the steps nothing reads.

## Root causes

Where the doubts above come from, counted over every step and every reply, is in `DIAGNOSIS.md`. In short: the answer key draws a yes-or-no line through a matter of degree, a third of the steps sit close to that line, and a break tells the model where the line is. On the steps far from the line the process still got 5 wrong against 23.

## What this run taught

1. **Finding out how a rig behaves beats reasoning about it.** A break answers the question a sheet cannot: how big a fault gets through.
2. **The model's part is real but smaller than the breaks'.** It chooses what to break better than a fixed rule, and it carries the steps it could not try. It still clears a step too easily on one clean break.
3. **The weak point is the answer key, not the count.** Three of the five reviews before the run, and the recount after it, each found a different way a rig's code can make a step look blind. The next test needs rigs whose blind steps a person has checked.
4. **Reviewing before running worked again.** The draft would have flattered the process. Two of the key's faults were found only by the fourth and fifth reviewers.

## Each rig

Steps wrong, of the rig's steps.

| Rig | Steps | Things | Blind | Plain | The process | One break a step |
|---|---|---|---|---|---|---|
| 01 Two-laser flow cytometer | 7 | 34 | 3 | 0 | 0 | 1.25 |
| 02 Vibratome slice run | 8 | 38 | 3 | 3 | 1 | 1.62 |
| 03 Weighing and stock solution | 9 | 38 | 4 | 2 | 0 | 1.5 |
| 04 Dewar fill and cryovial transfer | 8 | 47 | 4 | 0 | 0 | 2.48 |
| 05 Incubator culture, media change | 7 | 40 | 2 | 1 | 1 | 0.33 |
| 06 Cell counter before seeding | 9 | 40 | 2 | 0 | 0 | 1.27 |
| 07 Cell passaging and seeding | 8 | 54 | 3 | 2 | 0 | 2.02 |
| 08 Liquid handler plate replication | 9 | 43 | 4 | 1 | 0 | 1.35 |
| 09 Bead cleanup on a magnet | 9 | 40 | 7 | 1 | 0 | 4.01 |
| 10 Treadmill lactate session | 7 | 34 | 6 | 1 | 0 | 3.72 |
| 11 Gas mixing station | 8 | 49 | 2 | 2 | 1 | 1.21 |
| 12 Peristaltic pump media exchange | 9 | 41 | 3 | 4 | 0 | 2.17 |
| 13 Heat-sealed PCR with dye readout | 8 | 49 | 2 | 0 | 0 | 1.67 |
| 14 Soil moisture and pot weighing | 7 | 46 | 3 | 0 | 0 | 1.93 |
| 15 Two-photon imaging | 8 | 31 | 6 | 2 | 3 | 2.03 |
| 16 Karl Fischer titration | 8 | 39 | 2 | 2 | 0 | 1.47 |
| 17 Rotary evaporator | 8 | 33 | 2 | 6 | 2 | 1.42 |
| 18 Plate reader kinetics | 8 | 40 | 4 | 2 | 1 | 3.33 |
| 19 HPLC with autosampler | 8 | 38 | 3 | 0 | 0 | 2 |
| 20 Stream oxygen survey | 8 | 32 | 6 | 3 | 1 | 3.68 |
| 21 Operant chamber session | 7 | 22 | 2 | 2 | 0 | 1.67 |
| 22 Zebrafish feeder | 8 | 33 | 5 | 2 | 0 | 1.33 |
| 24 pH-stat titration | 8 | 34 | 7 | 4 | 2 | 4.48 |
| 25 Scanning calorimetry | 8 | 35 | 3 | 4 | 2 | 1.92 |
| 26 Metabolic cage | 7 | 24 | 3 | 4 | 0 | 1.5 |
| 27 Centrifugal filter | 8 | 32 | 3 | 1 | 0 | 1.92 |
| 28 RT-qPCR with standard curve | 8 | 52 | 4 | 0 | 0 | 2.17 |
| 30 Growth chamber, leaf sampling | 8 | 46 | 6 | 3 | 3 | 3.09 |
| 31 Sandwich ELISA | 8 | 50 | 1 | 0 | 0 | 1 |
| 32 Slide scanner | 8 | 36 | 5 | 0 | 0 | 1.83 |

Kinds 23 and 29 were set aside because every step came out watched, and spares 31 and 32 took their place. Rig 17 was sent back once for an error. No kind was declined.

## Files

- `PROTOCOL.md`: the rules, final at commit 14f86e2 (2027-01-02 01:53 UTC), before any counted rig. Its last section lists what five reviews changed.
- `rigs/counted`, `sheets/counted` (with `notes.json`), `replies/counted`: the rigs, the sheets the mapper read, and every reply. `.first.txt` is what a reply wrote before its tries, `.tries.txt` what the tries showed.
- `results-counted.json`: the score. `results-trial*.json`, `replies/trial*`: the uncounted trials.
- `tools/`: `lab.py` (answer key, sheet, tries), `world.py`, `map.py`, `score.py`, `selftest.py`. The engine is `src/blindspot/coderig.py`.
- `calls.jsonl`: every model call. 969 calls, $59.87 in all; the counted run was 573 calls and $40.39. No call used a tool. An `attempt` above 1 there is the runner asking again after a failed call, not a rig sent back.

Order of pushes for the counted run, by commit time on 2 January 2027 (UTC): rules 01:53, rigs 02:04 to 02:25, sheets 02:42, first replies 02:48, what the tries showed 03:08, deciding replies 03:11, score 03:28.
