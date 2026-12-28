# Blind spots

A small tool that reads a description of an experimental setup and lists the things that could go wrong where nothing would notice.

Plus an honest way to test whether the list is any good.

Draft. Nothing here is published, nothing is claimed, and the numbers are not in yet.

---

## The question that started it

How does an agent tell a failed hypothesis from a poorly executed experiment?

A flat result has two causes. The idea was wrong, or the run was broken. The number on the screen looks the same either way.

## My first answer, and why it was not enough

Plant something you know works and run it alongside the real thing. If the known thing does not show up, the run is broken, so throw the result out. Then work out how small an effect the run could have caught, so a flat result means nothing bigger than this is there.

That is standard practice and it works. Anyone at a bench has been doing it for years.

It still bothered me, because it only catches the faults someone already thought to watch for.

## The run that changed my mind

A team let an agent drive a surgical rig. The connection dropped partway through. When it came back the arm had lost its place, because it was moved by hand while the run was paused and it only counts from its own zero.

The agent worked out where to go and asked for a position the arm could not physically reach. The rig refused. The agent refused to retry. A person found the fault, fixed it, and the run finished fine.

That is a good outcome and the system behaved well. Here is the part that stuck with me.

The catch was luck. The slip happened to be big enough to fall outside the arm's range. A smaller slip stays inside the range, the arm goes to the wrong place, and nothing anywhere says a word.

Nobody was sloppy. Nobody made a mistake. The run just failed sideways.

## So is this only about marking runs good or bad

No, and this is the turn that mattered.

You cannot build a detector for a wrong idea. A wrong idea is the thing you came to find out.

So there is exactly one detector you can build, and it is a detector for a broken run.

And a clean run only means something if broken runs actually get caught. Otherwise clean is just a word.

## Two kinds of fault

Loud faults trip a limit. Out of range, over pressure, off temperature. Most setups already catch these.

Quiet faults stay inside every limit. To catch one you need a second source that sees the same thing a different way, and you compare the two.

I thought that was the answer. It is not, quite.

## The deeper thing

A cross-check needs a second source. So the question is not how to check. The question is what this setup cannot see at all.

That is a blind spot. A place where something can go wrong and no sensor, log or reading would ever reflect it.

Once I had that word the problem reorganised itself.

## What you do with a blind spot

If nothing covers it, a person has to. That is fine and it is where a human belongs.

Worth being honest though. A person is also a single source. If nothing can confirm what they saw, a human check is weaker than a sensor, not stronger. Write it down anyway, because a known weak check beats an invisible one.

Once the list exists you have three honest options. Add a sensor. Change the procedure so the fault cannot happen quietly. Or accept the risk on purpose, which is a real answer as long as it is written down.

## What this is

A tool that takes a plain description of a setup and returns the blind spots.

Not a checker for the things already pinned down. Those exist and they work.

## What I am not claiming

I am not claiming this finds things that experienced people miss. Good labs do this in their heads and on their whiteboards every week.

I am claiming something smaller. The list can be written down, and once it is written down it can be tested, and testing it is the part that is usually missing. If a tool can be scored against faults it never saw, the score means something.

If it turns out a random list does just as well, that goes in the results too.

## How it gets tested, honestly

This is the part I care about most, and it is borrowed from a harness I built before.

The mapper reads the setup description and nothing else. Its list is frozen before anything else runs.

A separate agent invents the faults. It never sees the mapper or its list. It works from random seeds, so neither side can be quietly tuned to match the other.

Scoring is plain code against a sealed answer, not a judgement made afterwards.

Two baselines get the same budget. A random list of the same length, and range checks on their own.

No edits after seeing what was missed. The misses get published next to the hits.

One rule I am holding myself to. This is not built around any single lab, machine or incident. If it only works on the example that gave me the idea, it is not a finding, it is an anecdote.

## Running it on ourselves

Last chapter, and planned rather than done.

If this method is worth anything it has to find holes in this harness. A first pass by hand found nine, and the worst one is that the sealed answer the mapper gets scored against comes from a single source with nothing able to contradict it.

Seven of the nine close the same way, by writing an artefact down at the time instead of trusting the process afterwards, which is the same answer this gives a lab. That is either a good sign or a sign the method only knows one trick, and both are worth saying.

Finding the holes in your own thing is the page I would read first in somebody else's repo.

## Where it stands

Early. The documents are here, the harness is not written yet.

Read next. [What a blind spot looks like](docs/examples.md), which is the gentlest way in. Then [the problem, stated precisely](docs/problem.md), [what already exists](docs/prior-art.md), [how this gets scored](docs/evaluation.md) and [running it on ourselves](docs/self-check.md).

---

### Before any of this is published
See the checks at the bottom of docs/problem.md. The surgical rig story is real and the details came to me secondhand, so the original has to be read and the numbers confirmed first. Keep it as a near miss and a system working, never as criticism of anyone.
