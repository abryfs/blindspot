NAME = "MetaCage"
SUMMARY = "An indirect-calorimetry metabolic cage for a single mouse: room air is pulled through a sealed chamber at a set flow, and calibrated O2 and CO2 analyzers read incurrent and excurrent gas. From the flow and the O2 drawdown the system computes oxygen consumption and reports mass-specific energy expenditure for a drug-versus-vehicle study."
STEPS = [
    {"id": "s1", "does": "Zero and span the balance, weigh the mouse, seal it in the chamber"},
    {"id": "s2", "does": "Command the mass flow controller to the set pull-through flow"},
    {"id": "s3", "does": "Run the pressure-decay seal test and start chamber conditioning"},
    {"id": "s4", "does": "Two-point calibrate the O2 and CO2 analyzers on zero and span gas"},
    {"id": "s5", "does": "Sample and log the incurrent (reference) room air"},
    {"id": "s6", "does": "Inject the treatment and let the chamber reach steady state"},
    {"id": "s7", "does": "Record excurrent gas, compute VO2, and read mass-specific EE"},
]

def start():
    w = {
        "animal_mass_g": 28.0,
        "balance_off_g": 0.0,
        "balance_span_err": 0.0,
        "flow_true_lpm": 0.0,
        "mfc_off_lpm": 0.0,
        "mfc_gain_err": 0.0,
        "leak_lpm": 0.0,
        "chamber_temp_c": 23.0,
        "chamber_rh_frac": 0.5,
        "o2_sensor_gain_err": 0.0,
        "o2_sensor_off": 0.0,
        "co2_sensor_gain_err": 0.0,
        "co2_sensor_off": 0.0,
        "span_gas_o2_true": 0.20,
        "span_gas_co2_true": 0.01,
        "o2_ref_true": 0.2095,
        "co2_ref_true": 0.0004,
        "water_vapor_dilution": 0.0,
        "dose_delivered_frac": 1.0,
        "drug_absorb_frac": 1.0,
        "acclimation_frac": 0.0,
        "o2_excurrent_true": 0.2095,
        "co2_excurrent_true": 0.0004,
        "recording_stability": 1.0,
    }
    d = {
        "set_flow_lpm": 0.5,
        "o2_assumed_span": 0.20,
        "co2_assumed_span": 0.01,
        "settle_min": 90.0,
        "settle_tau_min": 15.0,
        "set_temp_c": 23.0,
        "commanded_dose_frac": 1.0,
        "weighed_mass_g": 0.0,
        "flow_read_lpm": 0.0,
        "leak_measured_lpm": 0.0,
        "o2_zero_raw": 0.0,
        "o2_span_raw": 0.0,
        "co2_zero_raw": 0.0,
        "co2_span_raw": 0.0,
        "o2_ref_reading": 0.0,
        "co2_ref_reading": 0.0,
        "o2_exc_reading": 0.0,
        "co2_exc_reading": 0.0,
        "vo2_measured": 0.0,
        "vco2_measured": 0.0,
        "settle_factor": 0.0,
        "dose_applied_frac": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["animal_mass_g", "balance_off_g", "balance_span_err"],
    "s2": ["flow_true_lpm", "mfc_off_lpm", "mfc_gain_err"],
    "s3": ["leak_lpm", "chamber_temp_c", "chamber_rh_frac"],
    "s4": ["o2_sensor_gain_err", "o2_sensor_off", "co2_sensor_gain_err", "co2_sensor_off", "span_gas_o2_true", "span_gas_co2_true"],
    "s5": ["o2_ref_true", "co2_ref_true", "water_vapor_dilution"],
    "s6": ["dose_delivered_frac", "drug_absorb_frac", "acclimation_frac"],
    "s7": ["o2_excurrent_true", "co2_excurrent_true", "recording_stability"],
}

TYPICAL = {
    "animal_mass_g": 0.2,
    "balance_off_g": 0.05,
    "balance_span_err": 0.002,
    "flow_true_lpm": 0.005,
    "mfc_off_lpm": 0.005,
    "mfc_gain_err": 0.005,
    "leak_lpm": 0.002,
    "chamber_temp_c": 0.3,
    "chamber_rh_frac": 0.02,
    "o2_sensor_gain_err": 0.002,
    "o2_sensor_off": 0.0005,
    "co2_sensor_gain_err": 0.002,
    "co2_sensor_off": 0.0002,
    "span_gas_o2_true": 0.001,
    "span_gas_co2_true": 0.0002,
    "o2_ref_true": 0.0003,
    "co2_ref_true": 0.00005,
    "water_vapor_dilution": 0.005,
    "dose_delivered_frac": 0.02,
    "drug_absorb_frac": 0.02,
    "acclimation_frac": 0.01,
    "o2_excurrent_true": 0.0003,
    "co2_excurrent_true": 0.0002,
    "recording_stability": 0.01,
}

DRIFTS = ["chamber_temp_c", "chamber_rh_frac", "o2_sensor_off", "co2_sensor_off", "o2_excurrent_true", "co2_excurrent_true", "recording_stability"]

def act_s1(w, d):
    d["weighed_mass_g"] = (w["animal_mass_g"] + w["balance_off_g"]) * (1.0 + w["balance_span_err"])

def check_s1(w, d, look):
    disp = (w["animal_mass_g"] + w["balance_off_g"]) * (1.0 + w["balance_span_err"])
    look("balance display, g", disp, 20.0, 40.0)

def act_s2(w, d):
    w["flow_true_lpm"] = d["set_flow_lpm"] * (1.0 + w["mfc_gain_err"]) + w["mfc_off_lpm"]
    d["flow_read_lpm"] = d["set_flow_lpm"]

def check_s2(w, d, look):
    look("inline mass-flow meter, lpm", w["flow_true_lpm"], 0.45, 0.55)

def act_s3(w, d):
    d["leak_measured_lpm"] = w["leak_lpm"]

def check_s3(w, d, look):
    look("seal test leak rate, lpm", d["leak_measured_lpm"], 0.0, 0.02)
    look("chamber temperature, C", w["chamber_temp_c"], 20.0, 26.0)

def act_s4(w, d):
    gain = w["o2_sensor_gain_err"]
    off = w["o2_sensor_off"]
    d["o2_zero_raw"] = 0.0 * (1.0 + gain) + off
    d["o2_span_raw"] = w["span_gas_o2_true"] * (1.0 + gain) + off
    cg = w["co2_sensor_gain_err"]
    cf = w["co2_sensor_off"]
    d["co2_zero_raw"] = 0.0 * (1.0 + cg) + cf
    d["co2_span_raw"] = w["span_gas_co2_true"] * (1.0 + cg) + cf

def check_s4(w, d, look):
    look("O2 analyzer zero offset, frac", w["o2_sensor_off"], -0.002, 0.002, stops=False)
    look("CO2 analyzer zero offset, frac", w["co2_sensor_off"], -0.001, 0.001, stops=False)

def act_s5(w, d):
    gain = w["o2_sensor_gain_err"]
    off = w["o2_sensor_off"]
    raw = w["o2_ref_true"] * (1.0 + gain) + off
    den = d["o2_span_raw"] - d["o2_zero_raw"]
    den = den if abs(den) > 1e-12 else 1e-12
    d["o2_ref_reading"] = (raw - d["o2_zero_raw"]) / den * d["o2_assumed_span"] * (1.0 - w["water_vapor_dilution"])
    cg = w["co2_sensor_gain_err"]
    cf = w["co2_sensor_off"]
    craw = w["co2_ref_true"] * (1.0 + cg) + cf
    cden = d["co2_span_raw"] - d["co2_zero_raw"]
    cden = cden if abs(cden) > 1e-12 else 1e-12
    d["co2_ref_reading"] = (craw - d["co2_zero_raw"]) / cden * d["co2_assumed_span"] * (1.0 - w["water_vapor_dilution"])

def check_s5(w, d, look):
    look("incurrent O2, frac", d["o2_ref_reading"], 0.207, 0.211)
    look("incurrent CO2, frac", d["co2_ref_reading"], 0.0, 0.001)

def act_s6(w, d):
    taus = d["settle_tau_min"]
    taus = taus if abs(taus) > 1e-9 else 1e-9
    arg = -d["settle_min"] / taus
    if arg > 700.0:
        arg = 700.0
    w["acclimation_frac"] = 1.0 - math.exp(arg)
    d["settle_factor"] = w["acclimation_frac"]
    d["dose_applied_frac"] = w["dose_delivered_frac"] * w["drug_absorb_frac"]

def check_s6(w, d, look):
    look("excurrent trace plateau fraction", w["acclimation_frac"], 0.9, 1.0, stops=False)

def act_s7(w, d):
    tot = w["flow_true_lpm"] + w["leak_lpm"]
    tot = tot if abs(tot) > 1e-9 else 1e-9
    std_vo2 = 0.0015
    std_vco2 = 0.0013
    depl = std_vo2 / tot * d["settle_factor"] * w["recording_stability"]
    prod = std_vco2 / tot * d["settle_factor"] * w["recording_stability"]
    w["o2_excurrent_true"] = w["o2_ref_true"] - depl
    w["co2_excurrent_true"] = w["co2_ref_true"] + prod
    gain = w["o2_sensor_gain_err"]
    off = w["o2_sensor_off"]
    raw = w["o2_excurrent_true"] * (1.0 + gain) + off
    den = d["o2_span_raw"] - d["o2_zero_raw"]
    den = den if abs(den) > 1e-12 else 1e-12
    d["o2_exc_reading"] = (raw - d["o2_zero_raw"]) / den * d["o2_assumed_span"] * (1.0 - w["water_vapor_dilution"])
    cg = w["co2_sensor_gain_err"]
    cf = w["co2_sensor_off"]
    craw = w["co2_excurrent_true"] * (1.0 + cg) + cf
    cden = d["co2_span_raw"] - d["co2_zero_raw"]
    cden = cden if abs(cden) > 1e-12 else 1e-12
    d["co2_exc_reading"] = (craw - d["co2_zero_raw"]) / cden * d["co2_assumed_span"] * (1.0 - w["water_vapor_dilution"])
    d["vo2_measured"] = d["flow_read_lpm"] * (d["o2_ref_reading"] - d["o2_exc_reading"])
    d["vco2_measured"] = d["flow_read_lpm"] * (d["co2_exc_reading"] - d["co2_ref_reading"])

def check_s7(w, d, look):
    look("excurrent O2, frac", d["o2_exc_reading"], 0.203, 0.209)
    look("excurrent CO2, frac", d["co2_exc_reading"], 0.002, 0.006, stops=False)

def result(w, d, effect):
    std_vo2 = 0.0015
    mass_nom = 28.0
    mu = d["weighed_mass_g"]
    mu = mu if abs(mu) > 1e-9 else 1e-9
    base = std_vo2 if abs(std_vo2) > 1e-12 else 1e-12
    ratio = (d["vo2_measured"] / base) * (mass_nom / mu)
    ratio = min(1.5, max(0.0, ratio))
    dosef = min(1.5, max(0.0, d["dose_applied_frac"]))
    return effect * dosef * ratio

FLAT = 0.5
