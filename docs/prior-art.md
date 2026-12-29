# What already exists

The question "what can this setup not see" is old and well formed in several fields. None of this is new ground, and the write-up should say so plainly. What follows is split by whether the source was actually read.

---

## Read in full or in substance

### Structural diagnosability and sensor placement

**Frisk and Krysander, "Sensor placement for maximum fault isolability", Linköping University.** This is the closest thing to a formal theory of blind spots.

A model and its sensors are written as a bipartite graph of equations and unknowns. A Dulmage-Mendelsohn decomposition splits the equations into underdetermined, just determined and overdetermined parts. A fault is structurally detectable only if its equation lands in the overdetermined part, which is to say only if there is more measurement than unknown in the right place. Two faults are isolable from each other only if each stays detectable with the other's equation removed.

So "undetectable" is not a vague worry. It is a property you can compute from the structure of the setup and the sensor list.

They then turn sensor placement into a minimal hitting set problem. Which sensors do you add to make every fault detectable, and then isolable. On an industrial valve model they found eight minimal sets of 7 or 8 sensors, and some faults stayed indistinguishable because they enter the same equation, which no sensor on an unknown variable can separate.

**Why this matters here.** The theory already answers the question when the setup is written as equations. A bench setup described in prose is not. The gap worth working in is going from a plain description to that analysis, and reporting what is undetectable in words a person at the bench can act on. That is a modest gap and a real one.

### STPA, system-theoretic process analysis

**Thomas, "STPA Introduction", MIT PSAS.** Models a controller acting on a process through control actions and feedback, with a process model standing for the controller's beliefs.

Four kinds of unsafe control action. Not provided causes hazard. Providing causes hazard. Too early, too late, out of order. Stopped too soon, applied too long.

The part that matters here is the causal scenario step. It names "Inadequate or missing feedback", "Feedback Delays" and "Measurement inaccuracies" as direct causes, and prompts analysts with "Controller incorrectly believes X because ...". An agent running experiments is exactly a controller with a process model built from feedback, and a blind spot is exactly feedback that is missing.

STPA is the closest existing practice to what this tool would automate, and it is done by hand in workshops.

### Silent data corruption at scale

**Meta engineering, "Silent errors in the wild" (2022) and the Silent Data Corruptions at Scale paper.** Hardware faults that produce wrong answers with no log entry, no crash and no trace. They say such errors "do not leave any record or trace in system logs".

Their answer is two kinds of testing. Opportunistic testing during maintenance windows, longer tests, with a machine covered roughly once every 180 days. Ripple testing in production, hundreds of milliseconds alongside live workloads, with injected bit patterns and known expected results. Reported scale is over 68 million opportunistic tests across about 3 years, and about 2.5 billion unique test seeds for ripple. Ripple reaches around 70% of common detections in about 15 days against about 6 months for opportunistic, and each finds some faulty machines the other misses, 23% and 7% in their comparison.

**Why this matters here.** It is the same problem in a field that had to solve it at scale, and their answer was to inject known inputs continuously rather than to reason harder about outputs. Also a useful reminder that two detectors with different coverage both earn their place.

### The agentic lab benchmarks

**FEAL, the first exam for agentic laboratories, Scale AI Research, submitted 21 Dec 2026.** Read from the alphaxiv listing, not the paper itself, so confirm before citing. Twelve models, 90 experiment families, nine fields. The best model fully passed only 15 of 90 families. Of classified failures, 50.1% were misread measurements, artefacts taken as signal, or conclusions from too little evidence. Its qPCR case has agents reporting concentrations after the controls had already failed. Everything runs on simulated instruments.

**LabRobFail (arXiv 2607.23704).** Chemistry self-driving lab robot failures, simulated, over 20,000 trajectories, with failure detection and temporal localisation as tasks.

**CircuitATLAS (arXiv 2610.09643).** Reads as the other side of the same gap. It calls for standardised reporting of negative results, and says itself that it does not report failed experiments with outcomes.

---

## Found and not yet read, so do not cite these without reading them

- **ICH E10, choice of control group in clinical trials.** The home of assay sensitivity, which is the idea that a no-difference result only counts if the trial could have detected a difference that was there. The single most useful outside anchor for this argument, and it needs reading before it is quoted.
- **Sample ratio mismatch**, documented by Microsoft's experimentation platform and by Vermeer and colleagues. A free invariant whose violation condemns a run with no further argument. The shape is what to steal.
- **HAZOP.** Guide words applied systematically to every part of a process to find deviations nobody listed. The manual ancestor of this whole idea, out of process chemistry.
- **FMEA and FMECA**, which already carry a detection rating per failure mode, meaning the field has been scoring detectability for decades.
- **ERCC spike-in controls** for RNA sequencing, run through NIST. The cheapest strong pattern, a known quantity added to the same sample so the measurement grades itself in place.
- **Mayo's severity**, the philosophical statement of the whole thing. A claim passes severely only if the test would probably have given a worse result had the claim been false.
- **Bandits robust to adversarial corruption**, Lykouris, Mirrokni and Paes Leme and the work after it. What the learner should do when some share of its observations are corrupted.
- **Common cause failure analysis** in reliability engineering, which is the formal answer to why two sensors sharing a power supply are not two sources.

Added 29 Dec while checking whether the method holds up. All of these come from search summaries and abstracts, not the papers.

- **Checked coverage and pseudo-tested methods.** Software testing's version of the same question. Code can run under a test with no assertion depending on its result. [Schuler and Zeller](https://www.st.cs.uni-saarland.de/publications/files/schuler-stvr-2013.pdf) measure it, and [Vera-Pérez and colleagues](https://arxiv.org/pdf/1807.05030) report such methods even in well-tested projects. The closest tested relative of "executed is not the same as checked".
- **Whether planted faults stand in for real ones.** [Just and colleagues, FSE 2014](https://homes.cs.washington.edu/~mernst/pubs/mutation-effectiveness-fse2014-abstract.html), on 357 real faults, report that catching planted faults goes with catching real ones, and that some real faults resemble no planted one. Later work reports the link weakens once test suite size is held fixed, which is the reason for a random arm of the same size in evaluation.md.
- **Assurance cases and eliminative argumentation.** The formal version of asking how you know, with named ways a claim's evidence can be defeated. [SEI](https://sei.cmu.edu/blog/eliminative-argumentation-a-means-for-assuring-confidence-in-safety-critical-systems/) and [Assurance 2.0](https://arxiv.org/abs/2405.15800).
- **Language models doing hazard analysis.** [Qi and colleagues](https://arxiv.org/abs/2304.01246) ran STPA with ChatGPT and report that without a person reviewing it the output was unreliable and less thorough. A warning for any mapper built on a model.
- **A second model is not a second source.** [Goel and colleagues, ICML 2025](https://arxiv.org/abs/2502.04313) report that model judges favour models like themselves and that mistakes grow more alike as models get stronger.
- **No hazard method has a measured miss rate.** Comparisons of STPA and FMEA are small case studies with no verified full list of hazards to score against, for example [Sulaman and colleagues](https://link.springer.com/article/10.1007/s11219-017-9396-0). So nothing here can claim to find everything, and neither can this.

---

## The same question, asked three ways

The method here is one question asked of every step. How do you know that happened? That is not new either. Each of the sources read above asks it in its own terms.

- Structural analysis asks whether a fault sits where there is more measurement than unknown. That is asking whether something separate looked.
- STPA prompts the analyst with "Controller incorrectly believes X because ...". That is asking where a belief came from.
- Meta stopped expecting the output to report on itself and pushed known inputs through. That is supplying a separate source.

What changes here is who asks and of what. An agent asks it, of a setup written in prose.

---

## Where this sits

The honest summary. The theory of what a sensor set can and cannot detect is solved for systems written as equations. The manual practice for finding what nobody is watching exists as HAZOP, FMEA and STPA and is done in workshops. The continuous injection answer is proven at scale in computing hardware.

What does not exist, as far as this search went, is any of that pointed at an agent-run wet lab where the setup is described in prose and the agent is the thing drawing conclusions from the result.

That is a small claim and it should stay small. Not a new idea, an old idea carried somewhere it has not been carried yet, with a test that says whether the carrying worked.
