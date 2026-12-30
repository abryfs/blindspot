NAME = "Right when looked at, changed afterwards"
SUMMARY = "Hand-made by the engine reviewer. A fridge and a lamp are each looked at once and used later. A gas line is looked at once and again when it is used."
STEPS = [
    {"id": "s1", "does": "Set the fridge and read its thermometer"},
    {"id": "s2", "does": "Open the gas line and read the gauge"},
    {"id": "s3", "does": "Switch the lamp on and read the lamp monitor"},
    {"id": "s4", "does": "Take the enzyme from the fridge, purge with gas, read the gauge again and the flow indicator"},
    {"id": "s5", "does": "Time the reaction with a separate timer"},
    {"id": "s6", "does": "Read the product under the lamp against a reference standard for the reader"},
]
def start():
    w = {"fridge_c": 20.0, "gas_bar": 0.0, "lamp": 1.0, "enzyme_alive": 0.0, "purged": 0.0, "minutes": 0.0, "reader_gain": 1.0}
    d = {"fridge_set_c": 4.0, "gas_set_bar": 2.0}
    return w, d
OWNS = {"s1": ["fridge_c"], "s2": ["gas_bar"], "s3": ["lamp"], "s4": ["enzyme_alive", "purged"], "s5": ["minutes"], "s6": ["reader_gain"]}
TYPICAL = {"fridge_c": 1.0, "gas_bar": 0.1, "lamp": 0.02, "enzyme_alive": 0.05, "purged": 0.05, "minutes": 0.5, "reader_gain": 0.02}
DRIFTS = ["fridge_c", "gas_bar", "lamp", "reader_gain"]
def act_s1(w, d):
    w["fridge_c"] = d["fridge_set_c"]
def check_s1(w, d, look):
    look("fridge thermometer, C", w["fridge_c"], 2.0, 8.0)
def act_s2(w, d):
    w["gas_bar"] = d["gas_set_bar"]
def check_s2(w, d, look):
    look("gas gauge at opening, bar", w["gas_bar"], 1.5, 2.5)
def act_s3(w, d):
    pass
def check_s3(w, d, look):
    look("lamp monitor at switch-on", w["lamp"], 0.9, 1.1)
def act_s4(w, d):
    w["enzyme_alive"] = 1.0 if w["fridge_c"] <= 12.0 else 0.0
    w["purged"] = 1.0 if w["gas_bar"] >= 0.9 else 0.0
def check_s4(w, d, look):
    look("gas gauge during the purge, bar", w["gas_bar"], 1.5, 2.5)
    look("flow indicator", w["purged"], 0.9, 1.1)
def act_s5(w, d):
    w["minutes"] = 30.0
def check_s5(w, d, look):
    look("separate timer, min", w["minutes"], 28.0, 32.0)
def act_s6(w, d):
    pass
def check_s6(w, d, look):
    look("reference standard on the reader", w["reader_gain"], 0.9, 1.1)
def result(w, d, effect):
    return effect * w["enzyme_alive"] * w["purged"] * min(1.0, w["minutes"] / 30.0) * w["lamp"] * w["reader_gain"]
FLAT = 0.45
