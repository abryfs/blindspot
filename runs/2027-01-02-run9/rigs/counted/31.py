NAME = "Agar plate colony counter"
SUMMARY = "A bacterial suspension is exposed to an antibacterial agent or left untreated, then both arms are serially diluted, spread on agar plates and incubated. A camera-based colony counter images the plates under a light stage and counts the colonies. The result is the log10 reduction in CFU per ml of the treated arm against the control arm."
STEPS = [
    {"id": "s1", "does": "Weigh the medium powder, make the agar, pour the plates and dry them"},
    {"id": "s2", "does": "Adjust the bacterial suspension on the densitometer, split it into two arms and bring the water bath to temperature"},
    {"id": "s3", "does": "Add the agent to the treated arm, hold both arms in the bath for ten minutes and neutralise"},
    {"id": "s4", "does": "Dilute both arms through four tenfold steps"},
    {"id": "s5", "does": "Spread 0.1 ml of each arm on a plate and load the plates into the incubator"},
    {"id": "s6", "does": "Incubate for 24 hours and take the plates out"},
    {"id": "s7", "does": "Set up the colony counter with the scale target, a blank plate and the printed dot plate"},
    {"id": "s8", "does": "Image and count both plates and read the log10 reduction"},
]


def start():
    w = {
        "balance_off_g": 0.0,
        "powder_g": 20.0,
        "pourer_off_ml": 0.0,
        "agar_ml": 0.0,
        "surface_water_ul": 10.0,
        "contaminant_cfu": 0.1,
        "densitometer_off_od": 0.0,
        "suspension_od": 0.5,
        "cfu_per_ml_per_od": 2.0e8,
        "cells_per_clump": 1.0,
        "bath_probe_off_c": 0.0,
        "bath_c": 21.0,
        "agent_stock_mg_ml": 10.0,
        "agent_pipette_off_ul": 0.0,
        "contact_late_min": 0.0,
        "neutraliser_active_frac": 1.0,
        "transfer_off_ul": 0.0,
        "diluent_off_ul": 0.0,
        "settled_frac": 0.0,
        "control_dilution": 1.0,
        "treated_dilution": 1.0,
        "spread_pipette_off_ul": 0.0,
        "control_plated_ul": 0.0,
        "treated_plated_ul": 0.0,
        "spreader_c": 25.0,
        "spread_cover_frac": 0.9,
        "incubator_probe_off_c": 0.0,
        "incubator_c": 37.0,
        "incubation_off_h": 0.0,
        "agar_loss_frac": 0.05,
        "condensate_frac": 0.0,
        "colony_mm": 0.0,
        "lamp_rel": 1.0,
        "stray_light_gl": 3.0,
        "camera_height_off_mm": 0.0,
        "focus_off_mm": 0.0,
        "scale_target_mm": 50.0,
        "stage_specks": 0.5,
        "plate_offset_mm": 0.0,
        "lens_smear_frac": 0.0,
        "marker_spots": 0.0,
    }
    d = {
        "powder_set_g": 20.0,
        "pour_set_ml": 20.0,
        "od_target": 0.1,
        "bath_set_c": 25.0,
        "agent_set_ul": 50.0,
        "contact_set_min": 10.0,
        "transfer_set_ul": 100.0,
        "diluent_set_ul": 900.0,
        "plated_set_ul": 100.0,
        "incubator_set_c": 37.0,
        "incubation_set_h": 24.0,
        "entered_control_dilution": 1.0e-4,
        "entered_treated_dilution": 1.0e-4,
        "entered_plated_ml": 0.1,
        "target_nominal_mm": 50.0,
        "threshold_gl": 40.0,
        "min_colony_mm": 0.4,
        "agent_log_kill": 0.0,
        "heat_log_kill": 0.0,
        "spreader_survival": 1.0,
        "control_colonies": 0.0,
        "treated_colonies_unkilled": 0.0,
        "contaminant_colonies": 0.0,
        "px_per_mm": 12.0,
        "blank_gl": 0.0,
        "blank_count": 0.0,
        "dot_count": 0.0,
        "seen_frac": 0.0,
        "false_objects": 0.0,
        "merge_mm2": 1.0,
        "field_mm2": 5000.0,
        "plate_gl": 0.0,
        "control_count": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["balance_off_g", "powder_g", "pourer_off_ml", "agar_ml", "surface_water_ul", "contaminant_cfu"],
    "s2": ["densitometer_off_od", "suspension_od", "cfu_per_ml_per_od", "cells_per_clump", "bath_probe_off_c", "bath_c"],
    "s3": ["agent_stock_mg_ml", "agent_pipette_off_ul", "contact_late_min", "neutraliser_active_frac"],
    "s4": ["transfer_off_ul", "diluent_off_ul", "settled_frac", "control_dilution", "treated_dilution"],
    "s5": ["spread_pipette_off_ul", "control_plated_ul", "treated_plated_ul", "spreader_c", "spread_cover_frac", "incubator_probe_off_c", "incubator_c"],
    "s6": ["incubation_off_h", "agar_loss_frac", "condensate_frac", "colony_mm"],
    "s7": ["lamp_rel", "stray_light_gl", "camera_height_off_mm", "focus_off_mm", "scale_target_mm", "stage_specks"],
    "s8": ["plate_offset_mm", "lens_smear_frac", "marker_spots"],
}

TYPICAL = {
    "balance_off_g": 0.02,
    "powder_g": 0.1,
    "pourer_off_ml": 0.5,
    "agar_ml": 0.5,
    "surface_water_ul": 5.0,
    "contaminant_cfu": 0.5,
    "densitometer_off_od": 0.004,
    "suspension_od": 0.005,
    "cfu_per_ml_per_od": 2.0e7,
    "cells_per_clump": 0.1,
    "bath_probe_off_c": 0.3,
    "bath_c": 0.3,
    "agent_stock_mg_ml": 0.3,
    "agent_pipette_off_ul": 0.7,
    "contact_late_min": 0.2,
    "neutraliser_active_frac": 0.03,
    "transfer_off_ul": 1.0,
    "diluent_off_ul": 9.0,
    "settled_frac": 0.02,
    "control_dilution": 5.0e-6,
    "treated_dilution": 5.0e-6,
    "spread_pipette_off_ul": 1.5,
    "control_plated_ul": 2.0,
    "treated_plated_ul": 2.0,
    "spreader_c": 3.0,
    "spread_cover_frac": 0.05,
    "incubator_probe_off_c": 0.3,
    "incubator_c": 0.4,
    "incubation_off_h": 0.5,
    "agar_loss_frac": 0.02,
    "condensate_frac": 0.02,
    "colony_mm": 0.15,
    "lamp_rel": 0.03,
    "stray_light_gl": 2.0,
    "camera_height_off_mm": 2.0,
    "focus_off_mm": 0.5,
    "scale_target_mm": 0.1,
    "stage_specks": 0.5,
    "plate_offset_mm": 0.5,
    "lens_smear_frac": 0.03,
    "marker_spots": 0.5,
}

DRIFTS = [
    "surface_water_ul",
    "contaminant_cfu",
    "cfu_per_ml_per_od",
    "cells_per_clump",
    "bath_c",
    "incubator_c",
    "condensate_frac",
    "colony_mm",
    "lamp_rel",
    "stray_light_gl",
    "camera_height_off_mm",
    "focus_off_mm",
    "stage_specks",
]

LIMITS = {
    "balance_off_g": [-20.0, 20.0],
    "powder_g": [0.0, 200.0],
    "pourer_off_ml": [-20.0, 60.0],
    "agar_ml": [0.0, 80.0],
    "surface_water_ul": [0.0, 2000.0],
    "contaminant_cfu": [0.0, 5000.0],
    "densitometer_off_od": [-1.0, 1.0],
    "suspension_od": [0.0, 5.0],
    "cfu_per_ml_per_od": [0.0, 2.0e9],
    "cells_per_clump": [1.0, 1000.0],
    "bath_probe_off_c": [-30.0, 30.0],
    "bath_c": [5.0, 100.0],
    "agent_stock_mg_ml": [0.0, 100.0],
    "agent_pipette_off_ul": [-50.0, 150.0],
    "contact_late_min": [-10.0, 240.0],
    "neutraliser_active_frac": [0.0, 1.0],
    "transfer_off_ul": [-100.0, 100.0],
    "diluent_off_ul": [-900.0, 600.0],
    "settled_frac": [0.0, 1.0],
    "control_dilution": [0.0, 1.0],
    "treated_dilution": [0.0, 1.0],
    "spread_pipette_off_ul": [-100.0, 100.0],
    "control_plated_ul": [0.0, 200.0],
    "treated_plated_ul": [0.0, 200.0],
    "spreader_c": [4.0, 600.0],
    "spread_cover_frac": [0.0, 1.0],
    "incubator_probe_off_c": [-30.0, 30.0],
    "incubator_c": [15.0, 80.0],
    "incubation_off_h": [-24.0, 120.0],
    "agar_loss_frac": [0.0, 1.0],
    "condensate_frac": [0.0, 1.0],
    "colony_mm": [0.0, 30.0],
    "lamp_rel": [0.0, 2.0],
    "stray_light_gl": [0.0, 255.0],
    "camera_height_off_mm": [-300.0, 600.0],
    "focus_off_mm": [-50.0, 50.0],
    "scale_target_mm": [10.0, 90.0],
    "stage_specks": [0.0, 2000.0],
    "plate_offset_mm": [-90.0, 90.0],
    "lens_smear_frac": [0.0, 1.0],
    "marker_spots": [0.0, 200.0],
}


def act_s1(w, d):
    w["powder_g"] = min(200.0, max(0.0, d["powder_set_g"] - w["balance_off_g"]))
    w["agar_ml"] = min(80.0, max(0.0, d["pour_set_ml"] + w["pourer_off_ml"]))


def check_s1(w, d, look):
    look("balance display for the medium powder, g", w["powder_g"] + w["balance_off_g"], 19.8, 20.2)
    look("balance display for one poured plate with its dish, g", 15.0 + 1.02 * w["agar_ml"] + w["balance_off_g"], 33.4, 37.4)


def act_s2(w, d):
    w["suspension_od"] = min(5.0, max(0.0, d["od_target"] - w["densitometer_off_od"]))
    w["bath_c"] = min(100.0, max(5.0, d["bath_set_c"] - w["bath_probe_off_c"]))


def check_s2(w, d, look):
    look("densitometer reading of the suspension, OD", w["suspension_od"] + w["densitometer_off_od"], 0.09, 0.11)
    look("water bath display, C", w["bath_c"] + w["bath_probe_off_c"], 24.0, 26.0)


def act_s3(w, d):
    added = max(0.0, d["agent_set_ul"] + w["agent_pipette_off_ul"])
    conc_rel = max(0.0, w["agent_stock_mg_ml"]) * added / (950.0 + added) / 0.5
    held = max(0.0, d["contact_set_min"] + w["contact_late_min"])
    unquenched = 1.0 - min(1.0, max(0.0, w["neutraliser_active_frac"]))
    minutes = held + 20.0 * unquenched
    bath = min(150.0, max(-50.0, w["bath_c"]))
    exposure = min(1.0e6, conc_rel * minutes / 10.0 * 2.0 ** ((bath - 25.0) / 10.0))
    d["agent_log_kill"] = 1.5 * exposure / (0.5 + exposure)
    d["heat_log_kill"] = min(8.0, 0.05 * max(0.0, bath - 50.0) * held)


def check_s3(w, d, look):
    look("water bath display during the hold, C", w["bath_c"] + w["bath_probe_off_c"], 24.0, 26.0)
    look("bench timer when the neutraliser goes in, min", max(0.0, d["contact_set_min"] + w["contact_late_min"]), 9.5, 10.5, stops=False)


def act_s4(w, d):
    moved = max(0.0, d["transfer_set_ul"] + w["transfer_off_ul"])
    diluent = max(0.0, d["diluent_set_ul"] + w["diluent_off_ul"])
    suspended = 1.0 - min(1.0, max(0.0, w["settled_frac"]))
    fold = min(1.0, max(0.0, suspended * moved / max(1.0e-9, moved + diluent)))
    w["control_dilution"] = fold ** 4
    w["treated_dilution"] = fold ** 4


def check_s4(w, d, look):
    look("weighed water from the transfer pipette, mg", 0.998 * max(0.0, d["transfer_set_ul"] + w["transfer_off_ul"]), 97.0, 103.0)


def act_s5(w, d):
    volume = min(200.0, max(0.0, d["plated_set_ul"] + w["spread_pipette_off_ul"]))
    w["control_plated_ul"] = volume
    w["treated_plated_ul"] = volume
    d["spreader_survival"] = 1.0 - min(1.0, max(0.0, (w["spreader_c"] - 50.0) / 100.0))
    w["incubator_c"] = min(80.0, max(15.0, d["incubator_set_c"] - w["incubator_probe_off_c"]))


def check_s5(w, d, look):
    look("incubator display at loading, C", w["incubator_c"] + w["incubator_probe_off_c"], 36.0, 38.0)


def act_s6(w, d):
    live = max(0.0, w["suspension_od"]) * max(0.0, w["cfu_per_ml_per_od"]) / max(1.0, w["cells_per_clump"])
    live = live * 10.0 ** (-min(8.0, max(0.0, d["heat_log_kill"]))) * d["spreader_survival"]
    d["control_colonies"] = live * max(0.0, w["control_dilution"]) * max(0.0, w["control_plated_ul"]) / 1000.0
    d["treated_colonies_unkilled"] = live * max(0.0, w["treated_dilution"]) * max(0.0, w["treated_plated_ul"]) / 1000.0
    d["contaminant_colonies"] = max(0.0, w["contaminant_cfu"])
    away = min(20.0, max(-20.0, (w["incubator_c"] - 37.0) / 6.0))
    warmth = math.exp(-away * away)
    hours = d["incubation_set_h"] + w["incubation_off_h"]
    age = min(3.0, max(0.0, (hours - 8.0) / 16.0))
    moist = (1.0 - min(1.0, max(0.0, w["agar_loss_frac"]))) / 0.95
    food = max(0.0, w["powder_g"]) / 20.0 * max(0.0, w["agar_ml"]) / 20.0 * moist
    w["colony_mm"] = min(30.0, 2.0 * warmth * age * min(1.3, math.sqrt(max(0.0, food))))


def check_s6(w, d, look):
    look("incubator chart over the incubation, C", w["incubator_c"] + w["incubator_probe_off_c"], 36.0, 38.0)
    look("glass thermometer on the incubator shelf, C", w["incubator_c"], 36.0, 38.0, stops=False)
    look("incubation time from the log sheet, h", max(0.0, d["incubation_set_h"] + w["incubation_off_h"]), 20.0, 28.0)


def act_s7(w, d):
    lamp = max(0.0, w["lamp_rel"])
    true_scale = 12.0 * 400.0 / max(50.0, 400.0 + w["camera_height_off_mm"])
    d["px_per_mm"] = max(0.01, true_scale * w["scale_target_mm"] / d["target_nominal_mm"])
    d["blank_gl"] = min(255.0, max(0.0, lamp * 1.5 * max(0.0, w["agar_ml"]) + w["stray_light_gl"]))
    blur = 0.2 * min(50.0, max(-50.0, w["focus_off_mm"]))
    size = 1.5
    contrast = 110.0 * lamp * size * size / (size * size + blur * blur + 0.05)
    signal = min(255.0, d["blank_gl"] + contrast) - d["blank_gl"]
    bright = 1.0 / (1.0 + math.exp(-min(50.0, max(-50.0, (signal - d["threshold_gl"]) / 6.0))))
    measured = size * true_scale / d["px_per_mm"]
    margin = 1.7 * (measured - d["min_colony_mm"]) / (0.15 * max(0.0, measured) + 0.01)
    large = 1.0 / (1.0 + math.exp(-min(50.0, max(-50.0, margin))))
    d["dot_count"] = 100.0 * bright * large
    speck_signal = min(255.0, d["blank_gl"] + 80.0 * lamp) - d["blank_gl"]
    speck_seen = 1.0 / (1.0 + math.exp(-min(50.0, max(-50.0, (speck_signal - d["threshold_gl"]) / 6.0))))
    d["blank_count"] = max(0.0, w["stage_specks"]) * speck_seen


def check_s7(w, d, look):
    look("scale from the calibration target, px per mm", d["px_per_mm"], 11.5, 12.5)
    look("mean grey level of the blank plate", d["blank_gl"], 25.0, 45.0)
    look("objects counted on the blank plate", d["blank_count"], 0.0, 3.0)
    look("dots counted on the printed 100 dot plate", d["dot_count"], 97.0, 103.0)


def act_s8(w, d):
    lamp = max(0.0, w["lamp_rel"])
    fog = min(1.0, max(0.0, w["condensate_frac"]))
    true_scale = 12.0 * 400.0 / max(50.0, 400.0 + w["camera_height_off_mm"])
    background = min(255.0, max(0.0, lamp * (1.5 * max(0.0, w["agar_ml"]) + 60.0 * fog) + w["stray_light_gl"]))
    d["plate_gl"] = background
    size = min(30.0, max(0.0, w["colony_mm"]))
    blur = 0.2 * min(50.0, max(-50.0, w["focus_off_mm"]))
    clear = 1.0 - min(1.0, max(0.0, w["lens_smear_frac"]))
    contrast = 110.0 * lamp * clear * size * size / (size * size + blur * blur + 0.05)
    signal = min(255.0, background + contrast) - d["blank_gl"]
    bright = 1.0 / (1.0 + math.exp(-min(50.0, max(-50.0, (signal - d["threshold_gl"]) / 6.0))))
    measured = size * true_scale / max(0.01, d["px_per_mm"])
    margin = 1.7 * (measured - d["min_colony_mm"]) / (0.15 * measured + 0.01)
    large = 1.0 / (1.0 + math.exp(-min(50.0, max(-50.0, margin))))
    excess = background - d["blank_gl"]
    washed = 1.0 / (1.0 + math.exp(-min(50.0, max(-50.0, (excess - d["threshold_gl"]) / 6.0))))
    beyond = max(0.0, abs(w["plate_offset_mm"]) - 2.0)
    inside = 1.0 - min(1.0, beyond / 40.0)
    d["seen_frac"] = bright * large * (1.0 - washed) * (1.0 - fog) * inside
    speck_signal = min(255.0, background + 80.0 * lamp * clear) - d["blank_gl"]
    speck_seen = 1.0 / (1.0 + math.exp(-min(50.0, max(-50.0, (speck_signal - d["threshold_gl"]) / 6.0))))
    objects = max(0.0, w["stage_specks"]) + max(0.0, w["marker_spots"]) + 0.5 * min(40.0, beyond)
    d["false_objects"] = objects * speck_seen * (1.0 - washed)
    wet = 1.0 + max(0.0, w["surface_water_ul"] - 20.0) / 40.0
    d["merge_mm2"] = max(1.0e-4, 0.4 * math.pi / 4.0 * size * size * wet)
    d["field_mm2"] = max(1.0, 5670.0 * min(1.0, max(0.0, w["spread_cover_frac"])))
    colonies = max(0.0, d["control_colonies"]) + d["contaminant_colonies"]
    crowd = min(700.0, colonies * d["merge_mm2"] / d["field_mm2"])
    separate = d["field_mm2"] / d["merge_mm2"] * (1.0 - math.exp(-crowd))
    d["control_count"] = separate * d["seen_frac"] + d["false_objects"]


def check_s8(w, d, look):
    look("mean grey level of the agar in the control plate image", d["plate_gl"], 23.0, 50.0)
    look("colonies counted on the control plate", d["control_count"], 30.0, 300.0)


def result(w, d, effect):
    kill = min(8.0, max(0.0, effect * d["agent_log_kill"]))
    colonies = max(0.0, d["treated_colonies_unkilled"]) * 10.0 ** (-kill) + d["contaminant_colonies"]
    field = max(1.0, d["field_mm2"])
    merge = max(1.0e-4, d["merge_mm2"])
    crowd = min(700.0, colonies * merge / field)
    separate = field / merge * (1.0 - math.exp(-crowd))
    treated_count = separate * d["seen_frac"] + d["false_objects"]
    plated = max(1.0e-9, d["entered_plated_ml"])
    control_cfu_ml = max(1.0, d["control_count"]) / (max(1.0e-12, d["entered_control_dilution"]) * plated)
    treated_cfu_ml = max(1.0, treated_count) / (max(1.0e-12, d["entered_treated_dilution"]) * plated)
    return math.log10(control_cfu_ml) - math.log10(treated_cfu_ml)


FLAT = 0.5
