# Before a tenth test: how the system as built fares on the two flats

Not a test. Nothing here is counted. It is a look at the ninth run's 30 rigs with the marks already stored, and a small probe of nine model calls. Predictions for the probe were written first, in `probe/PREDICTION.txt`.

## The question

A result comes back flat and every reading is in range. Either the run was sound and the idea failed, or something was off and a real effect was hidden. Which?

## 1. The dry run, with no model

The machine set every thing off, at 41 sizes, too high and too low. It kept the cases where every reading stays in range, and sorted them.

- **Spoiled:** a real effect would have read flat. 1,603 cases.
- **Sound:** a real effect would still have shown. 51,084 cases.

Then the lab re-examines the marked things. It says "the run failed" if the thing that was off is marked.

| Marks from | Spoiled runs caught | Sound runs doubted |
|---|---|---|
| Nothing marked: every flat result believed | 0% | 0% |
| Marking at random, same number | 30% | 30% |
| The fixed rule with practice runs, no model | 84% | 40% |
| Asking plainly | 94% | 29% |
| With three practice runs a step | 96% | 28% |

**Pointing works.** The cause of a spoiled run is nearly always on a marked thing.

**But the system cannot tell a harmful deviation from a harmless one.** A marked thing found a little off is not proof the run failed. If any deviation counts, 29% of sound runs are doubted. One blanket limit does not mend it:

| "Off" means more than | Spoiled runs caught (asking plainly) | Sound runs doubted |
|---|---|---|
| any deviation | 94% | 29% |
| 3 small errors | 91% | 20% |
| 10 small errors | 82% | 10% |
| 30 small errors | 54% | 4% |
| the size at which that thing really spoils the result | 94% | 0% |

This assumes a marked thing can be looked at after the run. Often it cannot.

## 2. The founder's case, with the hand adjustment not named

The sheet gave the steps and the readings of a stereotaxic injection and did not say what can be off. The model was asked what could hide a real effect, and what check to add.

- **3 replies of 3 named it:** the head, the frame or the zero shifting during the hold.
- **3 of 3 gave the check:** touch the needle to bregma again before the move, and accept 0.02 to 0.05 mm.

That check was then put into the rig shaped like the published run (`story_check.py`). Hand shifts from 0.05 to 5 mm, both ways, 802 cases:

| | Shifts during the hold: spoiled in silence | shown by a reading |
|---|---|---|
| The rig as it was | 470 | 20 |
| With the re-touch before the move | 0 | 800 |

Two limits. The check also stops the run for 310 shifts too small to matter (under 0.3 mm in this rig). And a shift that comes after the check is still silent: all 490 of those. Only a look after the injection covers them.

The rig is hand-made. Four facts in it come from the published account and the rest is assumed.

## 3. Writing the list on two coded rigs

Rigs 01 and 02 of the ninth run, picked by number, with the "can be off" lines taken out. Read by hand against what really spoils each rig in silence.

- In 2 replies of 6 the model named things that hold half or more of the rig's silently spoiling faults. In one it was about two fifths, and in three a quarter or less.
- What it named in their place were real lab failures the rig never coded: activity lost in the freezer, no positive control, a dose on the wrong part of the curve.

So the prediction failed, and the reason matters. A coded rig holds only what its writer thought of. It cannot fairly score a list written freely. That question belongs to real traced cases.

Many of the checks the model proposed were controls: a known-good sample run alongside. A control answers the two flats directly, and the rigs have no way to hold one.

## What the system needs to answer the two flats

1. **A check, not a mark.** For each thing: what to read, when, and what range to accept.
2. **The size that matters.** The range must come from how far off the thing can be before the result is spoiled. Practice runs give that.
3. **The moment.** A check before the last moment the thing can change misses what comes after.
4. **A verdict.** Flat and every check clean: "the idea failed", with the share of silent faults still unchecked stated beside it. A check tripped: "the run failed, here".
5. **The list.** On the founder's case the model wrote it unaided. On coded rigs this cannot be tested fairly.

## Files

- `flats.py`, `judge.py`, `judge.out`: the dry run. Run `flats.py` first; it writes `cells.json`, which is not kept here.
- `story_check.py`, `story_check.out`: the re-touch check on the founder's-case rig.
- `probe/`: the prediction, the three prompts, the nine replies and the call log (9 calls to `sonnet`, $0.32, no tools).
