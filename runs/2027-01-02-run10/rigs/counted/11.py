NAME = "Barcode-scanned freezer pull"
SUMMARY = "Sixteen plasma aliquots, eight treated and eight control, are located from an inventory list, pulled from a -80 C freezer, and checked with a handheld barcode scanner. They are thawed on wet ice and run in a colorimetric plate assay beside a blank and a standard. The result is the treated mean minus the control mean of the marker, in ng/ml."

STEPS = [
    {"id": "s1", "does": "Export the pick list of 16 aliquots from the inventory database and load it on the handheld scanner"},
    {"id": "s2", "does": "Read the freezer display and monitoring log, open the door and find the rack"},
    {"id": "s3", "does": "Pull the box, scan its label and carry it to a dry ice tray"},
    {"id": "s4", "does": "Pick the tubes by listed position and scan each barcode against the list"},
    {"id": "s5", "does": "Move the picked tubes to wet ice and start a 45 minute thaw"},
    {"id": "s6", "does": "End the thaw, mix and spin the tubes, and pipette 50 ul of each into the assay plate"},
    {"id": "s7", "does": "Add the standard and the colour reagent and start a 30 minute development"},
    {"id": "s8", "does": "End the development, read absorbance and report treated minus control"}
]


def start():
    w = {
        "rows_lost": 0.0,
        "db_position_wrong_frac": 0.0,
        "label_swap_frac": 0.0,
        "prior_thaws": 0.0,
        "freezer_c": -80.0,
        "freezer_probe_off_c": 0.0,
        "monitor_probe_off_c": 0.0,
        "past_warm_h": 0.0,
        "door_open_min": 0.0,
        "carry_min": 0.0,
        "room_c": 21.0,
        "dry_ice_kg": 0.0,
        "ice_contact_frac": 0.0,
        "wrong_box_frac": 0.0,
        "tubes_picked": 0.0,
        "wrong_position_frac": 0.0,
        "frosted_code_frac": 0.05,
        "code_contrast": 0.7,
        "scanner_light_frac": 1.0,
        "pick_min": 0.0,
        "bath_c": 2.0,
        "thermometer_off_c": 0.0,
        "thaw_min": 0.0,
        "mix_frac": 0.0,
        "sample_ul": 0.0,
        "well_swap_frac": 0.0,
        "develop_min": 0.0,
        "plate_c": 21.0,
        "standard_strength_frac": 1.0,
        "reagent_ul": 0.0,
        "reader_gain": 1.0,
        "background_od": 0.05,
        "side_od": 0.0
    }
    d = {
        "listed_tubes": 16.0,
        "freezer_set_c": -80.0,
        "door_plan_min": 1.5,
        "carry_plan_min": 1.0,
        "dry_ice_plan_kg": 3.0,
        "contact_plan_frac": 0.9,
        "pick_plan_min": 8.0,
        "bath_plan_c": 2.0,
        "thaw_set_min": 45.0,
        "sample_set_ul": 50.0,
        "develop_set_min": 30.0,
        "reagent_set_ul": 100.0,
        "standard_entered_ng_ml": 50.0,
        "rack_c": -80.0,
        "carried_c": -80.0,
        "kept_before_thaw": 1.0,
        "kept_in_thaw": 1.0,
        "liquid_factor": 1.0,
        "developed": 0.0
    }
    return w, d


OWNS = {
    "s1": ["rows_lost", "db_position_wrong_frac", "label_swap_frac", "prior_thaws"],
    "s2": ["freezer_c", "freezer_probe_off_c", "monitor_probe_off_c", "past_warm_h", "door_open_min"],
    "s3": ["carry_min", "room_c", "dry_ice_kg", "ice_contact_frac", "wrong_box_frac"],
    "s4": ["tubes_picked", "wrong_position_frac", "frosted_code_frac", "code_contrast", "scanner_light_frac", "pick_min"],
    "s5": ["bath_c", "thermometer_off_c", "thaw_min"],
    "s6": ["mix_frac", "sample_ul", "well_swap_frac"],
    "s7": ["develop_min", "plate_c", "standard_strength_frac", "reagent_ul"],
    "s8": ["reader_gain", "background_od", "side_od"]
}

TYPICAL = {
    "rows_lost": 1.0,
    "db_position_wrong_frac": 0.02,
    "label_swap_frac": 0.02,
    "prior_thaws": 1.0,
    "freezer_c": 2.0,
    "freezer_probe_off_c": 1.5,
    "monitor_probe_off_c": 1.0,
    "past_warm_h": 1.0,
    "door_open_min": 1.0,
    "carry_min": 1.0,
    "room_c": 1.5,
    "dry_ice_kg": 0.5,
    "ice_contact_frac": 0.1,
    "wrong_box_frac": 0.02,
    "tubes_picked": 1.0,
    "wrong_position_frac": 0.03,
    "frosted_code_frac": 0.05,
    "code_contrast": 0.05,
    "scanner_light_frac": 0.05,
    "pick_min": 2.0,
    "bath_c": 1.0,
    "thermometer_off_c": 0.5,
    "thaw_min": 3.0,
    "mix_frac": 0.05,
    "sample_ul": 1.0,
    "well_swap_frac": 0.02,
    "develop_min": 1.0,
    "plate_c": 1.0,
    "standard_strength_frac": 0.04,
    "reagent_ul": 2.0,
    "reader_gain": 0.02,
    "background_od": 0.01,
    "side_od": 0.01
}

DRIFTS = ["freezer_c", "room_c", "dry_ice_kg", "ice_contact_frac", "bath_c", "plate_c"]

LIMITS = {
    "rows_lost": [0.0, 16.0],
    "db_position_wrong_frac": [0.0, 1.0],
    "label_swap_frac": [0.0, 1.0],
    "prior_thaws": [0.0, 20.0],
    "freezer_c": [-90.0, 35.0],
    "freezer_probe_off_c": [-30.0, 30.0],
    "monitor_probe_off_c": [-30.0, 30.0],
    "past_warm_h": [0.0, 5000.0],
    "door_open_min": [0.0, 240.0],
    "carry_min": [0.0, 240.0],
    "room_c": [10.0, 40.0],
    "dry_ice_kg": [0.0, 10.0],
    "ice_contact_frac": [0.0, 1.0],
    "wrong_box_frac": [0.0, 1.0],
    "tubes_picked": [0.0, 81.0],
    "wrong_position_frac": [0.0, 1.0],
    "frosted_code_frac": [0.0, 1.0],
    "code_contrast": [0.0, 1.0],
    "scanner_light_frac": [0.0, 1.2],
    "pick_min": [0.0, 480.0],
    "bath_c": [-20.0, 40.0],
    "thermometer_off_c": [-10.0, 10.0],
    "thaw_min": [0.0, 1440.0],
    "mix_frac": [0.0, 1.0],
    "sample_ul": [0.0, 200.0],
    "well_swap_frac": [0.0, 1.0],
    "develop_min": [0.0, 1440.0],
    "plate_c": [4.0, 45.0],
    "standard_strength_frac": [0.0, 5.0],
    "reagent_ul": [0.0, 300.0],
    "reader_gain": [0.0, 3.0],
    "background_od": [0.0, 4.0],
    "side_od": [0.0, 4.0]
}


def act_s1(w, d):
    pass


def check_s1(w, d, look):
    look("rows loaded, scanner screen", round(d["listed_tubes"] - w["rows_lost"]), 16, 16)


def act_s2(w, d):
    w["freezer_c"] = max(-90.0, min(35.0, d["freezer_set_c"] - w["freezer_probe_off_c"]))
    w["door_open_min"] = d["door_plan_min"]


def check_s2(w, d, look):
    look("freezer door display, C", round(w["freezer_c"] + w["freezer_probe_off_c"]), -86, -70)
    look("independent monitoring probe, C", round(w["freezer_c"] + w["monitor_probe_off_c"], 1), -88.0, -68.0, stops=False)
    look("warm hours in the stored freezer log, h", round(w["past_warm_h"], 1), 0.0, 2.0, stops=False)


def act_s3(w, d):
    fade = math.exp(-max(0.0, w["door_open_min"]) / 30.0)
    d["rack_c"] = w["room_c"] + (w["freezer_c"] - w["room_c"]) * fade
    w["carry_min"] = d["carry_plan_min"]
    w["dry_ice_kg"] = d["dry_ice_plan_kg"]
    w["ice_contact_frac"] = d["contact_plan_frac"]


def check_s3(w, d, look):
    look("box label match, fraction of listed tubes", 1.0 - w["wrong_box_frac"], 0.99, 1.0)
    look("dry ice in the tray by eye, kg", round(w["dry_ice_kg"] * 2.0) / 2.0, 1.5, 6.0)


def act_s4(w, d):
    fade = math.exp(-max(0.0, w["carry_min"]) / 20.0)
    d["carried_c"] = w["room_c"] + (d["rack_c"] - w["room_c"]) * fade
    w["tubes_picked"] = max(0.0, d["listed_tubes"] - w["rows_lost"])
    w["pick_min"] = d["pick_plan_min"]


def check_s4(w, d, look):
    signal = w["code_contrast"] * w["scanner_light_frac"]
    decoded = max(0.0, min(1.0, (signal - 0.15) / 0.2)) * max(0.0, min(1.0, 1.0 - w["frosted_code_frac"]))
    right = 1.0
    for key in ("db_position_wrong_frac", "wrong_box_frac", "wrong_position_frac"):
        right *= 1.0 - max(0.0, min(1.0, w[key]))
    loaded = round(d["listed_tubes"] - w["rows_lost"])
    look("tubes scanned or typed in, count", round(w["tubes_picked"]), loaded, loaded)
    look("codes not on the list, scanner alarms", round(w["tubes_picked"] * decoded * (1.0 - right)), 0, 0)
    look("codes read on the first pass, count", round(w["tubes_picked"] * decoded), 12, 16, stops=False)


def act_s5(w, d):
    signal = w["code_contrast"] * w["scanner_light_frac"]
    decoded = max(0.0, min(1.0, (signal - 0.15) / 0.2)) * max(0.0, min(1.0, 1.0 - w["frosted_code_frac"]))
    minutes = max(0.0, w["pick_min"]) + 0.5 * max(0.0, w["tubes_picked"]) * (1.0 - decoded)
    cover = max(0.0, min(1.0, w["dry_ice_kg"])) * max(0.0, min(1.0, w["ice_contact_frac"]))
    tray_c = w["room_c"] + (-75.0 - w["room_c"]) * cover
    tube_c = tray_c + (d["carried_c"] - tray_c) * math.exp(-minutes / 5.0)
    warmest_c = max(d["carried_c"], tube_c)
    partial_thaw = max(0.0, min(1.0, (warmest_c + 10.0) / 10.0))
    rate_h = 0.02 * 2.0 ** ((max(-150.0, min(150.0, warmest_c)) - 4.0) / 10.0)
    loss = rate_h * minutes / 60.0
    loss += 0.1 * (partial_thaw + max(0.0, w["prior_thaws"]))
    loss += 0.01 * max(0.0, w["past_warm_h"])
    d["kept_before_thaw"] = math.exp(-loss)
    w["bath_c"] = d["bath_plan_c"]
    w["thaw_min"] = d["thaw_set_min"]


def check_s5(w, d, look):
    look("dry ice left after picking by eye, kg", round(w["dry_ice_kg"] * 2.0) / 2.0, 0.5, 6.0, stops=False)
    look("thermometer in the wet ice, C", round(w["bath_c"] + w["thermometer_off_c"], 1), -1.0, 6.0)


def act_s6(w, d):
    minutes = max(0.0, w["thaw_min"])
    rate_h = 0.02 * 2.0 ** ((max(-150.0, min(150.0, w["bath_c"])) - 4.0) / 10.0)
    d["kept_in_thaw"] = math.exp(-rate_h * minutes / 60.0)
    liquid = max(0.0, min(1.0, minutes * max(0.0, w["bath_c"] + 0.5) / 75.0))
    d["liquid_factor"] = (1.0 + 0.5 * (1.0 - liquid)) * min(1.0, liquid / 0.1)
    w["mix_frac"] = 1.0
    w["sample_ul"] = d["sample_set_ul"]


def check_s6(w, d, look):
    look("bench timer at the end of the thaw, min", round(w["thaw_min"]), 35, 60)
    look("sample level in the tips by eye, ul", round(w["sample_ul"] / 5.0) * 5.0, 40.0, 60.0)


def act_s7(w, d):
    w["develop_min"] = d["develop_set_min"]
    w["reagent_ul"] = d["reagent_set_ul"]


def check_s7(w, d, look):
    look("volume shown on the reagent pipette, ul", d["reagent_set_ul"], 98.0, 102.0)


def act_s8(w, d):
    speed = 2.0 ** ((max(-150.0, min(150.0, w["plate_c"])) - 21.0) / 10.0)
    progress = 1.0 - math.exp(-max(0.0, w["develop_min"]) * speed / 20.0)
    reagent = max(0.0, min(1.0, w["reagent_ul"] / 100.0))
    d["developed"] = reagent * progress / (1.0 - math.exp(-1.5))


def check_s8(w, d, look):
    blank = max(0.0, min(4.0, w["background_od"]))
    colour = 0.02 * d["standard_entered_ng_ml"] * max(0.0, w["standard_strength_frac"])
    standard = max(0.0, min(4.0, w["background_od"] + w["reader_gain"] * d["developed"] * colour))
    look("timer at the end of development, min", round(w["develop_min"]), 27, 33)
    look("blank well absorbance, OD", round(blank, 3), 0.0, 0.15)
    look("standard well absorbance, OD", round(standard, 3), 0.7, 1.5)


def result(w, d, effect):
    treated = 20.0 + 30.0 * effect
    control = 20.0
    right = 1.0
    for key in ("db_position_wrong_frac", "wrong_box_frac", "wrong_position_frac"):
        right *= 1.0 - max(0.0, min(1.0, w[key]))
    label = 1.0 - 2.0 * max(0.0, min(1.0, w["label_swap_frac"]))
    wells = 1.0 - 2.0 * max(0.0, min(1.0, w["well_swap_frac"]))
    middle = (treated + control) / 2.0
    half = (treated - control) / 2.0 * right * label * wells
    present = max(0.0, min(1.0, w["tubes_picked"] / d["listed_tubes"]))
    mixed = 0.6 + 0.4 * max(0.0, min(1.0, w["mix_frac"]))
    volume = max(0.0, w["sample_ul"]) / d["sample_set_ul"]
    carried = present * mixed * volume * d["kept_before_thaw"] * d["kept_in_thaw"] * d["liquid_factor"]
    slope = 0.02 * w["reader_gain"] * d["developed"]
    strength = d["standard_entered_ng_ml"] * max(0.0, w["standard_strength_frac"])
    blank = round(max(0.0, min(4.0, w["background_od"])), 3)
    od_standard = round(max(0.0, min(4.0, w["background_od"] + slope * strength)), 3)
    od_treated = round(max(0.0, min(4.0, w["background_od"] + w["side_od"] + slope * (middle + half) * carried)), 3)
    od_control = round(max(0.0, min(4.0, w["background_od"] + slope * (middle - half) * carried)), 3)
    span = od_standard - blank
    if span < 0.02:
        return 0.0
    return (od_treated - od_control) / span * d["standard_entered_ng_ml"]


FLAT = 15.0
