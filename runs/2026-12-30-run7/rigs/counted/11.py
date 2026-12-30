NAME = "Open field video tracking arena"
SUMMARY = "Pairs of mice, one given a stimulant and one given vehicle, are filmed from above for 30 minutes each in a 50 cm open field. Software finds the dark mouse against a stored background image and turns its path in pixels into metres. The result is the mean extra distance travelled by the drug group over the vehicle group, in metres."
STEPS = [
    {"id": "s1", "does": "Set the arena lighting to 30 lux with a light meter, and level and focus the overhead camera"},
    {"id": "s2", "does": "Lay a 40 cm ruler on the arena floor and click its ends to set the pixel scale"},
    {"id": "s3", "does": "Store a background image of the empty arena and draw the arena outline in the software"},
    {"id": "s4", "does": "Weigh the mice and work out the injection volume from the weight and the stock label"},
    {"id": "s5", "does": "Inject drug or vehicle from coded vials and wait 15 minutes in the holding cage"},
    {"id": "s6", "does": "Wipe the arena, let it dry, check the live view and place the mouse in the centre"},
    {"id": "s7", "does": "Record 30 minutes of video for each mouse"},
    {"id": "s8", "does": "Track the videos and read the difference in distance travelled between the groups"},
]

def start():
    w = {
        "floor_lux": 0.0,
        "lux_meter_gain_err": 0.0,
        "camera_height_cm": 150.0,
        "camera_tilt_deg": 0.0,
        "focus_blur_px": 0.0,
        "ruler_true_cm": 40.0,
        "ruler_lift_cm": 0.0,
        "click_err_px": 0.0,
        "glare_frac": 0.0,
        "arena_shift_cm": 0.0,
        "body_g": 25.0,
        "balance_off_g": 0.0,
        "stock_mg_ml": 0.2,
        "syringe_err_ml": 0.0,
        "leak_frac": 0.0,
        "vial_mixup_frac": 0.0,
        "late_min": 0.0,
        "wait_min": 0.0,
        "dose_in_mg": 0.0,
        "residue_frac": 0.0,
        "handling_stress": 0.0,
        "explore_drive": 0.0,
        "base_path_m": 40.0,
        "dropped_frac": 0.0,
        "camera_jitter_px": 0.3,
        "coat_reflect": 0.2,
    }
    d = {
        "set_lux": 30.0,
        "grey_per_lux": 6.0,
        "ruler_entered_cm": 40.0,
        "ruler_px": 0.0,
        "px_per_cm": 0.0,
        "bg_grey": 0.0,
        "outline_cm": 0.0,
        "dose_mg_kg": 2.0,
        "label_mg_ml": 0.2,
        "weight_g": 0.0,
        "volume_ml": 0.0,
        "wait_set_min": 15.0,
        "record_min": 30.0,
        "fps": 25.0,
        "frames_in_file": 0.0,
        "samples_per_s": 5.0,
        "threshold_grey": 40.0,
        "video_floor_grey": 0.0,
        "video_px_per_cm": 0.0,
        "video_blur_px": 0.0,
        "video_glare_frac": 0.0,
        "video_outline_off_cm": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["floor_lux", "lux_meter_gain_err", "camera_height_cm", "camera_tilt_deg", "focus_blur_px"],
    "s2": ["ruler_true_cm", "ruler_lift_cm", "click_err_px"],
    "s3": ["glare_frac", "arena_shift_cm"],
    "s4": ["body_g", "balance_off_g"],
    "s5": ["stock_mg_ml", "syringe_err_ml", "leak_frac", "vial_mixup_frac", "late_min", "wait_min", "dose_in_mg"],
    "s6": ["residue_frac", "handling_stress"],
    "s7": ["explore_drive", "base_path_m", "dropped_frac", "camera_jitter_px"],
    "s8": ["coat_reflect"],
}

TYPICAL = {
    "floor_lux": 1.5,
    "lux_meter_gain_err": 0.04,
    "camera_height_cm": 0.5,
    "camera_tilt_deg": 0.4,
    "focus_blur_px": 0.5,
    "ruler_true_cm": 0.05,
    "ruler_lift_cm": 0.3,
    "click_err_px": 1.0,
    "glare_frac": 0.005,
    "arena_shift_cm": 0.3,
    "body_g": 1.5,
    "balance_off_g": 0.05,
    "stock_mg_ml": 0.006,
    "syringe_err_ml": 0.007,
    "leak_frac": 0.03,
    "vial_mixup_frac": 0.02,
    "late_min": 0.7,
    "wait_min": 0.7,
    "dose_in_mg": 0.002,
    "residue_frac": 0.03,
    "handling_stress": 0.04,
    "explore_drive": 0.05,
    "base_path_m": 3.0,
    "dropped_frac": 0.002,
    "camera_jitter_px": 0.1,
    "coat_reflect": 0.03,
}

DRIFTS = ["floor_lux", "camera_height_cm", "camera_tilt_deg", "focus_blur_px", "glare_frac", "arena_shift_cm"]

def act_s1(w, d):
    w["floor_lux"] = d["set_lux"] / max(0.05, 1.0 + w["lux_meter_gain_err"])

def check_s1(w, d, look):
    look("light meter on the arena floor, lux", w["floor_lux"] * (1.0 + w["lux_meter_gain_err"]), 25.0, 35.0)
    look("digital level on the camera body, degrees", w["camera_tilt_deg"], -1.5, 1.5)
    look("width of the arena edge in the zoomed live view, px", 1.5 + abs(w["focus_blur_px"]), 0.0, 4.0, stops=False)

def act_s2(w, d):
    distance = max(1.0, w["camera_height_cm"] - w["ruler_lift_cm"])
    d["ruler_px"] = 900.0 / distance * w["ruler_true_cm"] + w["click_err_px"]
    d["px_per_cm"] = d["ruler_px"] / d["ruler_entered_cm"]

def check_s2(w, d, look):
    true_px = 900.0 / max(1.0, w["camera_height_cm"])
    look("scale shown by the software, px per cm", d["px_per_cm"], 5.6, 6.4)
    look("arena width with the on-screen measuring tool, cm", 50.0 * true_px / max(0.01, abs(d["px_per_cm"])), 49.0, 51.0)

def act_s3(w, d):
    d["bg_grey"] = min(255.0, max(0.0, w["floor_lux"] * d["grey_per_lux"]))
    d["outline_cm"] = w["arena_shift_cm"]

def check_s3(w, d, look):
    look("mean grey level of the background image", d["bg_grey"], 140.0, 220.0)
    look("saturated pixels inside the arena outline, percent", 100.0 * min(1.0, max(0.0, w["glare_frac"])), 0.0, 3.0)

def act_s4(w, d):
    d["weight_g"] = w["body_g"] + w["balance_off_g"]
    d["volume_ml"] = max(0.0, d["dose_mg_kg"] * d["weight_g"] / 1000.0 / d["label_mg_ml"])

def check_s4(w, d, look):
    look("balance with the 20 g check weight, g", 20.0 + w["balance_off_g"], 19.8, 20.2)
    look("mouse weight on the balance, g", d["weight_g"], 18.0, 32.0)

def act_s5(w, d):
    delivered = max(0.0, d["volume_ml"] + w["syringe_err_ml"])
    kept = 1.0 - min(1.0, max(0.0, w["leak_frac"]))
    w["dose_in_mg"] = delivered * kept * max(0.0, w["stock_mg_ml"])
    w["wait_min"] = max(0.0, d["wait_set_min"] + w["late_min"])

def check_s5(w, d, look):
    look("volume written on the injection sheet, ml", d["volume_ml"], 0.15, 0.35, stops=False)
    look("bench timer from injection to placement, min", w["wait_min"], 12.0, 18.0)

def act_s6(w, d):
    pass

def check_s6(w, d, look):
    live = min(255.0, max(0.0, w["floor_lux"] * d["grey_per_lux"]))
    look("live floor grey minus stored background grey", live - d["bg_grey"], -20.0, 20.0)
    look("gap between the arena wall and the drawn outline on screen, cm", abs(w["arena_shift_cm"] - d["outline_cm"]), 0.0, 1.5)

def act_s7(w, d):
    light = 1.0 / (1.0 + max(0.0, w["floor_lux"] - 30.0) / 150.0)
    smell = 1.0 - min(1.0, max(0.0, w["residue_frac"]))
    calm = 1.0 - min(1.0, max(0.0, w["handling_stress"]))
    w["explore_drive"] = light * smell * calm
    tilt = min(90.0, abs(w["camera_tilt_deg"]))
    squeeze = 0.5 * (1.0 + math.cos(math.radians(tilt)))
    d["video_px_per_cm"] = 900.0 / max(1.0, w["camera_height_cm"]) * squeeze
    d["video_floor_grey"] = min(255.0, max(0.0, w["floor_lux"] * d["grey_per_lux"]))
    d["video_blur_px"] = min(1000.0, abs(w["focus_blur_px"]))
    d["video_glare_frac"] = min(1.0, max(0.0, w["glare_frac"]))
    outside_view = max(0.0, abs(w["arena_shift_cm"]) - 15.0)
    d["video_outline_off_cm"] = abs(w["arena_shift_cm"] - d["outline_cm"]) + outside_view
    d["frames_in_file"] = d["record_min"] * 60.0 * d["fps"] * (1.0 - min(1.0, max(0.0, w["dropped_frac"])))

def check_s7(w, d, look):
    look("frames in the video file", d["frames_in_file"], 44550.0, 45450.0)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    mouse_grey = min(255.0, max(0.0, d["video_floor_grey"] * w["coat_reflect"]))
    sharp = 1.0 / (1.0 + d["video_blur_px"] * d["video_blur_px"] / 100.0)
    contrast = abs(d["bg_grey"] - mouse_grey) * sharp
    seen = min(1.0, max(0.0, (contrast - d["threshold_grey"]) / 40.0))
    seen = seen * (1.0 - d["video_glare_frac"])
    seen = seen * (1.0 - min(1.0, max(0.0, d["video_outline_off_cm"] - 1.0) / 50.0))
    floor_change = abs(d["video_floor_grey"] - d["bg_grey"])
    false_blob = min(1.0, max(0.0, (floor_change - d["threshold_grey"]) / 20.0))
    found = 1.0 - (1.0 - seen) * (1.0 - false_blob)
    right = seen * (1.0 - false_blob) * (1.0 - min(1.0, max(0.0, w["dropped_frac"])))
    follow = right * (1.0 + 0.4 * (1.0 - right))
    samples = d["record_min"] * 60.0 * d["samples_per_s"]
    video_px = max(0.000001, d["video_px_per_cm"])
    jitter_cm = min(1000000.0, abs(w["camera_jitter_px"])) / video_px
    scale = video_px / max(0.01, abs(d["px_per_cm"]))
    path_m = min(1000000.0, max(0.0, w["base_path_m"]) * max(0.0, w["explore_drive"]))
    step_cm = path_m * 100.0 / samples * follow
    vehicle_m = math.sqrt(step_cm * step_cm + jitter_cm * jitter_cm) * samples / 100.0 * scale
    look("samples in which the software found an animal, percent", 100.0 * found, 95.0, 100.0)
    look("mean distance of the vehicle group, m", vehicle_m, 25.0, 60.0)

def result(w, d, effect):
    mouse_grey = min(255.0, max(0.0, d["video_floor_grey"] * w["coat_reflect"]))
    sharp = 1.0 / (1.0 + d["video_blur_px"] * d["video_blur_px"] / 100.0)
    contrast = abs(d["bg_grey"] - mouse_grey) * sharp
    seen = min(1.0, max(0.0, (contrast - d["threshold_grey"]) / 40.0))
    seen = seen * (1.0 - d["video_glare_frac"])
    seen = seen * (1.0 - min(1.0, max(0.0, d["video_outline_off_cm"] - 1.0) / 50.0))
    floor_change = abs(d["video_floor_grey"] - d["bg_grey"])
    false_blob = min(1.0, max(0.0, (floor_change - d["threshold_grey"]) / 20.0))
    right = seen * (1.0 - false_blob) * (1.0 - min(1.0, max(0.0, w["dropped_frac"])))
    follow = right * (1.0 + 0.4 * (1.0 - right))
    dose_mg_kg = max(0.0, w["dose_in_mg"]) / (max(0.1, w["body_g"]) / 1000.0)
    x = min(50.0, dose_mg_kg / 2.0)
    u = min(50.0, max(0.0, w["wait_min"]) / 15.0)
    boost = 1.1 * effect * x * math.exp(1.0 - x) * u * math.exp(1.0 - u)
    mixed = min(1.0, max(0.0, w["vial_mixup_frac"]))
    samples = d["record_min"] * 60.0 * d["samples_per_s"]
    video_px = max(0.000001, d["video_px_per_cm"])
    jitter_cm = min(1000000.0, abs(w["camera_jitter_px"])) / video_px
    scale = video_px / max(0.01, abs(d["px_per_cm"]))
    path_m = min(1000000.0, max(0.0, w["base_path_m"]) * max(0.0, w["explore_drive"]))
    measured = []
    for share in (1.0 - mixed, mixed):
        step_cm = path_m * (1.0 + boost * share) * 100.0 / samples * follow
        measured.append(math.sqrt(step_cm * step_cm + jitter_cm * jitter_cm) * samples / 100.0 * scale)
    return measured[0] - measured[1]

FLAT = 22.0
