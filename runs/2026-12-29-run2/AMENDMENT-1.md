# Changes to the second run, made before any audit or mapper ran

Committed after the eight worlds were built and before any auditor or mapper was called. `PROTOCOL.md` is left as declared, apart from one line named below.

## 1. Real cases are added and are the main test

The made-up worlds can only show whether a model separates watched steps from unwatched ones in text a model wrote. A second part now runs the same three prompts on the methods sections of real published studies that were later retracted or shown wrong for a stated reason. Its rules are in [real/REAL.md](real/REAL.md). Where the two parts disagree, the real cases count for more.

## 2. One reply per prompt per world, not two

24 mapper replies on the made-up worlds, down from 48. The first run showed that repeat replies from one prompt on one protocol are near copies, and the comparison is made across worlds, so the second reply bought little. All eight worlds are kept.

## 3. Auditors and mappers are plain model calls with no tools

`PROTOCOL.md` said the mappers would be agents with file access, told to open nothing else, and listed that as a hole. They are now single calls made by `tools/call.py` with every tool switched off, from an empty folder. The model receives the prompt and the protocol text and nothing else. The same holds for the two auditors of each world, so the two lines of the auditor brief about reading a path and writing a file do not apply. The world file is pasted under the brief and the reply is the verdict. `tools/make_jobs.py` builds every prompt that is sent, and the prompts as sent are kept.

Because no agent can read a file, the encryption step in the declared order adds nothing and is dropped. The worlds, verdicts and keys are committed with their SHA-256 before the mappers are called, in the clear.

## 4. Models

Auditor A is the alias `opus`. Auditor B and the builders are the model that ran the session. The mappers are the alias `sonnet`. The line in `PROTOCOL.md` that gave the session model by name has been cut to "the model running this session". This repository does not name it.
