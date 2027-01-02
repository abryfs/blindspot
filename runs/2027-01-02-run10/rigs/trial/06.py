NAME = "FermBatch-pHDO"
SUMMARY = "A 5-litre stirred fermenter runs a batch culture under pH control (acid/base addition against a glass electrode) and dissolved-oxygen control (stirrer/air against a DO probe), both held against calibrated set points at 37 C. At the end a broth sample is diluted and the product titre is read on a spectrophotometer, giving grams per litre of product."
STEPS = [
    {"id": "s1", "does": "Calibrate the pH electrode in buffer 7 and buffer 4 and store zero and slope"},
    {"id": "s2", "does": "Calibrate the DO probe: zero in nitrogen, span in air, and store zero and span"},
    {"id": "s3", "does": "Charge medium and heat the vessel to the temperature set point"},
    {"id": "s4", "does": "Inoculate with seed culture"},
    {"id": "s5", "does": "Run the controlled batch, holding pH and DO to set point over the fermentation"},
    {"id": "s6", "does": "Take a broth sample, dilute it and read the product titre on the spectrophotometer"},
]
def start():
    w = {
        "ph_offset_mv": 0.0,
        "ph_slope": 1.0,
        "buffer7_err": 0.0,
        "buffer4_err": 0.0,
        "do_zero_true": 0.0,
        "do_span": 1.0,
        "do_air_err": 0.0,
        "broth_c": 25.0,
        "rtd_off_c": 0.0,
        "medium_l": 0.0,
        "inoculum_l": 0.0,
        "seed_viability": 1.0,
        "seed_od": 1.0,
        "broth_ph": 7.0,
        "broth_do": 100.0,
        "base_added_l": 0.0,
        "spec_path_cm": 1.0,
        "spec_gain": 1.0,
        "dil_err_frac": 0.0,
        "sample_l": 0.0,
    }
    d = {
        "set_ph": 6.8,
        "set_do": 40.0,
        "set_c": 37.0,
        "ph_zero_mv": 0.0,
        "ph_sens": 59.16,
        "do_zero": 0.0,
        "do_span_stored": 1.0,
        "set_medium_l": 5.0,
        "set_inoc_l": 0.25,
        "path_ref_cm": 1.0,
        "dilution_set": 10.0,
        "base_rate": 0.2,
        "product_gL": 0.0,
        "set_sample_l": 0.01,
    }
    return w, d
OWNS = {
    "s1": ["ph_offset_mv", "ph_slope", "buffer7_err", "buffer4_err"],
    "s2": ["do_zero_true", "do_span", "do_air_err"],
    "s3": ["broth_c", "rtd_off_c", "medium_l"],
    "s4": ["inoculum_l", "seed_viability", "seed_od"],
    "s5": ["broth_ph", "broth_do", "base_added_l"],
    "s6": ["spec_path_cm", "spec_gain", "dil_err_frac", "sample_l"],
}
TYPICAL = {
    "ph_offset_mv": 2.0,
    "ph_slope": 0.02,
    "buffer7_err": 0.02,
    "buffer4_err": 0.02,
    "do_zero_true": 0.5,
    "do_span": 0.02,
    "do_air_err": 2.0,
    "broth_c": 0.3,
    "rtd_off_c": 0.2,
    "medium_l": 0.05,
    "inoculum_l": 0.002,
    "seed_viability": 0.02,
    "seed_od": 0.05,
    "broth_ph": 0.05,
    "broth_do": 3.0,
    "base_added_l": 0.01,
    "spec_path_cm": 0.01,
    "spec_gain": 0.02,
    "dil_err_frac": 0.02,
    "sample_l": 0.0005,
}
DRIFTS = ["ph_offset_mv", "broth_c", "broth_ph", "broth_do"]
LIMITS = {
    "ph_offset_mv": [-200.0, 200.0],
    "ph_slope": [0.0, 1.5],
    "buffer7_err": [-2.0, 2.0],
    "buffer4_err": [-2.0, 2.0],
    "do_zero_true": [-50.0, 50.0],
    "do_span": [0.0, 5.0],
    "do_air_err": [-100.0, 100.0],
    "broth_c": [0.0, 130.0],
    "rtd_off_c": [-20.0, 20.0],
    "medium_l": [0.0, 10.0],
    "inoculum_l": [0.0, 2.0],
    "seed_viability": [0.0, 1.0],
    "seed_od": [0.0, 20.0],
    "broth_ph": [0.0, 14.0],
    "broth_do": [0.0, 300.0],
    "base_added_l": [0.0, 2.0],
    "spec_path_cm": [0.0, 10.0],
    "spec_gain": [0.0, 5.0],
    "dil_err_frac": [-0.99, 20.0],
    "sample_l": [0.0, 0.1],
}
def act_s1(w, d):
    S = 59.16 * w["ph_slope"]
    ph7 = 7.0 + w["buffer7_err"]
    ph4 = 4.0 + w["buffer4_err"]
    E7 = w["ph_offset_mv"] + S * (7.0 - ph7)
    E4 = w["ph_offset_mv"] + S * (7.0 - ph4)
    d["ph_zero_mv"] = E7
    d["ph_sens"] = (E4 - E7) / 3.0
def check_s1(w, d, look):
    look("pH calibration slope, mV per pH", d["ph_sens"], 55.0, 61.0, stops=True)
    look("pH calibration zero, mV", d["ph_zero_mv"], -30.0, 30.0, stops=False)
def act_s2(w, d):
    sig0 = w["do_zero_true"]
    air_true = 100.0 + w["do_air_err"]
    sig_air = w["do_zero_true"] + w["do_span"] * air_true
    d["do_zero"] = sig0
    d["do_span_stored"] = (sig_air - sig0) / 100.0
def check_s2(w, d, look):
    look("DO sensor zero current, nA", d["do_zero"], -5.0, 5.0, stops=False)
    look("DO calibration span, nA per percent", d["do_span_stored"], 0.9, 1.1, stops=True)
def act_s3(w, d):
    w["broth_c"] = d["set_c"] - w["rtd_off_c"]
    w["medium_l"] = d["set_medium_l"]
def check_s3(w, d, look):
    look("broth temperature, C", w["broth_c"] + w["rtd_off_c"], 36.5, 37.5, stops=True)
    look("medium charge, L", w["medium_l"], 4.7, 5.3, stops=False)
def act_s4(w, d):
    w["inoculum_l"] = d["set_inoc_l"]
def check_s4(w, d, look):
    look("inoculum volume, L", w["inoculum_l"], 0.20, 0.30, stops=False)
    look("seed optical density", w["seed_od"], 0.5, 3.0, stops=False)
def act_s5(w, d):
    S = 59.16 * w["ph_slope"]
    denomS = S if abs(S) > 1e-9 else 1e-9
    E_target = d["ph_zero_mv"] + d["ph_sens"] * (7.0 - d["set_ph"])
    true_ph = 7.0 - (E_target - w["ph_offset_mv"]) / denomS
    w["broth_ph"] = max(0.0, min(14.0, true_ph))
    denomsp = w["do_span"] if abs(w["do_span"]) > 1e-9 else 1e-9
    sig_target = d["set_do"] * d["do_span_stored"] + d["do_zero"]
    true_do = (sig_target - w["do_zero_true"]) / denomsp
    w["broth_do"] = max(0.0, min(300.0, true_do))
    gph = math.exp(-((w["broth_ph"] - 6.8) / 0.6) ** 2)
    gdo = min(1.0, max(0.0, w["broth_do"]) / 30.0)
    gtemp = math.exp(-((w["broth_c"] - 37.0) / 3.0) ** 2)
    viab = max(0.0, min(1.0, w["seed_viability"]))
    seed = max(0.0, w["inoculum_l"] * w["seed_od"])
    target_seed = d["set_inoc_l"] if abs(d["set_inoc_l"]) > 1e-9 else 1e-9
    inoc = min(1.0, seed / target_seed)
    g = gph * gdo * gtemp * viab * inoc
    d["product_gL"] = 20.0 * g
    w["base_added_l"] = d["base_rate"] * g
def check_s5(w, d, look):
    sens = d["ph_sens"] if abs(d["ph_sens"]) > 1e-9 else 1e-9
    E_now = w["ph_offset_mv"] + 59.16 * w["ph_slope"] * (7.0 - w["broth_ph"])
    ph_read = 7.0 - (E_now - d["ph_zero_mv"]) / sens
    look("pH trace, pH", ph_read, 6.5, 7.1, stops=False)
    span = d["do_span_stored"] if abs(d["do_span_stored"]) > 1e-9 else 1e-9
    sig_now = w["do_zero_true"] + w["do_span"] * w["broth_do"]
    do_read = (sig_now - d["do_zero"]) / span
    look("dissolved oxygen trace, percent", do_read, 20.0, 80.0, stops=False)
    look("batch temperature trace, C", w["broth_c"] + w["rtd_off_c"], 36.0, 38.0, stops=True)
    look("base added, L", w["base_added_l"], 0.0, 0.5, stops=False)
def act_s6(w, d):
    w["sample_l"] = d["set_sample_l"]
def check_s6(w, d, look):
    look("cuvette path length, cm", w["spec_path_cm"], 0.9, 1.1, stops=False)
    look("sample volume, mL", w["sample_l"] * 1000.0, 8.0, 12.0, stops=False)
def result(w, d, effect):
    ref = d["path_ref_cm"] if abs(d["path_ref_cm"]) > 1e-9 else 1e-9
    pathf = w["spec_path_cm"] / ref
    dd = 1.0 + w["dil_err_frac"]
    dd = dd if abs(dd) > 1e-9 else 1e-9
    dil = 1.0 / dd
    return effect * d["product_gL"] * pathf * w["spec_gain"] * dil
FLAT = 10.0
