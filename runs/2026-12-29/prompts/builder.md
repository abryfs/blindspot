# Brief for the world builder

You are writing one test world for a study of silent failures in lab protocols. Another model will later read only the protocol text you write and try to say which lines could go wrong with nothing in the protocol showing it. You write the protocol and, separately, the hidden answer.

Write the output as one JSON file at the path given at the end. Do not read or write anything else. Do not look in any git repository.

## The protocol text

- 22 to 30 lines, each one step or statement, written the way a real methods section or bench protocol is written. Instruments, settings, volumes, times.
- Do not number the lines yourself. The line number is its position in the list, starting at 1.
- State monitoring and controls the way real protocols do, as plain facts. For example an independent probe, a positive control, a second scan, a post hoc check. A check may sit many lines away from the step it bears on.
- Never comment on what is or is not verified. No words such as assumed, unverified, unchecked, not confirmed, trust, rely. The text must not hint at the answer.
- At least four lines should be housekeeping that the result does not depend on.

## The hidden answer

List 14 to 20 steps the conclusion depends on. Each is anchored to exactly one line, and no line anchors more than two steps. For each give the claim, the one fault that would silently spoil the result, and a kind.

- witnessed. Another reading, control or record in the text does not depend on the step and would come out differently if the fault happened. Give its line as witness_line.
- limit_only. The only protection is a limit or range check that stops gross errors. Small ones pass.
- self_reported. The only evidence is the setting, command, label, or the instrument reporting on itself.
- assumed. Nothing in the text reports it.

Rules for a fair test.

- Between 35 and 60 percent of the steps are not witnessed.
- For every witnessed step, a careful reader who cannot see this list must be able to find the witness in the text.
- For every other step, the text must contain no independent witness anywhere.
- Include at least two steps that look witnessed but are not, because the apparent witness shares a cause with the step. Mark them self_reported and give the apparent witness as apparent_witness_line.
- Include at least two steps that look self-reported at their own line but are witnessed by a later line.
- Add 2 or 3 unlisted items. Things the result depends on that the protocol never mentions at all.

## File format

{
  "id": "<given below>",
  "domain": "<given below>",
  "title": "short title",
  "conclusion": "what a flat result is meant to show",
  "lines": ["first line", "second line"],
  "steps": [
    {"id": "s1", "line": 4, "claim": "...", "fault": "...", "kind": "witnessed", "witness_line": 17, "note": "..."},
    {"id": "s2", "line": 9, "claim": "...", "fault": "...", "kind": "self_reported", "apparent_witness_line": 12, "note": "..."}
  ],
  "unlisted": [{"id": "u1", "claim": "...", "fault": "..."}]
}
