NAME = "Skin conductance recording during a picture-viewing task"
SUMMARY = "A constant-voltage amplifier records skin conductance from two gelled finger electrodes while a participant views arousing and neutral pictures on a screen. Picture markers are stored with the trace, and the software scores the conductance response after each marker. The result is the mean response to arousing pictures minus the mean response to neutral pictures, in microsiemens."
STEPS = [
    {"id": "s1", "does": "Zero the amplifier with the input open and calibrate it on a 100 kohm reference resistor"},
    {"id": "s2", "does": "Clean the finger sites, fill the Ag/AgCl electrodes with isotonic gel and tape them on"},
    {"id": "s3", "does": "Seat the participant in the temperature-controlled room and rest ten minutes while the gel soaks in"},
    {"id": "s4", "does": "Connect the leads, set the input range and check the resting level and a deep-breath response"},
    {"id": "s5", "does": "Set the screen and chair, and test the picture markers with a photodiode"},
    {"id": "s6", "does": "Run the task with arousing and neutral pictures while the trace is recorded"},
    {"id": "s7", "does": "Stop the recording, save the file, look over the whole trace and recheck the reference resistor"},
    {"id": "s8", "does": "Smooth the trace, score the response after each marker and read the arousing minus neutral difference"},
]

def start():
    w = {
        "exc_volt_v": 0.5,
        "meter_off_v": 0.0,
        "amp_zero_us": 0.0,
        "amp_gain_err": 0.0,
        "ref_resistor_kohm": 100.0,
        "electrode_area_cm2": 0.0,
        "electrode_contact_frac": 0.0,
        "gel_salt_molar": 0.05,
        "electrode_bias_mv": 0.0,
        "skin_residue_frac": 0.0,
        "site_off_cm": 0.0,
        "room_temp_c": 21.0,
        "room_thermostat_off_c": 0.0,
        "room_humidity_pct": 45.0,
        "gel_soak_min": 0.0,
        "lead_series_kohm": 0.5,
        "lead_leak_us": 0.0,
        "mains_pickup_us": 0.02,
        "adc_top_us": 50.0,
        "marker_lag_s": 0.03,
        "clock_rate_err": 0.0,
        "screen_lum_cd": 0.0,
        "view_distance_cm": 100.0,
        "hand_motion_us": 0.05,
        "trial_interval_s": 0.0,
        "arousing_shown": 0.0,
        "neutral_shown": 0.0,
        "label_swap_frac": 0.0,
        "file_saved_frac": 1.0,
        "file_marker_shift_s": 0.0,
        "score_window_err_s": 0.0,
        "smooth_width_s": 0.0,
        "artefact_missed_frac": 0.1,
    }
    d = {
        "ref_nominal_us": 10.0,
        "stored_zero_us": 0.0,
        "stored_gain": 1.0,
        "collar_area_cm2": 0.5,
        "room_set_c": 23.0,
        "rest_set_min": 10.0,
        "range_set_us": 40.0,
        "brightness_set_pct": 100.0,
        "distance_set_cm": 70.0,
        "interval_set_s": 12.0,
        "trials_per_kind": 20.0,
        "markers_sent": 0.0,
        "smooth_set_s": 0.25,
        "min_response_us": 0.02,
        "rec_level_us": 0.0,
        "rec_slope": 0.0,
        "rec_headroom_us": 0.0,
        "rec_pickup_us": 0.0,
        "rec_motion_us": 0.0,
        "rec_stim": 0.0,
        "rec_lag_s": 0.0,
        "rec_swap": 0.0,
        "rec_arousing_part": 0.0,
        "rec_neutral_part": 0.0,
        "rejected_pct": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["exc_volt_v", "meter_off_v", "amp_zero_us", "amp_gain_err", "ref_resistor_kohm"],
    "s2": ["electrode_area_cm2", "electrode_contact_frac", "gel_salt_molar", "electrode_bias_mv", "skin_residue_frac", "site_off_cm"],
    "s3": ["room_temp_c", "room_thermostat_off_c", "room_humidity_pct", "gel_soak_min"],
    "s4": ["lead_series_kohm", "lead_leak_us", "mains_pickup_us", "adc_top_us"],
    "s5": ["marker_lag_s", "clock_rate_err", "screen_lum_cd", "view_distance_cm"],
    "s6": ["hand_motion_us", "trial_interval_s", "arousing_shown", "neutral_shown", "label_swap_frac"],
    "s7": ["file_saved_frac", "file_marker_shift_s"],
    "s8": ["score_window_err_s", "smooth_width_s", "artefact_missed_frac"],
}

TYPICAL = {
    "exc_volt_v": 0.003,
    "meter_off_v": 0.002,
    "amp_zero_us": 0.05,
    "amp_gain_err": 0.01,
    "ref_resistor_kohm": 0.5,
    "electrode_area_cm2": 0.04,
    "electrode_contact_frac": 0.05,
    "gel_salt_molar": 0.005,
    "electrode_bias_mv": 1.0,
    "skin_residue_frac": 0.05,
    "site_off_cm": 0.3,
    "room_temp_c": 0.7,
    "room_thermostat_off_c": 0.7,
    "room_humidity_pct": 5.0,
    "gel_soak_min": 1.0,
    "lead_series_kohm": 0.3,
    "lead_leak_us": 0.05,
    "mains_pickup_us": 0.02,
    "adc_top_us": 0.5,
    "marker_lag_s": 0.02,
    "clock_rate_err": 0.0001,
    "screen_lum_cd": 8.0,
    "view_distance_cm": 4.0,
    "hand_motion_us": 0.05,
    "trial_interval_s": 0.2,
    "arousing_shown": 1.0,
    "neutral_shown": 1.0,
    "label_swap_frac": 0.02,
    "file_saved_frac": 0.02,
    "file_marker_shift_s": 0.05,
    "score_window_err_s": 0.1,
    "smooth_width_s": 0.05,
    "artefact_missed_frac": 0.05,
}

DRIFTS = [
    "exc_volt_v",
    "amp_zero_us",
    "amp_gain_err",
    "electrode_contact_frac",
    "electrode_bias_mv",
    "room_temp_c",
    "room_humidity_pct",
    "lead_series_kohm",
    "lead_leak_us",
    "mains_pickup_us",
    "marker_lag_s",
    "clock_rate_err",
    "screen_lum_cd",
    "view_distance_cm",
    "hand_motion_us",
]

LIMITS = {
    "exc_volt_v": [0.0, 1.2],
    "meter_off_v": [-0.5, 0.5],
    "amp_zero_us": [-20.0, 20.0],
    "amp_gain_err": [-1.0, 1.0],
    "ref_resistor_kohm": [1.0, 10000.0],
    "electrode_area_cm2": [0.0, 3.0],
    "electrode_contact_frac": [0.0, 1.0],
    "gel_salt_molar": [0.0, 5.0],
    "electrode_bias_mv": [-300.0, 300.0],
    "skin_residue_frac": [0.0, 1.0],
    "site_off_cm": [0.0, 15.0],
    "room_temp_c": [10.0, 35.0],
    "room_thermostat_off_c": [-10.0, 10.0],
    "room_humidity_pct": [0.0, 100.0],
    "gel_soak_min": [0.0, 120.0],
    "lead_series_kohm": [0.0, 1000000.0],
    "lead_leak_us": [0.0, 1000.0],
    "mains_pickup_us": [0.0, 50.0],
    "adc_top_us": [0.0, 100.0],
    "marker_lag_s": [-10.0, 10.0],
    "clock_rate_err": [-0.05, 0.05],
    "screen_lum_cd": [0.0, 400.0],
    "view_distance_cm": [20.0, 400.0],
    "hand_motion_us": [0.0, 40.0],
    "trial_interval_s": [0.0, 120.0],
    "arousing_shown": [0.0, 40.0],
    "neutral_shown": [0.0, 40.0],
    "label_swap_frac": [0.0, 1.0],
    "file_saved_frac": [0.0, 1.0],
    "file_marker_shift_s": [-60.0, 60.0],
    "score_window_err_s": [-10.0, 10.0],
    "smooth_width_s": [0.0, 30.0],
    "artefact_missed_frac": [0.0, 1.0],
}

def act_s1(w, d):
    ref_us = 1000.0 / max(w["ref_resistor_kohm"], 0.001)
    open_raw = w["amp_zero_us"]
    ref_raw = (1.0 + w["amp_gain_err"]) * ref_us * w["exc_volt_v"] / 0.5 + w["amp_zero_us"]
    span = ref_raw - open_raw
    d["stored_zero_us"] = open_raw
    d["stored_gain"] = d["ref_nominal_us"] / span if span > 0.1 else 1.0

def check_s1(w, d, look):
    look("excitation voltage on the handheld meter, V", w["exc_volt_v"] + w["meter_off_v"], 0.48, 0.52)
    look("amplifier reading with the input open, uS", w["amp_zero_us"], -0.5, 0.5)
    look("calibration factor found on the reference resistor", d["stored_gain"], 0.95, 1.05)

def act_s2(w, d):
    w["electrode_area_cm2"] = d["collar_area_cm2"]
    w["electrode_contact_frac"] = 1.0

def check_s2(w, d, look):
    look("voltage between the electrode pair face to face in gel, mV", w["electrode_bias_mv"], -5.0, 5.0)

def act_s3(w, d):
    w["room_temp_c"] = min(35.0, max(10.0, d["room_set_c"] + w["room_thermostat_off_c"]))
    w["gel_soak_min"] = d["rest_set_min"]

def check_s3(w, d, look):
    look("room temperature on the thermostat display, C", w["room_temp_c"] - w["room_thermostat_off_c"], 21.0, 25.0)
    look("room humidity on the hygrometer, %", w["room_humidity_pct"], 25.0, 65.0, stops=False)
    look("time since the electrodes went on, by the clock, min", w["gel_soak_min"], 8.0, 20.0)

def act_s4(w, d):
    w["adc_top_us"] = d["range_set_us"]

def check_s4(w, d, look):
    off = min(50.0, max(0.0, abs(w["site_off_cm"])))
    salt = min(10.0, max(0.0, w["gel_salt_molar"]))
    soak = min(1000.0, max(0.0, w["gel_soak_min"]))
    k = max(0.0, w["electrode_area_cm2"]) / 0.5
    k = k * min(1.0, max(0.0, w["electrode_contact_frac"]))
    k = k * min(1.0, max(0.0, 1.0 - w["skin_residue_frac"]))
    k = k * (0.15 + 0.85 * math.exp(-off * off / 9.0))
    k = k * min(2.5, (salt / 0.05) ** 0.2)
    k = k * min(1.6, max(0.1, 1.0 + 0.04 * (w["room_temp_c"] - 23.0)))
    k = k * min(1.3, max(0.7, 1.0 + 0.004 * (w["room_humidity_pct"] - 45.0)))
    k = k * (1.0 - math.exp(-soak / 3.0))
    series = max(0.0, w["lead_series_kohm"]) / 1000.0
    drive = (1.0 + w["amp_gain_err"]) * (w["exc_volt_v"] + w["electrode_bias_mv"] / 1000.0) / 0.5
    shown = []
    for skin in (8.0 * k, 9.0 * k):
        through = skin / (1.0 + skin * series) + w["lead_leak_us"]
        raw = min(w["adc_top_us"], max(-1.0, through * drive + w["amp_zero_us"]))
        shown.append((raw - d["stored_zero_us"]) * d["stored_gain"])
    look("resting skin conductance level on the screen, uS", shown[0], 2.0, 20.0)
    look("rise after a deep breath, uS", shown[1] - shown[0], 0.3, 5.0)
    look("fast ripple on the unsmoothed trace, uS", abs(w["mains_pickup_us"] * (1.0 + w["amp_gain_err"]) * d["stored_gain"]), 0.0, 0.15)

def act_s5(w, d):
    w["screen_lum_cd"] = 1.2 * d["brightness_set_pct"]
    w["view_distance_cm"] = d["distance_set_cm"]

def check_s5(w, d, look):
    look("photodiode onset after the marker in the test run, s", w["marker_lag_s"], -0.02, 0.1)
    look("eye to screen distance by tape measure, cm", w["view_distance_cm"], 60.0, 80.0)

def act_s6(w, d):
    w["trial_interval_s"] = d["interval_set_s"]
    w["arousing_shown"] = d["trials_per_kind"]
    w["neutral_shown"] = d["trials_per_kind"]
    d["markers_sent"] = 2.0 * d["trials_per_kind"]

def check_s6(w, d, look):
    off = min(50.0, max(0.0, abs(w["site_off_cm"])))
    salt = min(10.0, max(0.0, w["gel_salt_molar"]))
    soak = min(1000.0, max(0.0, w["gel_soak_min"]))
    k = max(0.0, w["electrode_area_cm2"]) / 0.5
    k = k * min(1.0, max(0.0, w["electrode_contact_frac"]))
    k = k * min(1.0, max(0.0, 1.0 - w["skin_residue_frac"]))
    k = k * (0.15 + 0.85 * math.exp(-off * off / 9.0))
    k = k * min(2.5, (salt / 0.05) ** 0.2)
    k = k * min(1.6, max(0.1, 1.0 + 0.04 * (w["room_temp_c"] - 23.0)))
    k = k * min(1.3, max(0.7, 1.0 + 0.004 * (w["room_humidity_pct"] - 45.0)))
    k = k * (1.0 - math.exp(-soak / 3.0))
    series = max(0.0, w["lead_series_kohm"]) / 1000.0
    drive = (1.0 + w["amp_gain_err"]) * (w["exc_volt_v"] + w["electrode_bias_mv"] / 1000.0) / 0.5
    skin = 8.0 * k
    through = skin / (1.0 + skin * series) + w["lead_leak_us"]
    raw = min(w["adc_top_us"], max(-1.0, through * drive + w["amp_zero_us"]))
    look("skin conductance level on the live trace, uS", (raw - d["stored_zero_us"]) * d["stored_gain"], 1.0, 30.0)
    look("sudden jumps on the live trace, uS", abs(w["hand_motion_us"] * (1.0 + w["amp_gain_err"]) * d["stored_gain"]), 0.0, 1.0, stops=False)

def act_s7(w, d):
    off = min(50.0, max(0.0, abs(w["site_off_cm"])))
    salt = min(10.0, max(0.0, w["gel_salt_molar"]))
    soak = min(1000.0, max(0.0, w["gel_soak_min"]))
    k = max(0.0, w["electrode_area_cm2"]) / 0.5
    k = k * min(1.0, max(0.0, w["electrode_contact_frac"]))
    k = k * min(1.0, max(0.0, 1.0 - w["skin_residue_frac"]))
    k = k * (0.15 + 0.85 * math.exp(-off * off / 9.0))
    k = k * min(2.5, (salt / 0.05) ** 0.2)
    k = k * min(1.6, max(0.1, 1.0 + 0.04 * (w["room_temp_c"] - 23.0)))
    k = k * min(1.3, max(0.7, 1.0 + 0.004 * (w["room_humidity_pct"] - 45.0)))
    k = k * (1.0 - math.exp(-soak / 3.0))
    series = max(0.0, w["lead_series_kohm"]) / 1000.0
    drive = (1.0 + w["amp_gain_err"]) * (w["exc_volt_v"] + w["electrode_bias_mv"] / 1000.0) / 0.5
    skin = 8.0 * k
    loss = 1.0 + skin * series
    raw = min(w["adc_top_us"], max(-1.0, (skin / loss + w["lead_leak_us"]) * drive + w["amp_zero_us"]))
    d["rec_level_us"] = (raw - d["stored_zero_us"]) * d["stored_gain"]
    d["rec_slope"] = k / (loss * loss) * drive * d["stored_gain"]
    d["rec_headroom_us"] = max(0.0, w["adc_top_us"] - raw) * d["stored_gain"]
    d["rec_pickup_us"] = abs(w["mains_pickup_us"] * (1.0 + w["amp_gain_err"]) * d["stored_gain"])
    d["rec_motion_us"] = abs(w["hand_motion_us"] * (1.0 + w["amp_gain_err"]) * d["stored_gain"])
    lum = max(0.0, w["screen_lum_cd"])
    interval = min(1000.0, max(0.0, w["trial_interval_s"]))
    seen = lum / (lum + 20.0) * 140.0 / 120.0
    seen = seen * min(1.2, 70.0 / max(1.0, w["view_distance_cm"]))
    d["rec_stim"] = seen * (1.0 - math.exp(-interval / 3.0))
    half_session_s = d["trials_per_kind"] * interval
    d["rec_lag_s"] = w["marker_lag_s"] + w["clock_rate_err"] * half_session_s
    d["rec_swap"] = min(1.0, max(0.0, w["label_swap_frac"]))
    planned = max(1.0, d["trials_per_kind"])
    d["rec_arousing_part"] = min(1.0, max(0.0, w["arousing_shown"] / planned))
    d["rec_neutral_part"] = min(1.0, max(0.0, w["neutral_shown"] / planned))

def check_s7(w, d, look):
    saved = min(1.0, max(0.0, w["file_saved_frac"]))
    look("skin conductance level over the recorded trace, uS", d["rec_level_us"], 1.0, 30.0)
    look("largest sudden jump on the recorded trace, uS", d["rec_motion_us"], 0.0, 1.5, stops=False)
    look("markers found in the saved file", d["markers_sent"] * saved, 38.0, 40.0)
    look("length of the saved trace, min", d["markers_sent"] * w["trial_interval_s"] * saved / 60.0, 7.5, 9.0)
    ref_us = 1000.0 / max(w["ref_resistor_kohm"], 0.001)
    ref_raw = (1.0 + w["amp_gain_err"]) * ref_us * w["exc_volt_v"] / 0.5 + w["amp_zero_us"]
    look("reference resistor read again after the run, uS", (ref_raw - d["stored_zero_us"]) * d["stored_gain"], 9.5, 10.5, stops=False)

def act_s8(w, d):
    w["smooth_width_s"] = d["smooth_set_s"]
    missed = min(1.0, max(0.0, w["artefact_missed_frac"]))
    d["rejected_pct"] = 100.0 * min(1.0, d["rec_motion_us"] / 2.0) * (1.0 - missed)

def check_s8(w, d, look):
    look("trials rejected as artefact, %", d["rejected_pct"], 0.0, 25.0)
    early = 1.0 + w["score_window_err_s"]
    late = 5.0 + w["score_window_err_s"]
    peak = 3.0 + d["rec_lag_s"] + w["file_marker_shift_s"]
    look("median time of the scored peak after the marker, s", min(late, max(early, peak)), 2.0, 4.5, stops=False)

def result(w, d, effect):
    saved = min(1.0, max(0.0, w["file_saved_frac"]))
    if saved * d["trials_per_kind"] < 1.0 or d["rejected_pct"] >= 99.9:
        return 0.0
    lag = d["rec_lag_s"] + w["file_marker_shift_s"] - w["score_window_err_s"]
    beyond = min(50.0, max(0.0, abs(lag) - 1.0))
    caught = math.exp(-beyond * beyond)
    width = min(1000.0, max(0.0, w["smooth_width_s"]))
    smoothing = 1.0 / (1.0 + (width / 1.5) * (width / 1.5))
    ripple = d["rec_pickup_us"] * 0.02 / (0.02 + width)
    missed = min(1.0, max(0.0, w["artefact_missed_frac"]))
    early_trials = 1.0 + 0.15 * (1.0 - saved)
    jump = d["rec_motion_us"] * smoothing
    sizes = []
    for skin_rise, part in ((0.15 + 0.45 * effect, d["rec_arousing_part"]), (0.15, d["rec_neutral_part"])):
        rise = skin_rise * d["rec_stim"] * early_trials * d["rec_slope"]
        rise = min(d["rec_headroom_us"], max(0.0, rise)) * smoothing * caught
        with_picture = max(rise, ripple)
        with_picture = (1.0 - missed) * with_picture + missed * max(with_picture, jump)
        without = (1.0 - missed) * ripple + missed * max(ripple, jump)
        if with_picture < d["min_response_us"]:
            with_picture = 0.0
        if without < d["min_response_us"]:
            without = 0.0
        sizes.append(part * with_picture + (1.0 - part) * without)
    swap = d["rec_swap"]
    marked_arousing = (1.0 - swap) * sizes[0] + swap * sizes[1]
    marked_neutral = (1.0 - swap) * sizes[1] + swap * sizes[0]
    return marked_arousing - marked_neutral

FLAT = 0.15
