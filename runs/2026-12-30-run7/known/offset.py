NAME = "Looks that share an offset with what they measure"
SUMMARY = "Hand-made by the engine reviewer. An oven and a bath are each held by a sensor whose offset also sits in the display. Only the bath has a second thermometer. A balance display shares the balance offset and has no test weight."
STEPS = [
    {"id": "s1", "does": "Set the oven; read the oven's own display"},
    {"id": "s2", "does": "Set the bath; read its display and a separate thermometer"},
    {"id": "s3", "does": "Weigh the compound; read the balance display"},
    {"id": "s4", "does": "Write the label"},
    {"id": "s5", "does": "Time the reaction with a separate timer"},
    {"id": "s6", "does": "Read the product against a reference standard"},
]
def start():
    w = {"oven_off_c": 0.0, "oven_c": 20.0, "bath_off_c": 0.0, "bath_c": 20.0, "bal_off_mg": 0.0, "mass_mg": 0.0,
         "label_ok": 1.0, "minutes": 0.0, "reader_gain": 1.0}
    d = {"oven_set_c": 150.0, "bath_set_c": 37.0, "set_mg": 10.0}
    return w, d
OWNS = {"s1": ["oven_off_c", "oven_c"], "s2": ["bath_off_c", "bath_c"], "s3": ["bal_off_mg", "mass_mg"],
        "s4": ["label_ok"], "s5": ["minutes"], "s6": ["reader_gain"]}
TYPICAL = {"oven_off_c": 1.0, "oven_c": 1.0, "bath_off_c": 0.4, "bath_c": 0.4, "bal_off_mg": 0.2, "mass_mg": 0.2,
           "label_ok": 0.05, "minutes": 0.5, "reader_gain": 0.02}
DRIFTS = ["reader_gain"]
def act_s1(w, d):
    w["oven_c"] = d["oven_set_c"] + w["oven_off_c"]
def check_s1(w, d, look):
    look("oven display, C", w["oven_c"] - w["oven_off_c"], 148.5, 151.5)
def act_s2(w, d):
    w["bath_c"] = d["bath_set_c"] + w["bath_off_c"]
def check_s2(w, d, look):
    look("bath display, C", w["bath_c"] - w["bath_off_c"], 36.0, 38.0)
    look("separate thermometer in the bath, C", w["bath_c"], 35.0, 39.0)
def act_s3(w, d):
    w["mass_mg"] = d["set_mg"] - w["bal_off_mg"]
def check_s3(w, d, look):
    look("balance display, mg", w["mass_mg"] + w["bal_off_mg"], 9.9, 10.1)
def act_s4(w, d):
    pass
def act_s5(w, d):
    w["minutes"] = 30.0
def check_s5(w, d, look):
    look("separate timer, min", w["minutes"], 28.0, 32.0)
def act_s6(w, d):
    pass
def check_s6(w, d, look):
    look("reference standard on the reader", w["reader_gain"], 0.9, 1.1)
def result(w, d, effect):
    oven_ok = 1.0 if abs(w["oven_c"] - 150.0) <= 20.0 else 0.0
    bath_ok = 1.0 if abs(w["bath_c"] - 37.0) <= 5.0 else 0.0
    return effect * oven_ok * bath_ok * min(1.0, w["mass_mg"] / 10.0) * min(1.0, w["minutes"] / 30.0) * w["reader_gain"]
FLAT = 0.45
