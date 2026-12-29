# First blind run, 29 Dec 2026

Written and committed before any test world exists. The commit history is the record of the order.

## What is being tested

Whether a model, given only a written protocol and the one question, lists the lines where something could go wrong with nothing in the protocol showing it.

This tests the reading. It does not test whether unwatched steps are where real labs lose results. The answer key is built on the same idea as the question, so that second claim needs real incidents and is not touched here.

## Order

1. This file, the prompts in `prompts/` and the scoring code in `src/blindspot/` are committed.
2. Four agents each write one world, a protocol plus a hidden answer, from `prompts/builder.md`. A second agent audits each one from `prompts/auditor.md` and its corrected file is the answer key.
3. The answer keys are encrypted on disk. Only the protocol text and a SHA-256 of each key are committed.
4. The mapper runs. Each run is a fresh agent given the prompt and the protocol text and nothing else. Its reply is saved as it came.
5. The replies are committed. That is the freeze.
6. The keys are decrypted and committed. Anyone can check them against the hashes from step 3.
7. `python -m blindspot.run runs/2026-12-29` scores every reply. No model judges anything.

## Worlds

Four domains. A cell viability plate assay, a qPCR expression measurement, a stereotaxic viral injection with a behavioural readout, and a thin-film solar cell made by spin coating. One is close to the example that prompted the project and three are not.

## Mappers

- `question`. The prompt in `prompts/question.txt`. The question, its three answers and three cautions. No list of faults and no rules for any domain.
- `plain`. The prompt in `prompts/plain.txt`. Same task, same output, without the question. This is the control for whether the question adds anything to what the model does unprompted.

Three runs of each prompt on each world, 24 replies in all. The mapper is a smaller model than the one that writes the worlds, called by the alias `sonnet`, version not pinned.

A reply that cannot be parsed is asked for once more with the same prompt, and the retry is logged.

## Scoring

A map is the set of line numbers in a reply. A hidden step is a blind spot when its kind is anything other than witnessed. A blind step is covered when its line is in the map.

This is looser than `docs/evaluation.md`, which asks for the place and the mechanism. Mechanism cannot be matched by code, so it is not scored. The mapper's stated reasons are saved for anyone to read.

Reported for each reply:

- Recall. The share of blind lines listed.
- Precision. The share of listed lines that are blind.
- The same two numbers for a random list of the same length, and the exact chance that such a list does at least as well.
- The four arms from `docs/evaluation.md`, worked out by formula. Every step is given the same 3% chance of breaking per run, because nobody knows the real rates. The other constants are at the top of `src/blindspot/score.py`.

The headline is the false-failure rate. Of the working candidates a loop tests, the share written down as failures.

## What would count against it

- The question map does no better than a random list of the same length.
- The plain prompt does as well as the question.
- It works on the injection world and not on the other three.

Any of these gets reported as the finding.

## Known holes in this run

- The worlds are written by a model, and so is the map. They share habits of thought. A different, smaller model does the mapping, which narrows this and does not close it.
- The answer key comes from one builder and one auditor, both models. Nothing independent of them checks it.
- Line numbers are a coarse match. A line can be listed for the wrong reason and still count.
- Four worlds is few. Read the spread, not the average.
- Agents are told not to open files. That is an instruction, not a lock. The lock is that the answer keys are encrypted while the mapper runs.
