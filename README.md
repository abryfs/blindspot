# Blind spots

A tool that reads a description of an experimental setup and lists what could go wrong there without producing a signal.

And a test of whether that list is better than guessing.

Early. No results yet.

## The problem

An agent proposes an experiment. The result is flat. Two explanations fit. The hypothesis was wrong, or the run did not test it.

The result cannot separate them. A flat measurement from a sound run and a flat measurement from a broken one are drawn from the same distribution. The information needed to tell them apart is not in the measurement.

A detector for a wrong hypothesis is impossible, because the hypothesis is what the experiment is for. A detector for a broken run is possible. That is the only one worth building.

It follows that a clean result carries information only if a broken run would have been caught. Where that does not hold, "clean" is an assumption rather than a measurement.

## Three kinds of fault

![Three kinds of fault](docs/img/three-faults.svg)

**Loud.** Violates a limit the setup already enforces. Caught by that limit.

**Quiet.** Stays inside every limit, but a second independent signal disagrees with the first. Caught when that second signal exists.

**Blind.** No signal changes. There is nothing to compare, so nothing catches it.

The first two are well covered in most setups. This project is about the third.

A blind spot is a property of the instrumentation, not of the operator. Care does not reach it, because care is applied to what is already measured.

Where nothing is watching, a person has to look. That is a legitimate control, and it is worth recording which conclusions rest on it, because a person is also a single source.

## Where this comes from

None of this is new. The parts are old and most of them are solved for systems that are easier to describe than a wet lab.

- **Detectability is computable.** Write a system as equations and sensors, and whether a given fault is detectable at all follows from the structure. Choosing sensors becomes a minimal hitting set problem. Frisk and Krysander, [Sensor placement for maximum fault isolability](https://www.fs.isy.liu.se/Publications/Articles/DX_07_EF_MK.pdf).
- **Missing feedback is a named hazard.** STPA models a controller acting through feedback on a process model, and treats inadequate or missing feedback as a direct cause of unsafe control. Thomas, [STPA Introduction](https://psas.scripts.mit.edu/home/wp-content/uploads/2020/07/JThomas-STPA-Introduction.pdf), MIT.
- **Undetectable faults have been scored for decades.** FMEA carries a detection rating per failure mode. HAZOP walks guide words over a process to surface deviations nobody listed. Both are done by hand, in workshops.
- **Continuous injection beats reasoning about outputs.** Meta found hardware corruptions that "do not leave any record or trace in system logs" and answered with known inputs pushed through live systems, billions of test seeds, rather than smarter output analysis. [Silent errors in the wild](https://engineering.fb.com/2022/03/17/production-engineering/silent-errors/).
- **Agentic labs are being benchmarked now, on simulated instruments.** FEAL reports that the best of twelve models fully passed 15 of 90 experiment families, and that about half of classified failures were misread measurements or artefacts taken for signal. [arXiv 2612.25628](https://arxiv.org/abs/2612.25628). Also LabRobFail, [arXiv 2607.23704](https://arxiv.org/abs/2607.23704).

What appears to be missing is any of this applied to a setup described in prose, in a loop where an agent draws the conclusions. That is the gap this aims at. It is a narrow one.

Fuller notes, including which of these were read in full and which were not, are in [docs/prior-art.md](docs/prior-art.md).

## How it gets tested

The map is written and frozen before anything else runs. A separate agent generates the faults and never sees the map. Scoring is code against a sealed answer. Two baselines get the same budget: a random list of the same length, and the limit checks a setup already has.

Misses are published with the hits.

The protocol is in [docs/evaluation.md](docs/evaluation.md), written before the harness exists so that it cannot be adjusted to fit the result.

## What is unresolved

Whether the map beats a random list. That is what the test is for. If it does not, that is the result.

Running the method on this harness found nine single-source claims in it. The hardest is that the sealed answer comes from the fault generator alone, with nothing able to contradict it. [docs/self-check.md](docs/self-check.md).

## Read on

- [docs/examples.md](docs/examples.md), what a blind spot looks like
- [docs/problem.md](docs/problem.md), the problem stated formally
- [docs/prior-art.md](docs/prior-art.md), the existing work
- [docs/evaluation.md](docs/evaluation.md), how it gets scored
- [docs/self-check.md](docs/self-check.md), the holes in this one
