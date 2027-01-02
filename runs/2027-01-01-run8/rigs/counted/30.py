NAME = "Growth chamber elicitor spray with leaf disc anthocyanin assay"
SUMMARY = "Arabidopsis plants are grown for three weeks in a controlled chamber, then one tray is sprayed with a candidate elicitor and the other with carrier only. Leaf discs are punched 48 hours later, frozen, weighed and extracted in acidified methanol, and the extracts are read in a spectrophotometer. The result is the anthocyanin content of treated leaves minus that of control leaves, in corrected absorbance units times ml per gram fresh weight."

STEPS = [
    {"id": "s1", "does": "Set the chamber to 22 C, 60 percent humidity and 150 umol light, let it settle, and check light at tray height"},
    {"id": "s2", "does": "Sow both trays, thin to one seedling per pot, and water the pots to a target weight"},
    {"id": "s3", "does": "Start the 21 day growth period on a 16 hour day with daily drip irrigation"},
    {"id": "s4", "does": "End the growth period, dilute the elicitor stock, and spray the treated tray with elicitor and the control tray with carrier"},
    {"id": "s5", "does": "Return both trays to the chamber and start the 48 hour hold"},
    {"id": "s6", "does": "End the hold, punch leaf discs from the chosen leaf position, and freeze them in liquid nitrogen"},
    {"id": "s7", "does": "Weigh the frozen discs, add acidified methanol, and start the overnight extraction in the cold"},
    {"id": "s8", "does": "End the extraction, spin the tubes, zero the spectrophotometer on solvent, and read absorbance at 530 and 657 nm"},
]


def start():
    w = {
        "air_c": 20.0,
        "air_probe_off_c": 0.0,
        "logger_off_c": 0.0,
        "rh_pct": 45.0,
        "rh_probe_off_pct": 0.0,
        "lamp_umol_per_pct": 2.5,
        "par_umol": 0.0,
        "quantum_gain": 1.0,
        "soil_dry_g": 90.0,
        "pot_scale_off_g": 0.0,
        "pot_water_g": 0.0,
        "germ_frac": 0.95,
        "timer_err_h": 0.0,
        "day_h": 0.0,
        "emitter_frac": 1.0,
        "irrigation_ml": 0.0,
        "thrips_per_leaf": 0.0,
        "stock_mm": 10.0,
        "pipette_gain": 1.0,
        "spray_mm": 0.0,
        "nozzle_frac": 1.0,
        "spray_ml": 0.0,
        "spray_drift_frac": 0.0,
        "swapped_frac": 0.0,
        "late_h": 0.0,
        "hold_h": 0.0,
        "treated_light_rel": 1.0,
        "washoff_frac": 0.0,
        "disc_mg": 6.25,
        "tissue_t_mg": 0.0,
        "tissue_c_mg": 0.0,
        "leaf_rank_off": 0.0,
        "bench_min": 0.0,
        "surface_water_mg": 0.0,
        "balance_off_mg": 0.0,
        "dispenser_gain": 1.0,
        "solvent_ml": 0.0,
        "hcl_pct": 1.0,
        "extract_h": 0.0,
        "cold_c": 4.0,
        "evaporated_ml": 0.0,
        "blank_off_a": 0.0,
        "wavelength_off_nm": 0.0,
        "path_cm": 1.0,
        "stray_frac": 0.001,
        "turbidity_a": 0.01,
    }
    d = {
        "set_air_c": 22.0,
        "set_rh_pct": 60.0,
        "set_lamp_pct": 60.0,
        "set_pot_g": 240.0,
        "pots_per_tray": 24.0,
        "set_day_h": 16.0,
        "grow_days": 21.0,
        "set_irrigation_ml": 20.0,
        "stock_taken_ml": 2.0,
        "spray_mix_ml": 200.0,
        "set_spray_ml": 40.0,
        "set_hold_h": 48.0,
        "discs_per_tube": 16.0,
        "bench_plan_min": 0.5,
        "set_solvent_ml": 1.5,
        "set_extract_h": 16.0,
        "soil_water_g": 0.0,
        "rosette_mm": 0.0,
        "health": 0.0,
        "pigment_t": 0.0,
        "pigment_c": 0.0,
        "mass_t_mg": 0.0,
        "mass_c_mg": 0.0,
        "induced_t": 0.0,
        "induced_c": 0.0,
        "extract_t": 0.0,
        "extract_c": 0.0,
        "pigment_yield": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["air_c", "air_probe_off_c", "logger_off_c", "rh_pct", "rh_probe_off_pct", "lamp_umol_per_pct", "par_umol", "quantum_gain"],
    "s2": ["soil_dry_g", "pot_scale_off_g", "pot_water_g", "germ_frac"],
    "s3": ["timer_err_h", "day_h", "emitter_frac", "irrigation_ml", "thrips_per_leaf"],
    "s4": ["stock_mm", "pipette_gain", "spray_mm", "nozzle_frac", "spray_ml", "spray_drift_frac", "swapped_frac"],
    "s5": ["late_h", "hold_h", "treated_light_rel", "washoff_frac"],
    "s6": ["disc_mg", "tissue_t_mg", "tissue_c_mg", "leaf_rank_off", "bench_min", "surface_water_mg"],
    "s7": ["balance_off_mg", "dispenser_gain", "solvent_ml", "hcl_pct", "extract_h", "cold_c", "evaporated_ml"],
    "s8": ["blank_off_a", "wavelength_off_nm", "path_cm", "stray_frac", "turbidity_a"],
}

TYPICAL = {
    "air_c": 0.5,
    "air_probe_off_c": 0.4,
    "logger_off_c": 0.4,
    "rh_pct": 4.0,
    "rh_probe_off_pct": 3.0,
    "lamp_umol_per_pct": 0.08,
    "par_umol": 6.0,
    "quantum_gain": 0.04,
    "soil_dry_g": 4.0,
    "pot_scale_off_g": 1.0,
    "pot_water_g": 5.0,
    "germ_frac": 0.04,
    "timer_err_h": 0.1,
    "day_h": 0.1,
    "emitter_frac": 0.05,
    "irrigation_ml": 1.0,
    "thrips_per_leaf": 0.3,
    "stock_mm": 0.4,
    "pipette_gain": 0.01,
    "spray_mm": 0.004,
    "nozzle_frac": 0.05,
    "spray_ml": 2.0,
    "spray_drift_frac": 0.01,
    "swapped_frac": 0.02,
    "late_h": 0.5,
    "hold_h": 0.5,
    "treated_light_rel": 0.05,
    "washoff_frac": 0.03,
    "disc_mg": 0.3,
    "tissue_t_mg": 4.0,
    "tissue_c_mg": 4.0,
    "leaf_rank_off": 0.5,
    "bench_min": 0.5,
    "surface_water_mg": 2.0,
    "balance_off_mg": 0.2,
    "dispenser_gain": 0.01,
    "solvent_ml": 0.02,
    "hcl_pct": 0.05,
    "extract_h": 1.0,
    "cold_c": 1.0,
    "evaporated_ml": 0.03,
    "blank_off_a": 0.003,
    "wavelength_off_nm": 1.0,
    "path_cm": 0.01,
    "stray_frac": 0.0005,
    "turbidity_a": 0.005,
}

DRIFTS = [
    "air_c",
    "rh_pct",
    "par_umol",
    "day_h",
    "irrigation_ml",
    "thrips_per_leaf",
    "treated_light_rel",
    "washoff_frac",
    "cold_c",
    "evaporated_ml",
    "blank_off_a",
]


def act_s1(w, d):
    w["air_c"] = d["set_air_c"] - w["air_probe_off_c"]
    w["rh_pct"] = d["set_rh_pct"] - w["rh_probe_off_pct"]
    w["par_umol"] = d["set_lamp_pct"] * w["lamp_umol_per_pct"]


def check_s1(w, d, look):
    look("chamber panel air temperature, C", w["air_c"] + w["air_probe_off_c"], 21.0, 23.0)
    look("chamber panel humidity, percent", w["rh_pct"] + w["rh_probe_off_pct"], 50.0, 70.0)
    look("handheld quantum sensor at tray height, umol/m2/s", w["par_umol"] * w["quantum_gain"], 130.0, 170.0)
    look("shelf data logger temperature, C", w["air_c"] + w["logger_off_c"], 20.5, 23.5, stops=False)


def act_s2(w, d):
    w["pot_water_g"] = max(0.0, d["set_pot_g"] - w["pot_scale_off_g"] - w["soil_dry_g"])


def check_s2(w, d, look):
    look("pot weight on the bench scale, g", w["soil_dry_g"] + w["pot_water_g"] + w["pot_scale_off_g"], 225.0, 255.0)
    look("pots with a seedling, counted per tray", d["pots_per_tray"] * max(0.0, min(1.0, w["germ_frac"])), 18.0, 24.0)


def act_s3(w, d):
    w["day_h"] = d["set_day_h"] + w["timer_err_h"]
    w["irrigation_ml"] = d["set_irrigation_ml"] * w["emitter_frac"]


def check_s3(w, d, look):
    look("day length programmed on the panel, h", d["set_day_h"], 15.5, 16.5)
    look("lights-on time in the logger file, h per day", max(0.0, min(24.0, w["day_h"])), 15.5, 16.5, stops=False)
    look("drip volume caught in a cylinder, ml per pot", max(0.0, w["irrigation_ml"]), 16.0, 24.0)
    look("thrips seen per leaf under a hand lens", max(0.0, w["thrips_per_leaf"]), 0.0, 2.0)


def act_s4(w, d):
    t = max(-30.0, min(80.0, w["air_c"]))
    rh = max(0.0, min(100.0, w["rh_pct"]))
    vpd = 0.6108 * math.exp(17.27 * t / (t + 237.3)) * (1.0 - rh / 100.0)
    water = max(0.0, min(230.0, w["pot_water_g"]))
    for day in range(21):
        water = water + max(0.0, w["irrigation_ml"]) - 20.0 * (vpd / 1.058) * water / 150.0
        water = max(0.0, min(230.0, water))
    wet_ok = max(0.0, min(1.0, (water - 20.0) / 60.0))
    if water > 205.0:
        wet_ok = wet_ok * (1.0 - 0.4 * (water - 205.0) / 25.0)
    x = (w["air_c"] - 22.0) / 9.0
    temp_ok = math.exp(-min(50.0, x * x))
    dose_light = max(0.0, w["par_umol"]) * max(0.0, min(24.0, w["day_h"])) / 2400.0
    dose_light = min(10.0, dose_light)
    light_ok = 1.5 * dose_light / (dose_light + 0.5)
    pest_ok = 1.0 / (1.0 + max(0.0, w["thrips_per_leaf"]) / 10.0)
    d["soil_water_g"] = water
    d["rosette_mm"] = 60.0 * wet_ok * temp_ok * light_ok * pest_ok
    d["health"] = wet_ok * pest_ok * min(1.0, temp_ok * 1.2) * min(1.0, light_ok * 1.2)
    w["spray_mm"] = w["stock_mm"] * d["stock_taken_ml"] * w["pipette_gain"] / d["spray_mix_ml"]
    w["spray_ml"] = d["set_spray_ml"] * w["nozzle_frac"]


def check_s4(w, d, look):
    look("rosette diameter by ruler, mm", d["rosette_mm"], 45.0, 75.0)
    look("pot weight at the end of growth, g", w["soil_dry_g"] + d["soil_water_g"] + w["pot_scale_off_g"], 195.0, 285.0)
    look("spray used, from sprayer weight before and after, ml", w["spray_ml"], 32.0, 48.0)


def act_s5(w, d):
    w["hold_h"] = d["set_hold_h"] + w["late_h"]


def check_s5(w, d, look):
    look("chamber panel air temperature during hold, C", w["air_c"] + w["air_probe_off_c"], 21.0, 23.0)
    look("shelf data logger temperature during hold, C", w["air_c"] + w["logger_off_c"], 20.5, 23.5, stops=False)
    look("hold time from the written times, h", w["hold_h"], 46.0, 50.0)


def act_s6(w, d):
    total = max(0.0, w["spray_mm"]) * max(0.0, w["spray_ml"]) / 4.0
    kept = 1.0 - max(0.0, min(1.0, w["washoff_frac"]))
    drift = max(0.0, min(1.0, w["spray_drift_frac"]))
    hours = max(0.0, min(1000.0, w["hold_h"]))
    time_ok = (1.0 - math.exp(-hours / 16.0)) * math.exp(-max(0.0, hours - 72.0) / 96.0)
    x = (w["air_c"] - 22.0) / 9.0
    temp_ok = math.exp(-min(50.0, x * x))
    day_ok = min(1.0, max(0.0, w["day_h"]) / 16.0)

    def response(dose, par):
        dose = min(1000.0, dose)
        par = min(5000.0, max(0.0, par))
        dose_ok = 1.25 * dose / (dose + 0.25) * math.exp(-max(0.0, dose - 3.0) / 3.0)
        light_ok = par / (par + 50.0) * 4.0 / 3.0
        return 4.8 * dose_ok * light_ok * day_ok * time_ok * temp_ok * d["health"]

    treated = response(total * (1.0 - drift) * kept, w["par_umol"] * w["treated_light_rel"])
    control = response(total * drift * kept, w["par_umol"])
    s = max(0.0, min(1.0, w["swapped_frac"]))
    d["induced_t"] = (1.0 - s) * treated + s * control
    d["induced_c"] = (1.0 - s) * control + s * treated
    base = 1.5 * (1.0 + 0.8 * (1.0 - max(0.0, min(1.0, d["health"]))))
    d["pigment_t"] = base
    d["pigment_c"] = base
    plants = d["pots_per_tray"] * max(0.0, min(1.0, w["germ_frac"]))
    filled = min(1.0, plants / 12.0) * min(1.0, max(0.0, d["rosette_mm"]) / 40.0)
    w["tissue_t_mg"] = d["discs_per_tube"] * w["disc_mg"] * filled
    w["tissue_c_mg"] = d["discs_per_tube"] * w["disc_mg"] * filled
    w["bench_min"] = d["bench_plan_min"]


def check_s6(w, d, look):
    look("time from punch to liquid nitrogen on the sheet, min", w["bench_min"], 0.0, 3.0)
    look("leaf position sampled, counted from the oldest leaf", 7.0 - w["leaf_rank_off"], 5.0, 9.0, stops=False)


def act_s7(w, d):
    d["mass_t_mg"] = max(0.0, w["tissue_t_mg"]) + max(0.0, w["surface_water_mg"]) + w["balance_off_mg"]
    d["mass_c_mg"] = max(0.0, w["tissue_c_mg"]) + max(0.0, w["surface_water_mg"]) + w["balance_off_mg"]
    w["solvent_ml"] = d["set_solvent_ml"] * w["dispenser_gain"]
    w["extract_h"] = d["set_extract_h"]


def check_s7(w, d, look):
    look("100 mg check weight on the analytical balance, mg", 100.0 + w["balance_off_mg"], 99.0, 101.0)
    look("treated tissue fresh weight, mg", d["mass_t_mg"], 75.0, 125.0)
    look("control tissue fresh weight, mg", d["mass_c_mg"], 75.0, 125.0)
    look("cold room display, C", w["cold_c"], 2.0, 8.0, stops=False)


def act_s8(w, d):
    hours = max(0.0, min(2000.0, w["extract_h"]))
    acid = max(0.0, min(100.0, w["hcl_pct"]))
    warm = max(0.0, min(100.0, w["cold_c"] - 4.0))
    released = 1.0 - math.exp(-hours / 4.0)
    coloured = 1.1 * acid / (acid + 0.1)
    d["pigment_yield"] = released * coloured * math.exp(-warm * hours / 2000.0)
    x = w["leaf_rank_off"] / 3.0
    rank_ok = math.exp(-min(50.0, x * x))
    fresh_ok = math.exp(-max(0.0, w["bench_min"] - 0.5) / 60.0)
    volume = max(0.05, w["solvent_ml"] - max(0.0, w["evaporated_ml"]))
    d["pigment_t"] = (d["pigment_t"] + d["induced_t"] * rank_ok) * fresh_ok
    d["pigment_c"] = (d["pigment_c"] + d["induced_c"] * rank_ok) * fresh_ok
    d["extract_t"] = max(0.0, w["tissue_t_mg"]) / 1000.0 / volume
    d["extract_c"] = max(0.0, w["tissue_c_mg"]) / 1000.0 / volume


def check_s8(w, d, look):
    def read(tissue_per_ml, pigment, red):
        x = w["wavelength_off_nm"] / 35.0
        y = (w["wavelength_off_nm"] - 8.0) / 12.0
        chlorophyll = 1.8 * tissue_per_ml
        if red:
            a = chlorophyll * math.exp(0.444 - min(50.0, y * y))
        else:
            a = pigment * d["pigment_yield"] * tissue_per_ml * math.exp(-min(50.0, x * x)) + 0.25 * chlorophyll
        a = a * max(0.0, w["path_cm"]) + w["turbidity_a"]
        a = max(-3.0, min(6.0, a))
        stray = max(0.0, min(1000.0, w["stray_frac"]))
        return -math.log10((10.0 ** (-a) + stray) / (1.0 + stray)) + w["blank_off_a"]

    look("solvent blank read again after zeroing, A", w["blank_off_a"], -0.01, 0.01)
    look("treated extract at 530 nm, A", read(d["extract_t"], d["pigment_t"], False), 0.05, 1.5)
    look("control extract at 530 nm, A", read(d["extract_c"], d["pigment_c"], False), 0.03, 1.5)
    look("treated extract at 657 nm, A", read(d["extract_t"], d["pigment_t"], True), 0.03, 0.4, stops=False)
    look("control extract at 657 nm, A", read(d["extract_c"], d["pigment_c"], True), 0.03, 0.4, stops=False)


def result(w, d, effect):
    x = w["leaf_rank_off"] / 3.0
    rank_ok = math.exp(-min(50.0, x * x))
    fresh_ok = math.exp(-max(0.0, w["bench_min"] - 0.5) / 60.0)
    missing = (1.0 - effect) * rank_ok * fresh_ok

    def read(tissue_per_ml, pigment, red):
        u = w["wavelength_off_nm"] / 35.0
        y = (w["wavelength_off_nm"] - 8.0) / 12.0
        chlorophyll = 1.8 * tissue_per_ml
        if red:
            a = chlorophyll * math.exp(0.444 - min(50.0, y * y))
        else:
            a = pigment * d["pigment_yield"] * tissue_per_ml * math.exp(-min(50.0, u * u)) + 0.25 * chlorophyll
        a = a * max(0.0, w["path_cm"]) + w["turbidity_a"]
        a = max(-3.0, min(6.0, a))
        stray = max(0.0, min(1000.0, w["stray_frac"]))
        return -math.log10((10.0 ** (-a) + stray) / (1.0 + stray)) + w["blank_off_a"]

    def content(tissue_per_ml, pigment, mass_mg):
        if mass_mg < 1.0:
            return 0.0
        corrected = read(tissue_per_ml, pigment, False) - 0.25 * read(tissue_per_ml, pigment, True)
        return corrected * d["set_solvent_ml"] / (mass_mg / 1000.0)

    treated = content(d["extract_t"], d["pigment_t"] - missing * d["induced_t"], d["mass_t_mg"])
    control = content(d["extract_c"], d["pigment_c"] - missing * d["induced_c"], d["mass_c_mg"])
    return treated - control


FLAT = 2.0
