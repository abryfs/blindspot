NAME = "Real-time cell impedance cytotoxicity assay"
SUMMARY = "Adherent cells are grown on gold microelectrodes in a plate that sits in a reader station inside a CO2 incubator, and the impedance of each well is swept every 15 minutes. A compound is added after a day of growth and the cell index, normalised to the last sweep before addition, is followed for 48 hours. The result is the percent loss of normalised cell index in treated wells compared with vehicle wells."
STEPS = [
    {"id": "s1", "does": "Bring the incubator to 37 C and 5 percent CO2 and test the reader station with the resistor plate"},
    {"id": "s2", "does": "Add 50 ul of medium to each well, seat the electrode plate in the station and take the background sweep"},
    {"id": "s3", "does": "Count the cell suspension with trypan blue, dilute it and seed 100 ul per well"},
    {"id": "s4", "does": "Return the plate to the station and grow for 24 hours, ending with the normalisation sweep"},
    {"id": "s5", "does": "Dilute the compound stock and the DMSO vehicle in medium to four times final strength"},
    {"id": "s6", "does": "Pause the sweeps, add 50 ul of compound or vehicle to the wells and resume"},
    {"id": "s7", "does": "Incubate for 48 hours with a sweep every 15 minutes"},
    {"id": "s8", "does": "Take the final sweep and calculate percent inhibition from the normalised cell index"},
]


def start():
    w = {
        "incubator_c": 22.0,
        "temp_sensor_off_c": 0.0,
        "co2_pct": 0.04,
        "co2_sensor_off_pct": 0.0,
        "analyzer_gain": 1.0,
        "analyzer_offset_ohm": 0.0,
        "medium_ul": 0.0,
        "medium_cond_rel": 1.0,
        "electrode_area_rel": 1.0,
        "contact_treated_ohm": 0.0,
        "contact_control_ohm": 0.0,
        "plate_lag_c": 0.0,
        "culture_per_ml": 1000000.0,
        "viability": 0.95,
        "counter_gain": 1.0,
        "resistant_frac": 0.0,
        "seeded_treated": 0.0,
        "seeded_control": 0.0,
        "attach_frac": 0.9,
        "doubling_h": 24.0,
        "cells_treated": 0.0,
        "cells_control": 0.0,
        "stock_active_mM": 10.0,
        "stock_taken_ul": 0.0,
        "vehicle_taken_ul": 0.0,
        "working_uM": 0.0,
        "added_treated_ul": 0.0,
        "added_control_ul": 0.0,
        "detached_treated_frac": 0.0,
        "detached_control_frac": 0.0,
        "misplaced_frac": 0.0,
        "dose_uM": 0.0,
        "humidity_pct": 95.0,
        "evaporated_ul": 0.0,
        "kill_frac": 0.0,
        "dead_left_on_frac": 0.0,
    }
    d = {
        "set_c": 37.0,
        "set_co2_pct": 5.0,
        "resistor_nominal_ohm": 100.0,
        "medium_set_ul": 50.0,
        "z0_treated": 0.0,
        "z0_control": 0.0,
        "counted_live_per_ml": 0.0,
        "viability_read_pct": 0.0,
        "target_per_ml": 50000.0,
        "suspension_total_ml": 10.0,
        "culture_used_ml": 0.0,
        "seed_ul": 100.0,
        "grow_h": 24.0,
        "ci_norm_treated": 0.0,
        "ci_norm_control": 0.0,
        "stock_label_mM": 10.0,
        "working_target_uM": 40.0,
        "working_total_ul": 1000.0,
        "stock_set_ul": 0.0,
        "add_set_ul": 50.0,
        "ci_resume_treated": 0.0,
        "ci_resume_control": 0.0,
        "treat_h": 48.0,
        "ohm_per_ci": 15.0,
    }
    return w, d


OWNS = {
    "s1": ["incubator_c", "temp_sensor_off_c", "co2_pct", "co2_sensor_off_pct", "analyzer_gain", "analyzer_offset_ohm"],
    "s2": ["medium_ul", "medium_cond_rel", "electrode_area_rel", "contact_treated_ohm", "contact_control_ohm", "plate_lag_c"],
    "s3": ["culture_per_ml", "viability", "counter_gain", "resistant_frac", "seeded_treated", "seeded_control"],
    "s4": ["attach_frac", "doubling_h", "cells_treated", "cells_control"],
    "s5": ["stock_active_mM", "stock_taken_ul", "vehicle_taken_ul", "working_uM"],
    "s6": ["added_treated_ul", "added_control_ul", "detached_treated_frac", "detached_control_frac", "misplaced_frac", "dose_uM"],
    "s7": ["humidity_pct", "evaporated_ul", "kill_frac"],
    "s8": ["dead_left_on_frac"],
}

TYPICAL = {
    "incubator_c": 0.3,
    "temp_sensor_off_c": 0.3,
    "co2_pct": 0.2,
    "co2_sensor_off_pct": 0.3,
    "analyzer_gain": 0.01,
    "analyzer_offset_ohm": 0.5,
    "medium_ul": 1.5,
    "medium_cond_rel": 0.02,
    "electrode_area_rel": 0.03,
    "contact_treated_ohm": 1.0,
    "contact_control_ohm": 1.0,
    "plate_lag_c": 1.5,
    "culture_per_ml": 100000.0,
    "viability": 0.02,
    "counter_gain": 0.1,
    "resistant_frac": 0.02,
    "seeded_treated": 300.0,
    "seeded_control": 300.0,
    "attach_frac": 0.05,
    "doubling_h": 2.0,
    "cells_treated": 400.0,
    "cells_control": 400.0,
    "stock_active_mM": 0.5,
    "stock_taken_ul": 0.15,
    "vehicle_taken_ul": 0.15,
    "working_uM": 2.0,
    "added_treated_ul": 1.5,
    "added_control_ul": 1.5,
    "detached_treated_frac": 0.03,
    "detached_control_frac": 0.03,
    "misplaced_frac": 0.02,
    "dose_uM": 0.5,
    "humidity_pct": 3.0,
    "evaporated_ul": 3.0,
    "kill_frac": 0.03,
    "dead_left_on_frac": 0.03,
}

DRIFTS = [
    "incubator_c",
    "temp_sensor_off_c",
    "co2_pct",
    "co2_sensor_off_pct",
    "analyzer_gain",
    "analyzer_offset_ohm",
    "contact_treated_ohm",
    "contact_control_ohm",
    "cells_treated",
    "cells_control",
    "stock_active_mM",
    "working_uM",
    "dose_uM",
    "humidity_pct",
    "evaporated_ul",
]


def act_s1(w, d):
    w["incubator_c"] = d["set_c"] - w["temp_sensor_off_c"]
    w["co2_pct"] = max(0.0, d["set_co2_pct"] - w["co2_sensor_off_pct"])


def check_s1(w, d, look):
    look("incubator temperature display, C", w["incubator_c"] + w["temp_sensor_off_c"], 36.5, 37.5)
    look("thermometer on the incubator shelf, C", w["incubator_c"], 36.0, 38.0)
    look("incubator CO2 display, percent", w["co2_pct"] + w["co2_sensor_off_pct"], 4.5, 5.5)
    look("resistor plate reading, ohm", w["analyzer_offset_ohm"] + w["analyzer_gain"] * d["resistor_nominal_ohm"], 95.0, 105.0)


def act_s2(w, d):
    w["medium_ul"] = d["medium_set_ul"]
    plate_c = w["incubator_c"] - w["plate_lag_c"]
    warm = max(0.2, min(3.0, 1.0 - 0.02 * (plate_c - 37.0)))
    covered = max(0.001, min(1.0, w["medium_ul"] / 20.0))
    area = max(0.001, w["electrode_area_rel"])
    cond = max(0.001, w["medium_cond_rel"])
    base = 20.0 * warm / (cond * area * covered)
    for k in ("treated", "control"):
        d["z0_" + k] = w["analyzer_offset_ohm"] + w["analyzer_gain"] * (base + w["contact_" + k + "_ohm"])


def check_s2(w, d, look):
    look("background impedance, wells to be treated, ohm", d["z0_treated"], 10.0, 35.0)
    look("background impedance, vehicle wells, ohm", d["z0_control"], 10.0, 35.0)


def act_s3(w, d):
    live = max(0.0, w["culture_per_ml"]) * max(0.0, min(1.0, w["viability"]))
    d["counted_live_per_ml"] = live * w["counter_gain"]
    d["viability_read_pct"] = 100.0 * max(0.0, min(1.0, w["viability"]))
    wanted_ml = d["target_per_ml"] * d["suspension_total_ml"] / max(1.0, d["counted_live_per_ml"])
    d["culture_used_ml"] = min(d["suspension_total_ml"], wanted_ml)
    true_per_ml = live * d["culture_used_ml"] / d["suspension_total_ml"]
    w["seeded_treated"] = true_per_ml * d["seed_ul"] / 1000.0
    w["seeded_control"] = true_per_ml * d["seed_ul"] / 1000.0


def check_s3(w, d, look):
    look("live cell count on the counter, cells per ml", d["counted_live_per_ml"], 300000.0, 3000000.0)
    look("trypan blue viability, percent", d["viability_read_pct"], 85.0, 100.0)


def act_s4(w, d):
    full = 30000.0
    dt = max(-50.0, min(50.0, w["incubator_c"] - 37.0))
    dph = math.log10(max(0.01, min(100.0, w["co2_pct"])) / 5.0)
    fit = math.exp(-dt * dt / 12.5) * math.exp(-dph * dph / 0.12)
    rate = math.log(2.0) / max(5.0, w["doubling_h"]) * fit - 0.05 * (1.0 - fit)
    decay = math.exp(max(-50.0, min(50.0, -rate * d["grow_h"])))
    attach = max(0.0, min(1.0, w["attach_frac"]))
    area = max(0.001, w["electrode_area_rel"])
    cond = max(0.001, w["medium_cond_rel"])
    warm = max(0.2, min(3.0, 1.0 - 0.02 * dt))
    base = 20.0 * warm / (cond * area)
    for k in ("treated", "control"):
        n0 = max(0.001, min(full, w["seeded_" + k] * attach))
        w["cells_" + k] = full / (1.0 + (full / n0 - 1.0) * decay)
        z = base + w["contact_" + k + "_ohm"] + 120.0 * area * w["cells_" + k] / full
        reading = w["analyzer_offset_ohm"] + w["analyzer_gain"] * z
        d["ci_norm_" + k] = (reading - d["z0_" + k]) / d["ohm_per_ci"]


def check_s4(w, d, look):
    look("cell index before addition, wells to be treated", d["ci_norm_treated"], 0.8, 4.0)
    look("cell index before addition, vehicle wells", d["ci_norm_control"], 0.8, 4.0)


def act_s5(w, d):
    d["stock_set_ul"] = d["working_target_uM"] * d["working_total_ul"] / (d["stock_label_mM"] * 1000.0)
    w["stock_taken_ul"] = d["stock_set_ul"]
    w["vehicle_taken_ul"] = d["stock_set_ul"]
    w["working_uM"] = max(0.0, w["stock_active_mM"]) * 1000.0 * w["stock_taken_ul"] / d["working_total_ul"]


def check_s5(w, d, look):
    look("stock volume dialled on the pipette, ul", d["stock_set_ul"], 3.9, 4.1)


def act_s6(w, d):
    full = 30000.0
    w["added_treated_ul"] = d["add_set_ul"]
    w["added_control_ul"] = d["add_set_ul"]
    volume = max(1.0, w["medium_ul"] + d["seed_ul"] + w["added_treated_ul"])
    w["dose_uM"] = max(0.0, w["working_uM"]) * w["added_treated_ul"] / volume
    area = max(0.001, w["electrode_area_rel"])
    cond = max(0.001, w["medium_cond_rel"])
    warm = max(0.2, min(3.0, 1.0 - 0.02 * (w["incubator_c"] - 37.0)))
    base = 20.0 * warm / (cond * area)
    for k in ("treated", "control"):
        lost = max(0.0, min(1.0, w["detached_" + k + "_frac"]))
        w["cells_" + k] = max(0.0, min(full, w["cells_" + k])) * (1.0 - lost)
        z = base + w["contact_" + k + "_ohm"] + 120.0 * area * w["cells_" + k] / full
        reading = w["analyzer_offset_ohm"] + w["analyzer_gain"] * z
        d["ci_resume_" + k] = (reading - d["z0_" + k]) / d["ohm_per_ci"]


def check_s6(w, d, look):
    for k, label in (("treated", "treated wells"), ("control", "vehicle wells")):
        before = d["ci_norm_" + k]
        ratio = d["ci_resume_" + k] / before if before > 0.01 else 0.0
        look("first sweep after addition over last sweep before, " + label, ratio, 0.6, 1.4)


def act_s7(w, d):
    full = 30000.0
    dryness = max(0.0, min(100.0, 100.0 - w["humidity_pct"]))
    w["evaporated_ul"] = 0.02 * dryness * d["treat_h"]
    dt = max(-50.0, min(50.0, w["incubator_c"] - 37.0))
    dph = math.log10(max(0.01, min(100.0, w["co2_pct"])) / 5.0)
    climate = math.exp(-dt * dt / 12.5) * math.exp(-dph * dph / 0.12)
    taken = {"treated": w["stock_taken_ul"], "control": w["vehicle_taken_ul"]}
    for k in ("treated", "control"):
        added = max(0.0, w["added_" + k + "_ul"])
        volume = max(1.0, w["medium_ul"] + d["seed_ul"] + added)
        conc = max(1.0, min(20.0, volume / max(1.0, volume - w["evaporated_ul"])))
        dmso = 100.0 * max(0.0, taken[k]) / d["working_total_ul"] * added / volume * conc
        dmso = max(0.0, min(100.0, dmso))
        stress = math.exp(-((conc - 1.0) / 0.25) * ((conc - 1.0) / 0.25))
        solvent = math.exp(-(dmso / 1.5) * (dmso / 1.5))
        fit = climate * stress * solvent
        rate = math.log(2.0) / max(5.0, w["doubling_h"]) * fit - 0.05 * (1.0 - fit)
        decay = math.exp(max(-50.0, min(50.0, -rate * d["treat_h"])))
        n0 = max(0.001, min(full, w["cells_" + k]))
        w["cells_" + k] = full / (1.0 + (full / n0 - 1.0) * decay)
        if k == "treated":
            dose = max(0.0, min(1000000.0, w["dose_uM"] * conc))
            power = dose * math.sqrt(dose)
            response = power / (1.0 + power)
            killed = 1.0 - math.exp(-0.07 * response * climate * d["treat_h"])
            sensitive = 1.0 - max(0.0, min(1.0, w["resistant_frac"]))
            dosed = 1.0 - max(0.0, min(1.0, w["misplaced_frac"]))
            w["kill_frac"] = killed * sensitive * dosed


def check_s7(w, d, look):
    look("incubator temperature display at the daily visit, C", w["incubator_c"] + w["temp_sensor_off_c"], 36.5, 37.5)
    look("incubator CO2 display at the daily visit, percent", w["co2_pct"] + w["co2_sensor_off_pct"], 4.5, 5.5)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    full = 30000.0
    area = max(0.001, w["electrode_area_rel"])
    cond = max(0.001, w["medium_cond_rel"])
    warm = max(0.2, min(3.0, 1.0 - 0.02 * (w["incubator_c"] - 37.0)))
    volume = max(1.0, w["medium_ul"] + d["seed_ul"] + max(0.0, w["added_control_ul"]))
    conc = max(1.0, min(20.0, volume / max(1.0, volume - w["evaporated_ul"])))
    cells = max(0.0, min(full, w["cells_control"]))
    z = 20.0 * warm / (cond * conc * area) + w["contact_control_ohm"] + 120.0 * area * cells / full
    reading = w["analyzer_offset_ohm"] + w["analyzer_gain"] * z
    ci = (reading - d["z0_control"]) / d["ohm_per_ci"]
    before = d["ci_norm_control"]
    look("final cell index, vehicle wells", ci, 2.0, 8.0)
    look("final normalised cell index, vehicle wells", ci / before if before > 0.01 else 0.0, 1.3, 4.0, stops=False)


def result(w, d, effect):
    full = 30000.0
    area = max(0.001, w["electrode_area_rel"])
    cond = max(0.001, w["medium_cond_rel"])
    warm = max(0.2, min(3.0, 1.0 - 0.02 * (w["incubator_c"] - 37.0)))
    killed = max(0.0, min(1.0, effect * w["kill_frac"]))
    left_on = max(0.0, min(1.0, w["dead_left_on_frac"]))
    signal = {"treated": 1.0 - killed * (1.0 - left_on), "control": 1.0}
    norm = {}
    for k in ("treated", "control"):
        volume = max(1.0, w["medium_ul"] + d["seed_ul"] + max(0.0, w["added_" + k + "_ul"]))
        conc = max(1.0, min(20.0, volume / max(1.0, volume - w["evaporated_ul"])))
        cells = max(0.0, min(full, w["cells_" + k])) * signal[k]
        z = 20.0 * warm / (cond * conc * area) + w["contact_" + k + "_ohm"] + 120.0 * area * cells / full
        reading = w["analyzer_offset_ohm"] + w["analyzer_gain"] * z
        ci = (reading - d["z0_" + k]) / d["ohm_per_ci"]
        if d["ci_norm_" + k] <= 0.05:
            return 0.0
        norm[k] = ci / d["ci_norm_" + k]
    if norm["control"] <= 0.05:
        return 0.0
    inhibition = 100.0 * (1.0 - norm["treated"] / norm["control"])
    return max(-100.0, min(100.0, inhibition))


FLAT = 30.0
