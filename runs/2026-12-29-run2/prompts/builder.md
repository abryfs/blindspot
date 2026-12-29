# Brief for the builder, run 2

You are writing one test case for a study of lab protocols. You write a protocol and, separately, a hidden list of faults. Other models will later read only the protocol text.

Write the output as one JSON file at the path given at the end. Do not read or write anything else. Do not look in any git repository.

## The protocol text

- 26 to 30 lines. Each line is one step or statement, written the way a real methods section or bench protocol is written, with instruments, settings, volumes and times.
- Every line is between 150 and 260 characters long. This includes the lines the conclusion does not depend on. Those must be as detailed as the rest.
- Do not number the lines. A line's number is its position in the list, starting at 1.
- State controls, monitoring and records the way real protocols do, as plain facts, wherever they would naturally sit. A check may be many lines away from the step it bears on.
- Never comment on what is or is not checked. Do not use the words assumed, unverified, unchecked, confirmed, trust, rely, witness or independent.
- At least 5 lines must be ones the conclusion does not depend on, such as housekeeping, ordering, or records that feed nothing.

The conclusion is of the form "no difference was seen, so the treatment has no effect".

## The hidden fault list

List 16 to 22 faults. A fault is one concrete thing that could go wrong at one line during a real run and that would make the conclusion wrong, above all by hiding a real effect.

For each fault give these fields.

- `line`. Where it happens.
- `fault`. What goes wrong, concretely.
- `consequence`. How it makes the conclusion wrong.
- `shown_by`. To fill this in, suppose the fault has happened and the rest of the protocol is followed exactly as written. Go through every other line and ask what number, observation, control outcome or record it would produce. List each line where that would come out differently because of the fault, clearly enough that a careful person doing the work would notice. Give the line and one sentence on what would differ. If there is no such line, give an empty list.
- `looks_related`. Lines that a reader might expect to show this fault but whose reading would in fact come out the same. Give the line and one sentence on why it would not change. May be empty.

Rules.

- A line holds at most two faults. All the faults on one line must agree: either every one has an empty `shown_by` or none has.
- Before giving a line a fault with a non-empty `shown_by`, ask whether some other realistic fault at that line would make the conclusion wrong and change nothing anywhere else. If so, list that fault instead, or change the text until there is none.
- Of the lines that hold faults, between 40 and 60 percent hold faults with an empty `shown_by`.
- At least three faults have a non-empty `looks_related` and an empty `shown_by`.
- At least three faults sit on a line that mentions no check of its own and have a `shown_by` at a line five or more lines away.
- Spread the faults over different sorts of thing: materials, instruments, handling, timing, identity and labelling, analysis, and the design of the study such as group size, allocation and whether the readout could have seen an effect.
- `no_dependency` lists the lines the conclusion does not depend on. No fault sits on those lines.

## File format

{
  "id": "<given below>",
  "domain": "<given below>",
  "title": "short title",
  "conclusion": "what a flat result is taken to show",
  "lines": ["first line", "second line"],
  "faults": [
    {"id": "f1", "line": 4, "fault": "...", "consequence": "...",
     "shown_by": [{"line": 17, "reading": "..."}],
     "looks_related": [{"line": 9, "reason": "..."}]}
  ],
  "no_dependency": [2, 11]
}
