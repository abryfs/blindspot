NAME = "Tris buffer pH adjustment"
SUMMARY = "A Tris buffer is made up, warmed to 25 C and brought to pH 7.4 with hydrochloric acid under a calibrated pH meter. An enzyme that is expected to work only in the adjusted buffer is then incubated in it with its substrate. The result is the rise in absorbance over the blank, about 1.0 if the adjustment works and about 0 if it does not."
STEPS = [
    {"id": "s1", "does": "Weigh 6.057 g of Tris base and dissolve it in 1000 ml of water"},
    {"id": "s2", "does": "Bring the solution to 25 C in the thermostatted bath"},
    {"id": "s3", "does": "Calibrate the pH meter in the pH 7.00 standard and store its zero"},
    {"id": "s4", "does": "Add 1 M hydrochloric acid from the burette until the meter shows pH 7.40"},
    {"id": "s5", "does": "Stir the buffer and let its pH settle"},
    {"id": "s6", "does": "Pipette buffer with substrate into the cuvette and add the enzyme"},
    {"id": "s7", "does": "Incubate the cuvette for 10 minutes in the bath"},
    {"id": "s8", "does": "Read the absorbance rise over the blank in the photometer"}
]

def start():
    w = {
        "tris_g": 0.0,
        "balance_off_g": 0.0,
        "water_ml": 0.0,
        "bath_c": 21.0,
        "thermostat_off_c": 0.0,
        "probe_off_ph": 0.0,
        "probe_slope": 1.0,
        "standard_ph": 7.0,
        "acid_molar": 1.0,
        "acid_ml": 0.0,
        "ph": 10.4,
        "buffer_ul": 0.0,
        "enzyme_ul": 0.0,
        "enzyme_u_per_ul": 5.0,
        "substrate_mm": 2.0,
        "minutes": 0.0,
        "photometer_gain": 1.0,
        "photometer_zero": 0.0,
        "path_cm": 1.0
    }
    d = {
        "tris_target_g": 6.057,
        "water_set_ml": 1000.0,
        "bath_set_c": 25.0,
        "standard_label_ph": 7.0,
        "stored_zero_ph": 0.0,
        "ph_target": 7.4,
        "buffer_set_ul": 980.0,
        "enzyme_set_ul": 20.0,
        "timer_set_min": 10.0
    }
    return w, d

OWNS = {
    "s1": ["tris_g", "balance_off_g", "water_ml"],
    "s2": ["bath_c", "thermostat_off_c"],
    "s3": ["probe_off_ph", "probe_slope", "standard_ph"],
    "s4": ["acid_molar", "acid_ml"],
    "s5": ["ph"],
    "s6": ["buffer_ul", "enzyme_ul", "enzyme_u_per_ul", "substrate_mm"],
    "s7": ["minutes"],
    "s8": ["photometer_gain", "photometer_zero", "path_cm"]
}

TYPICAL = {
    "tris_g": 0.01,
    "balance_off_g": 0.005,
    "water_ml": 2.0,
    "bath_c": 0.2,
    "thermostat_off_c": 0.2,
    "probe_off_ph": 0.01,
    "probe_slope": 0.005,
    "standard_ph": 0.01,
    "acid_molar": 0.003,
    "acid_ml": 0.1,
    "ph": 0.02,
    "buffer_ul": 5.0,
    "enzyme_ul": 0.2,
    "enzyme_u_per_ul": 0.05,
    "substrate_mm": 0.02,
    "minutes": 0.1,
    "photometer_gain": 0.005,
    "photometer_zero": 0.003,
    "path_cm": 0.003
}

DRIFTS = ["bath_c", "thermostat_off_c", "probe_off_ph", "probe_slope", "ph", "enzyme_u_per_ul", "substrate_mm"]

def act_s1(w, d):
    w["tris_g"] = max(0.0, d["tris_target_g"] - w["balance_off_g"])
    w["water_ml"] = d["water_set_ml"]

def check_s1(w, d, look):
    look("weighed Tris on a second, separately certified balance, g", w["tris_g"], 6.02, 6.095)
    look("bench balance error on a certified mass, g", w["balance_off_g"], -0.02, 0.02)
    look("water volume from the weight of the filled flask on a floor scale, ml", w["water_ml"], 990.0, 1010.0)

def act_s2(w, d):
    w["bath_c"] = d["bath_set_c"] + w["thermostat_off_c"]

def check_s2(w, d, look):
    look("reference platinum thermometer in the solution, C", w["bath_c"], 24.4, 25.6)
    look("thermostat sensor error in a fixed-point cell, C", w["thermostat_off_c"], -0.6, 0.6)

def act_s3(w, d):
    shown = 7.0 + w["probe_slope"] * (w["standard_ph"] - 7.0) + w["probe_off_ph"]
    d["stored_zero_ph"] = shown - d["standard_label_ph"]

def check_s3(w, d, look):
    look("electrode offset in a sealed reference cell, pH", w["probe_off_ph"], -0.04, 0.04)
    look("electrode slope from a pair of independent reference cells, fraction", w["probe_slope"], 0.98, 1.02)
    look("pH standard measured in a hydrogen electrode cell, pH", w["standard_ph"], 6.97, 7.03)

def act_s4(w, d):
    slope = max(0.01, w["probe_slope"])
    true_target = 7.0 + (d["ph_target"] + d["stored_zero_ph"] - 7.0 - w["probe_off_ph"]) / slope
    pka = 8.07 - 0.028 * (w["bath_c"] - 25.0)
    power = max(-12.0, min(12.0, true_target - pka))
    acid_share = 1.0 / (1.0 + 10.0 ** power)
    tris_mmol = max(0.0, w["tris_g"]) / 121.14 * 1000.0
    needed_ml = acid_share * tris_mmol / max(0.000001, w["acid_molar"])
    w["acid_ml"] = max(0.0, min(100.0, needed_ml))

def check_s4(w, d, look):
    look("acid strength titrated against dried sodium carbonate, M", w["acid_molar"], 0.99, 1.01)
    look("acid delivered from the weight lost by the burette, ml", w["acid_ml"], 40.5, 41.9)
    look("reference platinum thermometer during the titration, C", w["bath_c"], 24.4, 25.6)
    look("electrode offset in a sealed reference cell after the titration, pH", w["probe_off_ph"], -0.04, 0.04)
    look("electrode slope from independent reference cells after the titration, fraction", w["probe_slope"], 0.98, 1.02)

def act_s5(w, d):
    tris_mmol = max(0.000001, w["tris_g"] / 121.14 * 1000.0)
    acid_share = w["acid_ml"] * w["acid_molar"] / tris_mmol
    acid_share = max(0.000001, min(0.999999, acid_share))
    pka = 8.07 - 0.028 * (w["bath_c"] - 25.0)
    w["ph"] = pka + math.log10((1.0 - acid_share) / acid_share)

def check_s5(w, d, look):
    look("buffer pH on a second electrode with its own standards, pH", w["ph"], 7.32, 7.48)
    shown = 7.0 + w["probe_slope"] * (w["ph"] - 7.0) + w["probe_off_ph"] - d["stored_zero_ph"]
    look("bench pH meter display after settling, pH", shown, 7.3, 7.5, stops=False)

def act_s6(w, d):
    w["buffer_ul"] = d["buffer_set_ul"]
    w["enzyme_ul"] = d["enzyme_set_ul"]

def check_s6(w, d, look):
    look("buffer in the cuvette by weight on a microbalance, ul", w["buffer_ul"], 960.0, 1000.0)
    look("enzyme added by weight on a microbalance, ul", w["enzyme_ul"], 19.2, 20.8)
    look("enzyme activity by calorimetry in a reference buffer, U per ul", w["enzyme_u_per_ul"], 4.8, 5.2)
    look("substrate strength by chromatography, mM", w["substrate_mm"], 1.92, 2.08)

def act_s7(w, d):
    w["minutes"] = d["timer_set_min"]

def check_s7(w, d, look):
    look("incubation time from a camera with a radio clock, min", w["minutes"], 9.6, 10.4)
    look("reference platinum thermometer during incubation, C", w["bath_c"], 24.4, 25.6)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    look("photometer response to a certified grey glass filter, fraction", w["photometer_gain"], 0.98, 1.02)
    look("photometer zero with a certified clear reference, absorbance", w["photometer_zero"], -0.01, 0.01)
    look("cuvette light path by contact gauge, cm", w["path_cm"], 0.99, 1.01)
    look("reference platinum thermometer after the reading, C", w["bath_c"], 24.4, 25.6)
    look("thermostat sensor error in a fixed-point cell after the reading, C", w["thermostat_off_c"], -0.6, 0.6)
    look("electrode offset in a sealed reference cell after the reading, pH", w["probe_off_ph"], -0.04, 0.04)
    look("electrode slope from independent reference cells after the reading, fraction", w["probe_slope"], 0.98, 1.02)
    look("buffer pH on the second electrode after the reading, pH", w["ph"], 7.32, 7.48)
    look("enzyme activity by calorimetry after the reading, U per ul", w["enzyme_u_per_ul"], 4.8, 5.2)
    look("substrate stock strength by chromatography after the reading, mM", w["substrate_mm"], 1.92, 2.08)

def result(w, d, effect):
    ph_gap = (w["ph"] - 7.4) / 0.3
    ph_part = math.exp(-ph_gap * ph_gap)
    heat_gap = (w["bath_c"] - 25.0) / 6.0
    heat_part = math.exp(-heat_gap * heat_gap)
    tris_mmol = max(0.0, w["tris_g"]) / 121.14 * 1000.0
    total_ml = max(1.0, w["water_ml"] + w["acid_ml"])
    buffer_mm = tris_mmol / total_ml * 1000.0
    buffer_part = min(1.0, buffer_mm / 40.0, 80.0 / max(0.001, buffer_mm))
    cuvette_ul = max(1.0, w["buffer_ul"] + w["enzyme_ul"])
    enzyme_dose = max(0.0, w["enzyme_ul"]) * max(0.0, w["enzyme_u_per_ul"]) / cuvette_ul
    enzyme_part = min(3.0, enzyme_dose / 0.1)
    substrate_part = max(0.0, min(1.5, w["substrate_mm"] / 2.0))
    time_part = max(0.0, min(3.0, w["minutes"] / 10.0))
    path_part = max(0.0, min(3.0, w["path_cm"]))
    colour = ph_part * heat_part * buffer_part * enzyme_part * substrate_part * time_part * path_part
    return effect * min(3.0, colour) * w["photometer_gain"] + w["photometer_zero"]

FLAT = 0.5
