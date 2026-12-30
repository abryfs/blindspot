NAME = "AKTA-style prep chromatography column with fraction collector"

SUMMARY = "Mobile phase is pumped through a packed column at a set flow while an in-line UV detector watches the eluate and a fraction collector cuts it into fixed tubes. The tubes under the target peak are pooled and read on a bench spectrophotometer, giving the recovered mass of purified analyte."

STEPS = [
    {"id": "s1", "does": "Equilibrate the column: set the column oven temperature and the pump flow rate"},
    {"id": "s2", "does": "Flow mobile phase through the UV flow cell, warm the lamp and autozero the baseline"},
    {"id": "s3", "does": "Inject the sample onto the head of the column"},
    {"id": "s4", "does": "Run the mobile phase; the analyte band migrates and elutes as a peak"},
    {"id": "s5", "does": "The fraction collector cuts the eluate into fixed timed tubes"},
    {"id": "s6", "does": "Read the chromatogram, identify the peak tubes and pool them"},
    {"id": "s7", "does": "Read the pooled fraction on the bench spectrophotometer and report recovered mass"},
]

def start():
    w = {
        "oven_off_c": 0.0,
        "col_temp_c": 0.0,
        "flow_off_mlmin": 0.0,
        "flow_mlmin": 0.0,
        "detector_off_au": 0.0,
        "lamp_intensity": 1.0,
        "path_length_cm": 1.0,
        "sample_mass_mg": 5.0,
        "load_loss_frac": 0.0,
        "retention_ml": 12.0,
        "peak_width_ml": 1.0,
        "eps_true": 20.0,
        "frac_off_ml": 0.0,
        "pool_loss_frac": 0.0,
        "read_gain": 1.0,
        "cuvette_off_au": 0.0,
        "bench_path_cm": 1.0,
    }
    d = {
        "set_temp_c": 25.0,
        "set_flow_mlmin": 1.0,
        "nominal_retention_ml": 12.0,
        "set_retention_ml": 12.0,
        "set_gradient_ml": 20.0,
        "set_frac_min": 1.0,
        "set_load_mg": 5.0,
        "stored_zero_au": 0.0,
        "eps": 20.0,
        "bench_path_entered_cm": 1.0,
        "blank_au": 0.0,
        "pooled_vol_ml": 3.0,
        "n_pool": 3.0,
    }
    return w, d

OWNS = {
    "s1": ["oven_off_c", "col_temp_c", "flow_off_mlmin", "flow_mlmin"],
    "s2": ["detector_off_au", "lamp_intensity", "path_length_cm"],
    "s3": ["sample_mass_mg", "load_loss_frac"],
    "s4": ["retention_ml", "peak_width_ml", "eps_true"],
    "s5": ["frac_off_ml"],
    "s6": ["pool_loss_frac"],
    "s7": ["read_gain", "cuvette_off_au", "bench_path_cm"],
}

TYPICAL = {
    "oven_off_c": 0.5,
    "col_temp_c": 0.3,
    "flow_off_mlmin": 0.02,
    "flow_mlmin": 0.02,
    "detector_off_au": 0.5,
    "lamp_intensity": 0.03,
    "path_length_cm": 0.01,
    "sample_mass_mg": 0.1,
    "load_loss_frac": 0.02,
    "retention_ml": 0.3,
    "peak_width_ml": 0.1,
    "eps_true": 0.5,
    "frac_off_ml": 0.03,
    "pool_loss_frac": 0.02,
    "read_gain": 0.01,
    "cuvette_off_au": 0.5,
    "bench_path_cm": 0.01,
}

DRIFTS = ["col_temp_c", "lamp_intensity"]

def act_s1(w, d):
    w["col_temp_c"] = d["set_temp_c"] + w["oven_off_c"]
    w["flow_mlmin"] = d["set_flow_mlmin"] + w["flow_off_mlmin"]

def check_s1(w, d, look):
    look("column oven display, C", w["col_temp_c"] - w["oven_off_c"], 23.0, 27.0)
    look("column backpressure, bar", 50.0 * w["flow_mlmin"], 20.0, 150.0)

def act_s2(w, d):
    d["stored_zero_au"] = w["detector_off_au"]

def check_s2(w, d, look):
    look("UV lamp energy, relative", w["lamp_intensity"], 0.7, 1.3)
    look("baseline absorbance after autozero, mAU", w["detector_off_au"] - d["stored_zero_au"], -2.0, 2.0, stops=False)

def act_s3(w, d):
    pass

def check_s3(w, d, look):
    look("autosampler reported load, mg", d["set_load_mg"], 0.5, 20.0, stops=False)

def act_s4(w, d):
    w["retention_ml"] = w["retention_ml"] * (1.0 - 0.01 * (w["col_temp_c"] - d["set_temp_c"]))

def check_s4(w, d, look):
    pwg = w["peak_width_ml"] if w["peak_width_ml"] > 1e-9 else 1e-9
    peak_conc = w["sample_mass_mg"] / pwg
    a_peak = w["lamp_intensity"] * w["eps_true"] * peak_conc * w["path_length_cm"] + (w["detector_off_au"] - d["stored_zero_au"])
    look("chromatogram peak height, mAU", a_peak, 5.0, 2000.0)
    look("observed peak retention, mL", w["retention_ml"], d["set_retention_ml"] - 3.0, d["set_retention_ml"] + 3.0)

def act_s5(w, d):
    pass

def check_s5(w, d, look):
    tube_vol = w["flow_mlmin"] * d["set_frac_min"] + w["frac_off_ml"]
    look("collected fraction volume, mL", tube_vol, 0.8, 1.2, stops=False)

def act_s6(w, d):
    pass

def check_s6(w, d, look):
    tube_vol = w["flow_mlmin"] * d["set_frac_min"] + w["frac_off_ml"]
    look("pooled volume, mL", d["n_pool"] * tube_vol, 2.5, 3.5, stops=False)

def act_s7(w, d):
    pass

def check_s7(w, d, look):
    tube_vol = w["flow_mlmin"] * d["set_frac_min"] + w["frac_off_ml"]
    pv = d["n_pool"] * tube_vol
    pwg = w["peak_width_ml"] if w["peak_width_ml"] > 1e-9 else 1e-9
    peak_conc = w["sample_mass_mg"] / pwg
    a_peak = w["lamp_intensity"] * w["eps_true"] * peak_conc * w["path_length_cm"]
    detect = min(1.0, max(0.0, a_peak / 2.0))
    coverage = (d["set_gradient_ml"] - (w["retention_ml"] - 2.0 * pwg)) / (4.0 * pwg)
    coverage = min(1.0, max(0.0, coverage))
    capture = coverage * detect
    recovered = w["sample_mass_mg"] * capture * (1.0 - w["pool_loss_frac"])
    conc = recovered / pv if abs(pv) > 1e-9 else 0.0
    a_meas = w["read_gain"] * w["eps_true"] * conc * w["bench_path_cm"] + w["cuvette_off_au"]
    look("pooled fraction absorbance, mAU", a_meas, 5.0, 100.0, stops=False)

def result(w, d, effect):
    tube_vol = w["flow_mlmin"] * d["set_frac_min"] + w["frac_off_ml"]
    pv = d["n_pool"] * tube_vol
    pwg = w["peak_width_ml"] if w["peak_width_ml"] > 1e-9 else 1e-9
    peak_conc = w["sample_mass_mg"] / pwg
    a_peak = w["lamp_intensity"] * w["eps_true"] * peak_conc * w["path_length_cm"]
    detect = min(1.0, max(0.0, a_peak / 2.0))
    coverage = (d["set_gradient_ml"] - (w["retention_ml"] - 2.0 * pwg)) / (4.0 * pwg)
    coverage = min(1.0, max(0.0, coverage))
    capture = coverage * detect
    recovered = w["sample_mass_mg"] * capture * (1.0 - w["pool_loss_frac"])
    conc = recovered / pv if abs(pv) > 1e-9 else 0.0
    a_meas = w["read_gain"] * w["eps_true"] * conc * w["bench_path_cm"] + w["cuvette_off_au"]
    denom = d["eps"] * d["bench_path_entered_cm"]
    reported_conc = (a_meas - d["blank_au"]) / denom if abs(denom) > 1e-9 else 0.0
    reported_mass = reported_conc * d["pooled_vol_ml"]
    sl = d["set_load_mg"] if abs(d["set_load_mg"]) > 1e-9 else 1e-9
    return effect * reported_mass / sl

FLAT = 0.5
