NAME = "Headspace GC-FID ethanol assay"
SUMMARY = "Culture broth is sealed in headspace vials with salt and an n-propanol internal standard, heated, and the vapour is injected onto a gas chromatograph with a flame ionisation detector. The ethanol peak is compared with the internal standard and with a weighed ethanol standard run in the same sequence. The result is the reported ethanol concentration in the treated culture, in mg/L."
STEPS = [
    {"id": "s1", "does": "Set carrier pressure, inlet temperature and detector gases, light the flame and leak test the inlet"},
    {"id": "s2", "does": "Weigh ethanol, make up the stock and dilute it to the standard, and make the n-propanol internal standard"},
    {"id": "s3", "does": "Pipette sample and standard into vials with salt and internal standard, and enter the standard concentration from the balance printout"},
    {"id": "s4", "does": "Crimp the caps onto the vials and load the tray"},
    {"id": "s5", "does": "Heat and shake the vials in the headspace oven"},
    {"id": "s6", "does": "End the equilibration, pressurise each vial and fill the sample loop through the needle"},
    {"id": "s7", "does": "Switch the loop onto the column through the transfer line and split inlet, and run the separation"},
    {"id": "s8", "does": "End the acquisition, integrate the peaks and read the ethanol concentration"},
]


def start():
    w = {
        "head_pressure_kpa": 0.0,
        "pressure_sensor_error_kpa": 0.0,
        "column_length_m": 30.0,
        "inlet_leak_ml_min": 0.0,
        "inlet_c": 22.0,
        "inlet_sensor_error_c": 0.0,
        "hydrogen_ml_min": 0.0,
        "air_ml_min": 0.0,
        "fid_gain": 1.0,
        "fid_background_pa": 8.0,
        "ethanol_weighed_mg": 0.0,
        "balance_error_mg": 0.0,
        "ethanol_purity_frac": 0.998,
        "stock_flask_ml": 0.0,
        "std_aliquot_ml": 0.0,
        "is_conc_mg_l": 0.0,
        "pipette_error_frac": 0.0,
        "sample_ml": 0.0,
        "std_ml": 0.0,
        "is_in_sample_ml": 0.0,
        "is_in_std_ml": 0.0,
        "sample_salt_g": 0.0,
        "sample_cap_slack_mm": 0.0,
        "std_cap_slack_mm": 0.0,
        "sample_uncapped_min": 0.0,
        "stray_ethanol_mg_l": 0.0,
        "hs_oven_c": 22.0,
        "hs_sensor_error_c": 0.0,
        "hs_time_min": 0.0,
        "shake_rpm": 0.0,
        "vial_pressure_kpa": 0.0,
        "vial_gauge_error_kpa": 0.0,
        "loop_ml": 1.0,
        "needle_block_frac": 0.0,
        "carryover_frac": 0.001,
        "transfer_line_c": 22.0,
        "transfer_sensor_error_c": 0.0,
        "col_oven_c": 22.0,
        "col_oven_sensor_error_c": 0.0,
        "split_vent_ml_min": 0.0,
        "split_sensor_error_ml_min": 0.0,
        "phase_retention_rel": 1.0,
        "start_signal_delay_min": 0.0,
        "baseline_draw_error_pa": 0.0,
        "peak_cut_frac": 0.0,
        "detector_noise_pa": 0.1,
    }
    d = {
        "set_head_kpa": 50.0,
        "entered_length_m": 30.0,
        "set_inlet_c": 200.0,
        "set_hydrogen": 35.0,
        "set_air": 350.0,
        "target_weight_mg": 1000.0,
        "entered_purity": 0.998,
        "nominal_flask_ml": 100.0,
        "nominal_aliquot_ml": 1.0,
        "target_is_mg_l": 1000.0,
        "set_vial_ml": 5.0,
        "set_is_ml": 0.5,
        "target_salt_g": 2.0,
        "planned_uncapped_min": 2.0,
        "set_hs_c": 80.0,
        "set_hs_min": 30.0,
        "set_rpm": 250.0,
        "set_vial_kpa": 100.0,
        "set_transfer_c": 110.0,
        "set_col_c": 60.0,
        "set_split_ml_min": 50.0,
        "expected_rt_ethanol": 2.5,
        "expected_rt_is": 3.6,
        "rt_window_min": 0.15,
        "std_entered_mg_l": 0.0,
        "gas_sample_per": 0.0,
        "gas_sample_add": 0.0,
        "gas_sample_is": 0.0,
        "gas_std_ethanol": 0.0,
        "gas_std_is": 0.0,
        "ng_sample_per": 0.0,
        "ng_sample_add": 0.0,
        "ng_sample_is": 0.0,
        "ng_std_ethanol": 0.0,
        "ng_std_is": 0.0,
        "ng_blank": 0.0,
        "area_sample_per": 0.0,
        "area_sample_add": 0.0,
        "area_sample_is": 0.0,
        "area_std_ethanol": 0.0,
        "area_std_is": 0.0,
        "area_blank": 0.0,
        "rt_ethanol": 0.0,
        "rt_is": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["head_pressure_kpa", "pressure_sensor_error_kpa", "column_length_m", "inlet_leak_ml_min", "inlet_c", "inlet_sensor_error_c", "hydrogen_ml_min", "air_ml_min", "fid_gain", "fid_background_pa"],
    "s2": ["ethanol_weighed_mg", "balance_error_mg", "ethanol_purity_frac", "stock_flask_ml", "std_aliquot_ml", "is_conc_mg_l"],
    "s3": ["pipette_error_frac", "sample_ml", "std_ml", "is_in_sample_ml", "is_in_std_ml", "sample_salt_g"],
    "s4": ["sample_cap_slack_mm", "std_cap_slack_mm", "sample_uncapped_min", "stray_ethanol_mg_l"],
    "s5": ["hs_oven_c", "hs_sensor_error_c", "hs_time_min", "shake_rpm"],
    "s6": ["vial_pressure_kpa", "vial_gauge_error_kpa", "loop_ml", "needle_block_frac", "carryover_frac", "transfer_line_c", "transfer_sensor_error_c"],
    "s7": ["col_oven_c", "col_oven_sensor_error_c", "split_vent_ml_min", "split_sensor_error_ml_min", "phase_retention_rel", "start_signal_delay_min"],
    "s8": ["baseline_draw_error_pa", "peak_cut_frac", "detector_noise_pa"],
}

TYPICAL = {
    "head_pressure_kpa": 0.5,
    "pressure_sensor_error_kpa": 0.5,
    "column_length_m": 0.3,
    "inlet_leak_ml_min": 0.2,
    "inlet_c": 1.0,
    "inlet_sensor_error_c": 2.0,
    "hydrogen_ml_min": 1.0,
    "air_ml_min": 10.0,
    "fid_gain": 0.03,
    "fid_background_pa": 1.0,
    "ethanol_weighed_mg": 2.0,
    "balance_error_mg": 0.3,
    "ethanol_purity_frac": 0.002,
    "stock_flask_ml": 0.1,
    "std_aliquot_ml": 0.01,
    "is_conc_mg_l": 10.0,
    "pipette_error_frac": 0.006,
    "sample_ml": 0.04,
    "std_ml": 0.04,
    "is_in_sample_ml": 0.005,
    "is_in_std_ml": 0.005,
    "sample_salt_g": 0.05,
    "sample_cap_slack_mm": 0.03,
    "std_cap_slack_mm": 0.03,
    "sample_uncapped_min": 1.0,
    "stray_ethanol_mg_l": 0.5,
    "hs_oven_c": 0.5,
    "hs_sensor_error_c": 0.5,
    "hs_time_min": 0.2,
    "shake_rpm": 10.0,
    "vial_pressure_kpa": 1.5,
    "vial_gauge_error_kpa": 1.5,
    "loop_ml": 0.02,
    "needle_block_frac": 0.03,
    "carryover_frac": 0.001,
    "transfer_line_c": 1.0,
    "transfer_sensor_error_c": 1.5,
    "col_oven_c": 0.3,
    "col_oven_sensor_error_c": 0.5,
    "split_vent_ml_min": 1.0,
    "split_sensor_error_ml_min": 1.0,
    "phase_retention_rel": 0.01,
    "start_signal_delay_min": 0.01,
    "baseline_draw_error_pa": 0.5,
    "peak_cut_frac": 0.01,
    "detector_noise_pa": 0.03,
}

DRIFTS = ["head_pressure_kpa", "inlet_leak_ml_min", "inlet_c", "hydrogen_ml_min", "air_ml_min", "fid_gain", "fid_background_pa", "hs_oven_c", "transfer_line_c", "col_oven_c", "split_vent_ml_min"]

LIMITS = {
    "head_pressure_kpa": [0.0, 600.0],
    "pressure_sensor_error_kpa": [-100.0, 100.0],
    "column_length_m": [0.5, 60.0],
    "inlet_leak_ml_min": [0.0, 1000.0],
    "inlet_c": [15.0, 400.0],
    "inlet_sensor_error_c": [-150.0, 150.0],
    "hydrogen_ml_min": [0.0, 100.0],
    "air_ml_min": [0.0, 800.0],
    "fid_gain": [0.0, 2.0],
    "fid_background_pa": [0.0, 10000.0],
    "ethanol_weighed_mg": [0.0, 20000.0],
    "balance_error_mg": [-1000.0, 1000.0],
    "ethanol_purity_frac": [0.0, 1.0],
    "stock_flask_ml": [0.0, 110.0],
    "std_aliquot_ml": [0.0, 10.0],
    "is_conc_mg_l": [0.0, 800000.0],
    "pipette_error_frac": [-1.0, 1.0],
    "sample_ml": [0.0, 20.0],
    "std_ml": [0.0, 20.0],
    "is_in_sample_ml": [0.0, 20.0],
    "is_in_std_ml": [0.0, 20.0],
    "sample_salt_g": [0.0, 20.0],
    "sample_cap_slack_mm": [0.0, 5.0],
    "std_cap_slack_mm": [0.0, 5.0],
    "sample_uncapped_min": [0.0, 2880.0],
    "stray_ethanol_mg_l": [0.0, 100000.0],
    "hs_oven_c": [15.0, 210.0],
    "hs_sensor_error_c": [-60.0, 60.0],
    "hs_time_min": [0.0, 999.0],
    "shake_rpm": [0.0, 500.0],
    "vial_pressure_kpa": [0.0, 500.0],
    "vial_gauge_error_kpa": [-100.0, 100.0],
    "loop_ml": [0.0, 5.0],
    "needle_block_frac": [0.0, 1.0],
    "carryover_frac": [0.0, 1.0],
    "transfer_line_c": [15.0, 250.0],
    "transfer_sensor_error_c": [-100.0, 100.0],
    "col_oven_c": [15.0, 350.0],
    "col_oven_sensor_error_c": [-50.0, 50.0],
    "split_vent_ml_min": [0.0, 1000.0],
    "split_sensor_error_ml_min": [-200.0, 200.0],
    "phase_retention_rel": [0.0, 1.5],
    "start_signal_delay_min": [0.0, 30.0],
    "baseline_draw_error_pa": [-1000.0, 1000.0],
    "peak_cut_frac": [0.0, 1.0],
    "detector_noise_pa": [0.0, 1000.0],
}


def _get(w, key):
    low, high = LIMITS[key]
    return max(low, min(high, w[key]))


def _put(w, key, value):
    low, high = LIMITS[key]
    w[key] = max(low, min(high, value))


def _column_flow(w):
    return 5.0 * (_get(w, "head_pressure_kpa") / 50.0) * (30.0 / _get(w, "column_length_m"))


def _flame(w):
    h2 = _get(w, "hydrogen_ml_min")
    air = _get(w, "air_ml_min")
    if h2 < 15.0 or air < 150.0 or h2 / air > 0.25:
        return 0.0
    return math.exp(-((h2 - 35.0) / 30.0) ** 2)


def _baseline_pa(w):
    lit = 1.0 if _flame(w) > 0.0 else 0.0
    return 0.1 + lit * _get(w, "fid_background_pa") * _get(w, "fid_gain")


def _vapour(w, liquid_ml, salt_g, slack_mm):
    liquid = max(0.01, min(20.0, liquid_ml))
    gas = 20.0 - liquid
    kelvin = _get(w, "hs_oven_c") + 273.15
    minutes = _get(w, "hs_time_min")
    salt = min(salt_g / liquid, 0.36)
    salting = math.exp(-2.0 * (salt - 0.36))
    k_ethanol = 150.0 * salting * math.exp(4800.0 * (1.0 / kelvin - 1.0 / 353.15))
    k_is = 110.0 * salting * math.exp(5100.0 * (1.0 / kelvin - 1.0 / 353.15))
    slow = 1.0 + 3.0 * math.exp(-_get(w, "shake_rpm") / 60.0)
    ethanol = (1.0 - math.exp(-minutes / (5.0 * slow))) * math.exp(-0.04 * slack_mm * minutes)
    standard = (1.0 - math.exp(-minutes / (6.0 * slow))) * math.exp(-0.05 * slack_mm * minutes)
    return 1000.0 * ethanol / (k_ethanol * liquid + gas), 1000.0 * standard / (k_is * liquid + gas)


def _passes(temp_c, middle_c):
    return 1.0 / (1.0 + math.exp(-(temp_c - middle_c) / 6.0))


def _integrated(w, d, area, rt, expected):
    if abs(rt - expected) > d["rt_window_min"]:
        return 0.0
    if area / 6.0 < 3.0 * _get(w, "detector_noise_pa") or area < 1.0:
        return 0.0
    return area


def act_s1(w, d):
    _put(w, "head_pressure_kpa", d["set_head_kpa"] + _get(w, "pressure_sensor_error_kpa"))
    _put(w, "inlet_c", d["set_inlet_c"] + _get(w, "inlet_sensor_error_c"))
    _put(w, "hydrogen_ml_min", d["set_hydrogen"])
    _put(w, "air_ml_min", d["set_air"])


def check_s1(w, d, look):
    shown = _get(w, "head_pressure_kpa") - _get(w, "pressure_sensor_error_kpa")
    look("column flow calculated from head pressure and entered column length, ml/min", 5.0 * (shown / 50.0) * (30.0 / max(0.5, d["entered_length_m"])), 4.8, 5.2)
    look("inlet leak test, flow needed to hold pressure with the split closed, ml/min", _column_flow(w) + _get(w, "inlet_leak_ml_min"), 4.0, 6.5)
    look("inlet temperature display, C", _get(w, "inlet_c") - _get(w, "inlet_sensor_error_c"), 195.0, 205.0)
    look("hydrogen flow display, ml/min", _get(w, "hydrogen_ml_min"), 31.0, 39.0)
    look("air flow display, ml/min", _get(w, "air_ml_min"), 315.0, 385.0)
    look("detector baseline with the flame lit, pA", _baseline_pa(w), 3.0, 20.0)


def act_s2(w, d):
    _put(w, "ethanol_weighed_mg", d["target_weight_mg"] - _get(w, "balance_error_mg"))
    _put(w, "stock_flask_ml", d["nominal_flask_ml"])
    _put(w, "std_aliquot_ml", d["nominal_aliquot_ml"])
    _put(w, "is_conc_mg_l", d["target_is_mg_l"])


def check_s2(w, d, look):
    look("balance reading of a 1000 mg check weight, mg", 1000.0 + _get(w, "balance_error_mg"), 998.5, 1001.5)
    look("balance reading of the ethanol, mg", _get(w, "ethanol_weighed_mg") + _get(w, "balance_error_mg"), 980.0, 1020.0)
    look("stock level against the flask mark by eye, ml", _get(w, "stock_flask_ml"), 99.0, 101.0, stops=False)


def act_s3(w, d):
    printed = _get(w, "ethanol_weighed_mg") + _get(w, "balance_error_mg")
    stock = printed * d["entered_purity"] * 1000.0 / max(1.0, d["nominal_flask_ml"])
    d["std_entered_mg_l"] = max(0.0, stock * d["nominal_aliquot_ml"] / 100.0)
    scale = 1.0 + _get(w, "pipette_error_frac")
    _put(w, "sample_ml", d["set_vial_ml"] * scale)
    _put(w, "std_ml", d["set_vial_ml"] * scale)
    _put(w, "is_in_sample_ml", d["set_is_ml"])
    _put(w, "is_in_std_ml", d["set_is_ml"])
    _put(w, "sample_salt_g", d["target_salt_g"])


def check_s3(w, d, look):
    look("top-pan balance reading of salt for the sample vial, g", _get(w, "sample_salt_g"), 1.8, 2.2)
    look("liquid level in the sample vial by eye, ml", min(20.0, _get(w, "sample_ml") + _get(w, "is_in_sample_ml")), 4.5, 6.5, stops=False)
    look("liquid level in the standard vial by eye, ml", min(20.0, _get(w, "std_ml") + _get(w, "is_in_std_ml")), 4.5, 6.5, stops=False)


def act_s4(w, d):
    _put(w, "sample_uncapped_min", d["planned_uncapped_min"])


def check_s4(w, d, look):
    look("sample cap turns under the fingers, 1 is yes", 1.0 if _get(w, "sample_cap_slack_mm") > 0.4 else 0.0, 0.0, 0.5)
    look("standard cap turns under the fingers, 1 is yes", 1.0 if _get(w, "std_cap_slack_mm") > 0.4 else 0.0, 0.0, 0.5)


def act_s5(w, d):
    _put(w, "hs_oven_c", d["set_hs_c"] + _get(w, "hs_sensor_error_c"))
    _put(w, "hs_time_min", d["set_hs_min"])
    _put(w, "shake_rpm", d["set_rpm"])


def check_s5(w, d, look):
    look("headspace oven display, C", _get(w, "hs_oven_c") - _get(w, "hs_sensor_error_c"), 78.0, 82.0)


def act_s6(w, d):
    sample_ml = _get(w, "sample_ml")
    std_ml = _get(w, "std_ml")
    is_s = _get(w, "is_in_sample_ml")
    is_r = _get(w, "is_in_std_ml")
    is_conc = _get(w, "is_conc_mg_l") / 1000.0
    open_min = _get(w, "sample_uncapped_min")
    stock = min(789000.0, _get(w, "ethanol_weighed_mg") * _get(w, "ethanol_purity_frac") * 1000.0 / max(0.01, _get(w, "stock_flask_ml")))
    std_conc = stock * _get(w, "std_aliquot_ml") / 100.0
    e_s, p_s = _vapour(w, sample_ml + is_s, _get(w, "sample_salt_g"), _get(w, "sample_cap_slack_mm"))
    e_r, p_r = _vapour(w, std_ml + is_r, d["target_salt_g"], _get(w, "std_cap_slack_mm"))
    d["gas_sample_per"] = sample_ml / 1000.0 * math.exp(-0.003 * open_min) * e_s
    d["gas_sample_add"] = _get(w, "stray_ethanol_mg_l") * sample_ml / 1000.0 * e_s
    d["gas_sample_is"] = is_s * is_conc * math.exp(-0.0025 * open_min) * p_s
    d["gas_std_ethanol"] = std_conc * std_ml / 1000.0 * e_r
    d["gas_std_is"] = is_r * is_conc * p_r
    _put(w, "vial_pressure_kpa", d["set_vial_kpa"] + _get(w, "vial_gauge_error_kpa"))
    _put(w, "transfer_line_c", d["set_transfer_c"] + _get(w, "transfer_sensor_error_c"))


def check_s6(w, d, look):
    look("headspace oven temperature in the sampler log at the end of heating, C", _get(w, "hs_oven_c") - _get(w, "hs_sensor_error_c"), 78.0, 82.0)
    look("vial heating time in the sampler log, min", _get(w, "hs_time_min"), 29.0, 31.0, stops=False)
    pressure = _get(w, "vial_pressure_kpa")
    gauge = _get(w, "vial_gauge_error_kpa")
    open_path = 1.0 - _get(w, "needle_block_frac")
    lost_s = (1.0 - math.exp(-_get(w, "sample_cap_slack_mm"))) * open_path
    lost_r = 1.0 - math.exp(-_get(w, "std_cap_slack_mm"))
    look("sampler pressure sensor while holding the sample vial, kPa", pressure * (1.0 - lost_s) - gauge, 85.0, 115.0)
    look("sampler pressure sensor while holding the standard vial, kPa", pressure * (1.0 - lost_r) - gauge, 85.0, 115.0)
    look("transfer line temperature display, C", _get(w, "transfer_line_c") - _get(w, "transfer_sensor_error_c"), 106.0, 114.0)


def act_s7(w, d):
    pressure = _get(w, "vial_pressure_kpa")
    held_s = pressure * math.exp(-_get(w, "sample_cap_slack_mm"))
    held_r = pressure * math.exp(-_get(w, "std_cap_slack_mm"))
    loop = 1000.0 * _get(w, "loop_ml")
    take_s = loop * held_s / (held_s + 20.0) * (1.0 - _get(w, "needle_block_frac"))
    take_r = loop * held_r / (held_r + 20.0)
    line = _get(w, "transfer_line_c")
    pass_e = _passes(line, 75.0)
    pass_p = _passes(line, 82.0)
    carry = _get(w, "carryover_frac")
    d["ng_std_ethanol"] = d["gas_std_ethanol"] * take_r * pass_e
    d["ng_std_is"] = d["gas_std_is"] * take_r * pass_p
    d["ng_blank"] = carry * d["ng_std_ethanol"]
    d["ng_sample_per"] = d["gas_sample_per"] * take_s * pass_e
    d["ng_sample_add"] = d["gas_sample_add"] * take_s * pass_e + carry * d["ng_std_ethanol"]
    d["ng_sample_is"] = d["gas_sample_is"] * take_s * pass_p + carry * d["ng_std_is"]
    _put(w, "col_oven_c", d["set_col_c"] + _get(w, "col_oven_sensor_error_c"))
    _put(w, "split_vent_ml_min", d["set_split_ml_min"] + _get(w, "split_sensor_error_ml_min"))


def check_s7(w, d, look):
    look("column oven display, C", _get(w, "col_oven_c") - _get(w, "col_oven_sensor_error_c"), 59.0, 61.0)
    look("split vent flow display, ml/min", _get(w, "split_vent_ml_min") - _get(w, "split_sensor_error_ml_min"), 46.0, 54.0)
    look("head pressure display at injection, kPa", _get(w, "head_pressure_kpa") - _get(w, "pressure_sensor_error_kpa"), 48.0, 52.0)


def act_s8(w, d):
    flow = _column_flow(w)
    total = flow + _get(w, "split_vent_ml_min") + _get(w, "inlet_leak_ml_min")
    on_column = flow / total if total > 1e-9 else 0.0
    response = 10.0 * on_column * _flame(w) * _get(w, "fid_gain")
    inlet = _get(w, "inlet_c")
    ethanol = response * _passes(inlet, 75.0)
    standard = 1.2 * response * _passes(inlet, 82.0)
    d["area_sample_per"] = d["ng_sample_per"] * ethanol
    d["area_sample_add"] = d["ng_sample_add"] * ethanol
    d["area_sample_is"] = d["ng_sample_is"] * standard
    d["area_std_ethanol"] = d["ng_std_ethanol"] * ethanol
    d["area_std_is"] = d["ng_std_is"] * standard
    d["area_blank"] = d["ng_blank"] * ethanol
    hold = _get(w, "phase_retention_rel") * math.exp(-0.035 * (_get(w, "col_oven_c") - 60.0))
    speed = 5.0 / max(0.01, flow)
    delay = _get(w, "start_signal_delay_min")
    d["rt_ethanol"] = (0.6 + 1.9 * hold) * speed - delay
    d["rt_is"] = (0.6 + 3.0 * hold) * speed - delay


def check_s8(w, d, look):
    look("column oven temperature in the run log, C", _get(w, "col_oven_c") - _get(w, "col_oven_sensor_error_c"), 59.0, 61.0, stops=False)
    look("head pressure in the run log, kPa", _get(w, "head_pressure_kpa") - _get(w, "pressure_sensor_error_kpa"), 48.0, 52.0, stops=False)
    look("detector baseline at the end of the run, pA", _baseline_pa(w), 3.0, 20.0, stops=False)
    look("baseline noise reported by the software, pA", _get(w, "detector_noise_pa"), 0.0, 0.5, stops=False)
    look("retention time of ethanol in the standard, min", d["rt_ethanol"], 2.35, 2.65)
    look("retention time of the internal standard, min", d["rt_is"], 3.45, 3.75)
    look("ethanol area in the standard, pA s", _integrated(w, d, d["area_std_ethanol"], d["rt_ethanol"], d["expected_rt_ethanol"]), 300.0, 600.0)
    look("internal standard area in the standard, pA s", _integrated(w, d, d["area_std_is"], d["rt_is"], d["expected_rt_is"]), 480.0, 960.0)
    look("internal standard area in the sample, pA s", _integrated(w, d, d["area_sample_is"], d["rt_is"], d["expected_rt_is"]), 480.0, 960.0)
    look("ethanol area in the blank run after a standard, pA s", _integrated(w, d, d["area_blank"], d["rt_ethanol"], d["expected_rt_ethanol"]), 0.0, 5.0)


def result(w, d, effect):
    conc = 6.0 + 94.0 * effect
    area = conc * d["area_sample_per"] + d["area_sample_add"]
    area = area * (1.0 - _get(w, "peak_cut_frac")) + 6.0 * _get(w, "baseline_draw_error_pa")
    sample = _integrated(w, d, area, d["rt_ethanol"], d["expected_rt_ethanol"])
    sample_is = _integrated(w, d, d["area_sample_is"], d["rt_is"], d["expected_rt_is"])
    std = _integrated(w, d, d["area_std_ethanol"], d["rt_ethanol"], d["expected_rt_ethanol"])
    std_is = _integrated(w, d, d["area_std_is"], d["rt_is"], d["expected_rt_is"])
    if sample <= 0.0 or sample_is <= 0.0 or std <= 0.0 or std_is <= 0.0:
        return 0.0
    return d["std_entered_mg_l"] * (sample / sample_is) / (std / std_is)


FLAT = 50.0
