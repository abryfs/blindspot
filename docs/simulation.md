# How the simulation is put together

The protocol lives in evaluation.md. This is the reasoning behind the harness.

## Two modes, kept apart

Agreed on the call, Dec 28.

**Frozen set.** An agent invents the scenarios once. They are saved along with their seeds and committed. Every reported number comes from this set. Anyone can rerun it and get the same worlds, which is what makes a number worth anything.

**Generate new ones.** A second mode that invents fresh scenarios on demand, for anyone who suspects the frozen set was tuned to.

The two never get pooled. Results from the fresh mode are reported separately and are expected to be worse. If they are much worse, that is the finding.

The reason for the split. Fresh worlds every run means nobody can replicate the result. One frozen set alone means nobody can rule out tuning. Running both, separately, answers both objections.

## What this closes

Saving the scenarios themselves, rather than only the seed that made them, closes two of the holes in self-check.md. The seed stops being decoration, since the worlds no longer depend on a model behaving identically months later.

It does not close the one that matters most, which is that the sealed answer still comes from a single source.

## Still open

- Does the fault generator get a budget, and is it scored on faults that survive the mapper? That turns the two into adversaries, which is useful and makes the result harder to read. Decide before building, not after.
- How faults get drawn so they are neither trivially findable nor arbitrary.
- What a setup description looks like, how long, how technical, and who writes it. Ideally not us, for the reason in self-check.md. One thing follows from the method. The mapper asks of each step, how do you know that happened, so the description has to say what reports each step. Where it does not, the answer is that nothing said so, and the step goes on the list.
- Where the sealed ground truth about detectability comes from, and who is allowed to see it.
