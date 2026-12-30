NAME = "AnimalDoseStation"
SUMMARY = "An animal is weighed on an electronic balance, a stock drug concentration is confirmed, and a per-weight dose volume is calculated, drawn into a syringe and injected. The reported outcome is the pharmacodynamic response, which depends on the dose per kilogram actually delivered to the animal."
STEPS = [
    {"id": "s1", "does": "Tare the empty balance pan to zero"},
    {"id": "s2", "does": "Place the animal on the pan, read the mass and record it in the dosing software"},
    {"id": "s3", "does": "Confirm the stock drug concentration from the vial label"},
    {"id": "s4", "does": "Let the software calculate the dose volume and draw it into the syringe"},
    {"id": "s5", "does": "Inject the drawn volume into the animal"},
    {"id": "s6", "does": "Read the pharmacodynamic response from the assay"},
]

def start():
    w = {
        "pan_residue_g": 0.0,
        "load_cell_gain": 1.0,
        "animal_mass_g": 250.0,
        "balance_drift_g": 0.0,
        "transcription_off_g": 0.0,
        "stock_conc_mg_per_ml": 5.0,
        "conc_degrade_frac": 0.0,
        "syringe_gain": 1.0,
        "syringe_draw_err_ml": 0.0,
        "delivered_frac": 1.0,
        "assay_gain": 1.0,
    }
    d = {
        "target_dose_mg_per_kg": 10.0,
        "stored_tare_g": 0.0,
        "displayed_mass_g": 0.0,
        "entered_mass_g": 0.0,
        "label_conc_mg_per_ml": 5.0,
        "conc_used_mg_per_ml": 5.0,
        "syringe_set_ml": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["pan_residue_g", "load_cell_gain"],
    "s2": ["animal_mass_g", "balance_drift_g", "transcription_off_g"],
    "s3": ["stock_conc_mg_per_ml", "conc_degrade_frac"],
    "s4": ["syringe_gain", "syringe_draw_err_ml"],
    "s5": ["delivered_frac"],
    "s6": ["assay_gain"],
}

TYPICAL = {
    "pan_residue_g": 0.05,
    "load_cell_gain": 0.002,
    "animal_mass_g": 2.0,
    "balance_drift_g": 0.2,
    "transcription_off_g": 1.0,
    "stock_conc_mg_per_ml": 0.1,
    "conc_degrade_frac": 0.01,
    "syringe_gain": 0.01,
    "syringe_draw_err_ml": 0.01,
    "delivered_frac": 0.02,
    "assay_gain": 0.03,
}

DRIFTS = ["balance_drift_g", "conc_degrade_frac"]

def _eff_conc(w):
    c = w["stock_conc_mg_per_ml"] * (1.0 - w["conc_degrade_frac"])
    return c

def _drawn(w, d):
    return d["syringe_set_ml"] * w["syringe_gain"] + w["syringe_draw_err_ml"]

def act_s1(w, d):
    d["stored_tare_g"] = w["pan_residue_g"] * w["load_cell_gain"]

def check_s1(w, d, look):
    reading = w["pan_residue_g"] * w["load_cell_gain"] - d["stored_tare_g"]
    look("balance reading after tare, g", reading, -0.5, 0.5)

def act_s2(w, d):
    raw = (w["animal_mass_g"] + w["pan_residue_g"]) * w["load_cell_gain"]
    displayed = raw - d["stored_tare_g"] + w["balance_drift_g"]
    d["displayed_mass_g"] = displayed
    d["entered_mass_g"] = displayed + w["transcription_off_g"]

def check_s2(w, d, look):
    displayed = (w["animal_mass_g"] + w["pan_residue_g"]) * w["load_cell_gain"] - d["stored_tare_g"] + w["balance_drift_g"]
    look("balance display, g", displayed, 100.0, 500.0)
    look("mass entered in software, g", d["entered_mass_g"], 100.0, 500.0, stops=False)

def act_s3(w, d):
    d["conc_used_mg_per_ml"] = d["label_conc_mg_per_ml"]

def check_s3(w, d, look):
    look("spot-check concentration, mg/ml", _eff_conc(w), 4.5, 5.5)

def act_s4(w, d):
    conc = d["conc_used_mg_per_ml"]
    if abs(conc) < 1e-9:
        conc = 1e-9 if conc >= 0 else -1e-9
    dose_mg = d["target_dose_mg_per_kg"] * (d["entered_mass_g"] / 1000.0)
    d["syringe_set_ml"] = dose_mg / conc

def check_s4(w, d, look):
    look("syringe volume at the mark, ml", _drawn(w, d), 0.1, 1.5)

def act_s5(w, d):
    pass

def check_s5(w, d, look):
    residual = _drawn(w, d) * (1.0 - w["delivered_frac"])
    look("volume left in syringe, ml", residual, 0.0, 0.3, stops=False)

def act_s6(w, d):
    pass

def result(w, d, effect):
    mass_kg = w["animal_mass_g"] / 1000.0
    if abs(mass_kg) < 1e-9:
        mass_kg = 1e-9 if mass_kg >= 0 else -1e-9
    target = d["target_dose_mg_per_kg"]
    if abs(target) < 1e-9:
        target = 1e-9 if target >= 0 else -1e-9
    delivered_mg = _drawn(w, d) * _eff_conc(w) * w["delivered_frac"]
    achieved = delivered_mg / mass_kg
    r = achieved / target
    response = max(0.0, 1.0 - abs(r - 1.0))
    return effect * w["assay_gain"] * response

FLAT = 0.5
