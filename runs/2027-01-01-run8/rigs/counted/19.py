NAME = "HPLC-UV run with autosampler"
SUMMARY = "A reversed-phase HPLC with a cooled autosampler and a UV detector measures one analyte in a control extract and a treated extract. Peak areas are turned into concentrations with an external standard injected at the start of the sequence and checked again at the end. The result is the treated minus control concentration in the original extract, in ug/ml."
STEPS = [
    {"id": "s1", "does": "Mix the mobile phase from organic solvent and pH 3.0 buffer, and prime the pump through the degasser"},
    {"id": "s2", "does": "Start the flow, heat the column oven to 35 C and equilibrate the column for 30 minutes"},
    {"id": "s3", "does": "Light the detector lamp, let it self-test, set the wavelength and autozero the baseline"},
    {"id": "s4", "does": "Weigh the reference standard and make it up to the mark in a volumetric flask"},
    {"id": "s5", "does": "Dilute and filter the control and treated extracts into vials and load the cooled tray"},
    {"id": "s6", "does": "Inject the standard and then a blank, and store the response factor"},
    {"id": "s7", "does": "Run the queued control and treated injections overnight"},
    {"id": "s8", "does": "Inject the closing standard, integrate the sample peaks and read the treated minus control concentration"},
]


def start():
    w = {
        "organic_ml": 0.0,
        "buffer_ml": 0.0,
        "buffer_ph": 7.0,
        "ph_meter_offset": 0.0,
        "dissolved_air_frac": 1.0,
        "pump_delivery_frac": 1.0,
        "column_temp_c": 22.0,
        "oven_sensor_offset_c": 0.0,
        "column_resistance": 1.0,
        "pressure_sensor_offset_bar": 0.0,
        "column_plates": 10000.0,
        "column_volumes_run": 0.0,
        "lamp_output_frac": 1.0,
        "wavelength_offset_nm": 0.0,
        "background_mau": 5.0,
        "std_mass_mg": 0.0,
        "balance_gain": 1.0,
        "std_flask_ml": 0.0,
        "std_purity_frac": 0.99,
        "pipette_gain": 1.0,
        "control_extract_ul": 0.0,
        "treated_extract_ul": 0.0,
        "diluent_ul": 0.0,
        "filter_recovery_frac": 1.0,
        "control_in_treated_frac": 0.0,
        "tray_temp_c": 22.0,
        "tray_sensor_offset_c": 0.0,
        "syringe_delivery_frac": 1.0,
        "needle_height_error_mm": 0.0,
        "std_bubble_ul": 0.0,
        "carryover_frac": 0.0005,
        "start_delay_min": 0.0,
        "control_bubble_ul": 0.0,
        "treated_bubble_ul": 0.0,
        "queue_delay_h": 0.0,
        "closing_bubble_ul": 0.0,
        "control_baseline_error_mau": 0.0,
        "treated_baseline_error_mau": 0.0,
    }
    d = {
        "organic_set_ml": 400.0,
        "buffer_set_ml": 600.0,
        "ph_set": 3.0,
        "flow_set_ml_min": 1.0,
        "oven_set_c": 35.0,
        "equilibrate_min": 30.0,
        "zero_mau": 0.0,
        "std_set_mg": 10.0,
        "weighed_mg": 0.0,
        "flask_nominal_ml": 200.0,
        "label_purity_frac": 0.99,
        "std_nominal_ug_ml": 0.0,
        "extract_set_ul": 100.0,
        "diluent_set_ul": 900.0,
        "tray_set_c": 5.0,
        "inject_set_ul": 10.0,
        "needle_height_set_mm": 3.0,
        "std_vial_ul": 1000.0,
        "window_start_min": 7.0,
        "window_end_min": 8.0,
        "min_area": 1.0,
        "std_area": 0.0,
        "std_rt_min": 0.0,
        "std_plates": 0.0,
        "blank_area": 0.0,
        "response": 0.0,
        "queue_h": 8.0,
        "intact_frac": 1.0,
        "control_gain": 0.0,
        "treated_gain": 0.0,
        "control_carry_area": 0.0,
        "treated_carry_frac": 0.0,
        "treated_mix_frac": 0.0,
        "control_rt_min": 0.0,
        "closing_area": 0.0,
        "closing_rt_min": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["organic_ml", "buffer_ml", "buffer_ph", "ph_meter_offset", "dissolved_air_frac"],
    "s2": ["pump_delivery_frac", "column_temp_c", "oven_sensor_offset_c", "column_resistance", "pressure_sensor_offset_bar", "column_plates", "column_volumes_run"],
    "s3": ["lamp_output_frac", "wavelength_offset_nm", "background_mau"],
    "s4": ["std_mass_mg", "balance_gain", "std_flask_ml", "std_purity_frac"],
    "s5": ["pipette_gain", "control_extract_ul", "treated_extract_ul", "diluent_ul", "filter_recovery_frac", "control_in_treated_frac", "tray_temp_c", "tray_sensor_offset_c"],
    "s6": ["syringe_delivery_frac", "needle_height_error_mm", "std_bubble_ul", "carryover_frac", "start_delay_min"],
    "s7": ["control_bubble_ul", "treated_bubble_ul", "queue_delay_h"],
    "s8": ["closing_bubble_ul", "control_baseline_error_mau", "treated_baseline_error_mau"],
}

TYPICAL = {
    "organic_ml": 2.0,
    "buffer_ml": 3.0,
    "buffer_ph": 0.03,
    "ph_meter_offset": 0.03,
    "dissolved_air_frac": 0.05,
    "pump_delivery_frac": 0.005,
    "column_temp_c": 0.3,
    "oven_sensor_offset_c": 0.3,
    "column_resistance": 0.05,
    "pressure_sensor_offset_bar": 2.0,
    "column_plates": 500.0,
    "column_volumes_run": 1.0,
    "lamp_output_frac": 0.05,
    "wavelength_offset_nm": 0.3,
    "background_mau": 0.3,
    "std_mass_mg": 0.03,
    "balance_gain": 0.0003,
    "std_flask_ml": 0.15,
    "std_purity_frac": 0.005,
    "pipette_gain": 0.008,
    "control_extract_ul": 0.8,
    "treated_extract_ul": 0.8,
    "diluent_ul": 5.0,
    "filter_recovery_frac": 0.01,
    "control_in_treated_frac": 0.002,
    "tray_temp_c": 0.5,
    "tray_sensor_offset_c": 0.5,
    "syringe_delivery_frac": 0.005,
    "needle_height_error_mm": 0.3,
    "std_bubble_ul": 0.05,
    "carryover_frac": 0.0003,
    "start_delay_min": 0.01,
    "control_bubble_ul": 0.05,
    "treated_bubble_ul": 0.05,
    "queue_delay_h": 1.0,
    "closing_bubble_ul": 0.05,
    "control_baseline_error_mau": 0.1,
    "treated_baseline_error_mau": 0.1,
}

DRIFTS = [
    "organic_ml",
    "dissolved_air_frac",
    "pump_delivery_frac",
    "column_temp_c",
    "oven_sensor_offset_c",
    "column_resistance",
    "pressure_sensor_offset_bar",
    "column_plates",
    "lamp_output_frac",
    "wavelength_offset_nm",
    "background_mau",
    "std_purity_frac",
    "tray_temp_c",
    "tray_sensor_offset_c",
    "syringe_delivery_frac",
    "needle_height_error_mm",
    "carryover_frac",
]


def _lim(x, low, high):
    return max(low, min(high, x))


def _flow(w, d):
    air_loss = 0.5 * _lim(w["dissolved_air_frac"] - 0.5, 0.0, 1.0)
    return _lim(d["flow_set_ml_min"] * w["pump_delivery_frac"] * (1.0 - air_loss), 0.001, 20.0)


def _pressure(w, d):
    viscosity = _lim(1.0 - 0.02 * (w["column_temp_c"] - 35.0), 0.3, 2.0)
    true_bar = 150.0 * _flow(w, d) * max(0.0, w["column_resistance"]) * viscosity
    return true_bar + w["pressure_sensor_offset_bar"]


def _peak(w, d):
    organic = max(0.0, w["organic_ml"])
    total = organic + max(0.0, w["buffer_ml"])
    phi = organic / total if total > 0.0 else 0.0
    log_k = 0.602 - 4.0 * (phi - 0.4) - 0.006 * (w["column_temp_c"] - 35.0) + 0.1 * (w["buffer_ph"] - 3.0)
    settled = 1.0 - math.exp(-_lim(w["column_volumes_run"], 0.0, 300.0) / 3.0)
    k = 10.0 ** _lim(log_k, -3.0, 3.0) * settled
    true_rt = 1.5 / _flow(w, d) * (1.0 + k)
    sigma = true_rt / math.sqrt(_lim(w["column_plates"], 1.0, 1.0e6))
    seen_rt = true_rt + w["start_delay_min"]
    spread = sigma * math.sqrt(2.0)
    upper = math.erf(_lim((d["window_end_min"] - seen_rt) / spread, -30.0, 30.0))
    lower = math.erf(_lim((d["window_start_min"] - seen_rt) / spread, -30.0, 30.0))
    captured = _lim(0.5 * (upper - lower), 0.0, 1.0)
    return seen_rt, sigma, captured


def _reported_rt(w, d, area):
    seen_rt, sigma, captured = _peak(w, d)
    return seen_rt if captured > 0.5 and area > 0.0 else 0.0


def _area_per_ug_ml(w, d, bubble_ul, vial_ul):
    liquid_mm = 14.0 * max(0.0, vial_ul) / 1000.0
    needle_mm = max(0.0, d["needle_height_set_mm"] + w["needle_height_error_mm"])
    drawn = _lim(liquid_mm - needle_mm, 0.0, 1.0)
    injected = _lim(d["inject_set_ul"] * w["syringe_delivery_frac"] * drawn - max(0.0, bubble_ul), 0.0, 100.0)
    light = _lim(w["lamp_output_frac"], 0.0, 100.0) * 10.0 ** (-_lim(w["background_mau"], -1000.0, 5000.0) / 1000.0)
    off_peak = _lim(w["wavelength_offset_nm"], -200.0, 200.0) / 12.0
    sensitivity = math.exp(-0.5 * off_peak * off_peak) * light / (light + 0.01)
    captured = _peak(w, d)[2]
    return injected / 10.0 * sensitivity * captured / _flow(w, d)


def _std_true(w):
    return max(0.0, w["std_mass_mg"]) * 1000.0 * _lim(w["std_purity_frac"], 0.0, 1.0) / max(1.0, w["std_flask_ml"])


def _vial_share(extract_ul, diluent_ul):
    extract = max(0.0, extract_ul)
    total = extract + max(0.0, diluent_ul)
    return extract / total if total > 0.0 else 0.0


def act_s1(w, d):
    w["organic_ml"] = d["organic_set_ml"]
    w["buffer_ml"] = d["buffer_set_ml"]
    w["buffer_ph"] = d["ph_set"] - w["ph_meter_offset"]
    w["dissolved_air_frac"] = 0.2


def check_s1(w, d, look):
    look("pH meter in the buffer", w["buffer_ph"] + w["ph_meter_offset"], 2.9, 3.1)
    look("organic solvent in the measuring cylinder, ml", 5.0 * round(w["organic_ml"] / 5.0), 395.0, 405.0)
    look("buffer in the measuring cylinder, ml", 5.0 * round(w["buffer_ml"] / 5.0), 590.0, 610.0)


def act_s2(w, d):
    w["column_temp_c"] = d["oven_set_c"] - w["oven_sensor_offset_c"]
    w["column_volumes_run"] = d["equilibrate_min"] * _flow(w, d) / 1.5


def check_s2(w, d, look):
    look("pump pressure display, bar", _pressure(w, d), 120.0, 180.0)
    look("column oven display, C", w["column_temp_c"] + w["oven_sensor_offset_c"], 34.0, 36.0)


def act_s3(w, d):
    d["zero_mau"] = w["background_mau"]


def check_s3(w, d, look):
    light = _lim(w["lamp_output_frac"], 0.0, 100.0) * 10.0 ** (-_lim(w["background_mau"], -1000.0, 5000.0) / 1000.0)
    look("lamp energy on the sample photodiode, counts", 100000.0 * light + 50.0, 40000.0, 200000.0)
    look("deuterium line found at lamp self-test, nm", 656.1 - w["wavelength_offset_nm"], 655.1, 657.1)
    look("baseline after autozero, mAU", w["background_mau"] - d["zero_mau"], -1.0, 1.0)


def act_s4(w, d):
    gain = w["balance_gain"]
    w["std_mass_mg"] = d["std_set_mg"] / gain if gain > 0.01 else 0.0
    w["std_flask_ml"] = d["flask_nominal_ml"]
    d["weighed_mg"] = w["std_mass_mg"] * gain
    d["std_nominal_ug_ml"] = d["weighed_mg"] * 1000.0 * d["label_purity_frac"] / d["flask_nominal_ml"]


def check_s4(w, d, look):
    look("balance with the 100 mg check weight, mg", 100.0 * w["balance_gain"], 99.9, 100.1)
    look("balance display for the standard, mg", w["std_mass_mg"] * w["balance_gain"], 9.8, 10.2)


def act_s5(w, d):
    w["control_extract_ul"] = d["extract_set_ul"] * w["pipette_gain"]
    w["treated_extract_ul"] = d["extract_set_ul"] * w["pipette_gain"]
    w["diluent_ul"] = d["diluent_set_ul"]
    w["tray_temp_c"] = d["tray_set_c"] - w["tray_sensor_offset_c"]


def check_s5(w, d, look):
    look("control vial fill level by eye, ul", 100.0 * round((w["control_extract_ul"] + w["diluent_ul"]) / 100.0), 700.0, 1300.0)
    look("treated vial fill level by eye, ul", 100.0 * round((w["treated_extract_ul"] + w["diluent_ul"]) / 100.0), 700.0, 1300.0)
    look("autosampler tray display, C", w["tray_temp_c"] + w["tray_sensor_offset_c"], 3.0, 7.0)


def act_s6(w, d):
    gain = _area_per_ug_ml(w, d, w["std_bubble_ul"], d["std_vial_ul"])
    d["std_area"] = gain * _std_true(w)
    d["std_rt_min"] = _reported_rt(w, d, d["std_area"])
    sigma = _peak(w, d)[1]
    d["std_plates"] = (d["std_rt_min"] / sigma) ** 2
    d["blank_area"] = _lim(w["carryover_frac"], 0.0, 1.0) * d["std_area"]
    if d["std_area"] >= d["min_area"] and d["std_nominal_ug_ml"] > 0.0:
        d["response"] = d["std_area"] / d["std_nominal_ug_ml"]
    else:
        d["response"] = 0.0


def check_s6(w, d, look):
    look("standard retention time, min", d["std_rt_min"], 7.2, 7.8)
    look("standard plate count", d["std_plates"], 5000.0, 20000.0)
    look("standard peak area, mAU min", d["std_area"], 42.0, 57.0, stops=False)
    blank_percent = 100.0 * d["blank_area"] / d["std_area"] if d["std_area"] > 0.0 else 0.0
    look("blank peak after the standard, percent of standard", blank_percent, 0.0, 0.5)


def act_s7(w, d):
    hours = _lim(d["queue_h"] + w["queue_delay_h"], 0.0, 10000.0)
    warmth = 2.0 ** ((_lim(w["tray_temp_c"], -20.0, 100.0) - 5.0) / 10.0)
    d["intact_frac"] = math.exp(-0.001 * hours * warmth)
    carry = _lim(w["carryover_frac"], 0.0, 1.0)
    passed = _lim(w["filter_recovery_frac"], 0.0, 1.0) * d["intact_frac"]
    control_vial = max(0.0, w["control_extract_ul"]) + max(0.0, w["diluent_ul"])
    treated_vial = max(0.0, w["treated_extract_ul"]) + max(0.0, w["diluent_ul"])
    d["control_gain"] = _area_per_ug_ml(w, d, w["control_bubble_ul"], control_vial) * _vial_share(w["control_extract_ul"], w["diluent_ul"]) * passed
    d["treated_gain"] = _area_per_ug_ml(w, d, w["treated_bubble_ul"], treated_vial) * _vial_share(w["treated_extract_ul"], w["diluent_ul"]) * passed
    d["control_carry_area"] = carry * d["blank_area"]
    d["treated_carry_frac"] = carry
    d["treated_mix_frac"] = _lim(w["control_in_treated_frac"], 0.0, 1.0)
    d["control_rt_min"] = _reported_rt(w, d, d["control_gain"])


def check_s7(w, d, look):
    look("pump pressure against the alarm limits, bar", _pressure(w, d), 20.0, 400.0)
    look("column oven display, C", w["column_temp_c"] + w["oven_sensor_offset_c"], 34.0, 36.0)
    look("autosampler tray display in the run log, C", w["tray_temp_c"] + w["tray_sensor_offset_c"], 3.0, 7.0, stops=False)
    look("control peak retention time, min", d["control_rt_min"], 7.2, 7.8, stops=False)


def act_s8(w, d):
    gain = _area_per_ug_ml(w, d, w["closing_bubble_ul"], d["std_vial_ul"])
    d["closing_area"] = gain * _std_true(w) * d["intact_frac"]
    d["closing_rt_min"] = _reported_rt(w, d, d["closing_area"])


def check_s8(w, d, look):
    recovery = 100.0 * d["closing_area"] / d["std_area"] if d["std_area"] > 0.0 else 0.0
    look("closing standard against the opening standard, percent", recovery, 95.0, 105.0)
    look("closing standard retention time, min", d["closing_rt_min"], 7.2, 7.8)


def result(w, d, effect):
    if d["response"] <= 0.0:
        return 0.0
    control_extract = 200.0
    treated_extract = 200.0 + 200.0 * effect
    mix = d["treated_mix_frac"]
    in_treated_vial = (1.0 - mix) * treated_extract + mix * control_extract
    control_true_area = d["control_gain"] * control_extract + d["control_carry_area"]
    treated_true_area = d["treated_gain"] * in_treated_vial + d["treated_carry_frac"] * control_true_area
    width = d["window_end_min"] - d["window_start_min"]
    control_area = max(0.0, control_true_area - w["control_baseline_error_mau"] * width)
    treated_area = max(0.0, treated_true_area - w["treated_baseline_error_mau"] * width)
    if control_area < d["min_area"]:
        control_area = 0.0
    if treated_area < d["min_area"]:
        treated_area = 0.0
    dilution = (d["extract_set_ul"] + d["diluent_set_ul"]) / d["extract_set_ul"]
    return (treated_area - control_area) / d["response"] * dilution


FLAT = 100.0
