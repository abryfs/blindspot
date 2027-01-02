NAME = "Cell passaging and seeding run"
SUMMARY = "Adherent cells are lifted from a T75 flask with trypsin in a biosafety cabinet, spun, counted and seeded into a 96-well plate, then dosed with a growth inhibitor or vehicle and grown for three days. A luminescent ATP assay is read on a plate reader. The result is the fractional inhibition of growth in treated wells relative to vehicle wells."
STEPS = [
    {"id": "s1", "does": "Start the biosafety cabinet, wipe it down and warm the medium in the water bath"},
    {"id": "s2", "does": "Inspect the flask under the microscope, aspirate the old medium and wash with PBS"},
    {"id": "s3", "does": "Add trypsin and hold the flask in the incubator until the cells round up and lift"},
    {"id": "s4", "does": "Neutralise with medium, spin the cells down, aspirate and resuspend the pellet"},
    {"id": "s5", "does": "Mix a sample with trypan blue and count it on the automated cell counter"},
    {"id": "s6", "does": "Dilute the suspension to the seeding density and dispense it into the 96-well plate"},
    {"id": "s7", "does": "Let the cells attach, add compound or vehicle and incubate for three days"},
    {"id": "s8", "does": "Add the ATP reagent, equilibrate the plate and read luminescence"},
]


def start():
    w = {
        "cabinet_inflow_ms": 0.0,
        "inflow_sensor_off_ms": 0.0,
        "bath_c": 21.0,
        "bath_probe_off_c": 0.0,
        "surface_cfu": 0.0,
        "confluence": 0.8,
        "cells_when_full_m": 10.0,
        "flask_viable_frac": 0.97,
        "true_passage": 12.0,
        "eye_bias": 0.0,
        "old_medium_left_ml": 0.5,
        "pbs_ml": 0.0,
        "trypsin_ml": 0.0,
        "trypsin_activity": 1.0,
        "trypsin_min": 0.0,
        "incubator_c": 37.0,
        "incubator_probe_off_c": 0.0,
        "neutral_ml": 0.0,
        "rotor_radius_cm": 17.0,
        "tacho_gain": 1.0,
        "spin_rpm": 0.0,
        "spin_min": 0.0,
        "pellet_lost_frac": 0.03,
        "resuspend_ml": 0.0,
        "clump_frac": 0.05,
        "stock_m_per_ml": 0.0,
        "stock_viable_frac": 0.97,
        "sample_evenness": 1.0,
        "sample_err_ul": 0.0,
        "dye_err_ul": 0.0,
        "slide_depth_um": 100.0,
        "counter_miss_frac": 0.04,
        "debris_m_per_ml": 0.01,
        "p1000_gain": 1.0,
        "stock_taken_ml": 0.0,
        "diluent_ml": 0.0,
        "reservoir_evenness": 1.0,
        "multichannel_gain": 1.0,
        "well_ul": 0.0,
        "treated_seed_ratio": 1.0,
        "attached_frac": 0.9,
        "drug_stock_um": 10.0,
        "drug_potency": 1.0,
        "drug_ul": 0.0,
        "co2_pct": 5.0,
        "co2_sensor_off_pct": 0.0,
        "humidity_pct": 93.0,
        "grow_h": 0.0,
        "reagent_ul": 0.0,
        "reagent_activity": 1.0,
        "lysed_frac": 0.95,
        "plate_c": 37.0,
        "reader_gain": 1.0,
        "reader_background_rlu": 200.0,
    }
    d = {
        "inflow_set_ms": 0.5,
        "bath_set_c": 37.0,
        "passage_on_label": 12.0,
        "pbs_set_ml": 10.0,
        "trypsin_set_ml": 2.0,
        "trypsin_set_min": 4.0,
        "incubator_set_c": 37.0,
        "neutral_set_ml": 8.0,
        "spin_set_g": 200.0,
        "radius_entered_cm": 17.0,
        "spin_set_min": 5.0,
        "resuspend_set_ml": 10.0,
        "sample_set_ul": 10.0,
        "dye_set_ul": 10.0,
        "dilution_entered": 2.0,
        "slide_depth_entered_um": 100.0,
        "lifted_m": 0.0,
        "lifted_viable_frac": 0.0,
        "count_total_m_per_ml": 0.0,
        "count_live_m_per_ml": 0.0,
        "count_viability_pct": 0.0,
        "seed_target_m_per_ml": 0.04,
        "seed_mix_ml": 12.0,
        "stock_to_take_ml": 0.0,
        "well_set_ul": 100.0,
        "stock_at_take_m_per_ml": 0.0,
        "viable_at_take_frac": 0.0,
        "airborne_cfu": 0.0,
        "medium_quality": 1.0,
        "drug_set_ul": 11.0,
        "co2_set_pct": 5.0,
        "grow_set_h": 72.0,
        "live_per_vehicle_well": 0.0,
        "live_per_treated_well": 0.0,
        "growth_exponent": 0.0,
        "drug_occupancy": 0.0,
        "microbe_share": 0.0,
        "reagent_set_ul": 100.0,
        "room_c": 22.0,
    }
    return w, d


OWNS = {
    "s1": ["cabinet_inflow_ms", "inflow_sensor_off_ms", "bath_c", "bath_probe_off_c", "surface_cfu"],
    "s2": ["confluence", "cells_when_full_m", "flask_viable_frac", "true_passage", "eye_bias", "old_medium_left_ml", "pbs_ml"],
    "s3": ["trypsin_ml", "trypsin_activity", "trypsin_min", "incubator_c", "incubator_probe_off_c"],
    "s4": ["neutral_ml", "rotor_radius_cm", "tacho_gain", "spin_rpm", "spin_min", "pellet_lost_frac", "resuspend_ml", "clump_frac"],
    "s5": ["stock_m_per_ml", "stock_viable_frac", "sample_evenness", "sample_err_ul", "dye_err_ul", "slide_depth_um", "counter_miss_frac", "debris_m_per_ml"],
    "s6": ["p1000_gain", "stock_taken_ml", "diluent_ml", "reservoir_evenness", "multichannel_gain", "well_ul", "treated_seed_ratio"],
    "s7": ["attached_frac", "drug_stock_um", "drug_potency", "drug_ul", "co2_pct", "co2_sensor_off_pct", "humidity_pct", "grow_h"],
    "s8": ["reagent_ul", "reagent_activity", "lysed_frac", "plate_c", "reader_gain", "reader_background_rlu"],
}

TYPICAL = {
    "cabinet_inflow_ms": 0.02,
    "inflow_sensor_off_ms": 0.02,
    "bath_c": 0.5,
    "bath_probe_off_c": 0.5,
    "surface_cfu": 0.1,
    "confluence": 0.05,
    "cells_when_full_m": 1.0,
    "flask_viable_frac": 0.01,
    "true_passage": 1.0,
    "eye_bias": 0.05,
    "old_medium_left_ml": 0.2,
    "pbs_ml": 0.3,
    "trypsin_ml": 0.1,
    "trypsin_activity": 0.1,
    "trypsin_min": 0.5,
    "incubator_c": 0.3,
    "incubator_probe_off_c": 0.3,
    "neutral_ml": 0.2,
    "rotor_radius_cm": 0.3,
    "tacho_gain": 0.01,
    "spin_rpm": 10.0,
    "spin_min": 0.2,
    "pellet_lost_frac": 0.02,
    "resuspend_ml": 0.2,
    "clump_frac": 0.03,
    "stock_m_per_ml": 0.03,
    "stock_viable_frac": 0.01,
    "sample_evenness": 0.07,
    "sample_err_ul": 0.3,
    "dye_err_ul": 0.3,
    "slide_depth_um": 3.0,
    "counter_miss_frac": 0.02,
    "debris_m_per_ml": 0.01,
    "p1000_gain": 0.01,
    "stock_taken_ml": 0.01,
    "diluent_ml": 0.1,
    "reservoir_evenness": 0.05,
    "multichannel_gain": 0.02,
    "well_ul": 2.0,
    "treated_seed_ratio": 0.05,
    "attached_frac": 0.03,
    "drug_stock_um": 0.5,
    "drug_potency": 0.05,
    "drug_ul": 0.3,
    "co2_pct": 0.2,
    "co2_sensor_off_pct": 0.2,
    "humidity_pct": 2.0,
    "grow_h": 1.0,
    "reagent_ul": 2.0,
    "reagent_activity": 0.05,
    "lysed_frac": 0.03,
    "plate_c": 1.0,
    "reader_gain": 0.03,
    "reader_background_rlu": 30.0,
}

DRIFTS = [
    "cabinet_inflow_ms",
    "bath_c",
    "incubator_c",
    "stock_m_per_ml",
    "stock_viable_frac",
    "co2_pct",
    "humidity_pct",
    "drug_potency",
    "plate_c",
]


def act_s1(w, d):
    w["cabinet_inflow_ms"] = d["inflow_set_ms"] - w["inflow_sensor_off_ms"]
    w["bath_c"] = d["bath_set_c"] + w["bath_probe_off_c"]


def check_s1(w, d, look):
    look("cabinet airflow display, m/s", w["cabinet_inflow_ms"] + w["inflow_sensor_off_ms"], 0.40, 0.60)
    look("water bath display, C", w["bath_c"] - w["bath_probe_off_c"], 35.5, 38.5)


def act_s2(w, d):
    w["pbs_ml"] = d["pbs_set_ml"]


def check_s2(w, d, look):
    look("confluence judged by eye under the microscope, fraction", w["confluence"] + w["eye_bias"], 0.65, 0.95)
    look("passage number written on the flask", d["passage_on_label"], 3.0, 25.0)
    look("PBS level against the serological pipette marks, ml", w["pbs_ml"], 8.0, 12.0, stops=False)


def act_s3(w, d):
    w["trypsin_ml"] = d["trypsin_set_ml"]
    w["trypsin_min"] = d["trypsin_set_min"]
    w["incubator_c"] = d["incubator_set_c"] + w["incubator_probe_off_c"]


def check_s3(w, d, look):
    left = min(20.0, max(0.0, w["old_medium_left_ml"]))
    pbs = max(0.0, w["pbs_ml"])
    serum = left * left / max(1e-6, left + pbs)
    temp = min(60.0, max(0.0, w["incubator_c"]))
    speed = 2.0 ** ((temp - 37.0) / 10.0) if temp < 55.0 else 0.0
    dose = max(0.0, w["trypsin_activity"]) * max(0.0, w["trypsin_ml"]) / 2.0
    digest = dose * speed * max(0.0, w["trypsin_min"]) / (1.0 + serum / 0.3)
    look("incubator temperature display, C", w["incubator_c"] - w["incubator_probe_off_c"], 36.0, 38.0)
    look("bench timer for trypsin, min", w["trypsin_min"], 2.0, 8.0, stops=False)
    look("cells rounded and floating, judged under the microscope, fraction", 1.0 - math.exp(-digest / 1.2) + w["eye_bias"], 0.80, 1.10)


def act_s4(w, d):
    left = min(20.0, max(0.0, w["old_medium_left_ml"]))
    pbs = max(0.0, w["pbs_ml"])
    serum = left * left / max(1e-6, left + pbs)
    temp = min(60.0, max(0.0, w["incubator_c"]))
    speed = 2.0 ** ((temp - 37.0) / 10.0) if temp < 55.0 else 0.0
    dose = max(0.0, w["trypsin_activity"]) * max(0.0, w["trypsin_ml"]) / 2.0
    digest = dose * speed * max(0.0, w["trypsin_min"]) / (1.0 + serum / 0.3)
    cells = min(1.2, max(0.0, w["confluence"])) * min(1000.0, max(0.0, w["cells_when_full_m"]))
    viable = min(1.0, max(0.0, w["flask_viable_frac"]))
    d["lifted_m"] = cells * (1.0 - math.exp(-digest / 1.2))
    d["lifted_viable_frac"] = viable * math.exp(-max(0.0, digest - 10.0) / 20.0)
    w["neutral_ml"] = d["neutral_set_ml"]
    rpm_wanted = math.sqrt(max(0.0, d["spin_set_g"]) / (1.118e-5 * max(0.1, d["radius_entered_cm"])))
    w["spin_rpm"] = rpm_wanted / max(0.01, w["tacho_gain"])
    w["spin_min"] = d["spin_set_min"]
    w["resuspend_ml"] = d["resuspend_set_ml"]


def check_s4(w, d, look):
    shown_rpm = w["spin_rpm"] * w["tacho_gain"]
    look("centrifuge display, x g", 1.118e-5 * d["radius_entered_cm"] * shown_rpm * shown_rpm, 180.0, 220.0)
    look("centrifuge run time display, min", w["spin_min"], 4.5, 5.5)
    look("resuspension volume against the tube marks, ml", w["resuspend_ml"], 9.0, 11.0, stops=False)


def act_s5(w, d):
    rpm = min(20000.0, max(0.0, w["spin_rpm"]))
    force = 1.118e-5 * min(100.0, max(0.0, w["rotor_radius_cm"])) * rpm * rpm
    pelleted = 1.0 - math.exp(-force * max(0.0, w["spin_min"]) / 250.0)
    kept = 1.0 - min(1.0, max(0.0, w["pellet_lost_frac"]))
    trypsin = max(0.0, w["trypsin_ml"])
    neutral = max(0.0, w["neutral_ml"])
    shortfall = max(0.0, 1.0 - neutral / max(0.1, 2.0 * trypsin))
    w["stock_m_per_ml"] = d["lifted_m"] * pelleted * kept / max(0.05, w["resuspend_ml"])
    w["stock_viable_frac"] = d["lifted_viable_frac"] * math.exp(-max(0.0, force - 600.0) / 600.0) * (1.0 - 0.3 * shortfall)
    sample = max(0.0, d["sample_set_ul"] + w["sample_err_ul"])
    dye = max(0.0, d["dye_set_ul"] + w["dye_err_ul"])
    share = sample / max(0.01, sample + dye)
    depth = max(0.0, w["slide_depth_um"]) / max(1.0, d["slide_depth_entered_um"])
    seen = 1.0 - min(1.0, max(0.0, w["counter_miss_frac"]))
    singles = 1.0 - 0.6 * min(1.0, max(0.0, w["clump_frac"]))
    scale = share * depth * d["dilution_entered"]
    cells = w["stock_m_per_ml"] * max(0.0, w["sample_evenness"]) * seen * singles * scale
    debris = max(0.0, w["debris_m_per_ml"]) * scale
    live = cells * w["stock_viable_frac"]
    d["count_live_m_per_ml"] = live
    d["count_total_m_per_ml"] = cells + debris
    d["count_viability_pct"] = 100.0 * live / max(1e-9, cells + debris)


def check_s5(w, d, look):
    look("cell counter total, million per ml", d["count_total_m_per_ml"], 0.2, 2.5)
    look("cell counter viability, percent", d["count_viability_pct"], 90.0, 100.0)
    look("cell counter live count, million per ml", d["count_live_m_per_ml"], 0.2, 2.5, stops=False)


def act_s6(w, d):
    needed = d["seed_target_m_per_ml"] * d["seed_mix_ml"] / max(0.001, d["count_live_m_per_ml"])
    d["stock_to_take_ml"] = min(d["seed_mix_ml"], max(0.0, needed))
    gain = max(0.0, w["p1000_gain"])
    w["stock_taken_ml"] = min(max(0.0, w["resuspend_ml"]), d["stock_to_take_ml"] * gain)
    w["diluent_ml"] = d["seed_mix_ml"] - d["stock_to_take_ml"]
    w["well_ul"] = d["well_set_ul"] * max(0.0, w["multichannel_gain"])
    d["stock_at_take_m_per_ml"] = max(0.0, w["stock_m_per_ml"])
    d["viable_at_take_frac"] = min(1.0, max(0.0, w["stock_viable_frac"]))
    d["airborne_cfu"] = 30.0 * min(1.0, max(0.0, 1.0 - w["cabinet_inflow_ms"] / 0.35))
    d["medium_quality"] = min(1.0, max(0.0, 1.0 - (w["bath_c"] - 42.0) / 15.0))


def check_s6(w, d, look):
    taken = max(0.0, w["stock_taken_ml"])
    mix = taken + max(0.0, w["diluent_ml"])
    density = d["stock_at_take_m_per_ml"] * taken / max(0.01, mix) * max(0.0, w["reservoir_evenness"])
    per_well = density * 1000.0 * max(0.0, w["well_ul"])
    look("volume left in the reservoir judged by eye, ml", mix - 0.096 * w["well_ul"], 1.0, 4.0, stops=False)
    look("cells in one microscope field of a seeded well", per_well * 0.05, 100.0, 400.0)


def act_s7(w, d):
    taken = max(0.0, w["stock_taken_ml"])
    mix = taken + max(0.0, w["diluent_ml"])
    density = d["stock_at_take_m_per_ml"] * taken / max(0.01, mix) * max(0.0, w["reservoir_evenness"])
    live = density * 1000.0 * max(0.0, w["well_ul"]) * d["viable_at_take_frac"]
    d["live_per_vehicle_well"] = min(1.0e7, live)
    d["live_per_treated_well"] = min(1.0e7, live * max(0.0, w["treated_seed_ratio"]))
    w["drug_ul"] = d["drug_set_ul"]
    w["co2_pct"] = d["co2_set_pct"] + w["co2_sensor_off_pct"]
    w["grow_h"] = d["grow_set_h"]


def check_s7(w, d, look):
    look("incubator temperature display during growth, C", w["incubator_c"] - w["incubator_probe_off_c"], 36.0, 38.0)
    look("incubator infrared CO2 display, percent", w["co2_pct"] - w["co2_sensor_off_pct"], 4.5, 5.5)
    look("incubator humidity display, percent", w["humidity_pct"], 80.0, 99.0, stops=False)


def act_s8(w, d):
    warm = (w["incubator_c"] - 37.0) / 4.0
    temp_factor = max(0.0, 1.0 - warm * warm)
    acid = (w["co2_pct"] - 5.0) / 5.0
    gas_factor = max(0.0, 1.0 - acid * acid)
    wet_factor = min(1.0, max(0.0, 1.0 - (80.0 - w["humidity_pct"]) / 100.0))
    age_factor = min(1.0, max(0.0, 1.0 - (w["true_passage"] - 25.0) / 25.0))
    cfu = max(0.0, w["surface_cfu"]) + d["airborne_cfu"]
    d["microbe_share"] = 1.0 - 5.0 / (5.0 + cfu)
    factors = temp_factor * gas_factor * wet_factor * age_factor * d["medium_quality"] * (1.0 - d["microbe_share"])
    hours = min(500.0, max(0.0, w["grow_h"]))
    d["growth_exponent"] = 0.693 * hours / 22.0 * factors
    added = min(1.0e6, max(0.0, w["drug_ul"]))
    volume = max(1.0, max(0.0, w["well_ul"]) + added)
    conc = min(1.0e6, max(0.0, w["drug_stock_um"])) * min(1.0e3, max(0.0, w["drug_potency"])) * added / volume
    d["drug_occupancy"] = conc / (conc + 0.1)
    attached = min(1.0, max(0.0, w["attached_frac"]))
    d["live_per_vehicle_well"] = d["live_per_vehicle_well"] * attached
    d["live_per_treated_well"] = d["live_per_treated_well"] * attached
    w["reagent_ul"] = d["reagent_set_ul"]
    w["plate_c"] = d["room_c"]


def check_s8(w, d, look):
    full = 50000.0
    grow = math.exp(min(50.0, max(0.0, d["growth_exponent"])))
    seed = d["live_per_vehicle_well"]
    cells = full * seed * grow / (full + seed * (grow - 1.0)) + 30000.0 * d["microbe_share"]
    reagent = max(0.0, w["reagent_ul"])
    cool = (w["plate_c"] - 23.0) / 25.0
    light = 5.0 * max(0.0, w["reagent_activity"]) * 2.0 * reagent / (reagent + 100.0)
    light = light * min(1.0, max(0.0, w["lysed_frac"])) * max(0.0, 1.0 - cool * cool)
    gain = max(0.0, w["reader_gain"])
    raw = min(1.0e12, cells * light * gain)
    base = w["reader_background_rlu"]
    look("vehicle well mean on the plate reader, RLU", raw / (1.0 + raw / 5.0e6) + base, 40000.0, 400000.0)
    look("empty well mean on the plate reader, RLU", base, 0.0, 1000.0)


def result(w, d, effect):
    full = 50000.0
    exponent = min(50.0, max(0.0, d["growth_exponent"]))
    slowed = exponent * (1.0 - min(1.0, max(0.0, effect * d["drug_occupancy"])))
    reagent = max(0.0, w["reagent_ul"])
    cool = (w["plate_c"] - 23.0) / 25.0
    light = 5.0 * max(0.0, w["reagent_activity"]) * 2.0 * reagent / (reagent + 100.0)
    light = light * min(1.0, max(0.0, w["lysed_frac"])) * max(0.0, 1.0 - cool * cool)
    gain = max(0.0, w["reader_gain"])
    signals = []
    for seed, power in ((d["live_per_vehicle_well"], exponent), (d["live_per_treated_well"], slowed)):
        grow = math.exp(power)
        cells = full * seed * grow / (full + seed * (grow - 1.0)) + 30000.0 * d["microbe_share"]
        raw = min(1.0e12, cells * light * gain)
        signals.append(raw / (1.0 + raw / 5.0e6) + max(0.0, w["reader_background_rlu"]))
    if signals[0] <= 1e-9:
        return 0.0
    return 1.0 - signals[1] / signals[0]


FLAT = 0.4
