NAME = "Eye tracker reading rig"
SUMMARY = "A video eye tracker follows the pupil and corneal reflection of a reader in a chin rest, and is calibrated and validated against points on a monitor. The reader then reads single-line sentences that each hold a rare or a common target word. The result is the mean gaze duration on rare target words minus that on common ones, in ms."
STEPS = [
    {"id": "s1", "does": "Switch on the monitor, let it warm up and show the text display at the set brightness"},
    {"id": "s2", "does": "Seat the reader in the chin rest and set the eye to screen and eye to camera distances under the dim room lamp"},
    {"id": "s3", "does": "Focus the camera, set the infrared illuminator and set the pupil and corneal reflection thresholds"},
    {"id": "s4", "does": "Calibrate: the reader looks at each target and the software fits gaze position to the camera signal"},
    {"id": "s5", "does": "Validate: the reader looks at the targets again and the software reports the gaze error"},
    {"id": "s6", "does": "Load the sentence list with its word regions and do the first drift check"},
    {"id": "s7", "does": "Record 80 sentences, with a drift check before each one"},
    {"id": "s8", "does": "Parse the recording into fixations, assign them to word regions and read the gaze duration difference"},
]


def start():
    w = {
        "screen_lum_cd": 0.0,
        "text_contrast": 0.9,
        "px_per_cm": 36.2,
        "eye_screen_cm": 90.0,
        "eye_cam_cm": 75.0,
        "room_lux": 50.0,
        "focus_err_mm": 0.0,
        "ir_power_frac": 1.0,
        "pupil_thresh_off": 0.0,
        "stray_glint_frac": 0.0,
        "cal_look_x_deg": 0.0,
        "cal_look_y_deg": 0.0,
        "cal_undershoot_frac": 0.0,
        "val_look_x_deg": 0.0,
        "val_look_y_deg": 0.0,
        "val_undershoot_frac": 0.0,
        "list_match_frac": 1.0,
        "text_shift_x_px": 0.0,
        "text_shift_y_px": 0.0,
        "head_shift_x_mm": 0.0,
        "head_shift_y_mm": 0.0,
        "track_loss_frac": 0.03,
        "sample_hz": 1000.0,
        "trials_cut_frac": 0.0,
        "sacc_thresh_deg_s": 30.0,
        "region_shift_px": 0.0,
        "region_pad_px": 0.0,
    }
    d = {
        "set_lum_cd": 80.0,
        "set_eye_screen_cm": 70.0,
        "set_eye_cam_cm": 55.0,
        "px_per_deg": 44.2,
        "nominal_hz": 1000.0,
        "set_sacc_thresh": 30.0,
        "map_gain": 1.0,
        "map_off_x": 0.0,
        "map_off_y": 0.0,
        "rec_err_left": 0.0,
        "rec_err_mid": 0.0,
        "rec_err_right": 0.0,
        "rec_err_y": 0.0,
        "rec_loss": 0.0,
        "rec_noise": 1.0,
        "rec_legible": 1.0,
        "rec_match": 1.0,
        "rec_hz": 1000.0,
        "rec_cut": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["screen_lum_cd", "text_contrast", "px_per_cm"],
    "s2": ["eye_screen_cm", "eye_cam_cm", "room_lux"],
    "s3": ["focus_err_mm", "ir_power_frac", "pupil_thresh_off", "stray_glint_frac"],
    "s4": ["cal_look_x_deg", "cal_look_y_deg", "cal_undershoot_frac"],
    "s5": ["val_look_x_deg", "val_look_y_deg", "val_undershoot_frac"],
    "s6": ["list_match_frac", "text_shift_x_px", "text_shift_y_px", "head_shift_x_mm", "head_shift_y_mm"],
    "s7": ["track_loss_frac", "sample_hz", "trials_cut_frac"],
    "s8": ["sacc_thresh_deg_s", "region_shift_px", "region_pad_px"],
}

TYPICAL = {
    "screen_lum_cd": 3.0,
    "text_contrast": 0.03,
    "px_per_cm": 0.2,
    "eye_screen_cm": 0.7,
    "eye_cam_cm": 0.7,
    "room_lux": 8.0,
    "focus_err_mm": 0.7,
    "ir_power_frac": 0.04,
    "pupil_thresh_off": 4.0,
    "stray_glint_frac": 0.01,
    "cal_look_x_deg": 0.12,
    "cal_look_y_deg": 0.12,
    "cal_undershoot_frac": 0.01,
    "val_look_x_deg": 0.12,
    "val_look_y_deg": 0.12,
    "val_undershoot_frac": 0.01,
    "list_match_frac": 0.01,
    "text_shift_x_px": 2.0,
    "text_shift_y_px": 2.0,
    "head_shift_x_mm": 1.0,
    "head_shift_y_mm": 1.0,
    "track_loss_frac": 0.02,
    "sample_hz": 0.5,
    "trials_cut_frac": 0.01,
    "sacc_thresh_deg_s": 2.0,
    "region_shift_px": 2.0,
    "region_pad_px": 2.0,
}

DRIFTS = [
    "screen_lum_cd",
    "eye_screen_cm",
    "eye_cam_cm",
    "room_lux",
    "focus_err_mm",
    "ir_power_frac",
    "pupil_thresh_off",
    "stray_glint_frac",
    "head_shift_x_mm",
    "head_shift_y_mm",
]

LIMITS = {
    "screen_lum_cd": [0.0, 400.0],
    "text_contrast": [0.0, 1.0],
    "px_per_cm": [10.0, 100.0],
    "eye_screen_cm": [20.0, 150.0],
    "eye_cam_cm": [20.0, 150.0],
    "room_lux": [0.0, 2000.0],
    "focus_err_mm": [-50.0, 50.0],
    "ir_power_frac": [0.0, 1.5],
    "pupil_thresh_off": [-90.0, 160.0],
    "stray_glint_frac": [0.0, 1.0],
    "cal_look_x_deg": [-20.0, 20.0],
    "cal_look_y_deg": [-15.0, 15.0],
    "cal_undershoot_frac": [-0.5, 1.0],
    "val_look_x_deg": [-20.0, 20.0],
    "val_look_y_deg": [-15.0, 15.0],
    "val_undershoot_frac": [-0.5, 1.0],
    "list_match_frac": [0.0, 1.0],
    "text_shift_x_px": [-960.0, 960.0],
    "text_shift_y_px": [-540.0, 540.0],
    "head_shift_x_mm": [-100.0, 100.0],
    "head_shift_y_mm": [-100.0, 100.0],
    "track_loss_frac": [0.0, 1.0],
    "sample_hz": [0.0, 2000.0],
    "trials_cut_frac": [0.0, 1.0],
    "sacc_thresh_deg_s": [0.0, 1000.0],
    "region_shift_px": [-960.0, 960.0],
    "region_pad_px": [-51.0, 900.0],
}


def act_s1(w, d):
    w["screen_lum_cd"] = d["set_lum_cd"]


def check_s1(w, d, look):
    look("photometer on the white screen, cd/m2", w["screen_lum_cd"], 65.0, 95.0, stops=False)


def act_s2(w, d):
    w["eye_screen_cm"] = d["set_eye_screen_cm"]
    w["eye_cam_cm"] = d["set_eye_cam_cm"]


def check_s2(w, d, look):
    look("tape measure, eye to screen, cm", w["eye_screen_cm"], 67.0, 73.0)
    look("tape measure, eye to camera, cm", w["eye_cam_cm"], 50.0, 60.0)


def act_s3(w, d):
    pass


def check_s3(w, d, look):
    light = 1.0 + max(0.0, w["screen_lum_cd"]) + max(0.0, w["room_lux"]) / math.pi
    pupil = max(1.5, 5.0 - 0.9 * math.log10(light))
    near = 55.0 / max(10.0, w["eye_cam_cm"])
    area = 1200.0 * (pupil / 3.2) * (pupil / 3.2) * near * near
    area = area * max(0.0, 1.0 + 0.01 * w["pupil_thresh_off"])
    blur = min(1000.0, abs(w["focus_err_mm"])) / 3.0
    look("pupil area on the host screen, camera pixels", area, 600.0, 2400.0)
    look("corneal reflection brightness, grey levels", min(255.0, max(0.0, 240.0 * w["ir_power_frac"] * near * near)), 180.0, 255.0)
    look("corneal reflection width on the host screen, camera pixels", 8.0 * near * (1.0 + blur * blur), 5.0, 13.0)


def act_s4(w, d):
    light = 1.0 + max(0.0, w["screen_lum_cd"]) + max(0.0, w["room_lux"]) / math.pi
    pupil = max(1.5, 5.0 - 0.9 * math.log10(light))
    k = 550.0 / max(10.0, w["eye_cam_cm"])
    angle = math.degrees(math.atan(400.0 / max(1.0, w["px_per_cm"]) / max(1.0, w["eye_screen_cm"])))
    angle = angle * (1.0 - w["cal_undershoot_frac"])
    right = k * (math.degrees(math.sin(math.radians(angle + w["cal_look_x_deg"]))) + 0.3 * pupil)
    left = k * (math.degrees(math.sin(math.radians(-angle + w["cal_look_x_deg"]))) + 0.3 * pupil)
    middle_y = k * (math.degrees(math.sin(math.radians(w["cal_look_y_deg"]))) + 0.6 * pupil)
    span = right - left
    if abs(span) < 1.0:
        span = 1.0
    d["map_gain"] = 800.0 / span
    d["map_off_x"] = -d["map_gain"] * (right + left) / 2.0
    d["map_off_y"] = -d["map_gain"] * middle_y


def check_s4(w, d, look):
    look("fitted calibration gain, screen pixels per camera unit", d["map_gain"], 3.3, 6.0)


def act_s5(w, d):
    pass


def check_s5(w, d, look):
    light = 1.0 + max(0.0, w["screen_lum_cd"]) + max(0.0, w["room_lux"]) / math.pi
    pupil = max(1.5, 5.0 - 0.9 * math.log10(light))
    k = 550.0 / max(10.0, w["eye_cam_cm"])
    raw_y = k * (math.degrees(math.sin(math.radians(w["val_look_y_deg"]))) + 0.6 * pupil)
    err_y = d["map_gain"] * raw_y + d["map_off_y"]
    errors = []
    for target in (-600.0, 0.0, 600.0):
        angle = math.degrees(math.atan(target / max(1.0, w["px_per_cm"]) / max(1.0, w["eye_screen_cm"])))
        angle = angle * (1.0 - w["val_undershoot_frac"]) + w["val_look_x_deg"]
        raw_x = k * (math.degrees(math.sin(math.radians(angle))) + 0.3 * pupil)
        err_x = d["map_gain"] * raw_x + d["map_off_x"] - target
        errors.append(math.hypot(err_x, err_y) / d["px_per_deg"])
    look("validation average error, deg", sum(errors) / 3.0, 0.0, 0.5)
    look("validation maximum error, deg", max(errors), 0.0, 1.0)


def act_s6(w, d):
    pass


def check_s6(w, d, look):
    light = 1.0 + max(0.0, w["screen_lum_cd"]) + max(0.0, w["room_lux"]) / math.pi
    pupil = max(1.5, 5.0 - 0.9 * math.log10(light))
    k = 550.0 / max(10.0, w["eye_cam_cm"])
    err_x = d["map_gain"] * k * (0.1 * w["head_shift_x_mm"] + 0.3 * pupil) + d["map_off_x"]
    err_y = d["map_gain"] * k * (0.1 * w["head_shift_y_mm"] + 0.6 * pupil) + d["map_off_y"]
    look("first drift check, deg from the central target", math.hypot(err_x, err_y) / d["px_per_deg"], 0.0, 1.0)


def act_s7(w, d):
    light = 1.0 + max(0.0, w["screen_lum_cd"]) + max(0.0, w["room_lux"]) / math.pi
    pupil = max(1.5, 5.0 - 0.9 * math.log10(light))
    cam = max(10.0, w["eye_cam_cm"])
    k = 550.0 / cam
    near = 55.0 / cam
    scale = max(1.0, w["px_per_cm"])
    dist = max(1.0, w["eye_screen_cm"])
    for name, place in (("rec_err_left", -300.0), ("rec_err_mid", 0.0), ("rec_err_right", 300.0)):
        angle = math.atan((place + w["text_shift_x_px"]) / scale / dist)
        raw_x = k * (math.degrees(math.sin(angle)) + 0.1 * w["head_shift_x_mm"] + 0.3 * pupil)
        d[name] = d["map_gain"] * raw_x + d["map_off_x"] - place
    angle_y = math.atan(w["text_shift_y_px"] / scale / dist)
    raw_y = k * (math.degrees(math.sin(angle_y)) + 0.1 * w["head_shift_y_mm"] + 0.6 * pupil)
    d["rec_err_y"] = d["map_gain"] * raw_y + d["map_off_y"]
    blur = min(1000.0, abs(w["focus_err_mm"])) / 3.0
    edge = min(1000.0, abs(w["pupil_thresh_off"])) / 15.0
    bright = max(0.05, min(1.5, w["ir_power_frac"] * near * near))
    noise = (1.0 + blur * blur) * (1.0 + edge * edge) / bright
    d["rec_noise"] = noise
    poor_image = min(1.0, max(0.0, 0.1 * (noise - 2.0)))
    kept = 1.0 - min(1.0, max(0.0, w["track_loss_frac"]))
    kept = kept * (1.0 - min(1.0, max(0.0, w["stray_glint_frac"])))
    kept = kept * (1.0 - poor_image)
    d["rec_loss"] = 1.0 - kept
    letter_deg = math.degrees(14.6 / scale / dist)
    legible = min(1.0, max(0.0, w["text_contrast"] / 0.2))
    legible = legible * min(1.0, max(0.0, w["screen_lum_cd"] / 5.0))
    legible = legible * min(1.0, max(0.0, (letter_deg - 0.08) / 0.1))
    d["rec_legible"] = legible
    d["rec_match"] = min(1.0, max(0.0, w["list_match_frac"]))
    d["rec_hz"] = max(0.0, w["sample_hz"])
    d["rec_cut"] = min(1.0, max(0.0, w["trials_cut_frac"]))


def check_s7(w, d, look):
    light = 1.0 + max(0.0, w["screen_lum_cd"]) + max(0.0, w["room_lux"]) / math.pi
    pupil = max(1.5, 5.0 - 0.9 * math.log10(light))
    k = 550.0 / max(10.0, w["eye_cam_cm"])
    err_x = d["map_gain"] * k * (0.1 * w["head_shift_x_mm"] + 0.3 * pupil) + d["map_off_x"]
    err_y = d["map_gain"] * k * (0.1 * w["head_shift_y_mm"] + 0.6 * pupil) + d["map_off_y"]
    look("last drift check, deg from the central target", math.hypot(err_x, err_y) / d["px_per_deg"], 0.0, 1.0)
    look("samples without a pupil over the recording, percent", 100.0 * d["rec_loss"], 0.0, 20.0)
    look("tracker samples per second of display computer clock", d["rec_hz"], 990.0, 1010.0, stops=False)


def act_s8(w, d):
    w["sacc_thresh_deg_s"] = d["set_sacc_thresh"]


def check_s8(w, d, look):
    whole = min(1.0, max(0.0, w["sacc_thresh_deg_s"]) / (18.0 * max(0.1, d["rec_noise"])))
    duration = 235.0 * (1.0 - d["rec_loss"]) * whole * d["rec_hz"] / d["nominal_hz"]
    look("mean fixation duration over all words, ms", duration, 170.0, 320.0, stops=False)
    half = max(0.0, 51.0 + w["region_pad_px"])
    share = 0.0
    for name in ("rec_err_left", "rec_err_mid", "rec_err_right"):
        off = d[name] - w["region_shift_px"]
        share += 0.5 * (math.erf((half - off) / 31.1) - math.erf((-half - off) / 31.1)) / 3.0
    share = share * 0.5 * (math.erf((60.0 - d["rec_err_y"]) / 17.0) - math.erf((-60.0 - d["rec_err_y"]) / 17.0))
    look("share of target words with a fixation in their region", share * (1.0 - d["rec_loss"]), 0.7, 1.0, stops=False)


def result(w, d, effect):
    half = max(0.0, 51.0 + w["region_pad_px"])
    share = 0.0
    for name in ("rec_err_left", "rec_err_mid", "rec_err_right"):
        off = d[name] - w["region_shift_px"]
        share += 0.5 * (math.erf((half - off) / 31.1) - math.erf((-half - off) / 31.1)) / 3.0
    share = share * 0.5 * (math.erf((60.0 - d["rec_err_y"]) / 17.0) - math.erf((-60.0 - d["rec_err_y"]) / 17.0))
    thresh = max(0.0, w["sacc_thresh_deg_s"])
    whole = min(1.0, thresh / (18.0 * max(0.1, d["rec_noise"])))
    merged = min(1.0, max(0.0, (thresh - 100.0) / 100.0))
    share = share * (1.0 - 0.5 * merged)
    common = 250.0
    rare = 250.0 + 45.0 * effect * d["rec_legible"]
    match = d["rec_match"]
    labelled_rare = match * rare + (1.0 - match) * common
    labelled_common = match * common + (1.0 - match) * rare
    timing = (1.0 - d["rec_loss"]) * whole * (1.0 - 0.5 * d["rec_cut"]) * d["rec_hz"] / d["nominal_hz"]
    mean_rare = (share * labelled_rare + (1.0 - share) * 230.0) * timing
    mean_common = (share * labelled_common + (1.0 - share) * 230.0) * timing
    return mean_rare - mean_common


FLAT = 20.0
