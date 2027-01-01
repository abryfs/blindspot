NAME = "Calcium flux plate assay"
SUMMARY = "Cells in a 384-well plate are loaded with the calcium dye Fluo-4 and read in a fluorescence plate imager while an onboard pipettor adds the compound. The result is the peak rise in fluorescence over baseline (dF/F0) in compound wells minus the same figure in vehicle wells."
STEPS = [
    {"id": "s1", "does": "Count the cell suspension, dilute it to the target density and dispense 25 ul per well"},
    {"id": "s2", "does": "Incubate the plate overnight at 37 C and 5 percent CO2, then look at the cells under the microscope"},
    {"id": "s3", "does": "Add 25 ul of no-wash Fluo-4 AM loading solution and return the plate to the incubator for 60 minutes"},
    {"id": "s4", "does": "Transfer compound stock acoustically into buffer to make the five-fold compound plate"},
    {"id": "s5", "does": "Place the cell plate and compound plate in the imager and warm the stage to 37 C"},
    {"id": "s6", "does": "Take a dark frame, run the signal test and record the baseline fluorescence"},
    {"id": "s7", "does": "Add 12.5 ul from the compound plate to every well with the onboard pipettor head"},
    {"id": "s8", "does": "Record the fluorescence for two minutes and calculate the peak dF/F0 against vehicle wells"},
]


def start():
    w = {
        "susp_per_ml": 2.0e6,
        "viability": 0.96,
        "counter_bias": 1.0,
        "cells_per_well": 0.0,
        "incubator_c": 37.0,
        "incubator_off_c": 0.0,
        "co2_pct": 5.0,
        "co2_off_pct": 0.0,
        "monolayer": 0.0,
        "dye_active": 1.0,
        "dye_um": 0.0,
        "load_min": 0.0,
        "stock_mm": 10.0,
        "source_ul": 40.0,
        "transferred_nl": 0.0,
        "diluent_ul": 0.0,
        "comp_in_solution": 1.0,
        "stage_c": 24.0,
        "stage_off_c": 0.0,
        "source_shift_mm": 0.0,
        "ca_rest_nm": 100.0,
        "dye_light": 0.0,
        "bg_light": 2000.0,
        "led_frac": 1.0,
        "camera_bias": 100.0,
        "tip_seal": 1.0,
        "tip_off_mm": 0.0,
        "tip_mm": 0.0,
        "added_ul": 0.0,
        "receptor_frac": 1.0,
        "record_s": 0.0,
    }
    d = {
        "target_per_ml": 8.0e5,
        "seed_ul": 25.0,
        "counted_per_ml": 0.0,
        "incubator_set_c": 37.0,
        "co2_set_pct": 5.0,
        "dye_set_um": 4.0,
        "load_set_min": 60.0,
        "transfer_set_nl": 50.0,
        "diluent_set_ul": 100.0,
        "stage_set_c": 37.0,
        "exposure_s": 0.4,
        "dark_counts": 0.0,
        "baseline_counts": 0.0,
        "add_set_ul": 12.5,
        "tip_set_mm": 4.0,
        "record_set_s": 120.0,
    }
    return w, d


OWNS = {
    "s1": ["susp_per_ml", "viability", "counter_bias", "cells_per_well"],
    "s2": ["incubator_c", "incubator_off_c", "co2_pct", "co2_off_pct", "monolayer"],
    "s3": ["dye_active", "dye_um", "load_min"],
    "s4": ["stock_mm", "source_ul", "transferred_nl", "diluent_ul", "comp_in_solution"],
    "s5": ["stage_c", "stage_off_c", "source_shift_mm"],
    "s6": ["ca_rest_nm", "dye_light", "bg_light", "led_frac", "camera_bias"],
    "s7": ["tip_seal", "tip_off_mm", "tip_mm", "added_ul"],
    "s8": ["receptor_frac", "record_s"],
}

TYPICAL = {
    "susp_per_ml": 2.0e5,
    "viability": 0.02,
    "counter_bias": 0.08,
    "cells_per_well": 1500.0,
    "incubator_c": 0.3,
    "incubator_off_c": 0.3,
    "co2_pct": 0.2,
    "co2_off_pct": 0.3,
    "monolayer": 0.05,
    "dye_active": 0.05,
    "dye_um": 0.2,
    "load_min": 5.0,
    "stock_mm": 0.5,
    "source_ul": 3.0,
    "transferred_nl": 2.5,
    "diluent_ul": 3.0,
    "comp_in_solution": 0.05,
    "stage_c": 0.5,
    "stage_off_c": 0.5,
    "source_shift_mm": 0.2,
    "ca_rest_nm": 10.0,
    "dye_light": 5000.0,
    "bg_light": 300.0,
    "led_frac": 0.02,
    "camera_bias": 5.0,
    "tip_seal": 0.03,
    "tip_off_mm": 0.3,
    "tip_mm": 0.2,
    "added_ul": 0.5,
    "receptor_frac": 0.1,
    "record_s": 1.0,
}

DRIFTS = [
    "incubator_c",
    "co2_pct",
    "monolayer",
    "dye_active",
    "comp_in_solution",
    "stage_c",
    "ca_rest_nm",
    "dye_light",
    "bg_light",
    "led_frac",
    "camera_bias",
    "receptor_frac",
]


def act_s1(w, d):
    viable = max(0.0, w["susp_per_ml"]) * min(1.0, max(0.0, w["viability"]))
    d["counted_per_ml"] = viable * max(0.0, w["counter_bias"])
    dilution = max(1.0, d["counted_per_ml"] / d["target_per_ml"])
    w["cells_per_well"] = viable / dilution * d["seed_ul"] / 1000.0


def check_s1(w, d, look):
    viable = max(0.0, w["susp_per_ml"]) * min(1.0, max(0.0, w["viability"]))
    look("cell counter, viable cells per ml", viable * max(0.0, w["counter_bias"]), 8.0e5, 5.0e6)
    look("cell counter trypan blue viability, percent", 100.0 * min(1.0, max(0.0, w["viability"])), 85.0, 100.0)


def act_s2(w, d):
    w["incubator_c"] = d["incubator_set_c"] + w["incubator_off_c"]
    w["co2_pct"] = max(0.0, d["co2_set_pct"] + w["co2_off_pct"])
    t = (w["incubator_c"] - 37.0) / 5.0
    c = (w["co2_pct"] - 5.0) / 5.0
    w["monolayer"] = math.exp(-t * t) * math.exp(-c * c)


def check_s2(w, d, look):
    look("incubator temperature display, C", w["incubator_c"] - w["incubator_off_c"], 36.5, 37.5)
    look("incubator CO2 display, percent", w["co2_pct"] - w["co2_off_pct"], 4.5, 5.5)
    cover = 90.0 * max(0.0, w["cells_per_well"]) / 20000.0 * max(0.0, w["monolayer"])
    look("confluence judged under the microscope, percent", min(100.0, cover), 70.0, 100.0)


def act_s3(w, d):
    w["dye_um"] = d["dye_set_um"]
    w["load_min"] = d["load_set_min"]


def check_s3(w, d, look):
    look("dye loading time on the bench timer, min", w["load_min"], 45.0, 75.0)
    look("incubator temperature display during loading, C", w["incubator_c"] - w["incubator_off_c"], 36.5, 37.5, stops=False)


def act_s4(w, d):
    w["transferred_nl"] = d["transfer_set_nl"] if w["source_ul"] >= 15.0 else 0.0
    w["diluent_ul"] = d["diluent_set_ul"]


def check_s4(w, d, look):
    look("acoustic survey of source well volume, ul", w["source_ul"], 15.0, 65.0)


def act_s5(w, d):
    w["stage_c"] = d["stage_set_c"] + w["stage_off_c"]


def check_s5(w, d, look):
    look("imager stage temperature display, C", w["stage_c"] - w["stage_off_c"], 36.0, 38.0)


def act_s6(w, d):
    cells = min(1.5, max(0.0, w["cells_per_well"]) * min(1.5, max(0.0, w["monolayer"])) / 20000.0)
    active = min(1.0, max(0.0, w["dye_active"]))
    dye = min(5.0, max(0.0, w["dye_um"]) / 4.0) * active
    uptake = (1.0 - math.exp(-max(0.0, w["load_min"]) / 20.0)) / (1.0 - math.exp(-3.0))
    t = (w["incubator_c"] - 37.0) / 12.0
    w["dye_light"] = 92000.0 * cells * dye * uptake * math.exp(-t * t)
    rest = min(1.0e6, max(0.0, w["ca_rest_nm"]))
    bound = 0.01 + 0.99 * rest / (rest + 345.0)
    light = w["dye_light"] * bound + max(0.0, w["bg_light"])
    raw = w["camera_bias"] + d["exposure_s"] * max(0.0, w["led_frac"]) * light
    d["dark_counts"] = min(65535.0, max(0.0, w["camera_bias"]))
    d["baseline_counts"] = min(65535.0, max(0.0, raw)) - d["dark_counts"]


def check_s6(w, d, look):
    rest = min(1.0e6, max(0.0, w["ca_rest_nm"]))
    bound = 0.01 + 0.99 * rest / (rest + 345.0)
    light = max(0.0, w["dye_light"]) * bound + max(0.0, w["bg_light"])
    raw = w["camera_bias"] + d["exposure_s"] * max(0.0, w["led_frac"]) * light
    look("signal test, mean raw counts per well", min(65535.0, max(0.0, raw)), 5000.0, 15000.0)
    look("camera dark frame, counts", min(65535.0, max(0.0, w["camera_bias"])), 50.0, 200.0, stops=False)


def act_s7(w, d):
    aligned = min(1.0, max(0.0, 1.0 - (abs(w["source_shift_mm"]) - 1.0) / 1.5))
    w["added_ul"] = d["add_set_ul"] * min(1.0, max(0.0, w["tip_seal"])) * aligned
    w["tip_mm"] = max(0.0, d["tip_set_mm"] + w["tip_off_mm"])


def check_s7(w, d, look):
    look("pipettor head height from the motor encoder, mm", w["tip_mm"] - w["tip_off_mm"], 3.5, 4.5)


def act_s8(w, d):
    w["record_s"] = d["record_set_s"]


def check_s8(w, d, look):
    added = min(60.0, max(0.0, w["added_ul"]))
    mix = min(1.0, max(0.0, 1.0 - (w["tip_mm"] - 7.0) / 6.0))
    stay = min(1.0, max(0.0, w["tip_mm"] / 1.5))
    rest = min(1.0e6, max(0.0, w["ca_rest_nm"]))
    dose = mix * added / 12.5
    timed = 1.0 - math.exp(-max(0.0, w["record_s"]) / 8.0)
    readings = []
    for rise in (0.0, 1900.0 * 1.05 * dose / (dose + 0.05) * timed):
        ca = rest + rise
        bound = 0.01 + 0.99 * ca / (ca + 345.0)
        light = max(0.0, w["dye_light"]) * stay * bound + max(0.0, w["bg_light"]) * 50.0 / (50.0 + added)
        raw = w["camera_bias"] + d["exposure_s"] * max(0.0, w["led_frac"]) * light
        readings.append(min(65535.0, max(0.0, raw)))
    base = max(1.0, d["baseline_counts"])
    look("vehicle wells, dF/F0", (readings[0] - d["dark_counts"]) / base - 1.0, -0.2, 0.2)
    look("ionomycin control wells, peak dF/F0", (readings[1] - d["dark_counts"]) / base - 1.0, 1.5, 4.0)
    look("brightest control well, raw counts", readings[1], 0.0, 60000.0)
    look("length of the recorded trace from frame times, s", w["record_s"], 100.0, 140.0, stops=False)


def result(w, d, effect):
    added = min(60.0, max(0.0, w["added_ul"]))
    mix = min(1.0, max(0.0, 1.0 - (w["tip_mm"] - 7.0) / 6.0))
    stay = min(1.0, max(0.0, w["tip_mm"] / 1.5))
    stock_nm = min(1.0e4, max(0.0, w["stock_mm"])) * 1.0e6
    moved_ul = min(1.0e6, max(0.0, w["transferred_nl"])) / 1000.0
    buffer_ul = min(1.0e6, max(0.0, w["diluent_ul"]))
    plate_nm = stock_nm * moved_ul / max(1.0e-6, buffer_ul + moved_ul)
    plate_nm = plate_nm * min(1.0, max(0.0, w["comp_in_solution"]))
    final_nm = plate_nm * mix * added / (50.0 + added)
    occupied = final_nm / (final_nm + 100.0)
    t = (w["stage_c"] - 37.0) / 9.0
    timed = 1.0 - math.exp(-max(0.0, w["record_s"]) / 8.0)
    healthy = min(1.0, max(0.0, w["monolayer"]))
    receptor = min(3.0, max(0.0, w["receptor_frac"]))
    rise = 900.0 * effect * occupied * receptor * healthy * math.exp(-t * t) * timed
    rest = min(1.0e6, max(0.0, w["ca_rest_nm"]))
    base = max(1.0, d["baseline_counts"])
    ratios = []
    for extra in (rise, 0.0):
        ca = rest + extra
        bound = 0.01 + 0.99 * ca / (ca + 345.0)
        light = max(0.0, w["dye_light"]) * stay * bound + max(0.0, w["bg_light"]) * 50.0 / (50.0 + added)
        raw = w["camera_bias"] + d["exposure_s"] * max(0.0, w["led_frac"]) * light
        counts = min(65535.0, max(0.0, raw)) - d["dark_counts"]
        ratios.append(counts / base - 1.0)
    return ratios[0] - ratios[1]


FLAT = 0.7
