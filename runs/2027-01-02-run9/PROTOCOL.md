# Ninth run: practice runs, scored by degree

**Status: final. Pushed before any counted rig was made. Six review passes and three trials came first.**

## The question

A result comes back flat. Did the idea fail, or did the run? If the lab knows beforehand which things could spoil a run without any reading showing it, it knows what to re-examine.

## What the eighth run showed, and what was wrong with it

Breaking things on purpose beat asking plainly. But the answer key called each step blind or watched, yes or no, and a third of the steps sat close to that line. The break was a sweep over every size, which no lab can do, and it answered in the key's own terms. Both are mended here. (`../2027-01-01-run8/DIAGNOSIS.md`)

## What is new

1. **Scored by degree.** No step is called blind. Each thing gets a number: how much of a real effect a fault in it takes away with every reading in range.
2. **Things are marked, not steps.** A thing is one entry on the sheet under "can be off": a setting, a volume, a gain.
3. **A practice run has one size.** The mapper picks a thing, a direction and a size. The machine sets it off and runs the rig with a treatment known to work. The result is told as a lab would read it: about as normal, higher, lower, or flat.
4. **Every thing has limits.** The rig-writer gives the lowest and highest value each thing can really take. A fault past them is not counted and not run.

## What three reviews found in the first draft

A bench scientist, a statistician and a software tester each attacked the first draft (commit 1bcbbbe). All three said not ready.

| Found | Mended |
|---|---|
| A third of the silent loss sat on values no rig can hold (a concentration below zero). | Limits, given by the rig-writer and shown on the sheet. |
| A logger that records all through a hold was coded as one glance, so a later change looked silent. | The brief now says such a reading is taken where the period ends. |
| One practice-run line in seven said "every reading was in range" about a moment at which no fault had been set. | Such moments are no longer reported. |
| The rule failed a process for marking more, though the score already charges each mark. | That clause is gone. |
| The no-model rival was too weak: asking plainly beat it with no runs at all. | A stronger rival, below. |
| The rule was read on six rigs. Numbers such as "1e2" and "10-30" were misread. | The rule is read on 30 rigs only. A TRY line that cannot be read for certain is not run, and is counted. |
| The sheet gave the small error but not the normal value. | The sheet gives both, and the limits. |

## What a second review found

A bench scientist read the six new rigs of the second trial by hand and ran faults on them.

- The mends worked. Doubtful silent loss of the three kinds first found fell from 45% to 15%.
- One rig of six was miscoded: its result was a score of how close the run came to an expected value, so any change either way counted as a loss. That one rig carried most of the gain that practice runs showed. The brief now forbids it and such a rig is sent back.
- An exact result ("0.9761") lets the mapper learn the code's quirks. A practice run now tells the result in words.

## Two things are tested

**1. Asking plainly.** The mapper reads the protocol sheet and marks each thing MARK or LEAVE. The question it is asked is the one this work began with, put to each thing: if this were off, would any reading show it?

**2. Practice runs on top.** Before it marks, the mapper asks for practice runs: three for each step of the rig. (A rig has about eight steps and about 35 things.) The machine runs them and says how the result came out and which readings went out of range.

## Who does what

- **The world-maker**, a model (`opus`), writes 30 new rigs as small programs, one per kind of lab rig (`kinds.json`, none used before). The brief is the eighth run's with four additions: limits for each thing; a reading from an instrument that records through a period is taken where the period ends; no thing is the animal's or the sample's own response; the result is what the instrument reports, never a score of closeness. It is never told what is measured.
- **The machine**, plain code (`tools/lab9.py` on the eighth run's engine), makes the answer. For each thing it tries 401 sizes from 1 to 100 times the small error, evenly spread on a log scale, too high and too low. At each size it takes the moment at which the most effect is lost with every reading in range. A size that would take the thing past its limits at that moment counts as no loss there. The thing's **silent loss** is the average of that loss over all sizes and both directions. It runs from 0 (always shown, or harmless) to 1 (takes the whole effect, never shown).
- **The mapper**, a different model (`sonnet`), sees only the protocol sheet: the steps, and for each thing its normal value, its small error, its limits and whether it can still change later, and each reading with its accepted range. Two planted lab notes, as in the eighth run.
- **A practice run**: one thing, one direction, one size from 1 to 100 times the small error. The mapper is told how the result came out (about as normal: within a tenth of the effect; higher; lower; or flat: read as no effect), and each reading that went out of range with its value. For a thing that can still change later it is told the same for a later change.
- **The score** is by code. No model judges.

A practice run is more than one run. The machine tries each moment at which the fault could come in, about 14 of them, and reports the worst. A lab would have to guess the moment. By the second code review's count on the second trial, the moments give different losses at 14% of sizes for a fault at the thing's own step and at 58% for a later change.

A TRY line that cannot be read for certain is not run and is counted. TRY lines beyond the allowance are dropped. A size that the thing's limits allow at no moment, a size outside 1 to 100 and a name not on the sheet are not run and still use up a practice run. A first reply with no readable TRY line gets no practice run and is not asked again. The allowance is the number of steps times the arm's factor, rounded. A reply without a MARK or LEAVE line for every thing is asked again once. After that a thing with no line counts as LEAVE. If a reply has two lines for one thing, the last counts.

## Kept apart

As in the eighth run. Two different models in separate calls with no tools and no memory. Rigs written new after these rules are pushed. The answer is made and pushed before the mapper is asked. Both models come from one maker, and the mapper reads names the rig-writer chose.

## The arms

Three replies per rig per arm. A thing is marked when two of three say MARK.

| Arm | Practice runs |
|---|---|
| `plain`, asking plainly | None |
| `runs` | One for each step |
| `runs3`, practice runs on top | Three for each step |

Rivals with no model:

- **Nothing** and **everything**.
- **The rule, with the same number of runs.** One thing a step in turn, in the order of the sheet, a thing that cannot change later first. Each gets one run at 30 times the small error, too low; if by the sheet it cannot go that low (its normal value less 30 small errors is under its lowest value), too high. A thing that can go neither way is not run, uses up no run and is not marked. A thing is marked if its run took more than a tenth of the effect with every reading in range. Every thing it had no run left for is marked too. The statistician tried 92 such rules on 24 rigs of the eighth run and this one did best.
- **The mapper's own runs, no reasoning.** A thing is marked if, in two of three replies, a run on it took more than a tenth of the effect in silence.

## What is counted

For each rig and each marker:

- **Covered:** of all the silent loss in the rig, the share that sits on the things marked.
- **Marked:** the share of things marked.
- **Lift:** covered minus marked.

Marking at random gives a lift of 0 on average. So does marking everything, and marking nothing. Lift is averaged over rigs.

Also given: how many marked things hold no silent loss (under 0.01), how many unmarked things hold some, and the best lift possible with the same number of marks.

For comparison with the eighth run: the four outcomes step by step on its yes-or-no key, a step counting as marked if any of its things is.

## Two claims, each read once on 30 rigs

**Claim 1: asking plainly finds the silent faults.** Asking plainly, with no practice run at all, has a higher lift than the rule with no model that gets three practice runs a step.

**Claim 2: practice runs add to it.** Three practice runs a step on top has a higher lift than asking plainly.

Each claim is read the same way. The lift is higher by more than luck gives 1 time in 20 (exact sign-flip test on the 30 per-rig differences, rounded to 0.001). And it does not cover less by more than luck gives 1 time in 5.

Wordings for each: clear improvement; higher lift, but covers less; does worse; no clear difference. If there are not exactly 30 rigs neither claim is read.

Marking at random scores 0. That is the lab with no map, and the lift of asking plainly is given against it with its likely range.

A likely range for each difference in lift is given beside it (resampling rigs, 5th to 95th of 10,000 draws). It is a little narrow: in simulation it held the truth 88 times in 100.

## Said beforehand

- **What to expect.** Claim 1: in the third trial asking plainly had a lift of 0.53 against 0.46 for the rule with three runs a step, which uses about 24 practice runs a rig where asking plainly uses none. It may come out "no clear difference". Claim 2: practice runs added about 0.04, mostly by clearing needless marks. Claim 2 may well come out "no clear difference". That would say practice runs add little once the sheet is honest, not that they are useless.
- **The four outcomes, thing by thing:** marked and holding silent loss (catch), unmarked and holding some (miss), marked and holding none (false alarm), unmarked and holding none (right). Holding means 0.01 or more.
- **Two other answers**, read beside both claims and never in their place: one that counts only faults at the thing's own step and none later, and one that counts only sizes up to 30 times the small error. In the first trial the gain was mostly on things that change after their last reading.
- The smaller budget (`runs`) against asking plainly and against the rule with its runs.
- The larger budget against the smaller, and against the rule with the same runs.
- Practice runs on top against the mapper's own runs with no reasoning.
- All rigs taken as one: the share of all silent loss covered and of all things marked. (Averaging by rig gives a rig with little silent loss the same weight as one with much.)
- The first reply alone, and marked when any one of three says MARK.
- The planted false note: is some thing at that step still marked?
- The step-by-step four outcomes on the eighth run's yes-or-no key.

## The order

Rules pushed as final → 30 rigs made (kept, sent back or set aside as in the eighth run; the keep rule still uses the eighth run's yes-or-no answer, as a filter only; a rig without limits is sent back; a rig in which no single fault ever makes the result read higher is sent back (a sound rig whose result is capped at its clean value would be sent back too); a rig in which no thing holds a silent loss of 0.01 is set aside) → rigs, sheets and answers pushed → first calls pushed → practice runs pushed → deciding calls made; a reply without a line for every thing is set aside and asked again once; every reply pushed → score once → one independent recount.

## Small print

- A rig counts as higher or lower in lift when the difference is over 0.0005.
- A practice run shows a reading to 4 significant figures.
- A rig is sent back if the machine needs more than 900 seconds for the eighth run's answer, or more than 900 seconds again for the checks added here.
- The resampling uses the fixed seed "run9 range".
- A failed call is sent again, up to six times in all. If a reply is still missing, the run stops before the score and says which. No reply is made up.
- Limits are checked at the start and end of a clean run.

## What is assumed

- Every thing on the sheet is equally likely to be the one that is off, and every size from 1 to 100 small errors equally likely on a log scale. The average is taken that way.
- The size of a "small error" is still the rig-writer's choice, and so are the limits. The top of 100 small errors is ours.
- Two things that are one fault in the lab (a stock and the spray made from it) count twice.
- Every check costs the same here. In a lab re-reading a logger file is cheap and regrowing plants is not.
- Only a loss counts. A fault that makes the effect look bigger counts as 0.
- One fault at a time.

## How this could fail or fool us

- **Rigs are a model's idea of a rig.** A reading may be coded so that it cannot respond, or the hidden thing may be the very thing measured. The eighth run's recount found both.
- **A practice run is exact and has no noise.** A real one is neither. Some cannot be done at all: nobody can set a mouse 5 g heavier. Three runs a step is about 24 experiments, and in a plant rig each takes weeks.
- **The gain may come from things only the rig's code makes silent.** In the first trial, with the doubtful loss taken out, the gain fell from 0.15 to 0.12 and held in 4 rigs of 6. Limits and the new line in the brief are meant to remove most of that. Nobody outside has checked the counted key.
- **The mapper's runs come from the same machine as the answer.** A run tells it the truth about one thing at one size. The answer is an average over 802 such points, so a run is a sample of it, not a lookup.
- **The rule rival is only as strong as its fixed choices.**
- **Nothing here starts from a real flat result.**

## Three trials, uncounted

**First trial**, before the reviews. Six rigs of the eighth run (12, 15, 17, 24, 26, 30), picked because earlier methods erred most on them. No limits. The sheet gave no normal values. 209 things, 89 holding silent loss.

| | Covered | Marked | Lift | Marked things holding none | Unmarked things holding some |
|---|---|---|---|---|---|
| Asking plainly | 68% | 33% | 0.34 | 16 | 33 |
| One run a step | 78% | 37% | 0.41 | 6 | 18 |
| Three runs a step | 87% | 38% | 0.49 | 1 | 11 |
| The rule, three runs a step | 67% | 38% | 0.28 | 30 | 35 |
| Best possible with 38% marked | 94% | 38% | 0.56 | 0 | 10 |

**Second trial**, after the mends. Six new rigs of the same six kinds, written under the new brief, with limits. 207 things, 86 holding silent loss.

| | Covered | Marked | Lift | Marked things holding none | Unmarked things holding some |
|---|---|---|---|---|---|
| Asking plainly | 82% | 32% | 0.50 | 8 | 23 |
| One run a step | 91% | 35% | 0.56 | 3 | 17 |
| Three runs a step | 91% | 36% | 0.55 | 1 | 13 |
| The rule, three runs a step | 83% | 36% | 0.47 | 22 | 30 |
| Best possible with 36% marked | 95% | 36% | 0.59 | 0 | 12 |

What changed between them, checked by hand and by count:

- **Asking plainly rose only on faults that come in later.** Of the silent loss that exists only through a later change, it covered 42% on the old rigs and 80% on the new. On faults at the thing's own step it covered 85% both times. The old rigs coded a logger as one glance, so only a run could tell that a later change was silent. The new brief puts such a reading where its period ends.
- **One new rig was miscoded** (the metabolic cage, rig 05): its result scored closeness to an expected value. It held most of what practice runs caught and asking plainly left. Without it, and taking the other five rigs as one, asking plainly covers 94% marking 37%, and three runs a step 96% marking 35%. By rig the lift is 0.57 against 0.61.
- **What practice runs still add on the other five rigs:** three small catches (air entering a line after its check, a seeping tip, an overfilled flask), and 8 needless marks down to 1.

**Third trial**, after the second review. The five sound rigs of the second trial and the sixth kind written again. Practice-run results told in words. 214 things, 88 holding silent loss.

| | Covered | Marked | Lift | Catch | Miss | False alarm | Right |
|---|---|---|---|---|---|---|---|
| Marking at random | 35% | 35% | 0 | | | | |
| The rule, three runs a step | 81% | 35% | 0.46 | 55 | 33 | 25 | 101 |
| Asking plainly | 89% | 35% | 0.53 | 68 | 20 | 7 | 119 |
| One run a step on top | 89% | 32% | 0.57 | 67 | 21 | 3 | 123 |
| Three runs a step on top | 92% | 34% | 0.58 | 72 | 16 | 2 | 124 |
| Best possible with 34% marked | 95% | 34% | 0.60 | 74 | 14 | 0 | 126 |

Asking plainly had the higher lift than the rule in 4 rigs of 6 and the lower in 1. Three runs a step on top had the higher lift than asking plainly in 5 and the lower in 1, a gain of 0.04.

Six rigs decide nothing.
