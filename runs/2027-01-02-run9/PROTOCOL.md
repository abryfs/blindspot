# Ninth run: practice runs, scored by degree

**Status: draft, for review. Nothing counted has been made or run.**

## The question

A result comes back flat. Did the idea fail, or did the run? If the lab knows beforehand which things could spoil a run without any reading showing it, it knows what to re-examine.

## What the eighth run showed, and what was wrong with it

Breaking things on purpose beat asking plainly. But the answer key called each step blind or watched, yes or no, and a third of the steps sat close to that line. The break was a sweep over every size, which no lab can do, and it answered in the key's own terms. Both are mended here. (`../2027-01-01-run8/DIAGNOSIS.md`)

## What is new

1. **Scored by degree.** No step is called blind. Each thing gets a number: how much of a real effect a fault in it takes away with every reading in range.
2. **Things are marked, not steps.** A thing is one entry on the sheet under "can be off": a setting, a volume, a gain.
3. **A practice run has one size.** The mapper picks a thing, a direction and a size. The machine sets it off and runs the rig once with a treatment known to work. That is what a lab can do.

## The process under test

1. The mapper reads the protocol sheet.
2. It asks for practice runs: three for each step of the rig. (A rig has about eight steps and about forty things.)
3. The machine runs them and shows the result and any reading out of range.
4. The mapper marks each thing MARK or LEAVE.

## Who does what

- **The world-maker**, a model (`opus`), writes 30 new rigs as small programs, one per kind of lab rig (`kinds.json`, none used before). The brief is the eighth run's, unchanged. It is never told what is measured.
- **The machine**, plain code (`tools/lab9.py` on the eighth run's engine), makes the answer. For each thing it tries 401 sizes from 1 to 100 times the small error, evenly spread on a log scale, too high and too low. At each size it takes the moment at which the most effect is lost with every reading in range. The thing's **silent loss** is the average of that loss over all sizes and both directions. It runs from 0 (always shown, or harmless) to 1 (takes the whole effect, never shown).
- **The mapper**, a different model (`sonnet`), sees only the protocol sheet. It is the eighth run's sheet, with the planted lab notes.
- **A practice run**: one thing, one direction, one size from 1 to 100 times the small error. The mapper is told the result, and each reading that went out of range with its value. For a thing that can still change later it is told the same for a later change. It is also told the result of a clean run and of a run with no real effect, as a lab would know from its controls.
- **The score** is by code. No model judges.

A practice run is not quite one run. The machine tries each moment at which the fault could come in and reports the worst. A lab would have to guess the moment.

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
- **The rule, with the same number of runs.** One thing a step in turn, a thing that can still change later first, in the order of the sheet. Each is run too high and too low at 100 times the small error. A thing is marked if a run took more than a tenth of the effect with every reading in range. The size of 100 was chosen because it did best on the 30 rigs of the eighth run.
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

The process passes if both hold.

1. **Against asking plainly:** its lift is higher by more than luck gives 1 time in 20 (exact sign-flip test on the 30 per-rig differences, rounded to 0.001). And it is not a trade: it does not cover less, nor mark more, by more than luck gives 1 time in 5.
2. **Against the rule with the same runs:** its lift is higher by more than luck 1 in 20, and it does not cover less by more than luck 1 in 5.

Wordings: clear improvement; higher lift, but a trade; does worse; no clear difference. If there are not exactly 30 rigs the rule is not read.

A likely range for each difference is given beside it (resampling rigs, 5th to 95th of 10,000 draws).

## Said beforehand

- The smaller budget (`runs`) against asking plainly and against the rule with its runs.
- The larger budget against the smaller.
- The process against its own runs with no reasoning.
- The planted false note: is some thing at that step still marked?
- Marked when any one of three says MARK.
- The step-by-step four outcomes on the eighth run's key.

## The order

Rules pushed as final → 30 rigs made (kept, sent back or set aside exactly as in the eighth run; the keep rule still uses the eighth run's yes-or-no answer, as a filter only) → rigs, sheets and answers pushed → first calls pushed → practice runs pushed → deciding calls pushed → a reply without a line for every thing is set aside and asked again once → score once → one independent recount.

## What is assumed

- Every thing on the sheet is equally likely to be the one that is off, and every size from 1 to 100 small errors equally likely on a log scale. The average is taken that way.
- The size of a "small error" is still the rig-writer's choice, and so is the top of the range.
- Only a loss counts. A fault that makes the effect look bigger counts as 0.
- One fault at a time.

## How this could fail or fool us

- **Rigs are a model's idea of a rig.** A reading may be coded so that it cannot respond, or the hidden thing may be the very thing measured. The eighth run's recount found both.
- **A practice run is exact and has no noise.** A real one is neither.
- **The mapper's runs come from the same machine as the answer.** A run tells it the truth about one thing at one size. The answer is an average over 802 such points, so a run is a sample of it, not a lookup.
- **The rule rival is only as strong as its fixed choices.**
- **Nothing here starts from a real flat result.**

## The trial, uncounted

Six rigs of the eighth run: 12, 15, 17, 24, 26, 30, picked because asking plainly or the old process erred most on them. 209 things, 89 holding silent loss.

| | Covered | Marked | Lift | Marked things holding none | Unmarked things holding some |
|---|---|---|---|---|---|
| Asking plainly | 68% | 33% | 0.34 | 16 | 33 |
| One run a step | 78% | 37% | 0.41 | 6 | 18 |
| Three runs a step | 87% | 38% | 0.49 | 1 | 11 |
| The rule, three runs a step | 36% | 12% | 0.24 | 0 | 64 |
| The mapper's own runs, no reasoning | 57% | 21% | 0.36 | 0 | 47 |
| Best possible with 38% marked | 94% | 38% | 0.56 | 0 | 10 |

Three runs a step had the higher lift in 6 rigs of 6 against asking plainly. Six seen rigs decide nothing.
