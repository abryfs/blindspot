NAME = "Automated cell counter before seeding"
SUMMARY = "Adherent cells are detached, stained with trypan blue and counted on an imaging cell counter, and the count sets the dilution used to seed a 96-well plate. The wells get a growth-inhibiting compound or vehicle for 72 hours and are read with resazurin. The result is the fractional inhibition of signal in treated wells relative to vehicle wells."
STEPS = [
    {"id": "s1", "does": "Look at the flask, detach the cells and resuspend them in 10 ml of medium"},
    {"id": "s2", "does": "Mix 10 ul of the suspension with 10 ul of trypan blue"},
    {"id": "s3", "does": "Load the counting slide, insert it in the counter and focus"},
    {"id": "s4", "does": "Run the count and save live density, viability and mean cell size"},
    {"id": "s5", "does": "Dilute the suspension to the seeding density using the counted live density"},
    {"id": "s6", "does": "Dispense 100 ul per well from a trough with a multichannel pipette"},
    {"id": "s7", "does": "Add compound or vehicle to the wells and put the plate in the incubator"},
    {"id": "s8", "does": "End the 72 hour incubation and look at the wells under the microscope"},
    {"id": "s9", "does": "Add resazurin, wait two hours, read fluorescence and calculate inhibition"},
]


def start():
    w = {
        "flask_total_m": 12.6,
        "dead_frac": 0.05,
        "clump_frac": 0.04,
        "resuspend_ml": 0.0,
        "sample_tip_loss_ul": 0.0,
        "sample_ul": 0.0,
        "trypan_ul": 0.0,
        "trypan_pct": 0.4,
        "tube_settled_frac": 0.03,
        "chamber_um": 100.0,
        "bubble_frac": 0.0,
        "focus_off_um": 0.0,
        "mag_err": 0.0,
        "lamp_rel": 1.0,
        "optics_specks": 2.0,
        "cell_um": 15.0,
        "stock_pipette_gain": 1.0,
        "stock_ml": 0.0,
        "diluent_ml": 0.0,
        "stock_settled_frac": 0.02,
        "multichannel_gain": 1.0,
        "well_ul": 0.0,
        "trough_settling": 0.02,
        "vehicle_cells_k": 0.0,
        "treated_cells_k": 0.0,
        "dose_ul": 0.0,
        "compound_active_frac": 1.0,
        "dmso_pct": 0.1,
        "incubator_off_c": 0.0,
        "incubator_c": 22.0,
        "co2_off_pct": 0.0,
        "co2_pct": 0.04,
        "hours_off": 0.0,
        "evap_frac": 0.03,
        "attach_frac": 0.9,
        "contaminant_k_eq": 0.0,
        "resazurin_ul": 0.0,
        "dye_h": 0.0,
        "reader_gain": 1.0,
        "reader_offset_rfu": 50.0,
    }
    d = {
        "resuspend_set_ml": 10.0,
        "sample_set_ul": 10.0,
        "trypan_set_ul": 10.0,
        "dilution_entered": 2.0,
        "field_mm2": 4.0,
        "chamber_nominal_um": 100.0,
        "gate_min_um": 8.0,
        "gate_max_um": 30.0,
        "count_live": 0.0,
        "count_dead": 0.0,
        "mean_um": 0.0,
        "counted_live_m_per_ml": 0.0,
        "target_m_per_ml": 0.05,
        "final_ml": 12.0,
        "stock_calc_ml": 0.0,
        "well_set_ul": 100.0,
        "dose_set_ul": 10.0,
        "dose_stock_um": 110.0,
        "incubator_set_c": 37.0,
        "co2_set_pct": 5.0,
        "incubation_set_h": 72.0,
        "doublings": 0.0,
        "attached_treated_k": 0.0,
        "vehicle_end_k": 0.0,
        "occupancy": 0.0,
        "contaminant_end_k_eq": 0.0,
        "resazurin_set_ul": 10.0,
        "dye_set_h": 2.0,
        "reader_max_rfu": 65000.0,
    }
    return w, d


OWNS = {
    "s1": ["flask_total_m", "dead_frac", "clump_frac", "resuspend_ml"],
    "s2": ["sample_tip_loss_ul", "sample_ul", "trypan_ul", "trypan_pct", "tube_settled_frac"],
    "s3": ["chamber_um", "bubble_frac", "focus_off_um"],
    "s4": ["mag_err", "lamp_rel", "optics_specks", "cell_um"],
    "s5": ["stock_pipette_gain", "stock_ml", "diluent_ml", "stock_settled_frac"],
    "s6": ["multichannel_gain", "well_ul", "trough_settling", "vehicle_cells_k", "treated_cells_k"],
    "s7": ["dose_ul", "compound_active_frac", "dmso_pct", "incubator_off_c", "incubator_c", "co2_off_pct", "co2_pct"],
    "s8": ["hours_off", "evap_frac", "attach_frac", "contaminant_k_eq"],
    "s9": ["resazurin_ul", "dye_h", "reader_gain", "reader_offset_rfu"],
}

TYPICAL = {
    "flask_total_m": 1.0,
    "dead_frac": 0.02,
    "clump_frac": 0.03,
    "resuspend_ml": 0.1,
    "sample_tip_loss_ul": 0.3,
    "sample_ul": 0.3,
    "trypan_ul": 0.3,
    "trypan_pct": 0.02,
    "tube_settled_frac": 0.03,
    "chamber_um": 3.0,
    "bubble_frac": 0.02,
    "focus_off_um": 3.0,
    "mag_err": 0.01,
    "lamp_rel": 0.05,
    "optics_specks": 2.0,
    "cell_um": 0.7,
    "stock_pipette_gain": 0.01,
    "stock_ml": 0.01,
    "diluent_ml": 0.1,
    "stock_settled_frac": 0.03,
    "multichannel_gain": 0.02,
    "well_ul": 2.0,
    "trough_settling": 0.02,
    "vehicle_cells_k": 0.4,
    "treated_cells_k": 0.4,
    "dose_ul": 0.3,
    "compound_active_frac": 0.05,
    "dmso_pct": 0.02,
    "incubator_off_c": 0.2,
    "incubator_c": 0.2,
    "co2_off_pct": 0.2,
    "co2_pct": 0.2,
    "hours_off": 1.0,
    "evap_frac": 0.02,
    "attach_frac": 0.04,
    "contaminant_k_eq": 0.1,
    "resazurin_ul": 0.3,
    "dye_h": 0.1,
    "reader_gain": 0.03,
    "reader_offset_rfu": 10.0,
}

DRIFTS = [
    "dead_frac",
    "clump_frac",
    "focus_off_um",
    "lamp_rel",
    "stock_settled_frac",
    "compound_active_frac",
    "incubator_c",
    "co2_pct",
    "reader_gain",
]


def act_s1(w, d):
    w["resuspend_ml"] = d["resuspend_set_ml"]


def check_s1(w, d, look):
    look("flask confluence by eye before detaching, percent", 80.0 * w["flask_total_m"] / 12.6, 60.0, 95.0)
    look("suspension volume on the tube graduations, ml", w["resuspend_ml"], 9.0, 11.0, stops=False)


def act_s2(w, d):
    w["sample_ul"] = max(0.0, d["sample_set_ul"] - w["sample_tip_loss_ul"])
    w["trypan_ul"] = d["trypan_set_ul"]


def act_s3(w, d):
    pass


def check_s3(w, d, look):
    defocus = w["focus_off_um"] / 25.0
    look("sharpness of cell edges on the counter screen, relative", 1.0 / (1.0 + defocus * defocus), 0.7, 1.05)
    look("bubbles or unfilled area seen in the chamber, percent", 100.0 * w["bubble_frac"], -1.0, 15.0)


def act_s4(w, d):
    total_m = max(0.0, w["flask_total_m"])
    dead = min(1.0, max(0.0, w["dead_frac"]))
    density = total_m / max(1e-6, w["resuspend_ml"])
    sample = max(0.0, w["sample_ul"])
    dye = max(0.0, w["trypan_ul"])
    mixed = max(1e-6, sample + dye)
    settled = min(1.0, max(0.0, w["tube_settled_frac"]))
    in_slide = density * (1.0 - settled) * sample / mixed
    scale = max(0.01, 1.0 + w["mag_err"])
    seen_ul = d["field_mm2"] * scale * scale * max(0.0, w["chamber_um"]) / 1000.0
    seen_ul = seen_ul * (1.0 - min(1.0, max(0.0, w["bubble_frac"])))
    defocus = w["focus_off_um"] / 25.0
    contrast = 1.0 / (1.0 + defocus * defocus)
    lamp = max(0.0, w["lamp_rel"])
    found = min(1.0, max(0.0, (contrast - 0.1) / 0.5))
    found = found * min(1.0, lamp / 0.3) * min(1.0, max(0.0, (2.0 - lamp) / 0.5))
    size = w["cell_um"] / scale
    passes = min(1.0, max(0.0, (size - d["gate_min_um"]) / 2.0 + 0.5))
    passes = passes * min(1.0, max(0.0, (d["gate_max_um"] - size) / 2.0 + 0.5))
    resolved = 1.0 - 0.6 * min(1.0, max(0.0, w["clump_frac"]))
    objects = in_slide * 1000.0 * seen_ul * found * passes * resolved
    bright_centre = min(1.0, max(0.0, (lamp * contrast - 0.4) / 0.3))
    stain = max(0.0, w["trypan_pct"]) * dye / mixed
    stained = min(1.0, stain / 0.12)
    live_objects = objects * (1.0 - dead)
    dead_objects = objects * dead
    d["count_live"] = live_objects * bright_centre + dead_objects * (1.0 - stained) * bright_centre
    d["count_dead"] = live_objects + dead_objects - d["count_live"] + max(0.0, w["optics_specks"])
    d["mean_um"] = size
    nominal_ul = d["field_mm2"] * d["chamber_nominal_um"] / 1000.0
    d["counted_live_m_per_ml"] = d["count_live"] / nominal_ul / 1000.0 * d["dilution_entered"]


def check_s4(w, d, look):
    counted = d["count_live"] + d["count_dead"]
    look("counter live density, million per ml", d["counted_live_m_per_ml"], 0.4, 3.0)
    look("counter viability, percent", 100.0 * d["count_live"] / max(1e-9, counted), 85.0, 100.0)
    look("counter mean cell diameter, um", d["mean_um"], 11.0, 20.0, stops=False)
    look("counter background brightness, relative", w["lamp_rel"], 0.7, 1.3)


def act_s5(w, d):
    needed = d["target_m_per_ml"] * d["final_ml"] / max(1e-6, d["counted_live_m_per_ml"])
    d["stock_calc_ml"] = min(d["final_ml"], max(0.0, needed))
    w["stock_ml"] = d["stock_calc_ml"] * max(0.0, w["stock_pipette_gain"])
    w["diluent_ml"] = d["final_ml"] - d["stock_calc_ml"]


def check_s5(w, d, look):
    look("calculated suspension volume to add, ml", d["stock_calc_ml"], 0.15, 2.0)
    look("final volume on the tube graduations, ml", w["stock_ml"] + w["diluent_ml"], 11.0, 13.0)


def act_s6(w, d):
    w["well_ul"] = d["well_set_ul"] * max(0.0, w["multichannel_gain"])
    dead = min(1.0, max(0.0, w["dead_frac"]))
    live = max(0.0, w["flask_total_m"]) * (1.0 - dead) / max(1e-6, w["resuspend_ml"])
    live = live * (1.0 - min(1.0, max(0.0, w["stock_settled_frac"])))
    stock = max(0.0, w["stock_ml"])
    diluent = max(0.0, w["diluent_ml"])
    working = live * stock / max(1e-6, stock + diluent)
    uneven = min(1.0, max(-1.0, w["trough_settling"]))
    w["treated_cells_k"] = working * w["well_ul"] * (1.0 + uneven)
    w["vehicle_cells_k"] = working * w["well_ul"] * (1.0 - uneven)


def check_s6(w, d, look):
    look("cells in a saved 10x image of one vehicle well", w["vehicle_cells_k"] * 1000.0 * 2.5 / 32.0, 200.0, 700.0, stops=False)


def act_s7(w, d):
    w["dose_ul"] = d["dose_set_ul"]
    w["incubator_c"] = d["incubator_set_c"] + w["incubator_off_c"]
    w["co2_pct"] = max(0.0, d["co2_set_pct"] + w["co2_off_pct"])


def check_s7(w, d, look):
    look("incubator temperature display, C", w["incubator_c"] - w["incubator_off_c"], 36.5, 37.5)
    look("incubator CO2 display, percent", w["co2_pct"] - w["co2_off_pct"], 4.5, 5.5)


def act_s8(w, d):
    attach = min(1.0, max(0.0, w["attach_frac"]))
    vehicle = min(60.0, max(0.0, w["vehicle_cells_k"]) * attach)
    treated = min(60.0, max(0.0, w["treated_cells_k"]) * attach)
    off_c = w["incubator_c"] - 37.0
    health = max(0.0, 1.0 - off_c * off_c / 16.0)
    health = health * max(0.0, 1.0 - abs(w["co2_pct"] - 5.0) / 8.0)
    health = health * max(0.0, 1.0 - max(0.0, w["evap_frac"]) / 0.5)
    health = health * max(0.0, 1.0 - max(0.0, w["dmso_pct"] - 0.2) / 1.5)
    hours = max(0.0, d["incubation_set_h"] + w["hours_off"])
    crowd_help = vehicle / (vehicle + 0.5)
    d["doublings"] = min(40.0, max(0.0, hours / 21.0 * health * crowd_help))
    d["attached_treated_k"] = treated
    room = 60.0 / max(1e-9, vehicle) - 1.0
    d["vehicle_end_k"] = 60.0 / (1.0 + max(0.0, room) * math.pow(2.0, -d["doublings"]))
    dose = max(0.0, w["dose_ul"])
    volume = max(1e-6, max(0.0, w["well_ul"]) + dose)
    conc_um = d["dose_stock_um"] * dose / volume * max(0.0, w["compound_active_frac"])
    conc_um = min(1e6, max(0.0, conc_um))
    d["occupancy"] = conc_um / (conc_um + 1.0)
    d["contaminant_end_k_eq"] = max(0.0, w["contaminant_k_eq"])


def check_s8(w, d, look):
    look("incubator temperature display at the end, C", w["incubator_c"] - w["incubator_off_c"], 36.5, 37.5)
    look("incubator CO2 display at the end, percent", w["co2_pct"] - w["co2_off_pct"], 4.5, 5.5)
    look("vehicle well confluence by eye, percent", 100.0 * d["vehicle_end_k"] / 60.0, 20.0, 90.0)
    look("cloudiness of the medium by eye, score", d["contaminant_end_k_eq"] / 10.0, 0.0, 1.0)


def act_s9(w, d):
    w["resazurin_ul"] = d["resazurin_set_ul"]
    w["dye_h"] = d["dye_set_h"]


def check_s9(w, d, look):
    dye = max(0.0, w["resazurin_ul"]) / 10.0
    gain = max(0.0, w["reader_gain"])
    cells = d["vehicle_end_k"] + d["contaminant_end_k_eq"]
    turned = 1.0 - math.exp(-min(50.0, max(0.0, 0.01 * cells * max(0.0, w["dye_h"]) / max(1e-6, dye))))
    blank = min(d["reader_max_rfu"], max(0.0, gain * 2000.0 * dye + w["reader_offset_rfu"]))
    vehicle = min(d["reader_max_rfu"], max(0.0, gain * dye * (2000.0 + 40000.0 * turned) + w["reader_offset_rfu"]))
    look("blank wells, RFU", blank, 1000.0, 4000.0, stops=False)
    look("vehicle wells minus blank, RFU", vehicle - blank, 5000.0, 35000.0)


def result(w, d, effect):
    slowed = d["doublings"] * (1.0 - effect * d["occupancy"])
    room = 60.0 / max(1e-9, d["attached_treated_k"]) - 1.0
    treated_end = 60.0 / (1.0 + max(0.0, room) * math.pow(2.0, -min(40.0, max(0.0, slowed))))
    dye = max(0.0, w["resazurin_ul"]) / 10.0
    gain = max(0.0, w["reader_gain"])
    hours = max(0.0, w["dye_h"])
    top = d["reader_max_rfu"]
    blank = min(top, max(0.0, gain * 2000.0 * dye + w["reader_offset_rfu"]))
    signals = []
    for cells in (d["vehicle_end_k"], treated_end):
        active = cells + d["contaminant_end_k_eq"]
        turned = 1.0 - math.exp(-min(50.0, max(0.0, 0.01 * active * hours / max(1e-6, dye))))
        raw = gain * dye * (2000.0 + 40000.0 * turned) + w["reader_offset_rfu"]
        signals.append(min(top, max(0.0, raw)) - blank)
    if not signals[0] >= 300.0:
        return 0.0
    inhibition = 1.0 - signals[1] / signals[0]
    if inhibition != inhibition:
        return 0.0
    return max(-1.0, min(1.0, inhibition))


FLAT = 0.4
