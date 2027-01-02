NAME = "Peristaltic pump media exchange on reporter cells"
SUMMARY = "A calibrated peristaltic pump replaces the medium over a dish of fluorescent reporter cells with fresh medium carrying a test compound, while a second pump channel draws the old medium off at a fixed level. The dish is then held overnight in the incubator. The result is the fractional rise in background-subtracted reporter fluorescence over the image taken before the exchange."
STEPS = [
    {"id": "s1", "does": "Calibrate the pump tubing by pumping water into a tared tube for five minutes, weighing it and entering the volume per revolution"},
    {"id": "s2", "does": "Make up fresh medium, pipette in the compound stock and check the pH"},
    {"id": "s3", "does": "Mount the dish of reporter cells, connect the inflow and outflow lines and prime them"},
    {"id": "s4", "does": "Take the baseline fluorescence image and its cell-free background"},
    {"id": "s5", "does": "Close the incubator at 37 C and 5 percent CO2 and start the exchange at 1 ml/min"},
    {"id": "s6", "does": "Stop the pump after 40 minutes, clamp the lines and weigh the waste bottle"},
    {"id": "s7", "does": "Hold the dish for 16 hours, then end the hold and read the incubator logger"},
    {"id": "s8", "does": "Refocus, take the final fluorescence image and calculate the rise over baseline"},
]

def start():
    w = {
        "tube_ml_per_rev": 0.25,
        "pump_speed_err_frac": 0.0,
        "balance_gain_err_frac": 0.0,
        "cal_timer_err_s": 0.0,
        "stock_mm": 10.0,
        "pipette_err_frac": 0.0,
        "medium_ml": 0.0,
        "medium_conc_um": 0.0,
        "medium_ph": 7.4,
        "ph_meter_off": 0.0,
        "cell_viable_frac": 0.95,
        "confluence_frac": 0.7,
        "line_air_ml": 0.0,
        "connector_leak_frac": 0.0,
        "dish_ml": 5.0,
        "lamp_rel": 1.0,
        "camera_offset_counts": 100.0,
        "base_focus_err_um": 0.0,
        "medium_glow_counts": 50.0,
        "tube_slip_frac": 0.0,
        "outflow_ratio": 1.2,
        "flow_ml_min": 0.0,
        "incubator_off_c": 0.0,
        "incubator_c": 37.0,
        "co2_off_pct": 0.0,
        "co2_pct": 5.0,
        "exchange_timer_err_min": 0.0,
        "dish_conc_um": 0.0,
        "dish_ph": 7.4,
        "cells_attached_frac": 1.0,
        "waste_ml": 0.0,
        "hold_err_h": 0.0,
        "evaporated_ml": 0.2,
        "logger_off_c": 0.0,
        "contamination_frac": 0.0,
        "final_focus_err_um": 0.0,
        "bleach_frac": 0.0,
        "ambient_counts": 0.0,
        "exposure_err_frac": 0.0,
    }
    d = {
        "cal_rpm": 4.0,
        "cal_min": 5.0,
        "cal_g": 0.0,
        "cal_ml_per_rev": 0.25,
        "set_flow_ml_min": 1.0,
        "run_rpm": 0.0,
        "set_medium_ml": 150.0,
        "set_stock_ul": 150.0,
        "old_medium_ph": 7.4,
        "base_counts": 0.0,
        "base_bg_counts": 0.0,
        "set_temp_c": 37.0,
        "set_co2_pct": 5.0,
        "set_exchange_min": 40.0,
        "set_hold_h": 16.0,
        "health": 0.0,
        "response": 0.0,
        "final_bg_counts": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["tube_ml_per_rev", "pump_speed_err_frac", "balance_gain_err_frac", "cal_timer_err_s"],
    "s2": ["stock_mm", "pipette_err_frac", "medium_ml", "medium_conc_um", "medium_ph", "ph_meter_off"],
    "s3": ["cell_viable_frac", "confluence_frac", "line_air_ml", "connector_leak_frac", "dish_ml"],
    "s4": ["lamp_rel", "camera_offset_counts", "base_focus_err_um", "medium_glow_counts"],
    "s5": ["tube_slip_frac", "outflow_ratio", "flow_ml_min", "incubator_off_c", "incubator_c", "co2_off_pct", "co2_pct"],
    "s6": ["exchange_timer_err_min", "dish_conc_um", "dish_ph", "cells_attached_frac", "waste_ml"],
    "s7": ["hold_err_h", "evaporated_ml", "logger_off_c", "contamination_frac"],
    "s8": ["final_focus_err_um", "bleach_frac", "ambient_counts", "exposure_err_frac"],
}

TYPICAL = {
    "tube_ml_per_rev": 0.01,
    "pump_speed_err_frac": 0.01,
    "balance_gain_err_frac": 0.001,
    "cal_timer_err_s": 1.0,
    "stock_mm": 0.3,
    "pipette_err_frac": 0.01,
    "medium_ml": 2.0,
    "medium_conc_um": 0.3,
    "medium_ph": 0.05,
    "ph_meter_off": 0.03,
    "cell_viable_frac": 0.03,
    "confluence_frac": 0.05,
    "line_air_ml": 0.05,
    "connector_leak_frac": 0.01,
    "dish_ml": 0.3,
    "lamp_rel": 0.03,
    "camera_offset_counts": 2.0,
    "base_focus_err_um": 2.0,
    "medium_glow_counts": 5.0,
    "tube_slip_frac": 0.02,
    "outflow_ratio": 0.05,
    "flow_ml_min": 0.03,
    "incubator_off_c": 0.2,
    "incubator_c": 0.2,
    "co2_off_pct": 0.2,
    "co2_pct": 0.2,
    "exchange_timer_err_min": 0.5,
    "dish_conc_um": 0.3,
    "dish_ph": 0.05,
    "cells_attached_frac": 0.03,
    "waste_ml": 0.5,
    "hold_err_h": 0.25,
    "evaporated_ml": 0.1,
    "logger_off_c": 0.2,
    "contamination_frac": 0.01,
    "final_focus_err_um": 2.0,
    "bleach_frac": 0.02,
    "ambient_counts": 3.0,
    "exposure_err_frac": 0.01,
}

DRIFTS = [
    "tube_ml_per_rev",
    "pump_speed_err_frac",
    "balance_gain_err_frac",
    "medium_ml",
    "medium_conc_um",
    "medium_ph",
    "cell_viable_frac",
    "confluence_frac",
    "line_air_ml",
    "connector_leak_frac",
    "dish_ml",
    "lamp_rel",
    "camera_offset_counts",
    "medium_glow_counts",
    "outflow_ratio",
    "flow_ml_min",
    "incubator_c",
    "co2_pct",
    "dish_conc_um",
    "dish_ph",
    "cells_attached_frac",
]

LIMITS = {
    "tube_ml_per_rev": [0.0, 1.0],
    "pump_speed_err_frac": [-1.0, 0.5],
    "balance_gain_err_frac": [-0.5, 0.5],
    "cal_timer_err_s": [-300.0, 600.0],
    "stock_mm": [0.0, 100.0],
    "pipette_err_frac": [-1.0, 1.0],
    "medium_ml": [0.0, 500.0],
    "medium_conc_um": [0.0, 1000.0],
    "medium_ph": [0.0, 14.0],
    "ph_meter_off": [-3.0, 3.0],
    "cell_viable_frac": [0.0, 1.0],
    "confluence_frac": [0.0, 1.0],
    "line_air_ml": [0.0, 5.0],
    "connector_leak_frac": [0.0, 1.0],
    "dish_ml": [0.0, 12.0],
    "lamp_rel": [0.0, 2.0],
    "camera_offset_counts": [0.0, 1000.0],
    "base_focus_err_um": [-500.0, 500.0],
    "medium_glow_counts": [0.0, 2000.0],
    "tube_slip_frac": [0.0, 1.0],
    "outflow_ratio": [0.0, 3.0],
    "flow_ml_min": [0.0, 150.0],
    "incubator_off_c": [-15.0, 15.0],
    "incubator_c": [15.0, 50.0],
    "co2_off_pct": [-5.0, 5.0],
    "co2_pct": [0.0, 20.0],
    "exchange_timer_err_min": [-40.0, 600.0],
    "dish_conc_um": [0.0, 1000.0],
    "dish_ph": [0.0, 14.0],
    "cells_attached_frac": [0.0, 1.0],
    "waste_ml": [0.0, 500.0],
    "hold_err_h": [-16.0, 72.0],
    "evaporated_ml": [0.0, 12.0],
    "logger_off_c": [-10.0, 10.0],
    "contamination_frac": [0.0, 1.0],
    "final_focus_err_um": [-500.0, 500.0],
    "bleach_frac": [0.0, 1.0],
    "ambient_counts": [0.0, 4000.0],
    "exposure_err_frac": [-1.0, 1.0],
}

def act_s1(w, d):
    minutes = max(0.0, d["cal_min"] + w["cal_timer_err_s"] / 60.0)
    revs = d["cal_rpm"] * max(0.0, 1.0 + w["pump_speed_err_frac"]) * minutes
    grams = max(0.0, w["tube_ml_per_rev"]) * revs
    d["cal_g"] = grams * max(0.0, 1.0 + w["balance_gain_err_frac"])
    d["cal_ml_per_rev"] = max(0.001, d["cal_g"] / (d["cal_rpm"] * d["cal_min"]))
    d["run_rpm"] = min(100.0, max(0.1, d["set_flow_ml_min"] / d["cal_ml_per_rev"]))

def check_s1(w, d, look):
    look("calibration water on the balance, g", d["cal_g"], 4.5, 5.5)

def act_s2(w, d):
    w["medium_ml"] = d["set_medium_ml"]
    added_ul = d["set_stock_ul"] * max(0.0, 1.0 + w["pipette_err_frac"])
    w["medium_conc_um"] = min(1000.0, max(0.0, w["stock_mm"]) * added_ul / d["set_medium_ml"])

def check_s2(w, d, look):
    look("pH meter in the fresh medium", w["medium_ph"] + w["ph_meter_off"], 7.25, 7.55)
    look("medium level on the bottle graduations, ml", w["medium_ml"], 135.0, 165.0, stops=False)

def act_s3(w, d):
    pass

def check_s3(w, d, look):
    look("confluence judged under phase contrast, fraction", w["confluence_frac"], 0.5, 0.9)
    look("air seen in the clear inflow line, ml", w["line_air_ml"], 0.0, 0.3)
    look("medium level against the dish mark, ml", w["dish_ml"], 4.0, 6.0)

def act_s4(w, d):
    lamp = max(0.0, w["lamp_rel"])
    blur = w["base_focus_err_um"] / 15.0
    cells = max(0.0, w["confluence_frac"]) * max(0.0, w["cell_viable_frac"])
    background = w["camera_offset_counts"] + lamp * w["medium_glow_counts"]
    signal = 600.0 * lamp * cells / (1.0 + blur * blur)
    d["base_bg_counts"] = min(4095.0, max(0.0, background))
    d["base_counts"] = min(4095.0, max(0.0, background + signal))

def check_s4(w, d, look):
    look("baseline field minus background, counts", d["base_counts"] - d["base_bg_counts"], 250.0, 600.0)
    look("cell-free background, counts", d["base_bg_counts"], 100.0, 220.0)
    look("fluorescent reference slide, counts", min(4095.0, max(0.0, w["camera_offset_counts"] + 1000.0 * w["lamp_rel"])), 950.0, 1250.0)

def act_s5(w, d):
    speed = d["run_rpm"] * max(0.0, 1.0 + w["pump_speed_err_frac"])
    grip = min(1.0, max(0.0, 1.0 - w["tube_slip_frac"]))
    w["flow_ml_min"] = min(150.0, max(0.0, w["tube_ml_per_rev"]) * speed * grip)
    w["incubator_c"] = min(50.0, max(15.0, d["set_temp_c"] - w["incubator_off_c"]))
    w["co2_pct"] = min(20.0, max(0.0, d["set_co2_pct"] - w["co2_off_pct"]))

def check_s5(w, d, look):
    look("flow shown by the pump from speed and stored calibration, ml/min", d["run_rpm"] * d["cal_ml_per_rev"], 0.95, 1.05)
    look("incubator temperature display, C", w["incubator_c"] + w["incubator_off_c"], 36.5, 37.5)
    look("incubator CO2 display, percent", w["co2_pct"] + w["co2_off_pct"], 4.5, 5.5)

def act_s6(w, d):
    minutes = max(0.0, d["set_exchange_min"] + w["exchange_timer_err_min"])
    flow = max(0.0, w["flow_ml_min"])
    drawn = min(max(0.0, w["medium_ml"]), flow * minutes)
    passed = min(1.0, max(0.0, 1.0 - w["connector_leak_frac"]))
    air = max(0.0, w["line_air_ml"])
    delivered = max(0.0, drawn * passed - air)
    fresh = 1.0 - math.exp(-delivered / max(0.1, w["dish_ml"]))
    removed = min(1.0, max(0.0, w["outflow_ratio"]))
    w["medium_ml"] = max(0.0, w["medium_ml"] - drawn)
    w["dish_conc_um"] = max(0.0, w["medium_conc_um"]) * fresh
    w["dish_ph"] = w["medium_ph"] * fresh + d["old_medium_ph"] * (1.0 - fresh)
    w["waste_ml"] = delivered * removed
    w["dish_ml"] = min(12.0, max(0.0, w["dish_ml"] + delivered * (1.0 - removed)))
    shear = flow / 10.0
    w["cells_attached_frac"] = (1.0 / (1.0 + shear * shear * shear * shear)) * (1.0 - 0.5 * min(1.0, air / 2.0))

def check_s6(w, d, look):
    look("waste collected on the balance, g", w["waste_ml"] * max(0.0, 1.0 + w["balance_gain_err_frac"]), 34.0, 46.0)
    look("medium level against the dish mark after the exchange, ml", w["dish_ml"], 4.0, 6.0)

def act_s7(w, d):
    hours = max(0.0, d["set_hold_h"] + w["hold_err_h"])
    conc = max(0.0, w["dish_conc_um"])
    volume = max(0.0, w["dish_ml"])
    left = max(0.0, volume - max(0.0, w["evaporated_ml"]))
    concentrated = (max(0.1, volume) / max(0.1, left) - 1.0) / 0.4
    warm = (w["incubator_c"] - 37.0) / 3.0
    acid = (w["dish_ph"] - math.log10(max(0.05, w["co2_pct"]) / 5.0) - 7.4) / 0.4
    toxic = conc / 100.0
    clean = min(1.0, max(0.0, 1.0 - w["contamination_frac"]))
    d["health"] = math.exp(-warm * warm) * math.exp(-acid * acid) * math.exp(-concentrated * concentrated) * clean / (1.0 + toxic * toxic)
    d["response"] = 2.0 * d["health"] * conc / (conc + 1.0) * (1.0 - math.exp(-hours / 6.0))
    w["dish_ml"] = left

def check_s7(w, d, look):
    look("independent logger probe over the hold, C", w["incubator_c"] + w["logger_off_c"], 36.0, 38.0)
    look("incubator CO2 display at the end of the hold, percent", w["co2_pct"] + w["co2_off_pct"], 4.5, 5.5)
    look("haze in the medium judged by eye, fraction", w["contamination_frac"], 0.0, 0.3)

def act_s8(w, d):
    light = max(0.0, w["lamp_rel"]) * max(0.0, 1.0 + w["exposure_err_frac"])
    background = w["camera_offset_counts"] + light * w["medium_glow_counts"] + w["ambient_counts"]
    d["final_bg_counts"] = min(4095.0, max(0.0, background))

def check_s8(w, d, look):
    look("cell-free background in the final image, counts", d["final_bg_counts"], 100.0, 220.0)
    look("cell cover judged under phase contrast, fraction", w["confluence_frac"] * w["cells_attached_frac"], 0.45, 0.95)
    light = max(0.0, w["lamp_rel"]) * max(0.0, 1.0 + w["exposure_err_frac"])
    look("fluorescent reference slide at the end, counts", min(4095.0, max(0.0, w["camera_offset_counts"] + 1000.0 * light + w["ambient_counts"])), 950.0, 1250.0, stops=False)

def result(w, d, effect):
    light = max(0.0, w["lamp_rel"]) * max(0.0, 1.0 + w["exposure_err_frac"])
    blur = w["final_focus_err_um"] / 15.0
    cells = max(0.0, w["confluence_frac"]) * max(0.0, w["cell_viable_frac"]) * max(0.0, w["cells_attached_frac"])
    kept = min(1.0, max(0.0, 1.0 - w["bleach_frac"]))
    reporter = (0.5 + 0.5 * d["health"]) * (1.0 + effect * d["response"])
    signal = 600.0 * light * cells * kept * reporter / (1.0 + blur * blur)
    background = w["camera_offset_counts"] + light * w["medium_glow_counts"] + w["ambient_counts"]
    final_counts = min(4095.0, max(0.0, background + signal))
    final_net = final_counts - d["final_bg_counts"]
    base_net = max(20.0, d["base_counts"] - d["base_bg_counts"])
    return final_net / base_net - 1.0

FLAT = 0.6
