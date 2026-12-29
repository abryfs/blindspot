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

## Four arms, on the same faults and the same budget

The same simulated worlds are run four ways.

1. **As it is.** Range and limit checks only, which is what a reasonable setup already has.
2. **With the map.** The map is the list of steps the result depends on, each marked watched or blind spot. This arm puts a check on each blind spot the mapper listed.
3. **Random.** The same number of checks, placed at random from the same vocabulary of places.
4. **Ceiling.** Checks placed knowing the faults. Nothing real can have this. It marks the most any map could do.

The map has to beat arms 1 and 3. Beating only arm 1 shows that checking more helps. It does not show the map knew where to look.

A listed place becomes a check in the simulated world by the matching rule above, fixed in code before the first run.

## Primary metric

Working candidates written down as failures, per arm, across seeds. That is a real candidate whose run broke silently, so its flat result went on record as the idea not working.

It is counted as a share of the working candidates that were tested, not as a raw count. A raw count falls whenever checks eat budget and fewer candidates get tested, which would credit a map that hit nothing.

The headline is the share of the gap between arm 1 and arm 4 that the map closes.

Reported with an interval across seeds, not a single number from one seed.

Two numbers are reported beside it and never folded into it. Working candidates found, and candidates the budget did not reach. A caught fault costs time, so a map can cut false failures and still find fewer candidates on a fixed budget. If that happens it goes in the result.

## Changed before any run

Dated 29 Dec, with no harness built and nothing run.

The first draft had two baselines and one headline, the share of undetectable faults the mapper named. The limit-check baseline scores zero on that by definition, because the metric counts only faults limit checks cannot see. So beating it proved nothing. The headline also rewarded naming a fault, not changing what gets written down. Coverage is kept below as a diagnostic.


## Changed after the first run

29 Dec 2026. One sentence under "Four arms" was reworded after the first run's results were out, to say what the map is. No arm, metric or rule changed. Noted here because this file says at the top that it was written first.

The first run also showed three things about this protocol. The headline rate cannot fall when a list gets longer, because the false-alarm and cost terms cancel out of it. The random arm draws from every line, including lines that hold no step. And no interval was reported, although one is promised here. See the review section of [runs/2026-12-29/RESULTS.md](../runs/2026-12-29/RESULTS.md).

## Diagnostics, not headline

Coverage, the share of undetectable faults the mapper named. False alarm count. List length. Which fault families are missed. Time and token cost.

## What counts as a supportive result

The map beats arms 1 and 3 across seeds rather than on one, and the advantage survives on fault families held out from anything the mapper could have been tuned on.

## What counts as a negative result

Arm 1 or arm 3 matches it. The advantage comes only from list length. Or it works on familiar setups and collapses on an unfamiliar one.

Any of these gets published as the finding.

## Generality

Setups come from more than one domain, and no single real incident is the design target. If the thing only works on the example that prompted it, that is an anecdote and it will be reported as one.

## Failure reporting

Misses are published next to hits, with the seed, so anyone can reproduce them.
