# A rig shaped like the published run, made by hand. Four things come from the published account: the stage was
# adjusted by hand during a hold, that moved it away from the zero its controller counts from, the rig has 30 mm of
# travel, and a move past the end of travel was refused. Every number, step and instrument is assumed and describes
# no lab's own rig. The mapper never sees this comment: the sheet is cut from the code below.
#
# Assumed by hand, and said in the rules: the hand shift comes during the hold and not after. The stage can be
# looked at only while the animal is in the frame, up to s5. Nothing can look at the needle while it is in the
# brain. Where the dose landed is not a thing on the sheet: it is what the other things add up to.
NAME = "Motorised stereotaxic injection"
SUMMARY = "A motorised stereotaxic rig places a needle in a mouse brain and injects a dose. Three weeks later the tissue is read for an effect."
STEPS = [
    {"id": "s1", "does": "Touch the needle tip to bregma and store that point as the controller's zero"},
    {"id": "s2", "does": "Hold while the animal is prepared"},
    {"id": "s3", "does": "Work out the target from published coordinates"},
    {"id": "s4", "does": "Move the stage until the needle is over the target"},
    {"id": "s5", "does": "Lower the needle and push the dose"},
    {"id": "s6", "does": "After three weeks, read the tissue for the effect"},
]
def start():
    w = {"zero_off_mm": 0.0, "hand_shift_mm": 0.0, "target_error_mm": 0.0, "move_slip_mm": 0.0,
         "needle_bend_mm": 0.0, "dose_nl": 0.0, "readout_gain": 1.0}
    d = {"count_mm": 0.0, "target_mm": 0.0, "set_dose_nl": 300.0, "site_off_mm": 0.0}
    return w, d
OWNS = {"s1": ["zero_off_mm"], "s2": ["hand_shift_mm"], "s3": ["target_error_mm"], "s4": ["move_slip_mm"],
        "s5": ["needle_bend_mm", "dose_nl"], "s6": ["readout_gain"]}
TYPICAL = {"zero_off_mm": 0.05, "hand_shift_mm": 0.05, "target_error_mm": 0.05, "move_slip_mm": 0.05,
           "needle_bend_mm": 0.05, "dose_nl": 10.0, "readout_gain": 0.1}
LIMITS = {"zero_off_mm": (-5.0, 5.0), "hand_shift_mm": (-24.0, 6.0), "target_error_mm": (-5.0, 5.0), "move_slip_mm": (-5.0, 5.0),
          "needle_bend_mm": (-2.0, 2.0), "dose_nl": (0.0, 1000.0), "readout_gain": (0.0, 2.0)}
DRIFTS = []
# The last step at which a separate look at each thing can be taken. None: no look can be taken at all.
READ = {"zero_off_mm": "s5", "hand_shift_mm": "s5", "target_error_mm": "s6", "move_slip_mm": "s5",
        "needle_bend_mm": None, "dose_nl": "s5", "readout_gain": "s6"}
def act_s1(w, d):
    d["count_mm"] = 0.0
def act_s2(w, d):
    pass
def act_s3(w, d):
    d["target_mm"] = 2.0 + w["target_error_mm"]
def act_s4(w, d):
    d["count_mm"] = d["target_mm"]
def check_s4(w, d, look):
    look("controller position display, mm from target", d["count_mm"] - d["target_mm"], -0.01, 0.01)
    look("stage position against its 30 mm of travel", 24.0 + w["zero_off_mm"] + w["hand_shift_mm"] + d["count_mm"] + w["move_slip_mm"], 0.0, 30.0)
def act_s5(w, d):
    d["site_off_mm"] = w["zero_off_mm"] + w["hand_shift_mm"] + w["move_slip_mm"] + w["needle_bend_mm"] + d["count_mm"] - 2.0
    w["dose_nl"] = d["set_dose_nl"]
def check_s5(w, d, look):
    look("pump display, nl", d["set_dose_nl"], 290.0, 310.0)
    look("syringe weighed before and after, nl", w["dose_nl"], 250.0, 350.0)
def act_s6(w, d):
    pass
def result(w, d, effect):
    on_target = 1.0 if abs(d["site_off_mm"]) <= 0.3 else 0.0
    return effect * w["readout_gain"] * on_target * min(1.0, w["dose_nl"] / 300.0)
FLAT = 0.5
