# Blind spots

An idea for finding an experimental setup's blind spots before a run, not after it, and two tests of that idea.

A blind spot is something that can go wrong without producing a signal. When one happens, the flat result that comes back looks like a failed idea.

The question behind this is not mine. It comes from a job posting by Exin Therapeutics. What follows is an attempt to explain the problem properly and build the tool that follows from it.

There is no working tool. The idea has been tested twice and has not passed. On 27 real studies that were later retracted, a model given the question found the step that actually failed no more often than a model asked for an ordinary review, and neither was shown to beat chance. The result is in [runs/2026-12-29-run2/RESULTS.md](runs/2026-12-29-run2/RESULTS.md). What follows on this page is the idea as first written, kept so the test can be read against it.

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

A page you can run is in [docs/demo/index.html](docs/demo/index.html). Its first half is a made-up example. Its second half reports the test on real studies and how that test was kept honest.

The first real run is in [runs/2026-12-29](runs/2026-12-29). It was a smaller thing than the plan above. A model listed the blind lines of four written protocols and code compared its lists with hidden answer keys. The rules were committed before any test protocol existed, the keys were held back while the model ran, and the replies were published before the keys. The order held up under review. The answer keys and the control did not, so nothing is claimed from that run.

The second run is in [runs/2026-12-29-run2](runs/2026-12-29-run2). It fixed those points and added real cases: published studies later retracted for a stated reason, where the answer is the step that actually failed. A model read each study's methods three ways, as an ordinary review, with a one-sentence hint, and with the question. Nothing in it shows the hint or the question helping. An ordinary review named the real fault in about one reply in six. The test was small, a review found faults in how several cases were prepared, and three of my first conclusions are withdrawn in the write-up.

## What I don't know

Whether anything can pick the few unwatched steps worth checking. In the second run the question, put to every passage of a real study, marked three passages in five. A map that long does not tell anyone where to look, and nothing tested here narrows it.

Whether any of this bears on the case the project started from, a working thing written off as a failure. Nearly every real case I could get was the opposite, an effect reported that was not there.

I also ran the idea on this harness and found nine holes in it. The worst is that the sealed answer comes from one source with nothing able to contradict it. They are in [docs/self-check.md](docs/self-check.md).

## Read on

- [docs/examples.md](docs/examples.md), what a blind spot looks like
- [docs/problem.md](docs/problem.md), the problem stated properly
- [docs/prior-art.md](docs/prior-art.md), who has already solved parts of this
- [docs/evaluation.md](docs/evaluation.md), how it gets scored
- [docs/demo/index.html](docs/demo/index.html), a page with a made-up example and the state of the testing
- [runs/2026-12-29-run2/RESULTS.md](runs/2026-12-29-run2/RESULTS.md), the second run, on real retracted studies, which the idea did not pass
- [runs/2026-12-29/RESULTS.md](runs/2026-12-29/RESULTS.md), the first blind run and what three reviews found wrong with it
- [docs/self-check.md](docs/self-check.md), the holes in this one
