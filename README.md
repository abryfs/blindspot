# Blind spots

A tool that finds an experimental setup's blind spots before a run, not after it.

A blind spot is something that can go wrong without producing a signal. When one happens, the flat result that comes back looks like a failed idea.

Early. No results yet.

## Why

An agent proposes an experiment. The result comes back flat. Did the idea fail, or did the run?

You cannot tell from the result. A flat reading from a good run and a flat reading from a broken one are the same number.

So it has to be worked out before the run. List what could go wrong without showing up anywhere, fix what you can, and watch the rest. Then a flat result afterwards means something.

What started me on this was a surgical rig that lost its position mid-run. The next move it asked for fell outside the arm's physical range, so the machine refused and a person fixed it by hand. Good outcome, and the system worked.

But the catch was luck. A smaller slip stays inside the range, the needle goes to the wrong place, and no reading changes.

## The idea

You cannot build a detector for a wrong idea. A wrong idea is the thing you came to find out. So the only detector you can build is one for a broken run.

Broken runs come in three kinds.

![Three kinds of fault](docs/img/three-faults.svg)

Most of the effort in any lab goes into the first two, and it should. This is about the third.

If nothing is watching, a person has to look. That is a real answer. But a person is also a single source, so it is worth writing down which checks rest on one pair of eyes.

## Where this comes from

None of this is new. The parts are old and most are solved for systems easier to describe than a wet lab.

- Write a system as equations and sensors, and which faults are detectable follows from the structure. Choosing sensors is then a hitting set problem. [Frisk and Krysander](https://www.fs.isy.liu.se/Publications/Articles/DX_07_EF_MK.pdf).
- STPA already treats missing or inadequate feedback as a cause of unsafe control. [Thomas, MIT](https://psas.scripts.mit.edu/home/wp-content/uploads/2020/07/JThomas-STPA-Introduction.pdf).
- FMEA has carried a detection rating per failure mode for decades, and HAZOP walks guide words over a process to surface deviations nobody listed. Both are done by hand.
- Meta found hardware corruptions that "do not leave any record or trace in system logs" and answered with known inputs pushed through live systems, not smarter analysis of the output. [Silent errors in the wild](https://engineering.fb.com/2022/03/17/production-engineering/silent-errors/).
- Agentic labs are being benchmarked now. FEAL reports the best of twelve models fully passed 15 of 90 experiment families, and about half of classified failures were misread measurements or artefacts taken for signal. All of it runs on simulated instruments. [arXiv 2612.25628](https://arxiv.org/abs/2612.25628), and [LabRobFail](https://arxiv.org/abs/2607.23704).

What is missing is any of this pointed at a setup described in prose, in a loop where an agent draws the conclusions. The gap is narrow. Fuller notes, including which of these I read in full, are in [docs/prior-art.md](docs/prior-art.md).

## How I check the map is any good

The map is written and frozen before anything else runs. A separate agent invents the faults and never sees the map. Scoring is code against a sealed answer. Two baselines get the same budget, a random list of the same length and the limit checks a setup already has.

Misses get published next to the hits.

The protocol is in [docs/evaluation.md](docs/evaluation.md), written before the harness exists so it cannot be bent to fit the result.

## What I don't know

Whether the map beats a random list. That is what the test is for, and if it doesn't, that goes in the results.

I also ran the idea on this harness and found nine holes in it. The worst is that the sealed answer comes from one source with nothing able to contradict it. They are in [docs/self-check.md](docs/self-check.md).

## Read on

- [docs/examples.md](docs/examples.md), what a blind spot looks like
- [docs/problem.md](docs/problem.md), the problem stated properly
- [docs/prior-art.md](docs/prior-art.md), who has already solved parts of this
- [docs/evaluation.md](docs/evaluation.md), how it gets scored
- [docs/self-check.md](docs/self-check.md), the holes in this one
