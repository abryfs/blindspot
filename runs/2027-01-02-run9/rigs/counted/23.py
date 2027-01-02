NAME = "Hand-held spirometry reversibility session"
SUMMARY = "A hand-held pneumotach spirometer is calibrated with a 3 L syringe, and a participant with airway obstruction blows before and after inhaling salbutamol through a spacer. The device integrates flow into volume and corrects it to body conditions. The result is the change in FEV1, in litres, from before to after the inhaler."
STEPS = [
    {"id": "s1", "does": "Switch on the spirometer, let it settle to room temperature, read temperature and pressure, and ask when the participant last used an inhaler"},
    {"id": "s2", "does": "Fit a new filter, zero the flow sensor, calibrate with the 3 L syringe and verify at three speeds"},
    {"id": "s3", "does": "Zero the sensor again and record the baseline forced blows, keeping the best"},
    {"id": "s4", "does": "Give four puffs of salbutamol 100 ug through a spacer"},
    {"id": "s5", "does": "Wait 15 minutes on a timer with the participant seated and the spirometer on the bench"},
    {"id": "s6", "does": "Zero the sensor again and record the forced blows after the inhaler, keeping the best"},
    {"id": "s7", "does": "Read both best FEV1 values from the report onto the form and take the change"},
]


def start():
    w = {
        "room_c": 22.0,
        "body_c": 22.0,
        "thermistor_off_c": 0.0,
        "pressure_hpa": 1013.0,
        "baro_off_hpa": 0.0,
        "hours_since_inhaler": 14.0,
        "recall_off_h": 0.0,
        "sensor_gain": 1.0,
        "screen_clog_frac": 0.0,
        "nonlin_per_l_s": 0.0,
        "sensor_zero_l_s": 0.0,
        "filter_kpa_s_l": 0.06,
        "syringe_l": 3.0,
        "syringe_leak_l": 0.0,
        "pre_draft_l_s": 0.0,
        "pre_inhale_frac": 0.99,
        "pre_effort_frac": 0.97,
        "pre_leak_frac": 0.0,
        "pre_slow_start_l": 0.06,
        "pre_blow_s": 7.5,
        "puff_miscount": 0.0,
        "puffs_given": 0.0,
        "puff_ug": 100.0,
        "spacer_loss_frac": 0.5,
        "lung_frac": 0.4,
        "timer_off_min": 0.0,
        "wait_min": 0.0,
        "bench_warming_c": 0.0,
        "smoked_cigs": 0.0,
        "post_draft_l_s": 0.0,
        "post_inhale_frac": 0.99,
        "post_effort_frac": 0.97,
        "post_leak_frac": 0.0,
        "post_slow_start_l": 0.06,
        "post_blow_s": 7.5,
        "copy_off_pre_l": 0.0,
        "copy_off_post_l": 0.0,
    }
    d = {
        "temp_c": 22.0,
        "press_hpa": 1013.0,
        "syringe_nominal_l": 3.0,
        "cal": 1.0,
        "zero_l_s": 0.0,
        "set_puffs": 4.0,
        "counter_before": 120.0,
        "counter_after": 120.0,
        "set_wait_min": 15.0,
        "residual": 0.0,
        "occupancy": 0.0,
        "pre_scale": 0.0,
        "pre_add_l": 0.0,
        "pre_fvc_l": 0.0,
        "pre_bev_l": 0.0,
        "pre_time_s": 0.0,
        "pre_spread_pct": 0.0,
        "post_scale": 0.0,
        "post_add_l": 0.0,
        "post_fvc_l": 0.0,
        "post_bev_l": 0.0,
        "post_time_s": 0.0,
        "post_spread_pct": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["room_c", "body_c", "thermistor_off_c", "pressure_hpa", "baro_off_hpa", "hours_since_inhaler", "recall_off_h"],
    "s2": ["sensor_gain", "screen_clog_frac", "nonlin_per_l_s", "sensor_zero_l_s", "filter_kpa_s_l", "syringe_l", "syringe_leak_l"],
    "s3": ["pre_draft_l_s", "pre_inhale_frac", "pre_effort_frac", "pre_leak_frac", "pre_slow_start_l", "pre_blow_s"],
    "s4": ["puff_miscount", "puffs_given", "puff_ug", "spacer_loss_frac", "lung_frac"],
    "s5": ["timer_off_min", "wait_min", "bench_warming_c", "smoked_cigs"],
    "s6": ["post_draft_l_s", "post_inhale_frac", "post_effort_frac", "post_leak_frac", "post_slow_start_l", "post_blow_s"],
    "s7": ["copy_off_pre_l", "copy_off_post_l"],
}

TYPICAL = {
    "room_c": 1.5,
    "body_c": 1.5,
    "thermistor_off_c": 0.5,
    "pressure_hpa": 8.0,
    "baro_off_hpa": 2.0,
    "hours_since_inhaler": 2.0,
    "recall_off_h": 1.0,
    "sensor_gain": 0.01,
    "screen_clog_frac": 0.01,
    "nonlin_per_l_s": 0.002,
    "sensor_zero_l_s": 0.01,
    "filter_kpa_s_l": 0.01,
    "syringe_l": 0.015,
    "syringe_leak_l": 0.015,
    "pre_draft_l_s": 0.01,
    "pre_inhale_frac": 0.02,
    "pre_effort_frac": 0.02,
    "pre_leak_frac": 0.01,
    "pre_slow_start_l": 0.02,
    "pre_blow_s": 0.7,
    "puff_miscount": 0.3,
    "puffs_given": 0.3,
    "puff_ug": 8.0,
    "spacer_loss_frac": 0.07,
    "lung_frac": 0.05,
    "timer_off_min": 0.5,
    "wait_min": 1.0,
    "bench_warming_c": 1.0,
    "smoked_cigs": 0.3,
    "post_draft_l_s": 0.01,
    "post_inhale_frac": 0.02,
    "post_effort_frac": 0.02,
    "post_leak_frac": 0.01,
    "post_slow_start_l": 0.02,
    "post_blow_s": 0.7,
    "copy_off_pre_l": 0.01,
    "copy_off_post_l": 0.01,
}

DRIFTS = [
    "room_c",
    "body_c",
    "thermistor_off_c",
    "pressure_hpa",
    "baro_off_hpa",
    "sensor_gain",
    "screen_clog_frac",
    "nonlin_per_l_s",
    "sensor_zero_l_s",
    "filter_kpa_s_l",
]

LIMITS = {
    "room_c": [5.0, 45.0],
    "body_c": [0.0, 60.0],
    "thermistor_off_c": [-20.0, 20.0],
    "pressure_hpa": [500.0, 1085.0],
    "baro_off_hpa": [-300.0, 300.0],
    "hours_since_inhaler": [0.0, 200.0],
    "recall_off_h": [-48.0, 48.0],
    "sensor_gain": [0.0, 2.0],
    "screen_clog_frac": [0.0, 1.0],
    "nonlin_per_l_s": [-0.1, 0.1],
    "sensor_zero_l_s": [-2.0, 2.0],
    "filter_kpa_s_l": [0.0, 3.0],
    "syringe_l": [2.5, 3.3],
    "syringe_leak_l": [0.0, 3.0],
    "pre_draft_l_s": [-1.0, 1.0],
    "pre_inhale_frac": [0.0, 1.0],
    "pre_effort_frac": [0.0, 1.0],
    "pre_leak_frac": [0.0, 1.0],
    "pre_slow_start_l": [0.0, 1.5],
    "pre_blow_s": [0.0, 25.0],
    "puff_miscount": [-4.0, 16.0],
    "puffs_given": [0.0, 20.0],
    "puff_ug": [0.0, 200.0],
    "spacer_loss_frac": [0.0, 1.0],
    "lung_frac": [0.0, 1.0],
    "timer_off_min": [-15.0, 120.0],
    "wait_min": [0.0, 240.0],
    "bench_warming_c": [-10.0, 30.0],
    "smoked_cigs": [0.0, 5.0],
    "post_draft_l_s": [-1.0, 1.0],
    "post_inhale_frac": [0.0, 1.0],
    "post_effort_frac": [0.0, 1.0],
    "post_leak_frac": [0.0, 1.0],
    "post_slow_start_l": [0.0, 1.5],
    "post_blow_s": [0.0, 25.0],
    "copy_off_pre_l": [-5.0, 5.0],
    "copy_off_post_l": [-5.0, 5.0],
}


def _clip(x, lo, hi):
    return max(lo, min(hi, x))


def _vapour_hpa(t):
    return 6.11 * 10.0 ** (7.5 * t / (237.3 + t))


def _volume_at_screen(sensor_c, pressure):
    s = _clip(sensor_c, -20.0, 60.0)
    p = _clip(pressure, 300.0, 1500.0)
    gas = 37.0 - 0.25 * (37.0 - s)
    return (273.15 + gas) / 310.15 * (p - _vapour_hpa(37.0)) / (p - _vapour_hpa(gas))


def _flow_gain(w, flow):
    return max(0.0, w["sensor_gain"] * (1.0 + w["screen_clog_frac"]) + w["nonlin_per_l_s"] * (flow - 3.0))


def _settle(w, minutes):
    kept = math.exp(-minutes / 8.0)
    w["body_c"] = _clip(w["room_c"] + (w["body_c"] - w["room_c"]) * kept, 0.0, 60.0)


def _read_ambient(w, d):
    d["temp_c"] = w["body_c"] + w["thermistor_off_c"]
    d["press_hpa"] = w["pressure_hpa"] + w["baro_off_hpa"]


def _stroke(w, d, flow):
    moved = max(0.0, w["syringe_l"] - w["syringe_leak_l"])
    return (moved * _flow_gain(w, flow) + (w["sensor_zero_l_s"] - d["zero_l_s"]) * 3.0 / flow) * d["cal"]


def _blow(w, d, p):
    _read_ambient(w, d)
    d["zero_l_s"] = _clip(w["sensor_zero_l_s"] + w[p + "_draft_l_s"], -0.5, 0.5)
    corrected = _volume_at_screen(w["body_c"], w["pressure_hpa"]) / _volume_at_screen(d["temp_c"], d["press_hpa"])
    gain = _flow_gain(w, 2.5) * d["cal"] * corrected
    inhale = _clip(w[p + "_inhale_frac"], 0.0, 1.0)
    effort = _clip(w[p + "_effort_frac"], 0.0, 1.0)
    sealed = 1.0 - _clip(w[p + "_leak_frac"], 0.0, 1.0)
    slow = max(0.0, w[p + "_slow_start_l"])
    seconds = _clip(w[p + "_blow_s"], 0.0, 60.0)
    load = 1.0 / (1.0 + 0.5 * max(0.0, w["filter_kpa_s_l"]))
    first_second = min(1.0, seconds)
    shift = (w["sensor_zero_l_s"] - d["zero_l_s"]) * d["cal"]
    d[p + "_scale"] = inhale * (0.3 + 0.7 * effort) * sealed * load * first_second * gain
    d[p + "_add_l"] = shift * first_second - 0.3 * slow * sealed * gain
    d[p + "_fvc_l"] = max(0.0, 3.9 * inhale * (0.6 + 0.4 * effort) * sealed * (1.0 - math.exp(-seconds)) * gain + shift * seconds)
    d[p + "_bev_l"] = slow * sealed * gain
    d[p + "_time_s"] = seconds
    d[p + "_spread_pct"] = 100.0 * (0.01 + 0.3 * (1.0 - effort))


def act_s1(w, d):
    _settle(w, 10.0)
    _read_ambient(w, d)


def check_s1(w, d, look):
    look("spirometer temperature display, C", w["body_c"] + w["thermistor_off_c"], 17.0, 35.0)
    look("spirometer temperature minus wall thermometer, C", w["body_c"] + w["thermistor_off_c"] - w["room_c"], -2.0, 2.0, stops=False)
    look("spirometer pressure display, hPa", w["pressure_hpa"] + w["baro_off_hpa"], 950.0, 1050.0)
    look("hours since last inhaler, as the participant reports", max(0.0, w["hours_since_inhaler"] + w["recall_off_h"]), 4.0, 250.0)


def act_s2(w, d):
    d["zero_l_s"] = _clip(w["sensor_zero_l_s"], -0.5, 0.5)
    d["cal"] = 1.0
    raw = _stroke(w, d, 3.0)
    d["cal"] = _clip(d["syringe_nominal_l"] / max(0.1, raw), 0.5, 2.0)


def check_s2(w, d, look):
    look("sensor zero offset, L/s", d["zero_l_s"], -0.2, 0.2)
    look("calibration factor", d["cal"], 0.94, 1.06)
    look("syringe stroke, slow, L", _stroke(w, d, 1.0), 2.91, 3.09)
    look("syringe stroke, medium, L", _stroke(w, d, 3.0), 2.91, 3.09)
    look("syringe stroke, fast, L", _stroke(w, d, 6.0), 2.91, 3.09)


def act_s3(w, d):
    d["residual"] = 0.5 ** (max(0.0, w["hours_since_inhaler"]) / 2.0)
    _blow(w, d, "pre")


def check_s3(w, d, look):
    look("baseline zero offset, L/s", d["zero_l_s"], -0.2, 0.2)
    look("baseline back-extrapolated volume, L", d["pre_bev_l"], 0.0, 0.15)
    look("baseline exhalation time, s", d["pre_time_s"], 6.0, 25.0)
    look("baseline spread of the best two FEV1, percent", d["pre_spread_pct"], 0.0, 5.0)
    look("baseline FVC, L", d["pre_fvc_l"], 2.0, 6.0, stops=False)


def act_s4(w, d):
    w["puffs_given"] = _clip(d["set_puffs"] + w["puff_miscount"], 0.0, 20.0)
    d["counter_after"] = d["counter_before"] - w["puffs_given"]


def check_s4(w, d, look):
    look("puffs used on the inhaler dose counter", d["counter_before"] - d["counter_after"], 3.5, 4.5)


def act_s5(w, d):
    w["wait_min"] = _clip(d["set_wait_min"] + w["timer_off_min"], 0.0, 240.0)
    _settle(w, w["wait_min"])
    w["body_c"] = _clip(w["body_c"] + w["bench_warming_c"], 0.0, 60.0)


def check_s5(w, d, look):
    look("minutes shown on the timer", w["wait_min"] - w["timer_off_min"], 10.0, 20.0)


def act_s6(w, d):
    emitted = max(0.0, w["puffs_given"]) * max(0.0, w["puff_ug"])
    lung_ug = emitted * (1.0 - _clip(w["spacer_loss_frac"], 0.0, 1.0)) * _clip(w["lung_frac"], 0.0, 1.0)
    waited = max(0.0, w["wait_min"])
    timing = (1.0 - math.exp(-waited / 4.0)) * 0.5 ** (waited / 240.0)
    fresh = lung_ug / (lung_ug + 15.0) * timing
    d["occupancy"] = d["residual"] + (1.0 - d["residual"]) * fresh
    _blow(w, d, "post")
    d["post_scale"] = d["post_scale"] * max(0.0, 1.0 - 0.03 * max(0.0, w["smoked_cigs"]))


def check_s6(w, d, look):
    look("spirometer temperature display after the wait, C", d["temp_c"], 17.0, 35.0)
    look("minutes from dose to blow, from the record times", w["wait_min"], 10.0, 30.0, stops=False)
    look("second zero offset, L/s", d["zero_l_s"], -0.2, 0.2)
    look("second back-extrapolated volume, L", d["post_bev_l"], 0.0, 0.15)
    look("second exhalation time, s", d["post_time_s"], 6.0, 25.0)
    look("second spread of the best two FEV1, percent", d["post_spread_pct"], 0.0, 5.0)
    look("second FVC, L", d["post_fvc_l"], 2.0, 6.0, stops=False)


def act_s7(w, d):
    pass


def check_s7(w, d, look):
    look("baseline FEV1 on the form minus device memory, L", w["copy_off_pre_l"], -0.02, 0.02, stops=False)
    look("second FEV1 on the form minus device memory, L", w["copy_off_post_l"], -0.02, 0.02, stops=False)


def result(w, d, effect):
    pre_true = 2.5 + 0.45 * effect * d["residual"]
    post_true = 2.5 + 0.45 * effect * d["occupancy"]
    pre = max(0.0, pre_true * d["pre_scale"] + d["pre_add_l"]) + w["copy_off_pre_l"]
    post = max(0.0, post_true * d["post_scale"] + d["post_add_l"]) + w["copy_off_post_l"]
    return post - pre


FLAT = 0.2
