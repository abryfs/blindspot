NAME = "Y-tube olfactometer choice session"
SUMMARY = "Single insects are released into a glass Y-tube and walk upwind towards either an odour-laden arm or a solvent control arm, with the odour side swapped halfway through. Choices are scored from video. The result is a response index: insects choosing odour minus insects choosing control, divided by the number of rows on the sheet."
STEPS = [
    {"id": "s1", "does": "Rinse the glass Y-tube with solvent and bake it in the oven"},
    {"id": "s2", "does": "Start the charcoal-filtered, humidified air and set the flow in each arm"},
    {"id": "s3", "does": "Level the tube, centre the lamp and bring the room to temperature"},
    {"id": "s4", "does": "Pipette odour solution and plain solvent onto filter papers and let the solvent evaporate"},
    {"id": "s5", "does": "Count the starved insects into vials and acclimatise them in the room"},
    {"id": "s6", "does": "Connect the odour and control sources, set the exhaust and purge the arms"},
    {"id": "s7", "does": "Release the insects one at a time, swapping the odour side halfway"},
    {"id": "s8", "does": "Score the choices from the video and read the response index"},
]

def start():
    w = {
        "residue_left_ng": 400.0,
        "residue_right_ng": 400.0,
        "oven_off_c": 0.0,
        "bake_min": 120.0,
        "mfc_left_gain_err": 0.0,
        "mfc_right_gain_err": 0.0,
        "flow_left_ml_min": 0.0,
        "flow_right_ml_min": 0.0,
        "leak_left_fraction": 0.0,
        "leak_right_fraction": 0.0,
        "charcoal_breakthrough": 0.0,
        "bubbler_fill": 0.8,
        "humidity_pct": 40.0,
        "rh_probe_off_pct": 0.0,
        "bubble_meter_gain_err": 0.0,
        "room_probe_off_c": 0.0,
        "logger_off_c": 0.0,
        "arena_c": 21.0,
        "lamp_offset_cm": 0.0,
        "lux_left": 0.0,
        "lux_right": 0.0,
        "lux_meter_gain_err": 0.0,
        "tube_tilt_deg": 0.0,
        "stock_ug_ul": 10.0,
        "pipette_off_ul": 0.0,
        "dose_ug": 0.0,
        "control_paper_ug": 0.0,
        "solvent_wait_min": 2.0,
        "n_loaded": 40.0,
        "starved_h": 18.0,
        "age_days": 7.0,
        "injured_fraction": 0.02,
        "acclimation_min": 30.0,
        "hose_cross_fraction": 0.0,
        "purge_min": 10.0,
        "exhaust_gauge_err": 0.0,
        "exhaust_ml_min": 0.0,
        "junction_offset_mm": 0.0,
        "odour_left_fraction": 0.5,
        "carryover_fraction": 0.02,
        "trial_timer_err_min": 0.0,
        "gap_min": 1.0,
        "line_offset_mm": 0.0,
        "misassigned_fraction": 0.01,
        "missed_fraction": 0.01,
        "credited_to_odour_fraction": 0.0,
    }
    d = {
        "oven_set_c": 120.0,
        "flow_set_ml_min": 400.0,
        "room_set_c": 25.0,
        "lamp_lux": 300.0,
        "pipette_set_ul": 10.0,
        "sheet_rows": 40.0,
        "exhaust_set_ml_min": 800.0,
        "trial_set_min": 5.0,
        "purge_fill": 0.0,
        "solvent_left": 0.0,
        "contrast_odour_left": 0.0,
        "contrast_odour_right": 0.0,
        "left_bias": 0.0,
        "motivation": 0.0,
        "responding": 0.0,
        "left_share": 0.5,
        "rows_run": 0.0,
        "session_min": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["residue_left_ng", "residue_right_ng", "oven_off_c", "bake_min"],
    "s2": ["mfc_left_gain_err", "mfc_right_gain_err", "flow_left_ml_min", "flow_right_ml_min", "leak_left_fraction", "leak_right_fraction", "charcoal_breakthrough", "bubbler_fill", "humidity_pct", "rh_probe_off_pct", "bubble_meter_gain_err"],
    "s3": ["room_probe_off_c", "logger_off_c", "arena_c", "lamp_offset_cm", "lux_left", "lux_right", "lux_meter_gain_err", "tube_tilt_deg"],
    "s4": ["stock_ug_ul", "pipette_off_ul", "dose_ug", "control_paper_ug", "solvent_wait_min"],
    "s5": ["n_loaded", "starved_h", "age_days", "injured_fraction", "acclimation_min"],
    "s6": ["hose_cross_fraction", "purge_min", "exhaust_gauge_err", "exhaust_ml_min", "junction_offset_mm"],
    "s7": ["odour_left_fraction", "carryover_fraction", "trial_timer_err_min", "gap_min"],
    "s8": ["line_offset_mm", "misassigned_fraction", "missed_fraction", "credited_to_odour_fraction"],
}

TYPICAL = {
    "residue_left_ng": 5.0,
    "residue_right_ng": 5.0,
    "oven_off_c": 3.0,
    "bake_min": 5.0,
    "mfc_left_gain_err": 0.01,
    "mfc_right_gain_err": 0.01,
    "flow_left_ml_min": 5.0,
    "flow_right_ml_min": 5.0,
    "leak_left_fraction": 0.01,
    "leak_right_fraction": 0.01,
    "charcoal_breakthrough": 0.003,
    "bubbler_fill": 0.1,
    "humidity_pct": 3.0,
    "rh_probe_off_pct": 2.0,
    "bubble_meter_gain_err": 0.01,
    "room_probe_off_c": 0.3,
    "logger_off_c": 0.3,
    "arena_c": 0.4,
    "lamp_offset_cm": 0.5,
    "lux_left": 8.0,
    "lux_right": 8.0,
    "lux_meter_gain_err": 0.03,
    "tube_tilt_deg": 0.3,
    "stock_ug_ul": 0.4,
    "pipette_off_ul": 0.15,
    "dose_ug": 4.0,
    "control_paper_ug": 0.1,
    "solvent_wait_min": 0.2,
    "n_loaded": 1.0,
    "starved_h": 1.0,
    "age_days": 1.0,
    "injured_fraction": 0.02,
    "acclimation_min": 3.0,
    "hose_cross_fraction": 0.01,
    "purge_min": 1.0,
    "exhaust_gauge_err": 0.03,
    "exhaust_ml_min": 20.0,
    "junction_offset_mm": 0.5,
    "odour_left_fraction": 0.025,
    "carryover_fraction": 0.02,
    "trial_timer_err_min": 0.05,
    "gap_min": 0.2,
    "line_offset_mm": 2.0,
    "misassigned_fraction": 0.01,
    "missed_fraction": 0.01,
    "credited_to_odour_fraction": 0.01,
}

DRIFTS = [
    "flow_left_ml_min", "flow_right_ml_min", "leak_left_fraction", "leak_right_fraction",
    "charcoal_breakthrough", "humidity_pct", "arena_c", "lux_left", "lux_right",
    "tube_tilt_deg", "dose_ug", "n_loaded", "hose_cross_fraction", "exhaust_ml_min",
    "junction_offset_mm",
]

LIMITS = {
    "residue_left_ng": [0.0, 100000.0],
    "residue_right_ng": [0.0, 100000.0],
    "oven_off_c": [-100.0, 100.0],
    "bake_min": [0.0, 1440.0],
    "mfc_left_gain_err": [-1.0, 1.5],
    "mfc_right_gain_err": [-1.0, 1.5],
    "flow_left_ml_min": [0.0, 1000.0],
    "flow_right_ml_min": [0.0, 1000.0],
    "leak_left_fraction": [0.0, 1.0],
    "leak_right_fraction": [0.0, 1.0],
    "charcoal_breakthrough": [0.0, 1.0],
    "bubbler_fill": [0.0, 1.0],
    "humidity_pct": [0.0, 100.0],
    "rh_probe_off_pct": [-50.0, 50.0],
    "bubble_meter_gain_err": [-0.5, 0.5],
    "room_probe_off_c": [-10.0, 10.0],
    "logger_off_c": [-10.0, 10.0],
    "arena_c": [10.0, 40.0],
    "lamp_offset_cm": [-30.0, 30.0],
    "lux_left": [0.0, 5000.0],
    "lux_right": [0.0, 5000.0],
    "lux_meter_gain_err": [-0.9, 1.0],
    "tube_tilt_deg": [-20.0, 20.0],
    "stock_ug_ul": [0.0, 900.0],
    "pipette_off_ul": [-10.0, 10.0],
    "dose_ug": [0.0, 18000.0],
    "control_paper_ug": [0.0, 18000.0],
    "solvent_wait_min": [0.0, 120.0],
    "n_loaded": [0.0, 200.0],
    "starved_h": [0.0, 120.0],
    "age_days": [0.0, 60.0],
    "injured_fraction": [0.0, 1.0],
    "acclimation_min": [0.0, 600.0],
    "hose_cross_fraction": [0.0, 1.0],
    "purge_min": [0.0, 240.0],
    "exhaust_gauge_err": [-1.0, 1.5],
    "exhaust_ml_min": [0.0, 2000.0],
    "junction_offset_mm": [-15.0, 15.0],
    "odour_left_fraction": [0.0, 1.0],
    "carryover_fraction": [0.0, 1.0],
    "trial_timer_err_min": [-5.0, 30.0],
    "gap_min": [0.0, 30.0],
    "line_offset_mm": [-50.0, 100.0],
    "misassigned_fraction": [0.0, 1.0],
    "missed_fraction": [0.0, 1.0],
    "credited_to_odour_fraction": [0.0, 1.0],
}

def act_s1(w, d):
    true_c = min(250.0, max(15.0, d["oven_set_c"] + w["oven_off_c"]))
    rate = 0.05 * 2.0 ** ((true_c - 120.0) / 15.0)
    minutes = min(1440.0, max(0.0, w["bake_min"]))
    kept = math.exp(-min(600.0, rate * minutes))
    w["residue_left_ng"] = min(100000.0, max(0.0, w["residue_left_ng"])) * kept
    w["residue_right_ng"] = min(100000.0, max(0.0, w["residue_right_ng"])) * kept

def check_s1(w, d, look):
    true_c = d["oven_set_c"] + w["oven_off_c"]
    look("oven display, C", true_c - w["oven_off_c"], 115.0, 125.0)
    look("bake time on the oven timer, min", w["bake_min"], 90.0, 240.0)

def act_s2(w, d):
    w["flow_left_ml_min"] = min(1000.0, max(0.0, d["flow_set_ml_min"] * (1.0 + w["mfc_left_gain_err"])))
    w["flow_right_ml_min"] = min(1000.0, max(0.0, d["flow_set_ml_min"] * (1.0 + w["mfc_right_gain_err"])))
    fill = min(1.0, max(0.0, w["bubbler_fill"]))
    w["humidity_pct"] = 15.0 + 45.0 * min(1.0, fill / 0.3)

def check_s2(w, d, look):
    look("left mass flow controller readback, ml/min", w["flow_left_ml_min"] / max(0.05, 1.0 + w["mfc_left_gain_err"]), 390.0, 410.0)
    look("right mass flow controller readback, ml/min", w["flow_right_ml_min"] / max(0.05, 1.0 + w["mfc_right_gain_err"]), 390.0, 410.0)
    look("bubble meter at the left arm, ml/min", w["flow_left_ml_min"] * (1.0 - w["leak_left_fraction"]) * (1.0 + w["bubble_meter_gain_err"]), 370.0, 430.0)
    look("bubble meter at the right arm, ml/min", w["flow_right_ml_min"] * (1.0 - w["leak_right_fraction"]) * (1.0 + w["bubble_meter_gain_err"]), 370.0, 430.0)
    look("humidity probe in the air line, %RH", min(100.0, max(0.0, w["humidity_pct"] + w["rh_probe_off_pct"])), 45.0, 75.0)

def act_s3(w, d):
    w["arena_c"] = min(40.0, max(10.0, d["room_set_c"] - w["room_probe_off_c"]))
    shift = min(30.0, max(-30.0, w["lamp_offset_cm"]))
    w["lux_left"] = d["lamp_lux"] * math.exp(0.03 * shift)
    w["lux_right"] = d["lamp_lux"] * math.exp(-0.03 * shift)

def check_s3(w, d, look):
    gain = 1.0 + w["lux_meter_gain_err"]
    look("room controller display, C", w["arena_c"] + w["room_probe_off_c"], 24.0, 26.0)
    look("lux meter at the left arm, lux", w["lux_left"] * gain, 250.0, 350.0)
    look("lux meter at the right arm, lux", w["lux_right"] * gain, 250.0, 350.0)
    look("spirit level across the arms, degrees", w["tube_tilt_deg"], -1.0, 1.0)

def act_s4(w, d):
    volume = min(20.0, max(0.0, d["pipette_set_ul"] + w["pipette_off_ul"]))
    w["dose_ug"] = min(900.0, max(0.0, w["stock_ug_ul"])) * volume
    wait = min(120.0, max(0.0, w["solvent_wait_min"]))
    d["solvent_left"] = math.exp(-wait / 0.3)

def check_s4(w, d, look):
    look("liquid level in the pipette tip by eye, ul", d["pipette_set_ul"] + w["pipette_off_ul"], 8.0, 12.0)
    look("evaporation time on the bench timer, min", w["solvent_wait_min"], 1.0, 5.0)

def act_s5(w, d):
    w["n_loaded"] = min(200.0, max(0.0, w["n_loaded"]))

def check_s5(w, d, look):
    look("insects counted into vials", w["n_loaded"], 38.0, 42.0)
    look("hours since food was removed, from the log sheet", w["starved_h"], 12.0, 30.0)
    look("adult age from the rearing card, days", w["age_days"], 3.0, 14.0)
    look("insects seen not walking in the vials", w["n_loaded"] * w["injured_fraction"], 0.0, 4.0)
    look("acclimation time, min", w["acclimation_min"], 15.0, 90.0, stops=False)

def act_s6(w, d):
    w["exhaust_ml_min"] = min(2000.0, max(0.0, d["exhaust_set_ml_min"] * (1.0 + w["exhaust_gauge_err"])))
    minutes = min(240.0, max(0.0, w["purge_min"]))
    d["purge_fill"] = 1.0 - math.exp(-minutes / 2.0)

def check_s6(w, d, look):
    left = max(0.0, w["flow_left_ml_min"] * (1.0 - w["leak_left_fraction"]))
    right = max(0.0, w["flow_right_ml_min"] * (1.0 - w["leak_right_fraction"]))
    look("exhaust rotameter, ml/min", w["exhaust_ml_min"] / max(0.05, 1.0 + w["exhaust_gauge_err"]), 750.0, 850.0)
    look("purge time on the bench timer, min", w["purge_min"], 8.0, 20.0)
    look("smoke boundary from the midline of the stem, mm", w["junction_offset_mm"] + 15.0 * (left - right) / (left + right + 1.0), -2.5, 2.5)

def act_s7(w, d):
    temp = min(40.0, max(10.0, w["arena_c"]))
    warm = 2.0 ** ((temp - 25.0) / 10.0)
    rows = min(d["sheet_rows"], max(0.0, w["n_loaded"]))
    trial = min(60.0, max(0.0, d["trial_set_min"] + w["trial_timer_err_min"]))
    gap = min(30.0, max(0.0, w["gap_min"]))
    session = rows * (trial + gap)
    d["rows_run"] = rows
    d["session_min"] = session

    up_left = min(1000.0, max(0.0, w["flow_left_ml_min"]))
    up_right = min(1000.0, max(0.0, w["flow_right_ml_min"]))
    left = up_left * (1.0 - min(1.0, max(0.0, w["leak_left_fraction"])))
    right = up_right * (1.0 - min(1.0, max(0.0, w["leak_right_fraction"])))
    total = left + right

    loss = 0.002 * warm
    spent = loss * session / 2.0
    mean_left = (1.0 - math.exp(-min(600.0, spent))) / spent if spent > 1e-9 else 1.0
    odour_rate = 1000.0 * loss * min(18000.0, max(0.0, w["dose_ug"])) * mean_left * d["purge_fill"]
    blank_rate = 1000.0 * loss * min(18000.0, max(0.0, w["control_paper_ug"])) * mean_left * d["purge_fill"]
    cross = min(1.0, max(0.0, w["hose_cross_fraction"]))
    carry = min(1.0, max(0.0, w["carryover_fraction"]))
    room_air = 3000.0 * min(1.0, max(0.0, w["charcoal_breakthrough"]))
    glass_left = 0.01 * warm * min(100000.0, max(0.0, w["residue_left_ng"]))
    glass_right = 0.01 * warm * min(100000.0, max(0.0, w["residue_right_ng"]))

    exhaust = min(2000.0, max(0.0, w["exhaust_ml_min"]))
    mismatch = abs(exhaust - total) / (total + 1.0)
    mixing = min(0.5, 0.5 * max(0.0, mismatch - 0.1))

    to_odour_arm = odour_rate * (1.0 - cross) + blank_rate * cross
    to_blank_arm = odour_rate * cross + blank_rate * (1.0 - cross)
    contrasts = []
    for odour_on_left in (True, False):
        if odour_on_left:
            rate_left = to_odour_arm + glass_left
            rate_right = to_blank_arm + glass_right
        else:
            rate_left = to_blank_arm + carry * to_odour_arm + glass_left
            rate_right = to_odour_arm + carry * to_blank_arm + glass_right
        conc_left = (rate_left / (up_left / 1000.0 + 0.02)) * left / (left + 20.0) + room_air
        conc_right = (rate_right / (up_right / 1000.0 + 0.02)) * right / (right + 20.0) + room_air
        mixed_left = conc_left * (1.0 - mixing) + conc_right * mixing
        mixed_right = conc_right * (1.0 - mixing) + conc_left * mixing
        sense_left = mixed_left / (mixed_left + 100.0) / (1.0 + (mixed_left / 8000.0) * (mixed_left / 8000.0))
        sense_right = mixed_right / (mixed_right + 100.0) / (1.0 + (mixed_right / 8000.0) * (mixed_right / 8000.0))
        contrasts.append(sense_left - sense_right if odour_on_left else sense_right - sense_left)
    d["contrast_odour_left"] = contrasts[0]
    d["contrast_odour_right"] = contrasts[1]

    lux_left = min(5000.0, max(0.0, w["lux_left"]))
    lux_right = min(5000.0, max(0.0, w["lux_right"]))
    tilt = min(20.0, max(-20.0, w["tube_tilt_deg"]))
    junction = min(15.0, max(-15.0, w["junction_offset_mm"]))
    d["left_bias"] = 1.5 * math.log((lux_left + 1.0) / (lux_right + 1.0)) + 0.08 * tilt + 0.05 * junction + 1.5 * (left - right) / (total + 1.0)

    starved = min(120.0, max(0.0, w["starved_h"]))
    hunger = min(1.0, 0.1 + starved / 10.0)
    d["motivation"] = hunger

    weak = max(0.0, 1.0 - max(0.0, starved - 36.0) / 36.0)
    age = min(60.0, max(0.0, w["age_days"]))
    fit = min(1.0, age / 3.0) * max(0.0, 1.0 - max(0.0, age - 14.0) / 30.0)
    settled = 1.0 - 0.6 * math.exp(-min(600.0, max(0.0, w["acclimation_min"])) / 8.0)
    thermal = max(0.0, 1.0 - ((temp - 25.0) / 14.0) * ((temp - 25.0) / 14.0))
    moist = min(1.0, max(0.0, w["humidity_pct"]) / 30.0)
    wind = total / (total + 40.0) * max(0.0, 1.0 - max(0.0, total - 1600.0) / 3000.0)
    light = (lux_left + lux_right) / (lux_left + lux_right + 20.0)
    timed = 1.0 - math.exp(-trial / 1.5)
    sound = 1.0 - min(1.0, max(0.0, w["injured_fraction"]))
    calm = 1.0 - 0.5 * min(1.0, max(0.0, d["solvent_left"]))
    d["responding"] = weak * fit * settled * thermal * moist * wind * light * timed * sound * calm * (0.4 + 0.6 * hunger)
    d["left_share"] = min(1.0, max(0.0, w["odour_left_fraction"]))

def check_s7(w, d, look):
    look("temperature logger beside the tube, C", w["arena_c"] + w["logger_off_c"], 23.5, 26.5)
    look("left flow readback log, ml/min", w["flow_left_ml_min"] / max(0.05, 1.0 + w["mfc_left_gain_err"]), 390.0, 410.0)
    look("right flow readback log, ml/min", w["flow_right_ml_min"] / max(0.05, 1.0 + w["mfc_right_gain_err"]), 390.0, 410.0)
    look("humidity probe log, %RH", min(100.0, max(0.0, w["humidity_pct"] + w["rh_probe_off_pct"])), 45.0, 75.0, stops=False)
    look("left to right brightness ratio in the video", w["lux_left"] / max(1.0, w["lux_right"]), 0.8, 1.25, stops=False)
    look("rows on the sheet run with odour on the left", d["rows_run"] * w["odour_left_fraction"], 18.0, 22.0)
    look("session length by the wall clock, min", d["session_min"], 180.0, 320.0, stops=False)

def act_s8(w, d):
    w["line_offset_mm"] = min(100.0, max(-50.0, w["line_offset_mm"]))

def check_s8(w, d, look):
    wrong = w["misassigned_fraction"] + w["missed_fraction"] + w["credited_to_odour_fraction"]
    look("agreement with a second scorer on a subset of clips", min(1.0, max(0.0, 1.0 - wrong)), 0.9, 1.0)
    look("choice line from the arm mark in the video frame, mm", w["line_offset_mm"], -8.0, 8.0)

def result(w, d, effect):
    pull = 2.4 * effect * d["motivation"]
    lean_left = min(50.0, max(-50.0, pull * d["contrast_odour_left"] + d["left_bias"]))
    lean_right = min(50.0, max(-50.0, pull * d["contrast_odour_right"] - d["left_bias"]))
    p_left = 1.0 / (1.0 + math.exp(-lean_left))
    p_right = 1.0 / (1.0 + math.exp(-lean_right))
    p_odour = d["left_share"] * p_left + (1.0 - d["left_share"]) * p_right
    offset = min(100.0, max(-50.0, w["line_offset_mm"]))
    reached = 1.0 - 0.008 * offset if offset > 0.0 else 1.0
    blurred = 1.0 + 0.008 * offset if offset < 0.0 else 1.0
    p_odour = 0.5 + (p_odour - 0.5) * blurred
    missed = min(1.0, max(0.0, w["missed_fraction"]))
    swapped = min(1.0, max(0.0, w["misassigned_fraction"]))
    credited = min(1.0, max(0.0, w["credited_to_odour_fraction"]))
    choosers = d["rows_run"] * d["responding"] * reached * (1.0 - missed)
    odour = choosers * (p_odour * (1.0 - swapped) + (1.0 - p_odour) * swapped)
    control = choosers - odour
    moved = credited * control
    odour = odour + moved
    control = control - moved
    return (odour - control) / max(1.0, d["sheet_rows"])

FLAT = 0.3
