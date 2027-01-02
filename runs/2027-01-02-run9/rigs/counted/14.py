NAME = "Contact angle goniometer on a silane-coated slide"
SUMMARY = "A glass slide is cleaned, dip-coated with a hydrophobic silane and cured, then a small water drop is placed on it and photographed from the side on a goniometer. The software fits the drop outline against a baseline and gives the static water contact angle in degrees. A high angle means the coating has made the glass water-repellent, and a low angle means it has not."
STEPS = [
    {"id": "s1", "does": "Wash the glass slide in solvent, dry it and clean it for 15 minutes under the UV-ozone lamp"},
    {"id": "s2", "does": "Mix 1 ml of silane into 50 ml of dry toluene and dip the slide for 10 minutes"},
    {"id": "s3", "does": "Rinse off loose silane and put the slide in the oven at 110 C"},
    {"id": "s4", "does": "Take the slide out after 30 minutes of curing and let it cool in a covered dish"},
    {"id": "s5", "does": "Focus the goniometer camera, set the backlight, and calibrate on the 4 mm ball and the 90 degree standard"},
    {"id": "s6", "does": "Mount the slide on the stage, level it with the bubble level and note the room conditions"},
    {"id": "s7", "does": "Fill the syringe with pure water and hang a 5 microlitre drop from the needle"},
    {"id": "s8", "does": "Lower the needle to set the drop on the slide, wait 10 seconds and capture the image"},
    {"id": "s9", "does": "Place the baseline, fit the drop outline and read the mean contact angle"},
]


def start():
    w = {
        "soil_start_frac": 0.3,
        "uv_lamp_rel": 1.0,
        "uv_extra_min": 0.0,
        "soil_frac": 0.3,
        "silane_ml": 1.0,
        "stock_active_frac": 0.95,
        "bath_water_ppm": 100.0,
        "dip_extra_min": 0.0,
        "oven_c": 22.0,
        "oven_sensor_off_c": 0.0,
        "loose_silane_ug": 0.02,
        "cure_extra_min": 0.0,
        "air_film_frac": 0.01,
        "mm_per_px": 0.01,
        "ball_true_mm": 4.0,
        "pixel_aspect": 1.0,
        "camera_roll_deg": 0.0,
        "blur_px": 1.0,
        "backlight_rel": 1.0,
        "level_err_deg": 0.0,
        "stage_tilt_deg": 0.0,
        "finger_frac": 0.0,
        "humidity_pct": 45.0,
        "room_c": 22.0,
        "water_tension_mn_m": 72.4,
        "syringe_air_ul": 0.0,
        "pump_gain": 1.0,
        "drop_ul": 0.0,
        "settle_extra_s": 0.0,
        "fall_mm": 0.0,
        "drop_offset_mm": 0.0,
        "baseline_off_px": 0.0,
        "baseline_rot_deg": 0.0,
        "threshold_off_frac": 0.0,
    }
    d = {
        "uv_set_min": 15.0,
        "toluene_ml": 50.0,
        "dip_set_min": 10.0,
        "oven_set_c": 110.0,
        "cure_set_min": 30.0,
        "ball_nominal_mm": 4.0,
        "cal_mm_per_px": 0.01,
        "drop_set_ul": 5.0,
        "settle_set_s": 10.0,
        "grafted_frac": 0.0,
        "bonded_frac": 0.0,
        "img_cover_frac": 0.0,
        "img_soil_frac": 0.0,
        "img_grease_frac": 0.0,
        "img_tension_mn_m": 72.4,
        "img_start_ul": 0.0,
        "img_left_frac": 1.0,
        "img_fall_mm": 0.0,
        "img_mm_per_px": 0.01,
        "img_aspect": 1.0,
        "img_lean_deg": 0.0,
        "img_blur_px": 1.0,
        "img_backlight_rel": 1.0,
    }
    return w, d


OWNS = {
    "s1": ["soil_start_frac", "uv_lamp_rel", "uv_extra_min", "soil_frac"],
    "s2": ["silane_ml", "stock_active_frac", "bath_water_ppm", "dip_extra_min"],
    "s3": ["oven_c", "oven_sensor_off_c", "loose_silane_ug"],
    "s4": ["cure_extra_min", "air_film_frac"],
    "s5": ["mm_per_px", "ball_true_mm", "pixel_aspect", "camera_roll_deg", "blur_px", "backlight_rel"],
    "s6": ["level_err_deg", "stage_tilt_deg", "finger_frac", "humidity_pct", "room_c"],
    "s7": ["water_tension_mn_m", "syringe_air_ul", "pump_gain", "drop_ul"],
    "s8": ["settle_extra_s", "fall_mm", "drop_offset_mm"],
    "s9": ["baseline_off_px", "baseline_rot_deg", "threshold_off_frac"],
}

TYPICAL = {
    "soil_start_frac": 0.1,
    "uv_lamp_rel": 0.1,
    "uv_extra_min": 0.5,
    "soil_frac": 0.01,
    "silane_ml": 0.03,
    "stock_active_frac": 0.03,
    "bath_water_ppm": 50.0,
    "dip_extra_min": 0.3,
    "oven_c": 2.0,
    "oven_sensor_off_c": 2.0,
    "loose_silane_ug": 0.02,
    "cure_extra_min": 1.0,
    "air_film_frac": 0.01,
    "mm_per_px": 0.0001,
    "ball_true_mm": 0.005,
    "pixel_aspect": 0.005,
    "camera_roll_deg": 0.2,
    "blur_px": 0.3,
    "backlight_rel": 0.05,
    "level_err_deg": 0.1,
    "stage_tilt_deg": 0.1,
    "finger_frac": 0.01,
    "humidity_pct": 5.0,
    "room_c": 1.0,
    "water_tension_mn_m": 0.5,
    "syringe_air_ul": 0.1,
    "pump_gain": 0.02,
    "drop_ul": 0.1,
    "settle_extra_s": 1.0,
    "fall_mm": 0.2,
    "drop_offset_mm": 0.5,
    "baseline_off_px": 1.0,
    "baseline_rot_deg": 0.2,
    "threshold_off_frac": 0.05,
}

DRIFTS = [
    "oven_c",
    "air_film_frac",
    "mm_per_px",
    "camera_roll_deg",
    "blur_px",
    "backlight_rel",
    "stage_tilt_deg",
    "finger_frac",
    "humidity_pct",
    "room_c",
    "water_tension_mn_m",
    "drop_ul",
]

LIMITS = {
    "soil_start_frac": [0.0, 1.0],
    "uv_lamp_rel": [0.0, 1.5],
    "uv_extra_min": [-15.0, 120.0],
    "soil_frac": [0.0, 1.0],
    "silane_ml": [0.0, 10.0],
    "stock_active_frac": [0.0, 1.0],
    "bath_water_ppm": [0.0, 10000.0],
    "dip_extra_min": [-10.0, 1000.0],
    "oven_c": [15.0, 250.0],
    "oven_sensor_off_c": [-80.0, 80.0],
    "loose_silane_ug": [0.0, 50.0],
    "cure_extra_min": [-30.0, 1000.0],
    "air_film_frac": [0.0, 1.0],
    "mm_per_px": [0.002, 0.05],
    "ball_true_mm": [3.0, 5.0],
    "pixel_aspect": [0.5, 2.0],
    "camera_roll_deg": [-20.0, 20.0],
    "blur_px": [0.5, 60.0],
    "backlight_rel": [0.0, 2.0],
    "level_err_deg": [-10.0, 10.0],
    "stage_tilt_deg": [-15.0, 15.0],
    "finger_frac": [0.0, 1.0],
    "humidity_pct": [0.0, 100.0],
    "room_c": [5.0, 45.0],
    "water_tension_mn_m": [20.0, 76.0],
    "syringe_air_ul": [0.0, 50.0],
    "pump_gain": [0.0, 2.0],
    "drop_ul": [0.0, 15.0],
    "settle_extra_s": [-10.0, 1800.0],
    "fall_mm": [0.0, 30.0],
    "drop_offset_mm": [-12.5, 12.5],
    "baseline_off_px": [-100.0, 100.0],
    "baseline_rot_deg": [-20.0, 20.0],
    "threshold_off_frac": [-0.5, 0.5],
}


def act_s1(w, d):
    minutes = max(0.0, d["uv_set_min"] + w["uv_extra_min"])
    dose = max(0.0, w["uv_lamp_rel"]) * minutes
    w["soil_frac"] = min(1.0, max(0.0, w["soil_start_frac"])) * math.exp(-dose / 4.0)


def check_s1(w, d, look):
    look("UV-ozone elapsed timer, min", d["uv_set_min"] + w["uv_extra_min"], 14.0, 17.0)
    look("water-break test, fraction of slide holding an even film", 1.0 - w["soil_frac"], 0.9, 1.0)


def act_s2(w, d):
    ml = max(0.0, w["silane_ml"])
    active = min(1.0, max(0.0, w["stock_active_frac"]))
    wet = min(1.0e6, max(0.0, w["bath_water_ppm"])) / 2000.0
    percent = 100.0 * active * ml / (d["toluene_ml"] + min(1.0e9, ml))
    percent = percent / (1.0 + wet * wet)
    minutes = max(0.0, d["dip_set_min"] + w["dip_extra_min"])
    d["grafted_frac"] = 1.0 - math.exp(-0.3 * percent * minutes)


def check_s2(w, d, look):
    look("silane volume on the glass syringe scale, ml", w["silane_ml"], 0.9, 1.1)
    look("bath haze by eye, grade 0 to 3", float(int(min(3.0, max(0.0, w["bath_water_ppm"] / 500.0)))), 0.0, 1.0)
    look("dip timer, min", d["dip_set_min"] + w["dip_extra_min"], 9.0, 12.0)


def act_s3(w, d):
    w["oven_c"] = min(250.0, max(15.0, d["oven_set_c"] - w["oven_sensor_off_c"]))


def check_s3(w, d, look):
    look("oven display after loading, C", w["oven_c"] + w["oven_sensor_off_c"], 106.0, 114.0)


def act_s4(w, d):
    temp = min(400.0, max(0.0, w["oven_c"]))
    minutes = max(0.0, d["cure_set_min"] + w["cure_extra_min"])
    rate = 0.15 * 2.0 ** ((temp - 110.0) / 12.0)
    intact = 1.0 / (1.0 + math.exp((temp - 230.0) / 10.0))
    d["bonded_frac"] = (1.0 - math.exp(-rate * minutes)) * intact


def check_s4(w, d, look):
    look("oven display at the end of the cure, C", w["oven_c"] + w["oven_sensor_off_c"], 106.0, 114.0)
    look("cure timer, min", d["cure_set_min"] + w["cure_extra_min"], 28.0, 40.0)


def act_s5(w, d):
    ball_px = max(1.0e-6, w["ball_true_mm"]) / max(1.0e-6, w["mm_per_px"])
    d["cal_mm_per_px"] = d["ball_nominal_mm"] / max(1.0e-6, ball_px)


def check_s5(w, d, look):
    look("scale from the calibration ball, mm per pixel", d["cal_mm_per_px"], 0.0095, 0.0105)
    look("angle read on the 90 degree standard, deg", 2.0 * math.degrees(math.atan(max(0.0, w["pixel_aspect"]))), 88.5, 91.5)
    look("lean of the needle in the image, deg", w["camera_roll_deg"], -1.0, 1.0)
    look("edge width on the ball, pixels", w["blur_px"], 0.0, 3.0)
    look("backlight grey level, 0 to 255", min(255.0, max(0.0, 210.0 * w["backlight_rel"])), 170.0, 245.0)


def act_s6(w, d):
    w["stage_tilt_deg"] = min(15.0, max(-15.0, -w["level_err_deg"]))


def check_s6(w, d, look):
    look("bubble level on the stage, deg", w["stage_tilt_deg"] + w["level_err_deg"], -0.3, 0.3)
    look("room hygrometer, percent RH", w["humidity_pct"], 30.0, 65.0, stops=False)
    look("room thermometer, C", w["room_c"], 19.0, 25.0, stops=False)


def act_s7(w, d):
    pushed = d["drop_set_ul"] * max(0.0, w["pump_gain"])
    w["drop_ul"] = min(15.0, max(0.0, pushed - max(0.0, w["syringe_air_ul"])))


def check_s7(w, d, look):
    ratio = d["cal_mm_per_px"] / max(1.0e-6, w["mm_per_px"])
    tension = w["water_tension_mn_m"] - 0.15 * (w["room_c"] - 22.0)
    look("surface tension from the hanging drop shape, mN/m", tension * ratio * ratio, 70.5, 74.0)
    look("hanging drop volume from the image, ul", w["drop_ul"] * ratio * ratio * ratio, 4.5, 5.5)


def act_s8(w, d):
    soil = min(1.0, max(0.0, w["soil_frac"]))
    film = min(1.0, max(0.0, w["air_film_frac"]))
    finger = min(1.0, max(0.0, w["finger_frac"]))
    d["img_soil_frac"] = soil
    d["img_cover_frac"] = d["grafted_frac"] * d["bonded_frac"] * (1.0 - soil)
    d["img_grease_frac"] = 1.0 - (1.0 - film) * (1.0 - finger)
    room = min(100.0, max(0.0, w["room_c"]))
    loose = max(0.0, w["loose_silane_ug"])
    tension = w["water_tension_mn_m"] - 0.15 * (room - 22.0) - 20.0 * (1.0 - math.exp(-loose / 2.0))
    d["img_tension_mn_m"] = min(80.0, max(15.0, tension))
    volume = min(1000.0, max(0.0, w["drop_ul"]))
    dryness = 1.0 - min(100.0, max(0.0, w["humidity_pct"])) / 100.0
    seconds = max(0.0, d["settle_set_s"] + w["settle_extra_s"])
    lost = 0.0075 * dryness * 2.0 ** ((room - 22.0) / 11.0) * seconds
    d["img_start_ul"] = volume
    d["img_left_frac"] = min(1.0, max(0.0, 1.0 - lost / max(1.0e-6, volume)))
    d["img_fall_mm"] = min(30.0, max(0.0, w["fall_mm"]))
    d["img_mm_per_px"] = max(1.0e-6, w["mm_per_px"])
    d["img_aspect"] = min(100.0, max(0.01, w["pixel_aspect"]))
    d["img_lean_deg"] = w["camera_roll_deg"] + 1.5 * w["stage_tilt_deg"]
    d["img_blur_px"] = max(0.0, w["blur_px"]) + 0.4 * abs(w["drop_offset_mm"])
    d["img_backlight_rel"] = max(0.0, w["backlight_rel"])


def check_s8(w, d, look):
    ratio = d["cal_mm_per_px"] / max(1.0e-6, d["img_mm_per_px"])
    volume = d["img_start_ul"] * d["img_left_frac"]
    look("drop volume from the captured image, ul", volume * ratio * ratio * ratio * d["img_aspect"], 4.3, 5.6)
    look("drop edge width in the image, pixels", d["img_blur_px"], 0.0, 4.0)
    look("image background grey level, 0 to 255", min(255.0, 210.0 * d["img_backlight_rel"]), 170.0, 245.0)
    look("image time after the drop touched, s", d["settle_set_s"] + w["settle_extra_s"], 7.0, 20.0, stops=False)


def act_s9(w, d):
    pass


def check_s9(w, d, look):
    lean = d["img_lean_deg"] - w["baseline_rot_deg"]
    look("left minus right contact angle, deg", 2.0 * lean, -4.0, 4.0)
    look("outline fit residual, pixels", 0.3 * d["img_blur_px"] + 0.05 * abs(lean), 0.0, 1.5, stops=False)


def result(w, d, effect):
    volume = d["img_start_ul"] * d["img_left_frac"]
    if volume < 0.05:
        return 0.0
    soil = d["img_soil_frac"]
    bare = (1.0 - soil) * math.cos(math.radians(30.0)) + soil * math.cos(math.radians(75.0))
    coated = effect * math.cos(math.radians(108.0)) + (1.0 - effect) * bare
    cover = d["img_cover_frac"]
    grease = d["img_grease_frac"]
    surface = cover * coated + (1.0 - cover) * bare
    surface = (1.0 - grease) * surface + grease * math.cos(math.radians(65.0))
    surface = surface + 0.027 * (72.4 - d["img_tension_mn_m"])
    angle = math.acos(min(0.995, max(-0.98, surface)))
    angle = angle * (1.0 - 0.02 * d["img_fall_mm"])
    angle = angle * d["img_left_frac"] ** 0.45
    angle = max(0.02, angle)
    c = math.cos(angle)
    shape = max(1.0e-9, (1.0 - c) * (1.0 - c) * (2.0 + c))
    radius_mm = (3.0 * volume / (math.pi * shape)) ** (1.0 / 3.0)
    radius_px = radius_mm / max(1.0e-6, d["img_mm_per_px"])
    edge_px = d["img_blur_px"] * (w["threshold_off_frac"] + 0.5 * (d["img_backlight_rel"] - 1.0))
    seen_px = max(1.0e-3, radius_px - edge_px)
    seen_cos = (c * radius_px + w["baseline_off_px"]) / seen_px
    seen = math.acos(min(1.0, max(-1.0, seen_cos)))
    seen = 2.0 * math.atan(d["img_aspect"] * math.tan(seen / 2.0))
    lean = min(45.0, max(-45.0, d["img_lean_deg"] - w["baseline_rot_deg"]))
    reported = math.degrees(seen) - 0.4 * min(50.0, volume) - 0.01 * lean * lean
    return min(180.0, max(0.0, reported))


FLAT = 80.0
