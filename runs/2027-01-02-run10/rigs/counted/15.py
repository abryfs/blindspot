NAME = "Vacuum filtration and filter weighing"
SUMMARY = "A treated water sample is drawn by vacuum through a pre-weighed glass fibre filter, and the filter is rinsed, dried, cooled and weighed again. The gain in filter mass divided by the sample volume gives the suspended solids in mg per litre, which is high if the treatment makes dissolved material precipitate and low if it does not."
STEPS = [
    {"id": "s1", "does": "Wash a blank glass fibre filter, dry it in the oven and cool it in the desiccator"},
    {"id": "s2", "does": "Check the balance with a 200 mg check weight, then weigh the blank filter and record the tare"},
    {"id": "s3", "does": "Seat the filter in the funnel, clamp it and draw the vacuum"},
    {"id": "s4", "does": "Shake the treated sample and measure 250 ml in a graduated cylinder"},
    {"id": "s5", "does": "Pour the sample into the funnel and filter it under vacuum"},
    {"id": "s6", "does": "Rinse the filter with 30 ml of deionised water and pull it dry with air"},
    {"id": "s7", "does": "Put the filter in the oven at 104 C and start the one hour timer"},
    {"id": "s8", "does": "Take the filter out of the oven and put it in the desiccator to cool for 45 minutes"},
    {"id": "s9", "does": "Recheck the balance, weigh the dried filter and read the suspended solids in mg per litre"},
]


def start():
    w = {
        "filter_fibre_mg": 120.0,
        "blank_water_mg": 0.0,
        "loose_fibre_mg": 0.1,
        "balance_zero_mg": 0.0,
        "balance_span": 1.0,
        "check_weight_err_mg": 0.0,
        "tare_static_mg": 0.0,
        "room_rh": 40.0,
        "seat_gap_frac": 0.005,
        "leak_kpa": 2.0,
        "vacuum_kpa": 0.0,
        "gauge_off_kpa": 0.0,
        "suspension_ratio": 1.0,
        "cylinder_off_ml": 0.0,
        "aliquot_ml": 0.0,
        "clog_frac": 0.1,
        "wall_loss_frac": 0.01,
        "passed_ml": 0.0,
        "rinse_ml": 0.0,
        "salt_hold_mg": 4.0,
        "wet_water_mg": 0.0,
        "oven_c": 104.0,
        "oven_off_c": 0.0,
        "oven_thermometer_off_c": 0.0,
        "dry_min": 0.0,
        "cool_min": 0.0,
        "desiccator_rh": 15.0,
        "card_off_rh": 0.0,
        "filter_c": 22.0,
        "final_static_mg": 0.0,
        "handling_loss_mg": 0.0,
        "final_open_min": 1.0,
    }
    d = {
        "blank_dry_min": 60.0,
        "check_weight_mg": 200.0,
        "tare_mg": 0.0,
        "set_vacuum_kpa": 67.0,
        "set_aliquot_ml": 250.0,
        "entered_ml": 250.0,
        "filter_time_min": 10.0,
        "solids_ml": 0.0,
        "set_rinse_ml": 30.0,
        "salt_left_mg": 0.0,
        "set_oven_c": 104.0,
        "set_dry_min": 60.0,
        "water_left_mg": 0.0,
        "burned_frac": 0.0,
        "taken_out_c": 104.0,
        "set_cool_min": 45.0,
        "desiccator_water_mg": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["filter_fibre_mg", "blank_water_mg", "loose_fibre_mg"],
    "s2": ["balance_zero_mg", "balance_span", "check_weight_err_mg", "tare_static_mg", "room_rh"],
    "s3": ["seat_gap_frac", "leak_kpa", "vacuum_kpa", "gauge_off_kpa"],
    "s4": ["suspension_ratio", "cylinder_off_ml", "aliquot_ml"],
    "s5": ["clog_frac", "wall_loss_frac", "passed_ml"],
    "s6": ["rinse_ml", "salt_hold_mg", "wet_water_mg"],
    "s7": ["oven_c", "oven_off_c", "oven_thermometer_off_c", "dry_min"],
    "s8": ["cool_min", "desiccator_rh", "card_off_rh"],
    "s9": ["filter_c", "final_static_mg", "handling_loss_mg", "final_open_min"],
}

TYPICAL = {
    "filter_fibre_mg": 2.0,
    "blank_water_mg": 0.1,
    "loose_fibre_mg": 0.1,
    "balance_zero_mg": 0.05,
    "balance_span": 0.0005,
    "check_weight_err_mg": 0.02,
    "tare_static_mg": 0.1,
    "room_rh": 5.0,
    "seat_gap_frac": 0.01,
    "leak_kpa": 2.0,
    "vacuum_kpa": 2.0,
    "gauge_off_kpa": 1.5,
    "suspension_ratio": 0.05,
    "cylinder_off_ml": 1.0,
    "aliquot_ml": 1.0,
    "clog_frac": 0.1,
    "wall_loss_frac": 0.01,
    "passed_ml": 2.0,
    "rinse_ml": 3.0,
    "salt_hold_mg": 1.0,
    "wet_water_mg": 50.0,
    "oven_c": 1.0,
    "oven_off_c": 1.0,
    "oven_thermometer_off_c": 0.5,
    "dry_min": 3.0,
    "cool_min": 5.0,
    "desiccator_rh": 4.0,
    "card_off_rh": 4.0,
    "filter_c": 1.0,
    "final_static_mg": 0.1,
    "handling_loss_mg": 0.2,
    "final_open_min": 0.5,
}

DRIFTS = [
    "balance_zero_mg",
    "balance_span",
    "room_rh",
    "vacuum_kpa",
    "oven_c",
    "desiccator_rh",
    "filter_c",
]

LIMITS = {
    "filter_fibre_mg": [0.0, 300.0],
    "blank_water_mg": [0.0, 1000.0],
    "loose_fibre_mg": [0.0, 300.0],
    "balance_zero_mg": [-100.0, 100.0],
    "balance_span": [0.5, 1.5],
    "check_weight_err_mg": [-200.0, 50.0],
    "tare_static_mg": [-20.0, 20.0],
    "room_rh": [0.0, 100.0],
    "seat_gap_frac": [0.0, 1.0],
    "leak_kpa": [0.0, 101.0],
    "vacuum_kpa": [0.0, 101.0],
    "gauge_off_kpa": [-101.0, 101.0],
    "suspension_ratio": [0.0, 5.0],
    "cylinder_off_ml": [-50.0, 50.0],
    "aliquot_ml": [0.0, 500.0],
    "clog_frac": [0.0, 1.0],
    "wall_loss_frac": [0.0, 1.0],
    "passed_ml": [0.0, 500.0],
    "rinse_ml": [0.0, 500.0],
    "salt_hold_mg": [0.0, 200.0],
    "wet_water_mg": [0.0, 2000.0],
    "oven_c": [5.0, 250.0],
    "oven_off_c": [-80.0, 145.0],
    "oven_thermometer_off_c": [-50.0, 50.0],
    "dry_min": [0.0, 1440.0],
    "cool_min": [0.0, 1440.0],
    "desiccator_rh": [0.0, 100.0],
    "card_off_rh": [-100.0, 100.0],
    "filter_c": [5.0, 250.0],
    "final_static_mg": [-20.0, 20.0],
    "handling_loss_mg": [0.0, 500.0],
    "final_open_min": [0.0, 1440.0],
}


def act_s1(w, d):
    w["blank_water_mg"] = 0.2 + 500.0 * math.exp(-0.15 * max(0.0, d["blank_dry_min"]))


def act_s2(w, d):
    picked_up = 2.0 * max(0.0, w["room_rh"]) / 100.0 * (1.0 - math.exp(-1.0 / 3.0))
    on_pan = max(0.0, w["filter_fibre_mg"] + w["blank_water_mg"] + picked_up)
    d["tare_mg"] = on_pan * w["balance_span"] + w["balance_zero_mg"] + w["tare_static_mg"]


def check_s2(w, d, look):
    look("balance display with empty pan, mg", w["balance_zero_mg"], -0.2, 0.2)
    look("balance display with 200 mg check weight, mg", (d["check_weight_mg"] + w["check_weight_err_mg"]) * w["balance_span"] + w["balance_zero_mg"], 199.5, 200.5)
    look("blank filter tare on the balance, mg", d["tare_mg"], 100.0, 140.0)


def act_s3(w, d):
    w["vacuum_kpa"] = min(101.0, max(0.0, d["set_vacuum_kpa"] - w["leak_kpa"]))


def check_s3(w, d, look):
    look("vacuum gauge on the manifold, kPa below ambient", w["vacuum_kpa"] + w["gauge_off_kpa"], 50.0, 75.0)


def act_s4(w, d):
    w["aliquot_ml"] = min(500.0, max(0.0, d["set_aliquot_ml"] + w["cylinder_off_ml"]))
    d["entered_ml"] = w["aliquot_ml"] - w["cylinder_off_ml"]


def check_s4(w, d, look):
    look("meniscus against the cylinder graduations, ml", w["aliquot_ml"] - w["cylinder_off_ml"], 247.0, 253.0)


def act_s5(w, d):
    rate = max(0.0, w["vacuum_kpa"]) * max(0.0, 1.0 - w["clog_frac"])
    w["passed_ml"] = max(0.0, min(w["aliquot_ml"], rate * d["filter_time_min"]))


def check_s5(w, d, look):
    look("vacuum gauge during filtration, kPa below ambient", w["vacuum_kpa"] + w["gauge_off_kpa"], 50.0, 75.0)
    look("filtrate level against the flask graduations, ml", w["passed_ml"], 235.0, 265.0)


def act_s6(w, d):
    through_filter = min(1.0, max(0.0, 1.0 - w["seat_gap_frac"]))
    off_walls = min(1.0, max(0.0, 1.0 - w["wall_loss_frac"]))
    d["solids_ml"] = max(0.0, w["passed_ml"]) * max(0.0, w["suspension_ratio"]) * through_filter * off_walls
    w["rinse_ml"] = d["set_rinse_ml"]
    w["wet_water_mg"] = 400.0 + 5.0 * min(65.0, max(0.0, 65.0 - w["vacuum_kpa"]))


def check_s6(w, d, look):
    look("rinse water used, read from the small cylinder, ml", w["rinse_ml"], 20.0, 40.0, stops=False)


def act_s7(w, d):
    d["salt_left_mg"] = max(0.0, w["salt_hold_mg"]) * math.exp(-max(0.0, w["rinse_ml"]) / 8.0)
    w["oven_c"] = min(250.0, max(22.0, d["set_oven_c"] + w["oven_off_c"]))
    w["dry_min"] = d["set_dry_min"]


def check_s7(w, d, look):
    look("oven display at loading, C", w["oven_c"] - w["oven_off_c"], 101.0, 107.0)


def act_s8(w, d):
    speed = 0.15 * min(3.0, max(0.0, (w["oven_c"] - 20.0) / 84.0))
    d["water_left_mg"] = max(0.0, w["wet_water_mg"]) * math.exp(-speed * max(0.0, w["dry_min"]))
    d["burned_frac"] = min(0.6, max(0.0, (w["oven_c"] - 150.0) / 250.0))
    d["taken_out_c"] = w["oven_c"]
    w["cool_min"] = d["set_cool_min"]


def check_s8(w, d, look):
    look("oven display at unloading, C", w["oven_c"] - w["oven_off_c"], 101.0, 107.0)
    look("thermometer standing in the oven, written in the oven log, C", w["oven_c"] + w["oven_thermometer_off_c"], 101.0, 107.0, stops=False)
    look("oven timer at unloading, min", w["dry_min"], 50.0, 90.0)
    look("humidity card in the desiccator, percent RH", w["desiccator_rh"] + w["card_off_rh"], 0.0, 30.0)


def act_s9(w, d):
    cooled = max(0.0, w["cool_min"])
    w["filter_c"] = min(250.0, max(5.0, 22.0 + (d["taken_out_c"] - 22.0) * math.exp(-cooled / 8.0)))
    d["desiccator_water_mg"] = 0.015 * max(0.0, w["desiccator_rh"]) * (1.0 - math.exp(-cooled / 10.0))


def check_s9(w, d, look):
    look("time in the desiccator from the bench timer, min", w["cool_min"], 30.0, 90.0)
    look("balance display with empty pan before the final weighing, mg", w["balance_zero_mg"], -0.2, 0.2)
    look("balance display with 200 mg check weight before the final weighing, mg", (d["check_weight_mg"] + w["check_weight_err_mg"]) * w["balance_span"] + w["balance_zero_mg"], 199.5, 200.5)
    look("change of the balance display over 30 s with the filter on the pan, mg", 0.01 * (w["filter_c"] - 22.0) * w["balance_span"], -0.3, 0.3)


def result(w, d, effect):
    suspended_mg_per_l = 20.0 + 200.0 * effect
    solids = suspended_mg_per_l / 1000.0 * d["solids_ml"] * (1.0 - d["burned_frac"])
    fibre = max(0.0, w["filter_fibre_mg"] - w["loose_fibre_mg"])
    picked_up = 2.0 * max(0.0, w["room_rh"]) / 100.0 * (1.0 - math.exp(-max(0.0, w["final_open_min"]) / 3.0))
    water = d["water_left_mg"] + d["desiccator_water_mg"] + picked_up
    on_pan = max(0.0, fibre + solids + d["salt_left_mg"] + water - w["handling_loss_mg"])
    warm_air_lift = 0.05 * (w["filter_c"] - 22.0)
    final_mg = (on_pan - warm_air_lift) * w["balance_span"] + w["balance_zero_mg"] + w["final_static_mg"]
    return (final_mg - d["tare_mg"]) * 1000.0 / max(1.0, d["entered_ml"])


FLAT = 100.0
