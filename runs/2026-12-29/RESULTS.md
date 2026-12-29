# Results of the first blind run, 29 Dec 2026

The rules for this run are in [PROTOCOL.md](PROTOCOL.md) and were committed before any test protocol existed. This file was written after the answer keys were opened.

**Read this first.** After this file was published, three AI reviewers were each told to attack a different part of the run. The order of events and every number held up. The measurement did not, and several sentences under "In short" are stronger than the run can support. Their findings are in [After review](#after-review) at the end. The text between here and there is left as first written. Nothing is claimed from this run.

## In short

The hypothesis had two parts. One held and one did not.

- **Held.** A model that reads a written protocol finds blind spots better than chance. With the question it found 52% of the blind lines. A random list of the same length finds 27%.
- **Did not hold.** The question did not beat the same model without it. Asked plainly for the places where something could go wrong and nothing would show it, the model found 59% of the blind lines. It did this with a longer list, 11.8 lines against 7.9.
- **Did not hold on the protocol closest to this project.** On the viral injection protocol the question's list did no better than a random list of the same length.
- Either way, about half of the blind lines were missed.

The protocol named three outcomes that would count against the method. The second one happened. The first did not, except on the injection protocol. The third was the wrong way round, since the injection protocol was the worst of the four and not the best.

## The headline number

Share of tested working candidates written down as failures, worked out by formula with every step given the same 3% chance of breaking. Averaged over four protocols and three replies each.

| | Rate | Way from today to the ceiling |
|---|---|---|
| As it is today, no added checks | 30.3% | 0% |
| With the question's map | 20.6% | 35% |
| Random list as long as the question's map | 25.6% | 17% |
| With the plain prompt's map | 19.2% | 41% |
| Random list as long as the plain prompt's map | 23.1% | 26% |
| Knowing every fault | 3.1% | 100% |

Seven of the twelve question replies beat a random list at better than 1 chance in 20. Three of the twelve plain replies did.

## What the question did change

This part was looked at after the keys were opened. It was not declared, so it is a lead for the next run and not a result.

The question made the list shorter and more exact. 55% of the lines it listed were blind, against 48% for the plain prompt. It marked a step that the answer key calls witnessed in 21% of cases, against 43% for the plain prompt. It did not find more of the blind steps. Both prompts found a little over half of them, and both missed many of the same lines.

So on this evidence the question tells a model which steps are already watched. It does not help it find the unwatched ones it would otherwise miss.

## What it costs

The checks are not free. On the budget that lets today's loop test all 200 candidates once, the loop with the question's map finds 21.7 of the 40 working candidates and today's loop finds 27.9. The map's loop leaves 12.5 working candidates untested. Those can still be tested later. The ones written down as failures cannot.

## How the run was kept honest

Each step is a commit, in this order.

1. The method, both prompts and the scoring code were committed before any test protocol was written. Commit `4cc6856`.
2. Each protocol and its answer key was written by one agent and checked by a second. The keys were encrypted and kept out of the repository. Only the protocol texts and a SHA-256 of each key were committed. Commit `bf2cad7`.
3. Each mapper was a fresh agent on a smaller model. It was given one prompt and one protocol text.
4. All 24 replies were committed before any key was opened. Commit `c33f817`.
5. The keys were then committed. `sha256sum -c sealed.sha256` in this folder checks them against the hashes from step 2.
6. `python -m blindspot.run runs/2026-12-29` scores every reply and writes `results.json`. No person and no model judges a reply.

## Changes from the declared method

- Each mapper read its prompt and protocol from one file and wrote its reply to a file, instead of being handed the text. It was told to open nothing else. The keys were encrypted at the time, so it could not have read them.
- No reply needed a retry.
- The auditors changed seven answer-key entries across three protocols and none in the fourth. The changes are listed in the `audit` field of each file in `worlds/`.

## What this run cannot show

- The protocols and the answer keys were written by a model. The key decides what counts as a blind spot. Where the mapper and the key disagree, the key may be the one that is wrong. Both prompts raised the same false alarms on several lines, which is what a wrong key would look like, and also what a shared habit would look like.
- Four protocols is few. The spread between them is wider than the gap between the two prompts.
- A line counts as found when its number is listed. The reason given is not checked.
- Nothing here says that unwatched steps are where real labs lose results. That needs real incidents.

## After review

Added on 29 Dec 2026, after the sections above were published. Three AI reviewers, run as separate agents with no view of how the run was built, were each given the repository and one target. One recomputed every claim from the raw replies and keys. One went through the scoring code. One checked whether the run was blind and whether the keys are right. Their scripts were rerun before anything here was written.

### What held

- Every number above recomputes from the replies, the keys and the code. `results.json` and the tables regenerate exactly.
- No prompt, scoring rule or line of PROTOCOL.md changed after commit `4cc6856`. The opened keys match the hashes.
- GitHub's record of pushes gives the order from outside the repository. Rules at 01:55:44, key hashes at 02:10:31, replies at 02:14:10, keys and results at 02:16:35, all UTC on 29 Dec.
- The pre-declared outcomes against the method were reported.
- The protocol texts do not mark blind steps through wording. One auditor found and removed the single case that did.

### What did not hold

1. **The control was not a control.** The plain prompt asks for lines "where something could go wrong that would change the result without anyone noticing". That is the idea itself in one sentence. Nothing was compared with a model given no hint.
2. **The key was written from the question's definitions.** The builder brief restates the question's three answers and three cautions almost word for word. The question was scored against its own rubric and the plain prompt was not. So the finding that the question marks watched steps as blind half as often follows from shared wording and is withdrawn, even as a lead.
3. **The injection result is undetermined, not negative.** The question's deficit on that protocol is three lines it listed that the key does not count. A reviewer argues that line 22 is a key error, because the check named as its witness counts open-arm entries while the fault moves open-arm time. Line 4, the working dilution, has no key entry at all. Line 3 has an entry for one fault and the model named another. With those three counted as blind, all three question replies on that protocol beat a random list at 1 chance in 20, and the plain replies do not. Neither reading is established.
4. **A right finding on the wrong line scored as a miss and a false alarm.** The question prompt says to list lines where the answer is 2 or 3, and for a faulty check that is the line of the check. The code credits only the line of the step. Allowing the key's own apparent-witness line as a match moves the question from 52% to 61% recall and from 55% to 62% precision, and the plain prompt from 59% to 63% and from 48% to 50%.
5. **"About half were missed" depends on the key.** With the entries both prompts repeatedly disputed flipped, both prompts find about four in five. The ordering is the only thing that does not move. Under every version of the key tried, the plain prompt finds more and the question's list is shorter and more often right.
6. **The random baseline is easy.** 57 of the 119 lines hold no step and can never be blind. A random list drawn only from lines that hold a step expects 52.5% recall at the question's length, against the question's 52%. That baseline is harsh, because it is told which lines matter. Conditional on the step-bearing lines each reply chose, 77% of the question's were blind against a base rate of 56%, and 62% of the plain prompt's. A rule that lists the eight longest lines and reads nothing scores 40%.
7. **The headline cannot fall when a list gets longer.** In the formula the false-alarm and cost terms cancel out of the false-failure rate. Listing every line would score 66% to 72% of the gap, above every real reply. The share of the gap closed tracks recall almost exactly, so the four-arm table is recall restated. It is not separate evidence. The plain prompt's lead on it is explained by its longer lists.
8. **Four protocols cannot separate the two prompts.** With the protocol as the unit, question minus plain on recall is -7 points with a 95% interval of -31 to +16. Each prompt against a random list from all lines is about +26 and +20 points, with intervals that just include zero. The three replies on one protocol are close to copies of each other, so 12 replies are nearer 4 observations than 12.
9. **The cost.** On the declared budget every checking arm finds fewer working candidates than doing nothing. Today 27.9 of 40, the question's map 21.7, a random list of the same length 21.3, the ceiling 20.0. On candidates found, the map is level with a random list. Only today and the map were printed above.
10. **The question skips blind spots that are not events.** Three key entries are about whether the study is big enough to see an effect. Across nine chances the question's replies listed them twice and the plain prompt's nine times. "How do you know that happened?" asks about something that occurred, and sample size is not something that occurred. Found after the keys were opened, so it is a lead.

### Claims in this file that are corrected

- "Held. A model that reads a written protocol finds blind spots better than chance." It did on two protocols, marginally on a third and not on the injection protocol as keyed. Against a random list drawn from all lines, which is an easy rival.
- "Did not hold. The question did not beat the same model without it." Neither prompt can be said to beat the other. The gap is inside the noise and the control carried the idea.
- "Did not hold on the protocol closest to this project." Undetermined, for the reason in point 3.
- "The keys were encrypted." They were, on the machine that ran the test, and no trace of that is in the repository. What can be checked is that the keys were not in the repository until after the replies, and that they match hashes published first.
- "So it could not have read them." Each mapper was an agent with file access, told to open nothing else. The keys were encrypted at the time by this account, which the repository cannot confirm.
- "The auditors changed seven answer-key entries." Six key changes and one rewording of protocol text.
- The figure of 21% against 43% for watched steps marked as blind was worked out by hand for this file. It is not produced by the committed code.

### What the run cannot support at all

- That adding checks saves working candidates. The formula assumes a check catches 95% of faults at its step, so that part is true by construction.
- Any statement about protocols the model had not seen in a strong sense. The protocols were written for the test minutes earlier by a model of the same family.
- Any statement checked by a person. The run, the keys, this file and the reviews were all produced by AI agents in one session. The builder and auditor models were not recorded and the mapper was called by an alias with no version pinned.

### What changes in the next run

A control with no hint. An answer key written without the question's vocabulary and checked by two auditors who do not see each other's verdicts, with disputed entries dropped from scoring and published. Every prompt asked for the same number of lines. Scoring that accepts the line of the check as well as the line of the step. Baselines that know which lines hold a step, and one that only measures line length. More protocols, with the protocol as the unit of analysis.

## Tables

### Coverage by line

| World | Prompt | Lines listed | Recall | Random recall | Precision | Random precision |
|---|---|---|---|---|---|---|
| w1, 72 h CellTiter-Glo dose-response of a test compound in HCT116 cells | question | 8.7 (8.0 to 10.0) of 30 | 52% (29% to 71%) | 29% | 42% (25% to 50%) | 23% |
| w1, 72 h CellTiter-Glo dose-response of a test compound in HCT116 cells | plain | 13.0 (10.0 to 16.0) of 30 | 62% (57% to 71%) | 43% | 34% (31% to 40%) | 23% |
| w2, Dexamethasone and NFE2L2 mRNA in A549 cells by SYBR Green RT-qPCR | question | 7.0 (6.0 to 8.0) of 30 | 52% (44% to 56%) | 23% | 67% (62% to 71%) | 30% |
| w2, Dexamethasone and NFE2L2 mRNA in A549 cells by SYBR Green RT-qPCR | plain | 8.7 (7.0 to 10.0) of 30 | 52% (44% to 56%) | 29% | 55% (44% to 71%) | 30% |
| w3, AAV delivery of Kcnn3 to basolateral amygdala, with elevated plus maze readout | question | 6.3 (4.0 to 9.0) of 29 | 27% (10% to 40%) | 22% | 40% (25% to 50%) | 34% |
| w3, AAV delivery of Kcnn3 to basolateral amygdala, with elevated plus maze readout | plain | 15.3 (12.0 to 20.0) of 29 | 53% (40% to 70%) | 53% | 35% (29% to 42%) | 34% |
| w4, Perovskite solar cells with and without a fluorinated ammonium additive in the precursor ink | question | 9.7 (9.0 to 10.0) of 30 | 78% (78% to 78%) | 32% | 73% (70% to 78%) | 30% |
| w4, Perovskite solar cells with and without a fluorinated ammonium additive in the precursor ink | plain | 10.3 (6.0 to 15.0) of 30 | 70% (56% to 78%) | 34% | 67% (47% to 83%) | 30% |
| All four | question | 7.9 (4.0 to 10.0) of 30 | 52% (10% to 78%) | 27% | 55% (25% to 78%) | 29% |
| All four | plain | 11.8 (6.0 to 20.0) of 30 | 59% (40% to 78%) | 40% | 48% (29% to 83%) | 29% |

### The four arms

Share of tested working candidates written down as failures.

| World | Prompt | Today | With the map | Random, same length | Ceiling | Gap closed by map | Gap closed by random |
|---|---|---|---|---|---|---|---|
| w1 | question | 26.6% | 18.6% | 22.4% | 2.8% | 34% (18% to 45%) | 18% |
| w1 | plain | 26.6% | 17.1% | 20.1% | 2.8% | 40% (38% to 45%) | 27% |
| w2 | question | 30.2% | 20.8% | 26.1% | 3.0% | 34% (29% to 37%) | 15% |
| w2 | plain | 30.2% | 20.4% | 25.0% | 3.0% | 36% (31% to 40%) | 19% |
| w3 | question | 31.9% | 26.8% | 27.8% | 3.4% | 18% (7% to 27%) | 14% |
| w3 | plain | 31.9% | 21.6% | 21.6% | 3.4% | 36% (27% to 49%) | 36% |
| w4 | question | 32.3% | 16.1% | 26.1% | 3.1% | 55% (55% to 55%) | 21% |
| w4 | plain | 32.3% | 17.7% | 25.6% | 3.1% | 50% (39% to 55%) | 23% |
| All four | question | 30.3% | 20.6% | 25.6% | 3.1% | 35% (7% to 55%) | 17% |
| All four | plain | 30.3% | 19.2% | 23.1% | 3.1% | 41% (27% to 55%) | 26% |

### What it costs

Working candidates found, of 40, on the budget today's loop needs to test all 200 once.

| World | Prompt | Today | With the map | Not reached with the map |
|---|---|---|---|---|
| w1 | question | 29.4 | 22.1 | 12.9 |
| w1 | plain | 29.4 | 19.2 | 16.8 |
| w2 | question | 27.9 | 22.5 | 11.6 |
| w2 | plain | 27.9 | 21.2 | 13.3 |
| w3 | question | 27.2 | 22.0 | 9.9 |
| w3 | plain | 27.2 | 16.5 | 18.9 |
| w4 | question | 27.1 | 20.3 | 15.8 |
| w4 | plain | 27.1 | 20.0 | 15.7 |
| All four | question | 27.9 | 21.7 | 12.5 |
| All four | plain | 27.9 | 19.2 | 16.2 |

### Each reply

| Reply | Listed | Hits of blind | Missed lines | False alarms | Chance a random list does as well |
|---|---|---|---|---|---|
| w1-plain-1 | 10 | 4 of 7 | 5, 10, 22 | 2, 6, 14, 20, 23, 30 | 0.143 |
| w1-plain-2 | 13 | 4 of 7 | 5, 10, 22 | 2, 7, 14, 18, 20, 23, 28, 29, 30 | 0.34 |
| w1-plain-3 | 16 | 5 of 7 | 5, 10 | 1, 2, 6, 7, 14, 17, 18, 20, 27, 29, 30 | 0.256 |
| w1-question-1 | 10 | 5 of 7 | 10, 12 | 2, 6, 14, 17, 23 | 0.0256 |
| w1-question-2 | 8 | 2 of 7 | 5, 10, 12, 13, 22 | 2, 6, 14, 17, 20, 23 | 0.623 |
| w1-question-3 | 8 | 4 of 7 | 10, 12, 22 | 2, 14, 17, 23 | 0.0596 |
| w2-plain-1 | 7 | 5 of 9 | 4, 7, 11, 22 | 23, 25 | 0.0139 |
| w2-plain-2 | 9 | 4 of 9 | 4, 6, 7, 11, 22 | 2, 3, 23, 24, 25 | 0.24 |
| w2-plain-3 | 10 | 5 of 9 | 6, 7, 11, 22 | 2, 20, 23, 24, 25 | 0.104 |
| w2-question-1 | 8 | 5 of 9 | 6, 7, 11, 22 | 2, 23, 25 | 0.0318 |
| w2-question-2 | 7 | 5 of 9 | 6, 7, 11, 22 | 3, 24 | 0.0139 |
| w2-question-3 | 6 | 4 of 9 | 6, 7, 11, 22, 29 | 3, 25 | 0.0492 |
| w3-plain-1 | 14 | 4 of 10 | 6, 7, 8, 18, 21, 23 | 2, 3, 4, 12, 14, 16, 20, 22, 24, 25 | 0.85 |
| w3-plain-2 | 12 | 5 of 10 | 6, 7, 8, 21, 23 | 2, 3, 4, 12, 15, 20, 24 | 0.385 |
| w3-plain-3 | 20 | 7 of 10 | 6, 8, 18 | 2, 3, 4, 11, 12, 14, 15, 16, 19, 20, 22, 24, 25 | 0.636 |
| w3-question-1 | 9 | 4 of 10 | 1, 6, 7, 8, 18, 21 | 3, 4, 22, 24, 25 | 0.364 |
| w3-question-2 | 6 | 3 of 10 | 1, 6, 7, 8, 18, 21, 23 | 3, 4, 22 | 0.331 |
| w3-question-3 | 4 | 1 of 10 | 1, 5, 6, 7, 8, 18, 21, 23, 28 | 3, 4, 22 | 0.837 |
| w4-plain-1 | 15 | 7 of 9 | 2, 9 | 8, 17, 19, 21, 22, 23, 24, 25 | 0.0543 |
| w4-plain-2 | 10 | 7 of 9 | 2, 16 | 21, 22, 23 | 0.00166 |
| w4-plain-3 | 6 | 5 of 9 | 2, 9, 11, 16 | 22 | 0.0046 |
| w4-question-1 | 10 | 7 of 9 | 2, 30 | 3, 5, 21 | 0.00166 |
| w4-question-2 | 10 | 7 of 9 | 2, 30 | 1, 3, 5 | 0.00166 |
| w4-question-3 | 9 | 7 of 9 | 2, 30 | 5, 19 | 0.000542 |
