NAME = "Western blot transfer and imaging run"
SUMMARY = "Control and treated lysates are matched by BCA assay, separated by SDS-PAGE, wet-transferred to PVDF, probed for a target protein and a loading control, and imaged by chemiluminescence on a cooled CCD. The result is the fold change of the target band in the treated lane over the control lane, each normalised to its loading control band."

STEPS = [
    {"id": "s1", "does": "Measure both lysates by BCA on the plate reader, mix each to equal protein in sample buffer and heat at 95 C"},
    {"id": "s2", "does": "Load equal volumes of both samples on the gel and run at 120 V for 90 minutes"},
    {"id": "s3", "does": "Assemble the gel and PVDF sandwich and transfer in the cooled wet tank at 100 V for 60 minutes"},
    {"id": "s4", "does": "Stain with Ponceau S to see the lanes, destain, and block in 5 percent milk for an hour"},
    {"id": "s5", "does": "Cut the membrane into target and loading control strips and start the primary antibodies overnight on the cold room rocker"},
    {"id": "s6", "does": "Take the strips out of primary, wash, incubate with HRP secondary and wash again"},
    {"id": "s7", "does": "Mix the two ECL reagents, cover the strips and wait two minutes"},
    {"id": "s8", "does": "Expose the strips in the CCD imager for 60 seconds, box the bands and read the normalised fold change"},
]


def start():
    w = {
        "lysate_ctrl_mg_ml": 2.4,
        "lysate_treat_mg_ml": 2.1,
        "bca_std_ratio": 1.0,
        "bca_interf_treat_abs": 0.0,
        "heat_block_off_c": 0.0,
        "mix_ctrl_ug_ul": 0.0,
        "mix_treat_ug_ul": 0.0,
        "load_pipette_ratio": 1.0,
        "load_ctrl_ul": 0.0,
        "load_treat_ul": 0.0,
        "running_buffer_x": 1.0,
        "gel_volts_off": 0.0,
        "dye_front_mm": 0.0,
        "transfer_buffer_x": 1.0,
        "methanol_frac": 0.2,
        "transfer_volts_off": 0.0,
        "tank_c": 8.0,
        "bubble_target_ctrl_frac": 0.0,
        "bubble_target_treat_frac": 0.0,
        "pvdf_wetted_frac": 1.0,
        "memb_ctrl_ug": 0.0,
        "memb_treat_ug": 0.0,
        "ponceau_strength": 1.0,
        "milk_pct": 5.0,
        "block_time_off_min": 0.0,
        "membrane_moist_frac": 1.0,
        "target_ab_ug_ml": 0.0,
        "ref_ab_ug_ml": 0.0,
        "target_ab_activity": 1.0,
        "ref_ab_activity": 1.0,
        "cold_room_c": 4.0,
        "cold_room_sensor_off_c": 0.0,
        "tray_cover_frac": 1.0,
        "secondary_ug_ml": 0.1,
        "wash_tween_pct": 0.1,
        "wash_time_off_min": 0.0,
        "azide_mm": 0.0,
        "hrp_activity": 1.0,
        "peroxide_frac": 0.5,
        "ecl_activity": 1.0,
        "ecl_ml": 0.0,
        "ecl_wait_min": 0.0,
        "ecl_cover_target_treat_frac": 1.0,
        "ccd_c": -25.0,
        "ccd_sensor_off_c": 0.0,
        "focus_off_mm": 0.0,
        "flat_field_target_treat_ratio": 1.0,
        "stray_light_cps": 0.0,
        "roi_target_treat_shift_mm": 0.0,
        "shutter_time_ratio": 1.0,
    }
    d = {
        "protein_per_mix_ug": 133.3,
        "mix_total_ul": 100.0,
        "max_lysate_ul": 75.0,
        "curve_slope": 0.35,
        "bca_ctrl_mg_ml": 0.0,
        "bca_treat_mg_ml": 0.0,
        "block_set_c": 95.0,
        "denatured": 0.0,
        "load_set_ul": 15.0,
        "gel_set_v": 120.0,
        "gel_set_min": 90.0,
        "resolved": 0.0,
        "transfer_set_v": 100.0,
        "transfer_set_min": 60.0,
        "ladder_moved": 0.0,
        "target_area_ctrl": 0.0,
        "target_area_treat": 0.0,
        "block_set_min": 60.0,
        "blocked": 0.0,
        "milk_mask": 1.0,
        "target_ab_set_ug_ml": 1.0,
        "ref_ab_set_ug_ml": 0.2,
        "wash_set_min": 30.0,
        "hrp_target": 0.0,
        "hrp_ref": 0.0,
        "hrp_background": 0.0,
        "ecl_set_ml": 2.0,
        "ecl_set_wait_min": 2.0,
        "glow": 0.0,
        "exposure_s": 60.0,
        "bias_counts": 500.0,
        "full_scale": 65535.0,
    }
    return w, d


OWNS = {
    "s1": ["lysate_ctrl_mg_ml", "lysate_treat_mg_ml", "bca_std_ratio", "bca_interf_treat_abs", "heat_block_off_c", "mix_ctrl_ug_ul", "mix_treat_ug_ul"],
    "s2": ["load_pipette_ratio", "load_ctrl_ul", "load_treat_ul", "running_buffer_x", "gel_volts_off", "dye_front_mm"],
    "s3": ["transfer_buffer_x", "methanol_frac", "transfer_volts_off", "tank_c", "bubble_target_ctrl_frac", "bubble_target_treat_frac", "pvdf_wetted_frac", "memb_ctrl_ug", "memb_treat_ug"],
    "s4": ["ponceau_strength", "milk_pct", "block_time_off_min", "membrane_moist_frac"],
    "s5": ["target_ab_ug_ml", "ref_ab_ug_ml", "target_ab_activity", "ref_ab_activity", "cold_room_c", "cold_room_sensor_off_c", "tray_cover_frac"],
    "s6": ["secondary_ug_ml", "wash_tween_pct", "wash_time_off_min", "azide_mm", "hrp_activity"],
    "s7": ["peroxide_frac", "ecl_activity", "ecl_ml", "ecl_wait_min", "ecl_cover_target_treat_frac"],
    "s8": ["ccd_c", "ccd_sensor_off_c", "focus_off_mm", "flat_field_target_treat_ratio", "stray_light_cps", "roi_target_treat_shift_mm", "shutter_time_ratio"],
}

TYPICAL = {
    "lysate_ctrl_mg_ml": 0.1,
    "lysate_treat_mg_ml": 0.1,
    "bca_std_ratio": 0.03,
    "bca_interf_treat_abs": 0.02,
    "heat_block_off_c": 1.0,
    "mix_ctrl_ug_ul": 0.05,
    "mix_treat_ug_ul": 0.05,
    "load_pipette_ratio": 0.02,
    "load_ctrl_ul": 0.5,
    "load_treat_ul": 0.5,
    "running_buffer_x": 0.05,
    "gel_volts_off": 2.0,
    "dye_front_mm": 2.0,
    "transfer_buffer_x": 0.05,
    "methanol_frac": 0.01,
    "transfer_volts_off": 2.0,
    "tank_c": 3.0,
    "bubble_target_ctrl_frac": 0.03,
    "bubble_target_treat_frac": 0.03,
    "pvdf_wetted_frac": 0.02,
    "memb_ctrl_ug": 0.7,
    "memb_treat_ug": 0.7,
    "ponceau_strength": 0.1,
    "milk_pct": 0.2,
    "block_time_off_min": 5.0,
    "membrane_moist_frac": 0.02,
    "target_ab_ug_ml": 0.05,
    "ref_ab_ug_ml": 0.01,
    "target_ab_activity": 0.05,
    "ref_ab_activity": 0.05,
    "cold_room_c": 1.0,
    "cold_room_sensor_off_c": 0.5,
    "tray_cover_frac": 0.03,
    "secondary_ug_ml": 0.005,
    "wash_tween_pct": 0.01,
    "wash_time_off_min": 2.0,
    "azide_mm": 0.01,
    "hrp_activity": 0.05,
    "peroxide_frac": 0.02,
    "ecl_activity": 0.05,
    "ecl_ml": 0.1,
    "ecl_wait_min": 0.5,
    "ecl_cover_target_treat_frac": 0.03,
    "ccd_c": 0.5,
    "ccd_sensor_off_c": 0.5,
    "focus_off_mm": 0.3,
    "flat_field_target_treat_ratio": 0.03,
    "stray_light_cps": 1.0,
    "roi_target_treat_shift_mm": 0.3,
    "shutter_time_ratio": 0.01,
}

DRIFTS = [
    "tank_c",
    "membrane_moist_frac",
    "target_ab_activity",
    "ref_ab_activity",
    "cold_room_c",
    "cold_room_sensor_off_c",
    "tray_cover_frac",
    "hrp_activity",
    "ecl_activity",
    "ecl_wait_min",
    "ecl_cover_target_treat_frac",
    "ccd_c",
    "ccd_sensor_off_c",
    "stray_light_cps",
]

LIMITS = {
    "lysate_ctrl_mg_ml": [0.0, 20.0],
    "lysate_treat_mg_ml": [0.0, 20.0],
    "bca_std_ratio": [0.0, 3.0],
    "bca_interf_treat_abs": [0.0, 3.0],
    "heat_block_off_c": [-75.0, 15.0],
    "mix_ctrl_ug_ul": [0.0, 15.0],
    "mix_treat_ug_ul": [0.0, 15.0],
    "load_pipette_ratio": [0.0, 1.5],
    "load_ctrl_ul": [0.0, 40.0],
    "load_treat_ul": [0.0, 40.0],
    "running_buffer_x": [0.0, 10.0],
    "gel_volts_off": [-120.0, 180.0],
    "dye_front_mm": [0.0, 85.0],
    "transfer_buffer_x": [0.0, 10.0],
    "methanol_frac": [0.0, 1.0],
    "transfer_volts_off": [-100.0, 100.0],
    "tank_c": [0.0, 80.0],
    "bubble_target_ctrl_frac": [0.0, 1.0],
    "bubble_target_treat_frac": [0.0, 1.0],
    "pvdf_wetted_frac": [0.0, 1.0],
    "memb_ctrl_ug": [0.0, 600.0],
    "memb_treat_ug": [0.0, 600.0],
    "ponceau_strength": [0.0, 2.0],
    "milk_pct": [0.0, 20.0],
    "block_time_off_min": [-60.0, 600.0],
    "membrane_moist_frac": [0.0, 1.0],
    "target_ab_ug_ml": [0.0, 100.0],
    "ref_ab_ug_ml": [0.0, 100.0],
    "target_ab_activity": [0.0, 1.5],
    "ref_ab_activity": [0.0, 1.5],
    "cold_room_c": [-5.0, 30.0],
    "cold_room_sensor_off_c": [-10.0, 10.0],
    "tray_cover_frac": [0.0, 1.0],
    "secondary_ug_ml": [0.0, 50.0],
    "wash_tween_pct": [0.0, 5.0],
    "wash_time_off_min": [-30.0, 120.0],
    "azide_mm": [0.0, 20.0],
    "hrp_activity": [0.0, 1.5],
    "peroxide_frac": [0.0, 1.0],
    "ecl_activity": [0.0, 1.5],
    "ecl_ml": [0.0, 10.0],
    "ecl_wait_min": [0.0, 240.0],
    "ecl_cover_target_treat_frac": [0.0, 1.0],
    "ccd_c": [-40.0, 40.0],
    "ccd_sensor_off_c": [-20.0, 20.0],
    "focus_off_mm": [-30.0, 30.0],
    "flat_field_target_treat_ratio": [0.0, 2.0],
    "stray_light_cps": [0.0, 5000.0],
    "roi_target_treat_shift_mm": [-30.0, 30.0],
    "shutter_time_ratio": [0.0, 2.0],
}


def act_s1(w, d):
    d["curve_slope"] = max(0.01, 0.35 * w["bca_std_ratio"])
    abs_ctrl = min(3.5, max(0.0, 0.35 * w["lysate_ctrl_mg_ml"]))
    abs_treat = min(3.5, max(0.0, 0.35 * w["lysate_treat_mg_ml"] + w["bca_interf_treat_abs"]))
    d["bca_ctrl_mg_ml"] = abs_ctrl / d["curve_slope"]
    d["bca_treat_mg_ml"] = abs_treat / d["curve_slope"]
    vol_ctrl = min(d["max_lysate_ul"], d["protein_per_mix_ug"] / max(0.05, d["bca_ctrl_mg_ml"]))
    vol_treat = min(d["max_lysate_ul"], d["protein_per_mix_ug"] / max(0.05, d["bca_treat_mg_ml"]))
    w["mix_ctrl_ug_ul"] = min(15.0, max(0.0, w["lysate_ctrl_mg_ml"]) * vol_ctrl / d["mix_total_ul"])
    w["mix_treat_ug_ul"] = min(15.0, max(0.0, w["lysate_treat_mg_ml"]) * vol_treat / d["mix_total_ul"])
    true_c = d["block_set_c"] + w["heat_block_off_c"]
    cold_loss = max(0.0, 80.0 - true_c) / 50.0
    hot_loss = max(0.0, true_c - 102.0) / 40.0
    d["denatured"] = min(1.0, max(0.1, 1.0 - cold_loss - hot_loss))


def check_s1(w, d, look):
    look("BCA standard curve slope, A562 per mg/ml", d["curve_slope"], 0.28, 0.42)
    look("BCA control lysate, mg/ml", d["bca_ctrl_mg_ml"], 1.78, 8.0)
    look("BCA treated lysate, mg/ml", d["bca_treat_mg_ml"], 1.78, 8.0)
    true_c = d["block_set_c"] + w["heat_block_off_c"]
    look("heat block display, C", true_c - w["heat_block_off_c"], 93.0, 97.0)


def act_s2(w, d):
    drawn = min(40.0, max(0.0, d["load_set_ul"] * w["load_pipette_ratio"]))
    w["load_ctrl_ul"] = drawn
    w["load_treat_ul"] = drawn
    volts = max(0.0, d["gel_set_v"] + w["gel_volts_off"])
    buffer_factor = max(0.0, 1.0 - 0.6 * abs(w["running_buffer_x"] - 1.0))
    travel = 70.0 * (volts / 120.0) * (d["gel_set_min"] / 90.0) * buffer_factor
    w["dye_front_mm"] = min(85.0, max(0.0, travel))


def check_s2(w, d, look):
    volts = max(0.0, d["gel_set_v"] + w["gel_volts_off"])
    look("gel power supply display, V", volts - w["gel_volts_off"], 115.0, 125.0)
    look("gel power supply current, mA", 0.3 * volts * max(0.0, w["running_buffer_x"]), 20.0, 60.0)
    look("dye front by ruler, mm", w["dye_front_mm"], 58.0, 80.0)


def act_s3(w, d):
    front_error = max(0.0, abs(w["dye_front_mm"] - 70.0) - 10.0)
    d["resolved"] = min(1.0, max(0.0, 1.0 - front_error / 25.0))
    volts = max(0.0, d["transfer_set_v"] + w["transfer_volts_off"])
    buffer_factor = max(0.0, 1.0 - 0.6 * abs(w["transfer_buffer_x"] - 1.0))
    drive = min(5.0, (volts / 100.0) * (d["transfer_set_min"] / 60.0) * buffer_factor)
    left_gel = 1.0 - math.exp(-2.2 * drive)
    heat_factor = min(1.0, max(0.0, 1.0 - max(0.0, w["tank_c"] - 35.0) / 40.0))
    methanol_factor = min(1.0, max(0.0, 1.0 - 2.0 * abs(w["methanol_frac"] - 0.2)))
    blow_through = min(0.8, max(0.0, drive - 1.5) * 0.5)
    wetted = min(1.0, max(0.0, w["pvdf_wetted_frac"]))
    moved = left_gel * heat_factor * methanol_factor * (1.0 - blow_through) * wetted
    d["ladder_moved"] = moved
    ctrl = max(0.0, w["mix_ctrl_ug_ul"]) * max(0.0, w["load_ctrl_ul"])
    treat = max(0.0, w["mix_treat_ug_ul"]) * max(0.0, w["load_treat_ul"])
    w["memb_ctrl_ug"] = min(600.0, ctrl * d["denatured"] * moved)
    w["memb_treat_ug"] = min(600.0, treat * d["denatured"] * moved)
    d["target_area_ctrl"] = 1.0 - min(1.0, max(0.0, w["bubble_target_ctrl_frac"]))
    d["target_area_treat"] = 1.0 - min(1.0, max(0.0, w["bubble_target_treat_frac"]))


def check_s3(w, d, look):
    volts = max(0.0, d["transfer_set_v"] + w["transfer_volts_off"])
    look("transfer power supply display, V", volts - w["transfer_volts_off"], 95.0, 105.0)
    look("transfer power supply current, mA", 3.0 * volts * max(0.0, w["transfer_buffer_x"]), 200.0, 400.0)
    look("prestained ladder on membrane by eye, fraction", d["ladder_moved"], 0.5, 1.0)


def act_s4(w, d):
    minutes = max(0.0, d["block_set_min"] + w["block_time_off_min"])
    milk = max(0.0, w["milk_pct"])
    d["blocked"] = min(1.0, milk / 3.0) * min(1.0, minutes / 30.0)
    d["milk_mask"] = max(0.5, 1.0 - 0.03 * max(0.0, milk - 5.0))


def check_s4(w, d, look):
    stain = max(0.0, w["ponceau_strength"])
    ctrl_mass = max(0.0, w["memb_ctrl_ug"])
    treat_mass = max(0.0, w["memb_treat_ug"])
    ctrl = stain * ctrl_mass / (ctrl_mass + 20.0)
    treat = stain * treat_mass / (treat_mass + 20.0)
    look("Ponceau control lane by eye, relative density", ctrl, 0.15, 1.2)
    look("Ponceau treated over control lane by eye", treat / max(0.001, ctrl), 0.6, 1.6)


def act_s5(w, d):
    w["target_ab_ug_ml"] = d["target_ab_set_ug_ml"]
    w["ref_ab_ug_ml"] = d["ref_ab_set_ug_ml"]


def check_s5(w, d, look):
    look("cold room door display, C", w["cold_room_c"] + w["cold_room_sensor_off_c"], 2.0, 8.0)
    look("strip area under liquid on rocker by eye, fraction", w["tray_cover_frac"], 0.8, 1.0)


def act_s6(w, d):
    target_free = min(1000.0, max(0.0, w["target_ab_ug_ml"]) * max(0.0, w["target_ab_activity"]))
    ref_free = min(1000.0, max(0.0, w["ref_ab_ug_ml"]) * max(0.0, w["ref_ab_activity"]))
    target_bound = 2.0 * target_free / (target_free + 1.0)
    ref_bound = 1.5 * ref_free / (ref_free + 0.1)
    warm_factor = min(1.0, max(0.2, 1.0 - max(0.0, w["cold_room_c"] - 12.0) / 25.0))
    if w["cold_room_c"] < -1.0:
        warm_factor = 0.3
    covered = min(1.0, max(0.0, w["tray_cover_frac"]))
    moist = min(1.0, max(0.0, w["membrane_moist_frac"]))
    secondary = min(1000.0, max(0.0, w["secondary_ug_ml"]))
    sec_factor = 1.5 * secondary / (secondary + 0.05)
    tween = max(0.0, w["wash_tween_pct"])
    wash_min = max(0.0, d["wash_set_min"] + w["wash_time_off_min"])
    wash_effective = min(300.0, wash_min * min(1.0, tween / 0.05))
    residual = math.exp(-wash_effective / 6.0)
    stripped = min(1.0, max(0.1, 1.0 - 0.5 * max(0.0, tween - 0.3)))
    hrp_alive = 1.0 / (1.0 + max(0.0, w["azide_mm"]) / 0.5)
    common = warm_factor * covered * moist * d["milk_mask"] * sec_factor * stripped * hrp_alive
    d["hrp_target"] = target_bound * common
    d["hrp_ref"] = ref_bound * common
    sticky = 0.02 + 0.6 * (1.0 - d["blocked"]) + 0.5 * (1.0 - moist)
    d["hrp_background"] = sticky * sec_factor * hrp_alive * (1.0 + 20.0 * residual)


def check_s6(w, d, look):
    look("cold room overnight logger, furthest temperature, C", w["cold_room_c"] + w["cold_room_sensor_off_c"], 1.0, 9.0)
    look("total wash time on bench timer, min", max(0.0, d["wash_set_min"] + w["wash_time_off_min"]), 20.0, 60.0, stops=False)


def act_s7(w, d):
    w["ecl_ml"] = d["ecl_set_ml"]
    w["ecl_wait_min"] = d["ecl_set_wait_min"]


def check_s7(w, d, look):
    look("ECL volume against tube graduations, ml", w["ecl_ml"], 1.5, 3.0)
    look("time since ECL added on bench timer, min", w["ecl_wait_min"], 0.5, 6.0, stops=False)


def act_s8(w, d):
    peroxide = min(1.0, max(0.0, w["peroxide_frac"]))
    mix_factor = 4.0 * peroxide * (1.0 - peroxide)
    volume_factor = min(1.0, max(0.0, w["ecl_ml"]) / 1.5)
    wait = min(240.0, max(0.0, w["ecl_wait_min"]))
    decay = math.exp(-(wait - 2.0) / 15.0)
    d["glow"] = max(0.0, w["hrp_activity"]) * max(0.0, w["ecl_activity"]) * mix_factor * volume_factor * decay


def check_s8(w, d, look):
    look("imager CCD temperature display, C", w["ccd_c"] + w["ccd_sensor_off_c"], -28.0, -22.0)
    seconds = d["exposure_s"] * max(0.0, w["shutter_time_ratio"])
    ccd = min(60.0, max(-60.0, w["ccd_c"]))
    dark = 2.0 * math.exp(math.log(2.0) * (ccd + 25.0) / 7.0) * seconds
    haze = 8000.0 * d["hrp_background"] * d["glow"] * seconds / 60.0
    field = haze + dark + max(0.0, w["stray_light_cps"]) * seconds
    blank = min(d["full_scale"], field + d["bias_counts"])
    blur = min(100.0, abs(w["focus_off_mm"])) / 3.0
    sharp = 1.0 / (1.0 + blur * blur)
    scale = 20000.0 * d["hrp_ref"] * d["glow"] * sharp * seconds / 60.0
    ref_ctrl = min(d["full_scale"], scale * max(0.0, w["memb_ctrl_ug"]) / 17.78 + field + d["bias_counts"])
    ref_treat = min(d["full_scale"], scale * max(0.0, w["memb_treat_ug"]) / 17.78 + field + d["bias_counts"])
    look("empty membrane background, counts", blank, 0.0, 6000.0)
    look("loading control band in control lane, peak counts", ref_ctrl, 5000.0, 60000.0)
    look("loading control band in treated lane, peak counts", ref_treat, 5000.0, 60000.0)
    look("loading control treated over control", (ref_treat - blank + 100.0) / max(1.0, ref_ctrl - blank + 100.0), 0.5, 2.0, stops=False)


def result(w, d, effect):
    seconds = d["exposure_s"] * max(0.0, w["shutter_time_ratio"])
    ccd = min(60.0, max(-60.0, w["ccd_c"]))
    dark = 2.0 * math.exp(math.log(2.0) * (ccd + 25.0) / 7.0) * seconds
    haze = 8000.0 * d["hrp_background"] * d["glow"] * seconds / 60.0
    field = haze + dark + max(0.0, w["stray_light_cps"]) * seconds
    pedestal = field + d["bias_counts"]
    blank = min(d["full_scale"], pedestal)
    residue = 100.0 + 0.03 * min(d["full_scale"], field)
    blur = min(100.0, abs(w["focus_off_mm"])) / 3.0
    sharp = 1.0 / (1.0 + blur * blur)
    light = d["glow"] * sharp * seconds / 60.0
    ctrl_mass = max(0.0, w["memb_ctrl_ug"]) / 17.78
    treat_mass = max(0.0, w["memb_treat_ug"]) / 17.78
    abundance_treat = (1.0 + 1.5 * effect) * d["resolved"] + (1.0 - d["resolved"])
    covered = min(1.0, max(0.0, w["ecl_cover_target_treat_frac"]))
    flat_field = max(0.0, w["flat_field_target_treat_ratio"])
    shift = max(0.0, abs(w["roi_target_treat_shift_mm"]) - 1.0)
    boxed = min(1.0, max(0.0, 1.0 - shift / 5.0))
    target_ctrl = 8000.0 * ctrl_mass * d["target_area_ctrl"] * d["hrp_target"] * light
    target_treat = 8000.0 * treat_mass * abundance_treat * d["target_area_treat"] * d["hrp_target"] * light * covered * flat_field
    ref_ctrl = 20000.0 * ctrl_mass * d["hrp_ref"] * light
    ref_treat = 20000.0 * treat_mass * d["hrp_ref"] * light
    net_target_ctrl = max(0.0, min(d["full_scale"], target_ctrl + pedestal) - blank) + residue
    net_target_treat = max(0.0, min(d["full_scale"], target_treat + pedestal) - blank) * boxed + residue
    net_ref_ctrl = max(0.0, min(d["full_scale"], ref_ctrl + pedestal) - blank) + residue
    net_ref_treat = max(0.0, min(d["full_scale"], ref_treat + pedestal) - blank) + residue
    normal_ctrl = net_target_ctrl / max(1.0, net_ref_ctrl)
    normal_treat = net_target_treat / max(1.0, net_ref_treat)
    return normal_treat / max(0.000001, normal_ctrl)


FLAT = 1.5
