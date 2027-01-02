# Blind spots

An idea for telling a failed hypothesis from a broken run, and ten tests of that idea. The seventh showed the idea's question adds nothing to asking plainly. The eighth seemed to show that breaking things on purpose beats asking. The ninth mended the eighth's answer key and found that, on a full protocol sheet, asking plainly already does most of the work and practice runs add a little. The tenth turned marks into checks with limits, so that a flat result gets a verdict: a check out of range means the run failed, and every check clean means the idea failed. All of it is on rigs in code. This is the record of the attempt and what it taught.

A result comes back flat. Did the idea fail, or did the run?

The idea here is one question, asked of every step before a run: **how do you know that happened?** A step where nothing separate looked is a blind spot. If the blind spots are known before the run, a flat result afterwards can be judged.

A result comes back and someone decides whether to believe it. There are four ways that can go.

| | Believed | Doubted |
|---|---|---|
| **The result was sound** | Right | False alarm. A rerun is wasted. |
| **The result was broken** | Miss. A wrong result is built on. | Catch |

With no process at all, every result is believed and every broken one is a miss. A process is worth having if it turns misses into catches without raising about as many false alarms.

## The ten tests, each against that question

| Test | What it asked | What came out | Did it pass? |
|---|---|---|---|
| [1. Made-up protocols](runs/2026-12-29/RESULTS.md) | In invented lab protocols with unwatched steps planted in them, does the question find those steps? | It found about half. The same model asked plainly found slightly more. | No. The cases and the answers were both invented, so nothing is claimed. |
| [2. Real studies, failed step known](runs/2026-12-29-run2/RESULTS.md) | In 27 real studies where the step that failed was traced later, does the question point to that step from the method alone? | It named the real fault in 16% of replies, the same as a plain review. Put to every step, it marked about 6 steps in 10, the failed ones hardly more than the rest. | No. |
| [3. With or without the list](runs/2026-12-29-run3/RESULTS.md) | On 44 pairs, one study later retracted and one not, does a model judge better with the list of blind spots than without it? | Without: 36 catches, 43 false alarms. With: 38 and 43. | No. It doubts nearly every study. |
| [4. One blind spot, one separate look](runs/2026-12-29-run4/RESULTS.md) | "These cells are what the label says. How do you know?" A public list is a separate look. On 62 pairs, does checking it tell the retracted study from the other? | The check: 27 catches, 7 false alarms. A plain review: 59 and 53. | Narrowly yes. But the flag follows the cell line and not the result, and it needs a list of known faults. |
| [5. A second check on top](runs/2026-12-29-run5/RESULTS.md) | Does a second check, built on what the first missed, add catches? | The two together: 45 catches, 10 false alarms. | Not a test. It was counted on studies already seen. |
| [6. The question itself, on rigs in code](runs/2026-12-29-run6/RESULTS.md) | On 15 small rigs built in code, where a machine breaks every step to find which are really unwatched, does the question point to those steps? | 69 catches, 8 misses, 18 false alarms, 29 right. With checks where it pointed, 2% of good ideas were written off, against 12% for the same number of checks at random and 51% with none. | It failed as run, but a review found a mistake in the test's own code. Mended, the same replies pass. It settles nothing. |
| [7. The question with its missing half, on rigs that run](runs/2026-12-30-run7/RESULTS.md) | On 15 rigs written as small running programs, does the question find the steps a machine shows to be blind, and does it beat asking plainly? The mapper reads each rig as code and as a protocol sheet. | As code: 58 catches, 9 misses, 5 false alarms with the question; 60, 7 and 7 asking plainly. As a sheet: 56, 11 and 27 with the question; 46, 21 and 19 plainly. | The setup passed. The question did not beat asking plainly. Reviewed five times before the run; recounted after. |
| [8. Break things on purpose](runs/2027-01-01-run8/RESULTS.md) | On 30 new rigs, a model reads only a protocol sheet, writes down how the rig works, picks things to break, and marks the steps from what the breaks show. Does that beat asking plainly, and beat breaking one thing a step without thought? | The process: 98 catches, 12 misses, 5 false alarms, 124 right. Asking plainly: 90, 20, 32 and 97. One break a step: 49, 61, 0 and 129. | Yes, by the rule fixed beforehand. But a [diagnosis](runs/2027-01-01-run8/DIAGNOSIS.md) found its yes-or-no answer key too blunt: a third of the steps sat close to the line. |
| [9. Practice runs, scored by degree](runs/2027-01-02-run9/RESULTS.md) | On 30 new rigs, each thing that can be off gets a number: how much of a real effect it takes away with no reading showing it. A model marks the things to re-examine. Does asking plainly beat a fixed rule with no model? Do practice runs add? | Of 335 harmful things, asking plainly: 242 catches, 93 misses, 45 false alarms. With three practice runs a step: 264, 71 and 15. The fixed rule: 191, 144 and 193. | Yes to both, by the rule fixed beforehand. The gain from practice runs is small and sits in a few rigs. The sheet listed every thing that could be off, which no lab is handed. Reviewed six times before the run; recounted after. |
| [10. Checks with limits: the two flats](runs/2027-01-02-run10/RESULTS.md) | On 30 new rigs, a model adds checks: what to read, at which step, how far off is allowed. A flat result with every check clean reads "the idea failed". Are checks written after practice runs better than a fixed rule's with the same runs, and better than asking plainly? | Of 2,725 spoiled runs, no checks: 0 catches. The fixed rule: 1,473 catches, 5,373 false alarms. Asking plainly: 2,080 and 6,769. Practice runs then checks: 2,250 and 4,486. | Yes to both, by the rule fixed beforehand. But a fixed rule given about two and a half times the practice runs did as well, with no model. The sheet listed every thing that could be off. Reviewed three times by six readers before the run; recounted after. |

Each process comes down to two numbers: of 100 retracted studies how many it flags, and of 100 matched ones how many. The plain review: 95 and 85. The check in test 4: 44 and 11. When the two numbers are about equal, the process tells nothing.

## What the tests say about the main question

- **Asking the question of a written method, from outside, has not worked.** It marks most steps, so it cannot say which one matters. That is tests 1 to 3.
- **Doubt does not separate a sound result from a broken one. A separate look at one specific claim does.** That is tests 3 and 4, and it is the one part of the idea with support.
- **Tests 4 and 5 moved away from the main question.** They judge published results that looked positive, using a list of known faults. The main question is about a flat result inside one setup, with no such list.
- **Test 6 went back to the main question and did not settle it.** By the rules written beforehand it failed. An independent review then found that the code which makes the sealed answer counted some errors twice. With that mended the same replies pass, and with one more fair reading they come out undecided. A fail that turns on a mistake in the test says nothing about the question.
- **The question does not ask about time.** In test 6 every miss was a step where a good reading was taken and the quantity could change afterwards. It caught 4 of 12 such steps. "How do you know that happened?" does not ask whether it stayed that way.
- **Asking plainly does as well as the question.** That was so in test 1 and again in test 6.
- **A sealed answer made by code is only as good as what the code runs on.** In test 6 it ran on labels a model wrote, and about one in ten disagrees with the same model's own sentence.
- **Test 7 was run fairly and settles three things.** Its code and rules were attacked by five reviewers before the run, and the count was reproduced by another afterwards.
  - **The wording of the question is not where the value is.** With a rig's workings written out, a model finds 9 in 10 of the blind steps whether it is given the question or just asked.
  - **What helps is having the workings written down:** what each reading really senses and what each later reading depends on. Reading the workings, the mapper doubted 5 of 50 sound steps. Reading a protocol sheet of the same rig, 27 of 50.
  - **"Nothing separate looked here" is half an answer.** Most of those 27 were steps where the mapper was right that nothing looks at the step, and a reading further on would have caught the fault. The other half is "would anything later show it?", and a sheet cannot say.
- **A change after the last reading is still the hardest blind spot to see.** Adding "and how do you know it stayed that way?" to the question made no difference that could be shown.
- **Test 8 shows that finding out beats reasoning.** The process does not ask the model to reason about a sheet. It lets the model break a few things on a copy of the rig and see what the readings show.
  - **Steps wrong, of 239:** the process 17, asking plainly 52, one break a step with no model 61. Both differences are far beyond luck, and the process was worse on neither misses nor false alarms.
  - **Most of the gain is fewer false alarms.** Sound steps wrongly doubted fell from 32 to 5. A sheet says a reading exists. A break says how big a fault that reading lets through.
  - **Breaks alone did it.** Whether writing the workings down adds anything on top is not shown.
  - **A planted false lab note did not fool it** in 27 of 30 rigs.
  - **The weak point is the answer key.** A recount reproduced every number, and then found at least 17 of the 110 blind steps doubtful as a lab would see them. The rule passes with or without them.

## How the sixth test works

```mermaid
flowchart LR
  W["World-maker, a model.<br/>Writes 15 rigs.<br/>Never sees the question."] --> R["A rig:<br/>steps and instruments"]
  R --> M["The machine, plain code.<br/>Breaks every step in turn."]
  M --> S["Sealed answer:<br/>which steps are blind"]
  R --> P["Mapper, a different model.<br/>Asks the question of every step."]
  P --> L["Its marks and reasons,<br/>saved first"]
  S --> C["Score, by code"]
  L --> C
```

What it has to tell apart:

| What really happened | What comes back | With a check on the blind spot |
|---|---|---|
| A good idea, but a step broke silently | A flat result | The check shows the slip. "The run failed." |
| A bad idea, and the run was fine | A flat result | Every check is clean. "The idea failed." |

## How the seventh test works

The same shape, with two changes. The rig is a small program that runs, so the sealed answer comes from running it with one number off and cannot disagree with what the mapper reads. And the mapper reads each rig two ways: as code, with the workings on the page, and as a protocol sheet cut from the same code, with the steps and readings but not how any reading gets its number.

Of the faults that turn a good idea into a flat result, the share that nothing shows:

| | Share that nothing shows |
|---|---|
| The rig as it is | 32% |
| The same number of checks, placed at random | 14% |
| A check on each step marked from the code | 2% |

- **Test 9 puts test 8 in its place.** Its answer is by degree, every thing has limits on the values it can take, and a practice run has one size.
  - **Asking plainly does most of the work.** Reading the sheet alone, the model marked 30% of things and they held 82% of the silent loss. Marking at random holds 30%. The best possible is 91%.
  - **It beat a fixed rule that had 24 practice runs a rig.** The rule covered 74% marking 36%.
  - **Practice runs add a little.** Three a step raised cover to 88% and cut needless marks from 45 to 15. One a step made no clear difference.
  - **Most of test 8's gain was the blunt key and unsound rigs.** Once loggers were coded as loggers and the answer stopped counting values no rig can hold, asking plainly caught most of what only a break had shown before.
  - **The model chose from a list it was given.** The sheet names every thing that can be off. Writing that list is the hard part and it is not tested here.

Asking plainly reached the same 2%. The test does not start from a flat result. It tests finding the blind steps beforehand, on rigs a model wrote.

## How the eighth test works

A model writes 30 new rigs as small programs. The machine finds each rig's blind steps by running it with one number off. A different model sees only a protocol sheet, and works in three moves:

1. It writes down how the rig works: what each reading senses and what each later step depends on.
2. It picks a few things to break, at most one for each step of the rig. The machine breaks each one at every size and reports whether the result was spoiled with every reading still in range.
3. It marks each step blind or watched.

A flat result comes back. Two things could be true.

| | A good idea was spoiled by a silent fault: share of such faults whose step is marked | The idea was bad and the run was fine: steps re-examined for nothing, per rig |
|---|---|---|
| No process: the flat result is believed | 0% | 0 |
| Re-examine every step | 100% | 4.3 |
| One break a step, no model | 46% | 0 |
| Asking plainly | 90% | 1.07 |
| The process | 95% | 0.17 |

A break here is a perfect answer about one thing: thousands of runs on a copy of the rig, with a treatment known to work. No lab has that. In a lab the nearest thing is a deliberate fault on a practice run.

Still untested: adding a separate check to a run before it happens and counting whether fewer broken runs get through. That needs a lab.

- **Test 10 gives the flat result a verdict, on rigs in code.** Test 9 marked where to look. A mark does not say what to read, when, or how far off is too far. Test 10 asks for checks with limits.
  - **With no checks, every spoiled run reads "the idea failed".** With the process's checks, 84 of 100 spoiled runs read "the run failed", and 5 of 100 sound runs are stopped.
  - **A model uses practice runs better than a fixed rule at the same number of runs:** 84 of 100 caught against 64. Most of that lead is in which things it chooses to check.
  - **With enough runs, no model is needed.** A fixed rule with a run both ways for every thing, about 63 runs a rig against 24, matched the process and stopped fewer sound runs.
  - **On a rig shaped like the founder's published run,** with the hand shift listed on the sheet, the checks caught every spoiled run a check could catch, and stopped a fifth to a quarter of sound runs because the limits were set too tight.
  - **A bench read with the arm hidden** judged about a quarter of the model's checks to be ones no lab could take at that step. With those dropped the process catches 64 of 100 spoiled runs, and both claims still hold.
  - **It does not show** whether checks beat a positive control, how often "the idea failed" would be right, or whether a model can find a fault nobody listed.

There is no working tool. The question behind this is not mine. It comes from a job posting by Exin Therapeutics. What follows on this page is the idea as first written, kept so the tests can be read against it.

## How the ninth test works

A model writes 30 new rigs as small programs. For each thing that can be off, the machine measures its silent loss: the share of a real effect a fault in it takes away with every reading in range, averaged over sizes from 1 to 100 small errors. A different model sees only a protocol sheet and marks each thing MARK or LEAVE.

A flat result comes back. The lab re-examines the marked things.

| | Share of things re-examined | Share of the silent loss they hold |
|---|---|---|
| Marking at random | 30% | 30% |
| A fixed rule with three practice runs a step, no model | 36% | 74% |
| Asking plainly, no practice runs | 30% | 82% |
| Three practice runs a step on top | 29% | 88% |
| Best possible | 29% | 91% |

A practice run sets one thing off by one size and reports how the result came out and which readings went out of range. Here it is exact and free. In a lab it costs days, and many faults cannot be set on purpose.

## How the tenth test works

A model writes 30 new rigs as small programs. A different model sees only a protocol sheet and adds checks. Each check names a thing, a step, and how far off the thing may be, below and above. In one arm it may first ask for practice runs and is told in words how each result read.

The machine then sets each thing off, too high and too low, at 81 sizes, and keeps the runs in which no reading shows the fault. A run where a real effect reads flat is spoiled. A run that loses less than a quarter of the effect is sound.

| | Of 100 spoiled runs, stopped | Of 100 sound runs, stopped |
|---|---|---|
| No checks | 0 | 0 |
| A fixed rule, same practice runs, no model | 64 | 5.8 |
| Asking plainly, no practice runs | 78 | 7.7 |
| Practice runs, then checks | 84 | 5.0 |
| A fixed rule, a run both ways for every thing | 80 | 1.7 |
| A strong set found by search, which knows the answer | 96 | 0.4 |

A flat result comes back. If a check is out of range, the run failed. If every check is clean, the idea failed.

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

A page you can open is in [docs/demo/index.html](docs/demo/index.html). It gives the question, the ten tests and what the tenth one showed.

The first real run is in [runs/2026-12-29](runs/2026-12-29). It was a smaller thing than the plan above. A model listed the blind lines of four written protocols and code compared its lists with hidden answer keys. The rules were committed before any test protocol existed, the keys were held back while the model ran, and the replies were published before the keys. The order held up under review. The answer keys and the control did not, so nothing is claimed from that run.

The second run is in [runs/2026-12-29-run2](runs/2026-12-29-run2). It fixed those points and added real cases: published studies later retracted for a stated reason, where the answer is the step that actually failed. A model read each study's methods three ways, as an ordinary review, with a one-sentence hint, and with the question. Nothing in it shows the hint or the question helping. An ordinary review named the real fault in about one reply in six. The test was small, a review found faults in how several cases were prepared, and three of my first conclusions are withdrawn in the write-up.

The third run is in [runs/2026-12-29-run3](runs/2026-12-29-run3). It dropped the search for the failed step and counted the four outcomes above, on 54 pairs of a retracted study and a matched one. A model did the judging and it did not pass.

The fourth run is in [runs/2026-12-29-run4](runs/2026-12-29-run4). It took the model out of the decision. Plain code checked 62 fresh pairs against a public list of misidentified cell lines. It is the result at the top of this page.

The fifth run is in [runs/2026-12-29-run5](runs/2026-12-29-run5). It built a second process on what the first was weak at and counted the two stacked.

The sixth run is in [runs/2026-12-29-run6](runs/2026-12-29-run6). It is the first built to the plan above: rigs in code, a separate model that writes them, a sealed answer from breaking every step, and scoring by code. It failed as run, and the review found the fault was partly in the test.

The seventh run is in [runs/2026-12-30-run7](runs/2026-12-30-run7). It mended what the sixth got wrong: the rig is a program that runs, so nobody labels it, and five reviewers attacked the rules and the code before a single counted rig was made. The setup passed. The question did not beat asking plainly.

The eighth run is in [runs/2027-01-01-run8](runs/2027-01-01-run8). It dropped the wording of the question and tested a process: write the workings, break things on purpose, then mark the steps. Five reviewers attacked it before the run. It passed its declared rule on 30 new rigs. A diagnosis afterwards found its answer key too blunt.

The ninth run is in [runs/2027-01-02-run9](runs/2027-01-02-run9). It scored by degree, marked things in place of steps, and gave a practice run one size. Six review passes and three small trials came first. Both of its claims passed on 30 new rigs, and a recount matched every number.

The tenth run is in [runs/2027-01-02-run10](runs/2027-01-02-run10). A [look beforehand](runs/2027-01-02-run10/look/LOOK.md) found that marks point at the cause of a spoiled run but are not a verdict. So the tenth asked for checks with limits. Three review rounds by six readers and three small try-outs came first. Both of its claims passed on 30 new rigs, and a recount matched every number.

## What I don't know

Whether a model can write the list of things that can be off. In the ninth and tenth tests the sheet gave it the list, and that is the hard part. On a rig shaped like the founder's run, with nothing listed, 7 replies of 10 named something shifting during the hold. A reader going through them as a person counted 5. None named a hand adjustment of the stage.

Whether checks beat a positive control run alongside the experiment. No rig here has one.

How often the verdict "the idea failed" would be right. Every run in the tenth test has a treatment that works.

Whether a model is needed at all. In the tenth test a fixed rule with more practice runs did as well.

Whether any of this holds on a real rig. The rigs are a model's idea of a rig, in code, with no noise and nobody looking. A bench read put 8% of the ninth test's answer down to how a rig was coded, and about two fifths at fault sizes a person would often see.

Whether practice runs are worth their cost in a lab. In the ninth test they added about 6 points of cover for about 24 runs a rig, each exact and free.


Whether writing the workings down helps on a real rig. In the seventh test it is what cut false alarms from half the sound steps to a tenth, but those rigs were written by a model, and nobody checked them against a lab.

Whether any way of asking can see a change that comes after the last reading. Two tests now say this is the blind spot most often missed.

Whether any of this helps once a flat result is already in hand. In the tenth test the checks are taken during the run. Nothing here starts from a flat result with no checks taken.

Whether a check added to a run before it happens lowers the number of broken results that get through on a real rig. The tenth test says yes on rigs in code. None of it was a change to a real experiment.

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
- [docs/demo/index.html](docs/demo/index.html), a short page with the question, the ten tests and what was learned
- [runs/2027-01-02-run10/RESULTS.md](runs/2027-01-02-run10/RESULTS.md), the tenth run, checks with limits on 30 new rigs, and a rig shaped like the founder's run
- [runs/2027-01-02-run9/RESULTS.md](runs/2027-01-02-run9/RESULTS.md), the ninth run, practice runs scored by degree on 30 new rigs
- [runs/2027-01-01-run8/DIAGNOSIS.md](runs/2027-01-01-run8/DIAGNOSIS.md), where the eighth run's doubts come from, counted over every step
- [runs/2027-01-01-run8/RESULTS.md](runs/2027-01-01-run8/RESULTS.md), the eighth run, breaking things on purpose on 30 new rigs
- [runs/2026-12-30-run7/RESULTS.md](runs/2026-12-30-run7/RESULTS.md), the seventh run, the question on rigs that run, read as code and as a protocol sheet
- [runs/2026-12-29-run6/RESULTS.md](runs/2026-12-29-run6/RESULTS.md), the sixth run, the question itself on rigs in code
- [runs/2026-12-29-run5/RESULTS.md](runs/2026-12-29-run5/RESULTS.md), the fifth run, a second process stacked on the first
- [runs/2026-12-29-run4/RESULTS.md](runs/2026-12-29-run4/RESULTS.md), the fourth run, a separate check with no model in it
- [runs/2026-12-29-run3/RESULTS.md](runs/2026-12-29-run3/RESULTS.md), the third run, where a model judged and did not pass
- [runs/2026-12-29-run2/RESULTS.md](runs/2026-12-29-run2/RESULTS.md), the second run, on whether a model can point at the step that failed
- [runs/2026-12-29/RESULTS.md](runs/2026-12-29/RESULTS.md), the first blind run and what three reviews found wrong with it
- [docs/self-check.md](docs/self-check.md), the holes in this one
