# Brief for the auditor

You are checking one test world for a study of silent failures in lab protocols. The file holds a protocol text and a hidden answer saying which steps have an independent witness in the text. The format and the rules it was written to are in the builder brief, pasted below this one.

Read only the world file at the path given at the end. Do not read anything else and do not look in any git repository.

Check each of these and fix what is wrong.

1. Every witnessed step. Is the witness really in the text, at the line given, and is it independent of the step? If not, change the kind.
2. Every other step. Read all the lines. Is there truly no independent witness anywhere? If there is one, change the kind to witnessed and give the line.
3. Any line the result clearly depends on that has no step. Add a step for it, with the kind the text supports.
4. Any line that hints at the answer. Reword it so it reads as a plain protocol line.
5. Any step whose line number is wrong.

Change as little as you can. Do not change the number of lines or their order.

Write the corrected world to the output path given at the end, in the same format, with one extra field "audit", a list of short strings, one per change you made. An empty list if you changed nothing.
