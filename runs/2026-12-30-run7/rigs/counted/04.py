NAME = "Mouse perfusion fixation rig"
SUMMARY = "An anaesthetised, treated mouse is flushed through the heart with heparinised saline and then with 4% paraformaldehyde from a peristaltic pump, and its brain is removed, postfixed, sectioned and stained. The result is the fluorescence contrast of the labelled cells over the surrounding tissue, which rises if the treatment induced the marker protein. The pump has no flow or pressure sensor, so delivery is judged from the bottle level, the colour of the liver and the stiffness of the body."
STEPS = [
    {"id": "s1", "does": "Weigh paraformaldehyde, dissolve it in warm buffer, set the pH with the meter, filter and chill"},
    {"id": "s2", "does": "Calibrate the peristaltic pump by collecting a counted number of turns in a cylinder, then prime the line with saline"},
    {"id": "s3", "does": "Weigh the mouse, inject pentobarbital by weight and test the toe pinch reflex"},
    {"id": "s4", "does": "Open the chest, put the needle in the left ventricle and cut the right atrium"},
    {"id": "s5", "does": "Flush the blood out with heparinised saline until the liver is pale"},
    {"id": "s6", "does": "Move the line to the fixative and perfuse until the body is stiff"},
    {"id": "s7", "does": "Remove the brain and postfix it overnight in the refrigerator"},
    {"id": "s8", "does": "Cut sections on the vibratome and stain them with the fluorescent antibody"},
    {"id": "s9", "does": "Take a dark frame, image the sections and read the contrast of labelled cells over background"},
]


def start():
    w = {
        "pfa_g": 0.0,
        "chem_balance_off_g": 0.0,
        "solution_c": 20.0,
        "hotplate_probe_off_c": 0.0,
        "pfa_dissolved_frac": 0.0,
        "pfa_ph": 7.0,
        "ph_meter_off": 0.0,
        "tubing_ml_per_rev": 0.2,
        "cylinder_err_frac": 0.0,
        "line_air_ml": 0.0,
        "mouse_g": 25.0,
        "mouse_scale_off_g": 0.0,
        "drug_stock_mg_ml": 20.0,
        "injected_ml": 0.0,
        "injected_ip_frac": 1.0,
        "drug_mg_kg": 0.0,
        "heart_bpm": 550.0,
        "needle_off_mm": 0.0,
        "needle_depth_mm": 0.0,
        "aorta_share": 0.0,
        "atrium_cut_mm": 0.0,
        "chest_to_flow_min": 0.0,
        "heparin_u_ml": 10.0,
        "flush_ml": 0.0,
        "vessels_open_frac": 1.0,
        "blood_left_frac": 1.0,
        "switch_air_ml": 0.0,
        "fix_ml": 0.0,
        "fixed_frac": 0.0,
        "postfix_h": 0.0,
        "fridge_c": 4.0,
        "fridge_sensor_off_c": 0.0,
        "brain_damage_frac": 0.0,
        "vibratome_off_um": 0.0,
        "section_um": 0.0,
        "antibody_stock_ug_ml": 1000.0,
        "antibody_ug_ml": 0.0,
        "antigen_kept_frac": 0.0,
        "lamp_rel": 1.0,
        "camera_dark_counts": 100.0,
        "focus_off_um": 0.0,
    }
    d = {
        "set_pfa_g": 40.0,
        "pfa_volume_ml": 1000.0,
        "set_solution_c": 60.0,
        "set_ph": 7.4,
        "cal_revs": 50.0,
        "cal_ml_per_rev": 0.2,
        "set_flow_ml_min": 8.0,
        "pump_rpm": 0.0,
        "weight_read_g": 0.0,
        "dose_mg_kg": 100.0,
        "drug_label_mg_ml": 20.0,
        "needle_mark_mm": 5.0,
        "plan_cut_mm": 3.0,
        "plan_chest_min": 2.0,
        "flush_min": 2.5,
        "fix_min": 4.0,
        "set_postfix_h": 24.0,
        "set_fridge_c": 4.0,
        "set_section_um": 40.0,
        "antibody_dilution": 500.0,
        "exposure_ms": 100.0,
        "dark_counts": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["pfa_g", "chem_balance_off_g", "solution_c", "hotplate_probe_off_c", "pfa_dissolved_frac", "pfa_ph", "ph_meter_off"],
    "s2": ["tubing_ml_per_rev", "cylinder_err_frac", "line_air_ml"],
    "s3": ["mouse_g", "mouse_scale_off_g", "drug_stock_mg_ml", "injected_ml", "injected_ip_frac", "drug_mg_kg", "heart_bpm"],
    "s4": ["needle_off_mm", "needle_depth_mm", "aorta_share", "atrium_cut_mm", "chest_to_flow_min"],
    "s5": ["heparin_u_ml", "flush_ml", "vessels_open_frac", "blood_left_frac"],
    "s6": ["switch_air_ml", "fix_ml", "fixed_frac"],
    "s7": ["postfix_h", "fridge_c", "fridge_sensor_off_c", "brain_damage_frac"],
    "s8": ["vibratome_off_um", "section_um", "antibody_stock_ug_ml", "antibody_ug_ml", "antigen_kept_frac"],
    "s9": ["lamp_rel", "camera_dark_counts", "focus_off_um"],
}

TYPICAL = {
    "pfa_g": 0.1,
    "chem_balance_off_g": 0.02,
    "solution_c": 1.5,
    "hotplate_probe_off_c": 1.0,
    "pfa_dissolved_frac": 0.01,
    "pfa_ph": 0.05,
    "ph_meter_off": 0.03,
    "tubing_ml_per_rev": 0.005,
    "cylinder_err_frac": 0.01,
    "line_air_ml": 0.01,
    "mouse_g": 0.2,
    "mouse_scale_off_g": 0.1,
    "drug_stock_mg_ml": 0.5,
    "injected_ml": 0.005,
    "injected_ip_frac": 0.03,
    "drug_mg_kg": 5.0,
    "heart_bpm": 30.0,
    "needle_off_mm": 0.4,
    "needle_depth_mm": 0.4,
    "aorta_share": 0.03,
    "atrium_cut_mm": 0.5,
    "chest_to_flow_min": 0.4,
    "heparin_u_ml": 0.5,
    "flush_ml": 0.7,
    "vessels_open_frac": 0.03,
    "blood_left_frac": 0.01,
    "switch_air_ml": 0.01,
    "fix_ml": 1.0,
    "fixed_frac": 0.02,
    "postfix_h": 1.0,
    "fridge_c": 0.7,
    "fridge_sensor_off_c": 0.5,
    "brain_damage_frac": 0.02,
    "vibratome_off_um": 1.0,
    "section_um": 1.5,
    "antibody_stock_ug_ml": 50.0,
    "antibody_ug_ml": 0.1,
    "antigen_kept_frac": 0.02,
    "lamp_rel": 0.03,
    "camera_dark_counts": 2.0,
    "focus_off_um": 0.7,
}

DRIFTS = [
    "pfa_dissolved_frac",
    "pfa_ph",
    "ph_meter_off",
    "tubing_ml_per_rev",
    "line_air_ml",
    "drug_mg_kg",
    "heart_bpm",
    "needle_depth_mm",
    "aorta_share",
    "vessels_open_frac",
    "fridge_c",
    "fridge_sensor_off_c",
    "antibody_stock_ug_ml",
    "antigen_kept_frac",
    "lamp_rel",
    "camera_dark_counts",
    "focus_off_um",
]


def act_s1(w, d):
    w["pfa_g"] = d["set_pfa_g"] - w["chem_balance_off_g"]
    w["solution_c"] = d["set_solution_c"] + w["hotplate_probe_off_c"]
    w["pfa_dissolved_frac"] = max(0.0, min(1.0, (w["solution_c"] - 30.0) / 25.0))
    w["pfa_ph"] = d["set_ph"] - w["ph_meter_off"]


def check_s1(w, d, look):
    look("chemical balance, g paraformaldehyde", w["pfa_g"] + w["chem_balance_off_g"], 39.5, 40.5)
    look("hotplate probe display, C", w["solution_c"] - w["hotplate_probe_off_c"], 55.0, 65.0)
    look("powder still undissolved before filtering, percent by eye", 100.0 * (1.0 - w["pfa_dissolved_frac"]), -2.0, 10.0)
    look("pH meter in the fixative", w["pfa_ph"] + w["ph_meter_off"], 7.2, 7.6)


def act_s2(w, d):
    collected = max(0.0, w["tubing_ml_per_rev"]) * d["cal_revs"]
    read_ml = collected * (1.0 + w["cylinder_err_frac"])
    d["cal_ml_per_rev"] = max(0.02, read_ml / d["cal_revs"])
    d["pump_rpm"] = min(100.0, d["set_flow_ml_min"] / d["cal_ml_per_rev"])


def check_s2(w, d, look):
    collected = max(0.0, w["tubing_ml_per_rev"]) * d["cal_revs"]
    look("volume collected in the cylinder for 50 turns, ml", collected * (1.0 + w["cylinder_err_frac"]), 8.0, 12.0)
    look("pump display, ml/min worked out from turns and stored calibration", d["pump_rpm"] * d["cal_ml_per_rev"], 7.5, 8.5)
    look("air seen in the clear tubing after priming, ml by eye", w["line_air_ml"], -0.05, 0.05)


def act_s3(w, d):
    d["weight_read_g"] = w["mouse_g"] + w["mouse_scale_off_g"]
    dose_mg = d["dose_mg_kg"] * max(0.0, d["weight_read_g"]) / 1000.0
    w["injected_ml"] = dose_mg / d["drug_label_mg_ml"]
    given_mg = max(0.0, w["injected_ml"]) * max(0.0, w["drug_stock_mg_ml"]) * max(0.0, min(1.0, w["injected_ip_frac"]))
    w["drug_mg_kg"] = given_mg / (max(1.0, w["mouse_g"]) / 1000.0)
    w["heart_bpm"] = 400.0 * max(0.0, min(1.0, 1.0 - (w["drug_mg_kg"] - 130.0) / 100.0))


def check_s3(w, d, look):
    look("animal scale, g", w["mouse_g"] + w["mouse_scale_off_g"], 18.0, 35.0)
    look("volume injected, read on the syringe, ml", w["injected_ml"], 0.08, 0.2, stops=False)
    look("toe pinch withdrawal, 0 none to 1 full", max(0.0, min(1.0, (75.0 - w["drug_mg_kg"]) / 50.0)), 0.0, 0.05)


def act_s4(w, d):
    movement = max(0.0, min(1.0, (75.0 - w["drug_mg_kg"]) / 50.0))
    w["needle_depth_mm"] = d["needle_mark_mm"] + w["needle_off_mm"] - 4.0 * movement
    seated = max(0.0, min(1.0, (w["needle_depth_mm"] - 2.0) / 2.0))
    not_through = max(0.0, min(1.0, (8.0 - w["needle_depth_mm"]) / 2.0))
    w["aorta_share"] = seated * not_through
    w["atrium_cut_mm"] = d["plan_cut_mm"]
    w["chest_to_flow_min"] = d["plan_chest_min"]


def check_s4(w, d, look):
    look("heartbeat counted by eye in the open chest, per min", w["heart_bpm"], 200.0, 600.0)
    look("needle depth judged from the sleeve on the needle, mm", w["needle_depth_mm"], 3.0, 7.0)
    look("bench timer, chest opening to pump start, min", w["chest_to_flow_min"], 0.0, 4.0, stops=False)


def act_s5(w, d):
    flow = max(0.0, w["tubing_ml_per_rev"]) * d["pump_rpm"]
    w["flush_ml"] = flow * d["flush_min"]
    beating = max(0.0, min(1.0, w["heart_bpm"] / 300.0))
    stasis_min = max(0.0, w["chest_to_flow_min"]) + 6.0 * (1.0 - beating)
    heparin_lack = 1.0 - max(0.0, min(1.0, w["heparin_u_ml"] / 8.0))
    clot = max(0.0, min(1.0, max(0.0, (stasis_min - 4.0) / 6.0) + 0.4 * heparin_lack))
    air = max(0.0, min(100.0, w["line_air_ml"])) / 0.2
    w["vessels_open_frac"] = (1.0 - clot) / (1.0 + air * air)
    outflow = max(0.0, min(1.0, w["atrium_cut_mm"] / 1.5))
    share = max(0.0, min(1.0, w["aorta_share"]))
    through_ml = w["flush_ml"] * share * outflow * w["vessels_open_frac"]
    w["blood_left_frac"] = math.exp(-max(0.0, min(400.0, through_ml / 4.0)))


def check_s5(w, d, look):
    share = max(0.0, min(1.0, w["aorta_share"]))
    look("drop of the saline level on the bottle marks, ml", w["flush_ml"], 15.0, 25.0, stops=False)
    look("fluid coming from the nose, ml by eye", w["flush_ml"] * (1.0 - share) * 0.5, -0.5, 2.0)
    look("liver paleness by eye, 0 dark red to 10 pale", 10.0 * (1.0 - w["blood_left_frac"]), 8.0, 10.5)


def act_s6(w, d):
    flow = max(0.0, w["tubing_ml_per_rev"]) * d["pump_rpm"]
    w["fix_ml"] = flow * d["fix_min"]
    air = max(0.0, min(100.0, w["switch_air_ml"])) / 0.2
    w["vessels_open_frac"] = max(0.0, min(1.0, w["vessels_open_frac"])) / (1.0 + air * air)
    outflow = max(0.0, min(1.0, w["atrium_cut_mm"] / 1.5))
    share = max(0.0, min(1.0, w["aorta_share"]))
    through_ml = w["fix_ml"] * share * outflow * w["vessels_open_frac"]
    dissolved_g = max(0.0, w["pfa_g"]) * max(0.0, min(1.0, w["pfa_dissolved_frac"]))
    percent = 100.0 * dissolved_g / d["pfa_volume_ml"]
    ph_factor = max(0.0, min(1.0, 1.0 - (abs(w["pfa_ph"] - 7.4) - 0.5) / 1.5))
    dose = (percent / 4.0) * (through_ml / 20.0) * ph_factor
    w["fixed_frac"] = 1.0 - math.exp(-max(0.0, min(400.0, 3.0 * dose)))


def check_s6(w, d, look):
    look("drop of the fixative level on the bottle marks, ml", w["fix_ml"], 25.0, 40.0)
    look("stiffness of neck and tail by hand, 0 limp to 10 rigid", 10.0 * w["fixed_frac"], 7.0, 10.5)


def act_s7(w, d):
    w["postfix_h"] = d["set_postfix_h"]
    w["fridge_c"] = d["set_fridge_c"] - w["fridge_sensor_off_c"]


def check_s7(w, d, look):
    look("refrigerator display, C", w["fridge_c"] + w["fridge_sensor_off_c"], 2.0, 8.0)
    look("postfix time from the times written on the vial, h", w["postfix_h"], 16.0, 30.0, stops=False)
    look("brain surface nicked or torn, percent by eye", 100.0 * w["brain_damage_frac"], -5.0, 15.0)


def act_s8(w, d):
    hours = max(0.0, min(10000.0, w["postfix_h"]))
    temp = max(-40.0, min(80.0, w["fridge_c"]))
    speed = 2.0 ** ((temp - 4.0) / 10.0)
    perfused = max(0.0, min(1.0, w["fixed_frac"]))
    soaked = 0.4 * (1.0 - math.exp(-min(400.0, hours * speed / 12.0)))
    fixed = perfused + (1.0 - perfused) * soaked
    masked = math.exp(-min(400.0, max(0.0, hours * speed - 48.0) / 72.0))
    unfrozen = max(0.0, min(1.0, (temp + 5.0) / 4.0))
    intact = 1.0 - max(0.0, min(1.0, w["brain_damage_frac"]))
    w["antigen_kept_frac"] = fixed * masked * unfrozen * intact
    w["section_um"] = max(0.0, d["set_section_um"] + w["vibratome_off_um"])
    w["antibody_ug_ml"] = max(0.0, w["antibody_stock_ug_ml"]) / d["antibody_dilution"]


def check_s8(w, d, look):
    perfused = max(0.0, min(1.0, w["fixed_frac"]))
    unfrozen = max(0.0, min(1.0, (w["fridge_c"] + 5.0) / 4.0))
    intact = 1.0 - max(0.0, min(1.0, w["brain_damage_frac"]))
    firmness = min(1.0, 0.3 + 0.8 * perfused) * unfrozen * intact
    look("vibratome display, um advance commanded per cut", d["set_section_um"], 39.0, 41.0, stops=False)
    look("whole sections out of 10, counted in the well", 10.0 * firmness, 7.0, 10.0)


def act_s9(w, d):
    d["dark_counts"] = max(0.0, min(4095.0, w["camera_dark_counts"]))


def check_s9(w, d, look):
    blood = max(0.0, min(1.0, w["blood_left_frac"]))
    excess_ab = max(0.0, w["antibody_ug_ml"] - 2.5)
    tissue = 1.0 + 6.0 * blood + 0.2 * excess_ab
    light = 4.0 * d["exposure_ms"] * max(0.0, w["lamp_rel"]) * max(0.0, w["section_um"]) / 40.0
    dark = max(0.0, w["camera_dark_counts"])
    look("dark frame mean, camera counts", d["dark_counts"], 80.0, 130.0)
    look("tissue background mean, camera counts", min(4095.0, dark + light * tissue), 300.0, 1000.0)


def result(w, d, effect):
    blood = max(0.0, min(1.0, w["blood_left_frac"]))
    antibody = max(0.0, min(1000000.0, w["antibody_ug_ml"]))
    tissue = 1.0 + 6.0 * blood + 0.2 * max(0.0, antibody - 2.5)
    bound = antibody / (antibody + 0.3)
    reach = min(1.0, 60.0 / max(1.0, w["section_um"]))
    blur = max(-1000.0, min(1000.0, w["focus_off_um"])) / 5.0
    sharp = 1.0 / (1.0 + blur * blur)
    marker = 0.1 + 1.0 * effect
    kept = max(0.0, min(1.0, w["antigen_kept_frac"]))
    label = marker * kept * bound * reach * sharp
    light = 4.0 * d["exposure_ms"] * max(0.0, w["lamp_rel"]) * max(0.0, w["section_um"]) / 40.0
    dark = max(0.0, w["camera_dark_counts"])
    background = min(4095.0, dark + light * tissue)
    cells = min(4095.0, dark + light * (tissue + label))
    net = background - d["dark_counts"]
    if net <= 1.0:
        return 0.0
    return (cells - background) / net


FLAT = 0.5
