NAME = "Centrifugal filter concentration run"
SUMMARY = "A dilute protein sample is spun through a 30 kDa centrifugal filter in a refrigerated swing-bucket centrifuge, so that buffer passes and retained protein is left in a small volume. Protein is read by A280 on a microvolume spectrophotometer before and after the spin. The result is the fold concentration, which stays near 1 if the membrane does not hold the protein back."
STEPS = [
    {"id": "s1", "does": "Blank the microvolume spectrophotometer with buffer and read the A280 of the starting sample"},
    {"id": "s2", "does": "Rinse the filter device with 2 ml buffer in a 5 minute spin and empty it"},
    {"id": "s3", "does": "Pipette 3.8 ml of sample into the filter device"},
    {"id": "s4", "does": "Weigh the loaded device and make up a counterbalance to match"},
    {"id": "s5", "does": "Load the rotor and start the spin at 4000 g, 4 C, for 20 minutes"},
    {"id": "s6", "does": "Let the rotor stop, take the device out and read the retentate level"},
    {"id": "s7", "does": "Wash down the membrane with the retentate by pipetting and recover it to a clean tube"},
    {"id": "s8", "does": "Blank the spectrophotometer again, read the A280 of the retentate and calculate the fold concentration"}
]


def start():
    w = {
        "stock_mg_ml": 1.0,
        "stock_haze_a": 0.01,
        "spectro_path_cm": 0.1,
        "stray_light_frac": 0.0005,
        "first_blank_residue_a": 0.0,
        "membrane_perm_rel": 1.0,
        "membrane_leak_frac": 0.0,
        "rinse_left_ml": 0.05,
        "rotor_radius_cm": 17.0,
        "tach_err_rel": 0.0,
        "load_pipette_rel": 0.0,
        "load_air_ml": 0.0,
        "loaded_ml": 0.0,
        "load_read_off_ml": 0.0,
        "device_dry_g": 11.0,
        "balance_gain_rel": 0.0,
        "balance_drift_g": 0.0,
        "counter_mass_g": 0.0,
        "spin_rpm": 0.0,
        "spin_min": 0.0,
        "chamber_c": 20.0,
        "chamber_sensor_off_c": 0.0,
        "retentate_ml": 0.0,
        "sit_min": 0.0,
        "end_read_off_ml": 0.0,
        "resuspended_frac": 0.95,
        "left_behind_ml": 0.02,
        "recovered_ml": 0.0,
        "filtrate_carry_ml": 0.0,
        "second_blank_residue_a": 0.0,
        "retentate_haze_a": 0.0,
        "drop_ul": 0.0
    }
    d = {
        "path_cm": 0.1,
        "ext_ml_mg_cm": 1.0,
        "start_mg_ml": 0.0,
        "start_a340": 0.0,
        "set_rcf": 4000.0,
        "rotor_radius_cm": 17.0,
        "rinse_ml": 2.0,
        "rinse_min": 5.0,
        "rinse_through_ml": 0.0,
        "set_load_ml": 3.8,
        "set_min": 20.0,
        "set_c": 4.0,
        "trip_g": 5.0,
        "tripped": 0.0,
        "unload_min": 3.0,
        "leaked_frac": 0.0,
        "heat_loss_frac": 0.0,
        "sit_loss_frac": 0.0,
        "set_drop_ul": 2.0
    }
    return w, d


OWNS = {
    "s1": ["stock_mg_ml", "stock_haze_a", "spectro_path_cm", "stray_light_frac", "first_blank_residue_a"],
    "s2": ["membrane_perm_rel", "membrane_leak_frac", "rinse_left_ml", "rotor_radius_cm", "tach_err_rel"],
    "s3": ["load_pipette_rel", "load_air_ml", "loaded_ml", "load_read_off_ml"],
    "s4": ["device_dry_g", "balance_gain_rel", "balance_drift_g", "counter_mass_g"],
    "s5": ["spin_rpm", "spin_min", "chamber_c", "chamber_sensor_off_c"],
    "s6": ["retentate_ml", "sit_min", "end_read_off_ml"],
    "s7": ["resuspended_frac", "left_behind_ml", "recovered_ml", "filtrate_carry_ml"],
    "s8": ["second_blank_residue_a", "retentate_haze_a", "drop_ul"]
}

TYPICAL = {
    "stock_mg_ml": 0.05,
    "stock_haze_a": 0.01,
    "spectro_path_cm": 0.002,
    "stray_light_frac": 0.0005,
    "first_blank_residue_a": 0.01,
    "membrane_perm_rel": 0.08,
    "membrane_leak_frac": 0.01,
    "rinse_left_ml": 0.03,
    "rotor_radius_cm": 0.2,
    "tach_err_rel": 0.005,
    "load_pipette_rel": 0.01,
    "load_air_ml": 0.03,
    "loaded_ml": 0.04,
    "load_read_off_ml": 0.05,
    "device_dry_g": 0.05,
    "balance_gain_rel": 0.001,
    "balance_drift_g": 0.01,
    "counter_mass_g": 0.03,
    "spin_rpm": 20.0,
    "spin_min": 0.1,
    "chamber_c": 1.0,
    "chamber_sensor_off_c": 1.0,
    "retentate_ml": 0.03,
    "sit_min": 2.0,
    "end_read_off_ml": 0.03,
    "resuspended_frac": 0.03,
    "left_behind_ml": 0.01,
    "recovered_ml": 0.02,
    "filtrate_carry_ml": 0.005,
    "second_blank_residue_a": 0.01,
    "retentate_haze_a": 0.05,
    "drop_ul": 0.1
}

DRIFTS = ["spectro_path_cm", "stray_light_frac", "membrane_leak_frac", "balance_drift_g", "spin_rpm", "spin_min", "chamber_c"]


def act_s1(w, d):
    path = max(0.0, w["spectro_path_cm"])
    stray = min(1.0, max(0.0, w["stray_light_frac"]))
    haze = max(0.0, w["stock_haze_a"])
    absorb = (max(0.0, w["stock_mg_ml"]) + haze) * path
    absorb = min(50.0, max(0.0, absorb))
    light = (math.pow(10.0, -absorb) + stray) / (1.0 + stray)
    seen_280 = -math.log10(max(1e-12, light))
    seen_340 = min(5.0, 0.46 * haze * path)
    d["start_a340"] = seen_340 / d["path_cm"]
    net = (seen_280 - seen_340 - w["first_blank_residue_a"] * path) / d["path_cm"]
    d["start_mg_ml"] = net / d["ext_ml_mg_cm"]


def check_s1(w, d, look):
    look("buffer re-read against the stored blank, A280 per cm", -w["first_blank_residue_a"] * max(0.0, w["spectro_path_cm"]) / d["path_cm"], -0.05, 0.05)
    look("starting sample by A280, mg/ml", d["start_mg_ml"], 0.8, 1.2)
    look("starting sample A340 baseline, per cm", d["start_a340"], -0.02, 0.1, stops=False)


def act_s2(w, d):
    rpm_set = math.sqrt(d["set_rcf"] / (1.118e-5 * d["rotor_radius_cm"]))
    rpm = rpm_set / max(0.05, 1.0 + w["tach_err_rel"])
    rcf = 1.118e-5 * max(0.0, w["rotor_radius_cm"]) * rpm * rpm
    leak = min(1.0, max(0.0, w["membrane_leak_frac"]))
    rate = 0.121 * rcf / 4000.0 * max(0.0, w["membrane_perm_rel"]) + 0.5 * leak
    passed = min(50.0, max(0.0, rate * d["rinse_min"]))
    d["rinse_through_ml"] = d["rinse_ml"] * (1.0 - math.exp(-passed))


def check_s2(w, d, look):
    look("rinse collected, by eye on the tube marks, ml", d["rinse_through_ml"], 0.5, 1.5)


def act_s3(w, d):
    w["loaded_ml"] = max(0.0, d["set_load_ml"] * (1.0 + w["load_pipette_rel"]) - w["load_air_ml"])


def check_s3(w, d, look):
    look("sample level against the device marks, ml", w["loaded_ml"] + w["rinse_left_ml"] + w["load_read_off_ml"], 3.5, 4.1)


def act_s4(w, d):
    tube = w["device_dry_g"] + w["loaded_ml"] + w["rinse_left_ml"]
    w["counter_mass_g"] = tube - w["balance_drift_g"] / max(0.05, 1.0 + w["balance_gain_rel"])


def check_s4(w, d, look):
    tube = w["device_dry_g"] + w["loaded_ml"] + w["rinse_left_ml"]
    shown = (w["counter_mass_g"] - tube) * (1.0 + w["balance_gain_rel"]) + w["balance_drift_g"]
    look("counterbalance minus device on the balance, g", shown, -0.1, 0.1)


def act_s5(w, d):
    tube = w["device_dry_g"] + w["loaded_ml"] + w["rinse_left_ml"]
    rpm_set = math.sqrt(d["set_rcf"] / (1.118e-5 * d["rotor_radius_cm"]))
    w["spin_rpm"] = rpm_set / max(0.05, 1.0 + w["tach_err_rel"])
    w["chamber_c"] = d["set_c"] - w["chamber_sensor_off_c"]
    if abs(w["counter_mass_g"] - tube) > d["trip_g"]:
        d["tripped"] = 1.0
        w["spin_min"] = 0.5
    else:
        d["tripped"] = 0.0
        w["spin_min"] = d["set_min"]


def check_s5(w, d, look):
    rpm_set = math.sqrt(d["set_rcf"] / (1.118e-5 * d["rotor_radius_cm"]))
    look("imbalance alarm, 0 clear or 1 tripped", d["tripped"], 0.0, 0.5)
    look("centrifuge speed display, rpm", w["spin_rpm"] * (1.0 + w["tach_err_rel"]), rpm_set - 100.0, rpm_set + 100.0)
    look("centrifuge chamber temperature display, C", w["chamber_c"] + w["chamber_sensor_off_c"], 1.0, 8.0)


def act_s6(w, d):
    rpm = min(1e6, max(0.0, w["spin_rpm"]))
    minutes = max(0.0, w["spin_min"])
    temp = w["chamber_c"]
    rcf = 1.118e-5 * max(0.0, w["rotor_radius_cm"]) * rpm * rpm
    thin = 0.0 if temp < -1.0 else 1.0 + 0.025 * (temp - 4.0)
    leak = min(1.0, max(0.0, w["membrane_leak_frac"]))
    spinning = min(1.0, rcf / 4000.0)
    rate = 0.121 * rcf / 4000.0 * max(0.0, w["membrane_perm_rel"]) * max(0.0, thin) + 0.5 * leak * spinning
    passed = min(50.0, max(0.0, rate * minutes))
    begun = max(0.0, w["loaded_ml"] + w["rinse_left_ml"])
    dead = min(0.05, begun)
    w["retentate_ml"] = dead + (begun - dead) * math.exp(-passed)
    w["sit_min"] = d["unload_min"]
    d["leaked_frac"] = leak
    hot = min(1.0, max(0.0, (temp - 25.0) / 25.0))
    d["heat_loss_frac"] = min(1.0, max(0.0, hot * minutes / 20.0))


def check_s6(w, d, look):
    look("run time on the centrifuge display, min", w["spin_min"], 19.0, 21.0)
    look("retentate level against the device marks, ml", w["retentate_ml"] + w["end_read_off_ml"], 0.25, 0.6)
    look("filtrate level against the tube marks, ml", w["loaded_ml"] + w["rinse_left_ml"] - w["retentate_ml"], 3.0, 3.9, stops=False)


def act_s7(w, d):
    d["sit_loss_frac"] = min(0.5, max(0.0, 0.001 * w["sit_min"]))
    w["recovered_ml"] = max(0.0, w["retentate_ml"] - max(0.0, w["left_behind_ml"]))


def check_s7(w, d, look):
    look("recovered volume from the pipette dial, ml", w["recovered_ml"] + w["filtrate_carry_ml"], 0.2, 0.6)


def act_s8(w, d):
    w["drop_ul"] = d["set_drop_ul"]


def check_s8(w, d, look):
    look("buffer re-read against the second blank, A280 per cm", -w["second_blank_residue_a"] * max(0.0, w["spectro_path_cm"]) / d["path_cm"], -0.05, 0.05)


def result(w, d, effect):
    loaded = max(0.0, w["loaded_ml"])
    begun = max(1e-6, loaded + max(0.0, w["rinse_left_ml"]))
    ended = max(1e-6, w["retentate_ml"])
    log_fold = min(8.0, max(-8.0, math.log(begun / ended)))
    held = effect * (1.0 - d["leaked_frac"])
    first = max(0.0, w["stock_mg_ml"]) * min(1.0, loaded / begun)
    kept = min(1.0, max(0.0, w["resuspended_frac"]))
    kept = kept * (1.0 - d["heat_loss_frac"]) * (1.0 - d["sit_loss_frac"])
    recovered = max(0.0, w["recovered_ml"])
    carry = max(0.0, w["filtrate_carry_ml"])
    share = recovered / max(1e-6, recovered + carry)
    protein = first * math.exp(held * log_fold) * kept * share
    haze = max(0.0, w["stock_haze_a"]) * math.exp(log_fold) * (1.0 - d["leaked_frac"]) * share
    haze = haze + max(0.0, w["retentate_haze_a"])
    available_ul = 1000.0 * (recovered + carry)
    column = min(1.0, max(0.0, min(w["drop_ul"], available_ul)))
    path = max(0.0, w["spectro_path_cm"])
    stray = min(1.0, max(0.0, w["stray_light_frac"]))
    absorb = min(50.0, max(0.0, (protein + haze) * path * column))
    light = (math.pow(10.0, -absorb) + stray) / (1.0 + stray)
    seen_280 = -math.log10(max(1e-12, light))
    seen_340 = min(5.0, 0.46 * haze * path * column)
    net = (seen_280 - seen_340 - w["second_blank_residue_a"] * path) / d["path_cm"]
    final_mg_ml = net / d["ext_ml_mg_cm"]
    return final_mg_ml / max(0.05, d["start_mg_ml"])


FLAT = 4.0
