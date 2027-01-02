NAME = "Two-photon calcium imaging in a head-fixed mouse"
SUMMARY = "An awake mouse expressing GCaMP is head-fixed under a two-photon microscope and shown drifting gratings while neurons in visual cortex are imaged through a cranial window for twenty minutes. The movie is motion-corrected, cells are outlined and their traces are aligned to the stimulus. The result is the mean stimulus-evoked change in fluorescence, dF/F, in percent."
STEPS = [
    {"id": "s1", "does": "Tune the warmed-up laser to 920 nm and measure the power under the objective with a power meter"},
    {"id": "s2", "does": "Clamp the mouse by its head plate on the running wheel and aim the eye camera"},
    {"id": "s3", "does": "Put water on the cranial window, lower the objective and level it to the glass"},
    {"id": "s4", "does": "Close the light shield, zero the depth at the pia, go to 200 um and set laser power and PMT gain"},
    {"id": "s5", "does": "Swing the stimulus screen into place and show test gratings with the photodiode on the screen corner"},
    {"id": "s6", "does": "Start the recording and the grating sequence"},
    {"id": "s7", "does": "End the recording after twenty minutes and save the movie and the logs"},
    {"id": "s8", "does": "Motion-correct the movie, outline the cells, align the traces to the stimulus and read the mean dF/F"},
]

def start():
    w = {
        "laser_w": 1.8,
        "wavelength_nm": 800.0,
        "spectrometer_off_nm": 0.0,
        "pulse_fs": 140.0,
        "path_transmission": 0.25,
        "pockels_bias": 0.0,
        "meter_gain": 1.0,
        "headplate_play_um": 1.0,
        "arousal": 0.8,
        "eye_clear": 1.0,
        "immersion_fill": 0.0,
        "objective_tilt_deg": 0.0,
        "window_clarity": 0.9,
        "gcamp_level": 1.0,
        "pia_zero_off_um": 0.0,
        "pmt_gain": 1.0,
        "pmt_offset_counts": 50.0,
        "shield_gap": 0.01,
        "screen_cm": 60.0,
        "screen_angle_off_deg": 0.0,
        "screen_cd_m2": 0.0,
        "screen_contrast": 0.9,
        "diode_coupling": 1.0,
        "frame_rate_hz": 30.0,
        "focus_shift_um": 0.0,
        "brain_motion_um": 2.0,
        "frames_lost": 0.0,
        "stim_missing": 0.0,
        "bleach_rate": 0.05,
        "roi_on_cell": 0.85,
        "neuropil_left": 0.15,
        "align_off_s": 0.0,
    }
    d = {
        "set_nm": 920.0,
        "test_command": 0.1,
        "mw_per_command": 0.0,
        "want_mw": 30.0,
        "command": 0.0,
        "clamp_closed": 0.0,
        "water_ml": 1.0,
        "depth_set_um": 200.0,
        "offset_stored": 0.0,
        "screen_set_cm": 20.0,
        "screen_set_cd": 50.0,
        "trials": 240.0,
        "run_s": 1200.0,
        "frame_rate_meas": 0.0,
        "counts_start": 0.0,
        "counts_end": 0.0,
        "frames_rel": 0.0,
        "diode_pulses": 0.0,
        "laser_log_w": 0.0,
        "motion_um": 0.0,
        "image_match": 0.0,
        "photons_rel": 0.0,
        "signal_counts": 0.0,
        "background_counts": 0.0,
        "response": 0.0,
        "slip_s": 0.0,
        "cells_found": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["laser_w", "wavelength_nm", "spectrometer_off_nm", "pulse_fs", "path_transmission", "pockels_bias", "meter_gain"],
    "s2": ["headplate_play_um", "arousal", "eye_clear"],
    "s3": ["immersion_fill", "objective_tilt_deg", "window_clarity", "gcamp_level"],
    "s4": ["pia_zero_off_um", "pmt_gain", "pmt_offset_counts", "shield_gap"],
    "s5": ["screen_cm", "screen_angle_off_deg", "screen_cd_m2", "screen_contrast", "diode_coupling"],
    "s6": ["frame_rate_hz", "focus_shift_um", "brain_motion_um"],
    "s7": ["frames_lost", "stim_missing", "bleach_rate"],
    "s8": ["roi_on_cell", "neuropil_left", "align_off_s"],
}

TYPICAL = {
    "laser_w": 0.05,
    "wavelength_nm": 2.0,
    "spectrometer_off_nm": 2.0,
    "pulse_fs": 15.0,
    "path_transmission": 0.01,
    "pockels_bias": 0.003,
    "meter_gain": 0.04,
    "headplate_play_um": 1.0,
    "arousal": 0.1,
    "eye_clear": 0.05,
    "immersion_fill": 0.05,
    "objective_tilt_deg": 0.5,
    "window_clarity": 0.04,
    "gcamp_level": 0.1,
    "pia_zero_off_um": 10.0,
    "pmt_gain": 0.05,
    "pmt_offset_counts": 3.0,
    "shield_gap": 0.01,
    "screen_cm": 1.0,
    "screen_angle_off_deg": 5.0,
    "screen_cd_m2": 4.0,
    "screen_contrast": 0.05,
    "diode_coupling": 0.1,
    "frame_rate_hz": 0.01,
    "focus_shift_um": 2.0,
    "brain_motion_um": 1.0,
    "frames_lost": 0.0003,
    "stim_missing": 0.004,
    "bleach_rate": 0.02,
    "roi_on_cell": 0.05,
    "neuropil_left": 0.05,
    "align_off_s": 0.05,
}

DRIFTS = [
    "laser_w", "wavelength_nm", "pulse_fs", "path_transmission", "pockels_bias",
    "headplate_play_um", "arousal", "eye_clear",
    "immersion_fill", "objective_tilt_deg", "window_clarity",
    "pmt_gain", "pmt_offset_counts", "shield_gap",
    "screen_cm", "screen_angle_off_deg", "screen_cd_m2", "diode_coupling",
    "frame_rate_hz", "focus_shift_um", "brain_motion_um",
]

LIMITS = {
    "laser_w": [0.0, 4.0],
    "wavelength_nm": [680.0, 1080.0],
    "spectrometer_off_nm": [-100.0, 100.0],
    "pulse_fs": [70.0, 100000.0],
    "path_transmission": [0.0, 1.0],
    "pockels_bias": [-1.0, 1.0],
    "meter_gain": [0.0, 3.0],
    "headplate_play_um": [0.0, 1000.0],
    "arousal": [0.0, 1.0],
    "eye_clear": [0.0, 1.0],
    "immersion_fill": [0.0, 1.0],
    "objective_tilt_deg": [-30.0, 30.0],
    "window_clarity": [0.0, 1.0],
    "gcamp_level": [0.0, 5.0],
    "pia_zero_off_um": [-200.0, 500.0],
    "pmt_gain": [0.0, 10.0],
    "pmt_offset_counts": [-2000.0, 2000.0],
    "shield_gap": [0.0, 1.0],
    "screen_cm": [3.0, 150.0],
    "screen_angle_off_deg": [-180.0, 180.0],
    "screen_cd_m2": [0.0, 400.0],
    "screen_contrast": [0.0, 1.0],
    "diode_coupling": [0.0, 1.5],
    "frame_rate_hz": [0.0, 60.0],
    "focus_shift_um": [-200.0, 300.0],
    "brain_motion_um": [0.0, 500.0],
    "frames_lost": [0.0, 1.0],
    "stim_missing": [0.0, 1.0],
    "bleach_rate": [0.0, 1.0],
    "roi_on_cell": [0.0, 1.0],
    "neuropil_left": [0.0, 1.0],
    "align_off_s": [-1200.0, 1200.0],
}

def act_s1(w, d):
    w["wavelength_nm"] = d["set_nm"] + w["spectrometer_off_nm"]
    opened = min(1.0, max(0.0, d["test_command"] + w["pockels_bias"]))
    true_mw = 1000.0 * w["laser_w"] * w["path_transmission"] * opened
    d["mw_per_command"] = true_mw * w["meter_gain"] / max(0.001, d["test_command"])

def check_s1(w, d, look):
    look("laser's built-in spectrometer, nm", w["wavelength_nm"] - w["spectrometer_off_nm"], 915.0, 925.0)
    look("laser output on its internal monitor, W", w["laser_w"], 1.5, 2.2)
    opened = min(1.0, max(0.0, d["test_command"] + w["pockels_bias"]))
    look("power meter under the objective at 10 percent command, mW", 1000.0 * w["laser_w"] * w["path_transmission"] * opened * w["meter_gain"], 35.0, 55.0)

def act_s2(w, d):
    d["clamp_closed"] = 1.0

def check_s2(w, d, look):
    look("head plate movement seen when the clamp is nudged, um", w["headplate_play_um"], 0.0, 15.0)
    look("pupil area on the eye camera, fraction of the eye", (0.05 + 0.2 * w["arousal"]) * min(1.0, max(0.0, w["eye_clear"] / 0.5)), 0.12, 0.3)
    look("pupil tracker confidence", 0.95 * w["eye_clear"], 0.7, 1.0, stops=False)

def act_s3(w, d):
    w["immersion_fill"] = min(1.0, max(0.0, d["water_ml"] / 1.0))

def check_s3(w, d, look):
    look("water filling the gap under the objective by eye, fraction", w["immersion_fill"], 0.7, 1.0)
    look("tilt from the height of the glass at the field corners, deg", abs(w["objective_tilt_deg"]), 0.0, 2.5)
    look("widefield camera brightness through the window, counts", 1000.0 * w["gcamp_level"] * w["window_clarity"] / 0.9 * w["immersion_fill"], 500.0, 2000.0)

def act_s4(w, d):
    d["command"] = min(1.0, max(0.0, d["want_mw"] / max(1.0, d["mw_per_command"])))
    d["offset_stored"] = w["pmt_offset_counts"]

def check_s4(w, d, look):
    opened = min(1.0, max(0.0, d["command"] + w["pockels_bias"]))
    power = min(4000.0, max(0.0, 1000.0 * w["laser_w"] * w["path_transmission"] * opened))
    off_nm = (w["wavelength_nm"] - 920.0) / 45.0
    tilt = w["objective_tilt_deg"] / 6.0
    clear = w["window_clarity"] / 0.9
    depth = d["depth_set_um"] + w["pia_zero_off_um"]
    bright = max(0.0, w["gcamp_level"]) * clear * clear * w["immersion_fill"] * w["immersion_fill"]
    bright = bright * (power / 30.0) * (power / 30.0) * 140.0 / max(40.0, w["pulse_fs"])
    bright = bright * math.exp(-min(50.0, off_nm * off_nm)) * math.exp(-min(50.0, tilt * tilt))
    bright = bright * math.exp(max(-50.0, min(2.0, (200.0 - depth) / 100.0)))
    counts = w["pmt_gain"] * (400.0 * bright + 1000.0 * w["shield_gap"]) + w["pmt_offset_counts"]
    look("PMT counts with the PMT shutter closed", w["pmt_offset_counts"], 20.0, 80.0)
    look("mean brightness of the live image, counts", min(8191.0, max(0.0, counts)), 250.0, 900.0)

def act_s5(w, d):
    w["screen_cm"] = d["screen_set_cm"]
    w["screen_cd_m2"] = d["screen_set_cd"]

def check_s5(w, d, look):
    look("eye to screen distance by ruler, cm", w["screen_cm"], 17.0, 23.0)
    look("photodiode pulse height during the test gratings, V", min(5.0, max(0.0, 2.0 * w["screen_cd_m2"] / 50.0 * w["diode_coupling"])), 1.0, 4.0)

def act_s6(w, d):
    d["frame_rate_meas"] = w["frame_rate_hz"]
    opened = min(1.0, max(0.0, d["command"] + w["pockels_bias"]))
    power = min(4000.0, max(0.0, 1000.0 * w["laser_w"] * w["path_transmission"] * opened))
    off_nm = (w["wavelength_nm"] - 920.0) / 45.0
    tilt = w["objective_tilt_deg"] / 6.0
    clear = w["window_clarity"] / 0.9
    depth = d["depth_set_um"] + w["pia_zero_off_um"] + w["focus_shift_um"]
    bright = max(0.0, w["gcamp_level"]) * clear * clear * w["immersion_fill"] * w["immersion_fill"]
    bright = bright * (power / 30.0) * (power / 30.0) * 140.0 / max(40.0, w["pulse_fs"])
    bright = bright * math.exp(-min(50.0, off_nm * off_nm)) * math.exp(-min(50.0, tilt * tilt))
    bright = bright * math.exp(max(-50.0, min(2.0, (200.0 - depth) / 100.0)))
    stray = 1000.0 * w["shield_gap"] * w["screen_cd_m2"] / 50.0
    counts = w["pmt_gain"] * (400.0 * bright + stray) + w["pmt_offset_counts"]
    d["counts_start"] = min(8191.0, max(0.0, counts))

def check_s6(w, d, look):
    look("frame rate from the scanner's frame clock, Hz", w["frame_rate_hz"], 29.5, 30.5)
    look("mean brightness of the first frames, counts", d["counts_start"], 250.0, 900.0)
    look("image jitter judged on the live view, um", w["brain_motion_um"] + w["headplate_play_um"], 0.0, 15.0)

def act_s7(w, d):
    opened = min(1.0, max(0.0, d["command"] + w["pockels_bias"]))
    power = min(4000.0, max(0.0, 1000.0 * w["laser_w"] * w["path_transmission"] * opened))
    off_nm = (w["wavelength_nm"] - 920.0) / 45.0
    tilt = w["objective_tilt_deg"] / 6.0
    clear = w["window_clarity"] / 0.9
    depth = d["depth_set_um"] + w["pia_zero_off_um"] + w["focus_shift_um"]
    bright = max(0.0, w["gcamp_level"]) * clear * clear * w["immersion_fill"] * w["immersion_fill"]
    bright = bright * (power / 30.0) * (power / 30.0) * 140.0 / max(40.0, w["pulse_fs"])
    bright = bright * math.exp(-min(50.0, off_nm * off_nm)) * math.exp(-min(50.0, tilt * tilt))
    bright = bright * math.exp(max(-50.0, min(2.0, (200.0 - depth) / 100.0)))
    bleached = min(0.95, max(0.0, w["bleach_rate"] * (power / 30.0) * (power / 30.0)))
    stray = 1000.0 * w["shield_gap"] * w["screen_cd_m2"] / 50.0
    counts = w["pmt_gain"] * (400.0 * bright * (1.0 - bleached) + stray) + w["pmt_offset_counts"]
    d["counts_end"] = min(8191.0, max(0.0, counts))

    shift = w["focus_shift_um"] / 12.0
    in_plane = math.exp(-min(50.0, shift * shift))
    d["image_match"] = 0.9 * in_plane
    d["photons_rel"] = bright * (1.0 - 0.5 * bleached) * in_plane
    d["signal_counts"] = max(0.0, w["pmt_gain"] * 400.0 * d["photons_rel"])
    d["background_counts"] = w["pmt_gain"] * stray + w["pmt_offset_counts"] - d["offset_stored"]

    d["motion_um"] = max(0.0, w["brain_motion_um"]) + max(0.0, w["headplate_play_um"])
    steady = 1.0 / (1.0 + max(0.0, d["motion_um"] - 10.0) / 15.0)
    layer = min(1.0, max(0.0, (depth - 60.0) / 60.0))
    healthy = min(1.0, max(0.0, 1.0 - (power - 90.0) / 100.0))
    awake = min(1.0, max(0.0, w["arousal"] / 0.6))
    seen = min(1.0, max(0.0, w["eye_clear"]))
    angle = w["screen_angle_off_deg"] / 35.0
    far = math.log(max(1.0, w["screen_cm"]) / 20.0) / 0.7
    placed = math.exp(-min(50.0, angle * angle)) * math.exp(-min(50.0, far * far))
    light = max(0.0, w["screen_cd_m2"])
    lit = 1.1 * (1.0 - 5.0 / (light + 5.0))
    contrast = min(1.0, max(0.0, w["screen_contrast"]))
    contrasty = contrast / (contrast + 0.15) * 1.05 / 0.9
    shown = min(1.0, max(0.0, 1.0 - w["stim_missing"]))
    d["response"] = steady * layer * healthy * awake * seen * placed * lit * contrasty * shown
    d["cells_found"] = 120.0 * layer * min(1.0, d["photons_rel"] / 0.5)

    d["frames_rel"] = w["frame_rate_hz"] * (1.0 - w["frames_lost"]) / max(0.001, d["frame_rate_meas"])
    d["slip_s"] = (d["frames_rel"] - 1.0) * d["run_s"] * 0.5
    volts = 2.0 * light / 50.0 * w["diode_coupling"]
    d["diode_pulses"] = d["trials"] * shown if volts >= 0.5 else 0.0
    d["laser_log_w"] = w["laser_w"]

def check_s7(w, d, look):
    look("frames in the file over frames expected", d["frames_rel"], 0.998, 1.002)
    look("grating onsets counted from the photodiode", d["diode_pulses"], 236.0, 244.0)
    look("brightness of the last frames over the first", d["counts_end"] / max(1.0, d["counts_start"]), 0.7, 1.3)
    look("laser output in the log, W", d["laser_log_w"], 1.5, 2.2, stops=False)
    look("pupil area on the eye camera at the end, fraction of the eye", (0.05 + 0.2 * w["arousal"]) * min(1.0, max(0.0, w["eye_clear"] / 0.5)), 0.12, 0.3, stops=False)

def act_s8(w, d):
    d["clamp_closed"] = 0.0

def check_s8(w, d, look):
    look("image shift found by motion correction, um", d["motion_um"], 0.0, 15.0)
    look("correlation of the late frames with the reference image", d["image_match"], 0.6, 1.0)
    look("cells found by the segmentation", d["cells_found"], 60.0, 200.0)
    base = d["signal_counts"] * (0.5 + 0.5 * w["roi_on_cell"] + w["neuropil_left"]) + d["background_counts"]
    look("baseline fluorescence of the cells, counts", base, 150.0, 900.0, stops=False)

def result(w, d, effect):
    roi = min(1.0, max(0.0, w["roi_on_cell"]))
    left = max(0.0, w["neuropil_left"])
    base = d["signal_counts"] * (0.5 + 0.5 * roi + left) + d["background_counts"]
    rise = effect * 0.4 * d["response"] * roi * d["signal_counts"]
    top = 8191.0 - d["offset_stored"]
    rise = max(0.0, min(rise, top - base))
    late = (d["slip_s"] + w["align_off_s"]) / 2.0
    timed = math.exp(-min(50.0, late * late))
    enough_light = min(1.0, max(0.0, d["photons_rel"] / 0.25))
    return 100.0 * rise / max(20.0, base) * timed * enough_light

FLAT = 12.0
