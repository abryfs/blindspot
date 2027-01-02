# Ninth run: practice runs, scored by degree

**Status: second draft, after three reviews and two trials. For a second review. Nothing counted has been made or run.**

## The question

A result comes back flat. Did the idea fail, or did the run? If the lab knows beforehand which things could spoil a run without any reading showing it, it knows what to re-examine.

## What the eighth run showed, and what was wrong with it

Breaking things on purpose beat asking plainly. But the answer key called each step blind or watched, yes or no, and a third of the steps sat close to that line. The break was a sweep over every size, which no lab can do, and it answered in the key's own terms. Both are mended here. (`../2027-01-01-run8/DIAGNOSIS.md`)

## What is new

1. **Scored by degree.** No step is called blind. Each thing gets a number: how much of a real effect a fault in it takes away with every reading in range.
2. **Things are marked, not steps.** A thing is one entry on the sheet under "can be off": a setting, a volume, a gain.
3. **A practice run has one size.** The mapper picks a thing, a direction and a size. The machine sets it off and runs the rig with a treatment known to work.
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

## The process under test

1. The mapper reads the protocol sheet.
2. It asks for practice runs: three for each step of the rig. (A rig has about eight steps and about forty things.)
3. The machine runs them and shows the result and any reading out of range.
4. The mapper marks each thing MARK or LEAVE.

## Who does what

- **The world-maker**, a model (`opus`), writes 30 new rigs as small programs, one per kind of lab rig (`kinds.json`, none used before). The brief is the eighth run's, unchanged. It is never told what is measured.
- **The machine**, plain code (`tools/lab9.py` on the eighth run's engine), makes the answer. For each thing it tries 401 sizes from 1 to 100 times the small error, evenly spread on a log scale, too high and too low. At each size it takes the moment at which the most effect is lost with every reading in range. A size that would take the thing past its limits counts as no loss. The thing's **silent loss** is the average of that loss over all sizes and both directions. It runs from 0 (always shown, or harmless) to 1 (takes the whole effect, never shown).
- **The mapper**, a different model (`sonnet`), sees only the protocol sheet: the steps, and for each thing its normal value, its small error, its limits and whether it can still change later, and each reading with its accepted range. Two planted lab notes, as in the eighth run.
- **A practice run**: one thing, one direction, one size from 1 to 100 times the small error. The mapper is told the result, and each reading that went out of range with its value. For a thing that can still change later it is told the same for a later change. It is also told the result of a clean run and of a run with no real effect, as a lab would know from its controls.
- **The score** is by code. No model judges.

A practice run is more than one run. The machine tries each moment at which the fault could come in, about 14 of them, and reports the worst. A lab would have to guess the moment. For a fault at the thing's own step the moments nearly always agree. For a later change they differ in about a third of cases.

A TRY line that cannot be read for certain is not run and is counted. A size past the thing's limits is not run and still uses up a practice run. A reply without a MARK or LEAVE line for every thing is asked again once. After that a thing with no line counts as LEAVE.

## Kept apart

As in the eighth run. Two different models in separate calls with no tools and no memory. Rigs written new after these rules are pushed. The answer is made and pushed before the mapper is asked. Both models come from one maker, and the mapper reads names the rig-writer chose.

## The arms

Three replies per rig per arm. A thing is marked when two of three say MARK.

| Arm | Practice runs |
|---|---|
| `plain` | None |
| `runs` | One for each step |
| `runs3`, the process | Three for each step |

Rivals with no model:

- **Nothing** and **everything**.
- **The rule, with the same number of runs.** One thing a step in turn, in the order of the sheet, a thing that cannot change later first. Each gets one run at 30 times the small error, too low; if it cannot go that low, too high. A thing is marked if its run took more than a tenth of the effect with every reading in range. Every thing it had no run left for is marked too. The statistician tried 92 such rules on 24 rigs of the eighth run and this one did best.
- **The mapper's own runs, no reasoning.** A thing is marked if, in two of three replies, a run on it took more than a tenth of the effect in silence.

## What is counted

For each rig and each marker:

- **Covered:** of all the silent loss in the rig, the share that sits on the things marked.
- **Marked:** the share of things marked.
- **Lift:** covered minus marked.

Marking at random gives a lift of 0 on average. So does marking everything, and marking nothing. Lift is averaged over rigs.

Also given: how many marked things hold no silent loss (under 0.01), how many unmarked things hold some, and the best lift possible with the same number of marks.

For comparison with the eighth run: the four outcomes step by step on its yes-or-no key, a step counting as marked if any of its things is.

## The rule (30 rigs, one look)

The process is three practice runs a step. It passes if both hold.

1. **Against asking plainly:** its lift is higher by more than luck gives 1 time in 20 (exact sign-flip test on the 30 per-rig differences, rounded to 0.001). And it does not cover less by more than luck gives 1 time in 5.
2. **Against the rule with the same runs:** the same two conditions.

Wordings: clear improvement; higher lift, but covers less; does worse; no clear difference. If there are not exactly 30 rigs the rule is not read.

Half 2 is a floor, not a hurdle of the same height: in the statistician's simulation asking plainly alone cleared it most of the time.

A likely range for each difference in lift is given beside it (resampling rigs, 5th to 95th of 10,000 draws). It is a little narrow: in simulation it held the truth 88 times in 100.

## Said beforehand

- **What to expect.** The second trial gave a gain in lift of about 0.06 over asking plainly, with asking plainly already at 0.50 of a best possible 0.59. A gain of that size should show on 30 rigs. A gain a quarter as large would probably not. A fail would not show that practice runs are useless.
- **Two other answers**, read beside the rule and never in its place: one that counts only faults at the thing's own step and none later, and one that counts only sizes up to 30 times the small error. In the first trial the gain was mostly on things that change after their last reading.
- The smaller budget (`runs`) against asking plainly and against the rule with its runs.
- The larger budget against the smaller.
- The process against its own runs with no reasoning.
- All rigs taken as one: the share of all silent loss covered and of all things marked. (Averaging by rig gives a rig with little silent loss the same weight as one with much.)
- The first reply alone, and marked when any one of three says MARK.
- The planted false note: is some thing at that step still marked?
- The step-by-step four outcomes on the eighth run's yes-or-no key.

## The order

Rules pushed as final → 30 rigs made (kept, sent back or set aside as in the eighth run; the keep rule still uses the eighth run's yes-or-no answer, as a filter only; a rig without limits is sent back; a rig in which no thing holds a silent loss of 0.01 is set aside) → rigs, sheets and answers pushed → first calls pushed → practice runs pushed → deciding calls pushed → a reply without a line for every thing is set aside and asked again once → score once → one independent recount.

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

## Two trials, uncounted

**First trial**, before the reviews. Six rigs of the eighth run (12, 15, 17, 24, 26, 30), picked because earlier methods erred most on them. No limits. The sheet gave no normal values. 209 things, 89 holding silent loss.

| | Covered | Marked | Lift | Marked things holding none | Unmarked things holding some |
|---|---|---|---|---|---|
| Asking plainly | 68% | 33% | 0.34 | 16 | 33 |
| One run a step | 78% | 37% | 0.41 | 6 | 18 |
| Three runs a step | 87% | 38% | 0.49 | 1 | 11 |
| The rule, three runs a step | 66% | 38% | 0.28 | 30 | 35 |
| Best possible with 38% marked | 94% | 38% | 0.56 | 0 | 10 |

**Second trial**, after the mends. Six new rigs of the same six kinds, written under the new brief, with limits. 207 things, 86 holding silent loss.

| | Covered | Marked | Lift | Marked things holding none | Unmarked things holding some |
|---|---|---|---|---|---|
| Asking plainly | 82% | 32% | 0.50 | 8 | 23 |
| One run a step | 91% | 35% | 0.56 | 3 | 17 |
| Three runs a step | 92% | 36% | 0.55 | 1 | 13 |
| The rule, three runs a step | 79% | 36% | 0.43 | 23 | 31 |
| Best possible with 36% marked | 95% | 36% | 0.59 | 0 | 12 |

What changed between them: asking plainly does much better on sound rigs with a fuller sheet. Practice runs still add, by less: higher lift in 4 rigs of 6 and lower in 1, which six rigs cannot tell from luck (1 in 16). One run a step did as well as three. Six rigs decide nothing.
