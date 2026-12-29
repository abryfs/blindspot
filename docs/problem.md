# The problem, stated precisely

## The setting

An agent runs a loop. It proposes an intervention, a run is executed, a measurement comes back, the agent updates and picks what to do next.

## The hidden variable

Every run has a validity state nobody observes.

A run is valid when it could have detected the effect had the effect been there. A run is void when it could not, because of mistargeting, a failed prep, a desynced stage, a reagent past its life, a heater that reads right but does not heat.

## Why the two cannot be separated

When a run is valid the measurement is drawn around the true effect. When a run is void the measurement is drawn around zero, whatever the truth was. The agent sees the measurement and not the validity state. A flat reading from a good run and a flat reading from a void run come from the same distribution.

No amount of reasoning over that number separates them, because the information is not in the number.

## What it costs

1. A real candidate gets dropped because its run was void. In a screening loop that loss is permanent, since nothing revisits what was ruled out.
2. The agent updates on a void observation, so one bad run contaminates later choices rather than only its own.
3. The two errors are not equally recoverable. A false positive gets caught by whatever chases it next. A false negative never does, because nothing looks at it again.

## Why it is hard rather than annoying

- Void runs are not independent of the hypothesis. Hard targets are both likelier to go wrong and often likelier to be interesting, so the corruption correlates with what you are trying to learn.
- The void rate is unknown and drifts with operators, batches and equipment.
- The agent that runs the experiment is often the agent that judges it, so there is no independent witness.
- In vivo you cannot simply run it again. Each run costs an animal, a slot and weeks.

## Loud faults and quiet faults

A loud fault trips a limit that already exists. Out of range, over pressure, off temperature. These are mostly solved.

A quiet fault stays inside every limit. Catching one needs a second source that sees the same thing a different way.

A blind spot is worse than both. It is a place where something can go wrong and no sensor, log or reading would reflect it at all, so there is no second source to compare against.

## Caught against silent

In the surgical rig run that prompted this, a stage desynced during a hold. The failure announced itself, because the commanded position fell outside the stage's physical range and the move was refused. The agent held its ground and would not retry.

That is a caught failure, and the system behaved well.

The problem here is the same desync one notch smaller, small enough to stay inside the range. The injection lands at the wrong site, the readout is flat, and no reading changes. Downstream that reads as a therapy that did not work.

## How a blind spot is found

Not by looking for faults. A blind spot shows none, so there is nothing to look for. It is found by looking at evidence.

Every conclusion rests on a chain of claims. The needle reached the target. The dose went in. The vector was live. The readout could have seen an effect. For each claim ask one question. How do you know that happened? Then sort the answer.

- **Witnessed.** Something separate looked. A source that does not depend on the claim reports it, and could have reported otherwise.

  The test for separate is whether it could have disagreed. A second source that shares a zero, a power supply, a batch, an operator or a model with the first would be wrong in the same way at the same time, so it cannot.
- **Self-reported.** The thing itself said so, or something that shares its source did. A commanded position, a set volume, a label.
- **Assumed.** Nothing said so.

A blind spot is a claim in the second or third group.

This is a property of the setup, so it can be read off before any run. It needs no model of how a step fails, because every fault at an unwitnessed step is equally invisible, whatever caused it. The question does not guess the cause. It finds the place where any cause would go unseen.

It also does not need to know whether the agent is right. It asks where each belief came from, and that can be answered without knowing the truth.

Three cautions.

- Two sources that share a cause are one source. Two sensors on one power supply, or two agents built on the same model.
- A command is not a witness. "I sent the move" is the claim, not the evidence for it.
- The chain has to be built backwards from the conclusion and not forwards from the plan. Built forwards, it holds only what the planner already thought of. A claim left off the chain is not reached by the question at all.

## What would count as solving it

A procedure that returns a validity verdict for a run, with a stated error rate of its own, before the result is read, at a price the lab can actually pay per run.

## The objective

Minimise real candidates discarded per unit of budget, subject to the error rate of the validity check itself.

The check is a measurement too, so it needs its own test. See docs/evaluation.md.

---

## Facts to confirm before publishing

- The surgical rig run is real and published by the team that did it. Every detail above reached me secondhand. Read the original thread and confirm the numbers before any of this goes out.
- Say nothing about any lab's own failure rates. We do not have them and they are not ours to estimate.
- Do not frame any of this as advice to a company.
- Keep the example as a near miss with the system working, never as criticism.
