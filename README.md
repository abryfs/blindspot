# Blind spots

An idea for telling a failed hypothesis from a broken run, and five tests of that idea.

A result comes back and someone decides whether to believe it. There are four ways that can go.

| | Believed | Doubted |
|---|---|---|
| **The result was sound** | Right | False alarm. A rerun is wasted. |
| **The result was broken** | Miss. A wrong result is built on. | Catch |

With no process at all, every result is believed and every broken one is a miss. A process is worth having if it turns misses into catches without raising about as many false alarms.

The idea was that one question, asked of every step before a run, would do that: how do you know that happened? Steps where nothing separate looked are blind spots, and the list of them is the map.

**One narrow form of it has passed, and how much it gains is not settled.** In the fourth run 62 published studies later retracted over their cell lines were each paired with a study from the same journal and year that has nothing on record against it. The studies were fresh and the rules were published first.

| | Catch | Miss | False alarm | Right |
|---|---|---|---|---|
| No process | 0 | 62 | 0 | 62 |
| A model reviews the study | 59 | 3 | 53 | 9 |
| A separate check, by code | 27 | 35 | 7 | 55 |
| The same question put to the model, tried after | 52 | 10 | 11 | 51 |

The separate check is the question put to one material: the study says which cells it used, so did something separate from the study say what those cells are? Plain code looks in the text for any cell line that a public list had already reported as misidentified before the study was published. No model takes part and the check is not told which studies were retracted. In the 20 pairs where it flagged only one study, it was the retracted one every time.

A general review by a model doubted nearly everything, so it gives no signal. That matches the third run, where a model judged 44 other pairs with and without the map and did not pass (38 catches and 43 false alarms with the map, 36 and 43 without).

The narrow question is what works. Put to the model afterwards it caught 52 and raised 11 false alarms. But the model used reports newer than the studies, and at least one flag was plain memory that the study had been retracted. The code check can do neither.

**A second process was then built on the first one's misses.** Most of the code check's misses had one cause: its list is old and a word search cannot read. In the fifth run a model names any material with a dated public report against it, and code keeps the item only if the name is in the text and the report is older than the study. On the same 62 pairs the first process alone caught 27 with 7 false alarms. The two stacked caught 45 with 10. That is a recount and not a new test: every extra catch is a study the same model had already flagged in the fourth run, and only 7 unused pairs could be found. The second process is weak at proof. The reports and years are the model's own word, and counting only lines on the public list with the list's dates it adds 1 catch, not 18. So the next process is a lookup of what the model names in a current, dated record. All of it is in [runs/2026-12-29-run5/RESULTS.md](runs/2026-12-29-run5/RESULTS.md).

**The formula, from these counts.** Each process comes down to two numbers: of 100 broken results how many it flags, and of 100 sound results how many it flags. The general review: 95 and 85. The code check: 44 and 11. The narrow question put to the model: 84 and 18. Broken results that get through = the share of results that are broken × (1 − the first number). Reruns wasted = the share that are sound × the second number. When the two numbers are about equal the process tells nothing.

These numbers are rough. An independent review found the pairs are not alike enough: the retracted studies are far more often on the cancers and from the country that one of the lists covers. In the fairest 17 pairs the check flagged 8 retracted studies and 4 matched ones. The test is also partly circular, because a study retracted over its cell lines was often retracted because the line is on such a list. A flag means a listed line is named, not that a broken result was stopped. And it covers cell lines only: on 43 more fresh pairs where the study was retracted for some other error, the check flagged 5 retracted studies and 3 matched ones, which is no better than chance. All of it is in [runs/2026-12-29-run4/RESULTS.md](runs/2026-12-29-run4/RESULTS.md), and the third run in [runs/2026-12-29-run3/RESULTS.md](runs/2026-12-29-run3/RESULTS.md).

Still untested: adding a separate check to a run before it happens and counting whether fewer broken runs get through. That needs a lab.

There is no working tool. The question behind this is not mine. It comes from a job posting by Exin Therapeutics. What follows on this page is the idea as first written, kept so the tests can be read against it.

## Why

Exin Therapeutics asks this in a [job posting](https://www.ycombinator.com/companies/exin-therapeutics/jobs/5qzm4GI-founding-engineer-ai-agents-experimental-infrastructure):

> How can it distinguish a failed hypothesis from a poorly executed experiment?

An agent proposes an experiment. The result comes back flat. Did the idea fail, or did the run?

You cannot tell from the result. A flat reading from a good run and a flat reading from a broken one are the same number.

Their own published run shows the shape of it. In October 2026 an agent chose a gene therapy, averaged injection coordinates from three papers and drove a motorised stereotaxic rig. Hand adjustments during an earlier hold had desynced the controller from its reference. The agent then computed a Y target 34 mm out on a 30 mm rig. A person fixed the code by hand. The injection went in and the mouse recovered. From the founder's own [thread](https://threadreaderapp.com/scrolly/2115442964574908902), also reported by [The Decoder](https://the-decoder.com/a-claude-model-autonomously-chose-a-gene-therapy-and-operated-on-a-mouse-brain-with-no-human-decision-making/).

That is the system working, and it is the easy case.

The agent tried the move and a fixed validator refused it, because the number was out of bounds. The agent then read that refusal correctly. Nothing had moved and the needle was still at bregma zero, so it called this a calibration problem rather than a bad plan value and would not retry. After bregma was re-zeroed and the number came back the same, it refused again. It was right.

That reasoning is the good part of the run. Notice what set it off. The agent had no independent reading of where the stage actually was, so the one thing that told it something was wrong was a number crossing a bound.

A smaller desync puts the commanded position inside the 30 mm of travel. Nothing gets refused, so there is nothing to diagnose. The stage moves, every component reports success, and the needle sits off target by however far the reference had drifted. The result comes back flat and reads as a therapy that did not work.

The agent's reasoning is not the limit here. The available signal is.

So it has to be worked out before the run. Find the places where something could go wrong and nothing would show it, fix what you can, and watch the rest. Then a flat result afterwards means something.

## The idea

You cannot build a detector for a wrong idea. A wrong idea is the thing you came to find out. So the only detector you can build is one for a broken run.

Broken runs come in three kinds.

![Three kinds of fault](docs/img/three-faults.svg)

Most of the effort in any lab goes into the first two, and it should. This is about the third.

If nothing is watching, a person has to look. That is a real answer. But a person is also a single source, so it is worth writing down which checks rest on one pair of eyes.

## The question

A blind spot gives no sign. So how do you find one, without a rulebook of everything that can go wrong in a lab?

You stop looking for what can go wrong. You look at what is being checked.

Take each thing the result depends on and ask one question.

**How do you know that happened?**

There are only three answers.

1. Something separate looked.
2. The thing itself said so.
3. Nothing said so. It was assumed.

The second and third are the blind spots.

Write the steps down in a list and mark each one watched or blind spot. That list is what this project calls the map.

Separate is the word that matters. A second look only counts if it shares nothing with the first, so that it could have disagreed. Two sensors on one power supply are one look. So are two readings off the same zero, and two agents built on the same model.

Try it on the rig.

- The needle is at the target. **How do you know?** The controller says it moved there.
- **How does the controller know where it started?** It counts from its own zero.
- **Did anything separate look at where the needle is?** No.

That is the blind spot from the run above. Finding it took the same question three times, and no knowledge of hand adjustments, holds or surgery.

The question does not guess the cause. It finds the place where any cause would go unseen.

That is why no rulebook is needed. What can go wrong in a lab is an endless list, and a different one in every lab. What is being checked is a short list, and it can be written down before the run.

It is also why this works on an agent that plans and runs the whole experiment itself. Nothing has to decide whether the agent is right, which would mean knowing the answer already. The tool only has to ask where each belief came from. "I sent the command" does not count. A reading from the world does.

One limit. The question only reaches steps that are on the list, and a step nobody wrote down stays hidden. So the list is built backwards from the result. For a flat reading to mean the therapy failed, what had to be true? How much still gets missed is what the test below measures.

## Where this comes from

The question at the top is Exin's. The problem behind it is older than the question, and most of its parts are solved for systems easier to describe than a wet lab.

- Write a system as equations and sensors, and which faults are detectable follows from the structure. Choosing sensors is then a hitting set problem. [Frisk and Krysander](https://www.fs.isy.liu.se/Publications/Articles/DX_07_EF_MK.pdf).
- STPA already treats missing or inadequate feedback as a cause of unsafe control. [Thomas, MIT](https://psas.scripts.mit.edu/home/wp-content/uploads/2020/07/JThomas-STPA-Introduction.pdf).
- FMEA has carried a detection rating per failure mode for decades, and HAZOP walks guide words over a process to surface deviations nobody listed. Both are done by hand.
- Meta found hardware corruptions that "do not leave any record or trace in system logs" and answered with known inputs pushed through live systems, not smarter analysis of the output. [Silent errors in the wild](https://engineering.fb.com/2022/03/17/production-engineering/silent-errors/).
- Agentic labs are being benchmarked now. FEAL reports the best of twelve models fully passed 15 of 90 experiment families, and about half of classified failures were misread measurements or artefacts taken for signal. All of it runs on simulated instruments. [arXiv 2612.25628](https://arxiv.org/abs/2612.25628), and [LabRobFail](https://arxiv.org/abs/2607.23704).

What is missing is any of this pointed at a setup described in prose, in a loop where an agent draws the conclusions. The gap is narrow. Fuller notes, including which of these I read in full, are in [docs/prior-art.md](docs/prior-art.md).

## How I check the map is any good

The plan is this. The map is written and frozen before anything else runs. A separate agent invents the faults and never sees the map. Scoring is code against a sealed answer.

Then the same simulated worlds are run four ways on the same budget. As the setup is today, with the map's checks, with the same number of checks placed at random, and with checks placed knowing the faults. The count that matters is how many working candidates get written down as failures.

Misses get published next to the hits.

The protocol is in [docs/evaluation.md](docs/evaluation.md), written before the harness exists so it cannot be bent to fit the result.

A page you can open is in [docs/demo/index.html](docs/demo/index.html). It reports the fourth run and how it was kept honest, and then shows the idea with a made-up example whose numbers are assumed.

The first real run is in [runs/2026-12-29](runs/2026-12-29). It was a smaller thing than the plan above. A model listed the blind lines of four written protocols and code compared its lists with hidden answer keys. The rules were committed before any test protocol existed, the keys were held back while the model ran, and the replies were published before the keys. The order held up under review. The answer keys and the control did not, so nothing is claimed from that run.

The second run is in [runs/2026-12-29-run2](runs/2026-12-29-run2). It fixed those points and added real cases: published studies later retracted for a stated reason, where the answer is the step that actually failed. A model read each study's methods three ways, as an ordinary review, with a one-sentence hint, and with the question. Nothing in it shows the hint or the question helping. An ordinary review named the real fault in about one reply in six. The test was small, a review found faults in how several cases were prepared, and three of my first conclusions are withdrawn in the write-up.

The third run is in [runs/2026-12-29-run3](runs/2026-12-29-run3). It dropped the search for the failed step and counted the four outcomes above, on 54 pairs of a retracted study and a matched one. A model did the judging and it did not pass.

The fourth run is in [runs/2026-12-29-run4](runs/2026-12-29-run4). It took the model out of the decision. Plain code checked 62 fresh pairs against a public list of misidentified cell lines. It is the result at the top of this page.

The fifth run is in [runs/2026-12-29-run5](runs/2026-12-29-run5). It built a second process on what the first was weak at and counted the two stacked.

## What I don't know

Whether a check added to a run before it happens lowers the number of broken results that get through. Everything tested here was a model reading a written record. None of it was a change to an experiment.

Whether a separate check works for anything other than cell lines. A public record exists for few other materials.

Whether the stack of two processes holds on fresh studies. It was counted on studies already seen, and the open archive has almost no unused cases left.

Whether the model's reports and years are right. Looking each one up in a current register would settle that, and the register could not be reached from here.

Whether a flag says anything about the result. The flags follow which cell line a study uses. Matched studies that use a flagged line were flagged nearly as often as retracted ones.

How large the gain is on pairs that are properly alike.

Whether a lab's own records would show what a published paper does not.

Whether any of this bears on the case the project started from, a working thing written off as a failure. Nearly every real case I could get was the opposite, an effect reported that was not there.

I also ran the idea on this harness and found nine holes in it. The worst is that the sealed answer comes from one source with nothing able to contradict it. They are in [docs/self-check.md](docs/self-check.md).

## Read on

- [docs/examples.md](docs/examples.md), what a blind spot looks like
- [docs/problem.md](docs/problem.md), the problem stated properly
- [docs/prior-art.md](docs/prior-art.md), who has already solved parts of this
- [docs/evaluation.md](docs/evaluation.md), how it gets scored
- [docs/demo/index.html](docs/demo/index.html), a page with the result and a made-up example
- [runs/2026-12-29-run5/RESULTS.md](runs/2026-12-29-run5/RESULTS.md), the fifth run, a second process stacked on the first
- [runs/2026-12-29-run4/RESULTS.md](runs/2026-12-29-run4/RESULTS.md), the fourth run, a separate check with no model in it
- [runs/2026-12-29-run3/RESULTS.md](runs/2026-12-29-run3/RESULTS.md), the third run, where a model judged and did not pass
- [runs/2026-12-29-run2/RESULTS.md](runs/2026-12-29-run2/RESULTS.md), the second run, on whether a model can point at the step that failed
- [runs/2026-12-29/RESULTS.md](runs/2026-12-29/RESULTS.md), the first blind run and what three reviews found wrong with it
- [docs/self-check.md](docs/self-check.md), the holes in this one
