NAME = "DO optode respirometry rig"

SUMMARY = "A luminescence-quenching dissolved-oxygen optode is zero-calibrated in sodium-sulfite solution and span-calibrated in air-saturated water, then an organism is sealed in a stirred chamber and the oxygen draw-down is logged. The run reports the mass-specific oxygen consumption rate in micromoles of O2 per gram per hour."

STEPS = [
    {"id": "s1", "does": "Fill the chamber with test water, equilibrate to the bath, and record water temperature, salinity and barometric pressure"},
    {"id": "s2", "does": "Zero-calibrate the optode in oxygen-free sodium-sulfite solution and store the zero phase"},
    {"id": "s3", "does": "Span-calibrate the optode in air-saturated water and store the 100% phase"},
    {"id": "s4", "does": "Introduce the organism, seal the chamber, start the stirrer and run a leak test"},
    {"id": "s5", "does": "Measure and store the baseline oxygen concentration and start the logger"},
    {"id": "s6", "does": "Run the closed incubation while the optode logs the oxygen decline, and store the elapsed time"},
    {"id": "s7", "does": "Read the oxygen end-point from the logged trace and report the consumption rate"},
]

def start():
    w = {
        "water_temp_c": 20.0,
        "salinity_psu": 0.0,
        "baro_kpa": 101.3,
        "dye_ksv": 0.0483,
        "phase_offset_deg": 0.0,
        "optode_gain": 1.0,
        "zero_residual_sat": 0.0,
        "air_sat_true": 1.0,
        "air_cal_temp_c": 20.0,
        "humidity_frac": 1.0,
        "chamber_vol_ml": 500.0,
        "seal_leak_umol_per_h": 0.0,
        "stir_mix": 1.0,
        "baseline_sat_true": 1.0,
        "sensor_temp_offset_c": 0.0,
        "baseline_lag_sat": 0.0,
        "incubation_h": 4.0,
        "microbial_umol_per_h": 0.0,
        "logger_clock_gain": 1.0,
        "optode_drift_sat": 0.0,
        "end_read_offset_sat": 0.0,
    }
    d = {
        "set_temp_c": 20.0,
        "set_salinity": 0.0,
        "set_vol_ml": 500.0,
        "set_stir_rpm": 300.0,
        "organism_mass_g": 5.0,
        "set_incubation_h": 4.0,
        "phase_zero": 0.0,
        "phase_air": 0.0,
        "conc_start": 0.0,
        "meas_time_h": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["water_temp_c", "salinity_psu", "baro_kpa"],
    "s2": ["dye_ksv", "phase_offset_deg", "optode_gain", "zero_residual_sat"],
    "s3": ["air_sat_true", "air_cal_temp_c", "humidity_frac"],
    "s4": ["chamber_vol_ml", "seal_leak_umol_per_h", "stir_mix"],
    "s5": ["baseline_sat_true", "sensor_temp_offset_c", "baseline_lag_sat"],
    "s6": ["incubation_h", "microbial_umol_per_h", "logger_clock_gain"],
    "s7": ["optode_drift_sat", "end_read_offset_sat"],
}

TYPICAL = {
    "water_temp_c": 0.2,
    "salinity_psu": 0.2,
    "baro_kpa": 0.3,
    "dye_ksv": 0.001,
    "phase_offset_deg": 0.3,
    "optode_gain": 0.01,
    "zero_residual_sat": 0.005,
    "air_sat_true": 0.01,
    "air_cal_temp_c": 0.3,
    "humidity_frac": 0.02,
    "chamber_vol_ml": 3.0,
    "seal_leak_umol_per_h": 0.3,
    "stir_mix": 0.03,
    "baseline_sat_true": 0.01,
    "sensor_temp_offset_c": 0.2,
    "baseline_lag_sat": 0.01,
    "incubation_h": 0.05,
    "microbial_umol_per_h": 0.5,
    "logger_clock_gain": 0.01,
    "optode_drift_sat": 0.01,
    "end_read_offset_sat": 0.01,
}

DRIFTS = ["water_temp_c", "baro_kpa", "optode_drift_sat"]

LIMITS = {
    "water_temp_c": [-2.0, 40.0],
    "salinity_psu": [0.0, 40.0],
    "baro_kpa": [80.0, 110.0],
    "dye_ksv": [0.0, 1.0],
    "phase_offset_deg": [-30.0, 30.0],
    "optode_gain": [0.0, 3.0],
    "zero_residual_sat": [0.0, 1.0],
    "air_sat_true": [0.0, 1.0],
    "air_cal_temp_c": [-2.0, 40.0],
    "humidity_frac": [0.0, 1.0],
    "chamber_vol_ml": [0.0, 2000.0],
    "seal_leak_umol_per_h": [0.0, 50.0],
    "stir_mix": [0.0, 1.0],
    "baseline_sat_true": [0.0, 1.0],
    "sensor_temp_offset_c": [-10.0, 10.0],
    "baseline_lag_sat": [-1.0, 1.0],
    "incubation_h": [0.0, 48.0],
    "microbial_umol_per_h": [0.0, 50.0],
    "logger_clock_gain": [0.0, 3.0],
    "optode_drift_sat": [-1.0, 1.0],
    "end_read_offset_sat": [-1.0, 1.0],
}

def _clamp(x, lo, hi):
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x

def _ph2o(t):
    return 0.04 * _clamp(t, -50.0, 80.0) + 0.0035 * _clamp(t, -50.0, 80.0) * _clamp(t, -50.0, 80.0)

def _po2(baro, t, humidity):
    v = 0.2095 * (baro - _ph2o(t) * _clamp(humidity, 0.0, 1.0))
    return v if v > 0.0 else 0.0

def _solub(t, sal):
    s = 300.0 - 6.0 * (t - 10.0) - 2.0 * sal
    return s if s > 1.0 else 1.0

def _phase(po2, gain, off, ksv):
    denom = 1.0 + (ksv if ksv > 0.0 else 0.0) * (po2 if po2 > 0.0 else 0.0)
    if denom < 1e-9:
        denom = 1e-9
    return off + gain * 60.0 / denom

def _inv(x):
    if x > 1e-9 or x < -1e-9:
        return 1.0 / x
    return 1e9

def _sat(phase, pz, pa):
    b = _inv(pa) - _inv(pz)
    if b < 1e-12 and b > -1e-12:
        return 0.0
    return (_inv(phase) - _inv(pz)) / b

def act_s1(w, d):
    w["water_temp_c"] = d["set_temp_c"]
    w["salinity_psu"] = d["set_salinity"]

def check_s1(w, d, look):
    look("water bath temperature, C", w["water_temp_c"], 18.0, 22.0)
    look("prepared salinity, PSU", w["salinity_psu"], 0.0, 5.0)
    look("barometer, kPa", w["baro_kpa"], 98.0, 104.0)

def act_s2(w, d):
    po2_ref = _po2(w["baro_kpa"], w["water_temp_c"], 1.0)
    po2_zero = w["zero_residual_sat"] * po2_ref
    d["phase_zero"] = _phase(po2_zero, w["optode_gain"], w["phase_offset_deg"], w["dye_ksv"])

def check_s2(w, d, look):
    look("zero-point phase, deg", d["phase_zero"], 55.0, 65.0)

def act_s3(w, d):
    po2_cal = w["air_sat_true"] * _po2(w["baro_kpa"], w["air_cal_temp_c"], w["humidity_frac"])
    d["phase_air"] = _phase(po2_cal, w["optode_gain"], w["phase_offset_deg"], w["dye_ksv"])

def check_s3(w, d, look):
    look("air-saturation phase, deg", d["phase_air"], 26.0, 34.0)
    look("air-cal temperature, C", w["air_cal_temp_c"], 18.0, 22.0, stops=False)

def act_s4(w, d):
    pass

def check_s4(w, d, look):
    look("chamber fill volume, ml", w["chamber_vol_ml"], 480.0, 520.0)
    look("stirrer mixing, fraction", w["stir_mix"], 0.9, 1.0)
    look("leak test, umol/h", w["seal_leak_umol_per_h"], 0.0, 2.0, stops=False)

def act_s5(w, d):
    po2_base = w["baseline_sat_true"] * _po2(w["baro_kpa"], w["water_temp_c"], 1.0)
    phase_b = _phase(po2_base, w["optode_gain"], w["phase_offset_deg"], w["dye_ksv"])
    sat_rep = _sat(phase_b, d["phase_zero"], d["phase_air"]) + w["baseline_lag_sat"]
    s_rep = _solub(w["water_temp_c"] + w["sensor_temp_offset_c"], d["set_salinity"])
    d["conc_start"] = sat_rep * s_rep

def check_s5(w, d, look):
    po2_base = w["baseline_sat_true"] * _po2(w["baro_kpa"], w["water_temp_c"], 1.0)
    phase_b = _phase(po2_base, w["optode_gain"], w["phase_offset_deg"], w["dye_ksv"])
    sat_rep = _sat(phase_b, d["phase_zero"], d["phase_air"]) + w["baseline_lag_sat"]
    look("baseline O2 saturation, %", sat_rep * 100.0, 95.0, 105.0)
    look("baseline O2, umol/L", d["conc_start"], 200.0, 260.0, stops=False)

def act_s6(w, d):
    d["meas_time_h"] = w["incubation_h"] * w["logger_clock_gain"]

def check_s6(w, d, look):
    look("logger water temperature, C", w["water_temp_c"], 18.0, 22.0)
    look("logged incubation time, h", w["incubation_h"] * w["logger_clock_gain"], 3.5, 4.5, stops=False)

def act_s7(w, d):
    pass

def result(w, d, effect):
    s_true = _solub(w["water_temp_c"], w["salinity_psu"])
    s_rep = _solub(w["water_temp_c"] + w["sensor_temp_offset_c"], d["set_salinity"])
    po2w = _po2(w["baro_kpa"], w["water_temp_c"], 1.0)
    c_start_true = w["baseline_sat_true"] * s_true
    incub = w["incubation_h"]
    a_net = effect * 40.0 + w["microbial_umol_per_h"] * incub - w["seal_leak_umol_per_h"] * incub
    v_true_l = w["chamber_vol_ml"] / 1000.0
    if v_true_l < 1e-9:
        v_true_l = 1e-9
    dc = a_net / v_true_l
    c_end_true = _clamp(c_start_true - dc, 0.0, s_true)
    denom_s = s_true if s_true > 1e-9 else 1e-9
    sat_end_true = c_end_true / denom_s
    po2_end = sat_end_true * po2w
    po2_end_sensed = po2_end * _clamp(w["stir_mix"], 0.0, 1.0)
    phase_end = _phase(po2_end_sensed, w["optode_gain"], w["phase_offset_deg"], w["dye_ksv"])
    sat_end_rep = _sat(phase_end, d["phase_zero"], d["phase_air"]) + w["optode_drift_sat"] + w["end_read_offset_sat"]
    conc_end_rep = sat_end_rep * s_rep
    conc_start_rep = d["conc_start"]
    meas_time = d["meas_time_h"]
    if meas_time < 1e-9:
        meas_time = 1e-9
    mass = d["organism_mass_g"]
    if mass < 1e-9:
        mass = 1e-9
    v_soft_l = d["set_vol_ml"] / 1000.0
    if v_soft_l < 0.0:
        v_soft_l = 0.0
    return (conc_start_rep - conc_end_rep) * v_soft_l / meas_time / mass

def check_s7(w, d, look):
    look("reported run time, h", w["incubation_h"] * w["logger_clock_gain"], 3.5, 4.5, stops=False)

FLAT = 1.5
