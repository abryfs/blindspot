NAME = "Two-photon GCaMP imaging, head-fixed mouse"
SUMMARY = "A head-fixed awake mouse expressing GCaMP views drifting gratings while previously mapped layer 2/3 cells in visual cortex are imaged through a cranial window with a tunable two-photon laser. The movie is registered, cell traces are extracted and aligned to the stimulus, and the result is the mean stimulus-evoked dF/F in percent, with weak responses that do not clear the noise counted towards zero."
STEPS = [
    {"id": "s1", "does": "Tune the warmed-up laser to 920 nm and measure power under the objective to make the power table"},
    {"id": "s2", "does": "Clamp the mouse's headplate on the running wheel and let it settle"},
    {"id": "s3", "does": "Add immersion water, lower the objective over the window, level the window and fit the light shield"},
    {"id": "s4", "does": "Zero the stage at the brain surface, go down to the mapped cells and match the field to the reference image"},
    {"id": "s5", "does": "Switch on the PMT, record a dark frame with the shutter closed, and set the imaging power"},
    {"id": "s6", "does": "Place the stimulus monitor in front of the eye and test the stimulus trigger"},
    {"id": "s7", "does": "Start the 20 minute recording with gratings and blank trials"},
    {"id": "s8", "does": "Stop the recording, register the movie, extract the cells and read the mean evoked dF/F"},
]


def start():
    w = {
        "laser_nm": 800.0,
        "laser_cal_off_nm": 0.0,
        "pulse_fs": 140.0,
        "laser_w": 1.5,
        "path_trans": 0.1,
        "pockels_bias_pct": 0.0,
        "meter_gain": 1.0,
        "plate_play_um": 0.5,
        "arousal": 1.0,
        "expression": 1.0,
        "water_fill": 0.0,
        "window_tilt_deg": 0.5,
        "window_trans": 1.0,
        "leak_counts": 2.0,
        "stage_scale": 1.0,
        "pia_zero_err_um": 0.0,
        "depth_um": 0.0,
        "fov_shift_um": 0.0,
        "pmt_sens": 1.0,
        "pmt_gain": 0.0,
        "pmt_offset_counts": 100.0,
        "monitor_cd": 40.0,
        "monitor_dist_cm": 60.0,
        "eye_clear": 1.0,
        "stim_lag_ms": 25.0,
        "brain_motion_um": 1.5,
        "bleach_per_min": 0.005,
        "missed_ttls": 0.0,
        "roi_shift_px": 0.0,
        "neuropil_frac": 0.7,
        "mislabelled_frac": 0.0,
    }
    d = {
        "set_nm": 920.0,
        "test_pct": 20.0,
        "mw_per_pct": 1.5,
        "want_mw": 40.0,
        "pct": 0.0,
        "set_depth_um": 200.0,
        "pmt_set": 1.0,
        "dark_counts": 0.0,
        "set_dist_cm": 20.0,
        "lag_assumed_ms": 25.0,
        "run_min": 20.0,
        "frame_hz": 30.0,
        "recording": 0.0,
        "neuropil_coef": 0.7,
        "rec_signal": 0.0,
        "rec_back": 0.0,
        "rec_gain": 0.0,
        "rec_overlap": 0.0,
        "rec_drive": 0.0,
        "rec_slip_s": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["laser_nm", "laser_cal_off_nm", "pulse_fs", "laser_w", "path_trans", "pockels_bias_pct", "meter_gain"],
    "s2": ["plate_play_um", "arousal", "expression"],
    "s3": ["water_fill", "window_tilt_deg", "window_trans", "leak_counts"],
    "s4": ["stage_scale", "pia_zero_err_um", "depth_um", "fov_shift_um"],
    "s5": ["pmt_sens", "pmt_gain", "pmt_offset_counts"],
    "s6": ["monitor_cd", "monitor_dist_cm", "eye_clear", "stim_lag_ms"],
    "s7": ["brain_motion_um", "bleach_per_min", "missed_ttls"],
    "s8": ["roi_shift_px", "neuropil_frac", "mislabelled_frac"],
}

TYPICAL = {
    "laser_nm": 1.0,
    "laser_cal_off_nm": 1.0,
    "pulse_fs": 10.0,
    "laser_w": 0.03,
    "path_trans": 0.003,
    "pockels_bias_pct": 0.3,
    "meter_gain": 0.03,
    "plate_play_um": 0.5,
    "arousal": 0.07,
    "expression": 0.1,
    "water_fill": 0.03,
    "window_tilt_deg": 0.5,
    "window_trans": 0.04,
    "leak_counts": 2.0,
    "stage_scale": 0.005,
    "pia_zero_err_um": 2.0,
    "depth_um": 1.5,
    "fov_shift_um": 2.0,
    "pmt_sens": 0.05,
    "pmt_gain": 0.03,
    "pmt_offset_counts": 2.0,
    "monitor_cd": 2.0,
    "monitor_dist_cm": 0.5,
    "eye_clear": 0.04,
    "stim_lag_ms": 5.0,
    "brain_motion_um": 0.5,
    "bleach_per_min": 0.001,
    "missed_ttls": 0.5,
    "roi_shift_px": 0.4,
    "neuropil_frac": 0.07,
    "mislabelled_frac": 0.01,
}

DRIFTS = [
    "laser_nm", "pulse_fs", "laser_w", "path_trans", "pockels_bias_pct",
    "plate_play_um", "arousal", "water_fill", "leak_counts",
    "depth_um", "fov_shift_um", "pmt_gain", "pmt_offset_counts",
    "monitor_cd", "eye_clear", "stim_lag_ms",
    "brain_motion_um", "bleach_per_min", "missed_ttls",
]


def lim(x, lo, hi):
    return max(lo, min(hi, x))


def bell(x, width):
    r = lim(x / width, -20.0, 20.0)
    return math.exp(-r * r)


def power_mw(w, pct):
    opened = lim(pct + w["pockels_bias_pct"], 0.0, 100.0) / 100.0
    full = lim(w["laser_w"], 0.0, 10.0) * 1000.0 * lim(w["path_trans"], 0.0, 1.0)
    return full * opened


def cell_signal(w, d):
    p = power_mw(w, d["pct"]) / 40.0
    water = lim(w["water_fill"], 0.0, 1.0)
    pulse = 140.0 / lim(w["pulse_fs"], 50.0, 1e6)
    depth = math.exp(-2.0 * lim(w["depth_um"] - 200.0, -200.0, 3000.0) / 150.0)
    optics = water * water * lim(w["window_trans"], 0.0, 1.2) * bell(w["window_tilt_deg"], 6.0)
    dye = lim(w["expression"], 0.0, 20.0) * bell(w["laser_nm"] - 925.0, 35.0)
    return 500.0 * lim(w["pmt_gain"], 0.0, 100.0) * dye * optics * pulse * p * p * depth


def background(w):
    gain = lim(w["pmt_gain"], 0.0, 100.0)
    return lim(w["pmt_offset_counts"], -8192.0, 8191.0) + gain * lim(w["leak_counts"], 0.0, 1e6)


def adc(x):
    return lim(x, -8192.0, 8191.0)


def digitised_mean(back, signal):
    return 0.5 * (adc(back + 0.5 * signal) + adc(back + 1.5 * signal))


def field_match(w, d):
    return bell(w["fov_shift_um"], 25.0) * bell(w["depth_um"] - 200.0, 15.0)


def total_motion(w):
    a = lim(w["brain_motion_um"], 0.0, 1e4)
    b = lim(w["plate_play_um"], 0.0, 1e4)
    return math.sqrt(a * a + b * b)


def bleach_rate(w, d):
    p = power_mw(w, d["pct"]) / 40.0
    return lim(lim(w["bleach_per_min"], 0.0, 10.0) * p * p, 0.0, 20.0)


def act_s1(w, d):
    w["laser_nm"] = d["set_nm"] + w["laser_cal_off_nm"]
    metered = power_mw(w, d["test_pct"]) * w["meter_gain"]
    d["mw_per_pct"] = max(1e-6, metered / d["test_pct"])


def check_s1(w, d, look):
    look("laser controller wavelength readout, nm", w["laser_nm"] - w["laser_cal_off_nm"], 917.0, 923.0)
    look("laser controller output power, W", w["laser_w"], 1.3, 1.7)
    look("thermal power meter under the objective at the test setting, mW", power_mw(w, d["test_pct"]) * w["meter_gain"], 24.0, 36.0)


def act_s2(w, d):
    pass


def check_s2(w, d, look):
    look("movement seen when the clamped headplate is nudged, um", w["plate_play_um"], -1.0, 50.0)
    look("alertness judged on the behaviour camera, 1 is normal", w["arousal"], 0.6, 1.4)


def act_s3(w, d):
    w["water_fill"] = 1.0


def check_s3(w, d, look):
    seen = w["expression"] * w["window_trans"] * lim(w["water_fill"], 0.0, 1.0)
    look("widefield fluorescence through the objective, relative to last session", seen, 0.5, 1.7)
    slope = math.tan(math.radians(lim(w["window_tilt_deg"], -80.0, 80.0)))
    look("focus height difference across 500 um of window, um", 500.0 * slope, -25.0, 25.0)


def act_s4(w, d):
    w["depth_um"] = d["set_depth_um"] * w["stage_scale"] + w["pia_zero_err_um"]


def check_s4(w, d, look):
    scale = w["stage_scale"]
    if abs(scale) < 1e-6:
        scale = 1e-6
    look("stage depth readout from the surface zero, um", (w["depth_um"] - w["pia_zero_err_um"]) / scale, 190.0, 210.0)
    look("correlation of the live field with the reference image", 0.9 * field_match(w, d), 0.6, 1.0)


def act_s5(w, d):
    w["pmt_gain"] = d["pmt_set"] * w["pmt_sens"]
    d["dark_counts"] = adc(background(w))
    d["pct"] = lim(d["want_mw"] / d["mw_per_pct"], 0.0, 100.0)


def check_s5(w, d, look):
    back = background(w)
    signal = cell_signal(w, d)
    look("mean of a frame with the laser shutter closed, counts", adc(back), 70.0, 140.0)
    look("power shown by the software from the power table, mW", d["pct"] * d["mw_per_pct"], 20.0, 60.0)
    look("mean live brightness of the cells, counts", digitised_mean(back, signal), 300.0, 1500.0)
    look("brightest pixels in the live histogram, counts", adc(back + 4.0 * signal), 600.0, 7500.0)


def act_s6(w, d):
    w["monitor_dist_cm"] = d["set_dist_cm"]


def check_s6(w, d, look):
    look("tape measure from eye to screen, cm", w["monitor_dist_cm"], 18.0, 22.0)
    look("photodiode on the screen corner, V", lim(0.02 * w["monitor_cd"], 0.0, 5.0), 0.5, 1.2)
    look("photodiode edge after the stimulus trigger, ms", w["stim_lag_ms"], 5.0, 60.0)
    look("clear fraction of the eye on the eye camera", w["eye_clear"], 0.7, 1.2)


def act_s7(w, d):
    d["recording"] = 1.0


def check_s7(w, d, look):
    look("live mean brightness in the first minute, counts", digitised_mean(background(w), cell_signal(w, d)), 300.0, 1500.0)
    look("frame shifts from online registration, um rms", total_motion(w), -0.1, 6.0, stops=False)


def act_s8(w, d):
    rate = bleach_rate(w, d)
    span = rate * d["run_min"]
    kept = (1.0 - math.exp(-span)) / span if span > 1e-6 else 1.0
    d["rec_signal"] = cell_signal(w, d) * kept
    d["rec_back"] = background(w)
    d["rec_gain"] = lim(w["pmt_gain"], 0.0, 100.0)
    d["rec_overlap"] = field_match(w, d) * bell(0.3 * total_motion(w), 5.0)
    light = lim(w["monitor_cd"], 0.0, 1e5) * lim(w["eye_clear"], 0.0, 1.0)
    seen = light / (light + 5.0)
    size = bell(math.log(lim(w["monitor_dist_cm"], 0.01, 1e5) / 20.0), 0.7)
    over = max(0.0, (power_mw(w, d["pct"]) - 100.0) / 50.0)
    healthy = 1.0 / (1.0 + over * over)
    d["rec_drive"] = seen * size * healthy * lim(w["arousal"], 0.0, 1.3)
    lag_s = (w["stim_lag_ms"] - d["lag_assumed_ms"]) / 1000.0
    d["rec_slip_s"] = lag_s + 0.5 * w["missed_ttls"] / d["frame_hz"]
    d["recording"] = 0.0


def check_s8(w, d, look):
    look("frames in the movie file minus frame pulses on the DAQ", w["missed_ttls"], -2.5, 2.5)
    look("brightness of the last minute over the first", math.exp(-bleach_rate(w, d) * d["run_min"]), 0.7, 1.05, stops=False)
    look("correlation of the registered mean image with the reference", 0.9 * d["rec_overlap"], 0.5, 1.0, stops=False)


def result(w, d, effect):
    signal = d["rec_signal"]
    back = d["rec_back"]
    mask = d["rec_overlap"] * bell(w["roi_shift_px"], 4.0)
    timing = max(0.0, 1.0 - abs(d["rec_slip_s"]) / 2.0)
    labels = 1.0 - 2.0 * lim(w["mislabelled_frac"], 0.0, 1.0)
    rise = 0.35 * effect * d["rec_drive"] * mask * timing * labels
    f_blank = digitised_mean(back, signal)
    f_stim = digitised_mean(back, signal * (1.0 + rise))
    surround = 0.4 * signal * (lim(w["neuropil_frac"], 0.0, 100.0) - d["neuropil_coef"])
    baseline = max(50.0, f_blank - d["dark_counts"] + surround)
    change = f_stim - f_blank
    light = signal + d["rec_gain"] * lim(w["leak_counts"], 0.0, 1e6)
    variance = d["rec_gain"] * light + 100.0
    clarity = change * change / variance
    found = clarity / (clarity + 1.0)
    return 100.0 * change / baseline * found


FLAT = 12.0
