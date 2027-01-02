NAME = "MetaCage-IC"

SUMMARY = "An indirect-calorimetry metabolic cage: a single mouse sits in a sealed chamber swept by a metered air flow, and paramagnetic O2 and infrared CO2 analyzers log the gas leaving the cage against calibration and reference-air baselines. From flow and the inlet-minus-outlet gas difference the software computes oxygen consumption and energy expenditure, and the study reads whether a treatment raises that energy expenditure."

STEPS = [
    {"id": "s1", "does": "Span-calibrate the O2 and CO2 analyzers on a reference cylinder"},
    {"id": "s2", "does": "Sample the dried inlet (room) air to store the gas baselines"},
    {"id": "s3", "does": "Set and stabilise the chamber air flow on the mass flow controller"},
    {"id": "s4", "does": "Weigh the mouse and seal it into the chamber"},
    {"id": "s5", "does": "Set the cabinet temperature and let the animal acclimate"},
    {"id": "s6", "does": "Log outlet O2 and CO2 over the recording window and compute energy expenditure"},
]

def start():
    w = {
        "o2_span_true": 0.2000, "co2_span_true": 0.0050,
        "o2_sensor_off": 0.0, "co2_sensor_off": 0.0,
        "inlet_o2_frac": 0.2095, "inlet_co2_frac": 0.0004, "scrubber_leak": 0.0,
        "flow_lpm": 0.5, "mfc_off_lpm": 0.0, "mfc_gain": 1.0,
        "animal_mass_g": 25.0, "balance_off_g": 0.0, "seal_leak_frac": 0.0,
        "cabinet_c": 22.0, "thermostat_off_c": 0.0, "temp_sensor_off_c": 0.0,
        "ms_vo2": 0.05, "resp_quotient": 0.85, "analyzer_logger_drift": 0.0,
    }
    d = {
        "span_o2_label": 0.2000, "span_co2_label": 0.0050,
        "set_flow_lpm": 0.5, "set_cabinet_c": 22.0,
        "k_o2": 1.0, "k_co2": 1.0,
        "base_o2": 0.2095, "base_co2": 0.0004,
        "mass_g": 25.0,
        "vo2_mlmin": 0.0, "vco2_mlmin": 0.0,
        "out_o2_log": 0.0, "out_co2_log": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["o2_span_true", "co2_span_true", "o2_sensor_off", "co2_sensor_off"],
    "s2": ["inlet_o2_frac", "inlet_co2_frac", "scrubber_leak"],
    "s3": ["flow_lpm", "mfc_off_lpm", "mfc_gain"],
    "s4": ["animal_mass_g", "balance_off_g", "seal_leak_frac"],
    "s5": ["cabinet_c", "thermostat_off_c", "temp_sensor_off_c"],
    "s6": ["ms_vo2", "resp_quotient", "analyzer_logger_drift"],
}

TYPICAL = {
    "o2_span_true": 0.0002, "co2_span_true": 0.0001,
    "o2_sensor_off": 0.0005, "co2_sensor_off": 0.0002,
    "inlet_o2_frac": 0.0003, "inlet_co2_frac": 0.0001, "scrubber_leak": 0.002,
    "flow_lpm": 0.005, "mfc_off_lpm": 0.005, "mfc_gain": 0.01,
    "animal_mass_g": 0.1, "balance_off_g": 0.05, "seal_leak_frac": 0.005,
    "cabinet_c": 0.3, "thermostat_off_c": 0.3, "temp_sensor_off_c": 0.2,
    "ms_vo2": 0.002, "resp_quotient": 0.02, "analyzer_logger_drift": 0.0005,
}

DRIFTS = ["o2_sensor_off", "co2_sensor_off", "analyzer_logger_drift", "flow_lpm", "cabinet_c"]

LIMITS = {
    "o2_span_true": [0.0, 1.0], "co2_span_true": [0.0, 1.0],
    "o2_sensor_off": [-1.0, 1.0], "co2_sensor_off": [-1.0, 1.0],
    "inlet_o2_frac": [0.0, 1.0], "inlet_co2_frac": [0.0, 1.0], "scrubber_leak": [0.0, 1.0],
    "flow_lpm": [0.0, 50.0], "mfc_off_lpm": [-50.0, 50.0], "mfc_gain": [0.0, 10.0],
    "animal_mass_g": [0.0, 200.0], "balance_off_g": [-200.0, 200.0], "seal_leak_frac": [0.0, 1.0],
    "cabinet_c": [-40.0, 80.0], "thermostat_off_c": [-60.0, 60.0], "temp_sensor_off_c": [-60.0, 60.0],
    "ms_vo2": [0.0, 5.0], "resp_quotient": [0.0, 2.0], "analyzer_logger_drift": [-1.0, 1.0],
}

def _safe_div(a, b):
    if b > 1e-12 or b < -1e-12:
        return a / b
    return 0.0

def act_s1(w, d):
    raw_o2 = w["o2_span_true"] + w["o2_sensor_off"]
    raw_co2 = w["co2_span_true"] + w["co2_sensor_off"]
    d["k_o2"] = _safe_div(d["span_o2_label"], raw_o2)
    d["k_co2"] = _safe_div(d["span_co2_label"], raw_co2)

def check_s1(w, d, look):
    look("O2 analyzer span factor", d["k_o2"], 0.95, 1.05)
    look("CO2 analyzer span factor", d["k_co2"], 0.95, 1.05)

def act_s2(w, d):
    o2 = w["inlet_o2_frac"] * (1.0 - w["scrubber_leak"]) + w["o2_sensor_off"]
    co2 = w["inlet_co2_frac"] * (1.0 - w["scrubber_leak"]) + w["co2_sensor_off"]
    d["base_o2"] = d["k_o2"] * o2
    d["base_co2"] = d["k_co2"] * co2

def check_s2(w, d, look):
    look("baseline inlet O2, fraction", d["base_o2"], 0.208, 0.211)
    look("baseline inlet CO2, fraction", d["base_co2"], 0.0, 0.001, stops=False)

def act_s3(w, d):
    w["flow_lpm"] = d["set_flow_lpm"] * w["mfc_gain"] + w["mfc_off_lpm"]

def check_s3(w, d, look):
    look("bubble flow-meter check, lpm", w["flow_lpm"], 0.45, 0.55)

def act_s4(w, d):
    d["mass_g"] = w["animal_mass_g"] + w["balance_off_g"]

def check_s4(w, d, look):
    look("balance reading, g", d["mass_g"], 18.0, 35.0)

def act_s5(w, d):
    w["cabinet_c"] = d["set_cabinet_c"] + w["thermostat_off_c"]

def check_s5(w, d, look):
    look("cabinet probe, C", w["cabinet_c"] + w["temp_sensor_off_c"], 20.0, 24.0)

def act_s6(w, d):
    thermal = 1.0 + 0.02 * max(0.0, 22.0 - w["cabinet_c"])
    consumption = w["ms_vo2"] * w["animal_mass_g"] * thermal
    eff_cons = consumption * (1.0 - w["seal_leak_frac"])
    tf = w["flow_lpm"] * 1000.0
    depl_o2 = _safe_div(eff_cons, tf)
    rise_co2 = _safe_div(eff_cons * w["resp_quotient"], tf)
    true_out_o2 = w["inlet_o2_frac"] - depl_o2
    true_out_co2 = w["inlet_co2_frac"] + rise_co2
    meas_o2 = d["k_o2"] * (true_out_o2 * (1.0 - w["scrubber_leak"]) + w["o2_sensor_off"] + w["analyzer_logger_drift"])
    meas_co2 = d["k_co2"] * (true_out_co2 * (1.0 - w["scrubber_leak"]) + w["co2_sensor_off"] + w["analyzer_logger_drift"])
    d["out_o2_log"] = meas_o2
    d["out_co2_log"] = meas_co2
    rf = d["set_flow_lpm"] * 1000.0
    d["vo2_mlmin"] = rf * (d["base_o2"] - meas_o2)
    d["vco2_mlmin"] = rf * (meas_co2 - d["base_co2"])

def check_s6(w, d, look):
    look("outlet O2 trace, percent", d["out_o2_log"] * 100.0, 20.4, 21.0)
    look("outlet CO2 trace, percent", d["out_co2_log"] * 100.0, 0.0, 0.6)
    look("computed VO2, ml/min", d["vo2_mlmin"], 0.5, 3.0, stops=False)

def result(w, d, effect):
    vo2 = d["vo2_mlmin"]
    vco2 = d["vco2_mlmin"]
    ee = (3.941 * vo2 + 1.106 * vco2) * 1.44
    nom_vo2 = 0.05 * d["mass_g"]
    nom_vco2 = nom_vo2 * 0.85
    exp_ee = (3.941 * nom_vo2 + 1.106 * nom_vco2) * 1.44
    ratio = _safe_div(ee, exp_ee)
    quality = max(0.0, 1.0 - 2.0 * abs(ratio - 1.0))
    return effect * quality

FLAT = 0.5
