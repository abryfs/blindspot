NAME = "Growth chamber nitrate feeding with leaf chlorophyll sampling"
SUMMARY = "Two trays of Arabidopsis grow side by side in one chamber for 14 days, one fed nitrate and the other fed the same strength of potassium chloride. Leaf discs are punched, frozen, stored and extracted in acetone, and chlorophyll is read in a spectrophotometer. The result is the chlorophyll per leaf area of the treated tray minus that of the control tray, in micrograms per square centimetre."
STEPS = [
    {"id": "s1", "does": "Program the chamber for 22 C, 60 percent humidity and 16 h days, set the lamps to 150 umol with a quantum meter at the shelf, and put in both trays"},
    {"id": "s2", "does": "Dilute the nitrate stock into the treated feed, make the chloride control feed, and adjust the pH to 5.8"},
    {"id": "s3", "does": "Give each pot 50 ml of its feed at every feeding, weighing a pot before and after"},
    {"id": "s4", "does": "End the 14 day growth period and download the canopy logger"},
    {"id": "s5", "does": "Punch eight leaf discs per sample from both trays, weigh them and freeze them in liquid nitrogen"},
    {"id": "s6", "does": "Keep the frozen discs in the -80 freezer for a week, then take them out"},
    {"id": "s7", "does": "Grind the discs, extract them in 10 ml of 80 percent acetone in dim light, and spin the extracts clear"},
    {"id": "s8", "does": "Zero the spectrophotometer on solvent, read control then treated extract at 663 and 750 nm, and calculate the chlorophyll difference"},
]


def start():
    w = {
        "air_c": 22.0,
        "chamber_probe_err_c": 0.0,
        "rh_pct": 50.0,
        "rh_probe_err_pct": 0.0,
        "par_treated_umol": 0.0,
        "par_control_umol": 0.0,
        "light_meter_gain": 1.0,
        "stock_mM": 1000.0,
        "stock_pipette_err_ml": 0.0,
        "feed_mM": 0.0,
        "control_nitrate_mM": 0.2,
        "feed_ph": 7.0,
        "ph_meter_err": 0.0,
        "ec_meter_gain": 1.0,
        "treated_feed_ml": 0.0,
        "control_feed_ml": 0.0,
        "mislabelled_frac": 0.0,
        "pot_balance_err_g": 0.0,
        "logger_err_c": 0.0,
        "day_h": 16.0,
        "days_fed": 14.0,
        "area_treated_cm2": 0.0,
        "area_control_cm2": 0.0,
        "freeze_delay_min": 0.0,
        "leaf_rank_gap": 0.0,
        "freezer_c": -80.0,
        "freezer_probe_err_c": 0.0,
        "days_stored": 7.0,
        "bench_thaw_min": 1.0,
        "extract_treated_ml": 0.0,
        "extract_control_ml": 0.0,
        "acetone_pct": 80.0,
        "extracted_frac": 0.0,
        "rotor_g": 10000.0,
        "turbidity_au": 0.0,
        "light_exposure_min": 5.0,
        "wavelength_err_nm": 0.0,
        "path_cm": 1.0,
        "stray_light_frac": 0.0005,
        "blank_au": 0.04,
        "carryover_frac": 0.01,
    }
    d = {
        "set_air_c": 22.0,
        "set_rh_pct": 60.0,
        "set_par_umol": 150.0,
        "stock_ml": 10.0,
        "feed_total_ml": 1000.0,
        "set_ph": 5.8,
        "set_feed_ml": 50.0,
        "disc_cm2": 0.5,
        "disc_count": 8.0,
        "plan_freeze_min": 1.0,
        "set_extract_ml": 10.0,
        "coef_au_per_ug_ml": 0.064,
        "uptake_treated": 0.0,
        "uptake_control": 0.0,
        "health_treated": 0.0,
        "health_control": 0.0,
        "kept_frac": 0.0,
        "zero_au": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["air_c", "chamber_probe_err_c", "rh_pct", "rh_probe_err_pct", "par_treated_umol", "par_control_umol", "light_meter_gain"],
    "s2": ["stock_mM", "stock_pipette_err_ml", "feed_mM", "control_nitrate_mM", "feed_ph", "ph_meter_err", "ec_meter_gain"],
    "s3": ["treated_feed_ml", "control_feed_ml", "mislabelled_frac", "pot_balance_err_g"],
    "s4": ["logger_err_c", "day_h", "days_fed"],
    "s5": ["area_treated_cm2", "area_control_cm2", "freeze_delay_min", "leaf_rank_gap"],
    "s6": ["freezer_c", "freezer_probe_err_c", "days_stored", "bench_thaw_min"],
    "s7": ["extract_treated_ml", "extract_control_ml", "acetone_pct", "extracted_frac", "rotor_g", "turbidity_au", "light_exposure_min"],
    "s8": ["wavelength_err_nm", "path_cm", "stray_light_frac", "blank_au", "carryover_frac"],
}

TYPICAL = {
    "air_c": 0.5,
    "chamber_probe_err_c": 0.5,
    "rh_pct": 4.0,
    "rh_probe_err_pct": 3.0,
    "par_treated_umol": 8.0,
    "par_control_umol": 8.0,
    "light_meter_gain": 0.05,
    "stock_mM": 20.0,
    "stock_pipette_err_ml": 0.1,
    "feed_mM": 0.3,
    "control_nitrate_mM": 0.1,
    "feed_ph": 0.1,
    "ph_meter_err": 0.1,
    "ec_meter_gain": 0.03,
    "treated_feed_ml": 2.0,
    "control_feed_ml": 2.0,
    "mislabelled_frac": 0.02,
    "pot_balance_err_g": 0.5,
    "logger_err_c": 0.4,
    "day_h": 0.1,
    "days_fed": 0.3,
    "area_treated_cm2": 0.1,
    "area_control_cm2": 0.1,
    "freeze_delay_min": 1.0,
    "leaf_rank_gap": 0.3,
    "freezer_c": 3.0,
    "freezer_probe_err_c": 2.0,
    "days_stored": 1.0,
    "bench_thaw_min": 2.0,
    "extract_treated_ml": 0.1,
    "extract_control_ml": 0.1,
    "acetone_pct": 1.0,
    "extracted_frac": 0.02,
    "rotor_g": 200.0,
    "turbidity_au": 0.004,
    "light_exposure_min": 5.0,
    "wavelength_err_nm": 0.4,
    "path_cm": 0.01,
    "stray_light_frac": 0.0003,
    "blank_au": 0.005,
    "carryover_frac": 0.01,
}

DRIFTS = [
    "air_c",
    "rh_pct",
    "par_treated_umol",
    "par_control_umol",
    "feed_ph",
    "freezer_c",
    "extract_treated_ml",
    "extract_control_ml",
    "turbidity_au",
    "light_exposure_min",
    "blank_au",
]

LIMITS = {
    "air_c": [4.0, 45.0],
    "chamber_probe_err_c": [-20.0, 20.0],
    "rh_pct": [5.0, 100.0],
    "rh_probe_err_pct": [-50.0, 50.0],
    "par_treated_umol": [0.0, 600.0],
    "par_control_umol": [0.0, 600.0],
    "light_meter_gain": [0.0, 3.0],
    "stock_mM": [0.0, 3000.0],
    "stock_pipette_err_ml": [-10.0, 10.0],
    "feed_mM": [0.0, 1000.0],
    "control_nitrate_mM": [0.0, 1000.0],
    "feed_ph": [0.0, 14.0],
    "ph_meter_err": [-4.0, 4.0],
    "ec_meter_gain": [0.0, 3.0],
    "treated_feed_ml": [0.0, 200.0],
    "control_feed_ml": [0.0, 200.0],
    "mislabelled_frac": [0.0, 1.0],
    "pot_balance_err_g": [-50.0, 50.0],
    "logger_err_c": [-10.0, 10.0],
    "day_h": [0.0, 24.0],
    "days_fed": [0.0, 60.0],
    "area_treated_cm2": [0.0, 10.0],
    "area_control_cm2": [0.0, 10.0],
    "freeze_delay_min": [0.0, 1440.0],
    "leaf_rank_gap": [-6.0, 6.0],
    "freezer_c": [-90.0, 30.0],
    "freezer_probe_err_c": [-40.0, 40.0],
    "days_stored": [0.0, 365.0],
    "bench_thaw_min": [0.0, 1440.0],
    "extract_treated_ml": [0.0, 15.0],
    "extract_control_ml": [0.0, 15.0],
    "acetone_pct": [0.0, 100.0],
    "extracted_frac": [0.0, 1.0],
    "rotor_g": [0.0, 16000.0],
    "turbidity_au": [0.0, 3.0],
    "light_exposure_min": [0.0, 1440.0],
    "wavelength_err_nm": [-50.0, 50.0],
    "path_cm": [0.0, 1.0],
    "stray_light_frac": [0.0, 1.0],
    "blank_au": [0.0, 3.0],
    "carryover_frac": [0.0, 1.0],
}


def act_s1(w, d):
    w["air_c"] = min(45.0, max(4.0, d["set_air_c"] - w["chamber_probe_err_c"]))
    w["rh_pct"] = min(98.0, max(10.0, d["set_rh_pct"] - w["rh_probe_err_pct"]))
    lamps = min(600.0, d["set_par_umol"] / max(0.05, w["light_meter_gain"]))
    w["par_treated_umol"] = lamps
    w["par_control_umol"] = 0.98 * lamps


def check_s1(w, d, look):
    look("chamber display temperature, C", w["air_c"] + w["chamber_probe_err_c"], 21.0, 23.0)
    look("chamber display humidity, percent", w["rh_pct"] + w["rh_probe_err_pct"], 50.0, 70.0)
    look("quantum meter at treated tray, umol", w["par_treated_umol"] * w["light_meter_gain"], 135.0, 165.0)
    look("quantum meter at control tray, umol", w["par_control_umol"] * w["light_meter_gain"], 135.0, 165.0)


def act_s2(w, d):
    drawn = max(0.0, d["stock_ml"] + w["stock_pipette_err_ml"])
    w["feed_mM"] = min(1000.0, max(0.0, w["stock_mM"] * drawn / d["feed_total_ml"]))
    w["feed_ph"] = min(12.0, max(2.0, d["set_ph"] - w["ph_meter_err"]))


def check_s2(w, d, look):
    look("conductivity of treated feed, mS/cm", (0.6 + 0.13 * w["feed_mM"]) * w["ec_meter_gain"], 1.7, 2.1)
    look("pH meter in feed", w["feed_ph"] + w["ph_meter_err"], 5.6, 6.0)


def act_s3(w, d):
    w["treated_feed_ml"] = d["set_feed_ml"]
    w["control_feed_ml"] = d["set_feed_ml"]


def check_s3(w, d, look):
    look("weight gain of a treated pot on feeding, g", w["treated_feed_ml"] * 1.0 + w["pot_balance_err_g"], 42.0, 58.0)
    look("weight gain of a control pot on feeding, g", w["control_feed_ml"] * 1.0 + w["pot_balance_err_g"], 42.0, 58.0)


def act_s4(w, d):
    x = min(10.0, max(-10.0, (w["air_c"] - 22.0) / 9.0))
    warmth = math.exp(-x * x)
    rh = w["rh_pct"]
    moisture = min(1.0, max(0.0, 1.0 - 0.01 * max(0.0, 40.0 - rh) - 0.02 * max(0.0, rh - 90.0)))
    p = min(10.0, max(-10.0, (w["feed_ph"] - 5.8) / 1.5))
    root = math.exp(-p * p)
    span = max(0.0, w["days_fed"]) / 14.0
    uptake = {}
    for arm, strength in (("treated", w["feed_mM"]), ("control", w["control_nitrate_mM"])):
        ml = max(0.0, w[arm + "_feed_ml"])
        light = max(0.0, w["par_" + arm + "_umol"]) * max(0.0, w["day_h"]) / 16.0
        light = min(1.0e6, light)
        greening = light / (light + 40.0) * 190.0 / 150.0
        greening = greening / (1.0 + max(0.0, light - 400.0) / 300.0)
        water = min(1.0, ml / 35.0) / (1.0 + max(0.0, ml - 90.0) / 60.0)
        salt = 1.0 / (1.0 + max(0.0, strength - 30.0) / 30.0)
        dose = min(1.0e6, max(0.0, strength) * ml / 50.0 * span)
        uptake[arm] = 1.25 * dose / (dose + 2.5) * root
        d["health_" + arm] = warmth * moisture * greening * water * salt
    mixed = min(1.0, max(0.0, w["mislabelled_frac"]))
    d["uptake_treated"] = (1.0 - mixed) * uptake["treated"] + mixed * uptake["control"]
    d["uptake_control"] = (1.0 - mixed) * uptake["control"] + mixed * uptake["treated"]


def check_s4(w, d, look):
    look("canopy logger temperature over the period, C", w["air_c"] + w["logger_err_c"], 20.0, 24.0)
    lit = w["day_h"] if w["par_treated_umol"] > 5.0 else 0.0
    look("canopy logger hours of light per day", lit, 15.5, 16.5)
    look("chamber chart temperature over the period, C", w["air_c"] + w["chamber_probe_err_c"], 21.0, 23.0, stops=False)
    look("chamber chart humidity over the period, percent", w["rh_pct"] + w["rh_probe_err_pct"], 50.0, 70.0, stops=False)


def act_s5(w, d):
    w["area_treated_cm2"] = d["disc_cm2"] * d["disc_count"]
    w["area_control_cm2"] = d["disc_cm2"] * d["disc_count"]
    w["freeze_delay_min"] = d["plan_freeze_min"]


def check_s5(w, d, look):
    look("fresh weight of treated discs, mg", 18.0 * w["area_treated_cm2"], 60.0, 85.0, stops=False)
    look("fresh weight of control discs, mg", 18.0 * w["area_control_cm2"], 60.0, 85.0, stops=False)


def act_s6(w, d):
    power = min(20.0, max(-20.0, (w["freezer_c"] + 80.0) / 10.0))
    loss = 0.0005 * 2.0 ** power * max(0.0, w["days_stored"])
    loss = loss + 0.002 * max(0.0, w["bench_thaw_min"]) + 0.002 * max(0.0, w["freeze_delay_min"])
    d["kept_frac"] = math.exp(-min(50.0, max(0.0, loss)))


def check_s6(w, d, look):
    look("freezer chart temperature over storage, C", w["freezer_c"] + w["freezer_probe_err_c"], -90.0, -70.0)


def act_s7(w, d):
    w["extract_treated_ml"] = d["set_extract_ml"]
    w["extract_control_ml"] = d["set_extract_ml"]
    x = min(10.0, max(-10.0, (w["acetone_pct"] - 80.0) / 35.0))
    w["extracted_frac"] = 0.95 * math.exp(-x * x)
    spun = min(1.0, max(0.0, w["rotor_g"]) / 10000.0)
    w["turbidity_au"] = 0.005 + 0.6 * (1.0 - spun)


def check_s7(w, d, look):
    look("centrifuge display from rotor tachometer, g", w["rotor_g"], 9000.0, 11000.0)
    look("treated extract against tube graduation, ml", w["extract_treated_ml"], 9.0, 11.0)
    look("control extract against tube graduation, ml", w["extract_control_ml"], 9.0, 11.0)
    look("green left in the pellet by eye, fraction", 1.0 - w["extracted_frac"], 0.0, 0.25, stops=False)


def act_s8(w, d):
    d["zero_au"] = min(4.0, max(0.0, w["blank_au"]))


def check_s8(w, d, look):
    look("start-up wavelength test on the 656.1 nm lamp line, nm", 656.1 + w["wavelength_err_nm"], 655.1, 657.1)
    look("solvent blank against air, AU", d["zero_au"], 0.0, 0.08)
    path = max(0.0, w["path_cm"])
    ml = max(0.0, w["extract_control_ml"])
    bleach = math.exp(-min(50.0, 0.002 * max(0.0, w["light_exposure_min"])))
    mass = 25.0 * d["health_control"] * max(0.0, w["area_control_cm2"]) * d["kept_frac"] * max(0.0, w["extracted_frac"]) * bleach
    conc = mass * min(1.0, ml) / max(0.5, ml)
    x = min(10.0, max(-10.0, w["wavelength_err_nm"] / 12.0))
    coef = 0.064 * math.exp(-x * x)
    stray = max(0.0, w["stray_light_frac"])
    a = min(20.0, max(0.0, (coef * conc + w["turbidity_au"]) * path + w["blank_au"]))
    seen = min(4.0, -math.log10((10.0 ** (-a) + stray) / (1.0 + stray)))
    look("control extract at 663 nm, AU", seen - d["zero_au"], 0.3, 1.2)
    b = min(20.0, max(0.0, 0.75 * w["turbidity_au"] * path + w["blank_au"]))
    haze = min(4.0, -math.log10((10.0 ** (-b) + stray) / (1.0 + stray)))
    look("control extract at 750 nm, AU", haze - d["zero_au"], -0.01, 0.05)


def result(w, d, effect):
    path = max(0.0, w["path_cm"])
    bleach = math.exp(-min(50.0, 0.002 * max(0.0, w["light_exposure_min"])))
    conc = {}
    for arm in ("treated", "control"):
        leaf = 25.0 * d["health_" + arm] * (1.0 + 0.5 * effect * d["uptake_" + arm])
        if arm == "treated":
            leaf = leaf * max(0.0, 1.0 - 0.06 * w["leaf_rank_gap"])
        mass = leaf * max(0.0, w["area_" + arm + "_cm2"]) * d["kept_frac"] * max(0.0, w["extracted_frac"]) * bleach
        ml = max(0.0, w["extract_" + arm + "_ml"])
        conc[arm] = mass * min(1.0, ml) / max(0.5, ml)
    carried = min(1.0, max(0.0, w["carryover_frac"]))
    conc["treated"] = (1.0 - carried) * conc["treated"] + carried * conc["control"]
    x = min(10.0, max(-10.0, w["wavelength_err_nm"] / 12.0))
    coef = 0.064 * math.exp(-x * x)
    stray = max(0.0, w["stray_light_frac"])
    b = min(20.0, max(0.0, 0.75 * w["turbidity_au"] * path + w["blank_au"]))
    haze = min(4.0, -math.log10((10.0 ** (-b) + stray) / (1.0 + stray))) - d["zero_au"]
    chlorophyll = {}
    for arm in ("treated", "control"):
        a = min(20.0, max(0.0, (coef * conc[arm] + w["turbidity_au"]) * path + w["blank_au"]))
        seen = min(4.0, -math.log10((10.0 ** (-a) + stray) / (1.0 + stray))) - d["zero_au"]
        entered_area = d["disc_cm2"] * d["disc_count"]
        chlorophyll[arm] = (seen - haze) / d["coef_au_per_ug_ml"] * d["set_extract_ml"] / entered_area
    return chlorophyll["treated"] - chlorophyll["control"]


FLAT = 5.0
