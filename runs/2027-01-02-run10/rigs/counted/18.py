NAME = "Microplate Bradford assay"
SUMMARY = "Control and treated cell lysates are diluted, mixed with Coomassie reagent in a 96-well plate beside a BSA dilution series, and read at 595 nm in a filter plate reader. A straight line fitted to the standards turns absorbance into protein concentration. The result is the protein concentration of the treated lysate minus that of the control lysate, in mg/ml."
STEPS = [
    {"id": "s1", "does": "Take the Coomassie reagent from the fridge, let it warm on the bench for an hour and invert the bottle to mix"},
    {"id": "s2", "does": "Dilute the BSA stock to 1000 ug/ml and make a twofold dilution series in PBS, with a PBS blank"},
    {"id": "s3", "does": "Vortex the control and treated lysates and dilute each 1 to 5 in PBS"},
    {"id": "s4", "does": "Pipette 5 ul of each standard and each diluted lysate into the plate"},
    {"id": "s5", "does": "Add 250 ul of Coomassie reagent to every well with a multichannel pipette"},
    {"id": "s6", "does": "Shake the plate briefly and incubate for 10 minutes at room temperature"},
    {"id": "s7", "does": "Read the plate at 595 nm, fit the standard line and report the difference between treated and control"},
]


def start():
    w = {
        "room_c": 22.0,
        "reagent_c": 4.0,
        "dye_active": 1.0,
        "dye_suspended": 0.85,
        "bsa_stock_ug_ml": 2000.0,
        "p200_err": 0.0,
        "p1000_err": 0.0,
        "std_top_ug_ml": 0.0,
        "std_serial_frac": 0.0,
        "control_dil_frac": 0.0,
        "treated_dil_frac": 0.0,
        "lysate_detergent_pct": 0.1,
        "treated_homog": 1.0,
        "p10_err_ul": 0.0,
        "std_well_ul": 0.0,
        "control_well_ul": 0.0,
        "treated_well_ul": 0.0,
        "cross_frac": 0.0,
        "mc_err_ul": 0.0,
        "std_reagent_ul": 0.0,
        "sample_reagent_ul": 0.0,
        "treated_bubble_frac": 0.0,
        "shake_mix_frac": 0.0,
        "incub_min": 0.0,
        "sample_lag_min": 0.5,
        "plate_c": 22.0,
        "wl_off_nm": 0.0,
        "lamp_rel": 1.0,
        "stray_frac": 0.0005,
        "dark_counts": 100.0,
        "plate_bottom_abs": 0.04,
        "carrier_off_mm": 0.0,
        "read_delay_min": 0.0,
    }
    d = {
        "warm_min": 60.0,
        "stock_label_ug_ml": 2000.0,
        "top_set_ug_ml": 1000.0,
        "serial_set_ul": 200.0,
        "lysate_set_ul": 100.0,
        "pbs_set_ul": 400.0,
        "dilution_entered": 5.0,
        "well_set_ul": 5.0,
        "reagent_set_ul": 250.0,
        "incub_set_min": 10.0,
        "delay_plan_min": 3.0,
        "dye_rel": 0.0,
        "std_dev": 0.0,
        "sample_dev": 0.0,
        "dark_stored": 0.0,
        "air_counts": 0.0,
        "blank_abs": 0.0,
        "top_abs": 0.0,
        "control_abs": 0.0,
        "slope": 0.0,
        "intercept": 0.0,
        "r2": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["room_c", "reagent_c", "dye_active", "dye_suspended"],
    "s2": ["bsa_stock_ug_ml", "p200_err", "p1000_err", "std_top_ug_ml", "std_serial_frac"],
    "s3": ["control_dil_frac", "treated_dil_frac", "lysate_detergent_pct", "treated_homog"],
    "s4": ["p10_err_ul", "std_well_ul", "control_well_ul", "treated_well_ul", "cross_frac"],
    "s5": ["mc_err_ul", "std_reagent_ul", "sample_reagent_ul", "treated_bubble_frac"],
    "s6": ["shake_mix_frac", "incub_min", "sample_lag_min", "plate_c"],
    "s7": ["wl_off_nm", "lamp_rel", "stray_frac", "dark_counts", "plate_bottom_abs", "carrier_off_mm", "read_delay_min"],
}

TYPICAL = {
    "room_c": 1.0,
    "reagent_c": 1.5,
    "dye_active": 0.03,
    "dye_suspended": 0.03,
    "bsa_stock_ug_ml": 40.0,
    "p200_err": 0.01,
    "p1000_err": 0.01,
    "std_top_ug_ml": 15.0,
    "std_serial_frac": 0.007,
    "control_dil_frac": 0.004,
    "treated_dil_frac": 0.004,
    "lysate_detergent_pct": 0.02,
    "treated_homog": 0.02,
    "p10_err_ul": 0.1,
    "std_well_ul": 0.15,
    "control_well_ul": 0.15,
    "treated_well_ul": 0.15,
    "cross_frac": 0.01,
    "mc_err_ul": 3.0,
    "std_reagent_ul": 4.0,
    "sample_reagent_ul": 4.0,
    "treated_bubble_frac": 0.01,
    "shake_mix_frac": 0.02,
    "incub_min": 1.0,
    "sample_lag_min": 0.3,
    "plate_c": 1.0,
    "wl_off_nm": 1.0,
    "lamp_rel": 0.05,
    "stray_frac": 0.0003,
    "dark_counts": 10.0,
    "plate_bottom_abs": 0.004,
    "carrier_off_mm": 0.2,
    "read_delay_min": 1.0,
}

DRIFTS = ["room_c", "reagent_c", "dye_suspended", "treated_bubble_frac", "plate_c", "lamp_rel", "dark_counts"]

LIMITS = {
    "room_c": [5.0, 45.0],
    "reagent_c": [0.0, 45.0],
    "dye_active": [0.0, 1.0],
    "dye_suspended": [0.0, 1.0],
    "bsa_stock_ug_ml": [0.0, 10000.0],
    "p200_err": [-1.0, 1.0],
    "p1000_err": [-1.0, 1.0],
    "std_top_ug_ml": [0.0, 10000.0],
    "std_serial_frac": [0.0, 1.0],
    "control_dil_frac": [0.0, 1.0],
    "treated_dil_frac": [0.0, 1.0],
    "lysate_detergent_pct": [0.0, 10.0],
    "treated_homog": [0.0, 1.0],
    "p10_err_ul": [-5.0, 5.0],
    "std_well_ul": [0.0, 10.0],
    "control_well_ul": [0.0, 10.0],
    "treated_well_ul": [0.0, 10.0],
    "cross_frac": [0.0, 1.0],
    "mc_err_ul": [-250.0, 50.0],
    "std_reagent_ul": [0.0, 350.0],
    "sample_reagent_ul": [0.0, 350.0],
    "treated_bubble_frac": [0.0, 1.0],
    "shake_mix_frac": [0.0, 1.0],
    "incub_min": [0.0, 1440.0],
    "sample_lag_min": [0.0, 60.0],
    "plate_c": [0.0, 45.0],
    "wl_off_nm": [-195.0, 200.0],
    "lamp_rel": [0.0, 2.0],
    "stray_frac": [0.0, 1.0],
    "dark_counts": [0.0, 20000.0],
    "plate_bottom_abs": [0.0, 4.0],
    "carrier_off_mm": [-9.0, 9.0],
    "read_delay_min": [0.0, 1440.0],
}


def _clip(x, low, high):
    return max(low, min(high, x))


def _well_abs(w, d, conc, ul, reagent_ul, detergent_pct, developed):
    vol = _clip(ul, 0.0, 1000.0)
    dye = _clip(d["dye_rel"], 0.0, 10.0) * _clip(reagent_ul, 0.0, 1000.0) / 250.0
    protein_ug = _clip(conc, 0.0, 1.0e6) * vol / 1000.0
    detergent = _clip(detergent_pct, 0.0, 100.0) * vol / 5.0
    bound = 2.5 * dye * protein_ug / (protein_ug + 12.0 * dye + 1.0e-9)
    bound = bound * developed / (1.0 + detergent / 0.5)
    bound = bound * math.exp(-_clip(w["read_delay_min"], 0.0, 10000.0) / 400.0)
    off = _clip(w["wl_off_nm"], -200.0, 200.0)
    bound_band = math.exp(-((off / 50.0) ** 2))
    free_band = math.exp(-off / 80.0)
    return bound * bound_band + (0.45 * dye + detergent) * free_band


def _reader_abs(w, d, true_abs, bubble):
    total = _clip(true_abs + max(0.0, w["plate_bottom_abs"]), 0.0, 30.0)
    passed = 10.0 ** (-total)
    passed = passed * (1.0 - 0.6 * _clip(bubble, 0.0, 1.0))
    passed = passed * (1.0 - _clip((abs(w["carrier_off_mm"]) - 1.0) / 3.0, 0.0, 1.0))
    light = _clip(w["lamp_rel"], 0.0, 100.0) * (passed + _clip(w["stray_frac"], 0.0, 1.0))
    counts = _clip(100000.0 * light + w["dark_counts"], 0.0, 250000.0)
    signal = max(1.0, counts - d["dark_stored"])
    reference = max(1.0, d["air_counts"] - d["dark_stored"])
    return -math.log10(signal / reference)


def act_s1(w, d):
    gap = (w["room_c"] - w["reagent_c"]) * math.exp(-max(0.0, d["warm_min"]) / 25.0)
    w["reagent_c"] = w["room_c"] - gap
    w["dye_suspended"] = 1.0


def check_s1(w, d, look):
    look("wall thermometer in the lab, C", w["room_c"], 18.0, 26.0)


def act_s2(w, d):
    share = d["top_set_ug_ml"] / max(1.0, d["stock_label_ug_ml"])
    w["std_top_ug_ml"] = max(0.0, w["bsa_stock_ug_ml"]) * share
    moved = max(0.0, d["serial_set_ul"] * (1.0 + w["p200_err"]))
    pbs = max(0.0, d["serial_set_ul"] * (1.0 + w["p1000_err"]))
    w["std_serial_frac"] = moved / max(1.0e-9, moved + pbs)


def act_s3(w, d):
    lysate = max(0.0, d["lysate_set_ul"] * (1.0 + w["p200_err"]))
    pbs = max(0.0, d["pbs_set_ul"] * (1.0 + w["p1000_err"]))
    frac = lysate / max(1.0e-9, lysate + pbs)
    w["control_dil_frac"] = frac
    w["treated_dil_frac"] = frac


def act_s4(w, d):
    ul = _clip(d["well_set_ul"] + w["p10_err_ul"], 0.0, 10.0)
    w["std_well_ul"] = ul
    w["control_well_ul"] = ul
    w["treated_well_ul"] = ul


def act_s5(w, d):
    ul = _clip(d["reagent_set_ul"] + w["mc_err_ul"], 0.0, 350.0)
    w["std_reagent_ul"] = ul
    w["sample_reagent_ul"] = ul
    d["dye_rel"] = _clip(w["dye_active"], 0.0, 10.0) * _clip(w["dye_suspended"], 0.0, 1.0)


def check_s5(w, d, look):
    look("fill level of the standard wells by eye, ul", w["std_reagent_ul"] + w["std_well_ul"], 180.0, 330.0)
    look("fill level of the sample wells by eye, ul", w["sample_reagent_ul"] + w["treated_well_ul"], 180.0, 330.0)
    look("share of the treated wells covered by bubbles, by eye", w["treated_bubble_frac"], 0.0, 0.15)


def act_s6(w, d):
    w["shake_mix_frac"] = 1.0
    w["incub_min"] = d["incub_set_min"]
    minutes = _clip(w["incub_min"], 0.0, 10000.0)
    w["plate_c"] = w["room_c"] + (w["reagent_c"] - w["room_c"]) * math.exp(-minutes / 15.0)
    mean_c = _clip((w["reagent_c"] + w["plate_c"]) / 2.0, -10.0, 100.0)
    rate = 0.8 * 2.0 ** ((mean_c - 22.0) / 10.0)
    mixed = _clip(w["shake_mix_frac"], 0.0, 1.0)
    sample_minutes = _clip(minutes - w["sample_lag_min"], 0.0, 10000.0)
    d["std_dev"] = mixed * (1.0 - math.exp(-rate * minutes))
    d["sample_dev"] = mixed * (1.0 - math.exp(-rate * sample_minutes))


def check_s6(w, d, look):
    look("bench timer at the end of the incubation, min", w["incub_min"], 5.0, 20.0)


def act_s7(w, d):
    w["read_delay_min"] = d["delay_plan_min"]
    d["dark_stored"] = _clip(w["dark_counts"], 0.0, 250000.0)
    air = 100000.0 * _clip(w["lamp_rel"], 0.0, 100.0) * (1.0 + _clip(w["stray_frac"], 0.0, 1.0))
    d["air_counts"] = _clip(air + w["dark_counts"], 0.0, 250000.0)
    step = _clip(w["std_serial_frac"], 0.0, 1.0)
    nominal = [0.0]
    actual = [0.0]
    for k in range(5):
        nominal.append(d["top_set_ug_ml"] * 0.5 ** k)
        actual.append(w["std_top_ug_ml"] * step ** k)
    read = []
    for conc in actual:
        a = _well_abs(w, d, conc, w["std_well_ul"], w["std_reagent_ul"], 0.0, d["std_dev"])
        read.append(_reader_abs(w, d, a, 0.0))
    n = float(len(read))
    mx = sum(nominal) / n
    my = sum(read) / n
    sxx = sum((x - mx) ** 2 for x in nominal)
    syy = sum((y - my) ** 2 for y in read)
    sxy = sum((x - mx) * (y - my) for x, y in zip(nominal, read))
    d["slope"] = sxy / max(1.0e-9, sxx)
    d["intercept"] = my - d["slope"] * mx
    d["r2"] = sxy * sxy / (sxx * syy) if sxx * syy > 1.0e-9 else 0.0
    d["blank_abs"] = read[0]
    d["top_abs"] = read[1]
    frac = _clip(w["control_dil_frac"], 0.0, 1.0)
    control = _well_abs(w, d, 2000.0 * frac, w["control_well_ul"], w["sample_reagent_ul"],
                        w["lysate_detergent_pct"] * frac, d["sample_dev"])
    d["control_abs"] = _reader_abs(w, d, control, 0.0)


def check_s7(w, d, look):
    look("reader lamp self-test, air counts", d["air_counts"], 40000.0, 180000.0)
    look("blank well absorbance at 595 nm", d["blank_abs"], 0.3, 0.65)
    look("top standard minus blank, absorbance", d["top_abs"] - d["blank_abs"], 0.5, 1.1)
    look("R squared of the standard line", d["r2"], 0.98, 1.0001)
    conc = (d["control_abs"] - d["intercept"]) / d["slope"] if d["slope"] > 1.0e-5 else 0.0
    look("diluted control lysate read from the line, ug/ml", conc, 62.5, 1000.0)
    look("slope of the standard line, absorbance per ug/ml", d["slope"], 0.0005, 0.0011, stops=False)


def result(w, d, effect):
    if d["slope"] <= 1.0e-5:
        return 0.0
    frac = _clip(w["treated_dil_frac"], 0.0, 1.0)
    control_frac = _clip(w["control_dil_frac"], 0.0, 1.0)
    cross = _clip(w["cross_frac"], 0.0, 1.0)
    treated = 2000.0 * (1.0 + effect) * _clip(w["treated_homog"], 0.0, 1.0) * frac
    conc = (1.0 - cross) * treated + cross * 2000.0 * control_frac
    true_abs = _well_abs(w, d, conc, w["treated_well_ul"], w["sample_reagent_ul"],
                         w["lysate_detergent_pct"] * frac, d["sample_dev"])
    treated_abs = _reader_abs(w, d, true_abs, w["treated_bubble_frac"])
    return (treated_abs - d["control_abs"]) / d["slope"] * d["dilution_entered"] / 1000.0


FLAT = 1.0
