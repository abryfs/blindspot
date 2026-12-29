# Second blind run

Written and committed before any test protocol for this run exists. GitHub's record of pushes is the outside record of the order.

## Why a second run

The first run is in [../2026-12-29](../2026-12-29/RESULTS.md). Three reviews found that nothing could be concluded from it. This run changes five things.

1. **A control with no hint.** In the first run the prompt "without the question" still told the model to look for faults nobody would notice. That is the idea itself. This run adds a prompt that only asks for a review.
2. **An answer key that does not use the question's words.** The builder no longer sorts steps into the question's kinds. It lists concrete faults and, for each, the lines that would come out differently if the fault happened. A line is silent when that list is empty.
3. **Two auditors who do not see each other.** Only what the builder and both auditors agree on is scored. Everything else is marked disputed, left out of the main score, and published.
4. **Every prompt lists exactly 8 lines.** In the first run the lists had different lengths and the measure rewarded length.
5. **The protocol is the unit.** Eight protocols, two replies per prompt on each, and the comparison is made across the eight.

## What is being tested

Whether telling a model to look for faults that would go unseen makes it find more silent lines in a written protocol than asking it for an ordinary review. And whether the question adds anything to that one-sentence hint.

This is a test of reading. A silent line here is one the builder constructed and two auditors accepted. It is not a place where a real lab is known to have lost a result. A good score shows the model can tell watched steps from unwatched ones when told to. It does not show that doing so saves experiments. That needs real records, which are being collected separately.

## Order

1. This file, the prompts in `prompts/` and `src/blindspot/run2.py` are committed and pushed.
2. Eight builder agents each write one world from `prompts/builder.md`. `python -m blindspot.run2 check` must pass. A builder whose file fails is told what failed and asked to fix it.
3. Two auditor agents per world each write a verdict file from `prompts/auditor.md`. They run on different models and do not see each other's file.
4. `python -m blindspot.run2 consensus` turns each world and its two verdict files into a key. No judgement is applied.
5. The worlds, verdicts and keys are packed and encrypted. The encrypted file, a SHA-256 of each plain file, and the protocol texts in `setups/` are committed and pushed.
6. The mappers run. Each is a fresh agent given one prompt and one protocol text. Its reply is saved as it came.
7. The replies are committed and pushed. That is the freeze.
8. The passphrase and the plain files are committed. Anyone can decrypt the file from step 5 and check the hashes.
9. `python -m blindspot.run2 score` scores every reply.

## Worlds

Eight domains, none used in the first run. A western blot after gene knockdown, a cytokine ELISA on stimulated blood cells, flow cytometry of a surface marker after drug treatment, an antimicrobial broth microdilution, a zebrafish larval movement assay, coin-cell battery cycling with an electrolyte additive, oral dosing in mice with a glucose tolerance readout, and a fixed-bed catalyst test.

## Models

Recorded by the name they were called with. Exact versions are not available to this run and are not pinned.

- Builders and auditor B. The model running this session, Claude Fable 5.2 by its configured name.
- Auditor A. The alias `opus`.
- Mappers. The alias `sonnet`.

## Prompts

- `bare`. Review the protocol and list the 8 lines where a problem is most likely to make the conclusion wrong.
- `hint`. List the 8 lines where something could go wrong that would make the conclusion wrong without anyone noticing.
- `question`. The question, its three answers and three cautions, then the same 8 lines.

All three ask for the line where the problem arises, and for the same JSON.

Two replies per prompt per world, 48 in all. The first 8 distinct valid line numbers of a reply are used. A reply that cannot be parsed is asked for once more with the same prompt, and the retry is logged.

## The key

`run2.py` labels every line.

- **silent.** The line holds faults that show nowhere, and both auditors agree on each. Or it holds no fault and both auditors, separately, added a silent one there.
- **shown.** Every fault on the line shows somewhere, both auditors agree on each, and neither added a silent fault there.
- **none.** No fault, and neither auditor added one.
- **disputed.** Anything else, and any line an auditor says gives the answer away.

A world with fewer than 4 silent or fewer than 4 shown lines after this is left out of the analysis and listed.

## Scoring

The measure is the number of silent lines among the 8 a reply lists. A listed disputed line counts as not silent. For each world and prompt the two replies are averaged.

Reported beside it:

- Where the other listed lines fell. Shown, none or disputed.
- The same count with a second rule, where a silent line also counts when the reply lists a line the builder marked as looking related to it. Reported, not the main measure.
- Three baselines for each world. Eight lines drawn at random from all lines. Eight drawn at random from lines that hold a fault. The eight longest lines.

## The comparisons

Each is a paired difference across the usable worlds, with an exact two-sided sign-flip test. With eight worlds the smallest p this test can give is 0.008.

- **Main.** `hint` minus `bare`.
- `question` minus `hint`.
- `question` minus `bare`.
- Each prompt minus each baseline.

No correction is made for the number of comparisons. Only the main one is treated as a test. The rest are reported as description.

## What each outcome would mean

- `hint` beats `bare`, p at or below 0.05. Telling the model what to look for changes what it finds. The idea is doing something for a model reader.
- `hint` and `bare` are level, or `bare` is ahead. Either the model already looks for this unprompted, or it cannot tell watched from unwatched when told to. Looking at where the `bare` lists fell, silent against shown, says which. Either way the idea adds nothing for a model reader on protocols like these.
- `question` beats `hint`. The wording adds something beyond the one-sentence hint.
- `question` and `hint` are level. The wording is a way to explain the idea to people and not a better instruction for a model.
- No prompt beats eight random lines drawn from lines that hold a fault. The model cannot separate silent from shown at all, and the earlier result was the easy baseline.
- Fewer than six worlds are usable, or under half of all fault lines get a silent or shown label. The key is too contested to measure against, and that is the finding.

Whatever happens is reported.

## Known holes

- Models write the protocols, the faults, the verdicts and the lists. Two auditors on two models narrow this and do not close it. No person checks the keys.
- The key decides what silent means. A model told to look for silent faults is closer to the builder's task than one told to review. So `hint` over `bare` is the expected direction, and its size matters more than its sign.
- The eight-line limit forces a ranking. A reply may know of a ninth silent line.
- A line is matched by number. The reason given is not checked.
- The lock on the answers is partial. The plain files are encrypted while the mappers run and the encrypted file is committed first. But the mappers are agents on the same machine with file access, told to open nothing else, and records of the builder agents' own sessions exist on that machine. The number of tool calls each mapper made is logged. One read and one write is what a clean run looks like.
- This run and its write-up are produced by an AI agent in one session.
