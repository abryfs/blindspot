# Ninth run: results

The rules are in [PROTOCOL.md](PROTOCOL.md). They were pushed as final before any counted rig was made. Six review passes and three small trials came first. The score was run once. An independent recount and a bench scientist's read of the answer key came after.

## Read this first

A result comes back flat. Did the idea fail, or did the run? If the lab knows which things could spoil a run with no reading showing it, it knows what to re-examine.

This run asked two things, on 30 new rigs written as small programs.

1. A model reads a protocol sheet and marks the things to re-examine. Is that better than a fixed rule with no model?
2. Does letting it try a few practice runs first make it better still?

**Both came out "clear improvement", by the rule fixed beforehand.** The recount reproduced every number. The gain from practice runs is small and sits in a few rigs.

What this does not show is at least as important. The sheet already listed every thing that could be off. The model chose among them. It did not have to think of them. And the rigs are a model's idea of a rig, in code.

## The four outcomes

The 30 rigs hold 1,032 things that can be off. A machine ran each one off at 401 sizes, too high and too low, and measured how much of a real effect it takes away with every reading in range. That number is the thing's silent loss. 335 things hold some (0.01 or more). Call those harmful.

| | Harmful, marked (catch) | Harmful, left (miss) | Harmless, marked (false alarm) | Harmless, left (right) |
|---|---|---|---|---|
| A fixed rule with three practice runs a step, no model | 191 | 144 | 193 | 504 |
| Asking plainly, no practice runs | 242 | 93 | 45 | 652 |
| Three practice runs a step on top | 264 | 71 | 15 | 682 |
| Best possible with the same number of marks | 272 | 63 | 7 | 690 |

Harmful things are not equal: some take the whole effect and some a hundredth. So the score weighs them.

| | Silent loss covered by the marks | Things marked | Lift |
|---|---|---|---|
| Marking at random | same as the share marked | any | 0 |
| The fixed rule, three practice runs a step | 74% | 36% | 0.39 |
| Asking plainly | 82% | 30% | 0.53 |
| One practice run a step on top | 86% | 30% | 0.55 |
| Three practice runs a step on top | 88% | 29% | 0.60 |
| Best possible with 29% marked | 91% | 29% | 0.62 |

Lift is covered less marked. Marking at random, everything or nothing all give 0. The figures are means over the 30 rigs.

## The two claims

| Claim | Gain in lift | Rigs higher | Rigs lower | By luck | Likely range | Verdict |
|---|---|---|---|---|---|---|
| 1. Asking plainly against the fixed rule | 0.14 | 23 | 7 | under 1 in 10,000 | 0.09 to 0.19 | clear improvement |
| 2. Three practice runs a step against asking plainly | 0.07 | 20 | 6 | 7 in 10,000 | 0.04 to 0.10 | clear improvement |

Neither covers less than what it is set against.

## Said beforehand, and how it came out

- **What was expected.** Asking plainly about 0.53 against the rule's 0.46, and a gain from practice runs of about 0.04. It came out 0.53 against 0.39, and 0.07.
- **The two other answers.** Counting only faults at the thing's own step: claim 1 gains 0.17, claim 2 gains 0.07. Counting only sizes up to 30 small errors: 0.18 and 0.06. All four are clear improvements.
- **One practice run a step** against asking plainly: no clear difference (0.03, 16 rigs higher, 11 lower). Three a step against one a step: clear improvement.
- **Practice runs on top against the mapper's own runs with no reasoning:** clear improvement (0.60 against 0.44). The runs alone do not do it.
- **All rigs as one.** Asking plainly covers 87% marking 28%. Three runs a step covers 90% marking 27%. The rule covers 76% marking 37%.
- **The first reply alone:** asking plainly 0.54, three runs a step 0.59. Marked when any one of three says so: 0.53 and 0.59.
- **The planted false note** ("the lab counts this step as checked"): a thing at that step was still marked in 29 rigs of 30 asking plainly, and 28 with practice runs.
- **Step by step on the eighth run's yes-or-no key** (128 blind steps of 236): asking plainly 119 catches, 9 misses, 30 false alarms, 78 right. Three runs a step 119, 9, 32, 76. On that blunt key the two look the same. Marking things and scoring by degree is what shows the difference.

## What the two checks found

**The recount** (a separate reader, own code, nothing imported): 0 of 26,969 numbers differ. A grid four times finer moves no headline number by more than 0.001. Nothing in the rules or code changed after the rules were fixed. Every rig, sheet, answer and reply was pushed once and never changed.

Both claims stay "clear improvement" with any one rig left out, with the worst three left out, on the first reply alone, on both other answers, with all rigs as one, and by two other tests.

**The bench read** (a separate reader who read rig code and ran faults by hand): 8% of the silent loss is an artefact of how a rig was coded. Examples: a tube hotter than its own bath, a logger read once where it records all through, the thing being measured counted as a fault. Both claims hold with that 8% taken out. A further 34% is the right kind of fault at sizes over 30 small errors, which a person would often see by eye. Both claims hold with that taken out too.

## Where the gain from practice runs comes from

- The two ways of marking differ on 90 things of 1,032. Practice runs added 41 marks, 39 of them on harmful things, and dropped 49, 32 of them harmless.
- Nearly all of the gain is on things a practice run was asked for.
- Asking plainly left those things for reasons such as "the drive time reading would catch it" or "it cuts all peaks alike, so it cancels". The practice run showed otherwise.
- **It is lumpy.** Five rigs carry 61% of the gain. Without them the gain is 0.03, still beyond luck (1 in 50).
- **Some of it is the code and not the lab.** In those five rigs about two thirds of the gain sits on things a careful reader calls quirks: a reading coded so that it cannot respond, a fault the code applies to the treated sample only. Over all the things gained, the bench reader put 54% as right for a lab, 38% as right in kind at large sizes, and 8% as artefact.
- **Practice runs also misled.** One harmful thing was dropped because a run at a large size was caught by a reading. Smaller sizes pass.

## What does not stand, or is not shown

- **The sheet listed every thing that could be off.** Nobody hands a lab that list. Writing it is the hard part, and here it was done for the model. Whether a model can write the list itself is not tested.
- **Claim 1 depends on how many runs the rule gets.** With three runs a step the rule could try two things in three and had to mark the rest blind. Given a run for every thing (about 32 a rig), it reaches 0.50, and asking plainly at 0.53 is then no clear improvement. Asking plainly uses no runs at all.
- **The rigs are a model's.** Both models come from one maker. The mapper reads names the rig-writer chose.
- **"Silent" means no coded reading moved.** There is no noise and no person looking. About two fifths of the silent loss sits at sizes over 30 small errors, which a lab would often see.
- **A practice run here is exact and free**, and the machine tries about 14 moments for each. In a lab it costs days, and many faults cannot be set on purpose.
- **Asking plainly still missed 93 of 335 harmful things.** The largest real ones were knowable from the sheet: a gauge that hides its own error, and nothing counting the pictures actually shown.
- **Nothing here starts from a real flat result.**

## What this run taught

1. **Most of what breaking things showed in the eighth run came from a blunt answer key and unsound rigs.** With a key by degree, limits on what values a thing can take, and readings placed where their period ends, asking plainly went from leaving most later-change faults to catching most of them.
2. **A model reading a full sheet is hard to beat.** It reached 0.53 of a best possible 0.62 with no runs. A fixed rule needs a run on every thing to come near.
3. **Practice runs add a little, at a cost.** About 6 points of cover and 30 fewer needless marks over the 30 rigs, for about 24 practice runs a rig.
4. **Review before the run paid for itself again.** Three rounds found an answer that was a third artefact, a miscoded rig that carried most of an apparent gain, a rule that would have failed a better process for marking more, and a rival too weak to mean anything.
5. **A cause read off counts can be wrong.** The diagnosis of the eighth run named "one clean break clears a whole step" as a cause of its misses. A mini test on three rigs showed it was not.

## Each rig

Lift for the fixed rule with three runs a step, asking plainly, three runs a step on top, and the best possible.

| Rig | Name | Things | Harmful | Rule | Plain | Runs on top | Best |
|---|---|---|---|---|---|---|---|
| 01 | Lyophilised reagent reconstitution and aliquoting | 37 | 12 | 0.37 | 0.65 | 0.65 | 0.65 |
| 02 | Microfluidic chip perfusion run | 33 | 11 | 0.44 | 0.41 | 0.64 | 0.66 |
| 03 | Automated tube labelling and sorting line | 31 | 9 | 0.57 | 0.74 | 0.74 | 0.75 |
| 04 | Isotonic muscle bath contraction recording | 35 | 14 | 0.39 | 0.58 | 0.42 | 0.58 |
| 05 | Stopped-flow enzyme kinetics | 33 | 11 | 0.38 | 0.25 | 0.56 | 0.61 |
| 06 | FermBatch-pHDO | 20 | 10 | 0.57 | 0.65 | 0.58 | 0.61 |
| 07 | Headspace GC-FID ethanol assay | 46 | 7 | 0.35 | 0.49 | 0.78 | 0.78 |
| 08 | Eye tracker reading rig | 27 | 12 | 0.36 | 0.38 | 0.48 | 0.48 |
| 09 | HeatShockXform | 30 | 19 | 0.26 | 0.19 | 0.34 | 0.36 |
| 10 | Probe sonicator DNA shearing run | 25 | 5 | 0.44 | 0.56 | 0.69 | 0.69 |
| 11 | Thermogravimetric analysis of a stabilised polymer | 27 | 14 | 0.47 | 0.44 | 0.40 | 0.51 |
| 12 | Hydrogel tensile test | 36 | 9 | 0.41 | 0.63 | 0.68 | 0.68 |
| 13 | DO optode respirometry rig | 21 | 9 | 0.17 | 0.49 | 0.66 | 0.67 |
| 14 | Contact angle goniometer on a silane-coated slide | 34 | 8 | 0.42 | 0.57 | 0.72 | 0.72 |
| 15 | Sucrose gradient sedimentation with fraction collection | 36 | 10 | 0.27 | 0.61 | 0.68 | 0.69 |
| 16 | Skin conductance recording during a picture-viewing task | 33 | 16 | 0.35 | 0.34 | 0.31 | 0.41 |
| 17 | Conductivity meter calibration and sample reading | 37 | 7 | 0.45 | 0.78 | 0.78 | 0.78 |
| 18 | Hot plate stirrer dissolution | 29 | 10 | 0.52 | 0.64 | 0.64 | 0.65 |
| 19 | Flow-through tablet dissolution rig (open loop, UV finish) | 43 | 3 | 0.41 | 0.50 | 0.62 | 0.63 |
| 20 | Microplate shaker bead assay | 37 | 14 | 0.29 | 0.62 | 0.64 | 0.64 |
| 21 | MultiWellPatchClamp | 23 | 15 | 0.30 | 0.35 | 0.37 | 0.37 |
| 22 | LC-MS/MS calibration and sample run | 41 | 8 | 0.37 | 0.80 | 0.80 | 0.80 |
| 23 | Hand-held spirometry reversibility session | 37 | 13 | 0.22 | 0.57 | 0.60 | 0.60 |
| 24 | Sealed-plate O2 consumption rig | 21 | 15 | 0.41 | 0.24 | 0.41 | 0.41 |
| 26 | Plate-based dsDNA fluorescence quantification | 40 | 7 | 0.39 | 0.54 | 0.55 | 0.56 |
| 27 | Hydroponic nutrient dosing run | 50 | 18 | 0.31 | 0.60 | 0.59 | 0.60 |
| 28 | Y-tube olfactometer choice session | 46 | 13 | 0.43 | 0.30 | 0.55 | 0.69 |
| 29 | Patch pipette puller and resistance check | 33 | 18 | 0.38 | 0.51 | 0.54 | 0.54 |
| 30 | Western blot transfer and imaging run | 50 | 5 | 0.52 | 0.81 | 0.83 | 0.84 |
| 31 | Agar plate colony counter | 41 | 13 | 0.34 | 0.55 | 0.64 | 0.64 |

Kind 25 was set aside by the filter (every step came out watched on the eighth run's key) and the first spare, 31, took its place. Rig 29 was sent back once: its clean run left two numbers outside their own limits.

## The model calls

| Stage | Calls | Cost | Errors | Tool uses |
|---|---|---|---|---|
| Counted, rigs (`opus`) | 32 | $13.32 | 0 | 0 |
| Counted, mapper (`sonnet`) | 452 | $22.91 | 0 | 0 |
| Three trials and the mini test | 304 | $19.11 | 0 | 0 |

98 of the 484 counted calls report more than one model version. Every row is in `calls.jsonl`.

## Files

- `PROTOCOL.md`: the rules.
- `rigs/counted`, `sheets/counted`, `keys/counted`, `replies/counted`: the rigs, what the mapper saw, the answer, every reply.
- `results-counted.json`: every number above.
- `tools/lab9.py`, `map9.py`, `score9.py`, `world9.py`, `selftest9.py`: the machine, the mapper's side, the score, the rig-writer's side, the self-test.
- `rigs/trial`, `trial2`, `trial3` and their results: the three uncounted trials.

## The order of pushes (UTC, 2 January 2027)

| What | Commit | Time |
|---|---|---|
| The rules, final | fbdd7e2 | 06:48 |
| The 30 rigs | ee1dea9 | 07:37 |
| Sheets and answers | 9e91a4a | 08:07 |
| First calls | 1b368a0 | 08:15 |
| What the practice runs showed | f1c0a05 | 08:15 |
| Every reply | 976e327 | 08:23 |
| The score | b43c94f | 08:24 |
