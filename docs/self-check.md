# Running it on ourselves

Planned as the last chapter. If the method is worth anything it should find holes in this harness, so here is a first pass done by hand.

The method is one question, asked of every claim the harness makes. How do you know that happened?

Every item below got one of two answers. The thing itself said so, or nothing said so. Either way it is a claim with nothing able to contradict it, which is this project's own definition of a blind spot.

## 1. The seed in the report

The report says which seed produced the faults. The thing that writes that line is the same thing that drew the faults. If it ever logged a seed it did not use, nothing here would notice.

Possible fix. Recompute the fault set from the logged seed in a separate process and compare, or save the generated faults themselves rather than only the seed.

## 2. The freeze is self-reported

The mapper's list is supposed to be frozen before any fault exists. That ordering is enforced by the same program that does both. No artefact outside the run proves the list existed first.

Possible fix. Hash the list and commit it before generating, so the ordering lives in a history nobody here controls.

## 3. Shared vocabulary between the two sides

The mapper and the fault generator are separated, but if the same person or the same model wrote both, they share priors. The mapper could score well on shared phrasing rather than on insight, and the scoring would not know the difference.

Possible fix. Setups and faults written by someone else, and a held-out family nothing here was tuned on.

## 4. The matching rule has its own error rate, and nobody measures it

Scoring decides whether a named blind spot matches a generated fault. A loose rule inflates every score, including the baselines. A tight rule deflates them. The matcher is a measurement and it is currently unchecked.

Possible fix. Hand-label a sample and report how often the matcher agrees.

## 5. The sealed truth could be wrong

This is the worst one. Ground truth about which faults are undetectable comes from the fault generator. If it believes a fault is invisible when some existing signal would in fact catch it, the mapper is scored against a fiction and the whole result is void with no symptom.

Possible fix. An independent detectability check, ideally the structural analysis described in prior-art.md, run by code that shares nothing with the generator.

## 6. The model moves under you

If either side calls a model that changes, a rerun later is a different experiment. Nothing in a report would show it unless the version is recorded.

Possible fix. Pin and record the model identifier, and refuse to pool results across versions.

## 7. Same seed, different output

A seed only reproduces a run if everything downstream is deterministic. Model sampling usually is not. Then the seed in the report is decoration.

Possible fix. Save the faults, not the recipe for them.

## 8. Who chose the setups

If the setup descriptions were written by the same person who wrote the mapper, they may quietly be the setups it handles well.

Possible fix. Take setups from published methods sections written by other people.

## 9. No edits after seeing the misses

That rule is currently kept by one person's word. There is no artefact that would show a violation.

Possible fix. Public commit history, with the protocol committed before the first run.

---

## What this pass says

Nine holes, and the method found them by asking one question over and over. How do you know that happened? Each time the answer was one source at most, with nothing able to contradict it.

None of the nine needed a guess about what would go wrong. Nobody had to imagine a wrong seed being logged. It was enough to see that nothing else checks the seed.

Seven of the nine close the same way, by writing an artefact down at the time instead of trusting the process afterwards. That is also the answer this gives a lab. A setup unlike this one would show whether that is a general constraint or the method's only move.

Number 5 does not close that way. It needs a genuinely independent second source, and that one is hard. That is the honest state of it.

## Later

He wants an agent to generate these self-check scenarios rather than doing it by hand, in the way the Deutsch harness makes its worlds. Noted as planned. Open question first, whether the scenarios are invented once and saved with their seeds so runs stay repeatable. That is a suggestion from the chat and not a decision.
