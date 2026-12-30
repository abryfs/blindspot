NAME = "Visual oddball EEG session"
SUMMARY = "One participant watches frequent standard pictures and rare target pictures while scalp EEG is recorded, and presses a button for each target. The epochs are cleaned and averaged, and the P300 difference between targets and standards at electrode Pz is measured. The result is that difference divided by its standard error, a t-like score."
STEPS = [
    {"id": "s1", "does": "Switch on the amplifier, run its internal calibration signal and a shorted-input noise test"},
    {"id": "s2", "does": "Measure the head with a tape, choose a cap size and place the cap with Cz at the midpoint"},
    {"id": "s3", "does": "Gel the electrodes until the impedance display reaches the goal and look at the live traces"},
    {"id": "s4", "does": "Run the stimulus script briefly with a photodiode on the screen and store the picture delay"},
    {"id": "s5", "does": "Instruct the participant and run a practice block with the button box"},
    {"id": "s6", "does": "Record the oddball block of 80 targets and 320 standards with trigger codes"},
    {"id": "s7", "does": "Filter the recording, cut epochs using the stored delay and reject artefacts"},
    {"id": "s8", "does": "Average the epochs and measure the target minus standard difference at Pz in the fixed window"},
]


def start():
    w = {
        "amp_gain_rel": 1.0,
        "cal_source_rel": 1.0,
        "amp_noise_uv": 0.5,
        "head_circ_cm": 56.0,
        "tape_off_cm": 0.0,
        "cap_shift_cm": 0.0,
        "z_active_kohm": 40.0,
        "z_ref_kohm": 40.0,
        "z_meter_rel": 1.0,
        "bridge_frac": 0.0,
        "screen_delay_ms": 18.0,
        "delay_jitter_ms": 1.0,
        "photodiode_lag_ms": 0.0,
        "code_shuffle_frac": 0.0,
        "task_grasp": 1.0,
        "button_miss_frac": 0.0,
        "alertness": 1.0,
        "p3_true_uv": 10.0,
        "background_uv": 10.0,
        "slow_drift_uv": 4.0,
        "line_uv": 2.0,
        "blink_frac": 0.1,
        "trigger_loss_frac": 0.0,
        "highpass_hz": 0.0,
        "epoch_shift_ms": 0.0,
        "kept_targets": 0.0,
        "kept_standards": 0.0,
        "peak_latency_ms": 390.0,
    }
    d = {
        "cal_nominal_uv": 100.0,
        "half_head_cm": 18.0,
        "tape_circ_cm": 0.0,
        "cap_size_cm": 56.0,
        "z_goal_kohm": 5.0,
        "delay_ms": 0.0,
        "targets_planned": 80.0,
        "standards_planned": 320.0,
        "target_codes": 0.0,
        "standard_codes": 0.0,
        "highpass_set_hz": 0.1,
        "reject_uv": 100.0,
        "window_low_ms": 300.0,
        "window_high_ms": 500.0,
    }
    return w, d


OWNS = {
    "s1": ["amp_gain_rel", "cal_source_rel", "amp_noise_uv"],
    "s2": ["head_circ_cm", "tape_off_cm", "cap_shift_cm"],
    "s3": ["z_active_kohm", "z_ref_kohm", "z_meter_rel", "bridge_frac"],
    "s4": ["screen_delay_ms", "delay_jitter_ms", "photodiode_lag_ms", "code_shuffle_frac"],
    "s5": ["task_grasp", "button_miss_frac"],
    "s6": ["alertness", "p3_true_uv", "background_uv", "slow_drift_uv", "line_uv", "blink_frac", "trigger_loss_frac"],
    "s7": ["highpass_hz", "epoch_shift_ms", "kept_targets", "kept_standards"],
    "s8": ["peak_latency_ms"],
}

TYPICAL = {
    "amp_gain_rel": 0.01,
    "cal_source_rel": 0.01,
    "amp_noise_uv": 0.1,
    "head_circ_cm": 0.5,
    "tape_off_cm": 0.2,
    "cap_shift_cm": 0.5,
    "z_active_kohm": 2.0,
    "z_ref_kohm": 2.0,
    "z_meter_rel": 0.05,
    "bridge_frac": 0.03,
    "screen_delay_ms": 2.0,
    "delay_jitter_ms": 1.0,
    "photodiode_lag_ms": 1.0,
    "code_shuffle_frac": 0.01,
    "task_grasp": 0.05,
    "button_miss_frac": 0.02,
    "alertness": 0.1,
    "p3_true_uv": 1.5,
    "background_uv": 1.5,
    "slow_drift_uv": 2.0,
    "line_uv": 2.0,
    "blink_frac": 0.05,
    "trigger_loss_frac": 0.005,
    "highpass_hz": 0.02,
    "epoch_shift_ms": 2.0,
    "kept_targets": 3.0,
    "kept_standards": 10.0,
    "peak_latency_ms": 20.0,
}

DRIFTS = [
    "amp_gain_rel",
    "amp_noise_uv",
    "cap_shift_cm",
    "z_active_kohm",
    "z_ref_kohm",
    "bridge_frac",
    "screen_delay_ms",
    "delay_jitter_ms",
    "task_grasp",
    "button_miss_frac",
]


def act_s1(w, d):
    pass


def check_s1(w, d, look):
    look("internal calibration amplitude, uV", d["cal_nominal_uv"] * w["cal_source_rel"] * w["amp_gain_rel"], 95.0, 105.0)
    look("shorted-input noise, uV rms", abs(w["amp_noise_uv"] * w["amp_gain_rel"]), 0.0, 1.0)


def act_s2(w, d):
    d["tape_circ_cm"] = w["head_circ_cm"] + w["tape_off_cm"]
    if d["tape_circ_cm"] < 55.0:
        d["cap_size_cm"] = 54.0
    elif d["tape_circ_cm"] < 57.0:
        d["cap_size_cm"] = 56.0
    else:
        d["cap_size_cm"] = 58.0


def check_s2(w, d, look):
    look("head circumference by tape, cm", w["head_circ_cm"] + w["tape_off_cm"], 52.0, 60.0)
    look("nasion to Cz by tape, cm", d["half_head_cm"] + w["cap_shift_cm"] + w["tape_off_cm"], 17.0, 19.0)


def act_s3(w, d):
    meter = max(0.01, min(100.0, w["z_meter_rel"]))
    w["z_active_kohm"] = d["z_goal_kohm"] / meter
    w["z_ref_kohm"] = d["z_goal_kohm"] / meter


def check_s3(w, d, look):
    look("impedance display at Pz, kOhm", w["z_active_kohm"] * w["z_meter_rel"], 0.0, 10.0)
    look("impedance display at reference, kOhm", w["z_ref_kohm"] * w["z_meter_rel"], 0.0, 10.0)
    contact = 1.0 - max(0.0, min(1.0, w["bridge_frac"]))
    look("eyes-closed alpha on the live Pz trace, uV", 20.0 * contact * w["amp_gain_rel"], 5.0, 60.0)


def act_s4(w, d):
    d["delay_ms"] = w["screen_delay_ms"] + w["photodiode_lag_ms"]


def check_s4(w, d, look):
    look("photodiode delay after trigger, ms", w["screen_delay_ms"] + w["photodiode_lag_ms"], 5.0, 35.0)
    look("spread of photodiode delay, ms", abs(w["delay_jitter_ms"]), 0.0, 5.0)


def act_s5(w, d):
    pass


def check_s5(w, d, look):
    grasp = max(0.0, min(1.0, w["task_grasp"]))
    working = 1.0 - max(0.0, min(1.0, w["button_miss_frac"]))
    look("practice targets answered, percent", 100.0 * grasp * working, 80.0, 100.0)


def act_s6(w, d):
    w["alertness"] = w["alertness"] * 0.95
    received = 1.0 - max(0.0, min(1.0, w["trigger_loss_frac"]))
    d["target_codes"] = d["targets_planned"] * received
    d["standard_codes"] = d["standards_planned"] * received


def check_s6(w, d, look):
    received = 1.0 - max(0.0, min(1.0, w["trigger_loss_frac"]))
    look("target codes in the recording", d["targets_planned"] * received, 78.0, 80.0)
    grasp = max(0.0, min(1.0, w["task_grasp"]))
    alert = max(0.0, min(1.0, w["alertness"]))
    working = 1.0 - max(0.0, min(1.0, w["button_miss_frac"]))
    look("targets answered in the block, percent", 100.0 * grasp * alert * working, 75.0, 100.0, stops=False)
    z = max(0.0, min(1e7, w["z_active_kohm"])) + max(0.0, min(1e7, w["z_ref_kohm"]))
    bg = max(-1e6, min(1e6, w["background_uv"]))
    slow = max(-1e6, min(1e6, w["slow_drift_uv"]))
    line = max(-1e6, min(1e6, w["line_uv"]))
    amp = max(-1e6, min(1e6, w["amp_noise_uv"]))
    trace = math.sqrt(bg * bg + slow * slow + line * line + amp * amp + 0.09 * z * z)
    look("spread of the live Pz trace, uV rms", trace * abs(w["amp_gain_rel"]), 3.0, 40.0)
    look("impedance display at Pz after the block, kOhm", w["z_active_kohm"] * w["z_meter_rel"], 0.0, 20.0, stops=False)


def act_s7(w, d):
    w["highpass_hz"] = d["highpass_set_hz"]
    w["epoch_shift_ms"] = d["delay_ms"] - w["screen_delay_ms"]
    z = max(0.0, min(1e7, w["z_active_kohm"])) + max(0.0, min(1e7, w["z_ref_kohm"]))
    bg = max(-1e6, min(1e6, w["background_uv"]))
    slow = max(-1e6, min(1e6, w["slow_drift_uv"]))
    line = max(-1e6, min(1e6, w["line_uv"]))
    amp = max(-1e6, min(1e6, w["amp_noise_uv"]))
    gain = max(-1e6, min(1e6, w["amp_gain_rel"]))
    spread = math.sqrt(bg * bg + slow * slow + 0.01 * line * line + amp * amp + 0.09 * z * z) * abs(gain)
    ratio = d["reject_uv"] / max(1e-6, spread)
    too_big = math.exp(-0.5 * ratio * ratio)
    blink = max(0.0, min(1.0, w["blink_frac"]))
    kept = (1.0 - blink) * (1.0 - too_big)
    w["kept_targets"] = d["target_codes"] * kept
    w["kept_standards"] = d["standard_codes"] * kept


def check_s7(w, d, look):
    look("target epochs kept", w["kept_targets"], 50.0, 80.0)
    look("standard epochs kept", w["kept_standards"], 200.0, 320.0)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    z = max(0.0, min(1e7, w["z_active_kohm"])) + max(0.0, min(1e7, w["z_ref_kohm"]))
    bg = max(-1e6, min(1e6, w["background_uv"]))
    slow = max(-1e6, min(1e6, w["slow_drift_uv"]))
    amp = max(-1e6, min(1e6, w["amp_noise_uv"]))
    noise = math.sqrt(bg * bg + 0.25 * slow * slow + amp * amp + 0.09 * z * z)
    count = max(1.0, min(1e6, w["kept_targets"]))
    look("baseline noise of the averaged target wave, uV", noise * abs(w["amp_gain_rel"]) / math.sqrt(count), 0.0, 3.0)
    look("peak latency on the averaged wave, ms", w["peak_latency_ms"] - w["epoch_shift_ms"], 300.0, 500.0, stops=False)


def result(w, d, effect):
    n_t = min(1e6, w["kept_targets"])
    n_s = min(1e6, w["kept_standards"])
    if not (n_t >= 2.0 and n_s >= 2.0):
        return 0.0
    gain = max(-1e6, min(1e6, w["amp_gain_rel"]))
    z_a = max(0.0, min(1e7, w["z_active_kohm"]))
    z_r = max(0.0, min(1e7, w["z_ref_kohm"]))
    z = z_a + z_r
    bg = max(-1e6, min(1e6, w["background_uv"]))
    slow = max(-1e6, min(1e6, w["slow_drift_uv"]))
    line = max(-1e6, min(1e6, w["line_uv"]))
    amp = max(-1e6, min(1e6, w["amp_noise_uv"]))
    noise_in = bg * bg + 0.25 * slow * slow + 0.0025 * line * line + amp * amp + 0.09 * z * z
    noise = math.sqrt(noise_in * gain * gain + 0.01)
    error = noise * math.sqrt(1.0 / n_t + 1.0 / n_s)
    head = max(-1e4, min(1e4, w["head_circ_cm"]))
    shift = max(-1e4, min(1e4, w["cap_shift_cm"]))
    away = abs(shift) + 0.3 * abs(d["cap_size_cm"] - head)
    place = math.exp(-0.5 * (away / 6.0) * (away / 6.0))
    contact = (1.0 - max(0.0, min(1.0, w["bridge_frac"]))) * 200000.0 / (200000.0 + z)
    grasp = max(0.0, min(1.0, w["task_grasp"]))
    alert = max(0.0, min(1.0, w["alertness"]))
    labels = 1.0 - max(0.0, min(1.0, w["code_shuffle_frac"]))
    corner = max(0.0, min(1e4, w["highpass_hz"])) / 0.5
    passed = 1.0 / (1.0 + corner * corner)
    jitter = max(-1e6, min(1e6, w["delay_jitter_ms"]))
    width = math.sqrt(90.0 * 90.0 + jitter * jitter)
    latency = max(-1e6, min(1e6, w["peak_latency_ms"]))
    late = max(-1e6, min(1e6, w["epoch_shift_ms"]))
    centre = latency - late
    span = max(1.0, d["window_high_ms"] - d["window_low_ms"])
    upper = math.erf((d["window_high_ms"] - centre) / (width * math.sqrt(2.0)))
    lower = math.erf((d["window_low_ms"] - centre) / (width * math.sqrt(2.0)))
    window = 90.0 * math.sqrt(math.pi / 2.0) / span * (upper - lower)
    p3 = max(-1e6, min(1e6, w["p3_true_uv"]))
    signal = effect * p3 * grasp * alert * place * contact * labels * passed * window * gain
    return signal / error


FLAT = 2.0
