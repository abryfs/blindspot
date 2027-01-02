NAME = "Intermittent-flow fish respirometer"
SUMMARY = "A fish sits in a sealed, temperature-controlled water chamber while an optical oxygen optode logs the fall in dissolved oxygen over a timed closed period. A blank period gives the background microbial rate, and the net fall is scaled by water volume and fish mass to report mass-specific oxygen uptake (MO2, mg O2 per kg per minute)."
STEPS = [
    {"id": "s1", "does": "Fill the chamber, run the chiller to the set temperature, and read temperature and salinity"},
    {"id": "s2", "does": "Weigh the fish on the balance and store its mass"},
    {"id": "s3", "does": "Read the barometer and two-point calibrate the oxygen optode (zero solution and air-saturated water)"},
    {"id": "s4", "does": "Run a closed blank period on the empty chamber to get the background oxygen fall"},
    {"id": "s5", "does": "Place the fish, seal and flush to air saturation, and read the starting oxygen"},
    {"id": "s6", "does": "Run the closed measurement period, log the oxygen fall, and read the MO2"},
]

def start():
    w = {
        "chamber_volume_ml": 500.0,
        "water_temp_c": 15.0,
        "temp_offset_c": 0.0,
        "salinity_ppt": 0.0,
        "fish_mass_g": 30.0,
        "balance_offset_g": 0.0,
        "balance_gain": 1.0,
        "optode_cal_zero_frac": 0.0,
        "optode_cal_air_frac": 1.0,
        "optode_span_drift": 1.0,
        "baro_kpa": 101.3,
        "background_rate_mgL_per_min": 0.01,
        "leak_rate_mgL_per_min": 0.005,
        "blank_start_frac": 1.0,
        "fish_volume_ml": 20.0,
        "flush_start_frac": 1.0,
        "mix_frac": 1.0,
        "reseal_spike_mgL": 0.0,
        "meas_duration_offset_min": 0.0,
        "meas_o2_offset_mgL": 0.0,
        "slope_fit_gain": 1.0,
        "report_scale": 1.0,
    }
    d = {
        "set_temp_c": 15.0,
        "set_salinity_ppt": 0.0,
        "baro_kpa": 101.3,
        "meas_minutes": 20.0,
        "blank_minutes": 20.0,
        "chamber_volume_ml": 500.0,
        "bal_mass_g": 0.0,
        "fish_vol_stored": 0.0,
        "c0_true": 0.0,
        "blank_slope": 0.0,
        "meas_start_conc": 0.0,
        "meas_start_pct": 0.0,
        "blank_start_pct": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["chamber_volume_ml", "water_temp_c", "temp_offset_c", "salinity_ppt"],
    "s2": ["fish_mass_g", "balance_offset_g", "balance_gain"],
    "s3": ["optode_cal_zero_frac", "optode_cal_air_frac", "optode_span_drift", "baro_kpa"],
    "s4": ["background_rate_mgL_per_min", "leak_rate_mgL_per_min", "blank_start_frac"],
    "s5": ["fish_volume_ml", "flush_start_frac", "mix_frac", "reseal_spike_mgL"],
    "s6": ["meas_duration_offset_min", "meas_o2_offset_mgL", "slope_fit_gain", "report_scale"],
}

TYPICAL = {
    "chamber_volume_ml": 2.0,
    "water_temp_c": 0.3,
    "temp_offset_c": 0.1,
    "salinity_ppt": 0.2,
    "fish_mass_g": 0.05,
    "balance_offset_g": 0.02,
    "balance_gain": 0.002,
    "optode_cal_zero_frac": 0.005,
    "optode_cal_air_frac": 0.01,
    "optode_span_drift": 0.01,
    "baro_kpa": 0.3,
    "background_rate_mgL_per_min": 0.003,
    "leak_rate_mgL_per_min": 0.002,
    "blank_start_frac": 0.01,
    "fish_volume_ml": 1.0,
    "flush_start_frac": 0.01,
    "mix_frac": 0.02,
    "reseal_spike_mgL": 0.05,
    "meas_duration_offset_min": 0.2,
    "meas_o2_offset_mgL": 0.05,
    "slope_fit_gain": 0.01,
    "report_scale": 0.005,
}

DRIFTS = ["water_temp_c", "optode_span_drift", "background_rate_mgL_per_min", "leak_rate_mgL_per_min", "meas_o2_offset_mgL"]

LIMITS = {
    "chamber_volume_ml": [0.0, 2000.0],
    "water_temp_c": [0.0, 40.0],
    "temp_offset_c": [-5.0, 5.0],
    "salinity_ppt": [0.0, 40.0],
    "fish_mass_g": [0.0, 5000.0],
    "balance_offset_g": [-100.0, 100.0],
    "balance_gain": [0.0, 3.0],
    "optode_cal_zero_frac": [0.0, 1.0],
    "optode_cal_air_frac": [0.0, 1.0],
    "optode_span_drift": [0.0, 3.0],
    "baro_kpa": [0.0, 120.0],
    "background_rate_mgL_per_min": [0.0, 5.0],
    "leak_rate_mgL_per_min": [0.0, 5.0],
    "blank_start_frac": [0.0, 1.0],
    "fish_volume_ml": [0.0, 2000.0],
    "flush_start_frac": [0.0, 1.0],
    "mix_frac": [0.0, 1.0],
    "reseal_spike_mgL": [0.0, 20.0],
    "meas_duration_offset_min": [-20.0, 20.0],
    "meas_o2_offset_mgL": [-20.0, 20.0],
    "slope_fit_gain": [0.0, 3.0],
    "report_scale": [0.0, 100.0],
}

NOMINAL_FISH_RATE = 0.1

def o2_sat(T, S, P):
    base = 14.6 - 0.41 * T
    if base < 0.01:
        base = 0.01
    sal_factor = 1.0 - 0.0055 * S
    if sal_factor < 0.0:
        sal_factor = 0.0
    p_factor = P / 101.325
    if p_factor < 0.0:
        p_factor = 0.0
    return base * sal_factor * p_factor

def optode_frac(c_true, w):
    cst = o2_sat(w["water_temp_c"], w["salinity_ppt"], w["baro_kpa"])
    if cst < 1e-9:
        tf = 0.0
    else:
        tf = c_true / cst
    denom = w["optode_cal_air_frac"] - w["optode_cal_zero_frac"]
    if abs(denom) < 1e-9:
        denom = 1e-9
    return w["optode_span_drift"] * (tf - w["optode_cal_zero_frac"]) / denom

def optode_read(c_true, w, d, foul):
    rep = optode_frac(c_true, w)
    t_used = w["water_temp_c"] + w["temp_offset_c"]
    cst_dev = o2_sat(t_used, d["set_salinity_ppt"], d["baro_kpa"])
    return rep * cst_dev + foul

def act_s1(w, d):
    w["water_temp_c"] = d["set_temp_c"]

def check_s1(w, d, look):
    look("thermistor water temperature, C", w["water_temp_c"] + w["temp_offset_c"], 14.0, 16.0)
    look("fill volume against the mark, ml", w["chamber_volume_ml"], 450.0, 550.0, stops=False)
    look("refractometer salinity, ppt", w["salinity_ppt"], 0.0, 5.0, stops=False)

def act_s2(w, d):
    d["bal_mass_g"] = w["fish_mass_g"] * w["balance_gain"] + w["balance_offset_g"]

def check_s2(w, d, look):
    look("balance reading, g", d["bal_mass_g"], 20.0, 40.0)

def act_s3(w, d):
    pass

def check_s3(w, d, look):
    look("optode air-saturation reading, %", optode_frac(o2_sat(w["water_temp_c"], w["salinity_ppt"], w["baro_kpa"]) * w["optode_cal_air_frac"], w) * 100.0, 98.0, 102.0)
    look("barometer, kPa", w["baro_kpa"], 95.0, 106.0, stops=False)

def act_s4(w, d):
    cst = o2_sat(w["water_temp_c"], w["salinity_ppt"], w["baro_kpa"])
    c0b = w["blank_start_frac"] * cst
    durb = d["blank_minutes"]
    if durb <= 1e-6:
        durb = 1e-6
    drawb = w["background_rate_mgL_per_min"] - w["leak_rate_mgL_per_min"]
    cendb = c0b - drawb * durb
    if cendb < 0.0:
        cendb = 0.0
    m0 = optode_read(c0b, w, d, 0.0)
    mend = optode_read(cendb, w, d, 0.0)
    d["blank_slope"] = (m0 - mend) / durb
    d["blank_start_pct"] = optode_frac(c0b, w) * 100.0

def check_s4(w, d, look):
    look("blank background fall, mg/L/min", d["blank_slope"], 0.0, 0.05)
    look("blank start oxygen, %", d["blank_start_pct"], 90.0, 105.0, stops=False)

def act_s5(w, d):
    d["fish_vol_stored"] = w["fish_volume_ml"]
    cst = o2_sat(w["water_temp_c"], w["salinity_ppt"], w["baro_kpa"])
    c0 = w["flush_start_frac"] * cst + w["reseal_spike_mgL"]
    if c0 < 0.0:
        c0 = 0.0
    d["c0_true"] = c0
    d["meas_start_conc"] = optode_read(c0, w, d, 0.0)
    d["meas_start_pct"] = optode_frac(c0, w) * 100.0

def check_s5(w, d, look):
    look("starting oxygen, %", d["meas_start_pct"], 90.0, 105.0)
    look("fish volume by displacement, ml", d["fish_vol_stored"], 0.0, 100.0, stops=False)

def act_s6(w, d):
    pass

def check_s6(w, d, look):
    look("logged chamber temperature, C", w["water_temp_c"] + w["temp_offset_c"], 14.0, 16.0)
    look("measurement duration, min", d["meas_minutes"] + w["meas_duration_offset_min"], 18.0, 22.0, stops=False)

def result(w, d, effect):
    c0 = d["c0_true"]
    dur = d["meas_minutes"] + w["meas_duration_offset_min"]
    if dur <= 1e-6:
        dur = 1e-6
    fish_rate = effect * NOMINAL_FISH_RATE
    draw = fish_rate + w["background_rate_mgL_per_min"] - w["leak_rate_mgL_per_min"]
    c_end_true = c0 - draw * dur
    if c_end_true < 0.0:
        c_end_true = 0.0
    c_end_seen = c0 - w["mix_frac"] * (c0 - c_end_true)
    meas_end = optode_read(c_end_seen, w, d, w["meas_o2_offset_mgL"])
    denom_t = d["meas_minutes"]
    if denom_t <= 1e-6:
        denom_t = 1e-6
    slope = (d["meas_start_conc"] - meas_end) / denom_t
    net = slope - d["blank_slope"]
    v_w = (d["chamber_volume_ml"] - d["fish_vol_stored"]) / 1000.0
    if v_w <= 1e-6:
        v_w = 1e-6
    mass_kg = d["bal_mass_g"] / 1000.0
    if mass_kg <= 1e-9:
        mass_kg = 1e-9
    return net * v_w / mass_kg * w["slope_fit_gain"] * w["report_scale"]

FLAT = 1.0
