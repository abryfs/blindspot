NAME = "Automated colony counter run"
SUMMARY = "An E. coli culture is split into a disinfectant-treated arm and a buffer control, both are serially diluted, plated and incubated overnight, and the plates are counted by a camera-based colony counter. The software turns the counts into CFU per ml and gives the log10 reduction of the treated arm against the control."
STEPS = [
    {"id": "s1", "does": "Blank the spectrophotometer and adjust the culture to OD600 0.20"},
    {"id": "s2", "does": "Expose one aliquot to disinfectant and one to buffer for 10 minutes, then add neutraliser"},
    {"id": "s3", "does": "Serially dilute both arms tenfold, 1 ml into 9 ml at each step"},
    {"id": "s4", "does": "Spread 0.1 ml of the chosen dilutions on agar plates, with one uninoculated plate"},
    {"id": "s5", "does": "Load the plates into the incubator set to 37 C"},
    {"id": "s6", "does": "Take the plates out after 20 hours and look at the uninoculated plate"},
    {"id": "s7", "does": "Warm up the colony counter, set exposure and scale, and run the reference dot plate and a blank plate"},
    {"id": "s8", "does": "Image the control plate and save its colony count"},
    {"id": "s9", "does": "Image the treated plates, count the readable dilution and read the log10 reduction"},
]


def start():
    w = {
        "od_blank_off": 0.0,
        "viable_fraction": 1.0,
        "od_true": 0.0,
        "culture_cfu_ml": 0.0,
        "stock_strength": 1.0,
        "dose_mg_l": 0.0,
        "contact_min": 0.0,
        "neutralised_fraction": 1.0,
        "pipette_gain": 1.0,
        "transfer_ml": 0.0,
        "diluent_ml": 9.0,
        "plated_ml": 0.0,
        "agar_growth": 1.0,
        "contaminant_colonies": 0.0,
        "incubator_probe_off_c": 0.0,
        "incubator_c": 22.0,
        "hours_short": 0.0,
        "colony_mm": 0.0,
        "lamp_level": 1.0,
        "px_per_mm": 20.0,
        "stage_specks": 0.0,
        "control_area_seen": 1.0,
        "treated_area_seen": 1.0,
        "treated_bubbles": 0.0,
    }
    d = {
        "set_od": 0.20,
        "set_dose_mg_l": 100.0,
        "set_contact_min": 10.0,
        "set_transfer_ml": 1.0,
        "set_plate_ml": 0.1,
        "set_incubator_c": 37.0,
        "set_hours": 20.0,
        "exposure_gain": 1.0,
        "px_per_mm_cal": 20.0,
        "min_colony_mm": 0.5,
        "grey_threshold": 25.0,
        "count_limit": 300.0,
        "control_tenfold_steps": 5.0,
        "treated_low_steps": 3.0,
        "treated_high_steps": 5.0,
        "control_count": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["od_blank_off", "viable_fraction", "od_true", "culture_cfu_ml"],
    "s2": ["stock_strength", "dose_mg_l", "contact_min", "neutralised_fraction"],
    "s3": ["pipette_gain", "transfer_ml", "diluent_ml"],
    "s4": ["plated_ml", "agar_growth", "contaminant_colonies"],
    "s5": ["incubator_probe_off_c", "incubator_c"],
    "s6": ["hours_short", "colony_mm"],
    "s7": ["lamp_level", "px_per_mm", "stage_specks"],
    "s8": ["control_area_seen"],
    "s9": ["treated_area_seen", "treated_bubbles"],
}

TYPICAL = {
    "od_blank_off": 0.005,
    "viable_fraction": 0.05,
    "od_true": 0.005,
    "culture_cfu_ml": 1.0e7,
    "stock_strength": 0.05,
    "dose_mg_l": 3.0,
    "contact_min": 0.2,
    "neutralised_fraction": 0.02,
    "pipette_gain": 0.01,
    "transfer_ml": 0.01,
    "diluent_ml": 0.1,
    "plated_ml": 0.002,
    "agar_growth": 0.05,
    "contaminant_colonies": 1.0,
    "incubator_probe_off_c": 0.3,
    "incubator_c": 0.5,
    "hours_short": 0.5,
    "colony_mm": 0.2,
    "lamp_level": 0.03,
    "px_per_mm": 0.1,
    "stage_specks": 1.0,
    "control_area_seen": 0.02,
    "treated_area_seen": 0.02,
    "treated_bubbles": 2.0,
}

DRIFTS = ["incubator_c", "lamp_level", "px_per_mm", "stage_specks"]


def act_s1(w, d):
    w["od_true"] = max(0.0, d["set_od"] - w["od_blank_off"])
    w["culture_cfu_ml"] = w["od_true"] * 7.5e8 * max(0.0, w["viable_fraction"])


def check_s1(w, d, look):
    look("spectrophotometer display, OD600", w["od_true"] + w["od_blank_off"], 0.18, 0.22)


def act_s2(w, d):
    w["dose_mg_l"] = d["set_dose_mg_l"] * max(0.0, w["stock_strength"])
    w["contact_min"] = d["set_contact_min"]


def check_s2(w, d, look):
    look("bench timer at neutralisation, min", w["contact_min"], 9.5, 10.5)
    look("test strip in the working solution, mg/l", w["dose_mg_l"], 50.0, 200.0)


def act_s3(w, d):
    w["transfer_ml"] = d["set_transfer_ml"] * max(0.0, w["pipette_gain"])


def check_s3(w, d, look):
    look("tube level against the graduation, ml", w["transfer_ml"] + w["diluent_ml"], 9.5, 10.5)


def act_s4(w, d):
    w["plated_ml"] = d["set_plate_ml"] * max(0.0, w["pipette_gain"])


def check_s4(w, d, look):
    look("liquid in the tip by eye, ml", w["plated_ml"], 0.08, 0.12)


def act_s5(w, d):
    w["incubator_c"] = d["set_incubator_c"] + w["incubator_probe_off_c"]


def check_s5(w, d, look):
    look("incubator display, C", w["incubator_c"] - w["incubator_probe_off_c"], 36.0, 38.0)
    look("glass thermometer on the shelf, written in the log, C", w["incubator_c"], 35.0, 39.0, stops=False)


def act_s6(w, d):
    hours = min(200.0, max(0.0, d["set_hours"] - w["hours_short"]))
    away = min(100.0, max(-100.0, w["incubator_c"] - 37.0))
    width = 8.0 if away > 0.0 else 15.0
    rate = max(0.0, 1.0 - (away / width) ** 2)
    w["colony_mm"] = min(6.0, 2.0 * rate * max(0.0, hours - 6.0) / 14.0)


def check_s6(w, d, look):
    look("time in the incubator from the plate log, h", d["set_hours"] - w["hours_short"], 18.0, 24.0)
    look("colonies on the uninoculated plate by eye", w["contaminant_colonies"], 0.0, 2.0)


def act_s7(w, d):
    d["exposure_gain"] = min(2.0, max(0.5, 1.0 / max(0.01, w["lamp_level"])))
    d["px_per_mm_cal"] = max(1.0, w["px_per_mm"])


def check_s7(w, d, look):
    raw = 200.0 * max(0.0, w["lamp_level"]) * d["exposure_gain"]
    background = min(255.0, raw)
    contrast = background - min(255.0, 0.7 * raw)
    dot_mm = min(50.0, max(0.0, 1.0 * w["px_per_mm"] / d["px_per_mm_cal"]))
    size_seen = 1.0 / (1.0 + math.exp(-(dot_mm - d["min_colony_mm"]) / 0.08))
    grey_seen = 1.0 / (1.0 + math.exp(-(contrast - d["grey_threshold"]) / 5.0))
    specks = max(0.0, w["stage_specks"])
    look("background grey level", background, 180.0, 220.0)
    look("count on the 100-dot reference plate", 100.0 * size_seen * grey_seen + specks * grey_seen, 97.0, 103.0)
    look("count on the blank plate", specks * grey_seen, 0.0, 2.0)


def act_s8(w, d):
    transfer = max(0.0, w["transfer_ml"])
    share = min(1.0, max(0.0, transfer / max(1e-9, transfer + max(0.0, w["diluent_ml"]))))
    per_ml = min(1e15, max(0.0, w["culture_cfu_ml"]))
    grown = per_ml * share ** d["control_tenfold_steps"] * max(0.0, w["plated_ml"]) * max(0.0, w["agar_growth"])
    on_plate = min(1e6, max(0.0, grown + max(0.0, w["contaminant_colonies"])))
    diameter = min(50.0, max(0.1, w["colony_mm"]))
    room = 5674.0 / (math.pi * diameter * diameter / 4.0)
    separate = room * (1.0 - math.exp(-on_plate / room))
    seen_mm = min(50.0, max(0.0, w["colony_mm"] * w["px_per_mm"] / d["px_per_mm_cal"]))
    raw = 200.0 * max(0.0, w["lamp_level"]) * d["exposure_gain"]
    contrast = min(255.0, raw) - min(255.0, 0.7 * raw)
    size_seen = 1.0 / (1.0 + math.exp(-(seen_mm - d["min_colony_mm"]) / 0.08))
    grey_seen = 1.0 / (1.0 + math.exp(-(contrast - d["grey_threshold"]) / 5.0))
    area = min(1.0, max(0.0, w["control_area_seen"]))
    counted = (separate * size_seen * area + max(0.0, w["stage_specks"])) * grey_seen
    d["control_count"] = float(round(min(1e6, max(0.0, counted))))


def check_s8(w, d, look):
    look("control plate colony count", d["control_count"], 30.0, 300.0)


def act_s9(w, d):
    pass


def check_s9(w, d, look):
    raw = 200.0 * max(0.0, w["lamp_level"]) * d["exposure_gain"]
    look("background grey level in the treated plate image", min(255.0, raw), 180.0, 220.0)
    look("plate diameter found by the software, mm", 85.0 * w["px_per_mm"] / d["px_per_mm_cal"], 82.0, 88.0)


def result(w, d, effect):
    if d["control_count"] < 1.0:
        return 0.0
    minutes = max(0.0, w["contact_min"]) + 10.0 * (1.0 - min(1.0, max(0.0, w["neutralised_fraction"])))
    exposure = max(0.0, w["dose_mg_l"]) / 100.0 * minutes / 10.0
    kill = 2.0 * effect * min(1.5, max(0.0, exposure))
    transfer = max(0.0, w["transfer_ml"])
    share = min(1.0, max(0.0, transfer / max(1e-9, transfer + max(0.0, w["diluent_ml"]))))
    survivors = min(1e15, max(0.0, w["culture_cfu_ml"])) * 10.0 ** (-kill)
    diameter = min(50.0, max(0.1, w["colony_mm"]))
    room = 5674.0 / (math.pi * diameter * diameter / 4.0)
    seen_mm = min(50.0, max(0.0, w["colony_mm"] * w["px_per_mm"] / d["px_per_mm_cal"]))
    raw = 200.0 * max(0.0, w["lamp_level"]) * d["exposure_gain"]
    contrast = min(255.0, raw) - min(255.0, 0.7 * raw)
    size_seen = 1.0 / (1.0 + math.exp(-(seen_mm - d["min_colony_mm"]) / 0.08))
    grey_seen = 1.0 / (1.0 + math.exp(-(contrast - d["grey_threshold"]) / 5.0))
    area = min(1.0, max(0.0, w["treated_area_seen"]))
    false_spots = max(0.0, w["stage_specks"]) + max(0.0, w["treated_bubbles"])
    treated_log = 0.0
    for steps in (d["treated_low_steps"], d["treated_high_steps"]):
        grown = survivors * share ** steps * max(0.0, w["plated_ml"]) * max(0.0, w["agar_growth"])
        on_plate = min(1e6, max(0.0, grown + max(0.0, w["contaminant_colonies"])))
        separate = room * (1.0 - math.exp(-on_plate / room))
        counted = (separate * size_seen * area + false_spots) * grey_seen
        count = float(round(min(1e6, max(0.0, counted))))
        treated_log = math.log10(max(1.0, count) / d["set_plate_ml"]) + steps
        if count <= d["count_limit"]:
            break
    control_log = math.log10(d["control_count"] / d["set_plate_ml"]) + d["control_tenfold_steps"]
    return control_log - treated_log


FLAT = 1.0
