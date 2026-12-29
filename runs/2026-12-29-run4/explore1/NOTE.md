# Follow-up after the review: the model with the narrow question

Written after the independent review of RESULTS.md and before this was run. It is not part of the test set beforehand.

## Why

RESULTS.md said the result points to taking the model out of the decision more than to a different model. The reviewer pointed out that this was not tested. The check was built for cell lines and the model's review was a general one. The fair comparison gives the model the same narrow job.

## What is run

The same reader (the `sonnet` alias) is shown each of the 124 group A studies once, with the narrow question of the third run's follow-up, unchanged: `runs/2026-12-29-run3/explore1/flag.txt`. It asks whether the study names a material publicly known, by name, to be misidentified, contaminated or not what it is sold as. The text is the one the plain review was given. A study is flagged if the reply does not begin with NONE.

## What is reported

The four outcomes on the 62 pairs, and an exact sign test on the pairs where one study is flagged and the other is not, beside the code check's count.

## What it cannot show

The model may have read these papers and their retraction notices. No memory check is made, so a good count here may be memory. The code check cannot remember. That difference is the reason for the code check, and this follow-up does not remove it.
