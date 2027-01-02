NAME = "Freezing-point osmometer, culture media"
SUMMARY = "Culture medium with a feed supplement and the same medium with plain vehicle are held for a day at 37 C, then read on a freezing-point osmometer calibrated with 50 and 850 mOsm/kg standards and checked with a 290 mOsm/kg reference. The result is the reported osmolality of the supplemented medium minus that of the vehicle control, in mOsm/kg, and shows whether the feed raises osmolality."
STEPS = [
    {"id": "s1", "does": "Pipette 10 ml of medium into two tubes and add 0.5 ml of vehicle to one and 0.5 ml of feed to the other"},
    {"id": "s2", "does": "Set the vented caps and place both tubes in the humidified incubator at 37 C"},
    {"id": "s3", "does": "Take the tubes out after 24 hours, let them cool and mix them by inversion"},
    {"id": "s4", "does": "Switch on the osmometer and let the cooling block reach its set temperature"},
    {"id": "s5", "does": "Calibrate the osmometer with 20 ul each of the 50 and 850 mOsm/kg standards"},
    {"id": "s6", "does": "Wipe the probe and read 20 ul of the 290 mOsm/kg reference solution"},
    {"id": "s7", "does": "Wipe the probe, read 20 ul of the vehicle control medium and save the value"},
    {"id": "s8", "does": "Wipe the probe, read 20 ul of the supplemented medium and report the difference from the control"},
]

def start():
    w = {
        "medium_mosm": 290.0,
        "vehicle_mosm": 290.0,
        "feed_strength": 1.0,
        "ctrl_medium_off_ml": 0.0,
        "feed_medium_off_ml": 0.0,
        "vehicle_off_ml": 0.0,
        "feed_off_ml": 0.0,
        "incubator_c": 37.0,
        "incubator_sensor_off_c": 0.0,
        "incubator_rh": 0.95,
        "ctrl_cap_gap": 1.0,
        "feed_cap_gap": 1.0,
        "hold_off_h": 0.0,
        "ctrl_mixed_frac": 1.0,
        "feed_mixed_frac": 1.0,
        "block_c": 22.0,
        "block_sensor_off_c": 0.0,
        "probe_off_mc": 0.0,
        "probe_gain": 1.0,
        "strike_amp": 1.0,
        "cal_low_mosm": 50.0,
        "cal_high_mosm": 850.0,
        "cal_low_vol_off_ul": 0.0,
        "cal_high_vol_off_ul": 0.0,
        "ref_mosm": 290.0,
        "ref_vol_off_ul": 0.0,
        "ref_probe_water_ul": 0.0,
        "ref_bubble_frac": 0.0,
        "ctrl_vol_off_ul": 0.0,
        "ctrl_probe_water_ul": 0.0,
        "ctrl_bubble_frac": 0.0,
        "feed_vol_off_ul": 0.0,
        "feed_probe_water_ul": 0.0,
        "feed_bubble_frac": 0.0,
    }
    d = {
        "medium_set_ml": 10.0,
        "addition_set_ml": 0.5,
        "incubator_set_c": 37.0,
        "hold_set_h": 24.0,
        "ctrl_loss_frac": 0.0,
        "feed_loss_frac": 0.0,
        "block_set_c": -9.0,
        "strike_set_c": -6.0,
        "sample_set_ul": 20.0,
        "std_low_entered": 50.0,
        "std_high_entered": 850.0,
        "previous_low_c": -0.11823,
        "previous_high_c": -1.72194,
        "cal_low_c": -0.11823,
        "cal_high_c": -1.72194,
        "cal_low_froze": 0.0,
        "cal_high_froze": 0.0,
        "ref_reading": 0.0,
        "ctrl_reading": 0.0,
        "ctrl_froze": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["medium_mosm", "vehicle_mosm", "feed_strength", "ctrl_medium_off_ml", "feed_medium_off_ml", "vehicle_off_ml", "feed_off_ml"],
    "s2": ["incubator_c", "incubator_sensor_off_c", "incubator_rh", "ctrl_cap_gap", "feed_cap_gap"],
    "s3": ["hold_off_h", "ctrl_mixed_frac", "feed_mixed_frac"],
    "s4": ["block_c", "block_sensor_off_c"],
    "s5": ["probe_off_mc", "probe_gain", "strike_amp", "cal_low_mosm", "cal_high_mosm", "cal_low_vol_off_ul", "cal_high_vol_off_ul"],
    "s6": ["ref_mosm", "ref_vol_off_ul", "ref_probe_water_ul", "ref_bubble_frac"],
    "s7": ["ctrl_vol_off_ul", "ctrl_probe_water_ul", "ctrl_bubble_frac"],
    "s8": ["feed_vol_off_ul", "feed_probe_water_ul", "feed_bubble_frac"],
}

TYPICAL = {
    "medium_mosm": 3.0,
    "vehicle_mosm": 3.0,
    "feed_strength": 0.03,
    "ctrl_medium_off_ml": 0.1,
    "feed_medium_off_ml": 0.1,
    "vehicle_off_ml": 0.01,
    "feed_off_ml": 0.01,
    "incubator_c": 0.3,
    "incubator_sensor_off_c": 0.3,
    "incubator_rh": 0.02,
    "ctrl_cap_gap": 0.2,
    "feed_cap_gap": 0.2,
    "hold_off_h": 0.5,
    "ctrl_mixed_frac": 0.03,
    "feed_mixed_frac": 0.03,
    "block_c": 0.2,
    "block_sensor_off_c": 0.2,
    "probe_off_mc": 2.0,
    "probe_gain": 0.003,
    "strike_amp": 0.1,
    "cal_low_mosm": 1.0,
    "cal_high_mosm": 3.0,
    "cal_low_vol_off_ul": 0.4,
    "cal_high_vol_off_ul": 0.4,
    "ref_mosm": 1.0,
    "ref_vol_off_ul": 0.4,
    "ref_probe_water_ul": 0.05,
    "ref_bubble_frac": 0.03,
    "ctrl_vol_off_ul": 0.4,
    "ctrl_probe_water_ul": 0.05,
    "ctrl_bubble_frac": 0.03,
    "feed_vol_off_ul": 0.4,
    "feed_probe_water_ul": 0.05,
    "feed_bubble_frac": 0.03,
}

DRIFTS = ["incubator_c", "incubator_sensor_off_c", "incubator_rh", "block_c", "block_sensor_off_c", "probe_off_mc", "probe_gain", "strike_amp"]

LIMITS = {
    "medium_mosm": [0.0, 3000.0],
    "vehicle_mosm": [0.0, 3000.0],
    "feed_strength": [0.0, 3.0],
    "ctrl_medium_off_ml": [-10.0, 4.0],
    "feed_medium_off_ml": [-10.0, 4.0],
    "vehicle_off_ml": [-0.5, 0.5],
    "feed_off_ml": [-0.5, 0.5],
    "incubator_c": [15.0, 60.0],
    "incubator_sensor_off_c": [-15.0, 20.0],
    "incubator_rh": [0.0, 1.0],
    "ctrl_cap_gap": [0.0, 20.0],
    "feed_cap_gap": [0.0, 20.0],
    "hold_off_h": [-24.0, 72.0],
    "ctrl_mixed_frac": [0.0, 1.0],
    "feed_mixed_frac": [0.0, 1.0],
    "block_c": [-20.0, 40.0],
    "block_sensor_off_c": [-11.0, 30.0],
    "probe_off_mc": [-2000.0, 2000.0],
    "probe_gain": [0.5, 1.5],
    "strike_amp": [0.0, 2.0],
    "cal_low_mosm": [0.0, 3000.0],
    "cal_high_mosm": [0.0, 3000.0],
    "cal_low_vol_off_ul": [-20.0, 20.0],
    "cal_high_vol_off_ul": [-20.0, 20.0],
    "ref_mosm": [0.0, 3000.0],
    "ref_vol_off_ul": [-20.0, 20.0],
    "ref_probe_water_ul": [0.0, 20.0],
    "ref_bubble_frac": [0.0, 1.0],
    "ctrl_vol_off_ul": [-20.0, 20.0],
    "ctrl_probe_water_ul": [0.0, 20.0],
    "ctrl_bubble_frac": [0.0, 1.0],
    "feed_vol_off_ul": [-20.0, 20.0],
    "feed_probe_water_ul": [0.0, 20.0],
    "feed_bubble_frac": [0.0, 1.0],
}

def _plateau(w, d, mosm, vol_off, water, bubble):
    sample = max(0.0, d["sample_set_ul"] + vol_off)
    total = sample + max(0.0, water)
    if total < 6.0:
        return 0.0, 0.0
    conc = max(0.0, mosm) * sample / total
    gain = max(0.05, w["probe_gain"])
    offset_c = w["probe_off_mc"] / 1000.0
    strike_c = (d["strike_set_c"] - offset_c) / gain
    ice_frac = min(0.9, max(0.0, -strike_c * 0.0125))
    freeze_c = -1.858 * conc / 1000.0 / (1.0 - ice_frac)
    reached = w["block_c"] <= strike_c - 0.5
    supercooled = strike_c <= freeze_c - 1.0
    if not (reached and supercooled and w["strike_amp"] >= 0.4):
        return 0.0, 0.0
    leak = min(0.5, 0.002 * 20.0 / total / max(0.02, 1.0 - bubble))
    plateau_c = freeze_c + leak * (w["block_c"] - freeze_c)
    return 1.0, plateau_c * gain + offset_c

def _to_mosm(d, froze, probe_c):
    if froze < 0.5:
        return 0.0
    span = d["cal_high_c"] - d["cal_low_c"]
    if abs(span) < 1e-6:
        return 0.0
    part = (probe_c - d["cal_low_c"]) / span
    value = d["std_low_entered"] + part * (d["std_high_entered"] - d["std_low_entered"])
    return max(0.0, min(2000.0, value))

def _tube_mosm(w, d, medium_off, added_off, added_mosm, mixed, loss):
    medium = max(0.0, d["medium_set_ml"] + medium_off)
    added = max(0.0, d["addition_set_ml"] + added_off) * max(0.0, mixed)
    total = medium + added
    if total <= 1e-9:
        return 0.0
    mosm = (w["medium_mosm"] * medium + added_mosm * added) / total
    return mosm / max(0.1, 1.0 - loss)

def act_s1(w, d):
    pass

def check_s1(w, d, look):
    ctrl = max(0.0, d["medium_set_ml"] + w["ctrl_medium_off_ml"]) + max(0.0, d["addition_set_ml"] + w["vehicle_off_ml"])
    feed = max(0.0, d["medium_set_ml"] + w["feed_medium_off_ml"]) + max(0.0, d["addition_set_ml"] + w["feed_off_ml"])
    look("control tube level against the graduations, ml", ctrl, 10.0, 11.0)
    look("feed tube level against the graduations, ml", feed, 10.0, 11.0)

def act_s2(w, d):
    w["incubator_c"] = max(15.0, min(60.0, d["incubator_set_c"] + w["incubator_sensor_off_c"]))

def check_s2(w, d, look):
    look("incubator display, C", w["incubator_c"] - w["incubator_sensor_off_c"], 36.0, 38.0)

def act_s3(w, d):
    hours = max(0.0, d["hold_set_h"] + w["hold_off_h"])
    vapour = math.exp(max(-5.0, min(3.0, 0.055 * (w["incubator_c"] - 37.0))))
    dryness = max(0.0, 1.0 - w["incubator_rh"]) / 0.05
    base = 0.005 * hours / 24.0 * vapour * dryness
    d["ctrl_loss_frac"] = min(0.9, base * max(0.0, w["ctrl_cap_gap"]))
    d["feed_loss_frac"] = min(0.9, base * max(0.0, w["feed_cap_gap"]))

def check_s3(w, d, look):
    look("incubator temperature log over the hold, C", w["incubator_c"] - w["incubator_sensor_off_c"], 36.0, 38.0)
    look("incubator humidity log over the hold, percent", 100.0 * w["incubator_rh"], 85.0, 100.0, stops=False)
    look("hold time by the clock, h", d["hold_set_h"] + w["hold_off_h"], 22.0, 26.0)

def act_s4(w, d):
    w["block_c"] = max(-20.0, min(40.0, d["block_set_c"] + w["block_sensor_off_c"]))

def check_s4(w, d, look):
    look("cooling block display, C", w["block_c"] - w["block_sensor_off_c"], -9.5, -8.5)

def act_s5(w, d):
    low_froze, low_c = _plateau(w, d, w["cal_low_mosm"], w["cal_low_vol_off_ul"], 0.0, 0.0)
    high_froze, high_c = _plateau(w, d, w["cal_high_mosm"], w["cal_high_vol_off_ul"], 0.0, 0.0)
    d["cal_low_froze"] = low_froze
    d["cal_high_froze"] = high_froze
    if low_froze > 0.5 and high_froze > 0.5:
        d["cal_low_c"] = low_c
        d["cal_high_c"] = high_c
    else:
        d["cal_low_c"] = d["previous_low_c"]
        d["cal_high_c"] = d["previous_high_c"]

def check_s5(w, d, look):
    look("freezing plateau found for the 50 standard, 1 is yes", d["cal_low_froze"], 0.5, 1.5)
    look("freezing plateau found for the 850 standard, 1 is yes", d["cal_high_froze"], 0.5, 1.5)
    look("shift of the 50 point from the last calibration, mC", 1000.0 * (d["cal_low_c"] - d["previous_low_c"]), -30.0, 30.0)
    look("shift of the 850 point from the last calibration, mC", 1000.0 * (d["cal_high_c"] - d["previous_high_c"]), -50.0, 50.0)

def act_s6(w, d):
    froze, probe_c = _plateau(w, d, w["ref_mosm"], w["ref_vol_off_ul"], w["ref_probe_water_ul"], w["ref_bubble_frac"])
    d["ref_reading"] = _to_mosm(d, froze, probe_c)

def check_s6(w, d, look):
    look("290 reference reading, mOsm/kg", d["ref_reading"], 285.0, 295.0)

def act_s7(w, d):
    mosm = _tube_mosm(w, d, w["ctrl_medium_off_ml"], w["vehicle_off_ml"], w["vehicle_mosm"], w["ctrl_mixed_frac"], d["ctrl_loss_frac"])
    froze, probe_c = _plateau(w, d, mosm, w["ctrl_vol_off_ul"], w["ctrl_probe_water_ul"], w["ctrl_bubble_frac"])
    d["ctrl_froze"] = froze
    d["ctrl_reading"] = _to_mosm(d, froze, probe_c)

def check_s7(w, d, look):
    look("control sample level in the pipette tip by eye, ul", d["sample_set_ul"] + w["ctrl_vol_off_ul"], 17.0, 23.0)
    look("control medium reading, mOsm/kg", d["ctrl_reading"], 270.0, 320.0)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    look("feed sample level in the pipette tip by eye, ul", d["sample_set_ul"] + w["feed_vol_off_ul"], 17.0, 23.0)
    look("cooling block display at the last sample, C", w["block_c"] - w["block_sensor_off_c"], -9.5, -8.5)

def result(w, d, effect):
    feed_mosm = w["vehicle_mosm"] + 840.0 * effect * w["feed_strength"]
    mosm = _tube_mosm(w, d, w["feed_medium_off_ml"], w["feed_off_ml"], feed_mosm, w["feed_mixed_frac"], d["feed_loss_frac"])
    froze, probe_c = _plateau(w, d, mosm, w["feed_vol_off_ul"], w["feed_probe_water_ul"], w["feed_bubble_frac"])
    if froze < 0.5 or d["ctrl_froze"] < 0.5:
        return 0.0
    return _to_mosm(d, froze, probe_c) - d["ctrl_reading"]

FLAT = 20.0
