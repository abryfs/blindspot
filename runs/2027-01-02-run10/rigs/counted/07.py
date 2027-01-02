NAME = "Luminescent ATP cell viability assay"
SUMMARY = "Cultured cells are counted, seeded in a 96-well plate, treated with a compound or vehicle for two days, then lysed with a luciferase reagent that glows in proportion to ATP. A plate luminometer reads the wells, and the software subtracts the blank wells. The result is the percent loss of viability in the treated wells relative to the vehicle wells."
STEPS = [
    {"id": "s1", "does": "Stain a sample with trypan blue, count it on the automated counter and dilute the cells to the seeding density"},
    {"id": "s2", "does": "Seed 100 ul of suspension per well with a multichannel pipette"},
    {"id": "s3", "does": "Put the plate in the CO2 incubator overnight for the cells to attach"},
    {"id": "s4", "does": "Take the plate out, prepare the 5x compound mix and add 25 ul of compound or vehicle per well"},
    {"id": "s5", "does": "Return the plate to the incubator for 48 hours of exposure"},
    {"id": "s6", "does": "Remove the plate, inspect it and let it and the thawed reagent come to room temperature for 30 minutes"},
    {"id": "s7", "does": "Add 125 ul of luciferase reagent per well, shake, and wait in the dark for the signal to settle"},
    {"id": "s8", "does": "Read luminescence on the plate reader and calculate percent loss of viability against vehicle"},
]


def start():
    w = {
        "stock_cells_per_ml": 1.2e6,
        "live_fraction": 0.95,
        "counter_bias": 0.0,
        "stain_share": 0.5,
        "suspension_live_per_ml": 0.0,
        "pipette_cal": 1.0,
        "seeded_ul": 0.0,
        "treated_seed_ratio": 1.0,
        "incubator_c": 37.0,
        "incubator_probe_off_c": 0.0,
        "co2_pct": 5.0,
        "co2_sensor_off_pct": 0.0,
        "humidity_pct": 95.0,
        "compound_stock_mm": 10.0,
        "dosing_mix_um": 0.0,
        "dosed_ul": 0.0,
        "misplaced_fraction": 0.0,
        "vehicle_dmso_pct": 0.0,
        "exposure_h": 0.0,
        "contaminant_cells_eq": 0.0,
        "room_c": 22.0,
        "plate_c": 22.0,
        "reagent_activity": 1.0,
        "reagent_ul": 0.0,
        "shaker_rpm": 0.0,
        "reagent_wait_min": 0.0,
        "vehicle_bubble_loss": 0.0,
        "detector_cps_per_cell": 40.0,
        "dark_cps": 150.0,
        "crosstalk_fraction": 0.0001,
        "plate_offset_mm": 0.0,
        "read_height_error_mm": 0.0,
    }
    d = {
        "assumed_stain_share": 0.5,
        "count_per_ml": 0.0,
        "viability_read": 0.0,
        "target_live_per_ml": 3.0e4,
        "suspension_ml": 12.0,
        "stock_taken_ml": 0.0,
        "seed_set_ul": 100.0,
        "incubator_set_c": 37.0,
        "co2_set_pct": 5.0,
        "attach_h": 24.0,
        "label_stock_mm": 10.0,
        "mix_target_um": 50.0,
        "dose_set_ul": 25.0,
        "dmso_target_pct": 0.1,
        "exposure_set_h": 48.0,
        "display_c_at_end": 37.0,
        "display_co2_at_end": 5.0,
        "cells_at_dose": 0.0,
        "vehicle_cells": 0.0,
        "treated_cells_if_inert": 0.0,
        "dose_seen_um": 0.0,
        "exposure_done_h": 0.0,
        "contaminant_at_end": 0.0,
        "well_ul_at_end": 0.0,
        "equilibrate_min": 30.0,
        "reagent_set_ul": 125.0,
        "shaker_set_rpm": 500.0,
        "wait_set_min": 10.0,
        "chem_capacity_cells": 2.0e5,
        "light_yield": 0.0,
        "vehicle_temp_factor": 0.0,
        "treated_temp_factor": 0.0,
        "dead_time_s": 2.0e-8,
    }
    return w, d


OWNS = {
    "s1": ["stock_cells_per_ml", "live_fraction", "counter_bias", "stain_share", "suspension_live_per_ml"],
    "s2": ["pipette_cal", "seeded_ul", "treated_seed_ratio"],
    "s3": ["incubator_c", "incubator_probe_off_c", "co2_pct", "co2_sensor_off_pct", "humidity_pct"],
    "s4": ["compound_stock_mm", "dosing_mix_um", "dosed_ul", "misplaced_fraction", "vehicle_dmso_pct"],
    "s5": ["exposure_h", "contaminant_cells_eq"],
    "s6": ["room_c", "plate_c", "reagent_activity"],
    "s7": ["reagent_ul", "shaker_rpm", "reagent_wait_min", "vehicle_bubble_loss"],
    "s8": ["detector_cps_per_cell", "dark_cps", "crosstalk_fraction", "plate_offset_mm", "read_height_error_mm"],
}

TYPICAL = {
    "stock_cells_per_ml": 1.0e5,
    "live_fraction": 0.02,
    "counter_bias": 0.08,
    "stain_share": 0.02,
    "suspension_live_per_ml": 2000.0,
    "pipette_cal": 0.02,
    "seeded_ul": 3.0,
    "treated_seed_ratio": 0.05,
    "incubator_c": 0.3,
    "incubator_probe_off_c": 0.3,
    "co2_pct": 0.2,
    "co2_sensor_off_pct": 0.3,
    "humidity_pct": 3.0,
    "compound_stock_mm": 0.5,
    "dosing_mix_um": 2.5,
    "dosed_ul": 1.0,
    "misplaced_fraction": 0.02,
    "vehicle_dmso_pct": 0.02,
    "exposure_h": 1.0,
    "contaminant_cells_eq": 100.0,
    "room_c": 1.0,
    "plate_c": 1.0,
    "reagent_activity": 0.05,
    "reagent_ul": 4.0,
    "shaker_rpm": 20.0,
    "reagent_wait_min": 2.0,
    "vehicle_bubble_loss": 0.02,
    "detector_cps_per_cell": 2.0,
    "dark_cps": 30.0,
    "crosstalk_fraction": 0.0001,
    "plate_offset_mm": 0.2,
    "read_height_error_mm": 0.3,
}

DRIFTS = [
    "incubator_c",
    "co2_pct",
    "humidity_pct",
    "contaminant_cells_eq",
    "room_c",
    "plate_c",
    "reagent_activity",
    "detector_cps_per_cell",
    "dark_cps",
]

LIMITS = {
    "stock_cells_per_ml": [0.0, 5.0e7],
    "live_fraction": [0.0, 1.0],
    "counter_bias": [-1.0, 2.0],
    "stain_share": [0.0, 1.0],
    "suspension_live_per_ml": [0.0, 5.0e7],
    "pipette_cal": [0.0, 1.5],
    "seeded_ul": [0.0, 360.0],
    "treated_seed_ratio": [0.0, 5.0],
    "incubator_c": [10.0, 60.0],
    "incubator_probe_off_c": [-15.0, 15.0],
    "co2_pct": [0.0, 20.0],
    "co2_sensor_off_pct": [-5.0, 15.0],
    "humidity_pct": [0.0, 100.0],
    "compound_stock_mm": [0.0, 100.0],
    "dosing_mix_um": [0.0, 10000.0],
    "dosed_ul": [0.0, 300.0],
    "misplaced_fraction": [0.0, 1.0],
    "vehicle_dmso_pct": [0.0, 100.0],
    "exposure_h": [0.0, 168.0],
    "contaminant_cells_eq": [0.0, 1.0e6],
    "room_c": [5.0, 40.0],
    "plate_c": [4.0, 60.0],
    "reagent_activity": [0.0, 1.2],
    "reagent_ul": [0.0, 360.0],
    "shaker_rpm": [0.0, 1200.0],
    "reagent_wait_min": [0.0, 600.0],
    "vehicle_bubble_loss": [0.0, 1.0],
    "detector_cps_per_cell": [0.0, 200.0],
    "dark_cps": [0.0, 1.0e7],
    "crosstalk_fraction": [0.0, 1.0],
    "plate_offset_mm": [-9.0, 9.0],
    "read_height_error_mm": [-5.0, 15.0],
}


def act_s1(w, d):
    share_ratio = w["stain_share"] / max(1e-6, d["assumed_stain_share"])
    d["count_per_ml"] = max(0.0, w["stock_cells_per_ml"] * share_ratio * (1.0 + w["counter_bias"]))
    d["viability_read"] = w["live_fraction"]
    live_read = max(1.0, d["count_per_ml"] * d["viability_read"])
    wanted_ml = d["target_live_per_ml"] * d["suspension_ml"] / live_read
    d["stock_taken_ml"] = min(d["suspension_ml"], max(0.0, wanted_ml))
    true_live = max(0.0, w["stock_cells_per_ml"]) * max(0.0, min(1.0, w["live_fraction"]))
    w["suspension_live_per_ml"] = true_live * d["stock_taken_ml"] / max(1e-6, d["suspension_ml"])


def check_s1(w, d, look):
    look("cell counter, total cells per ml", d["count_per_ml"], 3.0e5, 5.0e6)
    look("cell counter, percent viable by trypan blue", 100.0 * d["viability_read"], 88.0, 100.0)


def act_s2(w, d):
    w["seeded_ul"] = max(0.0, min(360.0, d["seed_set_ul"] * w["pipette_cal"]))


def check_s2(w, d, look):
    look("liquid level in the wells by eye, ul", w["seeded_ul"], 75.0, 125.0)


def act_s3(w, d):
    w["incubator_c"] = max(10.0, min(60.0, d["incubator_set_c"] + w["incubator_probe_off_c"]))
    w["co2_pct"] = max(0.0, min(20.0, d["co2_set_pct"] + w["co2_sensor_off_pct"]))


def check_s3(w, d, look):
    look("incubator display, C", w["incubator_c"] - w["incubator_probe_off_c"], 36.5, 37.5)
    look("incubator CO2 display, percent", w["co2_pct"] - w["co2_sensor_off_pct"], 4.5, 5.5)


def act_s4(w, d):
    d["display_c_at_end"] = w["incubator_c"] - w["incubator_probe_off_c"]
    d["display_co2_at_end"] = w["co2_pct"] - w["co2_sensor_off_pct"]
    t_gap = (w["incubator_c"] - 37.0) / 4.0
    c_gap = (w["co2_pct"] - 5.0) / 4.0
    rate = math.exp(-t_gap * t_gap) * math.exp(-c_gap * c_gap)
    hours = max(0.0, min(200.0, d["attach_h"]))
    survive = math.exp(-max(0.0, w["incubator_c"] - 40.0) * hours / 24.0)
    seeded = max(0.0, w["suspension_live_per_ml"]) * max(0.0, w["seeded_ul"]) / 1000.0
    d["cells_at_dose"] = min(5.0e4, seeded * survive * 2.0 ** (rate * hours / 24.0))
    strength = max(0.0, w["compound_stock_mm"]) / max(1e-6, d["label_stock_mm"])
    w["dosing_mix_um"] = min(10000.0, d["mix_target_um"] * strength)
    w["dosed_ul"] = max(0.0, min(300.0, d["dose_set_ul"] * w["pipette_cal"]))
    w["vehicle_dmso_pct"] = d["dmso_target_pct"]


def check_s4(w, d, look):
    look("incubator display when the plate is taken out, C", d["display_c_at_end"], 36.5, 37.5)
    look("incubator CO2 display when the plate is taken out, percent", d["display_co2_at_end"], 4.5, 5.5)
    look("confluence under the microscope before dosing, percent", 100.0 * d["cells_at_dose"] / 5.0e4, 5.0, 35.0)
    look("volume in the dosing tips by eye, ul", w["dosed_ul"], 18.0, 32.0)


def act_s5(w, d):
    w["exposure_h"] = d["exposure_set_h"]


def check_s5(w, d, look):
    look("incubator display after the door is closed, C", w["incubator_c"] - w["incubator_probe_off_c"], 36.5, 37.5)
    look("incubator CO2 display after the door is closed, percent", w["co2_pct"] - w["co2_sensor_off_pct"], 4.5, 5.5)


def act_s6(w, d):
    d["display_c_at_end"] = w["incubator_c"] - w["incubator_probe_off_c"]
    d["display_co2_at_end"] = w["co2_pct"] - w["co2_sensor_off_pct"]
    hours = max(0.0, min(200.0, w["exposure_h"]))
    d["exposure_done_h"] = hours
    filled = max(0.0, w["seeded_ul"]) + max(0.0, w["dosed_ul"])
    lost = (1.0 + 0.3 * max(0.0, 95.0 - w["humidity_pct"])) * hours / 48.0
    lost = min(lost, 0.9 * filled)
    d["well_ul_at_end"] = filled - lost
    t_gap = (w["incubator_c"] - 37.0) / 4.0
    c_gap = (w["co2_pct"] - 5.0) / 4.0
    rate = math.exp(-t_gap * t_gap) * math.exp(-c_gap * c_gap)
    rate = rate * max(0.0, 1.0 - lost / max(1.0, filled))
    survive = math.exp(-max(0.0, w["incubator_c"] - 40.0) * hours / 24.0)
    grown = d["cells_at_dose"] * survive * 2.0 ** (rate * hours / 24.0)
    solvent = math.exp(-max(0.0, w["vehicle_dmso_pct"] - 0.5))
    d["vehicle_cells"] = min(5.0e4, grown * solvent)
    d["treated_cells_if_inert"] = grown * max(0.0, w["treated_seed_ratio"])
    amount = max(0.0, w["dosing_mix_um"]) * max(0.0, w["dosed_ul"])
    d["dose_seen_um"] = min(1.0e6, amount / max(1.0, d["well_ul_at_end"]))
    d["contaminant_at_end"] = max(0.0, w["contaminant_cells_eq"])
    left = math.exp(-max(0.0, d["equilibrate_min"]) / 12.0)
    w["plate_c"] = max(4.0, min(60.0, w["room_c"] + (w["incubator_c"] - w["room_c"]) * left))


def check_s6(w, d, look):
    look("incubator display when the plate is removed, C", d["display_c_at_end"], 36.5, 37.5)
    look("incubator CO2 display when the plate is removed, percent", d["display_co2_at_end"], 4.5, 5.5)
    look("confluence of the vehicle wells under the microscope, percent", 100.0 * d["vehicle_cells"] / 5.0e4, 25.0, 90.0)
    look("cloudiness of the medium by eye, as cell equivalents of bacteria", d["contaminant_at_end"], 0.0, 30000.0)
    look("bench thermometer, C", w["room_c"], 19.0, 26.0, stops=False)


def act_s7(w, d):
    w["reagent_ul"] = max(0.0, min(360.0, d["reagent_set_ul"] * w["pipette_cal"]))
    w["shaker_rpm"] = d["shaker_set_rpm"]
    w["reagent_wait_min"] = d["wait_set_min"]


def check_s7(w, d, look):
    look("reagent level in the tips by eye, ul", w["reagent_ul"], 95.0, 155.0)
    look("plate shaker speed display, rpm", w["shaker_rpm"], 400.0, 600.0)
    look("bench timer after reagent addition, min", w["reagent_wait_min"], 8.0, 30.0, stops=False)


def act_s8(w, d):
    reagent = max(0.0, w["reagent_ul"])
    share = reagent / max(1.0, reagent + max(0.0, d["well_ul_at_end"]))
    activity = max(0.0, min(1.2, w["reagent_activity"]))
    mixing = 1.0 - math.exp(-max(0.0, w["shaker_rpm"]) / 150.0)
    wait = max(0.0, w["reagent_wait_min"])
    settled = (1.0 - math.exp(-wait / 2.0)) * math.exp(-wait / 433.0)
    d["chem_capacity_cells"] = max(1.0, 2.0e5 * share / 0.5 * activity)
    d["light_yield"] = min(1.0, share / 0.4) * mixing * settled * activity
    treated_gap = (w["plate_c"] - 25.0) / 12.0
    vehicle_c = w["plate_c"] - 0.3 * (w["plate_c"] - w["room_c"])
    vehicle_gap = (vehicle_c - 25.0) / 12.0
    d["treated_temp_factor"] = math.exp(-treated_gap * treated_gap)
    d["vehicle_temp_factor"] = math.exp(-vehicle_gap * vehicle_gap)


def check_s8(w, d, look):
    atp = d["vehicle_cells"] + d["contaminant_at_end"]
    light = atp / (1.0 + atp / max(1.0, d["chem_capacity_cells"]))
    light = light * d["light_yield"] * d["vehicle_temp_factor"]
    light = light * max(0.0, 1.0 - w["vehicle_bubble_loss"])
    side = w["plate_offset_mm"] / 3.0
    height = w["read_height_error_mm"] / 6.0
    caught = math.exp(-side * side) * math.exp(-height * height)
    spill = max(0.0, w["crosstalk_fraction"]) + 0.3 * (1.0 - caught)
    gain = max(0.0, w["detector_cps_per_cell"])
    dark = max(0.0, w["dark_cps"])
    vehicle_rate = gain * light * caught + dark
    blank_rate = gain * light * spill + dark
    vehicle_read = vehicle_rate / (1.0 + vehicle_rate * d["dead_time_s"])
    blank_read = blank_rate / (1.0 + blank_rate * d["dead_time_s"])
    look("blank wells on the plate reader, counts per second", blank_read, 0.0, 2000.0)
    look("vehicle wells on the plate reader, counts per second", vehicle_read, 2.0e5, 4.0e6)
    look("signal to blank ratio in the export", vehicle_read / max(1.0, blank_read), 100.0, 1.0e6, stops=False)


def result(w, d, effect):
    dose = max(0.0, min(1.0e6, d["dose_seen_um"])) ** 1.5
    potency = dose / (dose + 2.0 ** 1.5)
    duration = 1.0 - math.exp(-max(0.0, d["exposure_done_h"]) / 16.0)
    kill = max(0.0, min(1.0, effect * 0.8 * potency * duration))
    capacity = max(1.0, d["chem_capacity_cells"])
    missed = max(0.0, min(1.0, w["misplaced_fraction"]))
    dosed_atp = min(5.0e4, d["treated_cells_if_inert"] * (1.0 - kill)) + d["contaminant_at_end"]
    undosed_atp = min(5.0e4, d["treated_cells_if_inert"]) + d["contaminant_at_end"]
    vehicle_atp = d["vehicle_cells"] + d["contaminant_at_end"]
    dosed_light = dosed_atp / (1.0 + dosed_atp / capacity)
    undosed_light = undosed_atp / (1.0 + undosed_atp / capacity)
    treated_light = (1.0 - missed) * dosed_light + missed * undosed_light
    treated_light = treated_light * d["light_yield"] * d["treated_temp_factor"]
    vehicle_light = vehicle_atp / (1.0 + vehicle_atp / capacity)
    vehicle_light = vehicle_light * d["light_yield"] * d["vehicle_temp_factor"]
    vehicle_light = vehicle_light * max(0.0, 1.0 - w["vehicle_bubble_loss"])
    side = w["plate_offset_mm"] / 3.0
    height = w["read_height_error_mm"] / 6.0
    caught = math.exp(-side * side) * math.exp(-height * height)
    spill = max(0.0, w["crosstalk_fraction"]) + 0.3 * (1.0 - caught)
    gain = max(0.0, w["detector_cps_per_cell"])
    dark = max(0.0, w["dark_cps"])
    vehicle_rate = gain * (vehicle_light * caught + treated_light * spill) + dark
    treated_rate = gain * (treated_light * caught + vehicle_light * spill) + dark
    blank_rate = gain * vehicle_light * spill + dark
    vehicle_read = vehicle_rate / (1.0 + vehicle_rate * d["dead_time_s"])
    treated_read = treated_rate / (1.0 + treated_rate * d["dead_time_s"])
    blank_read = blank_rate / (1.0 + blank_rate * d["dead_time_s"])
    window = vehicle_read - blank_read
    if window < 1.0:
        return 0.0
    return 100.0 * (1.0 - (treated_read - blank_read) / window)


FLAT = 30.0
