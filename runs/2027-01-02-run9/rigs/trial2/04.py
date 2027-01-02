NAME = "pH-stat lipase titration"
SUMMARY = "An autotitrator holds a stirred tributyrin emulsion at pH 8.00 and 37 C by adding dilute sodium hydroxide while a lipase preparation releases butyric acid. The rate of base addition over ten minutes, less the blank rate, is divided by the protein added to give the specific activity in micromoles per minute per mg."
STEPS = [
    {"id": "s1", "does": "Fill the autotitrator burette with 0.1 M sodium hydroxide and purge the dosing line"},
    {"id": "s2", "does": "Calibrate the pH electrode in pH 7.00 and pH 10.01 buffers"},
    {"id": "s3", "does": "Weigh potassium hydrogen phthalate and titrate it to standardise the sodium hydroxide"},
    {"id": "s4", "does": "Charge the jacketed vessel with 25 ml of buffered tributyrin emulsion, start the stirrer and warm to 37 C"},
    {"id": "s5", "does": "Start the nitrogen blanket, bring the emulsion to pH 8.00 and record the blank rate for five minutes"},
    {"id": "s6", "does": "Pipette 50 microlitres of the ice-cold lipase stock into the vessel"},
    {"id": "s7", "does": "Hold pH 8.00 for ten minutes while the titrator records the base added"},
    {"id": "s8", "does": "Measure the protein in the lipase stock at 280 nm, recheck the electrode in pH 7 buffer and read the specific activity"}
]

def start():
    w = {
        "naoh_bottle_M": 0.1,
        "carbonated_frac": 0.002,
        "naoh_M": 0.1,
        "burette_gain": 1.0,
        "line_air_ml": 0.5,
        "tip_seep_ul_min": 0.0,
        "electrode_mv": -4.0,
        "electrode_slope_frac": 0.985,
        "electrode_lag_s": 5.0,
        "buffer7_ph": 7.0,
        "buffer10_ph": 10.01,
        "buffer_c": 25.0,
        "probe_off_c": 0.0,
        "khp_mg": 0.0,
        "balance_off_mg": 0.0,
        "khp_purity_frac": 0.9995,
        "water_co2_umol": 0.5,
        "vessel_ml": 0.0,
        "cylinder_err_ml": 0.0,
        "substrate_mM": 20.0,
        "droplet_um": 3.0,
        "buffer_mM": 2.0,
        "vessel_c": 22.0,
        "circulator_off_c": 0.0,
        "jacket_loss_c": 0.3,
        "stir_rpm": 0.0,
        "stir_coupling_frac": 1.0,
        "vessel_ph": 6.8,
        "junction_mv": 0.0,
        "n2_ml_min": 50.0,
        "room_co2_ppm": 450.0,
        "ester_self_umol_min": 0.05,
        "enzyme_ml": 0.0,
        "pipette_err_ml": 0.0,
        "enzyme_mg_ml": 0.5,
        "ice_c": 2.0,
        "enzyme_live_frac": 1.0,
        "foam_loss_frac": 0.01,
        "plunger_slip_frac": 0.0,
        "clock_gain": 1.0,
        "cuvette_path_cm": 1.0,
        "spec_gain": 1.0,
        "spec_zero_a": 0.0,
        "stock_haze_a": 0.005
    }
    d = {
        "purge_left_frac": 0.002,
        "cal_zero_mv": 0.0,
        "cal_slope_frac": 1.0,
        "buffer_low_ph": 7.0,
        "buffer_high_ph": 10.01,
        "khp_read_mg": 60.0,
        "naoh_cert_M": 0.1,
        "vessel_set_ml": 25.0,
        "circulator_set_c": 37.3,
        "stir_set_rpm": 600.0,
        "ph_set": 8.0,
        "blank_min": 5.0,
        "blank_ml_min": 0.0,
        "enzyme_set_ml": 0.05,
        "ice_hold_min": 60.0,
        "run_min": 10.0,
        "acid_if_active_umol": 0.0,
        "net_background_umol": 0.0,
        "run_titrant_M": 0.1,
        "run_bubble_ml": 0.0,
        "protein_mg_ml": 0.5,
        "extinction_ml_mg_cm": 1.3
    }
    return w, d

OWNS = {
    "s1": ["naoh_bottle_M", "carbonated_frac", "naoh_M", "line_air_ml"],
    "s2": ["electrode_mv", "electrode_slope_frac", "electrode_lag_s", "buffer7_ph", "buffer10_ph", "buffer_c", "probe_off_c"],
    "s3": ["burette_gain", "khp_mg", "balance_off_mg", "khp_purity_frac", "water_co2_umol"],
    "s4": ["vessel_ml", "cylinder_err_ml", "vessel_c", "circulator_off_c", "jacket_loss_c", "stir_rpm", "stir_coupling_frac"],
    "s5": ["vessel_ph", "junction_mv", "n2_ml_min", "room_co2_ppm", "ester_self_umol_min", "tip_seep_ul_min", "buffer_mM"],
    "s6": ["enzyme_ml", "pipette_err_ml", "ice_c", "enzyme_live_frac"],
    "s7": ["substrate_mM", "droplet_um", "enzyme_mg_ml", "foam_loss_frac", "plunger_slip_frac", "clock_gain"],
    "s8": ["cuvette_path_cm", "spec_gain", "spec_zero_a", "stock_haze_a"]
}

TYPICAL = {
    "naoh_bottle_M": 0.001,
    "carbonated_frac": 0.003,
    "naoh_M": 0.0005,
    "burette_gain": 0.002,
    "line_air_ml": 0.002,
    "tip_seep_ul_min": 0.1,
    "electrode_mv": 1.0,
    "electrode_slope_frac": 0.005,
    "electrode_lag_s": 2.0,
    "buffer7_ph": 0.01,
    "buffer10_ph": 0.02,
    "buffer_c": 1.0,
    "probe_off_c": 0.2,
    "khp_mg": 0.1,
    "balance_off_mg": 0.05,
    "khp_purity_frac": 0.0005,
    "water_co2_umol": 0.3,
    "vessel_ml": 0.3,
    "cylinder_err_ml": 0.3,
    "substrate_mM": 1.0,
    "droplet_um": 0.5,
    "buffer_mM": 0.1,
    "vessel_c": 0.2,
    "circulator_off_c": 0.2,
    "jacket_loss_c": 0.1,
    "stir_rpm": 20.0,
    "stir_coupling_frac": 0.02,
    "vessel_ph": 0.02,
    "junction_mv": 1.0,
    "n2_ml_min": 5.0,
    "room_co2_ppm": 100.0,
    "ester_self_umol_min": 0.02,
    "enzyme_ml": 0.0005,
    "pipette_err_ml": 0.0005,
    "enzyme_mg_ml": 0.02,
    "ice_c": 1.0,
    "enzyme_live_frac": 0.03,
    "foam_loss_frac": 0.01,
    "plunger_slip_frac": 0.002,
    "clock_gain": 0.0005,
    "cuvette_path_cm": 0.005,
    "spec_gain": 0.005,
    "spec_zero_a": 0.003,
    "stock_haze_a": 0.005
}

DRIFTS = [
    "naoh_M", "line_air_ml", "tip_seep_ul_min",
    "electrode_mv", "electrode_slope_frac", "electrode_lag_s", "buffer7_ph", "probe_off_c",
    "vessel_ml", "vessel_c", "stir_rpm", "droplet_um",
    "vessel_ph", "junction_mv", "n2_ml_min", "room_co2_ppm",
    "enzyme_live_frac", "spec_zero_a"
]

LIMITS = {
    "naoh_bottle_M": [0.0, 10.0],
    "carbonated_frac": [0.0, 1.0],
    "naoh_M": [0.0, 10.0],
    "burette_gain": [0.0, 1.2],
    "line_air_ml": [0.0, 2.0],
    "tip_seep_ul_min": [0.0, 100.0],
    "electrode_mv": [-500.0, 500.0],
    "electrode_slope_frac": [0.0, 1.05],
    "electrode_lag_s": [0.5, 600.0],
    "buffer7_ph": [2.0, 12.0],
    "buffer10_ph": [2.0, 12.0],
    "buffer_c": [5.0, 45.0],
    "probe_off_c": [-20.0, 20.0],
    "khp_mg": [0.0, 200.0],
    "balance_off_mg": [-50.0, 50.0],
    "khp_purity_frac": [0.0, 1.0],
    "water_co2_umol": [0.0, 50.0],
    "vessel_ml": [0.0, 50.0],
    "cylinder_err_ml": [-25.0, 25.0],
    "substrate_mM": [0.0, 200.0],
    "droplet_um": [0.1, 2000.0],
    "buffer_mM": [0.0, 200.0],
    "vessel_c": [5.0, 95.0],
    "circulator_off_c": [-30.0, 55.0],
    "jacket_loss_c": [0.0, 15.0],
    "stir_rpm": [0.0, 2000.0],
    "stir_coupling_frac": [0.0, 1.0],
    "vessel_ph": [2.0, 12.8],
    "junction_mv": [-100.0, 100.0],
    "n2_ml_min": [0.0, 500.0],
    "room_co2_ppm": [350.0, 10000.0],
    "ester_self_umol_min": [0.0, 5.0],
    "enzyme_ml": [0.0, 0.2],
    "pipette_err_ml": [-0.05, 0.15],
    "enzyme_mg_ml": [0.0, 50.0],
    "ice_c": [0.0, 40.0],
    "enzyme_live_frac": [0.0, 1.0],
    "foam_loss_frac": [0.0, 1.0],
    "plunger_slip_frac": [0.0, 1.0],
    "clock_gain": [0.9, 1.1],
    "cuvette_path_cm": [0.1, 1.1],
    "spec_gain": [0.0, 2.0],
    "spec_zero_a": [-1.0, 3.0],
    "stock_haze_a": [0.0, 3.0]
}

def act_s1(w, d):
    w["naoh_M"] = max(0.0, w["naoh_bottle_M"] * (1.0 - w["carbonated_frac"]))
    w["line_air_ml"] = max(0.0, w["line_air_ml"] * d["purge_left_frac"])

def check_s1(w, d, look):
    look("length of bubbles seen in the 1 mm bore dosing tube, mm", w["line_air_ml"] / 0.000785, 0.0, 5.0)

def act_s2(w, d):
    true_s = 0.19842 * max(1.0, w["buffer_c"] + 273.15)
    meter_s = 0.19842 * max(1.0, w["buffer_c"] + w["probe_off_c"] + 273.15)
    e_low = w["electrode_mv"] - w["electrode_slope_frac"] * true_s * (w["buffer7_ph"] - 7.0)
    e_high = w["electrode_mv"] - w["electrode_slope_frac"] * true_s * (w["buffer10_ph"] - 7.0)
    span = d["buffer_high_ph"] - d["buffer_low_ph"]
    d["cal_slope_frac"] = max(0.05, (e_low - e_high) / (span * meter_s))
    d["cal_zero_mv"] = e_low + d["cal_slope_frac"] * meter_s * (d["buffer_low_ph"] - 7.0)

def check_s2(w, d, look):
    look("electrode slope from the calibration, percent of theory", 100.0 * d["cal_slope_frac"], 95.0, 102.0)
    look("electrode zero from the calibration, mV", d["cal_zero_mv"], -30.0, 30.0)
    look("time for the reading to settle in the second buffer, s", 5.0 * w["electrode_lag_s"], 0.0, 90.0)
    look("buffer temperature on the titrator probe, C", w["buffer_c"] + w["probe_off_c"], 20.0, 30.0)

def act_s3(w, d):
    w["khp_mg"] = max(0.0, d["khp_read_mg"] - w["balance_off_mg"])
    acid_mmol = w["khp_mg"] * w["khp_purity_frac"] / 204.22 + w["water_co2_umol"] / 1000.0
    strength = max(0.00001, w["naoh_M"] * w["burette_gain"])
    shown_ml = min(10.0, max(0.0, acid_mmol) / strength + max(0.0, w["line_air_ml"]))
    w["line_air_ml"] = 0.0
    d["naoh_cert_M"] = d["khp_read_mg"] / 204.22 / max(0.01, shown_ml)

def check_s3(w, d, look):
    look("100 mg check weight on the balance, mg", 100.0 + w["balance_off_mg"], 99.8, 100.2)
    look("sodium hydroxide concentration from the phthalate titration, M", d["naoh_cert_M"], 0.095, 0.105)

def act_s4(w, d):
    w["vessel_ml"] = min(50.0, max(0.0, d["vessel_set_ml"] + w["cylinder_err_ml"]))
    w["vessel_c"] = min(95.0, max(5.0, d["circulator_set_c"] + w["circulator_off_c"] - w["jacket_loss_c"]))
    w["stir_rpm"] = max(0.0, d["stir_set_rpm"] * w["stir_coupling_frac"])

def check_s4(w, d, look):
    look("vessel temperature on the titrator probe, C", w["vessel_c"] + w["probe_off_c"], 36.5, 37.5)
    look("depth of the stirring vortex judged by eye, mm", 5.0 * (w["stir_rpm"] / 600.0) * (w["stir_rpm"] / 600.0), 2.0, 10.0)
    look("liquid level against the vessel graduations, ml", w["vessel_ml"], 22.0, 28.0)

def act_s5(w, d):
    true_s = 0.19842 * max(1.0, w["vessel_c"] + 273.15)
    meter_s = 0.19842 * max(1.0, w["vessel_c"] + w["probe_off_c"] + 273.15)
    e_set = d["cal_zero_mv"] - d["cal_slope_frac"] * meter_s * (d["ph_set"] - 7.0)
    held_ph = 7.0 + (w["electrode_mv"] + w["junction_mv"] - e_set) / (max(0.05, w["electrode_slope_frac"]) * true_s)
    held_ph = min(12.5, max(2.0, held_ph))
    w["line_air_ml"] = 0.0
    shielding = math.exp(-min(50.0, max(0.0, w["n2_ml_min"]) / 25.0))
    co2_acid = 0.2 * max(0.0, w["room_co2_ppm"]) / 450.0 * shielding
    seep_base = w["tip_seep_ul_min"] * w["naoh_M"]
    net = co2_acid + w["ester_self_umol_min"] - seep_base
    capacity = max(0.1, (0.55 * max(0.0, w["buffer_mM"]) + 0.05) * max(0.0, w["vessel_ml"]))
    climb = max(0.0, -net) * d["blank_min"] / capacity
    w["vessel_ph"] = min(12.5, max(w["vessel_ph"], held_ph) + climb)
    strength = max(0.00001, w["naoh_M"] * w["burette_gain"])
    d["blank_ml_min"] = min(5.0, max(0.0, net) / 1000.0 / strength)

def check_s5(w, d, look):
    true_s = 0.19842 * max(1.0, w["vessel_c"] + 273.15)
    meter_s = 0.19842 * max(1.0, w["vessel_c"] + w["probe_off_c"] + 273.15)
    e = w["electrode_mv"] + w["junction_mv"] - w["electrode_slope_frac"] * true_s * (w["vessel_ph"] - 7.0)
    look("vessel pH on the titrator at the end of the blank", 7.0 + (d["cal_zero_mv"] - e) / (d["cal_slope_frac"] * meter_s), 7.95, 8.05)
    look("blank rate of base addition, ml/min", d["blank_ml_min"], 0.0, 0.005)
    look("nitrogen flow on the rotameter, ml/min", w["n2_ml_min"], 30.0, 80.0)

def act_s6(w, d):
    w["enzyme_ml"] = max(0.0, d["enzyme_set_ml"] + w["pipette_err_ml"])
    warm = min(80.0, max(0.0, w["ice_c"]))
    loss_rate = 0.0002 * math.pow(2.0, (warm - 4.0) / 5.0)
    w["enzyme_live_frac"] = w["enzyme_live_frac"] * math.exp(-loss_rate * d["ice_hold_min"])

def check_s6(w, d, look):
    look("thermometer in the ice bucket holding the stock, C", w["ice_c"], 0.0, 6.0)
    look("length of bubbles seen in the dosing tube before the run, mm", w["line_air_ml"] / 0.000785, 0.0, 5.0)

def act_s7(w, d):
    minutes = d["run_min"] * max(0.01, w["clock_gain"])
    true_s = 0.19842 * max(1.0, w["vessel_c"] + 273.15)
    meter_s = 0.19842 * max(1.0, w["vessel_c"] + w["probe_off_c"] + 273.15)
    e_set = d["cal_zero_mv"] - d["cal_slope_frac"] * meter_s * (d["ph_set"] - 7.0)
    held_ph = 7.0 + (w["electrode_mv"] + w["junction_mv"] - e_set) / (max(0.05, w["electrode_slope_frac"]) * true_s)
    held_ph = min(12.5, max(2.0, held_ph))
    capacity = max(0.0, (0.55 * max(0.0, w["buffer_mM"]) + 0.05) * max(0.0, w["vessel_ml"]))
    deficit = (w["vessel_ph"] - held_ph) * capacity
    w["vessel_ph"] = min(12.5, max(w["vessel_ph"], held_ph))
    ph = w["vessel_ph"]
    temp = min(100.0, max(0.0, w["vessel_c"]))
    temp_factor = math.pow(2.0, (temp - 37.0) / 10.0) / (1.0 + math.exp((temp - 50.0) / 2.0))
    ph_factor = math.exp(-((ph - 8.0) / 1.2) * ((ph - 8.0) / 1.2))
    ionised = 1.0 / (1.0 + math.pow(10.0, 4.8 - ph))
    area = max(0.0, w["substrate_mM"]) / 20.0 * 3.0 / max(0.05, w["droplet_um"])
    area_factor = 1.2 * area / (area + 0.2)
    mixing = min(1.0, max(0.0, w["stir_rpm"]) / 300.0)
    live_mg = max(0.0, w["enzyme_ml"] * w["enzyme_mg_ml"] * w["enzyme_live_frac"] * (1.0 - w["foam_loss_frac"]))
    released = 160.0 * live_mg * temp_factor * ph_factor * area_factor * mixing * minutes
    released = min(released, max(0.0, w["substrate_mM"] * w["vessel_ml"]))
    followed = 1.0 - min(1.0, max(0.0, w["electrode_lag_s"]) / (60.0 * minutes))
    d["acid_if_active_umol"] = released * ionised * followed
    shielding = math.exp(-min(50.0, max(0.0, w["n2_ml_min"]) / 25.0))
    co2_acid = 0.2 * max(0.0, w["room_co2_ppm"]) / 450.0 * shielding
    seep_base = w["tip_seep_ul_min"] * w["naoh_M"]
    d["net_background_umol"] = (co2_acid + w["ester_self_umol_min"] - seep_base) * minutes - deficit
    d["run_titrant_M"] = max(0.00001, w["naoh_M"] * w["burette_gain"] * (1.0 - w["plunger_slip_frac"]))
    d["run_bubble_ml"] = max(0.0, w["line_air_ml"])
    w["line_air_ml"] = 0.0

def check_s7(w, d, look):
    true_s = 0.19842 * max(1.0, w["vessel_c"] + 273.15)
    meter_s = 0.19842 * max(1.0, w["vessel_c"] + w["probe_off_c"] + 273.15)
    e = w["electrode_mv"] + w["junction_mv"] - w["electrode_slope_frac"] * true_s * (w["vessel_ph"] - 7.0)
    look("highest pH on the titrator trace during the hold", 7.0 + (d["cal_zero_mv"] - e) / (d["cal_slope_frac"] * meter_s), 7.9, 8.1)
    look("vessel temperature on the titrator trace, C", w["vessel_c"] + w["probe_off_c"], 36.5, 37.5)
    look("nitrogen flow on the rotameter at the end of the hold, ml/min", w["n2_ml_min"], 30.0, 80.0, stops=False)

def act_s8(w, d):
    absorbance = (d["extinction_ml_mg_cm"] * w["enzyme_mg_ml"] * w["cuvette_path_cm"] + w["stock_haze_a"]) * w["spec_gain"] + w["spec_zero_a"]
    absorbance = min(3.5, max(0.0, absorbance))
    d["protein_mg_ml"] = absorbance / d["extinction_ml_mg_cm"]

def check_s8(w, d, look):
    look("buffer blank in the spectrophotometer at 280 nm, absorbance", w["spec_zero_a"], -0.01, 0.01)
    look("lipase stock at 280 nm, absorbance", d["protein_mg_ml"] * d["extinction_ml_mg_cm"], 0.4, 1.0)
    look("lipase stock at 320 nm for haze, absorbance", 0.586 * w["stock_haze_a"] * w["spec_gain"] + w["spec_zero_a"], -0.02, 0.05)
    true_s = 0.19842 * max(1.0, w["buffer_c"] + 273.15)
    meter_s = 0.19842 * max(1.0, w["buffer_c"] + w["probe_off_c"] + 273.15)
    e = w["electrode_mv"] - w["electrode_slope_frac"] * true_s * (w["buffer7_ph"] - 7.0)
    look("rinsed electrode back in pH 7.00 buffer, pH", 7.0 + (d["cal_zero_mv"] - e) / (d["cal_slope_frac"] * meter_s), 6.95, 7.05)

def result(w, d, effect):
    acid_umol = max(0.0, effect * d["acid_if_active_umol"] + d["net_background_umol"])
    shown_ml = min(20.0, acid_umol / 1000.0 / max(0.00001, d["run_titrant_M"]) + d["run_bubble_ml"])
    net_ml_min = shown_ml / d["run_min"] - d["blank_ml_min"]
    units = net_ml_min * d["naoh_cert_M"] * 1000.0
    protein_mg = max(0.0001, d["enzyme_set_ml"] * d["protein_mg_ml"])
    return units / protein_mg

FLAT = 80.0
