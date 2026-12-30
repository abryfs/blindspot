NAME = "A later look that catches an earlier error"
SUMMARY = "Hand-made by the engine reviewer. Pipetting and dilution have no look of their own, but an absorbance reading two steps later shows what they did. An incubator display shares its sensor's offset, but the culture is looked at by eye in the last step."
STEPS = [
    {"id": "s1", "does": "Pipette the stock"},
    {"id": "s2", "does": "Dilute it"},
    {"id": "s3", "does": "Read the absorbance of the dilution"},
    {"id": "s4", "does": "Transfer the dilution to the well"},
    {"id": "s5", "does": "Incubate; read the incubator display"},
    {"id": "s6", "does": "Look at the culture by eye and read the result"},
]
def start():
    w = {"pipette_gain": 1.0, "vol_ul": 0.0, "conc": 0.0, "spec_gain": 1.0, "transfer_frac": 1.0, "in_well": 0.0,
         "incub_off_c": 0.0, "incub_c": 20.0, "grown": 0.0, "reader_gain": 1.0}
    d = {"set_ul": 100.0, "incub_set_c": 37.0}
    return w, d
OWNS = {"s1": ["pipette_gain", "vol_ul"], "s2": ["conc"], "s3": ["spec_gain"], "s4": ["transfer_frac", "in_well"],
        "s5": ["incub_off_c", "incub_c", "grown"], "s6": ["reader_gain"]}
TYPICAL = {"pipette_gain": 0.02, "vol_ul": 2.0, "conc": 0.02, "spec_gain": 0.02, "transfer_frac": 0.02, "in_well": 0.02,
           "incub_off_c": 0.4, "incub_c": 0.4, "grown": 0.05, "reader_gain": 0.02}
DRIFTS = ["reader_gain"]
def act_s1(w, d):
    w["vol_ul"] = d["set_ul"] * w["pipette_gain"]
def act_s2(w, d):
    w["conc"] = w["vol_ul"] / 100.0
def act_s3(w, d):
    pass
def check_s3(w, d, look):
    look("absorbance of the dilution", w["conc"] * w["spec_gain"], 0.8, 1.2)
def act_s4(w, d):
    w["in_well"] = w["conc"] * w["transfer_frac"]
def act_s5(w, d):
    w["incub_c"] = d["incub_set_c"] + w["incub_off_c"]
    w["grown"] = 1.0 if abs(w["incub_c"] - 37.0) <= 3.0 else 0.0
def check_s5(w, d, look):
    look("incubator display, C", w["incub_c"] - w["incub_off_c"], 36.0, 38.0)
def act_s6(w, d):
    pass
def check_s6(w, d, look):
    look("culture cloudy by eye", w["grown"], 0.45, 1.5, stops=False)
def result(w, d, effect):
    return effect * min(1.0, w["in_well"]) * w["grown"] * w["reader_gain"]
FLAT = 0.45
