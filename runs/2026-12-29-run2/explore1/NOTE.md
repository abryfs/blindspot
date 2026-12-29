# Follow-up after the results, exploratory

Written after the real-case and made-up results were scored, and before this follow-up was run. It is not part of the declared test and cannot rescue it. It is here to learn why the declared test came out as it did.

## Why

In the declared test each reply could list only 3 passages. The replies spent them on study design, statistics and controls. The step that actually failed was usually a plain statement of what a material was and where it came from. The idea this project started from was never a short list. It was a map: every step marked as watched or not. So the open question is whether the full map marks the failed step as a blind spot, and how much of everything else it marks too.

## What is run

One call per case per prompt on the same 27 cases with the same keys. Plain calls, no tools, the mapper model.

- `mark-question.txt`. Every passage gets the question and one of the three answers, or 0 when the conclusions do not depend on it.
- `mark-plain.txt`. Every passage gets a yes or no: does it need checking before the conclusions can be relied on.

## What is measured

For each case, whether a key passage is marked (answer 2 or 3, or yes), and what share of all passages is marked. A map that marks nearly everything will mark the failed step and tell nobody anything, so the number that matters is the first minus the second, compared across cases with the same sign-flip test.
