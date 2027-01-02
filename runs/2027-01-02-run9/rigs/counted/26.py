NAME = "Plate-based dsDNA fluorescence quantification"
SUMMARY = "A liquid handler mixes DNA extracts with an intercalating dye in a 96-well plate alongside kit standards, and a plate reader measures the fluorescence. The software fits a straight line through the standards and reports the DNA concentration of the treated extract in ng/ul. A treatment that works gives an extract rich in DNA, and one that does not leaves it near background."
STEPS = [
    {"id": "s1", "does": "Warm up the plate reader lamp and bring the cold kit reagents to room temperature for 45 minutes"},
    {"id": "s2", "does": "Dilute the dye stock 1 in 200 in assay buffer by hand and pour it into the reagent trough"},
    {"id": "s3", "does": "Dispense 190 ul of working dye into every well with the liquid handler"},
    {"id": "s4", "does": "Transfer 10 ul of each kit DNA standard and of the blank into the standard wells"},
    {"id": "s5", "does": "Transfer 10 ul of each extract and of the control DNA into their wells"},
    {"id": "s6", "does": "Seal the plate, shake it to mix and spin it briefly to clear bubbles"},
    {"id": "s7", "does": "Hold the plate in the dark at room temperature for 5 minutes"},
    {"id": "s8", "does": "Read fluorescence at 485/530 nm, fit the standard line and report the extract concentration"},
]


def start():
    w = {
        "room_c": 22.0,
        "hvac_off_c": 0.0,
        "room_probe_off_c": 0.0,
        "lamp_aged_frac": 0.0,
        "lamp_output": 0.0,
        "reagent_c": 4.0,
        "manual_pip_gain": 1.0,
        "dye_stock_ul": 0.0,
        "buffer_ml": 0.0,
        "dye_potency": 1.0,
        "trough_ml": 0.0,
        "disp_gain": 1.0,
        "lld_off_mm": 0.0,
        "reagent_std_ul": 0.0,
        "reagent_smp_ul": 0.0,
        "small_vol_gain": 1.0,
        "std_strength": 1.0,
        "std_low_ul": 0.0,
        "std_mid_ul": 0.0,
        "std_high_ul": 0.0,
        "blank_dna_ng": 0.0,
        "sample_ul": 0.0,
        "control_ul": 0.0,
        "control_strength": 1.0,
        "tip_clog_frac": 0.0,
        "carryover_ng": 0.0,
        "shaker_motor_frac": 1.0,
        "plate_slip_frac": 0.0,
        "spin_frac": 1.0,
        "mix_frac": 0.0,
        "smp_bubble_frac": 0.0,
        "plate_c": 22.0,
        "edge_diff_c": 0.0,
        "stray_klux": 0.02,
        "hold_timer_frac": 1.0,
        "reader_gain": 1.0,
        "dark_counts": 50.0,
        "focus_off_mm": 0.0,
        "carrier_shift_mm": 0.0,
        "scan_lamp_drift": 0.0,
    }
    d = {
        "set_room_c": 22.0,
        "equil_min": 45.0,
        "set_dye_ul": 125.0,
        "set_buffer_ml": 24.875,
        "set_reagent_ul": 190.0,
        "std_wells": 16.0,
        "smp_wells": 80.0,
        "set_transfer_ul": 10.0,
        "label_low_ng_ul": 2.5,
        "label_mid_ng_ul": 5.0,
        "label_high_ng_ul": 10.0,
        "label_control_ng_ul": 5.0,
        "set_shake_rpm": 800.0,
        "set_spin_g": 200.0,
        "set_hold_min": 5.0,
        "held_min": 0.0,
        "bound_frac": 0.0,
        "bleach_frac": 0.0,
        "rfu_blank": 0.0,
        "rfu_low": 0.0,
        "rfu_mid": 0.0,
        "rfu_high": 0.0,
        "rfu_control": 0.0,
        "smp_rfu_per_ng": 0.0,
        "smp_capacity_ng": 0.0,
        "smp_background_rfu": 0.0,
        "fit_slope": 0.0,
        "fit_intercept": 0.0,
        "fit_r2": 0.0,
        "detector_max": 65535.0,
    }
    return w, d


OWNS = {
    "s1": ["room_c", "hvac_off_c", "room_probe_off_c", "lamp_aged_frac", "lamp_output", "reagent_c"],
    "s2": ["manual_pip_gain", "dye_stock_ul", "buffer_ml", "dye_potency", "trough_ml"],
    "s3": ["disp_gain", "lld_off_mm", "reagent_std_ul", "reagent_smp_ul"],
    "s4": ["small_vol_gain", "std_strength", "std_low_ul", "std_mid_ul", "std_high_ul", "blank_dna_ng"],
    "s5": ["sample_ul", "control_ul", "control_strength", "tip_clog_frac", "carryover_ng"],
    "s6": ["shaker_motor_frac", "plate_slip_frac", "spin_frac", "mix_frac", "smp_bubble_frac"],
    "s7": ["plate_c", "edge_diff_c", "stray_klux", "hold_timer_frac"],
    "s8": ["reader_gain", "dark_counts", "focus_off_mm", "carrier_shift_mm", "scan_lamp_drift"],
}

TYPICAL = {
    "room_c": 1.0,
    "hvac_off_c": 1.0,
    "room_probe_off_c": 0.5,
    "lamp_aged_frac": 0.05,
    "lamp_output": 0.03,
    "reagent_c": 1.0,
    "manual_pip_gain": 0.02,
    "dye_stock_ul": 3.0,
    "buffer_ml": 0.25,
    "dye_potency": 0.05,
    "trough_ml": 0.5,
    "disp_gain": 0.02,
    "lld_off_mm": 0.3,
    "reagent_std_ul": 4.0,
    "reagent_smp_ul": 4.0,
    "small_vol_gain": 0.03,
    "std_strength": 0.04,
    "std_low_ul": 0.3,
    "std_mid_ul": 0.3,
    "std_high_ul": 0.3,
    "blank_dna_ng": 0.3,
    "sample_ul": 0.3,
    "control_ul": 0.3,
    "control_strength": 0.04,
    "tip_clog_frac": 0.03,
    "carryover_ng": 0.3,
    "shaker_motor_frac": 0.02,
    "plate_slip_frac": 0.03,
    "spin_frac": 0.03,
    "mix_frac": 0.01,
    "smp_bubble_frac": 0.02,
    "plate_c": 1.0,
    "edge_diff_c": 0.5,
    "stray_klux": 0.05,
    "hold_timer_frac": 0.05,
    "reader_gain": 0.03,
    "dark_counts": 10.0,
    "focus_off_mm": 0.3,
    "carrier_shift_mm": 0.2,
    "scan_lamp_drift": 0.01,
}

DRIFTS = [
    "room_c",
    "lamp_output",
    "reagent_c",
    "dye_potency",
    "smp_bubble_frac",
    "plate_c",
    "edge_diff_c",
    "reader_gain",
    "dark_counts",
    "focus_off_mm",
    "carrier_shift_mm",
    "scan_lamp_drift",
]

LIMITS = {
    "room_c": [5.0, 45.0],
    "hvac_off_c": [-17.0, 23.0],
    "room_probe_off_c": [-20.0, 20.0],
    "lamp_aged_frac": [0.0, 1.0],
    "lamp_output": [0.0, 1.5],
    "reagent_c": [-20.0, 45.0],
    "manual_pip_gain": [0.0, 2.0],
    "dye_stock_ul": [0.0, 1000.0],
    "buffer_ml": [0.0, 50.0],
    "dye_potency": [0.0, 1.0],
    "trough_ml": [0.0, 51.0],
    "disp_gain": [0.0, 1.8],
    "lld_off_mm": [-20.0, 20.0],
    "reagent_std_ul": [0.0, 350.0],
    "reagent_smp_ul": [0.0, 350.0],
    "small_vol_gain": [0.0, 2.0],
    "std_strength": [0.0, 3.0],
    "std_low_ul": [0.0, 50.0],
    "std_mid_ul": [0.0, 50.0],
    "std_high_ul": [0.0, 50.0],
    "blank_dna_ng": [0.0, 500.0],
    "sample_ul": [0.0, 50.0],
    "control_ul": [0.0, 50.0],
    "control_strength": [0.0, 3.0],
    "tip_clog_frac": [0.0, 1.0],
    "carryover_ng": [0.0, 500.0],
    "shaker_motor_frac": [0.0, 2.0],
    "plate_slip_frac": [0.0, 1.0],
    "spin_frac": [0.0, 2.0],
    "mix_frac": [0.0, 1.0],
    "smp_bubble_frac": [0.0, 1.0],
    "plate_c": [4.0, 65.0],
    "edge_diff_c": [-20.0, 20.0],
    "stray_klux": [0.0, 100.0],
    "hold_timer_frac": [0.0, 20.0],
    "reader_gain": [0.0, 5.0],
    "dark_counts": [0.0, 65535.0],
    "focus_off_mm": [-15.0, 15.0],
    "carrier_shift_mm": [-10.0, 10.0],
    "scan_lamp_drift": [-0.5, 1.0],
}


def act_s1(w, d):
    w["room_c"] = d["set_room_c"] + w["hvac_off_c"]
    w["lamp_output"] = max(0.0, 1.0 - w["lamp_aged_frac"])
    cold_left = math.exp(-max(0.0, d["equil_min"]) / 10.0)
    w["reagent_c"] = w["room_c"] + (4.0 - w["room_c"]) * cold_left


def check_s1(w, d, look):
    look("bench temperature logger, C", w["room_c"] + w["room_probe_off_c"], 19.0, 25.0)
    look("reader self-test lamp energy on the reference photodiode, % of new", 100.0 * w["lamp_output"], 60.0, 120.0)


def act_s2(w, d):
    liquid = max(0.0, min(1.0, (w["reagent_c"] - 14.0) / 4.0))
    w["dye_stock_ul"] = max(0.0, d["set_dye_ul"] * w["manual_pip_gain"] * liquid)
    w["buffer_ml"] = d["set_buffer_ml"]
    w["trough_ml"] = w["buffer_ml"] + w["dye_stock_ul"] / 1000.0


def check_s2(w, d, look):
    look("working dye volume against the tube graduations, ml", w["buffer_ml"] + w["dye_stock_ul"] / 1000.0, 23.5, 26.5)


def act_s3(w, d):
    air = max(0.0, min(1.0, (w["lld_off_mm"] - 2.0) / 2.0))
    want = max(0.0, min(350.0, d["set_reagent_ul"] * w["disp_gain"] * (1.0 - air)))
    usable = max(0.0, (w["trough_ml"] - 1.0) * 1000.0)
    w["reagent_std_ul"] = min(want, usable / d["std_wells"])
    usable = max(0.0, usable - w["reagent_std_ul"] * d["std_wells"])
    w["reagent_smp_ul"] = min(want, usable / d["smp_wells"])
    used = w["reagent_std_ul"] * d["std_wells"] + w["reagent_smp_ul"] * d["smp_wells"]
    w["trough_ml"] = max(0.0, w["trough_ml"] - used / 1000.0)


def check_s3(w, d, look):
    height_mm = w["trough_ml"] / 1.0 + w["lld_off_mm"]
    look("trough volume left by capacitive level sensing, ml", height_mm * 1.0, 3.0, 11.0)


def act_s4(w, d):
    air = max(0.0, min(1.0, (w["lld_off_mm"] - 2.0) / 2.0))
    vol = max(0.0, min(50.0, d["set_transfer_ul"] * w["small_vol_gain"] * (1.0 - air)))
    w["std_low_ul"] = vol
    w["std_mid_ul"] = vol
    w["std_high_ul"] = vol


def check_s4(w, d, look):
    mean_ul = (w["std_low_ul"] + w["std_mid_ul"] + w["std_high_ul"]) / 3.0
    look("standards mean aspiration pressure drop in the tips, mbar", 1.2 * mean_ul, 6.0, 20.0)


def act_s5(w, d):
    air = max(0.0, min(1.0, (w["lld_off_mm"] - 2.0) / 2.0))
    vol = max(0.0, min(50.0, d["set_transfer_ul"] * w["small_vol_gain"] * (1.0 - air)))
    open_frac = max(0.0, min(1.0, 1.0 - w["tip_clog_frac"]))
    w["sample_ul"] = vol * open_frac
    w["control_ul"] = vol


def check_s5(w, d, look):
    look("extract aspiration pressure drop in the tip, mbar", 1.2 * w["sample_ul"] + 40.0 * w["tip_clog_frac"], 6.0, 20.0)


def act_s6(w, d):
    motion = (d["set_shake_rpm"] / 800.0) * w["shaker_motor_frac"] * (1.0 - w["plate_slip_frac"])
    w["mix_frac"] = 1.0 - math.exp(-6.0 * motion * motion)
    spin = max(0.0, (d["set_spin_g"] / 200.0) * w["spin_frac"])
    w["smp_bubble_frac"] = 0.25 * math.exp(-6.0 * spin)


def check_s6(w, d, look):
    look("shaker motor tachometer, rpm", d["set_shake_rpm"] * w["shaker_motor_frac"], 720.0, 880.0)
    look("plate centrifuge display, g", d["set_spin_g"] * w["spin_frac"], 150.0, 250.0, stops=False)


def act_s7(w, d):
    w["plate_c"] = w["room_c"]
    d["held_min"] = max(0.0, d["set_hold_min"] * w["hold_timer_frac"])
    d["bound_frac"] = 1.0 - math.exp(-d["held_min"])
    dose = max(0.0, w["stray_klux"] * d["held_min"])
    d["bleach_frac"] = 1.0 - math.exp(-dose / 50.0)


def check_s7(w, d, look):
    look("bench temperature logger during the hold, C", w["room_c"] + w["room_probe_off_c"], 19.0, 25.0)
    look("hold time in the scheduler log, min", d["held_min"], 4.0, 15.0, stops=False)


def act_s8(w, d):
    w["plate_c"] = w["plate_c"] + 0.3 * (w["room_c"] - w["plate_c"])
    total_ul = max(0.001, w["buffer_ml"] * 1000.0 + w["dye_stock_ul"])
    strength = max(0.0, w["dye_stock_ul"] * w["dye_potency"] / total_ul * 200.0)
    dye_std = strength * max(0.0, w["reagent_std_ul"]) / 190.0
    dye_smp = strength * max(0.0, w["reagent_smp_ul"]) / 190.0
    focus = w["focus_off_mm"] / 3.0
    shift = w["carrier_shift_mm"] / 2.5
    optics = max(0.0, w["lamp_output"]) * max(0.0, w["reader_gain"])
    optics = optics * math.exp(-focus * focus) * math.exp(-shift * shift)
    smp_optics = optics * max(0.0, 1.0 - w["scan_lamp_drift"])
    std_c = w["plate_c"] + w["edge_diff_c"]
    std_heat = math.exp(max(-20.0, min(20.0, -0.015 * (std_c - 22.0))))
    smp_heat = math.exp(max(-20.0, min(20.0, -0.015 * (w["plate_c"] - 22.0))))
    stain = max(0.0, w["mix_frac"]) * d["bound_frac"] * (1.0 - d["bleach_frac"])
    per_ng_std = 400.0 * optics * std_heat * stain
    per_ng_ctl = 400.0 * smp_optics * smp_heat * stain
    cap_std = max(1e-9, 2000.0 * dye_std)
    cap_smp = max(1e-9, 2000.0 * dye_smp)
    back_std = 300.0 * dye_std * optics + w["dark_counts"]
    back_smp = 300.0 * dye_smp * smp_optics + w["dark_counts"]
    top = d["detector_max"]
    names = ["rfu_blank", "rfu_low", "rfu_mid", "rfu_high"]
    masses = [
        w["blank_dna_ng"],
        d["label_low_ng_ul"] * w["std_strength"] * w["std_low_ul"],
        d["label_mid_ng_ul"] * w["std_strength"] * w["std_mid_ul"],
        d["label_high_ng_ul"] * w["std_strength"] * w["std_high_ul"],
    ]
    for name, mass in zip(names, masses):
        ng = max(0.0, mass)
        d[name] = max(0.0, min(top, back_std + per_ng_std * ng / (1.0 + ng / cap_std)))
    ng = max(0.0, d["label_control_ng_ul"] * w["control_strength"] * w["control_ul"])
    d["rfu_control"] = max(0.0, min(top, back_smp + per_ng_ctl * ng / (1.0 + ng / cap_smp)))
    d["smp_rfu_per_ng"] = per_ng_ctl * max(0.0, 1.0 - w["smp_bubble_frac"])
    d["smp_capacity_ng"] = cap_smp
    d["smp_background_rfu"] = back_smp
    xs = [0.0, d["label_low_ng_ul"], d["label_mid_ng_ul"], d["label_high_ng_ul"]]
    ys = [d[name] for name in names]
    mx = sum(xs) / 4.0
    my = sum(ys) / 4.0
    sxx = sum((x - mx) * (x - mx) for x in xs)
    syy = sum((y - my) * (y - my) for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    d["fit_slope"] = sxy / sxx if sxx > 0.0 else 0.0
    d["fit_intercept"] = my - d["fit_slope"] * mx
    d["fit_r2"] = sxy * sxy / (sxx * syy) if sxx * syy > 1e-9 else 0.0


def check_s8(w, d, look):
    look("blank well fluorescence, RFU", d["rfu_blank"], 100.0, 1500.0, stops=False)
    look("top standard fluorescence, RFU", d["rfu_high"], 15000.0, 60000.0, stops=False)
    look("standard line R squared", d["fit_r2"], 0.98, 1.0001)
    slope = d["fit_slope"]
    control = (d["rfu_control"] - d["fit_intercept"]) / slope if slope > 1.0 else 0.0
    look("control DNA read off the standard line, ng/ul", control, 4.0, 6.0)


def result(w, d, effect):
    extract_ng_ul = 0.5 + 5.5 * effect
    ng = max(0.0, extract_ng_ul * w["sample_ul"] + w["carryover_ng"])
    cap = max(1e-9, d["smp_capacity_ng"])
    rfu = d["smp_background_rfu"] + d["smp_rfu_per_ng"] * ng / (1.0 + ng / cap)
    rfu = max(0.0, min(d["detector_max"], rfu))
    if d["fit_slope"] <= 1.0:
        return 0.0
    return (rfu - d["fit_intercept"]) / d["fit_slope"]


FLAT = 3.0
