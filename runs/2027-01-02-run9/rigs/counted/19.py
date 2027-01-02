NAME = "Flow-through tablet dissolution rig (open loop, UV finish)"
SUMMARY = "A tablet sits in a heated flow-through cell while fresh degassed buffer is pumped past it for 30 minutes and the eluate is pooled. The pool is weighed and its drug concentration is read by UV absorbance against a weighed reference standard. The result is the percent of the label claim dissolved in 30 minutes, which is high if the fast-release formulation works and low if it does not."
STEPS = [
    {"id": "s1", "does": "Prepare the phosphate buffer, adjust it to pH 6.8 and degas it under vacuum"},
    {"id": "s2", "does": "Weigh the reference standard, dissolve it and dilute it to the working concentration"},
    {"id": "s3", "does": "Heat the water bath and bring the empty cell to 37 C"},
    {"id": "s4", "does": "Start the piston pump and verify the flow by a timed, weighed collection through the empty cell"},
    {"id": "s5", "does": "Load the glass beads, the weighed tablet and the filter, and close the cell"},
    {"id": "s6", "does": "Pump buffer through the cell for 30 minutes and pool all the eluate"},
    {"id": "s7", "does": "Weigh the pooled eluate, then blank the spectrophotometer and read the standard"},
    {"id": "s8", "does": "Rinse and fill the cuvette with the pooled sample, read its absorbance and calculate percent dissolved"},
]


def start():
    w = {
        "medium_ph": 9.0,
        "ph_meter_off": 0.0,
        "medium_gas_mg_l": 8.5,
        "vacuum_left_frac": 0.4,
        "o2_meter_gain": 1.0,
        "medium_ml": 0.0,
        "std_mg": 0.0,
        "balance_off_mg": 0.0,
        "std_purity": 0.995,
        "std_flask_ml": 100.0,
        "std_pipette_ml": 5.0,
        "std_flask2_ml": 50.0,
        "std_dissolved_frac": 1.0,
        "std_conc_mg_ml": 0.0,
        "bath_c": 21.0,
        "bath_sensor_off_c": 0.0,
        "line_loss_c": 0.5,
        "probe_off_c": 0.0,
        "stroke_ml": 0.16,
        "pump_speed_ratio": 1.0,
        "valve_backflow_frac": 0.0,
        "top_balance_gain": 1.0,
        "stopwatch_ratio": 1.0,
        "tablet_mg": 200.0,
        "tablet_drug_frac": 0.05,
        "beads_g": 0.0,
        "seal_leak_frac": 0.0,
        "filter_resist_bar_min_ml": 0.05,
        "cell_residue_mg": 0.0,
        "run_min": 0.0,
        "timer_ratio": 1.0,
        "pool_spilled_ml": 0.0,
        "pool_ml": 0.0,
        "pool_tare_off_g": 0.0,
        "lamp_counts": 50000.0,
        "dark_counts": 100.0,
        "stray_frac": 0.0005,
        "wavelength_off_nm": 0.0,
        "cuvette_cm": 1.0,
        "rinse_left_frac": 0.1,
        "carryover_frac": 0.0,
        "cuvette_smear_abs": 0.0,
        "sample_haze_abs": 0.0,
    }
    d = {
        "set_ph": 6.8,
        "set_medium_ml": 1000.0,
        "set_std_mg": 20.0,
        "std_weighed_mg": 0.0,
        "purity_entered": 0.995,
        "flask_entered_ml": 100.0,
        "pipette_entered_ml": 5.0,
        "flask2_entered_ml": 50.0,
        "std_conc_entered": 0.0,
        "set_bath_c": 37.5,
        "set_strokes_min": 100.0,
        "strokes_min": 0.0,
        "flow_check_min": 5.0,
        "set_beads_g": 1.0,
        "set_run_min": 30.0,
        "label_mg": 10.0,
        "exposure_min": 0.0,
        "charged_mg": 0.0,
        "residue_mg": 0.0,
        "kept_frac": 0.0,
        "pool_read_ml": 0.0,
        "dark_stored": 0.0,
        "blank_stored": 1.0,
        "std_abs": 0.0,
        "set_rinses": 3.0,
    }
    return w, d


OWNS = {
    "s1": ["medium_ph", "ph_meter_off", "medium_gas_mg_l", "vacuum_left_frac", "o2_meter_gain", "medium_ml"],
    "s2": ["std_mg", "balance_off_mg", "std_purity", "std_flask_ml", "std_pipette_ml", "std_flask2_ml", "std_dissolved_frac", "std_conc_mg_ml"],
    "s3": ["bath_c", "bath_sensor_off_c", "line_loss_c", "probe_off_c"],
    "s4": ["stroke_ml", "pump_speed_ratio", "valve_backflow_frac", "top_balance_gain", "stopwatch_ratio"],
    "s5": ["tablet_mg", "tablet_drug_frac", "beads_g", "seal_leak_frac", "filter_resist_bar_min_ml", "cell_residue_mg"],
    "s6": ["run_min", "timer_ratio", "pool_spilled_ml", "pool_ml"],
    "s7": ["pool_tare_off_g", "lamp_counts", "dark_counts", "stray_frac", "wavelength_off_nm", "cuvette_cm"],
    "s8": ["rinse_left_frac", "carryover_frac", "cuvette_smear_abs", "sample_haze_abs"],
}

TYPICAL = {
    "medium_ph": 0.02,
    "ph_meter_off": 0.02,
    "medium_gas_mg_l": 0.4,
    "vacuum_left_frac": 0.05,
    "o2_meter_gain": 0.03,
    "medium_ml": 10.0,
    "std_mg": 0.05,
    "balance_off_mg": 0.03,
    "std_purity": 0.003,
    "std_flask_ml": 0.1,
    "std_pipette_ml": 0.015,
    "std_flask2_ml": 0.06,
    "std_dissolved_frac": 0.005,
    "std_conc_mg_ml": 0.0001,
    "bath_c": 0.15,
    "bath_sensor_off_c": 0.15,
    "line_loss_c": 0.1,
    "probe_off_c": 0.1,
    "stroke_ml": 0.002,
    "pump_speed_ratio": 0.005,
    "valve_backflow_frac": 0.01,
    "top_balance_gain": 0.001,
    "stopwatch_ratio": 0.003,
    "tablet_mg": 2.0,
    "tablet_drug_frac": 0.0007,
    "beads_g": 0.03,
    "seal_leak_frac": 0.003,
    "filter_resist_bar_min_ml": 0.01,
    "cell_residue_mg": 0.02,
    "run_min": 0.1,
    "timer_ratio": 0.002,
    "pool_spilled_ml": 1.0,
    "pool_ml": 1.0,
    "pool_tare_off_g": 0.3,
    "lamp_counts": 150.0,
    "dark_counts": 10.0,
    "stray_frac": 0.0003,
    "wavelength_off_nm": 0.3,
    "cuvette_cm": 0.005,
    "rinse_left_frac": 0.05,
    "carryover_frac": 0.003,
    "cuvette_smear_abs": 0.002,
    "sample_haze_abs": 0.003,
}

DRIFTS = [
    "medium_ph",
    "medium_gas_mg_l",
    "medium_ml",
    "balance_off_mg",
    "std_conc_mg_ml",
    "bath_c",
    "line_loss_c",
    "probe_off_c",
    "stroke_ml",
    "pump_speed_ratio",
    "valve_backflow_frac",
    "top_balance_gain",
    "seal_leak_frac",
    "filter_resist_bar_min_ml",
    "pool_ml",
    "lamp_counts",
    "dark_counts",
    "wavelength_off_nm",
]

LIMITS = {
    "medium_ph": [0.0, 14.0],
    "ph_meter_off": [-7.0, 7.0],
    "medium_gas_mg_l": [0.0, 15.0],
    "vacuum_left_frac": [0.0, 1.0],
    "o2_meter_gain": [0.0, 3.0],
    "medium_ml": [0.0, 2000.0],
    "std_mg": [0.0, 200.0],
    "balance_off_mg": [-20.0, 20.0],
    "std_purity": [0.0, 1.0],
    "std_flask_ml": [50.0, 110.0],
    "std_pipette_ml": [0.0, 10.0],
    "std_flask2_ml": [25.0, 60.0],
    "std_dissolved_frac": [0.0, 1.0],
    "std_conc_mg_ml": [0.0, 2.0],
    "bath_c": [15.0, 80.0],
    "bath_sensor_off_c": [-20.0, 20.0],
    "line_loss_c": [0.0, 20.0],
    "probe_off_c": [-10.0, 10.0],
    "stroke_ml": [0.0, 0.4],
    "pump_speed_ratio": [0.0, 2.0],
    "valve_backflow_frac": [0.0, 1.0],
    "top_balance_gain": [0.5, 1.5],
    "stopwatch_ratio": [0.5, 1.5],
    "tablet_mg": [0.0, 500.0],
    "tablet_drug_frac": [0.0, 1.0],
    "beads_g": [0.0, 5.0],
    "seal_leak_frac": [0.0, 1.0],
    "filter_resist_bar_min_ml": [0.0, 20.0],
    "cell_residue_mg": [0.0, 10.0],
    "run_min": [0.0, 120.0],
    "timer_ratio": [0.0, 3.0],
    "pool_spilled_ml": [0.0, 1000.0],
    "pool_ml": [0.0, 1000.0],
    "pool_tare_off_g": [-300.0, 300.0],
    "lamp_counts": [0.0, 65000.0],
    "dark_counts": [0.0, 10000.0],
    "stray_frac": [0.0, 1.0],
    "wavelength_off_nm": [-50.0, 50.0],
    "cuvette_cm": [0.1, 2.0],
    "rinse_left_frac": [0.0, 1.0],
    "carryover_frac": [0.0, 1.0],
    "cuvette_smear_abs": [0.0, 3.0],
    "sample_haze_abs": [0.0, 3.0],
}


def act_s1(w, d):
    w["medium_ml"] = d["set_medium_ml"]
    w["medium_ph"] = min(14.0, max(0.0, d["set_ph"] - w["ph_meter_off"]))
    w["medium_gas_mg_l"] = min(15.0, max(0.0, 8.5 * w["vacuum_left_frac"]))


def check_s1(w, d, look):
    look("pH meter in the pH 7.00 check buffer", 7.0 + w["ph_meter_off"], 6.95, 7.05)
    look("pH meter in the finished medium", w["medium_ph"] + w["ph_meter_off"], 6.75, 6.85)
    look("dissolved oxygen meter in the degassed medium, mg/l", w["medium_gas_mg_l"] * w["o2_meter_gain"], 0.0, 5.0)
    look("medium level against the bottle graduations, ml", w["medium_ml"], 900.0, 1100.0)


def act_s2(w, d):
    w["std_mg"] = min(200.0, max(0.0, d["set_std_mg"] - w["balance_off_mg"]))
    d["std_weighed_mg"] = w["std_mg"] + w["balance_off_mg"]
    stock = w["std_mg"] * w["std_purity"] * w["std_dissolved_frac"] / max(1.0, w["std_flask_ml"])
    w["std_conc_mg_ml"] = min(2.0, max(0.0, stock * w["std_pipette_ml"] / max(1.0, w["std_flask2_ml"])))
    stock_entered = d["std_weighed_mg"] * d["purity_entered"] / max(1.0, d["flask_entered_ml"])
    d["std_conc_entered"] = stock_entered * d["pipette_entered_ml"] / max(1.0, d["flask2_entered_ml"])


def check_s2(w, d, look):
    look("analytical balance with the 100 mg check weight, mg", 100.0 + w["balance_off_mg"], 99.9, 100.1)
    look("analytical balance printout for the standard, mg", w["std_mg"] + w["balance_off_mg"], 19.5, 20.5)


def act_s3(w, d):
    w["bath_c"] = min(80.0, max(15.0, d["set_bath_c"] + w["bath_sensor_off_c"]))


def check_s3(w, d, look):
    look("bath controller display, C", w["bath_c"] - w["bath_sensor_off_c"], 37.2, 37.8)
    look("thermometer probe in the cell, C", w["bath_c"] - w["line_loss_c"] + w["probe_off_c"], 36.5, 37.5)


def act_s4(w, d):
    d["strokes_min"] = d["set_strokes_min"]
    back = min(1.0, max(0.0, w["valve_backflow_frac"]))
    flow = max(0.0, d["strokes_min"] * w["pump_speed_ratio"] * w["stroke_ml"]) * (1.0 - back)
    used = flow * max(0.0, d["flow_check_min"] * w["stopwatch_ratio"])
    w["medium_ml"] = max(0.0, w["medium_ml"] - used)


def check_s4(w, d, look):
    back = min(1.0, max(0.0, w["valve_backflow_frac"]))
    flow = max(0.0, d["strokes_min"] * w["pump_speed_ratio"] * w["stroke_ml"]) * (1.0 - back)
    grams = flow * d["flow_check_min"] * w["stopwatch_ratio"] * w["top_balance_gain"]
    look("flow from the timed and weighed collection, ml/min", grams / max(0.1, d["flow_check_min"]), 15.2, 16.8)


def act_s5(w, d):
    w["beads_g"] = min(5.0, max(0.0, d["set_beads_g"] / max(0.1, w["top_balance_gain"])))


def check_s5(w, d, look):
    look("analytical balance reading for the tablet, mg", w["tablet_mg"] + w["balance_off_mg"], 190.0, 210.0)
    look("bead mass on the top-pan balance, g", w["beads_g"] * w["top_balance_gain"], 0.9, 1.1, stops=False)


def act_s6(w, d):
    w["run_min"] = min(120.0, max(0.0, d["set_run_min"] * w["timer_ratio"]))
    back = min(1.0, max(0.0, w["valve_backflow_frac"]))
    flow = max(0.0, d["strokes_min"] * w["pump_speed_ratio"] * w["stroke_ml"]) * (1.0 - back)
    resist = max(0.0, w["filter_resist_bar_min_ml"])
    if flow * resist > 10.0:
        flow = 10.0 / max(1e-9, resist)
    minutes = 0.0
    if flow > 1e-6:
        minutes = min(w["run_min"], max(0.0, w["medium_ml"]) / flow)
    pumped = flow * minutes
    leak = min(1.0, max(0.0, w["seal_leak_frac"]))
    w["pool_ml"] = min(1000.0, max(0.0, pumped * (1.0 - leak) - max(0.0, w["pool_spilled_ml"])))
    d["kept_frac"] = w["pool_ml"] / pumped if pumped > 1e-6 else 0.0
    w["medium_ml"] = max(0.0, w["medium_ml"] - pumped)
    cell_c = min(100.0, max(0.0, w["bath_c"] - w["line_loss_c"]))
    warm = math.exp(0.025 * (cell_c - 37.0))
    ph = min(14.0, max(0.0, w["medium_ph"]))
    ionised = ((1.0 + 10.0 ** (ph - 4.5)) / (1.0 + 10.0 ** 2.3)) ** 0.3
    stirred = (flow / 16.0) ** 0.4
    bubbles = 1.0 / (1.0 + 0.03 * max(0.0, w["medium_gas_mg_l"] - 4.0))
    spread = max(0.3, 1.0 + 0.15 * (1.0 - w["beads_g"]))
    d["exposure_min"] = minutes * warm * ionised * stirred * bubbles * spread
    d["charged_mg"] = max(0.0, w["tablet_mg"]) * min(1.0, max(0.0, w["tablet_drug_frac"]))
    d["residue_mg"] = max(0.0, w["cell_residue_mg"]) if pumped > 1e-6 else 0.0


def check_s6(w, d, look):
    back = min(1.0, max(0.0, w["valve_backflow_frac"]))
    flow = max(0.0, d["strokes_min"] * w["pump_speed_ratio"] * w["stroke_ml"]) * (1.0 - back)
    leak = min(1.0, max(0.0, w["seal_leak_frac"]))
    pressure = min(10.0, flow * (1.0 - leak) * max(0.0, w["filter_resist_bar_min_ml"]))
    look("pump pressure gauge over the run, bar", pressure, 0.2, 3.0)
    look("logged probe temperature at the cell over the run, C", w["bath_c"] - w["line_loss_c"] + w["probe_off_c"], 36.5, 37.5)
    look("run length by the wall clock, min", w["run_min"], 29.0, 31.0, stops=False)
    look("pool level against the bottle graduations, ml", w["pool_ml"], 440.0, 520.0, stops=False)


def act_s7(w, d):
    d["pool_read_ml"] = w["pool_ml"] * w["top_balance_gain"] + w["pool_tare_off_g"]
    lamp = max(0.0, w["lamp_counts"])
    stray = max(0.0, w["stray_frac"])
    d["dark_stored"] = w["dark_counts"]
    d["blank_stored"] = min(65535.0, lamp * (1.0 + stray) + w["dark_counts"])
    shift = min(1000.0, abs(w["wavelength_off_nm"])) / 12.0
    absorptivity = 25.0 * math.exp(-min(700.0, shift * shift))
    true_abs = min(300.0, max(0.0, absorptivity * w["std_conc_mg_ml"] * w["cuvette_cm"]))
    counts = min(65535.0, lamp * (10.0 ** (-true_abs) + stray) + w["dark_counts"])
    light = max(1.0, counts - d["dark_stored"])
    full = max(1.0, d["blank_stored"] - d["dark_stored"])
    d["std_abs"] = -math.log10(light / full)


def check_s7(w, d, look):
    lamp = max(0.0, w["lamp_counts"])
    stray = max(0.0, w["stray_frac"])
    full = max(1.0, d["blank_stored"] - d["dark_stored"])
    blank = min(65535.0, lamp * (1.0 + stray) + w["dark_counts"])
    shift = min(1000.0, abs(w["wavelength_off_nm"])) / 12.0
    absorptivity = 25.0 * math.exp(-min(700.0, shift * shift))
    true_abs = min(300.0, max(0.0, absorptivity * w["std_conc_mg_ml"] * w["cuvette_cm"]))
    counts = min(65535.0, lamp * (10.0 ** (-true_abs) + stray) + w["dark_counts"])
    look("top-pan balance reading of the pooled eluate, as ml", w["pool_ml"] * w["top_balance_gain"] + w["pool_tare_off_g"], 450.0, 510.0)
    look("lamp energy from the self test, counts", lamp, 25000.0, 65000.0)
    look("deuterium line position from the self test, nm", 656.1 + w["wavelength_off_nm"], 655.1, 657.1)
    look("absorbance of the blank read again", -math.log10(max(1.0, blank - d["dark_stored"]) / full), -0.005, 0.005)
    look("absorbance of the standard", -math.log10(max(1.0, counts - d["dark_stored"]) / full), 0.47, 0.53)


def act_s8(w, d):
    left = min(1.0, max(0.0, w["rinse_left_frac"]))
    w["carryover_frac"] = left ** max(0.0, d["set_rinses"])


def check_s8(w, d, look):
    lamp = max(0.0, w["lamp_counts"])
    stray = max(0.0, w["stray_frac"])
    full = max(1.0, d["blank_stored"] - d["dark_stored"])
    dirt = min(300.0, max(0.0, w["cuvette_smear_abs"] + w["sample_haze_abs"]))
    plain = min(65535.0, lamp * (10.0 ** (-dirt) + stray) + w["dark_counts"])
    look("sample absorbance at 400 nm, where the drug does not absorb", -math.log10(max(1.0, plain - d["dark_stored"]) / full), -0.01, 0.02, stops=False)
    shift = min(1000.0, abs(w["wavelength_off_nm"])) / 12.0
    absorptivity = 25.0 * math.exp(-min(700.0, shift * shift))
    true_abs = absorptivity * w["std_conc_mg_ml"] * w["cuvette_cm"] + w["cuvette_smear_abs"]
    true_abs = min(300.0, max(0.0, true_abs))
    counts = min(65535.0, lamp * (10.0 ** (-true_abs) + stray) + w["dark_counts"])
    again = -math.log10(max(1.0, counts - d["dark_stored"]) / full)
    recovery = 100.0 * again / d["std_abs"] if abs(d["std_abs"]) > 1e-6 else 0.0
    look("closing standard as percent of the opening standard", recovery, 98.0, 102.0)


def result(w, d, effect):
    rate = 0.012 + 0.098 * effect
    released = d["charged_mg"] * (1.0 - math.exp(-min(700.0, max(0.0, rate * d["exposure_min"]))))
    collected = (released + d["residue_mg"]) * d["kept_frac"]
    conc = collected / max(1.0, w["pool_ml"])
    carry = min(1.0, max(0.0, w["carryover_frac"]))
    conc = conc * (1.0 - carry) + w["std_conc_mg_ml"] * carry
    shift = min(1000.0, abs(w["wavelength_off_nm"])) / 12.0
    absorptivity = 25.0 * math.exp(-min(700.0, shift * shift))
    true_abs = absorptivity * conc * w["cuvette_cm"] + w["cuvette_smear_abs"] + w["sample_haze_abs"]
    true_abs = min(300.0, max(0.0, true_abs))
    lamp = max(0.0, w["lamp_counts"])
    stray = max(0.0, w["stray_frac"])
    counts = min(65535.0, lamp * (10.0 ** (-true_abs) + stray) + w["dark_counts"])
    full = max(1.0, d["blank_stored"] - d["dark_stored"])
    sample_abs = -math.log10(max(1.0, counts - d["dark_stored"]) / full)
    if abs(d["std_abs"]) < 1e-6:
        return 0.0
    found_mg = sample_abs / d["std_abs"] * d["std_conc_entered"] * d["pool_read_ml"]
    return 100.0 * found_mg / max(0.001, d["label_mg"])


FLAT = 75.0
