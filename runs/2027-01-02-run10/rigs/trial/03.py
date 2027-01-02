NAME = "Automated tube labelling and sorting line"
SUMMARY = "Blood tubes from treated and control subjects are labelled, scanned and sorted into group racks, held on a cooled deck, then sampled and read by a colour assay. The result is the mean marker concentration of the tubes sorted as treated minus that of the tubes sorted as control, in ng/ml."
STEPS = [
    {"id": "s1", "does": "Load 96 filled tubes into the input rack in worklist order and import the worklist"},
    {"id": "s2", "does": "Heat the thermal transfer printhead and print the barcode labels"},
    {"id": "s3", "does": "Set the compressed air and press one label onto each tube"},
    {"id": "s4", "does": "Spin each tube in front of the barcode scanner and compare the code with the worklist"},
    {"id": "s5", "does": "Pick up each tube and sort it into the treated or control output rack"},
    {"id": "s6", "does": "Hold the sorted racks on the cooled deck until the assay is ready"},
    {"id": "s7", "does": "End the hold, invert the tubes and pipette an aliquot of each into the assay plate"},
    {"id": "s8", "does": "Zero the plate photometer, read the plate and report treated minus control"},
]


def start():
    w = {
        "tube_shift_pos": 0.0,
        "hand_swapped_frac": 0.0,
        "tubes_loaded": 0.0,
        "sample_ml": 0.0,
        "printhead_c": 22.0,
        "printhead_sensor_off_c": 0.0,
        "label_feed_off_mm": 0.0,
        "dead_dots_frac": 0.0,
        "print_contrast": 0.0,
        "label_skew_deg": 0.0,
        "label_lag_tubes": 0.0,
        "line_bar": 0.0,
        "gauge_off_bar": 0.0,
        "label_adhesion_frac": 0.0,
        "scan_focus_off_mm": 0.0,
        "scanner_window_clear_frac": 0.95,
        "tube_turns": 0.0,
        "gripper_x_off_mm": 0.0,
        "sort_lag_tubes": 0.0,
        "racks_swapped_frac": 0.0,
        "deck_c": 21.0,
        "deck_sensor_off_c": 0.0,
        "treated_bay_extra_c": 0.0,
        "hold_h": 0.0,
        "pipette_off_ul": 0.0,
        "aliquot_ul": 0.0,
        "mix_turns": 0.0,
        "lamp_rel": 1.0,
        "blank_au": 0.05,
        "colour_yield_rel": 1.0,
        "stray_light_frac": 0.0001,
    }
    d = {
        "worklist_tubes": 96.0,
        "fill_ml": 2.0,
        "set_printhead_c": 150.0,
        "set_bar": 5.0,
        "set_tube_turns": 1.5,
        "decoded_frac": 0.0,
        "symbol_contrast": 0.0,
        "placed_frac": 0.0,
        "set_deck_c": 4.0,
        "set_hold_h": 2.0,
        "treated_kept_frac": 0.0,
        "control_kept_frac": 0.0,
        "set_aliquot_ul": 50.0,
        "set_mix_turns": 8.0,
        "stored_i0": 1.0,
        "stored_blank_au": 0.0,
        "stored_slope": 0.03,
    }
    return w, d


OWNS = {
    "s1": ["tube_shift_pos", "hand_swapped_frac", "tubes_loaded", "sample_ml"],
    "s2": ["printhead_c", "printhead_sensor_off_c", "label_feed_off_mm", "dead_dots_frac", "print_contrast"],
    "s3": ["label_skew_deg", "label_lag_tubes", "line_bar", "gauge_off_bar", "label_adhesion_frac"],
    "s4": ["scan_focus_off_mm", "scanner_window_clear_frac", "tube_turns"],
    "s5": ["gripper_x_off_mm", "sort_lag_tubes", "racks_swapped_frac"],
    "s6": ["deck_c", "deck_sensor_off_c", "treated_bay_extra_c", "hold_h"],
    "s7": ["pipette_off_ul", "aliquot_ul", "mix_turns"],
    "s8": ["lamp_rel", "blank_au", "colour_yield_rel", "stray_light_frac"],
}

TYPICAL = {
    "tube_shift_pos": 1.0,
    "hand_swapped_frac": 0.02,
    "tubes_loaded": 1.0,
    "sample_ml": 0.1,
    "printhead_c": 3.0,
    "printhead_sensor_off_c": 3.0,
    "label_feed_off_mm": 0.3,
    "dead_dots_frac": 0.005,
    "print_contrast": 0.03,
    "label_skew_deg": 1.0,
    "label_lag_tubes": 1.0,
    "line_bar": 0.1,
    "gauge_off_bar": 0.1,
    "label_adhesion_frac": 0.03,
    "scan_focus_off_mm": 2.0,
    "scanner_window_clear_frac": 0.03,
    "tube_turns": 0.1,
    "gripper_x_off_mm": 0.3,
    "sort_lag_tubes": 1.0,
    "racks_swapped_frac": 0.05,
    "deck_c": 0.5,
    "deck_sensor_off_c": 0.5,
    "treated_bay_extra_c": 0.5,
    "hold_h": 0.2,
    "pipette_off_ul": 0.7,
    "aliquot_ul": 0.7,
    "mix_turns": 1.0,
    "lamp_rel": 0.01,
    "blank_au": 0.005,
    "colour_yield_rel": 0.03,
    "stray_light_frac": 0.0001,
}

DRIFTS = [
    "printhead_c",
    "print_contrast",
    "line_bar",
    "label_adhesion_frac",
    "scanner_window_clear_frac",
    "deck_c",
    "treated_bay_extra_c",
    "hold_h",
    "lamp_rel",
]

LIMITS = {
    "tube_shift_pos": [-95.0, 95.0],
    "hand_swapped_frac": [0.0, 1.0],
    "tubes_loaded": [0.0, 96.0],
    "sample_ml": [0.0, 5.0],
    "printhead_c": [15.0, 300.0],
    "printhead_sensor_off_c": [-100.0, 100.0],
    "label_feed_off_mm": [-25.0, 25.0],
    "dead_dots_frac": [0.0, 1.0],
    "print_contrast": [0.0, 1.0],
    "label_skew_deg": [-90.0, 90.0],
    "label_lag_tubes": [-95.0, 95.0],
    "line_bar": [0.0, 8.0],
    "gauge_off_bar": [-3.0, 3.0],
    "label_adhesion_frac": [0.0, 1.0],
    "scan_focus_off_mm": [-100.0, 100.0],
    "scanner_window_clear_frac": [0.0, 1.0],
    "tube_turns": [0.0, 10.0],
    "gripper_x_off_mm": [-50.0, 50.0],
    "sort_lag_tubes": [-95.0, 95.0],
    "racks_swapped_frac": [0.0, 1.0],
    "deck_c": [-5.0, 40.0],
    "deck_sensor_off_c": [-20.0, 20.0],
    "treated_bay_extra_c": [-15.0, 30.0],
    "hold_h": [0.0, 72.0],
    "pipette_off_ul": [-50.0, 50.0],
    "aliquot_ul": [0.0, 200.0],
    "mix_turns": [0.0, 50.0],
    "lamp_rel": [0.0, 2.0],
    "blank_au": [0.0, 3.0],
    "colour_yield_rel": [0.0, 3.0],
    "stray_light_frac": [0.0, 1.0],
}


def act_s1(w, d):
    w["tubes_loaded"] = d["worklist_tubes"]
    w["sample_ml"] = d["fill_ml"]


def check_s1(w, d, look):
    look("input rack photocell, tubes present", w["tubes_loaded"], 95.5, 96.5)
    look("fill level against the tube mark, ml", w["sample_ml"], 1.5, 2.5)


def act_s2(w, d):
    w["printhead_c"] = min(300.0, max(15.0, d["set_printhead_c"] - w["printhead_sensor_off_c"]))
    gap = min(1000.0, abs(w["printhead_c"] - 150.0))
    w["print_contrast"] = 0.9 * math.exp(-((gap / 40.0) ** 2))


def check_s2(w, d, look):
    look("printhead thermistor, C", w["printhead_c"] + w["printhead_sensor_off_c"], 140.0, 160.0)


def act_s3(w, d):
    w["line_bar"] = min(8.0, max(0.0, d["set_bar"] - w["gauge_off_bar"]))
    w["label_adhesion_frac"] = 1.0 - math.exp(-1.5 * w["line_bar"])


def check_s3(w, d, look):
    look("air line gauge at labelling, bar", w["line_bar"] + w["gauge_off_bar"], 4.5, 5.5)


def act_s4(w, d):
    w["tube_turns"] = d["set_tube_turns"]
    clear = min(1.0, max(0.0, w["scanner_window_clear_frac"]))
    d["symbol_contrast"] = min(1.0, max(0.0, w["print_contrast"])) * clear
    seen = 1.0 / (1.0 + math.exp(-30.0 * (d["symbol_contrast"] - 0.35)))
    focus = 1.0 / (1.0 + (min(1000.0, abs(w["scan_focus_off_mm"])) / 30.0) ** 6)
    square = 1.0 / (1.0 + (min(1000.0, abs(w["label_skew_deg"])) / 15.0) ** 6)
    whole = 1.0 / (1.0 + (min(1000.0, abs(w["label_feed_off_mm"])) / 3.0) ** 6)
    bars = 1.0 / (1.0 + (min(1.0, max(0.0, w["dead_dots_frac"])) / 0.1) ** 4)
    facing = min(1.0, max(0.0, w["tube_turns"]))
    stuck = min(1.0, max(0.0, w["label_adhesion_frac"]))
    flat_label = 1.0 / (1.0 + math.exp(-25.0 * (stuck - 0.5)))
    d["decoded_frac"] = seen * focus * square * whole * bars * facing * flat_label


def check_s4(w, d, look):
    look("barcodes decoded, percent of tubes", 100.0 * d["decoded_frac"], 97.0, 100.0)
    look("scanner symbol contrast, percent", 100.0 * d["symbol_contrast"], 55.0, 100.0, stops=False)
    look("decoded codes not matching the worklist position, percent", 100.0 * d["decoded_frac"] * min(1.0, abs(w["label_lag_tubes"])), 0.0, 0.5)


def act_s5(w, d):
    bar = min(20.0, max(0.0, w["line_bar"]))
    grip = 1.0 / (1.0 + math.exp(-5.0 * (bar - 2.5)))
    aim = 1.0 / (1.0 + (min(1000.0, abs(w["gripper_x_off_mm"])) / 4.0) ** 8)
    stuck = min(1.0, max(0.0, w["label_adhesion_frac"]))
    free = 1.0 / (1.0 + math.exp(-25.0 * (stuck - 0.5)))
    d["placed_frac"] = grip * aim * free


def check_s5(w, d, look):
    look("output rack photocells, tubes counted", w["tubes_loaded"] * d["decoded_frac"] * d["placed_frac"], 92.5, 96.5)
    look("air line gauge at sorting, bar", w["line_bar"] + w["gauge_off_bar"], 4.5, 5.5)


def act_s6(w, d):
    w["deck_c"] = min(40.0, max(-5.0, d["set_deck_c"] - w["deck_sensor_off_c"]))
    w["hold_h"] = d["set_hold_h"]


def check_s6(w, d, look):
    look("cooled deck display at the start of the hold, C", w["deck_c"] + w["deck_sensor_off_c"], 2.0, 8.0)


def act_s7(w, d):
    hours = min(1000.0, max(0.0, w["hold_h"]))
    control_c = min(100.0, max(-50.0, w["deck_c"]))
    treated_c = min(100.0, max(-50.0, w["deck_c"] + w["treated_bay_extra_c"]))
    d["control_kept_frac"] = math.exp(-0.02 * 2.0 ** ((control_c - 4.0) / 10.0) * hours)
    d["treated_kept_frac"] = math.exp(-0.02 * 2.0 ** ((treated_c - 4.0) / 10.0) * hours)
    w["mix_turns"] = d["set_mix_turns"]
    reachable_ul = max(0.0, w["sample_ml"] - 0.3) * 1000.0
    w["aliquot_ul"] = min(200.0, reachable_ul, max(0.0, d["set_aliquot_ul"] + w["pipette_off_ul"]))


def check_s7(w, d, look):
    look("deck temperature log over the hold, C", w["deck_c"] + w["deck_sensor_off_c"], 2.0, 8.0)
    look("hold time from the sorter and pipettor timestamps, h", w["hold_h"], 0.0, 4.0, stops=False)
    plunger_ul = max(1.0, d["set_aliquot_ul"] + w["pipette_off_ul"])
    look("aspiration pressure trace, percent of a full liquid draw", 100.0 * min(2.0, max(0.0, w["aliquot_ul"] / plunger_ul)), 80.0, 120.0)


def act_s8(w, d):
    lamp = max(0.000001, w["lamp_rel"])
    d["stored_i0"] = lamp
    blank = min(6.0, max(0.0, w["blank_au"]))
    stray = max(0.0, w["stray_light_frac"])
    d["stored_blank_au"] = min(4.0, -math.log10(10.0 ** (-blank) + stray))


def check_s8(w, d, look):
    look("photometer lamp energy, relative", w["lamp_rel"], 0.7, 1.3)
    look("blank well absorbance, AU", d["stored_blank_au"], 0.0, 0.12)
    lamp = max(0.000001, w["lamp_rel"])
    stray = max(0.0, w["stray_light_frac"])
    qc_ul = max(0.0, d["set_aliquot_ul"] + w["pipette_off_ul"])
    true_au = w["blank_au"] + 0.03 * w["colour_yield_rel"] * 30.0 * qc_ul / 50.0
    light = lamp * (10.0 ** (-min(6.0, max(0.0, true_au))) + stray)
    read_au = min(4.0, -math.log10(max(1e-12, light / max(0.000001, d["stored_i0"]))))
    look("quality control sample, ng/ml", (read_au - d["stored_blank_au"]) / d["stored_slope"], 25.5, 34.5)


def result(w, d, effect):
    if w["tubes_loaded"] * d["decoded_frac"] < 2.0:
        return 0.0
    wrong = 0.0
    for key in ("tube_shift_pos", "label_lag_tubes", "sort_lag_tubes"):
        place = abs(w[key]) % 8.0
        part = min(place, 8.0 - place) / 4.0
        wrong = wrong * (1.0 - part) + part * (1.0 - wrong)
    for key in ("hand_swapped_frac", "racks_swapped_frac"):
        part = min(1.0, max(0.0, w[key]))
        wrong = wrong * (1.0 - part) + part * (1.0 - wrong)
    evenness = 1.0 - 0.4 * math.exp(-max(0.0, w["mix_turns"]) / 1.5)
    lamp = max(0.000001, w["lamp_rel"])
    stray = max(0.0, w["stray_light_frac"])
    low_marker = 20.0
    high_marker = 20.0 + 20.0 * effect
    means = []
    for high_share, kept in ((1.0 - wrong, d["treated_kept_frac"]), (wrong, d["control_kept_frac"])):
        total = 0.0
        for share, marker in ((high_share, high_marker), (1.0 - high_share, low_marker)):
            in_well = marker * kept * evenness * max(0.0, w["aliquot_ul"]) / 50.0
            true_au = w["blank_au"] + 0.03 * w["colour_yield_rel"] * in_well
            light = lamp * (10.0 ** (-min(6.0, max(0.0, true_au))) + stray)
            read_au = min(4.0, -math.log10(max(1e-12, light / max(0.000001, d["stored_i0"]))))
            total += share * (read_au - d["stored_blank_au"]) / d["stored_slope"]
        means.append(total * d["placed_frac"])
    return means[0] - means[1]


FLAT = 10.0
