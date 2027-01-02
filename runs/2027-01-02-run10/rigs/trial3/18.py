NAME = "Hot plate stirrer dissolution"
SUMMARY = "A weighed powder is stirred into water held at 60 C by a hot plate stirrer with a feedback temperature probe, and a filtered, diluted sample is read in a spectrophotometer after ten minutes. The result is the percentage of the weighed powder that has dissolved. The treatment under study is fine milling of the powder, which is meant to make it dissolve faster."
STEPS = [
    {"id": "s1", "does": "Check the balance with a 5 g weight and weigh 4.00 g of powder into a weighing boat"},
    {"id": "s2", "does": "Measure 400 ml of water in a cylinder and pour it into a washed 600 ml beaker"},
    {"id": "s3", "does": "Set the beaker on the plate, drop in the stir bar and clamp the temperature probe in the water"},
    {"id": "s4", "does": "Set 60 C and heat under a watch glass until the probe display is steady"},
    {"id": "s5", "does": "Set the stirrer to 400 rpm, tip in the powder and start the timer"},
    {"id": "s6", "does": "Hold at 60 C with stirring for ten minutes, then draw a sample into a syringe"},
    {"id": "s7", "does": "Pass the sample through a syringe filter and dilute 1 ml of filtrate to 100 ml in a volumetric flask"},
    {"id": "s8", "does": "Read the absorbance against a water blank and calculate the percentage dissolved"},
]


def start():
    w = {
        "powder_g": 0.0,
        "balance_zero_g": 0.0,
        "balance_gain": 1.0,
        "powder_purity": 0.98,
        "water_ml": 0.0,
        "cylinder_err_ml": 0.0,
        "beaker_residue_g": 0.0,
        "probe_immersed": 1.0,
        "probe_offset_c": 0.0,
        "bar_coupling": 1.0,
        "room_c": 21.0,
        "water_c": 21.0,
        "plate_heat_frac": 1.0,
        "water_lost_ml": 0.0,
        "motor_rpm": 0.0,
        "powder_in_frac": 0.99,
        "clumped_frac": 0.02,
        "late_min": 0.0,
        "timer_gain": 1.0,
        "draught_c": 0.0,
        "filter_leak_frac": 0.0,
        "filter_held_frac": 0.01,
        "pipette_gain": 1.0,
        "aliquot_ml": 0.0,
        "diluted_ml": 0.0,
        "blank_off_abs": 0.0,
        "cuvette_path_cm": 1.0,
        "photometer_gain": 1.0,
        "stray_frac": 0.0005,
    }
    d = {
        "set_powder_g": 4.0,
        "powder_read_g": 4.0,
        "check_weight_g": 5.0,
        "set_water_ml": 400.0,
        "set_c": 60.0,
        "set_rpm": 400.0,
        "set_hold_min": 10.0,
        "timer_read_min": 0.0,
        "log_low_c": 60.0,
        "log_high_c": 60.0,
        "rate_minutes": 0.0,
        "load_g_l": 0.0,
        "residue_g_l": 0.0,
        "open_share": 1.0,
        "solubility_g_l": 40.0,
        "set_aliquot_ml": 1.0,
        "set_flask_ml": 100.0,
        "slope_abs_l_mg": 0.0075,
        "standard_mg_l": 80.0,
    }
    return w, d


OWNS = {
    "s1": ["powder_g", "balance_zero_g", "balance_gain", "powder_purity"],
    "s2": ["water_ml", "cylinder_err_ml", "beaker_residue_g"],
    "s3": ["probe_immersed", "probe_offset_c", "bar_coupling", "room_c"],
    "s4": ["water_c", "plate_heat_frac", "water_lost_ml"],
    "s5": ["motor_rpm", "powder_in_frac", "clumped_frac"],
    "s6": ["late_min", "timer_gain", "draught_c"],
    "s7": ["filter_leak_frac", "filter_held_frac", "pipette_gain", "aliquot_ml", "diluted_ml"],
    "s8": ["blank_off_abs", "cuvette_path_cm", "photometer_gain", "stray_frac"],
}

TYPICAL = {
    "powder_g": 0.01,
    "balance_zero_g": 0.002,
    "balance_gain": 0.0005,
    "powder_purity": 0.01,
    "water_ml": 3.0,
    "cylinder_err_ml": 2.0,
    "beaker_residue_g": 0.005,
    "probe_immersed": 0.02,
    "probe_offset_c": 0.5,
    "bar_coupling": 0.03,
    "room_c": 1.5,
    "water_c": 0.5,
    "plate_heat_frac": 0.05,
    "water_lost_ml": 2.0,
    "motor_rpm": 8.0,
    "powder_in_frac": 0.005,
    "clumped_frac": 0.02,
    "late_min": 0.15,
    "timer_gain": 0.002,
    "draught_c": 0.5,
    "filter_leak_frac": 0.005,
    "filter_held_frac": 0.01,
    "pipette_gain": 0.01,
    "aliquot_ml": 0.01,
    "diluted_ml": 0.2,
    "blank_off_abs": 0.003,
    "cuvette_path_cm": 0.01,
    "photometer_gain": 0.01,
    "stray_frac": 0.0005,
}

DRIFTS = [
    "probe_immersed",
    "probe_offset_c",
    "bar_coupling",
    "room_c",
    "water_c",
    "plate_heat_frac",
    "water_lost_ml",
    "motor_rpm",
]

LIMITS = {
    "powder_g": [0.0, 20.0],
    "balance_zero_g": [-5.0, 5.0],
    "balance_gain": [0.5, 1.5],
    "powder_purity": [0.0, 1.0],
    "water_ml": [0.0, 600.0],
    "cylinder_err_ml": [-400.0, 200.0],
    "beaker_residue_g": [0.0, 20.0],
    "probe_immersed": [0.0, 1.0],
    "probe_offset_c": [-50.0, 50.0],
    "bar_coupling": [0.0, 1.0],
    "room_c": [5.0, 40.0],
    "water_c": [0.0, 100.0],
    "plate_heat_frac": [0.0, 1.2],
    "water_lost_ml": [0.0, 600.0],
    "motor_rpm": [0.0, 1500.0],
    "powder_in_frac": [0.0, 1.0],
    "clumped_frac": [0.0, 1.0],
    "late_min": [-10.0, 120.0],
    "timer_gain": [0.5, 1.5],
    "draught_c": [0.0, 40.0],
    "filter_leak_frac": [0.0, 1.0],
    "filter_held_frac": [0.0, 1.0],
    "pipette_gain": [0.0, 2.0],
    "aliquot_ml": [0.0, 5.0],
    "diluted_ml": [0.0, 150.0],
    "blank_off_abs": [-3.0, 3.0],
    "cuvette_path_cm": [0.0, 1.5],
    "photometer_gain": [0.0, 2.0],
    "stray_frac": [0.0, 1.0],
}


def act_s1(w, d):
    gain = max(0.01, w["balance_gain"])
    w["powder_g"] = min(20.0, max(0.0, (d["set_powder_g"] - w["balance_zero_g"]) / gain))
    d["powder_read_g"] = w["powder_g"] * w["balance_gain"] + w["balance_zero_g"]


def check_s1(w, d, look):
    look("balance display with the 5 g check weight, g", d["check_weight_g"] * w["balance_gain"] + w["balance_zero_g"], 4.98, 5.02)
    look("balance display with the powder, g", w["powder_g"] * w["balance_gain"] + w["balance_zero_g"], 3.95, 4.05)


def act_s2(w, d):
    w["water_ml"] = min(600.0, max(0.0, d["set_water_ml"] + w["cylinder_err_ml"]))


def check_s2(w, d, look):
    look("water level against the beaker graduations, ml", w["water_ml"], 360.0, 440.0)


def act_s3(w, d):
    pass


def check_s3(w, d, look):
    look("probe display before heating, C", w["room_c"] + w["probe_offset_c"], 16.0, 27.0)


def act_s4(w, d):
    immersed = min(1.0, max(0.05, w["probe_immersed"]))
    room = min(100.0, max(0.0, w["room_c"]))
    ceiling = min(100.0, room + 75.0 * max(0.0, w["plate_heat_frac"]))
    wanted = (d["set_c"] - w["probe_offset_c"] - (1.0 - immersed) * room) / immersed
    w["water_c"] = min(ceiling, max(room, wanted))
    w["water_lost_ml"] = min(max(0.0, w["water_ml"]), 2.0 * (w["water_c"] / 60.0) ** 3)


def check_s4(w, d, look):
    shown = w["probe_immersed"] * w["water_c"] + (1.0 - w["probe_immersed"]) * w["room_c"] + w["probe_offset_c"]
    look("probe display once steady, C", shown, 59.0, 61.0)


def act_s5(w, d):
    w["motor_rpm"] = d["set_rpm"]


def check_s5(w, d, look):
    look("stirrer speed display, sensed at the motor, rpm", w["motor_rpm"], 380.0, 420.0)
    bar_rpm = max(0.0, w["motor_rpm"]) * min(1.0, max(0.0, w["bar_coupling"]))
    look("depth of the vortex by eye, mm", 12.0 * (bar_rpm / 400.0) ** 2, 4.0, 40.0)
    look("share of powder in lumps by eye", w["clumped_frac"], 0.0, 0.25)
    left = w["powder_g"] * (1.0 - w["powder_in_frac"])
    look("weighing boat after tipping, g", left * w["balance_gain"] + w["balance_zero_g"], -0.02, 0.12, stops=False)


def act_s6(w, d):
    immersed = min(1.0, max(0.0, w["probe_immersed"]))
    room = min(100.0, max(0.0, w["room_c"]))
    ceiling = min(100.0, room + 75.0 * max(0.0, w["plate_heat_frac"]))
    first = min(100.0, max(0.0, w["water_c"]))
    cooled = min(100.0, max(0.0, first - w["draught_c"]))
    shown_first = immersed * first + (1.0 - immersed) * room + w["probe_offset_c"]
    shown_cooled = immersed * cooled + (1.0 - immersed) * room + w["probe_offset_c"]
    wanted = cooled + (d["set_c"] - shown_cooled) / max(0.05, immersed)
    wanted = min(ceiling, max(room, wanted))
    last = min(100.0, max(0.0, cooled + 0.7 * (wanted - cooled)))
    shown_last = immersed * last + (1.0 - immersed) * room + w["probe_offset_c"]
    d["log_low_c"] = min(shown_first, shown_cooled, shown_last)
    d["log_high_c"] = max(shown_first, shown_cooled, shown_last)
    w["water_c"] = last
    mean_c = (cooled + last) / 2.0
    d["timer_read_min"] = max(0.0, d["set_hold_min"] + w["late_min"])
    true_min = d["timer_read_min"] * max(0.0, w["timer_gain"])
    lost = max(0.0, w["water_lost_ml"]) + 0.1 * true_min * (mean_c / 60.0) ** 3
    w["water_lost_ml"] = min(600.0, max(0.0, w["water_ml"]), lost)
    volume_l = max(1.0, w["water_ml"] - w["water_lost_ml"]) / 1000.0
    bar_rpm = max(0.0, w["motor_rpm"]) * min(1.0, max(0.0, w["bar_coupling"]))
    stirring = 0.08 + 0.92 * math.sqrt(min(1500.0, bar_rpm) / 400.0)
    warmth = math.exp(0.03 * (mean_c - 60.0))
    d["rate_minutes"] = true_min * stirring * warmth
    powder = max(0.0, w["powder_g"]) * min(1.0, max(0.0, w["powder_purity"])) * min(1.0, max(0.0, w["powder_in_frac"]))
    d["load_g_l"] = powder / volume_l
    d["residue_g_l"] = max(0.0, w["beaker_residue_g"]) / volume_l
    d["open_share"] = 1.0 - min(1.0, max(0.0, w["clumped_frac"]))
    d["solubility_g_l"] = 40.0 * math.exp(0.025 * (last - 60.0))


def check_s6(w, d, look):
    shown = w["probe_immersed"] * w["water_c"] + (1.0 - w["probe_immersed"]) * w["room_c"] + w["probe_offset_c"]
    look("lowest probe display noted during the hold, C", min(shown, d["log_low_c"]), 58.0, 62.0)
    look("highest probe display noted during the hold, C", max(shown, d["log_high_c"]), 58.0, 62.0)
    look("bench timer when the sample is drawn, min", d["timer_read_min"], 9.5, 10.5)
    look("stirrer speed display at the end of the hold, rpm", w["motor_rpm"], 380.0, 420.0)


def act_s7(w, d):
    w["aliquot_ml"] = min(5.0, max(0.0, d["set_aliquot_ml"] * w["pipette_gain"]))
    w["diluted_ml"] = d["set_flask_ml"]


def check_s7(w, d, look):
    look("cloudiness of the filtrate by eye, as g/L of solid", w["filter_leak_frac"] * d["load_g_l"] * 0.2, 0.0, 0.3)
    look("meniscus against the flask mark, ml", w["diluted_ml"], 99.0, 101.0)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    look("blank read again as a sample, absorbance", w["blank_off_abs"], -0.01, 0.01)
    true_abs = min(50.0, max(0.0, d["slope_abs_l_mg"] * w["cuvette_path_cm"] * d["standard_mg_l"]))
    stray = max(0.0, w["stray_frac"])
    passed = (10.0 ** (-true_abs) + stray) / (1.0 + stray)
    shown = -math.log10(max(10.0 ** -3.5, passed)) * w["photometer_gain"] + w["blank_off_abs"]
    look("absorbance of the 80 mg/L control standard", shown, 0.57, 0.63)


def result(w, d, effect):
    rate = 0.03 + 0.17 * effect
    gone = 1.0 - math.exp(-min(700.0, max(0.0, rate * d["rate_minutes"])))
    total = d["load_g_l"] + d["residue_g_l"]
    dissolved = min(d["solubility_g_l"], d["load_g_l"] * d["open_share"] * gone + d["residue_g_l"])
    solid = max(0.0, total - dissolved)
    held = min(1.0, max(0.0, w["filter_held_frac"]))
    leak = min(1.0, max(0.0, w["filter_leak_frac"]))
    filtrate = dissolved * (1.0 - held) + solid * leak
    aliquot = max(0.0, w["aliquot_ml"])
    flask = max(0.001, aliquot, w["diluted_ml"])
    diluted_mg_l = filtrate * 1000.0 * aliquot / flask
    true_abs = min(50.0, max(0.0, d["slope_abs_l_mg"] * w["cuvette_path_cm"] * diluted_mg_l))
    stray = max(0.0, w["stray_frac"])
    passed = (10.0 ** (-true_abs) + stray) / (1.0 + stray)
    shown = -math.log10(max(10.0 ** -3.5, passed)) * w["photometer_gain"] + w["blank_off_abs"]
    read_g_l = shown / d["slope_abs_l_mg"] * d["set_flask_ml"] / d["set_aliquot_ml"] / 1000.0
    return 100.0 * read_g_l * d["set_water_ml"] / 1000.0 / max(0.01, d["powder_read_g"])


FLAT = 50.0
