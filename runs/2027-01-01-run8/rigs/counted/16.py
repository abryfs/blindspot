NAME = "Volumetric Karl Fischer titration of povidone"
SUMMARY = "A one-component volumetric Karl Fischer titrator with a double platinum electrode measures the water in povidone powder that has been stored in humid air. The titrant is standardised with a liquid water standard and checked with sodium tartrate dihydrate before the sample is run. The result is the water content found, in percent by mass, minus the value entered for the dry-stored control powder."
STEPS = [
    {"id": "s1", "does": "Fill the titration cell with 40 ml of dry methanol and prime the burette with titrant"},
    {"id": "s2", "does": "Start the stirrer, titrate the solvent dry and measure the background drift"},
    {"id": "s3", "does": "Inject about 1 g of 10 mg/g liquid water standard, weighed by difference, and store the titer"},
    {"id": "s4", "does": "Titrate about 0.15 g of sodium tartrate dihydrate and calculate the recovery"},
    {"id": "s5", "does": "Open the vial of stored povidone and weigh about 0.5 g into a weighing boat"},
    {"id": "s6", "does": "Open the cell port, tip in the powder, close the port and weigh the boat back"},
    {"id": "s7", "does": "Stir for three minutes to dissolve the powder and release its water"},
    {"id": "s8", "does": "Titrate to the voltage endpoint and read the water content against the dry control"},
]

def start():
    w = {
        "solvent_ml": 0.0,
        "fill_off_ml": 0.0,
        "solvent_water_mg": 10.0,
        "burette_gain": 1.0,
        "burette_air_ml": 0.0,
        "titrant_mg_ml": 4.95,
        "room_temp_c": 23.0,
        "cell_water_mg": 0.0,
        "seal_leak_ug_min": 0.0,
        "desiccant_spent_frac": 0.1,
        "room_rh_pct": 40.0,
        "electrode_offset_mv": 0.0,
        "stir_off_rpm": 0.0,
        "stir_rpm": 0.0,
        "balance_gain": 1.0,
        "balance_shift_mg": 0.0,
        "std_mass_g": 1.0,
        "std_water_mg_g": 10.0,
        "std_lost_mg": 0.0,
        "tart_mass_g": 0.15,
        "tart_water_frac": 0.1566,
        "tart_undissolved_frac": 0.0,
        "tart_lost_mg": 0.0,
        "sample_mass_g": 0.5,
        "vial_loss_frac": 0.0,
        "weigh_exposure_min": 1.0,
        "sample_uptake_mg": 0.0,
        "static_mg": 0.0,
        "boat_residue_mg": 1.0,
        "neck_stuck_mg": 0.0,
        "port_open_s": 10.0,
        "port_water_mg": 0.0,
        "in_cell_g": 0.0,
        "extract_min": 0.0,
        "timer_off_min": 0.0,
        "extract_rate_per_min": 2.0,
        "side_reaction_mg": 0.0,
        "titration_min": 4.0,
        "tip_drop_ml": 0.0,
    }
    d = {
        "fill_set_ml": 40.0,
        "stir_set_rpm": 500.0,
        "endpoint_mv": 250.0,
        "max_ml": 20.0,
        "nominal_titer": 5.0,
        "drift_ug_min": 0.0,
        "condition_mv": 0.0,
        "std_cert_mg_g": 10.0,
        "std_read_g": 0.0,
        "std_min": 3.0,
        "titer": 5.0,
        "tart_cert_frac": 0.1566,
        "tart_read_g": 0.0,
        "tart_min": 5.0,
        "recovery_pct": 0.0,
        "gross_read_g": 0.0,
        "residue_read_mg": 0.0,
        "sample_read_g": 0.5,
        "extract_set_min": 3.0,
        "extracted_frac": 0.0,
        "sample_min": 0.0,
        "control_pct": 1.0,
    }
    return w, d

OWNS = {
    "s1": ["solvent_ml", "fill_off_ml", "solvent_water_mg", "burette_gain", "burette_air_ml", "titrant_mg_ml", "room_temp_c"],
    "s2": ["cell_water_mg", "seal_leak_ug_min", "desiccant_spent_frac", "room_rh_pct", "electrode_offset_mv", "stir_off_rpm", "stir_rpm"],
    "s3": ["balance_gain", "balance_shift_mg", "std_mass_g", "std_water_mg_g", "std_lost_mg"],
    "s4": ["tart_mass_g", "tart_water_frac", "tart_undissolved_frac", "tart_lost_mg"],
    "s5": ["sample_mass_g", "vial_loss_frac", "weigh_exposure_min", "sample_uptake_mg", "static_mg"],
    "s6": ["boat_residue_mg", "neck_stuck_mg", "port_open_s", "port_water_mg", "in_cell_g"],
    "s7": ["extract_min", "timer_off_min", "extract_rate_per_min"],
    "s8": ["side_reaction_mg", "titration_min", "tip_drop_ml"],
}

TYPICAL = {
    "solvent_ml": 1.0,
    "fill_off_ml": 1.0,
    "solvent_water_mg": 2.0,
    "burette_gain": 0.002,
    "burette_air_ml": 0.01,
    "titrant_mg_ml": 0.03,
    "room_temp_c": 1.0,
    "cell_water_mg": 0.05,
    "seal_leak_ug_min": 2.0,
    "desiccant_spent_frac": 0.05,
    "room_rh_pct": 5.0,
    "electrode_offset_mv": 10.0,
    "stir_off_rpm": 15.0,
    "stir_rpm": 15.0,
    "balance_gain": 0.0002,
    "balance_shift_mg": 0.1,
    "std_mass_g": 0.05,
    "std_water_mg_g": 0.05,
    "std_lost_mg": 2.0,
    "tart_mass_g": 0.01,
    "tart_water_frac": 0.0005,
    "tart_undissolved_frac": 0.005,
    "tart_lost_mg": 0.3,
    "sample_mass_g": 0.02,
    "vial_loss_frac": 0.02,
    "weigh_exposure_min": 0.5,
    "sample_uptake_mg": 0.05,
    "static_mg": 0.2,
    "boat_residue_mg": 0.5,
    "neck_stuck_mg": 1.0,
    "port_open_s": 5.0,
    "port_water_mg": 0.03,
    "in_cell_g": 0.002,
    "extract_min": 0.2,
    "timer_off_min": 0.1,
    "extract_rate_per_min": 0.2,
    "side_reaction_mg": 0.1,
    "titration_min": 0.5,
    "tip_drop_ml": 0.01,
}

DRIFTS = [
    "solvent_ml",
    "burette_air_ml",
    "titrant_mg_ml",
    "room_temp_c",
    "cell_water_mg",
    "seal_leak_ug_min",
    "desiccant_spent_frac",
    "room_rh_pct",
    "electrode_offset_mv",
    "stir_rpm",
    "balance_gain",
    "balance_shift_mg",
]

def _mixing(w):
    return min(1.0, max(0.0, w["stir_rpm"]) / 300.0)

def _true_titer(w):
    return max(0.01, w["titrant_mg_ml"] * (1.0 - 0.001 * (w["room_temp_c"] - 23.0)))

def _ingress(w):
    path = max(0.0, 5.0 + 30.0 * w["desiccant_spent_frac"] + w["seal_leak_ug_min"])
    return path * max(0.0, w["room_rh_pct"]) / 40.0

def _voltage(w):
    if w["solvent_ml"] < 25.0 or w["cell_water_mg"] >= 0.0:
        return 600.0 + w["electrode_offset_mv"]
    return 600.0 / (1.0 - w["cell_water_mg"] / 0.03) + w["electrode_offset_mv"]

def _drift_shown(w, d):
    return _ingress(w) * d["nominal_titer"] / (_true_titer(w) * max(0.01, w["burette_gain"]))

def _titrate(w, d, added_mg, minutes, lost_ml):
    total = w["cell_water_mg"] + added_mg + _ingress(w) * max(0.0, minutes) / 1000.0
    titer = _true_titer(w)
    gain = max(0.01, w["burette_gain"])
    span = d["endpoint_mv"] - w["electrode_offset_mv"]
    if w["solvent_ml"] < 25.0 or span <= 5.0:
        shown = d["max_ml"]
    elif span >= 600.0:
        shown = 0.0
    else:
        excess = 0.03 * (600.0 / span - 1.0)
        need = max(0.0, (total + excess) * (0.2 + 0.8 * _mixing(w)))
        shown = min(d["max_ml"], max(0.0, (need / titer + lost_ml) / gain))
    delivered = max(0.0, shown * gain - lost_ml) * titer
    return shown, total - delivered

def act_s1(w, d):
    w["solvent_ml"] = max(0.0, d["fill_set_ml"] + w["fill_off_ml"])

def check_s1(w, d, look):
    look("solvent level against the marks on the cell, ml", w["solvent_ml"], 30.0, 60.0)
    look("room temperature on the lab logger, C", w["room_temp_c"], 18.0, 27.0, stops=False)

def act_s2(w, d):
    w["stir_rpm"] = max(0.0, d["stir_set_rpm"] + w["stir_off_rpm"])
    added = w["solvent_water_mg"]
    for _ in range(3):
        shown, left = _titrate(w, d, added, 5.0, w["burette_air_ml"])
        w["cell_water_mg"] = left
        added = 0.0
    d["condition_mv"] = _voltage(w)
    if d["condition_mv"] > d["endpoint_mv"] + 50.0:
        d["drift_ug_min"] = 2000.0
    else:
        d["drift_ug_min"] = _drift_shown(w, d)

def check_s2(w, d, look):
    speed = w["stir_rpm"] / 500.0
    look("indicator voltage at the end of conditioning, mV", d["condition_mv"], 150.0, 300.0)
    look("background drift on the titrator, ug/min", d["drift_ug_min"], 0.0, 20.0)
    look("vortex depth by eye, mm", 10.0 * speed * speed, 4.0, 20.0)
    look("spent part of the drying tube by its colour, fraction", w["desiccant_spent_frac"], 0.0, 0.5)
    look("room humidity on the lab logger, %RH", w["room_rh_pct"], 20.0, 65.0, stops=False)

def act_s3(w, d):
    d["std_read_g"] = w["std_mass_g"] * w["balance_gain"] + w["balance_shift_mg"] / 1000.0
    reached = max(0.0, w["std_mass_g"] - w["std_lost_mg"] / 1000.0)
    water = reached * max(0.0, w["std_water_mg_g"])
    shown, left = _titrate(w, d, water, d["std_min"], w["burette_air_ml"])
    w["cell_water_mg"] = left
    known = d["std_read_g"] * d["std_cert_mg_g"] + d["drift_ug_min"] * d["std_min"] / 1000.0
    d["titer"] = known / max(0.01, shown)

def check_s3(w, d, look):
    look("standard injected, syringe weighed by difference, g", d["std_read_g"], 0.8, 1.3)
    look("titer calculated by the titrator, mg/ml", d["titer"], 4.5, 5.5)

def act_s4(w, d):
    d["tart_read_g"] = w["tart_mass_g"] * w["balance_gain"] + w["balance_shift_mg"] / 1000.0
    reached = max(0.0, w["tart_mass_g"] - w["tart_lost_mg"] / 1000.0)
    dissolved = min(1.0, max(0.0, 1.0 - w["tart_undissolved_frac"]))
    water = 1000.0 * reached * max(0.0, w["tart_water_frac"]) * dissolved
    shown, left = _titrate(w, d, water, d["tart_min"], w["burette_air_ml"])
    w["cell_water_mg"] = left
    found = shown * d["titer"] - d["drift_ug_min"] * d["tart_min"] / 1000.0
    expected = max(0.001, 1000.0 * d["tart_read_g"] * d["tart_cert_frac"])
    d["recovery_pct"] = 100.0 * found / expected

def check_s4(w, d, look):
    look("tartrate weighed in, g", d["tart_read_g"], 0.1, 0.2)
    look("water recovery from tartrate, %", d["recovery_pct"], 97.0, 103.0)

def act_s5(w, d):
    w["sample_uptake_mg"] = 0.05 * max(0.0, w["weigh_exposure_min"]) * max(0.0, w["room_rh_pct"]) / 40.0
    on_pan = w["sample_mass_g"] + w["sample_uptake_mg"] / 1000.0
    d["gross_read_g"] = on_pan * w["balance_gain"] + w["static_mg"] / 1000.0

def check_s5(w, d, look):
    look("sample in the boat on the balance, g", d["gross_read_g"], 0.4, 0.6)

def act_s6(w, d):
    w["in_cell_g"] = max(0.0, w["sample_mass_g"] - (w["boat_residue_mg"] + w["neck_stuck_mg"]) / 1000.0)
    w["port_water_mg"] = 0.005 * max(0.0, w["port_open_s"]) * max(0.0, w["room_rh_pct"]) / 40.0
    d["residue_read_mg"] = w["boat_residue_mg"] * w["balance_gain"] + w["balance_shift_mg"]
    d["sample_read_g"] = d["gross_read_g"] - d["residue_read_mg"] / 1000.0

def check_s6(w, d, look):
    look("powder left in the boat on back-weighing, mg", d["residue_read_mg"], -1.0, 10.0)
    look("powder seen on the neck of the cell by eye, mg", w["neck_stuck_mg"], -5.0, 20.0, stops=False)

def act_s7(w, d):
    w["extract_min"] = max(0.0, d["extract_set_min"] + w["timer_off_min"])
    warm = math.exp(0.07 * min(30.0, max(-30.0, w["room_temp_c"] - 23.0)))
    extent = max(0.0, w["extract_rate_per_min"]) * warm * _mixing(w) * w["extract_min"]
    d["extracted_frac"] = 1.0 - math.exp(-min(50.0, max(0.0, extent)))

def check_s7(w, d, look):
    look("stirring time on the titrator timer, min", w["extract_min"] - w["timer_off_min"], 2.5, 3.5, stops=False)
    look("undissolved powder in the cell by eye, %", 100.0 * (1.0 - d["extracted_frac"]), 0.0, 10.0)

def act_s8(w, d):
    d["sample_min"] = max(0.0, w["titration_min"])

def check_s8(w, d, look):
    look("titration time on the titrator, min", d["sample_min"], 1.0, 15.0)
    look("background drift after the titration, ug/min", _drift_shown(w, d), 0.0, 30.0, stops=False)

def result(w, d, effect):
    content = 0.01 + 0.05 * effect
    kept = min(1.0, max(0.0, 1.0 - w["vial_loss_frac"]))
    powder_water = 1000.0 * max(0.0, w["in_cell_g"]) * content * kept * d["extracted_frac"]
    added = powder_water + w["sample_uptake_mg"] + w["port_water_mg"] + w["side_reaction_mg"]
    lost = w["burette_air_ml"] + w["tip_drop_ml"]
    shown, left = _titrate(w, d, added, d["sample_min"], lost)
    found_mg = shown * d["titer"] - d["drift_ug_min"] * d["sample_min"] / 1000.0
    percent = 100.0 * found_mg / (1000.0 * max(0.001, d["sample_read_g"]))
    return percent - d["control_pct"]

FLAT = 2.5
