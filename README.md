# Blind spots

A tool that reads a description of an experimental setup and lists the things that could go wrong where nothing would notice.

And a way to check whether that list is any good.

Early. No results yet.

## Why

An agent proposes an experiment. The result comes back flat. Did the idea fail, or did the run?

You cannot tell from the result. A flat reading from a good run and a flat reading from a broken one are the same number.

What started me on this was a surgical rig that lost its position mid-run. The next move it asked for happened to fall outside the arm's physical range, so the machine refused and a person fixed it by hand. Good outcome, and the system worked.

But the catch was luck. A smaller slip stays inside the range, the needle goes to the wrong place, and nothing says a word.

*(Your line goes here. Why this stuck with you, in your own words.)*

## The idea

You cannot build a detector for a wrong idea. A wrong idea is the thing you came to find out. So the only detector you can build is one for a broken run.

Broken runs come in three kinds.

![Three kinds of fault](docs/img/three-faults.svg)

Most of the effort in any lab goes into the first two, and it should. This is about the third.

If nothing is watching, a person has to look. That is a real answer. But a person is also a single source, so it is worth writing down which checks rest on one pair of eyes.

## How it gets tested

The map is written and frozen before anything else runs. A separate agent invents the faults and never sees the map. Scoring is code against a sealed answer. Two baselines get the same budget, a random list of the same length and the limit checks a setup already has.

Misses get published next to the hits.

The protocol is in [docs/evaluation.md](docs/evaluation.md), written before the harness exists so it cannot be bent to fit the result.

## What I don't know

Whether this beats a random list. That is what the test is for, and if it doesn't, that goes in the results.

I also ran the idea on this harness and found nine holes in it. The worst is that the sealed answer comes from one source with nothing able to contradict it. They are in [docs/self-check.md](docs/self-check.md).

## Read on

- [docs/examples.md](docs/examples.md), what a blind spot looks like
- [docs/problem.md](docs/problem.md), the problem stated properly
- [docs/prior-art.md](docs/prior-art.md), who has already solved parts of this
- [docs/evaluation.md](docs/evaluation.md), how it gets scored
- [docs/self-check.md](docs/self-check.md), the holes in this one
