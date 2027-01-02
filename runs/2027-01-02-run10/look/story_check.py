import pathlib, sys
RUNS = pathlib.Path(__file__).resolve().parents[2]
RUN = RUNS / "2027-01-02-run9"
HERE = pathlib.Path(__file__).resolve().parent
import math
sys.path.insert(0, str(RUN / "tools"))
import lab9
from lab9 import cr, moments
src = (RUNS / "2026-12-30-run7" / "known" / "story.py").read_text()
look = '    look("needle re-touched to bregma, mm from the stored zero", w["hand_shift_mm"], -0.05, 0.05)\n'
variants = {
 "no added check": src,
 "re-touch at the end of the hold (s2)": src.replace('def act_s5(w, d):', 'def check_s2(w, d, look):\n' + look + 'def act_s5(w, d):'),
 "re-touch after the move (s4)": src.replace('def act_s5(w, d):', look + 'def act_s5(w, d):'),
 "re-touch after the injection (s5)": src.replace('def act_s6(w, d):', look + 'def act_s6(w, d):'),
}
for label, text in variants.items():
    rig = cr.load(text); ns = cr.fresh(rig)
    own, later = moments(ns, "hand_shift_mm")
    out = {}
    for name, when in (("during the hold", own), ("after the hold", later)):
        kinds = {"shown": 0, "spoiled": 0, "sound": 0}; small = None
        for sign in (1, -1):
            for m in lab9.GRID:
                silent = []
                for moment in when:
                    try: res, looks, _ = cr.run(rig, ("hand_shift_mm", moment, sign * m * 0.05), limits=(-math.inf, math.inf))
                    except cr.Impossible: continue
                    if all(x["ok"] for x in looks): silent.append(res)
                k = "shown" if not silent else "spoiled" if min(silent) < ns["FLAT"] else "sound"
                kinds[k] += 1
        out[name] = kinds
    print(f"{label:40}", out)
