NAME = "Seed germination cabinet trial"
SUMMARY = "Dormant seeds are soaked in gibberellic acid or in plain water, laid on moist paper in dishes and held for seven days in a humidity cabinet at 20 C. Sprouted seeds are then counted by eye. The result is the germination percentage of the treated seeds minus that of the water controls, in percentage points."
STEPS = [
    {"id": "s1", "does": "Set the cabinet to 20 C and 90 % humidity, let it settle and place the logger on the control shelf"},
    {"id": "s2", "does": "Weigh 50 mg of gibberellic acid and make it up to 100 ml"},
    {"id": "s3", "does": "Put the treated seeds to soak in the acid solution and the control seeds in water, at room temperature for 24 hours"},
    {"id": "s4", "does": "Lift out and rinse the seeds, lay 200 per group on filter paper in dishes and dispense 4 ml of water per dish"},
    {"id": "s5", "does": "Put the lids on, load the dishes on the cabinet shelves and switch on the lamps"},
    {"id": "s6", "does": "Hold the dishes for seven days with 12 hours of light a day"},
    {"id": "s7", "does": "Take the dishes out to the bench and download the logger"},
    {"id": "s8", "does": "Count the seeds with a root of at least 2 mm and work out the difference in germination percentage"},
]


def start():
    w = {
        "chamber_c": 21.0,
        "control_probe_off_c": 0.0,
        "chamber_rh": 50.0,
        "control_rh_off": 0.0,
        "logger_off_c": 0.0,
        "logger_rh_off": 0.0,
        "ga_mass_mg": 0.0,
        "balance_off_mg": 0.0,
        "flask_ml": 0.0,
        "ga_active_frac": 0.9,
        "soak_h": 0.0,
        "soak_c": 21.0,
        "control_ga_mg_l": 0.0,
        "treated_submerged_frac": 1.0,
        "seeds_treated": 0.0,
        "seeds_control": 0.0,
        "dispenser_gain": 1.0,
        "water_treated_ml": 0.0,
        "water_control_ml": 0.0,
        "light_umol": 0.0,
        "light_meter_gain": 1.0,
        "treated_shelf_diff_c": 0.0,
        "lid_gap_frac": 0.0,
        "incubation_days": 0.0,
        "light_hours": 0.0,
        "condensate_drip_ml": 0.0,
        "bench_hold_h": 0.0,
        "bench_c": 21.0,
        "dishes_mixed_frac": 0.0,
        "lost_treated_frac": 0.0,
        "lost_control_frac": 0.0,
        "root_threshold_mm": 2.0,
        "missed_frac": 0.01,
        "false_sprout_frac": 0.01,
        "treated_favour_frac": 0.0,
    }
    d = {
        "set_c": 20.0,
        "set_rh": 90.0,
        "ga_target_mg": 50.0,
        "flask_mark_ml": 100.0,
        "check_weight_mg": 100.0,
        "soak_plan_h": 24.0,
        "seeds_per_group": 200.0,
        "water_set_ml": 4.0,
        "light_set_umol": 50.0,
        "hold_days": 7.0,
        "timer_light_h": 12.0,
        "bench_plan_h": 1.0,
        "criterion_mm": 2.0,
        "dose_treated": 0.0,
        "dose_control": 0.0,
        "soaked_frac": 0.0,
        "sound_frac": 0.0,
        "degree_days_treated": 0.0,
        "degree_days_control": 0.0,
        "wet_treated": 0.0,
        "wet_control": 0.0,
        "light_share": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["chamber_c", "control_probe_off_c", "chamber_rh", "control_rh_off", "logger_off_c", "logger_rh_off"],
    "s2": ["ga_mass_mg", "balance_off_mg", "flask_ml", "ga_active_frac"],
    "s3": ["soak_h", "soak_c", "control_ga_mg_l", "treated_submerged_frac"],
    "s4": ["seeds_treated", "seeds_control", "dispenser_gain", "water_treated_ml", "water_control_ml"],
    "s5": ["light_umol", "light_meter_gain", "treated_shelf_diff_c", "lid_gap_frac"],
    "s6": ["incubation_days", "light_hours", "condensate_drip_ml"],
    "s7": ["bench_hold_h", "bench_c", "dishes_mixed_frac", "lost_treated_frac", "lost_control_frac"],
    "s8": ["root_threshold_mm", "missed_frac", "false_sprout_frac", "treated_favour_frac"],
}

TYPICAL = {
    "chamber_c": 0.3,
    "control_probe_off_c": 0.3,
    "chamber_rh": 2.0,
    "control_rh_off": 2.0,
    "logger_off_c": 0.3,
    "logger_rh_off": 2.0,
    "ga_mass_mg": 0.2,
    "balance_off_mg": 0.1,
    "flask_ml": 0.2,
    "ga_active_frac": 0.03,
    "soak_h": 0.5,
    "soak_c": 1.0,
    "control_ga_mg_l": 0.5,
    "treated_submerged_frac": 0.02,
    "seeds_treated": 1.0,
    "seeds_control": 1.0,
    "dispenser_gain": 0.02,
    "water_treated_ml": 0.1,
    "water_control_ml": 0.1,
    "light_umol": 3.0,
    "light_meter_gain": 0.05,
    "treated_shelf_diff_c": 0.3,
    "lid_gap_frac": 0.02,
    "incubation_days": 0.05,
    "light_hours": 0.25,
    "condensate_drip_ml": 0.1,
    "bench_hold_h": 0.5,
    "bench_c": 1.0,
    "dishes_mixed_frac": 0.01,
    "lost_treated_frac": 0.005,
    "lost_control_frac": 0.005,
    "root_threshold_mm": 0.3,
    "missed_frac": 0.01,
    "false_sprout_frac": 0.01,
    "treated_favour_frac": 0.01,
}

DRIFTS = [
    "chamber_c",
    "chamber_rh",
    "logger_off_c",
    "logger_rh_off",
    "balance_off_mg",
    "ga_active_frac",
    "soak_c",
    "light_umol",
    "light_meter_gain",
    "treated_shelf_diff_c",
    "lid_gap_frac",
    "condensate_drip_ml",
    "bench_c",
]

LIMITS = {
    "chamber_c": [5.0, 50.0],
    "control_probe_off_c": [-20.0, 20.0],
    "chamber_rh": [5.0, 100.0],
    "control_rh_off": [-50.0, 50.0],
    "logger_off_c": [-20.0, 20.0],
    "logger_rh_off": [-50.0, 50.0],
    "ga_mass_mg": [0.0, 1000.0],
    "balance_off_mg": [-50.0, 50.0],
    "flask_ml": [0.0, 120.0],
    "ga_active_frac": [0.0, 1.0],
    "soak_h": [0.0, 168.0],
    "soak_c": [5.0, 40.0],
    "control_ga_mg_l": [0.0, 1000.0],
    "treated_submerged_frac": [0.0, 1.0],
    "seeds_treated": [0.0, 400.0],
    "seeds_control": [0.0, 400.0],
    "dispenser_gain": [0.0, 2.0],
    "water_treated_ml": [0.0, 30.0],
    "water_control_ml": [0.0, 30.0],
    "light_umol": [0.0, 200.0],
    "light_meter_gain": [0.0, 2.0],
    "treated_shelf_diff_c": [-10.0, 10.0],
    "lid_gap_frac": [0.0, 1.0],
    "incubation_days": [0.0, 30.0],
    "light_hours": [0.0, 24.0],
    "condensate_drip_ml": [0.0, 20.0],
    "bench_hold_h": [0.0, 96.0],
    "bench_c": [5.0, 40.0],
    "dishes_mixed_frac": [0.0, 1.0],
    "lost_treated_frac": [0.0, 1.0],
    "lost_control_frac": [0.0, 1.0],
    "root_threshold_mm": [0.0, 20.0],
    "missed_frac": [0.0, 1.0],
    "false_sprout_frac": [0.0, 1.0],
    "treated_favour_frac": [-1.0, 1.0],
}


def act_s1(w, d):
    w["chamber_c"] = max(5.0, min(50.0, d["set_c"] - w["control_probe_off_c"]))
    w["chamber_rh"] = max(5.0, min(100.0, d["set_rh"] - w["control_rh_off"]))


def check_s1(w, d, look):
    look("cabinet display temperature, C", w["chamber_c"] + w["control_probe_off_c"], 19.0, 21.0)
    look("cabinet display humidity, %", max(0.0, min(100.0, w["chamber_rh"] + w["control_rh_off"])), 85.0, 95.0)
    look("logger temperature after settling, C", w["chamber_c"] + w["logger_off_c"], 18.5, 21.5)
    look("logger humidity after settling, %", max(0.0, min(100.0, w["chamber_rh"] + w["logger_rh_off"])), 82.0, 98.0)


def act_s2(w, d):
    w["ga_mass_mg"] = max(0.0, d["ga_target_mg"] - w["balance_off_mg"])
    w["flask_ml"] = d["flask_mark_ml"]


def check_s2(w, d, look):
    look("balance with the 100 mg check weight, mg", d["check_weight_mg"] + w["balance_off_mg"], 99.5, 100.5)
    look("balance display for the acid, mg", w["ga_mass_mg"] + w["balance_off_mg"], 49.0, 51.0)
    look("liquid level from the flask mark by eye, ml", w["flask_ml"] - d["flask_mark_ml"], -1.0, 1.0)


def act_s3(w, d):
    w["soak_h"] = d["soak_plan_h"]


def check_s3(w, d, look):
    look("room thermometer beside the soaking seeds, C", w["soak_c"], 18.0, 24.0, stops=False)


def act_s4(w, d):
    hours = max(0.0, min(10000.0, w["soak_h"]))
    warm = max(-5.0, min(5.0, (w["soak_c"] - 20.0) / 10.0))
    taken_up = 1.0 - math.exp(-min(500.0, 0.17 * 2.0 ** warm * hours))
    active = max(0.0, min(1.0, w["ga_active_frac"]))
    mass = max(0.0, min(1000000.0, w["ga_mass_mg"]))
    strength = 1000.0 * mass * active / max(0.001, w["flask_ml"])
    d["dose_treated"] = min(1000000.0, strength) * taken_up
    d["dose_control"] = max(0.0, min(1000000.0, w["control_ga_mg_l"])) * taken_up
    d["soaked_frac"] = max(0.0, min(1.0, w["treated_submerged_frac"]))
    d["sound_frac"] = 1.0 / (1.0 + (hours / 96.0) ** 4)
    w["seeds_treated"] = d["seeds_per_group"]
    w["seeds_control"] = d["seeds_per_group"]
    w["water_treated_ml"] = max(0.0, d["water_set_ml"] * w["dispenser_gain"])
    w["water_control_ml"] = max(0.0, d["water_set_ml"] * w["dispenser_gain"])


def check_s4(w, d, look):
    look("soak time from the clock times in the book, h", w["soak_h"], 22.0, 26.0)
    look("treated seeds counted on the dishes", w["seeds_treated"], 197.0, 203.0)
    look("control seeds counted on the dishes", w["seeds_control"], 197.0, 203.0)
    look("weight gained by one control dish on dosing, g", 0.998 * w["water_control_ml"], 3.6, 4.4, stops=False)


def act_s5(w, d):
    w["light_umol"] = d["light_set_umol"]


def check_s5(w, d, look):
    look("light meter at shelf height, umol/m2/s", w["light_umol"] * w["light_meter_gain"], 40.0, 60.0)


def act_s6(w, d):
    w["incubation_days"] = d["hold_days"]
    w["light_hours"] = d["timer_light_h"]


def check_s6(w, d, look):
    look("cabinet display temperature on the daily round, C", w["chamber_c"] + w["control_probe_off_c"], 19.0, 21.0)
    look("cabinet display humidity on the daily round, %", max(0.0, min(100.0, w["chamber_rh"] + w["control_rh_off"])), 85.0, 95.0)
    look("light hours entered on the lamp timer, h", d["timer_light_h"], 11.5, 12.5, stops=False)


def act_s7(w, d):
    days = max(0.0, min(1000.0, w["incubation_days"]))
    dryness = 1.0 - max(0.0, min(100.0, w["chamber_rh"])) / 100.0
    gap = max(0.0, min(1.0, w["lid_gap_frac"]))
    dried = (0.5 + 12.0 * gap) * dryness * days
    drip = max(0.0, min(100.0, w["condensate_drip_ml"]))
    for group, shelf_c in (("treated", w["chamber_c"] + w["treated_shelf_diff_c"]), ("control", w["chamber_c"])):
        if shelf_c <= 22.0:
            useful = max(0.0, shelf_c - 4.0)
        else:
            useful = max(0.0, 18.0 * (38.0 - shelf_c) / 16.0)
        d["degree_days_" + group] = useful * days
        water = max(0.0, min(100.0, w["water_" + group + "_ml"] + drip - dried))
        enough = water ** 4 / (water ** 4 + 1.2 ** 4)
        d["wet_" + group] = enough / (1.0 + (water / 9.0) ** 6)
    light = max(0.0, min(100000.0, w["light_umol"])) * max(0.0, min(24.0, w["light_hours"]))
    d["light_share"] = light / (light + 60.0)
    w["bench_hold_h"] = d["bench_plan_h"]


def check_s7(w, d, look):
    look("days in the cabinet from the dates in the book", w["incubation_days"], 6.8, 7.2)
    look("downloaded logger temperature trace, C", w["chamber_c"] + w["logger_off_c"], 18.5, 21.5)
    look("downloaded logger humidity trace, %", max(0.0, min(100.0, w["chamber_rh"] + w["logger_rh_off"])), 82.0, 98.0, stops=False)


def act_s8(w, d):
    waited = max(0.0, min(1000.0, w["bench_hold_h"])) / 24.0
    if w["bench_c"] <= 22.0:
        useful = max(0.0, w["bench_c"] - 4.0)
    else:
        useful = max(0.0, 18.0 * (38.0 - w["bench_c"]) / 16.0)
    d["degree_days_treated"] = d["degree_days_treated"] + useful * waited
    d["degree_days_control"] = d["degree_days_control"] + useful * waited
    w["root_threshold_mm"] = d["criterion_mm"]


def check_s8(w, d, look):
    look("share of sprouted seeds in a recounted dish that the first count had found", 1.0 - w["missed_frac"], 0.95, 1.0)


def result(w, d, effect):
    base = 0.30 * (0.3 + 0.7 * d["light_share"])
    threshold = max(0.0, min(100.0, w["root_threshold_mm"]))
    needed = max(5.0, 45.0 + 4.0 * (threshold - 2.0))
    sprouted = {}
    for group in ("treated", "control"):
        dose = d["dose_" + group]
        released = dose / (dose + 80.0) / (1.0 + (dose / 4000.0) ** 2)
        if group == "treated":
            released = released * d["soaked_frac"]
        able = base + (0.92 - base) * released * effect
        progress = max(0.0, min(100000.0, d["degree_days_" + group]))
        reached = progress ** 5 / (progress ** 5 + needed ** 5)
        sprouted[group] = d["sound_frac"] * d["wet_" + group] * reached * able
    mixed = max(0.0, min(1.0, w["dishes_mixed_frac"]))
    seen = {
        "treated": (1.0 - mixed) * sprouted["treated"] + mixed * sprouted["control"],
        "control": (1.0 - mixed) * sprouted["control"] + mixed * sprouted["treated"],
    }
    missed = max(0.0, min(1.0, w["missed_frac"]))
    false_sprout = max(0.0, min(1.0, w["false_sprout_frac"]))
    favour = max(-1.0, min(1.0, w["treated_favour_frac"]))
    percent = {}
    for group in ("treated", "control"):
        share = seen[group] * (1.0 - missed) + (1.0 - seen[group]) * false_sprout
        if group == "treated":
            if favour >= 0.0:
                share = share + favour * (1.0 - share)
            else:
                share = share * (1.0 + favour)
        lost = max(0.0, min(1.0, w["lost_" + group + "_frac"]))
        counted = max(0.0, w["seeds_" + group]) * (1.0 - lost) * share
        percent[group] = 100.0 * counted / max(1.0, d["seeds_per_group"])
    return percent["treated"] - percent["control"]


FLAT = 20.0
