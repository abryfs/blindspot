# Seventh run: what came out

## Read this first

The question was: on rigs where a machine can tell which steps are really blind, does asking **"how do you know that happened, and how do you know it stayed that way?"** find those steps, and does it do better than asking plainly?

- **It finds them when the rig's workings are written out. So does asking plainly.** The declared rule passed for both, so by the wording fixed beforehand: the written-out rig does the work, not the question.
- **On a protocol sheet, which is closer to what a lab has, the question is a trade.** It caught 10 more blind steps than asking plainly and doubted 8 more steps that were fine. By the declared bar: no difference shown.
- **The second half of the question showed no difference.**
- **What made the difference was knowing how each reading gets its number.** With that on the page the mapper doubted 5 of 50 sound steps. Without it, 27 of 50.

This run does not show that the question tells a failed idea from a failed run. It shows where the question stops helping, and why.

The rules were pushed before any counted rig was made (`PROTOCOL.md`). Five review passes came before the run. The score was run once. An independent recount afterwards reproduced every number.

## What was run

- A model (`opus`) wrote 15 rigs as small programs, one per kind of lab rig. It never saw the question.
- A machine, plain code, ran each rig with one true number off, at every size and moment, and recorded which steps can spoil the result with no reading out of range. That is the sealed answer: 67 blind steps in 117.
- A different model (`sonnet`) marked each step BLIND or WATCHED, three replies per rig per arm, majority of three. It read the rig either as code or as a protocol sheet cut from the same code.
- Scoring was by code.

## The four outcomes

A blind step marked is a catch. A blind step not marked is a miss. A watched step marked is a false alarm. A watched step not marked is right.

| The mapper reads | Asked | Catch | Miss | False alarm | Right |
|---|---|---|---|---|---|
| The rig as code | The question, both halves | 58 | 9 | 5 | 45 |
| The rig as code | The question, first half | 57 | 10 | 8 | 42 |
| The rig as code | Plainly | 60 | 7 | 7 | 43 |
| The rig as code | The machine's exact definition | 59 | 8 | 2 | 48 |
| A protocol sheet | The question, both halves | 56 | 11 | 27 | 23 |
| A protocol sheet | The question, first half | 54 | 13 | 31 | 19 |
| A protocol sheet | Plainly | 46 | 21 | 19 | 31 |
| No model: runs the rig with faults, reads no range | | 51 | 16 | 5 | 45 |
| No model: matches names | | 11 | 56 | 5 | 45 |

On the five warm-up rigs, where the lab was said to have covered everything and the machine finds 0 blind steps in 39, every arm marked nothing.

## With the process and without it

Of the faults that spoil a run, so that a good idea comes back flat, the share that nothing shows. Average over the 15 rigs, for the question reading the code.

| | Share that nothing shows |
|---|---|
| The rig as it is | 32% |
| The same number of checks, placed at random | 14% |
| A check on each step the question marked | 2% |
| The same number of checks, placed as well as possible | 1% |

## The declared rule and wordings

| Declared beforehand | Came out | Reads |
|---|---|---|
| A. Beats random placing in at least 12 of 15 rigs | 15 of 15 | Holds |
| B. Catches at least two thirds of blind steps | 58 of 67 | Holds |
| C. Marks at most a third of watched steps | 5 of 50 | Holds |
| The rule for the floor | | **Pass** |
| The same rule on plain asking | 15 of 15, 60 of 67, 7 of 50 | Pass, so: **the written-out rig does the work, not the question** |
| The question against plain asking, on the code | 14 steps wrong each | No difference shown |
| The question against plain asking, on the sheet | 38 wrong against 40; fewer wrong in 4 rigs, more in 5 | No difference shown |
| The second half, on the sheet | 38 wrong against 44; fewer wrong in 5 rigs, more in 1 | No difference shown |
| The second half, on steps blind only through a later change | 13 of 19 caught, with it and without it | No difference shown |
| Running the rig with faults against asking, on the code | 21 wrong against 14 | Asking is not beaten |

The bar for "adds something" is coarse and the rules said so: a gain of a quarter would usually read "no difference shown".

## What the errors are made of

An independent reviewer read the mapper's reasons against each rig's code.

**Misses.** Most are one kind of step: a number that moves after its last reading.

| Kind of miss | Code, question | Code, plain | Sheet, question | Sheet, plain |
|---|---|---|---|---|
| The number moves after its last reading, or after the reading was stored | 8 | 7 | 6 | 11 |
| A reading looks as if it covers the step and does not | 0 | 0 | 2 | 2 |
| Other | 1 | 0 | 3 | 8 |

The question with both halves missed 6 of the 19 steps blind only through a later change, and 3 of the other 48. In two replies the mapper saw the late change and set it aside. Run 6 showed the same pattern.

**False alarms on the sheet.** In 23 of the question's 27, the mapper was right about what it saw: nothing separate looks at that step. They count as false alarms because a reading at a later step catches the harm (13), or because the fault cannot spoil the result at any size (10). A sheet does not say what a later reading depends on, or how big a fault has to be. Plain asking: 17 of 19 the same.

No false alarm came from a reading whose name hid what it senses. Where the mapper said a reading reports on itself, the code agreed in every case read.

**So the question does what it says.** It finds steps that nothing separate looks at. That is not the same as a step whose fault goes unseen in the whole run.

## Looked at after the run

Not declared beforehand. A lead only. `tools/at_step.py`.

Of the 117 steps, 95 have a spoiling fault that their own step's readings do not show. Of those, 67 stay unseen in the whole run and 28 are shown by a reading at another step. So in these rigs most steps are not checked where they happen, and what separates a blind step from a watched one is mostly whether something downstream would catch it.

## What does not stand, or cannot be said

- **One step of the sealed answer is wrong.** Rig 19, step s3 is scored watched. A fault between 38.9 and 39.6 times the typical error spoils unseen, and the 103 sizes step over it. Every reply reading the code marked it BLIND. With it mended each code arm gains one catch and loses one false alarm, and no verdict or wording changes. The declared score is left as it was run.
- **The second half's result holds only under the declared majority of three.** Counting a step as marked when any one reply says BLIND gives 16 against 13 on the later-only steps.
- **Nothing here starts from a flat result.** The run tests finding blind steps beforehand. It does not test judging a flat result afterwards.
- **The rigs are a model's idea of a rig.** Nobody checked a number in them against a lab.
- **In three blind steps the "fault" is the effect itself:** the rig codes a weaker effect as a failed run.
- **The mapper reading the code was not told that only one number is off at a time.** Four of plain asking's false alarms and two of the question's are right if two numbers are off together.
- **The world-maker declined three kinds of rig,** among them the intracranial infusion, the kind closest to the published run. Spares replaced them.

## What this run taught

1. **The wording of the question is not where the value is.** A capable model asked plainly finds the same steps. This agrees with tests 1 and 6.
2. **What matters is whether the workings are written down:** what each reading really senses, and what each later reading depends on. With that, false alarms fall from about half the sound steps to a tenth.
3. **The question's own answer is incomplete in a way that can be named.** "Nothing separate looked here" is the first half. The second is "and would anything later show it?" A sheet cannot answer that; the workings can.
4. **A change after the last reading is the blind spot that is hardest to see,** in two runs now, for every way of asking.
5. **Reviewing before the run worked.** Five passes found, among other things, a wrong answer key and a pass rule that could be met by catching a quarter of the blind steps. The run itself needed no re-scoring.

## Each rig

Catch / miss / false alarm / right.

| Rig | Steps | Blind | Code, question | Code, plain | Sheet, question | Sheet, plain |
|---|---|---|---|---|---|---|
| 01. Plate-handling arm between incubator and absorbance reader | 8 | 4 | 1/3/0/4 | 1/3/0/4 | 3/1/0/4 | 1/3/0/4 |
| 03. Automated -80 C tube store | 8 | 5 | 4/1/1/2 | 5/0/1/2 | 3/2/3/0 | 3/2/3/0 |
| 04. Mouse perfusion fixation rig | 9 | 7 | 7/0/0/2 | 7/0/0/2 | 6/1/2/0 | 3/4/1/1 |
| 05. Lentiviral titer by limiting dilution and fluorescent transduction count | 7 | 4 | 4/0/0/3 | 4/0/0/3 | 3/1/1/2 | 3/1/1/2 |
| 06. Cell electroporator | 8 | 4 | 3/1/0/4 | 4/0/1/3 | 4/0/1/3 | 3/1/0/4 |
| 07. Calcium flux plate assay | 8 | 4 | 4/0/1/3 | 4/0/1/3 | 4/0/1/3 | 2/2/2/2 |
| 09. AnimalDoseStation | 6 | 5 | 5/0/0/1 | 5/0/0/1 | 5/0/1/0 | 5/0/1/0 |
| 11. Open field video tracking arena | 8 | 2 | 1/1/0/6 | 1/1/1/5 | 1/1/2/4 | 1/1/1/5 |
| 12. AKTA-style prep chromatography column with fraction collector | 7 | 5 | 4/1/0/2 | 4/1/0/2 | 4/1/1/1 | 4/1/0/2 |
| 13. Slide tile scanner | 8 | 4 | 4/0/0/4 | 4/0/0/4 | 4/0/2/2 | 4/0/1/3 |
| 14. FedBatchRig | 8 | 2 | 2/0/0/6 | 2/0/0/6 | 2/0/6/0 | 2/0/4/2 |
| 15. Visual oddball EEG session | 8 | 7 | 5/2/0/1 | 5/2/0/1 | 4/3/0/1 | 4/3/0/1 |
| 16. Real-time cell impedance cytotoxicity assay | 8 | 6 | 6/0/1/1 | 6/0/1/1 | 6/0/2/0 | 5/1/2/0 |
| 17. Cryostat sectioning and slide mounting | 8 | 4 | 4/0/0/4 | 4/0/0/4 | 4/0/3/1 | 3/1/1/3 |
| 19. Nanoparticle sizing by dynamic light scattering | 8 | 4 | 4/0/2/2 | 4/0/2/2 | 3/1/2/2 | 3/1/2/2 |
| **All** | **117** | **67** | **58/9/5/45** | **60/7/7/43** | **56/11/27/23** | **46/21/19/31** |

Rig 14 on the sheet: one reading near the end catches every fault upstream, and no step is checked where it happens. The mapper said so, correctly, and was scored wrong on all six sound steps. Rig 01 on the code: three steps are blind only if a number moves after the plate readings are stored, and every arm missed them.

Counts for the 14 rigs kept on the first try, and counts without the 4 blind steps that rest on fewer than 3 faults, are in `results-counted.json`. Neither changes a wording.

## Files

- `PROTOCOL.md`: the rules, what five reviews found and changed, and the note written during the run.
- `rigs/counted`, `rigs/warm_up`: the rigs, with `log.json` saying which kinds were kept or dropped.
- `replies/counted`, `replies/warm_up`: every reply, pushed before scoring.
- `results-counted.json`, `results-warm_up.json`: the score.
- `known/`: five hand-made rigs with answers worked out by hand. `tools/selftest.py` checks the machine against them.
- `rigs/trial`, `rigs/trial-first`, `replies/trial`, `replies/trial-first`, `replies/known`, `replies/known-first`, `replies/sheet-first`: the uncounted trials.
- `calls.jsonl`: every model call. 682 calls, $39.64 in all; the counted run was 442 calls and $28.72. No call used a tool.
- `src/blindspot/coderig.py`: the machine.
