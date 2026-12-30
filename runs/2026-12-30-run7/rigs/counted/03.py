NAME = "Automated -80 C tube store"
SUMMARY = "Plasma from treated and control groups is put in 2D-barcoded tubes, held for 90 days in an automated -80 C store, then picked by barcode, thawed and measured by plate immunoassay. The result is the mean marker level in the treated tubes minus that in the control tubes, in ng/ml."
STEPS = [
    {"id": "s1", "does": "Dispense 0.5 ml of plasma into each of 40 barcoded tubes, cap them, scan the rack and link each code to its sample"},
    {"id": "s2", "does": "Confirm the store is holding its -80 C set point before loading"},
    {"id": "s3", "does": "Carry the rack to the store and load it through the airlock onto its shelf"},
    {"id": "s4", "does": "Hold the tubes in the store for 90 days with temperature logging"},
    {"id": "s5", "does": "Have the robot pick the 40 requested tubes into an output rack in the -20 C picking chamber, scanning each code"},
    {"id": "s6", "does": "Deliver the output rack through the hatch and carry it to the bench"},
    {"id": "s7", "does": "Thaw the tubes in a 22 C water bath for 15 minutes and mix them"},
    {"id": "s8", "does": "Load samples, standard, blank and control onto the assay plate, read it and calculate the group difference"}
]


def start():
    w = {
        "dispenser_off_ml": 0.0,
        "fill_ml": 0.0,
        "cap_gap_mm": 0.0,
        "link_swap_frac": 0.0,
        "store_probe_off_c": 0.0,
        "monitor_off_c": 0.0,
        "store_c": -80.0,
        "bench_min": 0.0,
        "load_min": 0.0,
        "rack_seat_off_mm": 0.0,
        "hold_days": 0.0,
        "warm_hours": 0.0,
        "shelf_off_c": 0.0,
        "pick_probe_off_c": 0.0,
        "pick_chamber_c": -20.0,
        "pick_min": 0.0,
        "robot_off_mm": 0.0,
        "right_tubes": 0.0,
        "hatch_min": 0.0,
        "walk_min": 0.0,
        "bath_probe_off_c": 0.0,
        "bath_c": 22.0,
        "thaw_min": 0.0,
        "mixed_frac": 0.0,
        "sample_well_ul": 0.0,
        "standard_rel": 1.0,
        "reader_gain": 1.0,
        "reader_dark_od": 0.05
    }
    d = {
        "set_fill_ml": 0.5,
        "tubes_expected": 40.0,
        "codes_decoded": 0.0,
        "store_set_c": -80.0,
        "bench_plan_min": 20.0,
        "load_plan_min": 3.0,
        "hold_plan_days": 90.0,
        "pick_set_c": -20.0,
        "pick_plan_min": 10.0,
        "hatch_plan_min": 1.0,
        "walk_plan_min": 3.0,
        "bath_set_c": 22.0,
        "thaw_set_min": 15.0,
        "well_set_ul": 50.0,
        "standard_label_ng_ml": 20.0,
        "blank_od": 0.0,
        "standard_od": 0.0
    }
    return w, d


OWNS = {
    "s1": ["dispenser_off_ml", "fill_ml", "cap_gap_mm", "link_swap_frac"],
    "s2": ["store_probe_off_c", "monitor_off_c", "store_c"],
    "s3": ["bench_min", "load_min", "rack_seat_off_mm"],
    "s4": ["hold_days", "warm_hours", "shelf_off_c"],
    "s5": ["pick_probe_off_c", "pick_chamber_c", "pick_min", "robot_off_mm", "right_tubes"],
    "s6": ["hatch_min", "walk_min"],
    "s7": ["bath_probe_off_c", "bath_c", "thaw_min", "mixed_frac"],
    "s8": ["sample_well_ul", "standard_rel", "reader_gain", "reader_dark_od"]
}

TYPICAL = {
    "dispenser_off_ml": 0.01,
    "fill_ml": 0.01,
    "cap_gap_mm": 0.05,
    "link_swap_frac": 0.01,
    "store_probe_off_c": 1.0,
    "monitor_off_c": 1.0,
    "store_c": 2.0,
    "bench_min": 5.0,
    "load_min": 1.0,
    "rack_seat_off_mm": 0.5,
    "hold_days": 1.0,
    "warm_hours": 0.5,
    "shelf_off_c": 2.0,
    "pick_probe_off_c": 1.0,
    "pick_chamber_c": 2.0,
    "pick_min": 2.0,
    "robot_off_mm": 0.3,
    "right_tubes": 0.5,
    "hatch_min": 0.5,
    "walk_min": 1.0,
    "bath_probe_off_c": 0.5,
    "bath_c": 0.5,
    "thaw_min": 1.0,
    "mixed_frac": 0.03,
    "sample_well_ul": 1.0,
    "standard_rel": 0.03,
    "reader_gain": 0.02,
    "reader_dark_od": 0.005
}

DRIFTS = ["monitor_off_c", "store_c", "shelf_off_c", "pick_chamber_c", "bath_c", "reader_gain", "reader_dark_od"]


def act_s1(w, d):
    w["fill_ml"] = max(0.0, d["set_fill_ml"] + w["dispenser_off_ml"])
    d["codes_decoded"] = d["tubes_expected"]


def check_s1(w, d, look):
    look("dispensed volume from plunger travel, ml", d["set_fill_ml"], 0.48, 0.52, stops=False)
    look("tube codes decoded by the rack scanner", d["codes_decoded"], 40.0, 40.0)
    look("liquid level judged by eye against a filled example tube, ml", w["fill_ml"], 0.35, 0.65)


def act_s2(w, d):
    w["store_c"] = d["store_set_c"] - w["store_probe_off_c"]


def check_s2(w, d, look):
    look("store controller display, C", w["store_c"] + w["store_probe_off_c"], -85.0, -75.0)
    look("independent monitoring probe, C", w["store_c"] + w["monitor_off_c"], -90.0, -65.0)


def act_s3(w, d):
    w["bench_min"] = d["bench_plan_min"]
    w["load_min"] = d["load_plan_min"]


def check_s3(w, d, look):
    look("airlock time from software log, min", w["load_min"], 0.0, 10.0)
    look("cap height over the rack at the light beam, mm", w["cap_gap_mm"], -1.0, 2.0)
    look("rack seated switch, 1 is closed", 1.0 if abs(w["rack_seat_off_mm"]) < 3.0 else 0.0, 1.0, 1.0)


def act_s4(w, d):
    w["hold_days"] = d["hold_plan_days"]


def check_s4(w, d, look):
    warm = max(0.0, w["warm_hours"])
    peak = 22.0 + (w["store_c"] - 22.0) * math.exp(-min(700.0, warm / 30.0))
    look("store controller display at end of hold, C", w["store_c"] + w["store_probe_off_c"], -85.0, -75.0)
    look("highest logged temperature on the independent probe, C", peak + w["monitor_off_c"], -90.0, -65.0)
    look("days in store from the inventory record", w["hold_days"], 80.0, 100.0, stops=False)


def act_s5(w, d):
    w["pick_chamber_c"] = d["pick_set_c"] - w["pick_probe_off_c"]
    w["pick_min"] = d["pick_plan_min"]
    miss = abs(w["rack_seat_off_mm"] + w["robot_off_mm"])
    frac = max(0.0, min(1.0, 1.0 - (miss - 3.0) / 3.0))
    w["right_tubes"] = d["tubes_expected"] * frac


def check_s5(w, d, look):
    look("picking chamber display, C", w["pick_chamber_c"] + w["pick_probe_off_c"], -25.0, -15.0)
    look("robot position error at the home flag, mm", w["robot_off_mm"], -1.5, 1.5)
    look("picked tube codes that match the pick list", w["right_tubes"], 39.5, 40.5)
    look("pick job time from software log, min", w["pick_min"], 0.0, 30.0, stops=False)


def act_s6(w, d):
    w["hatch_min"] = d["hatch_plan_min"]
    w["walk_min"] = d["walk_plan_min"]


def check_s6(w, d, look):
    look("time rack stood in the open hatch from door sensor, min", w["hatch_min"], 0.0, 5.0)


def act_s7(w, d):
    w["bath_c"] = d["bath_set_c"] - w["bath_probe_off_c"]
    w["thaw_min"] = d["thaw_set_min"]
    w["mixed_frac"] = 1.0


def check_s7(w, d, look):
    melted = max(0.0, w["thaw_min"]) * max(0.0, w["bath_c"]) / 220.0
    look("water bath display, C", w["bath_c"] + w["bath_probe_off_c"], 20.0, 24.0)
    look("ice left in the tubes judged by eye, fraction", max(0.0, 1.0 - melted), 0.0, 0.1)


def act_s8(w, d):
    w["sample_well_ul"] = d["well_set_ul"]
    d["blank_od"] = max(0.0, min(4.0, w["reader_dark_od"]))
    true_standard = max(0.0, d["standard_label_ng_ml"] * w["standard_rel"])
    d["standard_od"] = max(0.0, min(4.0, w["reader_dark_od"] + 0.1 * w["reader_gain"] * true_standard))


def check_s8(w, d, look):
    span = d["standard_od"] - d["blank_od"]
    control_od = max(0.0, min(4.0, w["reader_dark_od"] + 0.1 * w["reader_gain"] * 15.0))
    if span > 0.001:
        control = (control_od - d["blank_od"]) / span * d["standard_label_ng_ml"]
    else:
        control = 0.0
    look("blank well absorbance", d["blank_od"], 0.0, 0.15)
    look("top standard absorbance", d["standard_od"], 1.4, 2.8)
    look("control sample on the plate, ng/ml", control, 12.0, 18.0)


def result(w, d, effect):
    def clamp(x, low, high):
        return max(low, min(high, x))

    def loss(temp_c, hours):
        t = clamp(temp_c, -200.0, 100.0)
        rate = 0.04 * math.exp(math.log(3.0) * (t - 22.0) / 10.0)
        return min(700.0, rate * clamp(hours, 0.0, 1.0e9))

    def warmed(from_c, to_c, minutes):
        return to_c + (from_c - to_c) * math.exp(-min(700.0, max(0.0, minutes) / 15.0))

    shelf_c = w["store_c"] + w["shelf_off_c"]
    warm_hours = max(0.0, w["warm_hours"])
    peak_c = 22.0 + (shelf_c - 22.0) * math.exp(-min(700.0, warm_hours / 30.0))
    picked_c = warmed(shelf_c, w["pick_chamber_c"], w["pick_min"])
    out_min = max(0.0, w["hatch_min"]) + max(0.0, w["walk_min"])
    bench_c = warmed(picked_c, 22.0, out_min)

    total = loss(22.0, (max(0.0, w["bench_min"]) + max(0.0, w["load_min"])) / 60.0)
    total += loss(shelf_c, w["hold_days"] * 24.0)
    total += loss(peak_c, warm_hours)
    total += loss(picked_c, w["pick_min"] / 60.0)
    total += loss(bench_c, out_min / 60.0)
    total += loss(w["bath_c"], w["thaw_min"] / 60.0)
    intact = math.exp(-min(700.0, total))
    intact *= 1.0 - 0.3 * clamp((peak_c + 10.0) / 8.0, 0.0, 1.0)

    fill = max(0.0, w["fill_ml"])
    dried = max(0.0, w["cap_gap_mm"]) * 0.0005 * max(0.0, w["hold_days"])
    left = max(0.0, fill - dried)
    concentrated = clamp(fill / left, 1.0, 2.0) if left > 0.000001 else 1.0
    enough = clamp((left - 0.05) / 0.1, 0.0, 1.0)
    melted = clamp(max(0.0, w["thaw_min"]) * max(0.0, w["bath_c"]) / 220.0, 0.0, 1.0)
    drawn = 0.4 + 0.6 * clamp(w["mixed_frac"], 0.0, 1.0)
    well = clamp(w["sample_well_ul"] / 50.0, 0.0, 10.0)
    carried = intact * concentrated * enough * melted * drawn * well

    swapped = clamp(w["link_swap_frac"], 0.0, 1.0)
    right = clamp(w["right_tubes"] / max(1.0, d["tubes_expected"]), 0.0, 1.0)
    rise = 10.0 * effect
    middle = 10.0 + rise / 2.0
    half = rise / 2.0 * (1.0 - 2.0 * swapped) * right
    span = d["standard_od"] - d["blank_od"]
    if span <= 0.001:
        return 0.0
    levels = []
    for level in (middle + half, middle - half):
        od = clamp(w["reader_dark_od"] + 0.1 * w["reader_gain"] * level * carried, 0.0, 4.0)
        levels.append((od - d["blank_od"]) / span * d["standard_label_ng_ml"])
    return levels[0] - levels[1]


FLAT = 5.0
