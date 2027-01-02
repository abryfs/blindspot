NAME = "Mouse Open Field Video Tracking Rig"
SUMMARY = "A single mouse is placed in a square arena under fixed overhead lighting and filmed for a set period while tracking software follows its centroid. After camera calibration and zone drawing, the software reports the total time the animal spent in the central zone, in seconds, as an index of the treatment's effect."
STEPS = [
    {"id": "s1", "does": "Clean the arena, switch on the overhead lamp and set it to 40 lux"},
    {"id": "s2", "does": "Film a reference ruler and calibrate pixels to centimetres"},
    {"id": "s3", "does": "Configure the camera and set the 600 s session timer"},
    {"id": "s4", "does": "Place the mouse, draw the arena and central zone on the image"},
    {"id": "s5", "does": "Record and track for the whole session"},
    {"id": "s6", "does": "Run the analysis and read off the time spent in the central zone"},
]
def start():
    w = {
        "illumination_lux": 40.0,
        "lamp_offset_lux": 0.0,
        "floor_contrast": 0.95,
        "cm_per_pixel_true": 0.125,
        "lens_distortion_k": 0.0,
        "ref_object_cm": 20.0,
        "session_duration_true_s": 600.0,
        "clock_offset_s": 0.0,
        "frame_rate_true_fps": 25.0,
        "arena_side_cm_true": 40.0,
        "center_zone_line_offset_cm": 0.0,
        "reflection_artifact": 0.0,
        "detection_fraction_true": 1.0,
        "tracking_jitter_cm": 0.0,
        "frame_drop_fraction": 0.0,
        "software_scale_gain": 1.0,
        "center_sample_loss": 0.0,
        "report_rounding": 0.0,
    }
    d = {
        "set_lux": 40.0,
        "ref_nominal_cm": 20.0,
        "cal_scale": 0.125,
        "set_duration_s": 600.0,
        "frame_rate_set_fps": 25.0,
        "center_side_cm": 20.0,
        "arena_nominal_cm": 40.0,
        "zone_real_side_cm": 20.0,
        "recorded_s": 600.0,
        "measured_detection": 1.0,
        "soft_factor": 1.0,
    }
    return w, d
OWNS = {
    "s1": ["illumination_lux", "lamp_offset_lux", "floor_contrast"],
    "s2": ["cm_per_pixel_true", "lens_distortion_k", "ref_object_cm"],
    "s3": ["session_duration_true_s", "clock_offset_s", "frame_rate_true_fps"],
    "s4": ["arena_side_cm_true", "center_zone_line_offset_cm", "reflection_artifact"],
    "s5": ["detection_fraction_true", "tracking_jitter_cm", "frame_drop_fraction"],
    "s6": ["software_scale_gain", "center_sample_loss", "report_rounding"],
}
TYPICAL = {
    "illumination_lux": 2.0,
    "lamp_offset_lux": 1.0,
    "floor_contrast": 0.03,
    "cm_per_pixel_true": 0.002,
    "lens_distortion_k": 0.01,
    "ref_object_cm": 0.2,
    "session_duration_true_s": 1.0,
    "clock_offset_s": 1.0,
    "frame_rate_true_fps": 0.2,
    "arena_side_cm_true": 0.3,
    "center_zone_line_offset_cm": 0.5,
    "reflection_artifact": 0.02,
    "detection_fraction_true": 0.02,
    "tracking_jitter_cm": 0.2,
    "frame_drop_fraction": 0.005,
    "software_scale_gain": 0.01,
    "center_sample_loss": 0.01,
    "report_rounding": 1.0,
}
DRIFTS = ["illumination_lux", "tracking_jitter_cm"]
LIMITS = {
    "illumination_lux": [0.0, 20000.0],
    "lamp_offset_lux": [-40.0, 40.0],
    "floor_contrast": [0.0, 1.0],
    "cm_per_pixel_true": [0.0, 5.0],
    "lens_distortion_k": [-1.0, 1.0],
    "ref_object_cm": [0.0, 200.0],
    "session_duration_true_s": [0.0, 86400.0],
    "clock_offset_s": [-3600.0, 3600.0],
    "frame_rate_true_fps": [0.0, 240.0],
    "arena_side_cm_true": [0.0, 500.0],
    "center_zone_line_offset_cm": [-40.0, 40.0],
    "reflection_artifact": [0.0, 1.0],
    "detection_fraction_true": [0.0, 1.0],
    "tracking_jitter_cm": [0.0, 100.0],
    "frame_drop_fraction": [0.0, 1.0],
    "software_scale_gain": [0.0, 10.0],
    "center_sample_loss": [0.0, 1.0],
    "report_rounding": [-60.0, 60.0],
}
def act_s1(w, d):
    w["illumination_lux"] = d["set_lux"] + w["lamp_offset_lux"]
def check_s1(w, d, look):
    look("lux meter at the arena floor, lux", w["illumination_lux"], 30.0, 50.0)
def act_s2(w, d):
    scale = w["cm_per_pixel_true"] if abs(w["cm_per_pixel_true"]) > 1e-9 else 1e-9
    measured_pixels = w["ref_object_cm"] / scale * (1.0 + w["lens_distortion_k"])
    mp = measured_pixels if abs(measured_pixels) > 1e-9 else 1e-9
    d["cal_scale"] = d["ref_nominal_cm"] / mp
def check_s2(w, d, look):
    scale = w["cm_per_pixel_true"] if abs(w["cm_per_pixel_true"]) > 1e-9 else 1e-9
    measured_pixels = w["ref_object_cm"] / scale * (1.0 + w["lens_distortion_k"])
    look("reference ruler back-measured by software, cm", measured_pixels * d["cal_scale"], 19.0, 21.0)
def act_s3(w, d):
    w["session_duration_true_s"] = d["set_duration_s"] + w["clock_offset_s"]
def check_s3(w, d, look):
    look("camera reported frame rate, fps", w["frame_rate_true_fps"], 24.0, 26.0, stops=False)
def act_s4(w, d):
    denom = d["cal_scale"] if abs(d["cal_scale"]) > 1e-9 else 1e-9
    d["zone_real_side_cm"] = d["center_side_cm"] * w["cm_per_pixel_true"] / denom + w["center_zone_line_offset_cm"]
def check_s4(w, d, look):
    look("arena inner side checked with a ruler, cm", w["arena_side_cm_true"], 38.0, 42.0, stops=False)
def act_s5(w, d):
    lq = math.exp(-(((w["illumination_lux"] - 40.0) / 25.0) ** 2))
    det = w["floor_contrast"] * lq * (1.0 - w["reflection_artifact"]) * (1.0 - w["frame_drop_fraction"])
    if det < 0.0:
        det = 0.0
    if det > 1.0:
        det = 1.0
    w["detection_fraction_true"] = det
    d["measured_detection"] = det
    fr = d["frame_rate_set_fps"] if abs(d["frame_rate_set_fps"]) > 1e-9 else 1e-9
    d["recorded_s"] = w["session_duration_true_s"] * w["frame_rate_true_fps"] / fr
def check_s5(w, d, look):
    look("track completeness from the tracking log, fraction", w["detection_fraction_true"], 0.80, 1.0)
    look("idle centroid jitter on an empty frame, cm", w["tracking_jitter_cm"], 0.0, 1.0, stops=False)
def act_s6(w, d):
    sf = (1.0 - w["center_sample_loss"]) * w["software_scale_gain"]
    if sf < 0.0:
        sf = 0.0
    d["soft_factor"] = sf
def check_s6(w, d, look):
    look("percent of session with a valid track, fraction", d["measured_detection"], 0.80, 1.0, stops=False)
def result(w, d, effect):
    cs = d["center_side_cm"] if abs(d["center_side_cm"]) > 1e-9 else 1e-9
    ratio = d["zone_real_side_cm"] / cs
    zone_ratio = ratio * ratio
    frac = 0.08 + 0.32 * effect
    rec = d["recorded_s"]
    val = frac * zone_ratio * d["measured_detection"] * d["soft_factor"] * rec + w["report_rounding"]
    if val < 0.0:
        val = 0.0
    if val > rec:
        val = rec
    return val
FLAT = 120.0
