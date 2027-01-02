NAME = "Tube rotator western blot antibody run"
SUMMARY = "A blotted membrane carrying control and treated lysate lanes is blocked, rolled into a 50 ml tube and turned on a tube rotator with primary antibody overnight in the cold room, then washed, given HRP secondary, washed again and imaged by chemiluminescence. The result is the background-subtracted target band of the treated lanes over that of the control lanes, divided by the same ratio from a total protein stain."
STEPS = [
    {"id": "s1", "does": "Image the total protein stain on the membrane, then block it for 60 min in 2.5 g milk powder in 50 ml TBST"},
    {"id": "s2", "does": "Roll the membrane into a 50 ml tube and add 10 ml buffer with 10 ul primary antibody"},
    {"id": "s3", "does": "Cap the tube, clip it on the rotator in the cold room at 4 C and start it at 12 rpm for the night"},
    {"id": "s4", "does": "Take the tube off after 16 h, pour off the primary and wash three times for 10 min with 20 ml TBST on the rotator"},
    {"id": "s5", "does": "Add 10 ml buffer with 1 ul HRP secondary antibody and start rotating at room temperature"},
    {"id": "s6", "does": "Stop the secondary after 60 min and wash three times for 10 min with 20 ml TBST on the rotator"},
    {"id": "s7", "does": "Mix the two ECL reagents, spread 2 ml over the membrane and lay it under film in the imager"},
    {"id": "s8", "does": "Expose for 60 s on the cooled camera and read the normalised treated over control band ratio"},
]


def start():
    w = {
        "load_ratio": 1.0,
        "stain_err": 0.0,
        "milk_g": 2.5,
        "block_extra_min": 0.0,
        "blocked_frac": 0.0,
        "ab1_pip_err": 0.0,
        "ab1_buf_err_ml": 0.0,
        "ab1_ng_ml": 0.0,
        "ab1_ml": 0.0,
        "ab1_active": 1.0,
        "overlap_frac": 0.0,
        "cold_off_c": 0.0,
        "cold_c": 4.0,
        "rotor_dial_off_rpm": 0.0,
        "rotor_rpm": 0.0,
        "leak_ml_h": 0.0,
        "primary_extra_h": 0.0,
        "logger_off_c": 0.0,
        "wash1_short_ml": 0.0,
        "wash1_extra_min": 0.0,
        "tween_pct": 0.1,
        "ab2_pip_err": 0.0,
        "ab2_ng_ml": 0.0,
        "ab2_ml": 0.0,
        "hrp_active": 1.0,
        "room_c": 22.0,
        "secondary_extra_min": 0.0,
        "wash2_short_ml": 0.0,
        "wash2_extra_min": 0.0,
        "ecl_short_ml": 0.0,
        "ecl_ml": 0.0,
        "peroxide_frac": 0.5,
        "ecl_active": 1.0,
        "bubble_frac": 0.0,
        "wait_extra_min": 0.0,
        "camera_gain": 1.0,
        "stray_cps": 0.0,
        "flat_err": 0.0,
        "ccd_c": -25.0,
    }
    d = {
        "block_set_min": 60.0,
        "stain_ratio": 1.0,
        "ab1_set_ul": 10.0,
        "ab1_set_ml": 10.0,
        "cold_set_c": 4.0,
        "rotor_set_rpm": 12.0,
        "primary_set_h": 16.0,
        "wash_count": 3.0,
        "wash_set_ml": 20.0,
        "wash_set_min": 10.0,
        "ab2_set_ul": 1.0,
        "ab2_set_ml": 10.0,
        "secondary_set_min": 60.0,
        "ecl_set_ml": 2.0,
        "wait_set_min": 3.0,
        "exposure_s": 60.0,
        "bias_counts": 100.0,
        "full_scale": 65535.0,
        "bound_control": 0.0,
        "bound_treated": 0.0,
        "bound_background": 0.0,
        "hrp_control": 0.0,
        "hrp_treated": 0.0,
        "hrp_background": 0.0,
        "glow_treated": 0.0,
        "glow_background": 0.0,
        "counts_per_glow": 0.0,
        "floor_counts": 0.0,
        "treated_view": 1.0,
        "control_raw": 0.0,
        "background_raw": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["load_ratio", "stain_err", "milk_g", "block_extra_min", "blocked_frac"],
    "s2": ["ab1_pip_err", "ab1_buf_err_ml", "ab1_ng_ml", "ab1_ml", "ab1_active", "overlap_frac"],
    "s3": ["cold_off_c", "cold_c", "rotor_dial_off_rpm", "rotor_rpm", "leak_ml_h"],
    "s4": ["primary_extra_h", "logger_off_c", "wash1_short_ml", "wash1_extra_min", "tween_pct"],
    "s5": ["ab2_pip_err", "ab2_ng_ml", "ab2_ml", "hrp_active", "room_c"],
    "s6": ["secondary_extra_min", "wash2_short_ml", "wash2_extra_min"],
    "s7": ["ecl_short_ml", "ecl_ml", "peroxide_frac", "ecl_active", "bubble_frac"],
    "s8": ["wait_extra_min", "camera_gain", "stray_cps", "flat_err", "ccd_c"],
}

TYPICAL = {
    "load_ratio": 0.05,
    "stain_err": 0.04,
    "milk_g": 0.05,
    "block_extra_min": 5.0,
    "blocked_frac": 0.01,
    "ab1_pip_err": 0.03,
    "ab1_buf_err_ml": 0.2,
    "ab1_ng_ml": 40.0,
    "ab1_ml": 0.2,
    "ab1_active": 0.05,
    "overlap_frac": 0.02,
    "cold_off_c": 0.5,
    "cold_c": 0.7,
    "rotor_dial_off_rpm": 0.5,
    "rotor_rpm": 0.5,
    "leak_ml_h": 0.01,
    "primary_extra_h": 0.5,
    "logger_off_c": 0.3,
    "wash1_short_ml": 1.0,
    "wash1_extra_min": 1.0,
    "tween_pct": 0.01,
    "ab2_pip_err": 0.06,
    "ab2_ng_ml": 7.0,
    "ab2_ml": 0.2,
    "hrp_active": 0.05,
    "room_c": 1.0,
    "secondary_extra_min": 3.0,
    "wash2_short_ml": 1.0,
    "wash2_extra_min": 1.0,
    "ecl_short_ml": 0.05,
    "ecl_ml": 0.05,
    "peroxide_frac": 0.02,
    "ecl_active": 0.05,
    "bubble_frac": 0.01,
    "wait_extra_min": 0.5,
    "camera_gain": 0.02,
    "stray_cps": 0.5,
    "flat_err": 0.02,
    "ccd_c": 0.5,
}

DRIFTS = [
    "ab1_ml",
    "ab1_active",
    "overlap_frac",
    "cold_c",
    "rotor_rpm",
    "leak_ml_h",
    "ab2_ml",
    "hrp_active",
    "room_c",
    "ecl_ml",
    "ecl_active",
    "bubble_frac",
    "stray_cps",
    "ccd_c",
]

LIMITS = {
    "load_ratio": [0.0, 10.0],
    "stain_err": [-1.0, 3.0],
    "milk_g": [0.0, 20.0],
    "block_extra_min": [-60.0, 1000.0],
    "blocked_frac": [0.0, 1.0],
    "ab1_pip_err": [-1.0, 1.0],
    "ab1_buf_err_ml": [-10.0, 40.0],
    "ab1_ng_ml": [0.0, 1000000.0],
    "ab1_ml": [0.0, 50.0],
    "ab1_active": [0.0, 1.0],
    "overlap_frac": [0.0, 1.0],
    "cold_off_c": [-10.0, 20.0],
    "cold_c": [-10.0, 30.0],
    "rotor_dial_off_rpm": [-12.0, 28.0],
    "rotor_rpm": [0.0, 40.0],
    "leak_ml_h": [0.0, 50.0],
    "primary_extra_h": [-16.0, 80.0],
    "logger_off_c": [-10.0, 10.0],
    "wash1_short_ml": [-30.0, 20.0],
    "wash1_extra_min": [-10.0, 120.0],
    "tween_pct": [0.0, 10.0],
    "ab2_pip_err": [-1.0, 1.0],
    "ab2_ng_ml": [0.0, 1000000.0],
    "ab2_ml": [0.0, 50.0],
    "hrp_active": [0.0, 1.0],
    "room_c": [5.0, 40.0],
    "secondary_extra_min": [-60.0, 1000.0],
    "wash2_short_ml": [-30.0, 20.0],
    "wash2_extra_min": [-10.0, 120.0],
    "ecl_short_ml": [-8.0, 2.0],
    "ecl_ml": [0.0, 10.0],
    "peroxide_frac": [0.0, 1.0],
    "ecl_active": [0.0, 1.0],
    "bubble_frac": [0.0, 1.0],
    "wait_extra_min": [-3.0, 240.0],
    "camera_gain": [0.0, 3.0],
    "stray_cps": [0.0, 100000.0],
    "flat_err": [-1.0, 1.0],
    "ccd_c": [-40.0, 40.0],
}


def act_s1(w, d):
    d["stain_ratio"] = max(0.0, w["load_ratio"]) * max(0.0, 1.0 + w["stain_err"])
    milk = max(0.0, w["milk_g"])
    minutes = max(0.0, d["block_set_min"] + w["block_extra_min"])
    w["blocked_frac"] = milk / (milk + 0.1) * (1.0 - math.exp(-minutes / 12.0))


def check_s1(w, d, look):
    look("total protein stain, treated over control lanes", d["stain_ratio"], 0.7, 1.4)
    look("balance reading for milk powder, g", w["milk_g"], 2.3, 2.7)
    look("bench timer at end of blocking, min", d["block_set_min"] + w["block_extra_min"], 45.0, 120.0, stops=False)


def act_s2(w, d):
    ul = max(0.0, d["ab1_set_ul"] * (1.0 + w["ab1_pip_err"]))
    ml = max(0.0, d["ab1_set_ml"] + w["ab1_buf_err_ml"])
    w["ab1_ml"] = ml
    w["ab1_ng_ml"] = min(1000000.0, ul * 1000.0 / max(ml, 0.01))


def check_s2(w, d, look):
    look("primary volume against the tube graduations, ml", w["ab1_ml"], 8.5, 11.5)


def act_s3(w, d):
    w["cold_c"] = d["cold_set_c"] + w["cold_off_c"]
    w["rotor_rpm"] = max(0.0, d["rotor_set_rpm"] + w["rotor_dial_off_rpm"])


def check_s3(w, d, look):
    look("cold room controller display, C", w["cold_c"] - w["cold_off_c"], 2.0, 8.0)
    look("turns of the rotator counted over one minute", w["rotor_rpm"], 9.0, 15.0)


def act_s4(w, d):
    hours = max(0.0, d["primary_set_h"] + w["primary_extra_h"])
    before = max(0.0, w["ab1_ml"])
    after = max(0.0, before - max(0.0, w["leak_ml_h"]) * hours)
    w["ab1_ml"] = after
    wet = min(1.0, 0.5 * (before + after) / 4.0)
    moving = 1.0 - math.exp(-max(0.0, w["rotor_rpm"]) / 2.0)
    temp = min(60.0, max(-40.0, w["cold_c"]))
    liquid = 1.0 if temp > -1.0 else 0.02
    rate = 0.25 * liquid * 2.0 ** ((temp - 4.0) / 10.0)
    spoiled = math.exp(-0.05 * max(0.0, temp - 20.0))
    conc = max(0.0, w["ab1_ng_ml"]) * max(0.0, w["ab1_active"]) * spoiled
    bound = conc / (conc + 300.0) * (1.0 - math.exp(-rate * hours))
    open_part = 1.0 - min(1.0, max(0.0, w["overlap_frac"]))
    bare = 1.0 - min(1.0, max(0.0, w["blocked_frac"]))
    sticky = conc / 1000.0 * (0.02 + bare) * 2.0 ** ((temp - 4.0) / 8.0) * min(1.0, hours / 16.0)
    wash_ml = max(0.0, d["wash_set_ml"] - w["wash1_short_ml"])
    wash_min = max(0.0, d["wash_set_min"] + w["wash1_extra_min"])
    tween = max(0.0, w["tween_pct"])
    power = 1.5 * d["wash_count"] * (1.0 - math.exp(-wash_min / 4.0)) * tween / (tween + 0.03) * min(1.0, wash_ml / 10.0) * (0.3 + 0.7 * moving)
    left = math.exp(-power)
    kept = math.exp(-1.5 * max(0.0, tween - 0.3))
    d["bound_control"] = bound * kept * wet * (moving + 0.6 * (1.0 - moving))
    d["bound_treated"] = bound * kept * wet * (moving + 0.15 * (1.0 - moving)) * open_part * max(0.0, w["load_ratio"])
    d["bound_background"] = sticky * (0.2 + 0.8 * left) + 0.3 * conc / 1000.0 * left


def check_s4(w, d, look):
    look("cold room logger over the night, C", w["cold_c"] + w["logger_off_c"], 2.0, 8.0)
    look("rotator turns counted over one minute at take-off", w["rotor_rpm"], 9.0, 15.0)
    look("primary left in the tube by the graduations, ml", w["ab1_ml"], 8.0, 11.5)
    look("primary incubation from the written start and stop times, h", d["primary_set_h"] + w["primary_extra_h"], 12.0, 20.0)
    look("wash volume against the tube graduations, ml", d["wash_set_ml"] - w["wash1_short_ml"], 15.0, 30.0)
    look("bench timer for each wash, min", d["wash_set_min"] + w["wash1_extra_min"], 5.0, 20.0, stops=False)


def act_s5(w, d):
    ul = max(0.0, d["ab2_set_ul"] * (1.0 + w["ab2_pip_err"]))
    w["ab2_ml"] = d["ab2_set_ml"]
    w["ab2_ng_ml"] = ul * 1000.0 / max(w["ab2_ml"], 0.01)


def check_s5(w, d, look):
    look("secondary volume against the tube graduations, ml", w["ab2_ml"], 8.5, 11.5)


def act_s6(w, d):
    minutes = max(0.0, d["secondary_set_min"] + w["secondary_extra_min"])
    before = max(0.0, w["ab2_ml"])
    after = max(0.0, before - max(0.0, w["leak_ml_h"]) * minutes / 60.0)
    w["ab2_ml"] = after
    wet = min(1.0, 0.5 * (before + after) / 4.0)
    moving = 1.0 - math.exp(-max(0.0, w["rotor_rpm"]) / 2.0)
    temp = min(60.0, max(-20.0, w["room_c"]))
    rate = 2.0 ** ((temp - 22.0) / 10.0) / 15.0
    conc = max(0.0, w["ab2_ng_ml"])
    active = max(0.0, w["hrp_active"])
    taken = conc / (conc + 50.0) * (1.0 - math.exp(-rate * minutes)) * active
    open_part = 1.0 - min(1.0, max(0.0, w["overlap_frac"]))
    bare = 1.0 - min(1.0, max(0.0, w["blocked_frac"]))
    wash_ml = max(0.0, d["wash_set_ml"] - w["wash2_short_ml"])
    wash_min = max(0.0, d["wash_set_min"] + w["wash2_extra_min"])
    tween = max(0.0, w["tween_pct"])
    power = 1.5 * d["wash_count"] * (1.0 - math.exp(-wash_min / 4.0)) * tween / (tween + 0.03) * min(1.0, wash_ml / 10.0) * (0.3 + 0.7 * moving)
    left = math.exp(-power)
    kept = math.exp(-1.5 * max(0.0, tween - 0.3))
    d["hrp_control"] = d["bound_control"] * taken * kept * wet * (moving + 0.6 * (1.0 - moving))
    d["hrp_treated"] = d["bound_treated"] * taken * kept * wet * (moving + 0.15 * (1.0 - moving)) * open_part
    sticky = 0.3 * conc / 100.0 * active * (0.02 + 0.5 * bare)
    d["hrp_background"] = d["bound_background"] * taken + sticky * (0.2 + 0.8 * left) + 0.5 * conc / 100.0 * active * left


def check_s6(w, d, look):
    look("room thermometer, C", w["room_c"], 18.0, 26.0, stops=False)
    look("rotator turns counted over one minute", w["rotor_rpm"], 9.0, 15.0)
    look("secondary left in the tube by the graduations, ml", w["ab2_ml"], 8.0, 11.5)
    look("bench timer at end of secondary, min", d["secondary_set_min"] + w["secondary_extra_min"], 45.0, 90.0)
    look("wash volume against the tube graduations, ml", d["wash_set_ml"] - w["wash2_short_ml"], 15.0, 30.0)
    look("bench timer for each wash, min", d["wash_set_min"] + w["wash2_extra_min"], 5.0, 20.0, stops=False)


def act_s7(w, d):
    w["ecl_ml"] = max(0.0, d["ecl_set_ml"] - w["ecl_short_ml"])


def check_s7(w, d, look):
    look("ECL volume by the pipette graduations, ml", w["ecl_ml"], 1.5, 3.0, stops=False)


def act_s8(w, d):
    wait = max(0.0, d["wait_set_min"] + w["wait_extra_min"])
    mix = max(0.0, 4.0 * w["peroxide_frac"] * (1.0 - w["peroxide_frac"]))
    shine = min(1.0, max(0.0, w["ecl_ml"]) / 1.5) * mix * max(0.0, w["ecl_active"]) * math.exp(-wait / 40.0)
    glow_control = d["hrp_control"] * shine
    d["glow_treated"] = d["hrp_treated"] * shine
    d["glow_background"] = d["hrp_background"] * shine
    gain = max(0.0, w["camera_gain"])
    ccd = min(60.0, max(-60.0, w["ccd_c"]))
    dark = 0.5 * 2.0 ** ((ccd + 25.0) / 6.0)
    d["counts_per_glow"] = 550.0 * gain * d["exposure_s"]
    d["floor_counts"] = d["bias_counts"] + d["exposure_s"] * (dark + max(0.0, w["stray_cps"]) * gain)
    d["treated_view"] = (1.0 - min(1.0, max(0.0, w["bubble_frac"]))) * max(0.0, 1.0 + w["flat_err"])
    band = glow_control + d["glow_background"]
    patch = d["glow_background"]
    d["control_raw"] = min(d["full_scale"], d["floor_counts"] + d["counts_per_glow"] * band / (1.0 + band / 6.0))
    d["background_raw"] = min(d["full_scale"], d["floor_counts"] + d["counts_per_glow"] * patch / (1.0 + patch / 6.0))


def check_s8(w, d, look):
    look("camera sensor temperature on the imager screen, C", w["ccd_c"], -30.0, -20.0)
    look("control band raw counts", d["control_raw"], 4000.0, 45000.0)
    look("empty membrane patch raw counts", d["background_raw"], 150.0, 5000.0)


def result(w, d, effect):
    band = d["glow_treated"] * (1.0 + 1.5 * effect) + d["glow_background"]
    light = d["counts_per_glow"] * band / (1.0 + band / 6.0) * d["treated_view"]
    treated_raw = min(d["full_scale"], d["floor_counts"] + light)
    patch = d["background_raw"]
    limit = 3.0 * math.sqrt(max(0.0, patch) + 100.0) + 0.2 * max(0.0, patch - d["bias_counts"])
    treated_net = max(limit, treated_raw - patch)
    control_net = max(limit, d["control_raw"] - patch)
    return treated_net / control_net / max(0.05, d["stain_ratio"])


FLAT = 1.5
