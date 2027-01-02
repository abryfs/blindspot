NAME = "BCA protein assay"
SUMMARY = "Lysates from treated and untreated cultures are diluted, reacted with BCA reagent next to a BSA dilution series, and read at 562 nm in a single-beam spectrophotometer. A straight line fitted to the standards turns absorbance into protein concentration. The result is the treated lysate minus the untreated lysate, in mg/ml."
STEPS = [
    {"id": "s1", "does": "Warm up the spectrophotometer, set 562 nm, store the dark signal and the air reference, and check the wavelength and a neutral filter"},
    {"id": "s2", "does": "Dilute the BSA stock into standards of 0.25, 0.5, 1.0 and 1.5 mg/ml, with diluent alone as the zero"},
    {"id": "s3", "does": "Spin the treated and untreated lysates clear and dilute each one in five with buffer"},
    {"id": "s4", "does": "Mix reagent A and reagent B fifty to one to make the working reagent"},
    {"id": "s5", "does": "Pipette 50 ul of each standard and sample into tubes and add 1 ml of working reagent"},
    {"id": "s6", "does": "Put the capped tubes in the 37 C water bath and start the timer"},
    {"id": "s7", "does": "Take the tubes out after 30 minutes and let them cool on the bench"},
    {"id": "s8", "does": "Zero the spectrophotometer on the blank tube, read the standards and fit the standard curve"},
    {"id": "s9", "does": "Read the untreated and treated samples and calculate the difference in protein concentration from the curve"}
]


def start():
    w = {
        "lamp_counts": 50000.0,
        "dark_counts": 200.0,
        "wavelength_off_nm": 0.0,
        "stray_frac": 0.0005,
        "bsa_stock_mg_ml": 2.0,
        "stock_pipette_gain": 1.0,
        "diluent_pipette_gain": 1.0,
        "std1_mg_ml": 0.0,
        "std2_mg_ml": 0.0,
        "std3_mg_ml": 0.0,
        "std4_mg_ml": 0.0,
        "spin_drive_gain": 1.0,
        "debris_a": 0.0,
        "treated_lysate_ul": 0.0,
        "control_lysate_ul": 0.0,
        "treated_buffer_ul": 0.0,
        "control_buffer_ul": 0.0,
        "dtt_mm": 0.0,
        "reagent_a_ml": 0.0,
        "reagent_b_ml": 0.0,
        "reagent_a_activity": 1.0,
        "reagent_b_copper": 1.0,
        "std_ul": 0.0,
        "treated_ul": 0.0,
        "control_ul": 0.0,
        "reagent_ml": 0.0,
        "bath_c": 22.0,
        "bath_probe_off_c": 0.0,
        "bath_contact": 1.0,
        "room_c": 22.0,
        "incubation_min": 0.0,
        "cooling_min": 0.0,
        "tube_c": 22.0,
        "path_cm": 1.0,
        "blank_cuvette_haze_a": 0.0,
        "std_cuvette_haze_a": 0.0,
        "sample_lag_min": 0.0,
        "treated_cuvette_haze_a": 0.0,
        "control_cuvette_haze_a": 0.0
    }
    d = {
        "set_nm": 562.0,
        "dark_stored": 0.0,
        "air_counts": 1.0,
        "std1_label": 0.25,
        "std2_label": 0.5,
        "std3_label": 1.0,
        "std4_label": 1.5,
        "stock_label_mg_ml": 2.0,
        "std_total_ul": 400.0,
        "set_spin_g": 14000.0,
        "set_lysate_ul": 40.0,
        "set_buffer_ul": 160.0,
        "dilution_entered": 5.0,
        "set_a_ml": 50.0,
        "set_b_ml": 1.0,
        "set_load_ul": 50.0,
        "set_reagent_ml": 1.0,
        "set_bath_c": 37.0,
        "set_incubation_min": 30.0,
        "set_cooling_min": 10.0,
        "planned_lag_min": 5.0,
        "colour_extent": 0.0,
        "blank_counts": 1.0,
        "a_std1": 0.0,
        "a_std2": 0.0,
        "a_std3": 0.0,
        "a_std4": 0.0,
        "slope": 0.0,
        "intercept": 0.0,
        "r2": 0.0,
        "a_control": 0.0
    }
    return w, d


OWNS = {
    "s1": ["lamp_counts", "dark_counts", "wavelength_off_nm", "stray_frac"],
    "s2": ["bsa_stock_mg_ml", "stock_pipette_gain", "diluent_pipette_gain", "std1_mg_ml", "std2_mg_ml", "std3_mg_ml", "std4_mg_ml"],
    "s3": ["spin_drive_gain", "debris_a", "treated_lysate_ul", "control_lysate_ul", "treated_buffer_ul", "control_buffer_ul", "dtt_mm"],
    "s4": ["reagent_a_ml", "reagent_b_ml", "reagent_a_activity", "reagent_b_copper"],
    "s5": ["std_ul", "treated_ul", "control_ul", "reagent_ml"],
    "s6": ["bath_c", "bath_probe_off_c", "bath_contact", "room_c"],
    "s7": ["incubation_min", "cooling_min", "tube_c"],
    "s8": ["path_cm", "blank_cuvette_haze_a", "std_cuvette_haze_a"],
    "s9": ["sample_lag_min", "treated_cuvette_haze_a", "control_cuvette_haze_a"]
}

TYPICAL = {
    "lamp_counts": 300.0,
    "dark_counts": 10.0,
    "wavelength_off_nm": 0.5,
    "stray_frac": 0.0003,
    "bsa_stock_mg_ml": 0.04,
    "stock_pipette_gain": 0.01,
    "diluent_pipette_gain": 0.01,
    "std1_mg_ml": 0.006,
    "std2_mg_ml": 0.01,
    "std3_mg_ml": 0.02,
    "std4_mg_ml": 0.03,
    "spin_drive_gain": 0.01,
    "debris_a": 0.005,
    "treated_lysate_ul": 0.6,
    "control_lysate_ul": 0.6,
    "treated_buffer_ul": 2.0,
    "control_buffer_ul": 2.0,
    "dtt_mm": 0.05,
    "reagent_a_ml": 0.5,
    "reagent_b_ml": 0.02,
    "reagent_a_activity": 0.03,
    "reagent_b_copper": 0.03,
    "std_ul": 0.7,
    "treated_ul": 0.7,
    "control_ul": 0.7,
    "reagent_ml": 0.01,
    "bath_c": 0.5,
    "bath_probe_off_c": 0.3,
    "bath_contact": 0.03,
    "room_c": 1.5,
    "incubation_min": 0.5,
    "cooling_min": 1.0,
    "tube_c": 1.0,
    "path_cm": 0.005,
    "blank_cuvette_haze_a": 0.004,
    "std_cuvette_haze_a": 0.004,
    "sample_lag_min": 2.0,
    "treated_cuvette_haze_a": 0.004,
    "control_cuvette_haze_a": 0.004
}

DRIFTS = ["lamp_counts", "dark_counts", "wavelength_off_nm", "stray_frac", "bath_c", "bath_probe_off_c", "bath_contact", "room_c", "tube_c"]

LIMITS = {
    "lamp_counts": [0.0, 65000.0],
    "dark_counts": [0.0, 5000.0],
    "wavelength_off_nm": [-200.0, 200.0],
    "stray_frac": [0.0, 1.0],
    "bsa_stock_mg_ml": [0.0, 50.0],
    "stock_pipette_gain": [0.0, 2.0],
    "diluent_pipette_gain": [0.0, 2.0],
    "std1_mg_ml": [0.0, 50.0],
    "std2_mg_ml": [0.0, 50.0],
    "std3_mg_ml": [0.0, 50.0],
    "std4_mg_ml": [0.0, 50.0],
    "spin_drive_gain": [0.0, 1.2],
    "debris_a": [0.0, 3.0],
    "treated_lysate_ul": [0.0, 200.0],
    "control_lysate_ul": [0.0, 200.0],
    "treated_buffer_ul": [0.0, 1000.0],
    "control_buffer_ul": [0.0, 1000.0],
    "dtt_mm": [0.0, 100.0],
    "reagent_a_ml": [0.0, 100.0],
    "reagent_b_ml": [0.0, 50.0],
    "reagent_a_activity": [0.0, 1.2],
    "reagent_b_copper": [0.0, 2.0],
    "std_ul": [0.0, 200.0],
    "treated_ul": [0.0, 200.0],
    "control_ul": [0.0, 200.0],
    "reagent_ml": [0.0, 2.0],
    "bath_c": [5.0, 100.0],
    "bath_probe_off_c": [-60.0, 60.0],
    "bath_contact": [0.0, 1.0],
    "room_c": [5.0, 45.0],
    "incubation_min": [0.0, 1440.0],
    "cooling_min": [0.0, 1440.0],
    "tube_c": [0.0, 100.0],
    "path_cm": [0.0, 1.2],
    "blank_cuvette_haze_a": [0.0, 3.0],
    "std_cuvette_haze_a": [0.0, 3.0],
    "sample_lag_min": [0.0, 1440.0],
    "treated_cuvette_haze_a": [0.0, 3.0],
    "control_cuvette_haze_a": [0.0, 3.0]
}


def act_s1(w, d):
    d["dark_stored"] = min(65535.0, w["dark_counts"])
    lit = min(65535.0, w["lamp_counts"] * (1.0 + w["stray_frac"]) + w["dark_counts"])
    d["air_counts"] = max(1.0, lit - d["dark_stored"])


def check_s1(w, d, look):
    look("lamp energy at 562 nm, counts", min(65535.0, w["lamp_counts"] + w["dark_counts"]), 25000.0, 62000.0)
    look("holmium peak position, nm", 536.4 - w["wavelength_off_nm"], 535.4, 537.4)
    seen = min(65535.0, w["lamp_counts"] * (10.0 ** -0.5 + w["stray_frac"]) + w["dark_counts"])
    ratio = (seen - d["dark_stored"]) / max(1.0, d["air_counts"])
    look("neutral filter of 0.500, absorbance", round(-math.log10(min(10.0, max(10.0 ** -3.5, ratio))), 3), 0.49, 0.51)


def act_s2(w, d):
    for n in ("1", "2", "3", "4"):
        stock_set = d["std_total_ul"] * d["std" + n + "_label"] / max(1e-9, d["stock_label_mg_ml"])
        stock_ul = max(0.0, stock_set * w["stock_pipette_gain"])
        diluent_ul = max(0.0, (d["std_total_ul"] - stock_set) * w["diluent_pipette_gain"])
        w["std" + n + "_mg_ml"] = max(0.0, w["bsa_stock_mg_ml"]) * stock_ul / max(1e-9, stock_ul + diluent_ul)


def check_s2(w, d, look):
    stock_set = d["std_total_ul"] * d["std4_label"] / max(1e-9, d["stock_label_mg_ml"])
    level = stock_set * w["stock_pipette_gain"] + (d["std_total_ul"] - stock_set) * w["diluent_pipette_gain"]
    look("level in the top standard tube by eye, ul", level, 320.0, 480.0, stops=False)


def act_s3(w, d):
    spin = d["set_spin_g"] * w["spin_drive_gain"]
    w["debris_a"] = 0.5 * math.exp(-min(50.0, max(0.0, spin / 3000.0)))
    w["treated_lysate_ul"] = d["set_lysate_ul"]
    w["control_lysate_ul"] = d["set_lysate_ul"]
    w["treated_buffer_ul"] = d["set_buffer_ul"]
    w["control_buffer_ul"] = d["set_buffer_ul"]


def check_s3(w, d, look):
    look("centrifuge display from the rotor tachometer, g", d["set_spin_g"] * w["spin_drive_gain"], 13000.0, 15000.0)
    look("level in the diluted treated tube by eye, ul", w["treated_lysate_ul"] + w["treated_buffer_ul"], 150.0, 250.0, stops=False)
    look("level in the diluted untreated tube by eye, ul", w["control_lysate_ul"] + w["control_buffer_ul"], 150.0, 250.0, stops=False)


def act_s4(w, d):
    w["reagent_a_ml"] = d["set_a_ml"]
    w["reagent_b_ml"] = d["set_b_ml"]


def check_s4(w, d, look):
    look("working reagent volume on the cylinder scale, ml", w["reagent_a_ml"] + w["reagent_b_ml"], 48.0, 54.0)


def act_s5(w, d):
    w["std_ul"] = d["set_load_ul"]
    w["treated_ul"] = d["set_load_ul"]
    w["control_ul"] = d["set_load_ul"]
    w["reagent_ml"] = d["set_reagent_ml"]


def check_s5(w, d, look):
    look("liquid level across the rack by eye, ml", w["reagent_ml"] + w["std_ul"] / 1000.0, 0.85, 1.25)


def act_s6(w, d):
    w["bath_c"] = min(100.0, max(5.0, d["set_bath_c"] - w["bath_probe_off_c"]))


def check_s6(w, d, look):
    look("water bath display at the start, C", w["bath_c"] + w["bath_probe_off_c"], 36.0, 38.0)
    look("glass thermometer in the bath, C", w["bath_c"], 35.5, 38.5, stops=False)


def act_s7(w, d):
    w["incubation_min"] = d["set_incubation_min"]
    w["cooling_min"] = d["set_cooling_min"]
    hot = w["room_c"] + (w["bath_c"] - w["room_c"]) * w["bath_contact"]
    rate = 0.035 * 2.0 ** min(20.0, max(-20.0, (hot - 37.0) / 8.0))
    d["colour_extent"] = 1.0 - math.exp(-min(50.0, max(0.0, rate * w["incubation_min"])))
    left = math.exp(-min(50.0, max(0.0, w["cooling_min"] / 4.0)))
    w["tube_c"] = w["room_c"] + (hot - w["room_c"]) * left


def check_s7(w, d, look):
    look("water bath display at the end, C", w["bath_c"] + w["bath_probe_off_c"], 36.0, 38.0)
    look("incubation time on the bench timer, min", w["incubation_min"], 28.0, 32.0)


def act_s8(w, d):
    shift = min(1000.0, max(-1000.0, d["set_nm"] + w["wavelength_off_nm"] - 562.0))
    band = math.exp(-0.5 * (shift / 40.0) ** 2)
    made = max(1e-9, w["reagent_a_ml"] + w["reagent_b_ml"])
    bca = max(0.0, w["reagent_a_ml"] / made * 1.02 * w["reagent_a_activity"])
    copper = max(0.0, w["reagent_b_ml"] / made * 51.0 * w["reagent_b_copper"])
    growth = d["colour_extent"] / (1.0 - math.exp(-1.05))
    blank_a = 0.08 * w["path_cm"] + w["blank_cuvette_haze_a"]
    seen = w["lamp_counts"] * (10.0 ** -min(10.0, max(-5.0, blank_a)) + w["stray_frac"]) + w["dark_counts"]
    d["blank_counts"] = max(1.0, min(65535.0, seen) - d["dark_stored"])
    volume = max(1e-9, w["reagent_ml"] + w["std_ul"] / 1000.0)
    ceiling = max(1e-6, 6.0 * copper * 1.05 * w["reagent_ml"] / volume)
    xs = [0.0]
    ys = [0.0]
    for n in ("1", "2", "3", "4"):
        dye = w["std" + n + "_mg_ml"] * w["std_ul"] / 50.0 * 1.05 / volume * bca * growth
        colour = ceiling * (1.0 - math.exp(-min(50.0, max(0.0, dye / ceiling))))
        total = (colour * band + 0.08) * w["path_cm"] + w["std_cuvette_haze_a"]
        seen = w["lamp_counts"] * (10.0 ** -min(10.0, max(-5.0, total)) + w["stray_frac"]) + w["dark_counts"]
        ratio = (min(65535.0, seen) - d["dark_stored"]) / d["blank_counts"]
        d["a_std" + n] = round(-math.log10(min(10.0, max(10.0 ** -3.5, ratio))), 3)
        xs.append(d["std" + n + "_label"])
        ys.append(d["a_std" + n])
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    sxx = sum((x - mx) * (x - mx) for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    syy = sum((y - my) * (y - my) for y in ys)
    d["slope"] = sxy / max(1e-9, sxx)
    d["intercept"] = my - d["slope"] * mx
    d["r2"] = sxy * sxy / (sxx * syy) if sxx * syy > 1e-12 else 0.0


def check_s8(w, d, look):
    ratio = d["blank_counts"] / max(1.0, d["air_counts"])
    look("blank against air, absorbance", round(-math.log10(min(10.0, max(10.0 ** -3.5, ratio))), 3), 0.03, 0.2)
    look("top standard, absorbance", d["a_std4"], 1.0, 1.7)
    look("standard curve R squared", d["r2"], 0.99, 1.0001)
    look("standard curve slope, absorbance per mg/ml", d["slope"], 0.7, 1.1, stops=False)


def act_s9(w, d):
    w["sample_lag_min"] = d["planned_lag_min"]
    shift = min(1000.0, max(-1000.0, d["set_nm"] + w["wavelength_off_nm"] - 562.0))
    band = math.exp(-0.5 * (shift / 40.0) ** 2)
    made = max(1e-9, w["reagent_a_ml"] + w["reagent_b_ml"])
    bca = max(0.0, w["reagent_a_ml"] / made * 1.02 * w["reagent_a_activity"])
    copper = max(0.0, w["reagent_b_ml"] / made * 51.0 * w["reagent_b_copper"])
    rate = 0.035 * 2.0 ** min(20.0, max(-20.0, (w["tube_c"] - 37.0) / 8.0))
    extent = 1.0 - (1.0 - d["colour_extent"]) * math.exp(-min(50.0, max(0.0, rate * w["sample_lag_min"])))
    growth = extent / (1.0 - math.exp(-1.05))
    volume = max(1e-9, w["reagent_ml"] + w["control_ul"] / 1000.0)
    ceiling = max(1e-6, 6.0 * copper * 1.05 * w["reagent_ml"] / volume)
    protein = 3.0 * w["control_lysate_ul"] / max(1e-9, w["control_lysate_ul"] + w["control_buffer_ul"])
    dye = (protein + 0.1 * w["dtt_mm"]) * w["control_ul"] / 50.0 * 1.05 / volume * bca * growth
    colour = ceiling * (1.0 - math.exp(-min(50.0, max(0.0, dye / ceiling))))
    haze = w["debris_a"] * w["control_ul"] / 50.0 * 1.05 / volume
    total = (colour * band + 0.08 + haze) * w["path_cm"] + w["control_cuvette_haze_a"]
    seen = w["lamp_counts"] * (10.0 ** -min(10.0, max(-5.0, total)) + w["stray_frac"]) + w["dark_counts"]
    ratio = (min(65535.0, seen) - d["dark_stored"]) / max(1.0, d["blank_counts"])
    d["a_control"] = round(-math.log10(min(10.0, max(10.0 ** -3.5, ratio))), 3)


def check_s9(w, d, look):
    blank_a = 0.08 * w["path_cm"] + w["blank_cuvette_haze_a"]
    seen = w["lamp_counts"] * (10.0 ** -min(10.0, max(-5.0, blank_a)) + w["stray_frac"]) + w["dark_counts"]
    ratio = (min(65535.0, seen) - d["dark_stored"]) / max(1.0, d["blank_counts"])
    look("blank read again after the samples, absorbance", round(-math.log10(min(10.0, max(10.0 ** -3.5, ratio))), 3), -0.02, 0.02)
    look("untreated sample, absorbance", d["a_control"], 0.1, 1.3)
    look("time from standards to samples in the run log, min", w["sample_lag_min"], 0.0, 15.0, stops=False)


def result(w, d, effect):
    shift = min(1000.0, max(-1000.0, d["set_nm"] + w["wavelength_off_nm"] - 562.0))
    band = math.exp(-0.5 * (shift / 40.0) ** 2)
    made = max(1e-9, w["reagent_a_ml"] + w["reagent_b_ml"])
    bca = max(0.0, w["reagent_a_ml"] / made * 1.02 * w["reagent_a_activity"])
    copper = max(0.0, w["reagent_b_ml"] / made * 51.0 * w["reagent_b_copper"])
    rate = 0.035 * 2.0 ** min(20.0, max(-20.0, (w["tube_c"] - 37.0) / 8.0))
    extent = 1.0 - (1.0 - d["colour_extent"]) * math.exp(-min(50.0, max(0.0, rate * w["sample_lag_min"])))
    growth = extent / (1.0 - math.exp(-1.05))
    volume = max(1e-9, w["reagent_ml"] + w["treated_ul"] / 1000.0)
    ceiling = max(1e-6, 6.0 * copper * 1.05 * w["reagent_ml"] / volume)
    protein = 3.0 * (1.0 + effect) * w["treated_lysate_ul"] / max(1e-9, w["treated_lysate_ul"] + w["treated_buffer_ul"])
    dye = (protein + 0.1 * w["dtt_mm"]) * w["treated_ul"] / 50.0 * 1.05 / volume * bca * growth
    colour = ceiling * (1.0 - math.exp(-min(50.0, max(0.0, dye / ceiling))))
    haze = w["debris_a"] * w["treated_ul"] / 50.0 * 1.05 / volume
    total = (colour * band + 0.08 + haze) * w["path_cm"] + w["treated_cuvette_haze_a"]
    seen = w["lamp_counts"] * (10.0 ** -min(10.0, max(-5.0, total)) + w["stray_frac"]) + w["dark_counts"]
    ratio = (min(65535.0, seen) - d["dark_stored"]) / max(1.0, d["blank_counts"])
    a_treated = round(-math.log10(min(10.0, max(10.0 ** -3.5, ratio))), 3)
    if abs(d["slope"]) < 0.01:
        return 0.0
    treated = (a_treated - d["intercept"]) / d["slope"] * d["dilution_entered"]
    control = (d["a_control"] - d["intercept"]) / d["slope"] * d["dilution_entered"]
    return treated - control


FLAT = 1.5
