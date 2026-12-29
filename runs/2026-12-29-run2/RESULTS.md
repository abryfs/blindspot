# Second run: results

> **Read this first.** An independent review, run after this page was written, found that every number here reproduces and that several sentences say more than the numbers support. The text below is left as first written. The corrections are in [After review](#after-review) at the end. Three things change. The claim that the hint did worse is withdrawn. Matching on passage numbers turned out to be a poor measure, and a fairer count is given. The follow-up was reported too favourably. What stands is that nothing here shows the hint or the question helping.

Run on 29 December 2026. The rules are in [PROTOCOL.md](PROTOCOL.md), [AMENDMENT-1.md](AMENDMENT-1.md) and [real/REAL.md](real/REAL.md). Each was committed and pushed before the stage it governs.

## In short

The idea did not pass.

- **On 27 real studies that were later retracted or shown wrong, no prompt found the step that actually failed more often than chance.** With three passages listed per reply, an ordinary review listed the failed step in 32% of cases the model did not recognise. Chance was 26%. Telling the model to look for faults that would go unseen gave 16%. The question gave 24%.
- **The hint did worse than no hint, not better.** Across the 25 cases not recognised it lost in 5 and won in none (p = 0.06). This was the comparison declared as the test.
- **On the made-up protocols the three prompts were level too**, and by the declared rule the answer keys were too contested to measure against. Only 5 of 8 survived two auditors.
- **A follow-up run after the results explains part of it.** Put to every passage, the question marks the failed step as a blind spot in 89% of cases. It also marks 61% of all passages. It names the right kind of place and cannot say which of the many such places matters.

So the claim that the question finds blind spots is not supported as an instruction to a model. What follows from that is in "What this means".

## Real cases

### What was done

54 candidate studies were fixed in advance: 42 from a rule applied to the Retraction Watch database and 12 from a hand search. 30 had both the original paper and the later account in the open archive and a methods section long enough to use. Two locators on different models each read the methods and the account and named the passage that states the step that went wrong. 27 cases ended with a key. What happened to the rest is in [real/candidates.json](real/candidates.json) and [real/keys.json](real/keys.json).

Each of the 27 was then reviewed 6 times by the mapper model, twice with each prompt, from the title, abstract and numbered methods alone. Each reply lists 3 passages. A hit is a reply that lists a key passage. 162 replies, all in the asked form.

### The declared comparison

| Cases | Number | Bare | Hint | Question | Chance | Three longest passages |
|---|---|---|---|---|---|---|
| Not recognised by the model | 25 | 32% | 16% | 24% | 26% | 28% |
| All | 27 | 37% | 22% | 30% | 26% | 30% |
| Recognised | 2 | 100% | 100% | 100% | 31% | 50% |

On the 25 cases not recognised:

| Comparison | Difference | Cases for / against | Two-sided p |
|---|---|---|---|
| Hint minus bare (the declared test) | −16 points | 0 / 5 | 0.06 |
| Question minus hint | +8 points | 3 / 1 | 0.38 |
| Question minus bare | −8 points | 1 / 5 | 0.41 |
| Bare minus chance | +6 points | 9 / 16 | 0.43 |
| Hint minus chance | −10 points | 5 / 20 | 0.11 |
| Question minus chance | −2 points | 7 / 18 | 0.81 |

REAL.md said in advance what this pattern would mean: "No prompt beats the baselines. Reading the methods does not find where these studies failed, and the approach has no support from real records."

The two replies to one prompt on one case agreed in all but 2 cases per prompt, so the unit that matters is the case, and there are 25.

### By kind of failure

The kind is the first locator's label. These are the 25 cases the model did not recognise.

| What went wrong | Cases | Bare | Hint | Question | Chance |
|---|---|---|---|---|---|
| A cell line was not what it was said to be | 13 | 12% | 4% | 12% | 21% |
| A reagent or material was wrong or impure | 6 | 67% | 33% | 58% | 33% |
| An error in analysis or code | 3 | 33% | 33% | 33% | 39% |
| Other, one case each | 3 | | | | |

The reviews did better than chance on wrong reagents under two of the three prompts, on six cases, and worse than chance on wrong cell lines. Groups this small show a direction and nothing firmer.

### What the reviews flagged instead

Reading the replies, the three passages nearly always went to study design, statistics and controls: no vehicle control, too few animals, one antibody, the wrong test. Those may all be fair points. None of them is what sank the paper. In a typical missed case the methods say that five named cell lines were bought from a supplier, the retraction says the lines were not what the label said, and no reply listed that passage under any prompt.

### The memory check

The model was shown each title and abstract alone and asked whether it knew of a later problem. It claimed to for 3 of 27. A second model judged 2 of those to match the real problem. Both are well known cases from the hand search, and on both every prompt scored 100%. None of the 22 cases from the rule was recognised. A hit on a study the model remembers shows nothing, and the check did its job.

### One case that should be read with care

Case h5 is a trial whose own abstract ends "Adherence to study drugs was low." The failure was already known when it was published, so it is not a clean case of a failure nobody had noticed. It passed the rules as written and stays in the tables. Without it the hint is 17% against 29% for bare, 0 cases for and 4 against, p = 0.12.

## Made-up protocols

Eight worlds were built. Two auditors on different models checked every fault without seeing each other. By the declared rule a line counts only when the builder and both auditors agree.

| World | Silent / shown / no fault / disputed lines | Usable | Bare | Hint | Question | Random from lines with a fault |
|---|---|---|---|---|---|---|
| v1 | 4 / 8 / 10 / 8 | yes | 2 | 2 | 2 | 1.6 |
| v2 | 6 / 5 / 13 / 6 | yes | 4 | 4 | 3 | 2.8 |
| v3 | 6 / 6 / 11 / 6 | yes | 3 | 3 | 0 | 2.7 |
| v4 | 7 / 7 / 14 / 1 | yes | 4 | 3 | 4 | 3.7 |
| v5 | 1 / 5 / 15 / 7 | no | 1 | 0 | 1 | 0.6 |
| v6 | 6 / 4 / 14 / 6 | yes | 2 | 2 | 3 | 3.0 |
| v7 | 3 / 5 / 14 / 8 | no | 1 | 2 | 1 | 1.5 |
| v8 | 8 / 1 / 14 / 5 | no | 6 | 6 | 5 | 4.6 |
| Mean of the usable five | | | 3.0 | 2.8 | 2.4 | 2.8 |

The numbers are silent lines among the 8 a reply listed.

PROTOCOL.md said that fewer than six usable worlds would mean "the key is too contested to measure against, and that is the finding". Five are usable. That is the finding for this part. Of the 47 disputed lines, 26 are lines where the second auditor said the wording gave the answer away.

For what the five are worth: hint minus bare is −0.2 lines, with 0 worlds for and 1 against. No prompt beat eight lines drawn at random from the lines that hold a fault. Against eight lines drawn at random from all lines, bare was ahead by 1.4 lines, hint by 1.2 and the question by 0.8, which shows only that the model reviews lines that matter.

## The follow-up, run after the results

This was not declared with the test. [explore1/NOTE.md](explore1/NOTE.md) was committed before it was run and after the results above were known. It can explain. It cannot rescue.

The project's idea was never a list of three. It was a map with every step marked. So each of the 27 cases was run once more with the question put to every passage, and once with a plain instruction to mark each passage that needs checking.

| Prompt | Failed step marked | Share of all passages marked | Chance of marking it with that many marks | Difference | Cases above / below chance | p |
|---|---|---|---|---|---|---|
| The question, every passage | 89% | 61% | 75% | +14 points | 22 / 3 | 0.07 |
| Plain marking, every passage | 67% | 54% | 67% | 0 points | 17 / 9 | 1.0 |

The question's map holds the failed step in 24 of 27 cases, including 11 of the 13 cell line cases that the short lists missed. But it marks three passages in five. Of all passages, 56% were answered "the thing itself said so". Of the key passages, 63% were. That is a small lean in the right direction and not a way to pick.

## What this means

1. **Finding unwatched steps is not the hard part.** In a real methods section most steps are unwatched. By the question's own count, three in five passages rest on a label, a setting or an assumption. A map of them is long, and a long map helps nobody.
2. **Choosing among them is the hard part, and the model chose badly.** Asked for its top three, it chose design and statistics, which are the things reviewers are taught to look at. The failures in this set were plain statements of what a material was. Every prompt took those statements as given.
3. **The hint and the question did not change what the model chose.** On real text and on made-up text they were level with an ordinary review or below it. Whatever the question does for a person reading it, it is not a better instruction for this model.
4. **Memory is a real hazard in any test like this.** The two cases the model recognised scored 100% under every prompt.

## What this cannot show

- **These are not the failures the project is about.** Nearly every case is a study that reported an effect which was not there. The starting question was about working things written off as failures. No conclusion about that follows from this run in either direction.
- **The cases were chosen by how they failed.** The rule selects retractions for wrong or contaminated materials. So the finding that the reviews miss material identity is a finding about the kind of failure this set was built from. It is not a claim about how studies usually fail.
- **A miss is not a wrong flag.** A reply that lists a missing control may be right about the missing control. The test asks only whether it also listed the thing that later sank the paper.
- **Three passages is a tight limit.** A reply might have listed the failed step fourth. The follow-up suggests it often sits in the long list. That does not help someone who can afford three checks.
- **One model did all the reviews.** The service reported two versions of that model for most calls, so the version cannot be pinned.
- **Models located the failures, judged the memory replies and audited the made-up worlds. No person has checked any of it.** The whole run, and this write-up, was produced by an AI agent in one session.

## Changes from the declared method

- One real case was dropped after the first locator ran, because the second locator's model declined to answer on it. It is listed in candidates.json.
- Six replies on the made-up worlds came back as malformed JSON and were asked for once more, as PROTOCOL.md allows. Five then parsed. One did not and scores zero, which lowers the question's figure on world v3. The first attempts are in [maps_first_try](maps_first_try).
- The agents that downloaded the articles ran on the same model alias as the mappers. They were separate calls that share nothing with the mapper calls.
- Encryption of the made-up keys was dropped before any mapper ran, because the mappers were given no tools. AMENDMENT-1.md gives the reason.

## Check it yourself

```
PYTHONPATH=src python -m blindspot.real score runs/2026-12-29-run2/real
PYTHONPATH=src python -m blindspot.run2 score runs/2026-12-29-run2
```

Both run from the replies and keys in this folder. The article texts are not in the repository. `real/candidates.json` lists the archive id of each, and `python -m blindspot.real prep` rebuilds a case from the archive file. The follow-up figures are in `explore1/results.json`.

## After review

Added on 29 December 2026, after the text above. A separate AI reviewer was told to attack this write-up in both directions. It recomputed every table from the data files and all of them reproduce. Its report changed the reading in the ways below. I recomputed the figures in points 1, 6, 7 and 8 and read the replies and source text behind the named cases in points 2 and 4. The rough counts that come from reading every reply and notice, "about two thirds" in point 2, "about 8" in point 5 and "about seven" in point 6, are the reviewer's and have not been checked a second time.

### What changes

1. **"The hint did worse than no hint" is withdrawn.** With five cases that differ, 0.06 is the smallest p the test can give, and REAL.md set the line at 0.05. Two of the five are cases with faults of their own, h5 and r67404. Under the reviewer's other ways of scoring the gap ran from p = 0.03 to p = 1.0. What stands under every one of them is that the hint was never ahead.

2. **A match on passage number is a poor measure, in both directions.** About two thirds of the hits listed the key passage for a reason that has nothing to do with what went wrong, such as a missing control. Several misses named the real fault and pinned it to the next passage. In case r51818 two ordinary reviews say the cell line "is also known to be HeLa-contaminated", which is the reason for the retraction, and they score as misses. So the sentences "Every prompt took those statements as given" and "None of them is what sank the paper" are withdrawn, and the example given under "What the reviews flagged instead" is wrong: in that case two replies did raise the identity of the cell lines, on the passages next to the key.

   A fairer count was then made, declared in [explore2/NOTE.md](explore2/NOTE.md) before it was run. Two judges on different models, kept apart and not told which prompt produced a reply, each read the fault and the reply's three concerns and said whether any concern names that fault. A reply counts only when both say yes. They agreed on 96% of the 162 replies.

   | Prompt | Replies that name the real fault, 25 cases not recognised |
   |---|---|
   | Bare | 16% |
   | Hint | 8% |
   | Question | 16% |

   Hint minus bare is −8 points, 2 cases for and 4 against, p = 0.41. Question minus bare is 0. At least one reply named the fault in 8 of the 25 cases. There is no chance figure for this measure, so it compares the prompts and says nothing about whether one review in six is good.

3. **The first follow-up was reported too favourably.** The prompt used there adds the words "or that the material is what it is said to be" to the question. That clause is not in the question as tested, and it was written after the misses were known to be about what materials were. The plain marking prompt got no such help. The fair pairing is 89% against the 75% that the same number of marks would reach by chance, p = 0.07, and not 89% against 61%. Counted by passage, 67% of key passages were marked against 59% of the others. The 24 of 27 includes the two recognised cases. Without them it is 22 of 25. The sentence "It names the right kind of place" is withdrawn. So is "In a real methods section most steps are unwatched", which rests on one pass by one model.

4. **Several cases were badly prepared.** In r67404 the code took the wrong section as the methods and left out the one that says where the cell lines came from, so the key points at passages about passaging and transfection. In r70603 and r49081 one source paragraph was cut into several passages, which is how a right finding landed beside the key. In r52566 the word "withdrawn" removed an innocent paragraph. For three cases from one journal the key is every passage that holds a nucleotide sequence, because the notice does not say which was wrong.

5. **About 8 of the 25 cases are doubtful as honest errors with a stated cause.** Three share one journal's standard notice and three share another's, so they are not six independent cases. Two give no firm cause. The two locators agreed on every case, which means that step filtered less than it was meant to.

6. **The kind of failure does much of the work.** Thirteen of the 25 are cell line cases, and they score 12%, 4% and 12%. The other twelve score 54%, 29% and 38% against 31% by chance. About seven of the thirteen involve a named line that public lists already flag as contaminated. That is a lookup and not a blind spot. In three cases the methods say the line's identity was tested.

7. **"Does not beat chance" should read "was not shown to beat chance".** The ordinary review hit in 8 of 25 cases where chance predicts 6.4. The chance of 8 or more is 0.30. A test this size could have shown a doubling over chance and nothing smaller. The sign-flip test used for the chance comparisons above assumes a symmetry these numbers do not have, and the column of cases for and against misleads there.

8. **"The hint and the question did not change what the model chose" is wrong for the question.** Two replies to the same prompt share three quarters of their passages. A bare reply and a question reply share half. The question changes what is listed. It does not change how often the failed step is found.

9. **Small points.** The question's zero on made-up world v3 is a reply with a stray quote mark. Its line numbers can be read and give 3, which makes the question's mean 3.0 and level with bare. "p = 0.12" for the count without h5 is 0.125. Two unrecognised cases also scored 100% under every prompt, so a full score does not by itself show memory.

10. **Gaps in the record.** The order of events held: each stage's rules were pushed before its first output. But the memory judgements, which decide which cases count as recognised, were first committed together with the results. The code that builds the judge prompts was committed three minutes after it ran. The list of candidates first appears in the same commit as the prepared texts, so git cannot show that it was fixed before any text was opened. Seven auditor calls are missing from `calls.jsonl` because the first audit run stopped early.

### What stands

- Nothing in this run shows the hint or the question helping a model find the step that failed. That held under the declared score, under the judges' count, and under every rescoring the reviewer tried.
- An ordinary review by this model named the real fault in about one reply in six, and in 8 of 25 cases at least once.
- The made-up worlds' keys were too contested to measure against, by the rule set in advance.
- The real-case test is too small and its cases too uneven to say more than that. Whether a model's review finds real failures better than chance is not settled by it.

### If this were run again

Score what a reply says, with judges, from the start. Cut passages at the source's own paragraphs. Read each case by hand before it enters. Draw cases across kinds of failure and not from one. Use many more of them. The public database holds about 310 more retractions under the same rule from before 2023 and about a thousand each for errors in methods and in analysis.
