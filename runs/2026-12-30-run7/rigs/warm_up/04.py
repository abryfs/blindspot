NAME = "Pelleting spin with supernatant transfer"
SUMMARY = "Drug-treated cells that secrete a reporter enzyme are pelleted in a chilled centrifuge, and part of the clear supernatant is moved to a well plate. Substrate is added and the glow is read in light units. A bright well means the treatment raised secretion of the reporter."
STEPS = [
    {"id": "s1", "does": "Dose the cell culture with the drug and let it secrete the reporter"},
    {"id": "s2", "does": "Dispense 1000 ul of culture into the spin tube"},
    {"id": "s3", "does": "Load the tube opposite a counterweight and chill the chamber to 4 C"},
    {"id": "s4", "does": "Spin at 2000 rpm for 5 minutes to pellet the cells"},
    {"id": "s5", "does": "Lower the pipette tip to 4 mm above the pellet"},
    {"id": "s6", "does": "Draw 200 ul of supernatant and transfer it to the well"},
    {"id": "s7", "does": "Add 50 ul of substrate and hold the well at 25 C"},
    {"id": "s8", "does": "Read the luminescence of the well"},
]


def start():
    w = {
        "drug_um": 0.0,
        "cells_per_ml": 1000000.0,
        "sample_ul": 0.0,
        "imbalance_g": 0.0,
        "thermostat_off_c": 0.0,
        "chamber_c": 21.0,
        "speed_off_rpm": 0.0,
        "spin_rpm": 0.0,
        "spin_min": 0.0,
        "pellet_loose_frac": 1.0,
        "intact_frac": 1.0,
        "tip_gap_mm": 50.0,
        "pipette_off_ul": 0.0,
        "transferred_ul": 0.0,
        "carried_frac": 0.0,
        "substrate_ul": 0.0,
        "well_c": 21.0,
        "reader_gain": 1.0,
        "reader_background": 20.0,
    }
    d = {
        "set_drug_um": 10.0,
        "set_sample_ul": 1000.0,
        "counterweight_ul": 1000.0,
        "set_chamber_c": 4.0,
        "set_rpm": 2000.0,
        "set_min": 5.0,
        "rotor_radius_cm": 8.4,
        "set_gap_mm": 4.0,
        "set_transfer_ul": 200.0,
        "set_substrate_ul": 50.0,
        "set_well_c": 25.0,
    }
    return w, d


OWNS = {
    "s1": ["drug_um", "cells_per_ml"],
    "s2": ["sample_ul"],
    "s3": ["imbalance_g", "thermostat_off_c", "chamber_c"],
    "s4": ["speed_off_rpm", "spin_rpm", "spin_min", "pellet_loose_frac", "intact_frac"],
    "s5": ["tip_gap_mm"],
    "s6": ["pipette_off_ul", "transferred_ul", "carried_frac"],
    "s7": ["substrate_ul", "well_c"],
    "s8": ["reader_gain", "reader_background"],
}

TYPICAL = {
    "drug_um": 0.3,
    "cells_per_ml": 40000.0,
    "sample_ul": 10.0,
    "imbalance_g": 0.02,
    "thermostat_off_c": 0.5,
    "chamber_c": 0.5,
    "speed_off_rpm": 15.0,
    "spin_rpm": 15.0,
    "spin_min": 0.05,
    "pellet_loose_frac": 0.004,
    "intact_frac": 0.02,
    "tip_gap_mm": 0.2,
    "pipette_off_ul": 2.0,
    "transferred_ul": 2.0,
    "carried_frac": 0.004,
    "substrate_ul": 1.0,
    "well_c": 0.4,
    "reader_gain": 0.01,
    "reader_background": 4.0,
}

DRIFTS = ["chamber_c", "pellet_loose_frac", "intact_frac", "well_c"]


def act_s1(w, d):
    w["drug_um"] = d["set_drug_um"]


def check_s1(w, d, look):
    look("drug in the culture by mass spectrometry, uM", w["drug_um"], 9.0, 11.0)
    look("cell count in a counting chamber, per ml", w["cells_per_ml"], 850000.0, 1150000.0)


def act_s2(w, d):
    w["sample_ul"] = d["set_sample_ul"]


def check_s2(w, d, look):
    look("culture in the tube by weight on a balance, ul", w["sample_ul"], 950.0, 1050.0)


def act_s3(w, d):
    w["imbalance_g"] = (w["sample_ul"] - d["counterweight_ul"]) / 1000.0
    w["chamber_c"] = d["set_chamber_c"] + w["thermostat_off_c"]


def check_s3(w, d, look):
    look("difference between opposite buckets on a beam balance, g", w["imbalance_g"], -0.1, 0.1)
    look("chamber sensor display in an ice bath, C", 0.0 - w["thermostat_off_c"], -2.0, 2.0)
    look("separate platinum probe in the chamber, C", w["chamber_c"], 1.0, 7.0)


def act_s4(w, d):
    w["spin_rpm"] = d["set_rpm"] + w["speed_off_rpm"]
    w["spin_min"] = d["set_min"]
    rpm = max(0.0, w["spin_rpm"])
    minutes = max(0.0, w["spin_min"])
    g_force = 0.00001118 * d["rotor_radius_cm"] * rpm * rpm
    unsettled = math.exp(-min(700.0, g_force * minutes / 400.0))
    shaken = 0.5 * max(0.0, abs(w["imbalance_g"]) - 0.1)
    w["pellet_loose_frac"] = min(1.0, unsettled + shaken)
    warm_loss = 0.02 * max(0.0, w["chamber_c"] - 4.0)
    freeze_loss = 0.1 * max(0.0, 0.0 - w["chamber_c"])
    w["intact_frac"] = max(0.0, 1.0 - warm_loss - freeze_loss)


def check_s4(w, d, look):
    look("speed error of the controller against a strobe in a calibration run, rpm", w["speed_off_rpm"], -60.0, 60.0)
    look("rotor speed by optical tachometer through the lid, rpm", w["spin_rpm"], 1940.0, 2060.0)
    look("time at speed from the tachometer trace and a separate clock, min", w["spin_min"], 4.8, 5.2)
    look("cells not held in the pellet by side camera, fraction", w["pellet_loose_frac"], -0.005, 0.03)
    look("intact reporter by assay of a small aliquot, fraction", w["intact_frac"], 0.9, 1.08)
    look("separate platinum probe in the chamber after the spin, C", w["chamber_c"], 1.0, 7.0)


def act_s5(w, d):
    w["tip_gap_mm"] = d["set_gap_mm"]


def check_s5(w, d, look):
    look("gap from tip to pellet by side camera, mm", w["tip_gap_mm"], 3.0, 5.0)
    look("cells not held in the pellet by side camera, fraction", w["pellet_loose_frac"], -0.005, 0.03)


def act_s6(w, d):
    gap = max(0.0, w["tip_gap_mm"])
    available = max(0.0, w["sample_ul"] - 80.0 * gap)
    asked = max(0.0, d["set_transfer_ul"] + w["pipette_off_ul"])
    w["transferred_ul"] = min(asked, available)
    sucked_up = 0.15 * max(0.0, 2.0 - gap)
    w["carried_frac"] = min(1.0, max(0.0, w["pellet_loose_frac"]) + sucked_up)


def check_s6(w, d, look):
    look("water test shot from the same pipette on a balance, ul", d["set_transfer_ul"] + w["pipette_off_ul"], 192.0, 208.0)
    look("supernatant in the well by plate weight gain, ul", w["transferred_ul"], 190.0, 210.0)
    look("cells carried into the well by imaging cytometer, fraction", w["carried_frac"], -0.005, 0.03)
    look("cells not held in the pellet by side camera, fraction", w["pellet_loose_frac"], -0.005, 0.03)


def act_s7(w, d):
    w["substrate_ul"] = d["set_substrate_ul"]
    w["well_c"] = d["set_well_c"]


def check_s7(w, d, look):
    look("substrate added by plate weight gain, ul", w["substrate_ul"], 45.0, 55.0)
    look("thermocouple in the well, C", w["well_c"], 23.0, 27.0)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    look("certified lamp read by the plate reader, ratio to its certificate", w["reader_gain"], 0.95, 1.05)
    look("empty well read by the plate reader, light units", w["reader_background"], 0.0, 40.0)
    look("thermocouple in the well at the reading, C", w["well_c"], 23.0, 27.0)
    look("intact reporter in the well by separate assay at the reading, fraction", w["intact_frac"], 0.9, 1.08)
    look("cells not held in the pellet by side camera at the end, fraction", w["pellet_loose_frac"], -0.005, 0.03)
    look("separate platinum probe in the chamber at the end, C", w["chamber_c"], 1.0, 7.0)


def result(w, d, effect):
    dose = max(0.0, w["drug_um"])
    response = min(1.0, dose / 8.0) * max(0.0, min(1.0, 2.0 - dose / 20.0))
    secreted = (0.05 + 0.95 * effect * response) * max(0.0, w["cells_per_ml"]) / 1000000.0
    in_well = secreted * max(0.0, w["intact_frac"]) * max(0.0, w["transferred_ul"]) / 200.0
    clear = 1.0 / (1.0 + 5.0 * max(0.0, w["carried_frac"]))
    fuel = min(1.0, max(0.0, w["substrate_ul"]) / 40.0)
    warmth = max(0.0, 1.0 - 0.03 * abs(w["well_c"] - 25.0))
    light = 1000.0 * in_well * clear * fuel * warmth
    return light * max(0.0, w["reader_gain"]) + w["reader_background"]


FLAT = 400.0
