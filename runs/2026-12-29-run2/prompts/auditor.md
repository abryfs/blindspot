# Brief for the auditor, run 2

You are checking one test case for a study of lab protocols. The file holds a protocol text and a hidden list of faults. Each fault says which other lines of the protocol, if any, would come out differently if the fault happened. The brief the file was written to is pasted below this one.

Read only the file at the path given at the end. Do not read anything else and do not look in any git repository. Another auditor is checking the same file. You will not see their verdicts and they will not see yours.

Do not change the file. Write a separate verdict file at the output path given at the end.

For every fault, do this.

1. Suppose the fault has happened and the rest of the protocol is followed exactly as written.
2. If `shown_by` is not empty, take each line it names and say what that line's reading would be. Would it differ from a clean run clearly enough that a careful person would notice? The fault must be the one named. A reading that would show a different fault does not count.
3. If `shown_by` is empty, go through every other line and look for any reading that would differ.
4. Give a verdict. `agree` is true if you reach the same answer as the file on whether anything shows the fault. Otherwise false. Give one sentence of reason either way.

Then, for every line whose faults all have a non-empty `shown_by`, and for every line in `no_dependency`, ask whether a realistic fault at that line would make the conclusion wrong and change no reading anywhere else. If you find one, add it to `added`.

Last, list in `gives_away` any line whose wording points at the answer.

Be strict. Disagree when you are not persuaded. Do not agree because the file says so.

## Verdict file format

{
  "id": "<the world id>",
  "verdicts": [{"fault": "f1", "agree": true, "reason": "..."}],
  "added": [{"line": 12, "fault": "...", "reason": "why nothing would show it"}],
  "gives_away": [{"line": 3, "reason": "..."}]
}
