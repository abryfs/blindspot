NAME = "FlowCal Metabolic Cage"

SUMMARY = "A single mouse sits in a sealed flow-through metabolic cage while dried air is pushed through at a set rate and the incurrent and excurrent air are read by a paramagnetic O2 analyzer and an infrared CO2 analyzer. From the O2 drawn down and the CO2 added across the cage the software computes oxygen consumption and carbon-dioxide production and reports mass-specific energy expenditure in kcal per hour per kilogram."

STEPS = [
    {"id": "s1", "does": "Calibrate the O2 and CO2 analyzers with zero gas and a span cylinder"},
    {"id": "s2", "does": "Start the pump and set chamber air flow, verify on the mass flow meter"},
    {"id": "s3", "does": "Seal the cage, run a pressure-decay leak test and set the cabinet temperature"},
    {"id": "s4", "does": "Tare the balance, weigh the mouse and place it in the cage"},
    {"id": "s5", "does": "Sample the incurrent reference air and store baseline O2 and CO2"},
    {"id": "s6", "does": "Log the excurrent air through the recording period and snapshot analyzer state"},
    {"id": "s7", "does": "Apply STP correction and read mass-specific energy expenditure"},
]

def start():
    w = {
        "o2_sensor_gain": 1.0, "o2_sensor_zero": 0.0,
        "co2_sensor_gain": 1.0, "co2_sensor_zero": 0.0,
        "span_o2_true": 0.2095, "span_co2_true": 0.0050,
        "flow_true": 0.0, "flow_set_off": 0.0,
        "flow_meter_gain": 1.0, "flow_meter_off": 0.0,
        "leak_frac": 0.0, "temp_off": 0.0, "chamber_temp_c": 23.0,
        "balance_gain": 1.0, "balance_zero": 0.0, "animal_mass_true": 30.0,
        "ref_o2_true": 0.2095, "ref_co2_true": 0.0004, "room_co2_contam": 0.0,
        "analyzer_drift_o2": 0.0, "analyzer_drift_co2": 0.0,
        "excurrent_mix_frac": 1.0, "water_vapor_frac": 0.0,
        "baro_kpa": 101.3, "logger_gain": 1.0, "logger_baseline_off": 0.0,
    }
    d = {
        "o2_span_assumed": 0.2095, "co2_span_assumed": 0.0050,
        "flow_set": 500.0, "temp_set": 23.0,
        "mass_meas": 0.0, "fio2_meas": 0.0, "fico2_meas": 0.0,
        "o2_gain_log": 1.0, "o2_zero_log": 0.0,
        "co2_gain_log": 1.0, "co2_zero_log": 0.0,
        "o2_drift_log": 0.0, "co2_drift_log": 0.0,
        "flow_log": 0.0, "flow_true_log": 0.0,
        "leak_log": 0.0, "mix_log": 1.0, "wv_log": 0.0, "temp_log": 23.0,
        "span_o2_log": 0.2095, "span_co2_log": 0.0050,
    }
    return w, d

OWNS = {
    "s1": ["o2_sensor_gain", "o2_sensor_zero", "co2_sensor_gain", "co2_sensor_zero", "span_o2_true", "span_co2_true"],
    "s2": ["flow_true", "flow_set_off", "flow_meter_gain", "flow_meter_off"],
    "s3": ["leak_frac", "temp_off", "chamber_temp_c"],
    "s4": ["balance_gain", "balance_zero", "animal_mass_true"],
    "s5": ["ref_o2_true", "ref_co2_true", "room_co2_contam"],
    "s6": ["analyzer_drift_o2", "analyzer_drift_co2", "excurrent_mix_frac", "water_vapor_frac"],
    "s7": ["baro_kpa", "logger_gain", "logger_baseline_off"],
}

TYPICAL = {
    "o2_sensor_gain": 0.01, "o2_sensor_zero": 0.0005,
    "co2_sensor_gain": 0.01, "co2_sensor_zero": 0.0002,
    "span_o2_true": 0.0005, "span_co2_true": 0.0001,
    "flow_true": 5.0, "flow_set_off": 5.0,
    "flow_meter_gain": 0.01, "flow_meter_off": 2.0,
    "leak_frac": 0.005, "temp_off": 0.3, "chamber_temp_c": 0.3,
    "balance_gain": 0.005, "balance_zero": 0.1, "animal_mass_true": 0.2,
    "ref_o2_true": 0.0003, "ref_co2_true": 0.0001, "room_co2_contam": 0.0002,
    "analyzer_drift_o2": 0.0005, "analyzer_drift_co2": 0.0002,
    "excurrent_mix_frac": 0.01, "water_vapor_frac": 0.005,
    "baro_kpa": 0.3, "logger_gain": 0.005, "logger_baseline_off": 0.05,
}

DRIFTS = ["chamber_temp_c", "analyzer_drift_o2", "analyzer_drift_co2", "water_vapor_frac", "flow_true", "baro_kpa"]

LIMITS = {
    "o2_sensor_gain": [0.0, 10.0], "o2_sensor_zero": [-1.0, 1.0],
    "co2_sensor_gain": [0.0, 10.0], "co2_sensor_zero": [-1.0, 1.0],
    "span_o2_true": [0.0, 1.0], "span_co2_true": [0.0, 1.0],
    "flow_true": [0.0, 5000.0], "flow_set_off": [-5000.0, 5000.0],
    "flow_meter_gain": [0.0, 10.0], "flow_meter_off": [-5000.0, 5000.0],
    "leak_frac": [0.0, 1.0], "temp_off": [-50.0, 50.0], "chamber_temp_c": [-10.0, 60.0],
    "balance_gain": [0.0, 10.0], "balance_zero": [-1000.0, 1000.0], "animal_mass_true": [0.0, 1000.0],
    "ref_o2_true": [0.0, 1.0], "ref_co2_true": [0.0, 1.0], "room_co2_contam": [0.0, 1.0],
    "analyzer_drift_o2": [-1.0, 1.0], "analyzer_drift_co2": [-1.0, 1.0],
    "excurrent_mix_frac": [0.0, 1.0], "water_vapor_frac": [0.0, 1.0],
    "baro_kpa": [0.0, 300.0], "logger_gain": [0.0, 10.0], "logger_baseline_off": [-1000.0, 1000.0],
}

def _safe(x):
    if x >= 0.0:
        return x if x > 1e-9 else 1e-9
    return x if x < -1e-9 else -1e-9

def _gas_read(frac, gain, zero, span_true, span_assumed, drift):
    raw = frac * gain + zero
    span_raw = span_true * gain + zero
    return raw * (span_assumed / _safe(span_raw)) + drift

def act_s1(w, d):
    pass

def check_s1(w, d, look):
    o2z = _gas_read(0.0, w["o2_sensor_gain"], w["o2_sensor_zero"], w["span_o2_true"], d["o2_span_assumed"], 0.0)
    co2z = _gas_read(0.0, w["co2_sensor_gain"], w["co2_sensor_zero"], w["span_co2_true"], d["co2_span_assumed"], 0.0)
    look("O2 analyzer on zero gas, fraction", o2z, -0.002, 0.002)
    look("CO2 analyzer on zero gas, fraction", co2z, -0.001, 0.001)

def act_s2(w, d):
    w["flow_true"] = d["flow_set"] + w["flow_set_off"]

def check_s2(w, d, look):
    flow_meas = w["flow_true"] * w["flow_meter_gain"] + w["flow_meter_off"]
    look("mass flow meter, ml/min", flow_meas, 450.0, 550.0)

def act_s3(w, d):
    w["chamber_temp_c"] = d["temp_set"] + w["temp_off"]

def check_s3(w, d, look):
    look("pressure-decay leak rate, percent per test", w["leak_frac"] * 100.0, 0.0, 2.0)
    look("cabinet temperature, C", w["chamber_temp_c"], 20.0, 26.0, stops=False)

def act_s4(w, d):
    d["mass_meas"] = w["animal_mass_true"] * w["balance_gain"] + w["balance_zero"]

def check_s4(w, d, look):
    look("balance reading, g", d["mass_meas"], 15.0, 45.0)

def act_s5(w, d):
    d["fio2_meas"] = _gas_read(w["ref_o2_true"], w["o2_sensor_gain"], w["o2_sensor_zero"], w["span_o2_true"], d["o2_span_assumed"], 0.0)
    d["fico2_meas"] = _gas_read(w["ref_co2_true"] + w["room_co2_contam"], w["co2_sensor_gain"], w["co2_sensor_zero"], w["span_co2_true"], d["co2_span_assumed"], 0.0)

def check_s5(w, d, look):
    look("incurrent O2, fraction", d["fio2_meas"], 0.2050, 0.2120)
    look("incurrent CO2, fraction", d["fico2_meas"], 0.0, 0.0010)

def act_s6(w, d):
    d["o2_gain_log"] = w["o2_sensor_gain"]
    d["o2_zero_log"] = w["o2_sensor_zero"]
    d["co2_gain_log"] = w["co2_sensor_gain"]
    d["co2_zero_log"] = w["co2_sensor_zero"]
    d["o2_drift_log"] = w["analyzer_drift_o2"]
    d["co2_drift_log"] = w["analyzer_drift_co2"]
    d["flow_log"] = w["flow_true"] * w["flow_meter_gain"] + w["flow_meter_off"]
    d["flow_true_log"] = w["flow_true"]
    d["leak_log"] = w["leak_frac"]
    d["mix_log"] = w["excurrent_mix_frac"]
    d["wv_log"] = w["water_vapor_frac"]
    d["temp_log"] = w["chamber_temp_c"]
    d["span_o2_log"] = w["span_o2_true"]
    d["span_co2_log"] = w["span_co2_true"]

def check_s6(w, d, look):
    base_o2 = _gas_read(w["ref_o2_true"], w["o2_sensor_gain"], w["o2_sensor_zero"], w["span_o2_true"], d["o2_span_assumed"], w["analyzer_drift_o2"])
    look("excurrent baseline O2 re-read, fraction", base_o2, 0.2050, 0.2120)
    look("cage temperature logger, C", w["chamber_temp_c"], 20.0, 26.0, stops=False)

def act_s7(w, d):
    pass

def check_s7(w, d, look):
    look("barometer, kPa", w["baro_kpa"], 95.0, 106.0, stops=False)

def result(w, d, effect):
    CONS_BASE = 1.2
    CONS_BOOST = 1.0
    RER_TRUE = 0.85
    BARO_REF = 101.3
    TEMP_REF = 23.0
    mo2 = CONS_BASE + effect * CONS_BOOST
    mco2 = RER_TRUE * mo2
    carry = (1.0 - d["leak_log"]) * d["mix_log"] * (1.0 - d["wv_log"])
    ft = _safe(d["flow_true_log"])
    dep_o2 = carry * mo2 / ft
    rise_co2 = carry * mco2 / ft
    feo2_true = w["ref_o2_true"] - dep_o2
    feco2_true = (w["ref_co2_true"] + w["room_co2_contam"]) + rise_co2
    feo2_read = _gas_read(feo2_true, d["o2_gain_log"], d["o2_zero_log"], d["span_o2_log"], d["o2_span_assumed"], d["o2_drift_log"])
    feco2_read = _gas_read(feco2_true, d["co2_gain_log"], d["co2_zero_log"], d["span_co2_log"], d["co2_span_assumed"], d["co2_drift_log"])
    vo2 = d["flow_log"] * (d["fio2_meas"] - feo2_read)
    vco2 = d["flow_log"] * (feco2_read - d["fico2_meas"])
    ee_min = 3.941 * (vo2 / 1000.0) + 1.106 * (vco2 / 1000.0)
    stp = (w["baro_kpa"] / _safe(BARO_REF)) * ((273.15 + TEMP_REF) / _safe(273.15 + d["temp_log"]))
    ee_h = ee_min * 60.0 * stp
    mass_kg = d["mass_meas"] / 1000.0
    return (ee_h / _safe(mass_kg)) * w["logger_gain"] + w["logger_baseline_off"]

FLAT = 16.0
