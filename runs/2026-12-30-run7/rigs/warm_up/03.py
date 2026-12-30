NAME = "Automated pipetting dilution series"
SUMMARY = "A liquid handler makes a six-well, four-fold dilution series of an inhibitor, adds enzyme and incubates the plate, and a plate reader measures the colour formed. The result is the mean absorbance of the two weakest wells minus that of the two strongest wells. A large difference means the compound inhibits the enzyme."
STEPS = [
    {"id": "s1", "does": "Load the 40 uM working stock of the compound on the deck"},
    {"id": "s2", "does": "Dispense 90 ul of diluent into each of the six wells"},
    {"id": "s3", "does": "Transfer 30 ul from stock to the first well and then from well to well, mixing by aspiration each time"},
    {"id": "s4", "does": "Shake the plate and let the wells settle at their final concentrations"},
    {"id": "s5", "does": "Add 20 ul of enzyme with its substrate to every well"},
    {"id": "s6", "does": "Incubate the plate at 37 C for 30 minutes"},
    {"id": "s7", "does": "Read the absorbance of all wells in the plate reader and take the difference between weak and strong wells"},
]

def start():
    w = {
        "stock_um": 0.0,
        "pipette_off_ul": 0.0,
        "diluent_ul": 0.0,
        "transfer_ul": 0.0,
        "mixed_fraction": 0.0,
        "top_um": 0.0,
        "fold": 1.0,
        "enzyme_ul": 0.0,
        "enzyme_activity": 1.0,
        "incubator_off_c": 0.0,
        "plate_c": 22.0,
        "incubated_min": 0.0,
        "reader_gain": 1.0,
        "filter_off_nm": 0.0,
    }
    d = {
        "stock_label_um": 40.0,
        "set_diluent_ul": 90.0,
        "set_transfer_ul": 30.0,
        "set_mix_strokes": 8.0,
        "set_enzyme_ul": 20.0,
        "set_incubator_c": 37.0,
        "set_minutes": 30.0,
    }
    return w, d

OWNS = {
    "s1": ["stock_um"],
    "s2": ["pipette_off_ul", "diluent_ul"],
    "s3": ["transfer_ul", "mixed_fraction"],
    "s4": ["top_um", "fold"],
    "s5": ["enzyme_ul", "enzyme_activity"],
    "s6": ["incubator_off_c", "plate_c", "incubated_min"],
    "s7": ["reader_gain", "filter_off_nm"],
}

TYPICAL = {
    "stock_um": 0.5,
    "pipette_off_ul": 0.3,
    "diluent_ul": 0.6,
    "transfer_ul": 0.4,
    "mixed_fraction": 0.01,
    "top_um": 0.3,
    "fold": 0.1,
    "enzyme_ul": 0.4,
    "enzyme_activity": 0.03,
    "incubator_off_c": 0.2,
    "plate_c": 0.3,
    "incubated_min": 0.2,
    "reader_gain": 0.01,
    "filter_off_nm": 0.7,
}

DRIFTS = ["stock_um", "pipette_off_ul", "top_um", "enzyme_activity", "plate_c"]

def act_s1(w, d):
    w["stock_um"] = d["stock_label_um"]

def check_s1(w, d, look):
    look("stock concentration by mass spectrometry against a certified standard, uM", w["stock_um"], 38.0, 42.0)

def act_s2(w, d):
    w["diluent_ul"] = d["set_diluent_ul"] + w["pipette_off_ul"]

def check_s2(w, d, look):
    look("pipette volume error from test shots on a reference balance, ul", w["pipette_off_ul"], -1.0, 1.0)
    look("diluent per well by weighing the plate on a separate balance, ul", w["diluent_ul"], 87.5, 92.5)

def act_s3(w, d):
    w["transfer_ul"] = d["set_transfer_ul"] + w["pipette_off_ul"]
    w["mixed_fraction"] = min(1.0, max(0.0, d["set_mix_strokes"] / 8.0))

def check_s3(w, d, look):
    look("stock concentration by mass spectrometry, repeated at transfer, uM", w["stock_um"], 38.0, 42.0)
    look("pipette volume error from test shots, repeated at transfer, ul", w["pipette_off_ul"], -1.0, 1.0)
    look("transferred volume by an in-line flow sensor in the tip path, ul", w["transfer_ul"], 28.5, 31.5)
    look("evenness of the wells by tracer imaging from below, fraction mixed", w["mixed_fraction"], 0.95, 1.05)

def act_s4(w, d):
    moved = max(0.0, w["transfer_ul"])
    total = max(1e-6, moved + max(0.0, w["diluent_ul"]))
    mixed = min(1.0, max(0.0, w["mixed_fraction"]))
    w["top_um"] = max(0.0, w["stock_um"]) * moved / total
    w["fold"] = total / max(1e-6, moved * mixed)

def check_s4(w, d, look):
    look("compound in the strongest well by mass spectrometry, uM", w["top_um"], 8.5, 11.5)
    look("dilution ratio between neighbouring wells by mass spectrometry", w["fold"], 3.5, 4.6)

def act_s5(w, d):
    w["enzyme_ul"] = d["set_enzyme_ul"] + w["pipette_off_ul"]

def check_s5(w, d, look):
    look("pipette volume error from test shots, repeated at enzyme addition, ul", w["pipette_off_ul"], -1.0, 1.0)
    look("enzyme mix per well by weighing the plate on a separate balance, ul", w["enzyme_ul"], 18.5, 21.5)
    look("enzyme activity by active-site titration, relative to standard", w["enzyme_activity"], 0.9, 1.1)

def act_s6(w, d):
    w["plate_c"] = d["set_incubator_c"] + w["incubator_off_c"]
    w["incubated_min"] = d["set_minutes"]

def check_s6(w, d, look):
    look("incubator error found with a traceable reference probe, C", w["incubator_off_c"], -1.0, 1.0)
    look("temperature in the wells by an independent thermocouple, C", w["plate_c"], 36.0, 38.0)
    look("incubation time by a separate laboratory clock, min", w["incubated_min"], 29.0, 31.0)

def act_s7(w, d):
    pass

def check_s7(w, d, look):
    look("reader gain on a certified absorbance glass", w["reader_gain"], 0.95, 1.05)
    look("reader wavelength error on a holmium line standard, nm", w["filter_off_nm"], -3.0, 3.0)
    look("stock concentration by mass spectrometry, repeated at the end, uM", w["stock_um"], 38.0, 42.0)
    look("pipette volume error from test shots, repeated at the end, ul", w["pipette_off_ul"], -1.0, 1.0)
    look("compound in the strongest well by mass spectrometry, repeated at the end, uM", w["top_um"], 8.5, 11.5)
    look("enzyme activity by active-site titration, repeated at the end, relative to standard", w["enzyme_activity"], 0.9, 1.1)
    look("temperature in the wells by an independent thermocouple, repeated at the end, C", w["plate_c"], 36.0, 38.0)

def result(w, d, effect):
    enzyme = min(1e6, max(0.0, w["enzyme_ul"]) / 20.0)
    activity = min(1e6, max(0.0, w["enzyme_activity"]))
    minutes = min(1e6, max(0.0, w["incubated_min"]))
    warm_gap = min(20.0, abs(w["plate_c"] - 37.0) / 8.0)
    warmth = math.exp(-warm_gap * warm_gap)
    colour = 0.04 * minutes * enzyme * activity * warmth
    line_gap = min(20.0, abs(w["filter_off_nm"]) / 15.0)
    seen = math.exp(-line_gap * line_gap)
    gain = min(1e6, max(0.0, w["reader_gain"]))
    conc = min(1e9, max(0.0, w["top_um"]))
    fold = min(1e9, max(1e-3, w["fold"]))
    readings = []
    for i in range(6):
        inhibition = effect * conc / (conc + 1.0)
        readings.append(gain * min(3.5, colour * seen * (1.0 - inhibition)))
        conc = conc / fold
    strong = (readings[0] + readings[1]) / 2.0
    weak = (readings[4] + readings[5]) / 2.0
    return weak - strong

FLAT = 0.5
