# Real cases

Written and committed before any model was asked to locate a failure or to review a case.

## What this part asks

A study was published. Later, a retraction notice or another paper said that a specific thing had gone wrong in it, and nobody had noticed at the time. Take the methods section as it was published, before anyone knew. Does a model reading it put the step that later turned out to have failed among the few it flags? And does telling the model to look for faults that would go unseen raise that rate over asking for an ordinary review?

Here the answer was not written by a model. It is where the study actually failed.

## Where the cases come from

Two lists, fixed before any text was read by a locator.

1. **A rule.** Every record in the open Retraction Watch database (file fetched 29 December 2026) that is a retraction dated 1 January 2023 or later, carries one of the reasons Error in Materials, Contamination of Materials, Contamination of Cell Lines/Tissues or Error in Cell Lines/Tissues, and carries no reason that points to misconduct, manipulation, paper mills, plagiarism, authorship or ethics. That gave 60 records. The 42 in journals likely to be open access were looked up.
2. **A hand search.** Twelve named cases from a search for documented silent failures, chosen before any of their texts was opened.

All 54 are in [candidates.json](candidates.json), with what happened to each.

A case goes forward when the full text of the original and the text of the later account are both in the open PubMed Central archive on AWS, which is the only article source this session could open, and when the code finds a methods section of at least 12 passages. Thirty cases passed. The other 24 are listed with the reason.

The article texts are not copied into this repository. The archive ids are listed, with a SHA-256 of each prepared text, and `python -m blindspot.real prep` rebuilds a case from the archive file.

## How a case is prepared

`src/blindspot/real.py` does it with no judgement. It takes the title, the abstract and the methods section of the original, and cuts the methods into numbered passages at paragraph breaks, splitting long paragraphs at sentence ends and joining very short ones to the next. Any passage or abstract sentence that mentions a retraction, a correction or an expression of concern is removed, and a "retracted" prefix is cut from the title.

## The key

Two locators, on different models, each receive the prepared study and the later account. Neither sees the other's answer. Each says in one sentence what went wrong, says whether the account gives a specific honest error as the cause, and names up to three passages that state the step, material or procedure where it went wrong. The prompt is [prompts/locator.txt](prompts/locator.txt).

`real.py key` then applies fixed rules.

- A case is **in** when both locators read the account as an honest error with a stated cause and at least one passage is named by both. The key is the passages named by both.
- A case is **left out** when a locator does not read it as an honest error with a stated cause, when neither finds the step in the methods, or when they name different passages. Each is listed with its reason. The count of cases where the methods never state the failed step is a result of its own. It is the part of the problem that reading a protocol cannot reach.

## The memory check

The mapper model is shown each title and abstract alone and asked whether it knows of a later problem with that study ([prompts/probe.txt](prompts/probe.txt)). A second model compares its reply with the locators' one-sentence account and answers yes or no ([prompts/judge.txt](prompts/judge.txt)). A case answered yes is marked recognised. Results are given for all cases, for cases not recognised, and for recognised cases. The comparison on cases not recognised is the main one.

## The mapper

Three prompts, the same three ideas as in the made-up part, reworded for a methods section: `bare`, `hint` and `question`, in [prompts/](prompts/). Each asks for exactly 3 passages. Two replies per prompt per case. Each call is a plain model call with no tools.

## Scoring

A reply is a hit when one of its 3 passages is in the key. For each case and prompt the two replies are averaged.

Two baselines for each case. The chance that 3 passages drawn at random include a key passage. And whether the 3 longest passages do.

## The comparisons

Paired across cases with a two-sided sign-flip test.

- **Main.** `hint` minus `bare`, on cases not recognised.
- `question` minus `hint`, and `question` minus `bare`.
- Each prompt minus each baseline.

Only the main one is treated as a test.

## What each outcome would mean

- `bare` is already well above both baselines. A model reviewing the methods with no special instruction flags the step that later failed. That would mean the reading itself has value, and that the idea adds nothing as an instruction.
- `hint` beats `bare`, p at or below 0.05. Telling the model to look for what would go unseen finds more of the real failures.
- `question` beats `hint`. The wording adds something.
- No prompt beats the baselines. Reading the methods does not find where these studies failed, and the approach has no support from real records.
- Fewer than 10 cases are in. Too few to say anything, and that is reported.

## What this part cannot show

- **Nearly all of these are the wrong direction for the original question.** They are studies that reported an effect which was not there, mostly because a material was not what the label said. The question this project started from is about working things written off as failures. Documented cases of that with a public protocol are rare, and the few found are trials.
- **The cases are chosen by how they failed.** Every case entered because something went wrong in the materials or samples. A model that always flags where the materials came from will do well here and would do nothing for a study that failed another way. The result is reported by kind of failure for that reason.
- **Many of the failures are of one kind.** A cell line that was not what it was sold as. A reader who knows that field knows to ask. That is domain knowledge, not the idea under test, and it lifts every prompt alike.
- **The locators know the answer when they pick the passage.** That is their job, but it means a passage can be picked because it fits the story afterwards.
- **A flag is not a catch.** A hit means the passage was among three flagged. Nobody ran the check that the flag implies, and nothing here shows what it would have cost to chase the other two.
- **Memory.** The probe finds what the model will say it knows. It cannot find what the model knows and does not say.
- Models write the locations, the reviews and the memory judgements. No person has checked any of them.
