NAME = "Lentiviral titer by limiting dilution and fluorescent transduction count"

SUMMARY = "A frozen vector aliquot is thawed, serially diluted, and added to a fixed number of seeded cells, which are incubated to allow transduction. After fixing, fluorescent-positive cells are counted on an imager, and the infectious titer of the original stock is back-calculated from the positive fraction, the recorded cell count, the volume added, and the nominal dilution, giving transducing units per millilitre."

STEPS = [
    {"id": "s1", "does": "Thaw the vector aliquot on a heated block set to 37 C"},
    {"id": "s2", "does": "Draw a fixed volume of stock into the first dilution tube"},
    {"id": "s3", "does": "Add diluent and carry out the serial dilution"},
    {"id": "s4", "does": "Seed cells into the plate and count them on the automated counter"},
    {"id": "s5", "does": "Add the final diluted vector to the wells"},
    {"id": "s6", "does": "Incubate the plate at 37 C to allow transduction"},
    {"id": "s7", "does": "Fix, image, and count fluorescent-positive cells, then read the titer"},
]

def start():
    w = {
        "aliquot_c": -80.0,
        "thaw_block_off_c": 0.0,
        "transfer_ul": 0.0,
        "transfer_off_ul": 0.0,
        "stock_particles_per_ml": 1.0e8,
        "diluent_ul": 0.0,
        "diluent_off_ul": 0.0,
        "seeded_cells": 0.0,
        "seed_off_cells": 0.0,
        "counter_gain": 1.0,
        "virus_ul": 0.0,
        "virus_off_ul": 0.0,
        "incubator_c": 20.0,
        "incubator_off_c": 0.0,
        "imager_gain": 1.0,
        "camera_dark_offset": 0.0,
    }
    d = {
        "thaw_set_c": 37.0,
        "transfer_set_ul": 10.0,
        "diluent_set_ul": 90.0,
        "serial_steps": 4.0,
        "seed_target_cells": 100000.0,
        "counter_reading_cells": 0.0,
        "virus_add_ul": 100.0,
        "incubator_set_c": 37.0,
    }
    return w, d

OWNS = {
    "s1": ["aliquot_c", "thaw_block_off_c"],
    "s2": ["transfer_ul", "transfer_off_ul", "stock_particles_per_ml"],
    "s3": ["diluent_ul", "diluent_off_ul"],
    "s4": ["seeded_cells", "seed_off_cells", "counter_gain"],
    "s5": ["virus_ul", "virus_off_ul"],
    "s6": ["incubator_c", "incubator_off_c"],
    "s7": ["imager_gain", "camera_dark_offset"],
}

TYPICAL = {
    "aliquot_c": 1.0,
    "thaw_block_off_c": 0.5,
    "transfer_ul": 0.3,
    "transfer_off_ul": 0.3,
    "stock_particles_per_ml": 5.0e6,
    "diluent_ul": 1.0,
    "diluent_off_ul": 1.0,
    "seeded_cells": 3000.0,
    "seed_off_cells": 3000.0,
    "counter_gain": 0.03,
    "virus_ul": 2.0,
    "virus_off_ul": 2.0,
    "incubator_c": 0.3,
    "incubator_off_c": 0.3,
    "imager_gain": 0.03,
    "camera_dark_offset": 20.0,
}

DRIFTS = ["aliquot_c", "incubator_c"]

def act_s1(w, d):
    w["aliquot_c"] = d["thaw_set_c"] + w["thaw_block_off_c"]

def check_s1(w, d, look):
    look("heated block probe, C", w["aliquot_c"] - w["thaw_block_off_c"], 30.0, 40.0)

def act_s2(w, d):
    w["transfer_ul"] = d["transfer_set_ul"] + w["transfer_off_ul"]

def check_s2(w, d, look):
    look("gravimetric pipette check, mg", w["transfer_ul"] * 0.997, 9.0, 11.0, stops=False)

def act_s3(w, d):
    w["diluent_ul"] = d["diluent_set_ul"] + w["diluent_off_ul"]

def check_s3(w, d, look):
    look("filled tube volume, ul", w["transfer_ul"] + w["diluent_ul"], 95.0, 105.0, stops=False)

def act_s4(w, d):
    w["seeded_cells"] = d["seed_target_cells"] + w["seed_off_cells"]
    d["counter_reading_cells"] = w["seeded_cells"] * w["counter_gain"]

def check_s4(w, d, look):
    look("automated cell count", d["counter_reading_cells"], 70000.0, 130000.0)

def act_s5(w, d):
    w["virus_ul"] = d["virus_add_ul"] + w["virus_off_ul"]

def check_s5(w, d, look):
    look("vector volume added, ul", w["virus_ul"], 90.0, 110.0, stops=False)

def act_s6(w, d):
    w["incubator_c"] = d["incubator_set_c"] + w["incubator_off_c"]

def check_s6(w, d, look):
    look("incubator probe, C", w["incubator_c"] - w["incubator_off_c"], 35.0, 39.0)

def act_s7(w, d):
    pass

def check_s7(w, d, look):
    look("imaged nuclei count", w["seeded_cells"] * w["imager_gain"], 70000.0, 130000.0)

def result(w, d, effect):
    def ex(x):
        if x > 700.0:
            x = 700.0
        if x < -700.0:
            x = -700.0
        return math.exp(x)
    def fin(x):
        if x != x:
            return 0.0
        if x == float("inf"):
            return 1.0e18
        if x == float("-inf"):
            return 0.0
        return x

    tot = w["transfer_ul"] + w["diluent_ul"]
    r = w["transfer_ul"] / tot if tot > 0.0 else 0.0
    if r < 0.0:
        r = 0.0
    n = d["serial_steps"]
    dil = 0.0 if r <= 0.0 else fin(r ** n)

    final_conc = fin(w["stock_particles_per_ml"] * dil)
    vol_ml = w["virus_ul"] / 1000.0
    particles_added = fin(final_conc * vol_ml)
    cells = w["seeded_cells"]
    moi = particles_added / cells if cells > 0.0 else 0.0

    tfac = ex(-((w["incubator_c"] - 37.0) ** 2) / 18.0)
    thaw = 1.0 / (1.0 + ex(-(w["aliquot_c"]) / 2.0))

    eff_moi = moi * tfac * thaw * effect
    if eff_moi < 0.0:
        eff_moi = 0.0
    infected_frac = 1.0 - ex(-eff_moi)
    infected = cells * infected_frac
    positives = infected * w["imager_gain"] + w["camera_dark_offset"]
    if positives < 0.0:
        positives = 0.0

    recorded_cells = d["counter_reading_cells"]
    if recorded_cells <= 0.0:
        return 0.0
    frac = positives / recorded_cells
    if frac < 0.0:
        frac = 0.0
    if frac > 0.999999:
        frac = 0.999999
    moi_est = -math.log(1.0 - frac)

    if d["transfer_set_ul"] > 0.0:
        nomr = (d["transfer_set_ul"] + d["diluent_set_ul"]) / d["transfer_set_ul"]
    else:
        nomr = 1.0
    if nomr < 0.0:
        nomr = 0.0
    nom_dil = fin(nomr ** n)
    nom_vol_ml = d["virus_add_ul"] / 1000.0
    if nom_vol_ml <= 0.0:
        return 0.0

    titer = moi_est * recorded_cells / nom_vol_ml * nom_dil
    return fin(titer)

FLAT = 1000000.0
