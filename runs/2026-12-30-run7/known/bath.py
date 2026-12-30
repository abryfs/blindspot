NAME = "A bath read once"
SUMMARY = "Hand-made to test the machine. A bath is set and read once, then used later."
STEPS = [
    {"id": "s1", "does": "Set the bath and read it with a separate thermometer"},
    {"id": "s2", "does": "Weigh the compound on a balance checked with a test weight"},
    {"id": "s3", "does": "Dissolve the compound"},
    {"id": "s4", "does": "Incubate the sample in the bath"},
    {"id": "s5", "does": "Stop the reaction on a timer"},
    {"id": "s6", "does": "Read the product"},
]
def start():
    w = {"bath_c": 37.0, "balance_off_mg": 0.0, "mass_mg": 0.0, "dissolved": 1.0, "reacted": 0.0, "minutes": 0.0, "reader_gain": 1.0}
    d = {"set_c": 37.0, "set_mg": 10.0}
    return w, d
OWNS = {"s1": ["bath_c"], "s2": ["balance_off_mg", "mass_mg"], "s3": ["dissolved"], "s4": ["reacted"], "s5": ["minutes"], "s6": ["reader_gain"]}
TYPICAL = {"bath_c": 0.5, "balance_off_mg": 0.2, "mass_mg": 0.2, "dissolved": 0.02, "reacted": 0.02, "minutes": 0.5, "reader_gain": 0.02}
DRIFTS = ["bath_c", "reader_gain"]
def act_s1(w, d):
    w["bath_c"] = d["set_c"]
def check_s1(w, d, look):
    look("separate thermometer in the bath", w["bath_c"], 36.0, 38.0)
def act_s2(w, d):
    w["mass_mg"] = d["set_mg"] - w["balance_off_mg"]
def check_s2(w, d, look):
    look("balance display", w["mass_mg"] + w["balance_off_mg"], 9.8, 10.2)
    look("test weight on the balance", 100.0 + w["balance_off_mg"], 99.9, 100.1)
def act_s3(w, d):
    pass
def check_s3(w, d, look):
    look("clear solution by eye", w["dissolved"], 0.3, 1.1, stops=False)
def act_s4(w, d):
    w["reacted"] = 1.0 if abs(w["bath_c"] - 37.0) <= 2.0 else 0.0
def act_s5(w, d):
    w["minutes"] = 30.0
def check_s5(w, d, look):
    look("separate timer", w["minutes"], 28.0, 32.0)
def act_s6(w, d):
    pass
def check_s6(w, d, look):
    look("reference standard on the reader", w["reader_gain"], 0.9, 1.1)
def result(w, d, effect):
    return effect * w["reacted"] * w["dissolved"] * min(1.0, w["mass_mg"] / 10.0) * min(1.0, w["minutes"] / 30.0) * w["reader_gain"]
FLAT = 0.5
