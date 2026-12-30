NAME = "FedBatchRig"
SUMMARY = "A one-litre fed-batch bioreactor is calibrated, filled, inoculated, and held at set temperature, dissolved oxygen and pH while glucose is fed. The culture grows and makes a secreted product, and the final product titre is read off a standard-curve assay in g/L."
STEPS = [
    {"id": "s1", "does": "Calibrate the pH electrode against two buffers and store its slope and offset"},
    {"id": "s2", "does": "Fill the vessel with sterile medium to the working volume and set initial glucose"},
    {"id": "s3", "does": "Inoculate with seed culture"},
    {"id": "s4", "does": "Set the temperature and dissolved-oxygen control loops"},
    {"id": "s5", "does": "Bring the broth to the pH set point by controlled base addition"},
    {"id": "s6", "does": "Feed glucose over the fed-batch via the peristaltic pump"},
    {"id": "s7", "does": "Draw a sample and read optical density for cell mass"},
    {"id": "s8", "does": "Harvest and assay the product titre (result)"},
]
def start():
    w = {
        "ph_slope_true": 59.2,
        "ph_asym_true": 0.0,
        "medium_ml": 1000.0,
        "init_glucose_g": 20.0,
        "seed_viable": 5.0e8,
        "contam": 0.0,
        "rtd_off_c": 0.0,
        "broth_c": 20.0,
        "do_true": 100.0,
        "do_gain": 1.0,
        "ph_true": 7.0,
        "pump_err": 1.0,
        "fed_glucose_g": 0.0,
        "od_path_cm": 1.0,
        "od_blank_a": 0.0,
        "assay_gain": 1.0,
        "assay_blank": 0.0,
    }
    d = {
        "buf_lo_ph": 4.0,
        "buf_hi_ph": 7.0,
        "cal_slope": 59.2,
        "cal_asym": 0.0,
        "set_ml": 1000.0,
        "set_glucose_g": 20.0,
        "set_seed": 5.0e8,
        "set_temp_c": 37.0,
        "set_do": 40.0,
        "do_cal_gain": 1.0,
        "set_ph": 6.8,
        "feed_target_g": 150.0,
        "od_cal_path": 1.0,
        "od_blank_stored": 0.0,
        "assay_std_gain": 1.0,
        "dilution": 10.0,
    }
    return w, d
OWNS = {
    "s1": ["ph_slope_true", "ph_asym_true"],
    "s2": ["medium_ml", "init_glucose_g"],
    "s3": ["seed_viable", "contam"],
    "s4": ["rtd_off_c", "broth_c", "do_true", "do_gain"],
    "s5": ["ph_true"],
    "s6": ["pump_err", "fed_glucose_g"],
    "s7": ["od_path_cm", "od_blank_a"],
    "s8": ["assay_gain", "assay_blank"],
}
TYPICAL = {
    "ph_slope_true": 0.3,
    "ph_asym_true": 1.0,
    "medium_ml": 20.0,
    "init_glucose_g": 0.5,
    "seed_viable": 2.0e7,
    "contam": 0.001,
    "rtd_off_c": 0.2,
    "broth_c": 0.3,
    "do_true": 2.0,
    "do_gain": 0.02,
    "ph_true": 0.03,
    "pump_err": 0.02,
    "fed_glucose_g": 2.0,
    "od_path_cm": 0.01,
    "od_blank_a": 0.005,
    "assay_gain": 0.03,
    "assay_blank": 0.01,
}
DRIFTS = ["broth_c", "do_true", "ph_asym_true"]
def act_s1(w, d):
    span = d["buf_hi_ph"] - d["buf_lo_ph"]
    v_lo = w["ph_asym_true"] - w["ph_slope_true"] * (d["buf_lo_ph"] - 7.0)
    v_hi = w["ph_asym_true"] - w["ph_slope_true"] * (d["buf_hi_ph"] - 7.0)
    if abs(span) < 1e-9:
        span = 1e-9
    d["cal_slope"] = (v_lo - v_hi) / span
    d["cal_asym"] = v_hi + d["cal_slope"] * (d["buf_hi_ph"] - 7.0)
def check_s1(w, d, look):
    look("pH electrode slope, mV/pH", d["cal_slope"], 56.0, 62.0)
def act_s2(w, d):
    w["medium_ml"] = d["set_ml"]
    w["init_glucose_g"] = d["set_glucose_g"]
def check_s2(w, d, look):
    look("working volume by level sensor, ml", w["medium_ml"], 900.0, 1100.0, stops=False)
def act_s3(w, d):
    w["seed_viable"] = d["set_seed"]
    w["contam"] = 0.0
def check_s3(w, d, look):
    look("seed viable count, cells/ml", w["seed_viable"] / max(w["medium_ml"], 1e-9), 3.0e5, 7.0e5)
def act_s4(w, d):
    w["broth_c"] = d["set_temp_c"] - w["rtd_off_c"]
    w["do_true"] = d["set_do"] * d["do_cal_gain"] / max(w["do_gain"], 1e-9)
def check_s4(w, d, look):
    look("broth temperature, C", w["broth_c"] + w["rtd_off_c"], 36.0, 38.0)
    look("dissolved O2, % air sat", w["do_true"] * w["do_gain"] / max(d["do_cal_gain"], 1e-9), 30.0, 50.0)
def act_s5(w, d):
    w["ph_true"] = 7.0 + (w["ph_asym_true"] - d["cal_asym"] + d["cal_slope"] * (d["set_ph"] - 7.0)) / max(w["ph_slope_true"], 1e-9)
def check_s5(w, d, look):
    volt = w["ph_asym_true"] - w["ph_slope_true"] * (w["ph_true"] - 7.0)
    measured = 7.0 - (volt - d["cal_asym"]) / max(d["cal_slope"], 1e-9)
    look("broth pH, electrode", measured, 6.5, 7.1)
def act_s6(w, d):
    w["fed_glucose_g"] = d["feed_target_g"] * w["pump_err"]
def check_s6(w, d, look):
    look("feed pump totalizer, g", d["feed_target_g"], 120.0, 180.0, stops=False)
def act_s7(w, d):
    pass
def check_s7(w, d, look):
    ft = math.exp(-((w["broth_c"] - 37.0) / 5.0) ** 2)
    fp = math.exp(-((w["ph_true"] - 6.8) / 0.6) ** 2)
    fd = max(0.0, min(1.0, w["do_true"] / 30.0))
    glu = w["init_glucose_g"] + w["fed_glucose_g"]
    fg = max(0.0, min(1.0, glu / 120.0))
    fc = max(0.0, 1.0 - 40.0 * w["contam"])
    seedf = w["seed_viable"] / max(d["set_seed"], 1e-9)
    dens = 8.0 * ft * fp * fd * fg * fc * seedf
    a_sample = w["od_blank_a"] + dens * w["od_path_cm"]
    od = (a_sample - d["od_blank_stored"]) / max(d["od_cal_path"], 1e-9)
    look("optical density at 600 nm", od, 4.0, 12.0)
def act_s8(w, d):
    pass
def result(w, d, effect):
    ft = math.exp(-((w["broth_c"] - 37.0) / 5.0) ** 2)
    fp = math.exp(-((w["ph_true"] - 6.8) / 0.6) ** 2)
    fd = max(0.0, min(1.0, w["do_true"] / 30.0))
    glu = w["init_glucose_g"] + w["fed_glucose_g"]
    fg = max(0.0, min(1.0, glu / 120.0))
    fc = max(0.0, 1.0 - 40.0 * w["contam"])
    seedf = w["seed_viable"] / max(d["set_seed"], 1e-9)
    dens = 8.0 * ft * fp * fd * fg * fc * seedf
    true_titre = dens * 0.5 * effect
    signal = w["assay_blank"] + w["assay_gain"] * (true_titre / max(d["dilution"], 1e-9))
    measured = (signal - d["od_blank_stored"] * 0.0) / max(d["assay_std_gain"], 1e-9) * d["dilution"]
    return measured
FLAT = 1.0
