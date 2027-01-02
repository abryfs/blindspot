NAME = "EDTA hardness titration of softened water"
SUMMARY = "Raw water and water from a softener cartridge are each titrated with EDTA at pH 10, using Eriochrome Black T as the indicator and a glass burette read by eye. The EDTA is first standardised against a calcium standard and a reagent blank is subtracted. The result is the hardness removed by the softener, in mg/L as CaCO3."
STEPS = [
    {"id": "s1", "does": "Fill the 25 ml burette with 0.01 M EDTA, clear the tip, set the zero and watch the level for two minutes"},
    {"id": "s2", "does": "Pipette 10 ml of calcium standard, add buffer and indicator, titrate to blue and calculate the EDTA factor"},
    {"id": "s3", "does": "Titrate a 50 ml blank of deionised water with the same buffer and indicator"},
    {"id": "s4", "does": "Draw raw and softened water from their taps and pipette 50 ml of each into flasks"},
    {"id": "s5", "does": "Add 2 ml of ammonia buffer to each flask and check the pH with the meter"},
    {"id": "s6", "does": "Add a scoop of Eriochrome Black T mixture to each flask"},
    {"id": "s7", "does": "Titrate the raw water from wine red to blue and calculate its hardness"},
    {"id": "s8", "does": "Titrate the softened water to blue, calculate its hardness and read off the hardness removed"},
]


def start():
    w = {
        "edta_m": 0.01,
        "tip_air_at_fill_ml": 0.0,
        "stopcock_weep_ml_min": 0.0,
        "burette_scale_err": 0.0,
        "std_mg_l": 1000.0,
        "std_vol_ml": 0.0,
        "buffer_ph": 10.1,
        "buffer_metal_mg": 0.02,
        "dye_active_frac": 0.95,
        "bench_lux": 600.0,
        "std_overshoot_ml": 0.03,
        "std_read_err_ml": 0.0,
        "di_hardness_mg_l": 0.3,
        "blank_vol_ml": 0.0,
        "blank_overshoot_ml": 0.03,
        "blank_read_err_ml": 0.0,
        "raw_vol_ml": 0.0,
        "treated_vol_ml": 0.0,
        "raw_rinse_water_frac": 0.0,
        "treated_carryover_frac": 0.01,
        "treated_flask_residue_mg": 0.0,
        "treated_copper_mg_l": 0.02,
        "sample_c": 20.0,
        "raw_ph": 7.6,
        "treated_ph": 7.6,
        "ph_slope_mv": 58.0,
        "ph_zero_mv": 0.0,
        "raw_indicator_mg": 0.0,
        "treated_indicator_mg": 0.0,
        "raw_overshoot_ml": 0.03,
        "raw_read_err_ml": 0.0,
        "treated_overshoot_ml": 0.03,
        "treated_read_err_ml": 0.0,
    }
    d = {
        "std_label_mg_l": 1000.0,
        "std_pipette_ml": 10.0,
        "sample_pipette_ml": 50.0,
        "buffer_ml": 2.0,
        "scoop_mg": 30.0,
        "titration_min": 4.0,
        "stand_min": 2.0,
        "meter_slope_mv": 58.0,
        "meter_zero_mv": 0.0,
        "std_titre_ml": 0.0,
        "edta_mg_per_ml": 1.0,
        "blank_titre_ml": 0.0,
        "raw_titre_ml": 0.0,
        "raw_hardness_mg_l": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["edta_m", "tip_air_at_fill_ml", "stopcock_weep_ml_min", "burette_scale_err"],
    "s2": ["std_mg_l", "std_vol_ml", "buffer_ph", "buffer_metal_mg", "dye_active_frac", "bench_lux", "std_overshoot_ml", "std_read_err_ml"],
    "s3": ["di_hardness_mg_l", "blank_vol_ml", "blank_overshoot_ml", "blank_read_err_ml"],
    "s4": ["raw_vol_ml", "treated_vol_ml", "raw_rinse_water_frac", "treated_carryover_frac", "treated_flask_residue_mg", "treated_copper_mg_l", "sample_c"],
    "s5": ["raw_ph", "treated_ph", "ph_slope_mv", "ph_zero_mv"],
    "s6": ["raw_indicator_mg", "treated_indicator_mg"],
    "s7": ["raw_overshoot_ml", "raw_read_err_ml"],
    "s8": ["treated_overshoot_ml", "treated_read_err_ml"],
}

TYPICAL = {
    "edta_m": 0.0001,
    "tip_air_at_fill_ml": 0.05,
    "stopcock_weep_ml_min": 0.005,
    "burette_scale_err": 0.002,
    "std_mg_l": 5.0,
    "std_vol_ml": 0.02,
    "buffer_ph": 0.1,
    "buffer_metal_mg": 0.01,
    "dye_active_frac": 0.05,
    "bench_lux": 100.0,
    "std_overshoot_ml": 0.03,
    "std_read_err_ml": 0.03,
    "di_hardness_mg_l": 0.3,
    "blank_vol_ml": 0.5,
    "blank_overshoot_ml": 0.03,
    "blank_read_err_ml": 0.03,
    "raw_vol_ml": 0.05,
    "treated_vol_ml": 0.05,
    "raw_rinse_water_frac": 0.01,
    "treated_carryover_frac": 0.01,
    "treated_flask_residue_mg": 0.03,
    "treated_copper_mg_l": 0.03,
    "sample_c": 2.0,
    "raw_ph": 0.1,
    "treated_ph": 0.1,
    "ph_slope_mv": 0.6,
    "ph_zero_mv": 3.0,
    "raw_indicator_mg": 8.0,
    "treated_indicator_mg": 8.0,
    "raw_overshoot_ml": 0.03,
    "raw_read_err_ml": 0.03,
    "treated_overshoot_ml": 0.03,
    "treated_read_err_ml": 0.03,
}

DRIFTS = ["stopcock_weep_ml_min", "buffer_ph", "dye_active_frac", "bench_lux", "sample_c", "raw_ph", "treated_ph"]

LIMITS = {
    "edta_m": [0.0, 0.1],
    "tip_air_at_fill_ml": [0.0, 2.0],
    "stopcock_weep_ml_min": [0.0, 5.0],
    "burette_scale_err": [-0.1, 0.1],
    "std_mg_l": [0.0, 5000.0],
    "std_vol_ml": [0.0, 100.0],
    "buffer_ph": [0.0, 14.0],
    "buffer_metal_mg": [0.0, 20.0],
    "dye_active_frac": [0.0, 1.0],
    "bench_lux": [0.0, 100000.0],
    "std_overshoot_ml": [-10.0, 15.0],
    "std_read_err_ml": [-2.0, 2.0],
    "di_hardness_mg_l": [0.0, 500.0],
    "blank_vol_ml": [0.0, 250.0],
    "blank_overshoot_ml": [-1.0, 15.0],
    "blank_read_err_ml": [-2.0, 2.0],
    "raw_vol_ml": [0.0, 250.0],
    "treated_vol_ml": [0.0, 250.0],
    "raw_rinse_water_frac": [0.0, 1.0],
    "treated_carryover_frac": [0.0, 1.0],
    "treated_flask_residue_mg": [0.0, 50.0],
    "treated_copper_mg_l": [0.0, 50.0],
    "sample_c": [0.0, 40.0],
    "raw_ph": [0.0, 14.0],
    "treated_ph": [0.0, 14.0],
    "ph_slope_mv": [0.0, 62.0],
    "ph_zero_mv": [-500.0, 500.0],
    "raw_indicator_mg": [0.0, 1000.0],
    "treated_indicator_mg": [0.0, 1000.0],
    "raw_overshoot_ml": [-12.0, 15.0],
    "raw_read_err_ml": [-2.0, 2.0],
    "treated_overshoot_ml": [-12.0, 15.0],
    "treated_read_err_ml": [-2.0, 2.0],
}


def act_s1(w, d):
    d["std_titre_ml"] = 0.0
    d["blank_titre_ml"] = 0.0
    d["raw_titre_ml"] = 0.0


def check_s1(w, d, look):
    fall = w["stopcock_weep_ml_min"] * d["stand_min"]
    look("fall of the burette meniscus while standing, ml", round(fall * 20.0) / 20.0, -0.001, 0.051)


def act_s2(w, d):
    w["std_vol_ml"] = d["std_pipette_ml"]
    ph = 7.6 + (w["buffer_ph"] - 7.6) * d["buffer_ml"] / (d["buffer_ml"] + 0.1)
    ph = min(14.0, max(0.0, ph))
    bound = 1.0 / (1.0 + 10.0 ** (2.0 * (7.5 - ph)))
    mg = max(0.0, w["std_mg_l"] * w["std_vol_ml"] / 1000.0 + w["buffer_metal_mg"])
    need = mg * bound / (100.09 * max(w["edta_m"], 0.000001))
    faint = min(20.0, max(1.0, d["scoop_mg"] / max(d["scoop_mg"] * w["dye_active_frac"], 0.5)))
    dim = max(1.0, 500.0 / max(w["bench_lux"], 50.0))
    run = min(50.0, max(0.0, need + w["std_overshoot_ml"] * faint * dim))
    seen = run * (1.0 + w["burette_scale_err"]) + w["tip_air_at_fill_ml"] + w["stopcock_weep_ml_min"] * d["titration_min"] + w["std_read_err_ml"]
    d["std_titre_ml"] = max(0.0, round(seen * 20.0) / 20.0)
    d["edta_mg_per_ml"] = d["std_label_mg_l"] * d["std_pipette_ml"] / 1000.0 / max(d["std_titre_ml"], 0.05)


def check_s2(w, d, look):
    look("EDTA factor from the standard, mg CaCO3 per ml", d["edta_mg_per_ml"], 0.96, 1.04)


def act_s3(w, d):
    w["blank_vol_ml"] = d["sample_pipette_ml"]
    ph = 7.6 + (w["buffer_ph"] - 7.6) * d["buffer_ml"] / (d["buffer_ml"] + 0.1)
    ph = min(14.0, max(0.0, ph))
    bound = 1.0 / (1.0 + 10.0 ** (2.0 * (7.5 - ph)))
    mg = max(0.0, w["di_hardness_mg_l"] * w["blank_vol_ml"] / 1000.0 + w["buffer_metal_mg"])
    need = mg * bound / (100.09 * max(w["edta_m"], 0.000001))
    faint = min(20.0, max(1.0, d["scoop_mg"] / max(d["scoop_mg"] * w["dye_active_frac"], 0.5)))
    dim = max(1.0, 500.0 / max(w["bench_lux"], 50.0))
    run = min(50.0, max(0.0, need + w["blank_overshoot_ml"] * faint * dim))
    seen = run * (1.0 + w["burette_scale_err"]) + w["stopcock_weep_ml_min"] * d["titration_min"] + w["blank_read_err_ml"]
    d["blank_titre_ml"] = max(0.0, round(seen * 20.0) / 20.0)


def check_s3(w, d, look):
    look("blank titre on the burette, ml", d["blank_titre_ml"], 0.0, 0.25)


def act_s4(w, d):
    w["raw_vol_ml"] = d["sample_pipette_ml"]
    w["treated_vol_ml"] = d["sample_pipette_ml"]


def check_s4(w, d, look):
    look("thermometer in the sample bottle, C", round(w["sample_c"] * 2.0) / 2.0, 15.0, 28.0, stops=False)


def act_s5(w, d):
    share = d["buffer_ml"] / (d["buffer_ml"] + 0.1)
    w["raw_ph"] = min(14.0, max(0.0, 7.6 + (w["buffer_ph"] - 7.6) * share))
    w["treated_ph"] = min(14.0, max(0.0, 7.6 + (w["buffer_ph"] - 7.6) * share))


def check_s5(w, d, look):
    raw_mv = w["ph_zero_mv"] - w["ph_slope_mv"] * (w["raw_ph"] - 7.0)
    treated_mv = w["ph_zero_mv"] - w["ph_slope_mv"] * (w["treated_ph"] - 7.0)
    look("pH meter in the raw water flask", 7.0 - (raw_mv - d["meter_zero_mv"]) / d["meter_slope_mv"], 9.7, 10.3)
    look("pH meter in the softened water flask", 7.0 - (treated_mv - d["meter_zero_mv"]) / d["meter_slope_mv"], 9.7, 10.3)


def act_s6(w, d):
    w["raw_indicator_mg"] = d["scoop_mg"]
    w["treated_indicator_mg"] = d["scoop_mg"]


def act_s7(w, d):
    ph = min(14.0, max(0.0, w["raw_ph"]))
    bound = 1.0 / (1.0 + 10.0 ** (2.0 * (7.5 - ph))) - 0.25 / (1.0 + 10.0 ** (2.0 * (11.8 - ph)))
    bound = max(0.0, bound)
    mg = max(0.0, 240.0 * (1.0 - w["raw_rinse_water_frac"]) * w["raw_vol_ml"] / 1000.0 + w["buffer_metal_mg"])
    need = mg * bound / (100.09 * max(w["edta_m"], 0.000001))
    faint = min(20.0, max(1.0, 30.0 / max(w["raw_indicator_mg"] * w["dye_active_frac"], 0.5)))
    dim = max(1.0, 500.0 / max(w["bench_lux"], 50.0))
    cold = 1.0 + max(0.0, 15.0 - w["sample_c"]) / 5.0
    run = min(50.0, max(0.0, need + w["raw_overshoot_ml"] * faint * dim * cold))
    seen = run * (1.0 + w["burette_scale_err"]) + w["stopcock_weep_ml_min"] * d["titration_min"] + w["raw_read_err_ml"]
    d["raw_titre_ml"] = max(0.0, round(seen * 20.0) / 20.0)
    net = max(0.0, d["raw_titre_ml"] - d["blank_titre_ml"])
    d["raw_hardness_mg_l"] = net * d["edta_mg_per_ml"] * 1000.0 / d["sample_pipette_ml"]


def check_s7(w, d, look):
    look("raw water hardness from the titre, mg/L CaCO3", d["raw_hardness_mg_l"], 180.0, 300.0)


def act_s8(w, d):
    pass


def result(w, d, effect):
    carry = min(1.0, max(0.0, w["treated_carryover_frac"]))
    softened = 240.0 * (1.0 - 0.85 * effect)
    hardness = carry * 240.0 + (1.0 - carry) * softened
    ph = min(14.0, max(0.0, w["treated_ph"]))
    bound = 1.0 / (1.0 + 10.0 ** (2.0 * (7.5 - ph))) - 0.25 / (1.0 + 10.0 ** (2.0 * (11.8 - ph)))
    bound = max(0.0, bound)
    mg = max(0.0, hardness * w["treated_vol_ml"] / 1000.0 + w["buffer_metal_mg"] + w["treated_flask_residue_mg"])
    need = mg * bound / (100.09 * max(w["edta_m"], 0.000001))
    faint = min(20.0, max(1.0, 30.0 / max(w["treated_indicator_mg"] * w["dye_active_frac"], 0.5)))
    dim = max(1.0, 500.0 / max(w["bench_lux"], 50.0))
    cold = 1.0 + max(0.0, 15.0 - w["sample_c"]) / 5.0
    excess_cu = max(0.0, w["treated_copper_mg_l"] - 0.3)
    blocked = 6.0 * excess_cu / (excess_cu + 1.0)
    run = min(50.0, max(0.0, need + w["treated_overshoot_ml"] * faint * dim * cold + blocked))
    seen = run * (1.0 + w["burette_scale_err"]) + w["stopcock_weep_ml_min"] * d["titration_min"] + w["treated_read_err_ml"]
    titre = max(0.0, round(seen * 20.0) / 20.0)
    net = max(0.0, titre - d["blank_titre_ml"])
    treated_hardness = net * d["edta_mg_per_ml"] * 1000.0 / d["sample_pipette_ml"]
    return d["raw_hardness_mg_l"] - treated_hardness


FLAT = 100.0
