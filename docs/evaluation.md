# How this gets scored

Declared before the harness is written, on purpose. Written down first so it cannot be adjusted to fit the result.

## The claim being tested

That a mapper reading only a setup description produces a blind spot list that beats matched baselines at covering faults it never saw.

That is the whole claim. It is deliberately small.

## What the mapper does

It asks one question of every step in the description. How do you know that happened?

A step goes on the list when the only answer is that the step itself said so, or that nothing said so.

The mapper gets the description and that question. It gets no catalogue of faults and no rules for the domain. The test is of the question.

## Separation

The mapper reads the setup description and nothing else. Its list is frozen and written to disk before any fault is generated.

The fault generator never sees the mapper, its prompt, or its list. It works from a runtime seed.

Neither side is edited after a comparison is run.

## Scoring

Plain code against a sealed answer. No model judges the result.

A fault counts as covered if the mapper named the place and the mechanism, not if it merely named the subsystem. The matching rule goes in code before the first run and does not change afterwards.

## Baselines, on the same budget

1. A random list of the same length, drawn from the same vocabulary of places and mechanisms.
2. Range and limit checks only, which is what a reasonable setup already has.

The mapper has to beat both. Beating only the random list is not interesting.

## Primary metric

Share of faults that are genuinely undetectable by the existing setup and that the mapper named, across seeds.

Reported with an interval across seeds, not a single number from one seed.

## Diagnostics, not headline

False alarm count. List length. Which fault families are missed. Time and token cost.

## What counts as a supportive result

The mapper beats both baselines across seeds rather than on one, and the advantage survives on fault families held out from anything the mapper could have been tuned on.

## What counts as a negative result

A baseline matches it. The advantage comes only from list length. Or it works on familiar setups and collapses on an unfamiliar one.

Any of these gets published as the finding.

## Generality

Setups come from more than one domain, and no single real incident is the design target. If the thing only works on the example that prompted it, that is an anecdote and it will be reported as one.

## Failure reporting

Misses are published next to hits, with the seed, so anyone can reproduce them.
