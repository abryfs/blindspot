NAME = "CO2 incubator culture with a timed media change"
SUMMARY = "Adherent cells are seeded in a 96-well plate, left to attach in a CO2 incubator, and switched in a timed media change to fresh medium with a growth factor or with vehicle only. After two more days a resazurin dye is added and a plate reader measures fluorescence. The result is the fractional gain in blank-corrected signal of treated wells over vehicle wells."
STEPS = [
    {"id": "s1", "does": "Set the incubator to 37 C and 5 percent CO2, check the water pan and gas cylinder, and let it settle"},
    {"id": "s2", "does": "Count the cell suspension with trypan blue, dilute it and seed 5000 live cells per well"},
    {"id": "s3", "does": "Leave the plate in the incubator for 24 hours so the cells attach"},
    {"id": "s4", "does": "Warm fresh medium in the water bath and add the growth factor to the treated portion"},
    {"id": "s5", "does": "Take the plate out, start the bench timer, aspirate the old medium and add the fresh medium"},
    {"id": "s6", "does": "Return the plate to the incubator and grow the cells for 48 hours"},
    {"id": "s7", "does": "Add resazurin, incubate for two hours and read fluorescence in the plate reader"},
]


def start():
    w = {
        "chamber_c": 22.0,
        "probe_off_c": 0.0,
        "thermometer_err_c": 0.0,
        "co2_pct": 0.04,
        "co2_sensor_off_pct": 0.0,
        "analyser_err_pct": 0.0,
        "humidity_pct": 45.0,
        "pan_ml": 2000.0,
        "cylinder_kg": 12.0,
        "stock_cells_per_ml": 800000.0,
        "viable_frac": 0.95,
        "count_ratio": 1.0,
        "seed_pipette_gain": 1.0,
        "seeded_cells": 0.0,
        "attach_extra_h": 0.0,
        "surface_quality": 0.95,
        "shelf_tilt_deg": 0.0,
        "bath_off_c": 0.0,
        "bath_thermometer_err_c": 0.0,
        "warm_short_min": 0.0,
        "medium_c": 4.0,
        "stock_active_frac": 1.0,
        "dose_pipette_gain": 1.0,
        "dose_ng_ml": 0.0,
        "out_extra_min": 0.0,
        "timer_late_min": 0.0,
        "dry_extra_min": 0.0,
        "aspirate_loss_frac": 0.03,
        "residual_ul": 10.0,
        "add_pipette_gain": 1.0,
        "added_ul": 0.0,
        "microbe_cfu": 0.0,
        "grow_extra_h": 0.0,
        "medium_bicarb_mm": 26.0,
        "door_open_min": 6.0,
        "dye_pipette_gain": 1.0,
        "dye_extra_h": 0.0,
        "reader_gain": 1.0,
        "reader_off_rfu": 0.0,
        "blank_stray_cells": 0.0,
    }
    d = {
        "set_c": 37.0,
        "set_co2_pct": 5.0,
        "target_cells_per_ml": 50000.0,
        "seed_ml": 0.1,
        "squares_count": 0.0,
        "counted_viable_frac": 0.0,
        "counted_live_per_ml": 0.0,
        "attach_set_h": 24.0,
        "attached_frac": 0.0,
        "bath_set_c": 37.0,
        "warm_set_min": 30.0,
        "stock_label_ug_ml": 10.0,
        "dose_set_ul": 10.0,
        "medium_ml": 10.0,
        "out_plan_min": 8.0,
        "dry_plan_min": 0.5,
        "timer_min": 0.0,
        "add_set_ul": 100.0,
        "cells_start": 0.0,
        "grow_set_h": 48.0,
        "grow_h_done": 0.0,
        "rate_h": 0.0,
        "dose_response": 0.0,
        "microbe_cover": 0.0,
        "medium_ph": 7.4,
        "dye_set_h": 2.0,
        "dye_h_done": 0.0,
        "blank_rfu": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["chamber_c", "probe_off_c", "thermometer_err_c", "co2_pct", "co2_sensor_off_pct", "analyser_err_pct", "humidity_pct", "pan_ml", "cylinder_kg"],
    "s2": ["stock_cells_per_ml", "viable_frac", "count_ratio", "seed_pipette_gain", "seeded_cells"],
    "s3": ["attach_extra_h", "surface_quality", "shelf_tilt_deg"],
    "s4": ["bath_off_c", "bath_thermometer_err_c", "warm_short_min", "medium_c", "stock_active_frac", "dose_pipette_gain", "dose_ng_ml"],
    "s5": ["out_extra_min", "timer_late_min", "dry_extra_min", "aspirate_loss_frac", "residual_ul", "add_pipette_gain", "added_ul", "microbe_cfu"],
    "s6": ["grow_extra_h", "medium_bicarb_mm", "door_open_min"],
    "s7": ["dye_pipette_gain", "dye_extra_h", "reader_gain", "reader_off_rfu", "blank_stray_cells"],
}

TYPICAL = {
    "chamber_c": 0.2,
    "probe_off_c": 0.2,
    "thermometer_err_c": 0.2,
    "co2_pct": 0.1,
    "co2_sensor_off_pct": 0.2,
    "analyser_err_pct": 0.1,
    "humidity_pct": 2.0,
    "pan_ml": 200.0,
    "cylinder_kg": 1.0,
    "stock_cells_per_ml": 50000.0,
    "viable_frac": 0.02,
    "count_ratio": 0.1,
    "seed_pipette_gain": 0.03,
    "seeded_cells": 250.0,
    "attach_extra_h": 1.0,
    "surface_quality": 0.03,
    "shelf_tilt_deg": 0.5,
    "bath_off_c": 0.5,
    "bath_thermometer_err_c": 0.3,
    "warm_short_min": 3.0,
    "medium_c": 1.0,
    "stock_active_frac": 0.05,
    "dose_pipette_gain": 0.03,
    "dose_ng_ml": 0.4,
    "out_extra_min": 2.0,
    "timer_late_min": 0.5,
    "dry_extra_min": 0.25,
    "aspirate_loss_frac": 0.02,
    "residual_ul": 3.0,
    "add_pipette_gain": 0.02,
    "added_ul": 3.0,
    "microbe_cfu": 0.05,
    "grow_extra_h": 1.0,
    "medium_bicarb_mm": 1.0,
    "door_open_min": 3.0,
    "dye_pipette_gain": 0.03,
    "dye_extra_h": 0.1,
    "reader_gain": 0.05,
    "reader_off_rfu": 30.0,
    "blank_stray_cells": 50.0,
}

DRIFTS = ["chamber_c", "probe_off_c", "co2_pct", "co2_sensor_off_pct", "humidity_pct", "pan_ml", "cylinder_kg", "shelf_tilt_deg", "medium_c", "stock_active_frac", "dose_ng_ml", "microbe_cfu", "medium_bicarb_mm", "reader_gain", "reader_off_rfu"]


def act_s1(w, d):
    w["chamber_c"] = d["set_c"] - w["probe_off_c"]
    w["humidity_pct"] = 50.0 + 45.0 * min(1.0, max(0.0, w["pan_ml"]) / 200.0)
    if w["cylinder_kg"] > 0.0:
        sensed_shift = w["co2_sensor_off_pct"] + 0.03 * (w["humidity_pct"] - 95.0)
        w["co2_pct"] = min(100.0, max(0.04, d["set_co2_pct"] - sensed_shift))
    else:
        w["co2_pct"] = 0.04


def check_s1(w, d, look):
    look("incubator temperature display, C", w["chamber_c"] + w["probe_off_c"], 36.5, 37.5)
    look("thermometer in a water flask on the shelf, C", w["chamber_c"] + w["thermometer_err_c"], 36.0, 38.0)
    look("incubator CO2 display from thermal conductivity sensor, percent", w["co2_pct"] + w["co2_sensor_off_pct"] + 0.03 * (w["humidity_pct"] - 95.0), 4.7, 5.3)
    look("portable infrared CO2 analyser at the sample port, percent", w["co2_pct"] + w["analyser_err_pct"], 4.5, 5.5)
    look("water pan level by eye, ml", w["pan_ml"], 1000.0, 3000.0)
    look("CO2 cylinder pressure gauge, bar", 57.0 * min(1.0, max(0.0, w["cylinder_kg"]) / 2.0), 40.0, 70.0)


def act_s2(w, d):
    stock = max(0.0, w["stock_cells_per_ml"])
    viable = min(1.0, max(0.0, w["viable_frac"]))
    counted = stock * max(0.0, w["count_ratio"])
    d["squares_count"] = counted * 4.0 / 20000.0
    d["counted_viable_frac"] = viable
    d["counted_live_per_ml"] = counted * viable
    dilution = min(1.0, d["target_cells_per_ml"] / max(1.0, d["counted_live_per_ml"]))
    w["seeded_cells"] = stock * viable * dilution * d["seed_ml"] * max(0.0, w["seed_pipette_gain"])


def check_s2(w, d, look):
    look("haemocytometer count over four large squares, cells", d["squares_count"], 60.0, 400.0)
    look("trypan blue excluding fraction", d["counted_viable_frac"], 0.85, 1.0)


def act_s3(w, d):
    hours = min(1000.0, max(0.0, d["attach_set_h"] + w["attach_extra_h"]))
    w["pan_ml"] = w["pan_ml"] - 2.0 * hours
    w["humidity_pct"] = min(w["humidity_pct"], 50.0 + 45.0 * min(1.0, max(0.0, w["pan_ml"]) / 200.0))
    need = 0.005 * hours
    gas = min(1.0, max(0.0, w["cylinder_kg"]) / max(0.000001, need))
    w["cylinder_kg"] = w["cylinder_kg"] - need
    co2 = min(100.0, max(0.04, w["co2_pct"])) * gas + 0.04 * (1.0 - gas)
    if gas < 1.0:
        w["co2_pct"] = 0.04
    off_t = min(100.0, max(-100.0, w["chamber_c"] - 37.0))
    wide = 2.5 if off_t > 0.0 else 5.0
    q_temp = math.exp(-(off_t / wide) * (off_t / wide))
    ph = 6.1 + math.log10(26.0 / (0.0307 * 7.13 * co2))
    q_ph = math.exp(-((ph - 7.45) / 0.6) * ((ph - 7.45) / 0.6))
    tilt = min(90.0, max(-90.0, w["shelf_tilt_deg"]))
    q_tilt = math.exp(-(tilt / 8.0) * (tilt / 8.0))
    surface = min(1.0, max(0.0, w["surface_quality"]))
    d["attached_frac"] = surface * (1.0 - math.exp(-hours / 4.0)) * q_temp * q_ph * q_tilt


def check_s3(w, d, look):
    look("incubator temperature display, C", w["chamber_c"] + w["probe_off_c"], 36.5, 37.5)
    look("incubator CO2 display from thermal conductivity sensor, percent", w["co2_pct"] + w["co2_sensor_off_pct"] + 0.03 * (w["humidity_pct"] - 95.0), 4.7, 5.3)
    look("attached cell cover judged by phase contrast, percent", min(100.0, max(0.0, w["seeded_cells"]) * d["attached_frac"] * 0.000015 / 0.32 * 100.0), 10.0, 40.0)


def act_s4(w, d):
    bath = min(100.0, max(0.0, d["bath_set_c"] - w["bath_off_c"]))
    minutes = min(1000.0, max(0.0, d["warm_set_min"] - w["warm_short_min"]))
    w["medium_c"] = bath + (4.0 - bath) * math.exp(-minutes / 8.0)
    stock = d["stock_label_ug_ml"] * max(0.0, w["stock_active_frac"])
    w["dose_ng_ml"] = stock * d["dose_set_ul"] * max(0.0, w["dose_pipette_gain"]) / d["medium_ml"]


def check_s4(w, d, look):
    bath = min(100.0, max(0.0, d["bath_set_c"] - w["bath_off_c"]))
    look("glass thermometer in the water bath, C", bath + w["bath_thermometer_err_c"], 35.0, 39.0)
    look("volume dialled on the growth factor pipette, ul", d["dose_set_ul"], 9.9, 10.1)


def act_s5(w, d):
    out = min(10000.0, max(0.0, d["out_plan_min"] + w["out_extra_min"]))
    dry = min(10000.0, max(0.0, d["dry_plan_min"] + w["dry_extra_min"]))
    d["timer_min"] = max(0.0, out - w["timer_late_min"])
    w["added_ul"] = d["add_set_ul"] * max(0.0, w["add_pipette_gain"])
    survive = math.exp(-max(0.0, out - 15.0) / 40.0) * math.exp(-max(0.0, dry - 1.0) / 3.0)
    medium = min(100.0, max(-50.0, w["medium_c"]))
    survive = survive * math.exp(-max(0.0, 15.0 - medium) / 20.0) * math.exp(-max(0.0, medium - 41.0) / 2.0)
    kept = 1.0 - min(1.0, max(0.0, w["aspirate_loss_frac"]))
    d["cells_start"] = min(10000000.0, max(0.0, w["seeded_cells"]) * d["attached_frac"] * kept * survive)


def check_s5(w, d, look):
    look("bench timer for plate out of the incubator, min", d["timer_min"], 0.0, 15.0)
    look("medium level in the wells by eye, ul", w["added_ul"] + w["residual_ul"], 80.0, 140.0, stops=False)
    look("cell cover after the change judged by phase contrast, percent", min(100.0, d["cells_start"] * 0.000015 / 0.32 * 100.0), 8.0, 40.0)


def act_s6(w, d):
    hours = min(5000.0, max(0.0, d["grow_set_h"] + w["grow_extra_h"]))
    w["pan_ml"] = w["pan_ml"] - 2.0 * hours
    w["humidity_pct"] = min(w["humidity_pct"], 50.0 + 45.0 * min(1.0, max(0.0, w["pan_ml"]) / 200.0))
    need = 0.005 * hours
    gas = min(1.0, max(0.0, w["cylinder_kg"]) / max(0.000001, need))
    w["cylinder_kg"] = w["cylinder_kg"] - need
    co2 = min(100.0, max(0.04, w["co2_pct"])) * gas + 0.04 * (1.0 - gas)
    if gas < 1.0:
        w["co2_pct"] = 0.04
    off_t = min(100.0, max(-100.0, w["chamber_c"] - 37.0))
    wide = 1.5 if off_t > 0.0 else 2.5
    q_temp = math.exp(-(off_t / wide) * (off_t / wide))
    bicarb = min(1000.0, max(0.01, w["medium_bicarb_mm"]))
    ph = 6.1 + math.log10(bicarb / (0.0307 * 7.13 * co2))
    d["medium_ph"] = ph
    q_ph = math.exp(-((ph - 7.45) / 0.35) * ((ph - 7.45) / 0.35))
    added = min(1000000.0, max(0.0, w["added_ul"]))
    residual = min(1000000.0, max(0.0, w["residual_ul"]))
    volume = added + residual
    humidity = min(100.0, max(0.0, w["humidity_pct"]))
    lost = (100.0 - humidity) * 0.15 * hours / 24.0
    concentrated = min(10.0, volume / max(0.001, volume - lost)) if volume > 0.0 else 10.0
    q_osm = math.exp(-((concentrated - 1.0) / 0.35) * ((concentrated - 1.0) / 0.35))
    fresh = added / max(0.001, volume)
    q_food = min(1.0, added / 60.0)
    door = max(0.0, w["door_open_min"])
    q_door = 1.0 - min(1.0, door * 10.0 / max(1.0, hours * 60.0))
    microbes = min(1000000000.0, max(0.0, w["microbe_cfu"]))
    d["microbe_cover"] = microbes / (microbes + 5.0)
    crowd = d["cells_start"] / (d["cells_start"] + 300.0)
    d["rate_h"] = 0.03 * q_temp * q_ph * q_osm * q_food * q_door * crowd * (1.0 - d["microbe_cover"])
    dose = min(1000000000.0, max(0.0, w["dose_ng_ml"])) * fresh
    d["dose_response"] = dose / (dose + 1.5)
    d["grow_h_done"] = hours


def check_s6(w, d, look):
    look("incubator temperature display, C", w["chamber_c"] + w["probe_off_c"], 36.5, 37.5)
    look("incubator CO2 display from thermal conductivity sensor, percent", w["co2_pct"] + w["co2_sensor_off_pct"] + 0.03 * (w["humidity_pct"] - 95.0), 4.7, 5.3)
    look("medium pH judged from phenol red colour by eye", min(8.2, max(6.6, d["medium_ph"])), 7.0, 7.8)
    look("cloudiness of the medium under the microscope, fraction of full", d["microbe_cover"], 0.0, 0.3)


def act_s7(w, d):
    d["dye_h_done"] = min(1000.0, max(0.0, d["dye_set_h"] + w["dye_extra_h"]))
    dye = min(1000.0, max(0.0, w["dye_pipette_gain"]))
    stray = min(1000000000.0, max(0.0, w["blank_stray_cells"])) + 40000.0 * d["microbe_cover"]
    turned = 1.0 - math.exp(-stray * d["dye_h_done"] * 0.000005 / max(0.001, dye))
    light = dye * (600.0 + 60000.0 * turned)
    d["blank_rfu"] = min(65000.0, max(0.0, light * max(0.0, w["reader_gain"]) + w["reader_off_rfu"]))


def check_s7(w, d, look):
    look("plate reader, medium and dye blank wells, RFU", d["blank_rfu"], 300.0, 1200.0)
    n0 = d["cells_start"]
    cells = 0.0
    if n0 >= 1.0:
        cells = 60000.0 / (1.0 + (60000.0 / n0 - 1.0) * math.exp(-d["rate_h"] * d["grow_h_done"]))
    dye = min(1000.0, max(0.0, w["dye_pipette_gain"]))
    active = cells + 40000.0 * d["microbe_cover"]
    turned = 1.0 - math.exp(-active * d["dye_h_done"] * 0.000005 / max(0.001, dye))
    light = dye * (600.0 + 60000.0 * turned)
    look("plate reader, vehicle wells, RFU", min(65000.0, max(0.0, light * max(0.0, w["reader_gain"]) + w["reader_off_rfu"])), 4000.0, 20000.0)


def result(w, d, effect):
    n0 = d["cells_start"]
    if n0 < 1.0:
        return 0.0
    dye = min(1000.0, max(0.0, w["dye_pipette_gain"]))
    net = []
    for response in (0.0, d["dose_response"]):
        rate = d["rate_h"] * (1.0 + 0.6 * effect * response)
        cells = 60000.0 / (1.0 + (60000.0 / n0 - 1.0) * math.exp(-rate * d["grow_h_done"]))
        active = cells + 40000.0 * d["microbe_cover"]
        turned = 1.0 - math.exp(-active * d["dye_h_done"] * 0.000005 / max(0.001, dye))
        light = dye * (600.0 + 60000.0 * turned)
        raw = min(65000.0, max(0.0, light * max(0.0, w["reader_gain"]) + w["reader_off_rfu"]))
        net.append(raw - d["blank_rfu"])
    if net[0] < 50.0:
        return 0.0
    return net[1] / net[0] - 1.0


FLAT = 0.25
