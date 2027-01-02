NAME = "Sealed-plate O2 consumption rig"
SUMMARY = "Cells are seeded in a microplate well, an oxygen-sensitive phosphorescent probe is added, and the well is sealed under mineral oil so room air cannot get back in. As the cells respire the dissolved oxygen falls and the probe glows brighter; a plate reader takes a baseline read, then a read after a timed incubation, and reports the oxygen consumption rate as the rise in phosphorescence per minute."
STEPS = [
    {"id": "s1", "does": "Seed the counted cell suspension into the well"},
    {"id": "s2", "does": "Dispense the oxygen-sensitive phosphorescent probe"},
    {"id": "s3", "does": "Seal the well surface under mineral oil"},
    {"id": "s4", "does": "Warm the plate in the reader to 37 C and let it equilibrate"},
    {"id": "s5", "does": "Take the baseline phosphorescence read"},
    {"id": "s6", "does": "Incubate sealed for 180 min while the logger runs"},
    {"id": "s7", "does": "Take the endpoint read and report the oxygen consumption rate"},
]
def start():
    w = {
        "cells_per_well": 20000.0,
        "seed_pipette_off_ul": 0.0,
        "media_depth_mm": 3.0,
        "probe_vol_ul": 10.0,
        "probe_conc": 1.0,
        "probe_pipette_off_ul": 0.0,
        "oil_vol_ul": 100.0,
        "seal_gap_frac": 0.0,
        "oil_pipette_off_ul": 0.0,
        "plate_c": 20.0,
        "thermostat_off_c": 0.0,
        "temp_gradient_c": 0.0,
        "reader_gain": 1.0,
        "lamp_intensity": 1.0,
        "dark_offset": 0.0,
        "elapsed_min": 0.0,
        "o2_start_frac": 1.0,
        "photobleach_frac": 0.0,
        "refocus_off": 0.0,
        "stray_light": 0.0,
        "endpoint_gain_drift": 1.0,
    }
    d = {
        "set_cells": 20000.0,
        "set_seed_ul": 100.0,
        "set_media_mm": 3.0,
        "set_probe_ul": 10.0,
        "set_oil_ul": 100.0,
        "set_plate_c": 37.0,
        "set_incubation_min": 180.0,
        "sig_baseline": 0.0,
        "run_mult": 0.0,
        "elapsed_stored": 0.0,
        "end_gain": 0.0,
        "end_lamp": 0.0,
        "end_dark": 0.0,
        "end_stray": 0.0,
        "end_focus": 0.0,
        "end_probe": 0.0,
        "end_bleach": 0.0,
    }
    return w, d
OWNS = {
    "s1": ["cells_per_well", "seed_pipette_off_ul", "media_depth_mm"],
    "s2": ["probe_vol_ul", "probe_conc", "probe_pipette_off_ul"],
    "s3": ["oil_vol_ul", "seal_gap_frac", "oil_pipette_off_ul"],
    "s4": ["plate_c", "thermostat_off_c", "temp_gradient_c"],
    "s5": ["reader_gain", "lamp_intensity", "dark_offset"],
    "s6": ["elapsed_min", "o2_start_frac", "photobleach_frac"],
    "s7": ["refocus_off", "stray_light", "endpoint_gain_drift"],
}
TYPICAL = {
    "cells_per_well": 500.0,
    "seed_pipette_off_ul": 1.0,
    "media_depth_mm": 0.2,
    "probe_vol_ul": 0.3,
    "probe_conc": 0.02,
    "probe_pipette_off_ul": 0.3,
    "oil_vol_ul": 3.0,
    "seal_gap_frac": 0.01,
    "oil_pipette_off_ul": 2.0,
    "plate_c": 0.3,
    "thermostat_off_c": 0.2,
    "temp_gradient_c": 0.2,
    "reader_gain": 0.02,
    "lamp_intensity": 0.02,
    "dark_offset": 0.02,
    "elapsed_min": 1.0,
    "o2_start_frac": 0.01,
    "photobleach_frac": 0.01,
    "refocus_off": 0.02,
    "stray_light": 0.02,
    "endpoint_gain_drift": 0.02,
}
DRIFTS = ["plate_c", "photobleach_frac"]
LIMITS = {
    "cells_per_well": [0.0, 1.0e7],
    "seed_pipette_off_ul": [-50.0, 50.0],
    "media_depth_mm": [0.0, 20.0],
    "probe_vol_ul": [0.0, 1000.0],
    "probe_conc": [0.0, 100.0],
    "probe_pipette_off_ul": [-50.0, 50.0],
    "oil_vol_ul": [0.0, 1000.0],
    "seal_gap_frac": [0.0, 1.0],
    "oil_pipette_off_ul": [-50.0, 50.0],
    "plate_c": [4.0, 50.0],
    "thermostat_off_c": [-20.0, 20.0],
    "temp_gradient_c": [-10.0, 10.0],
    "reader_gain": [0.0, 10.0],
    "lamp_intensity": [0.0, 5.0],
    "dark_offset": [-5.0, 50.0],
    "elapsed_min": [0.0, 1440.0],
    "o2_start_frac": [0.0, 1.0],
    "photobleach_frac": [0.0, 1.0],
    "refocus_off": [-10.0, 10.0],
    "stray_light": [0.0, 50.0],
    "endpoint_gain_drift": [0.0, 10.0],
}
def _phos(probe_amount, gain, lamp, dark, stray, focus, o2):
    denom = 1.0 + 3.0 * o2
    if denom <= 1.0e-9:
        denom = 1.0e-9
    return dark + stray + gain * lamp * focus * (max(0.0, probe_amount) / denom)
def act_s1(w, d):
    base = d["set_seed_ul"]
    if base <= 1.0e-9:
        frac = 1.0
    else:
        frac = (base + w["seed_pipette_off_ul"]) / base
    w["cells_per_well"] = d["set_cells"] * frac
    w["media_depth_mm"] = d["set_media_mm"]
def check_s1(w, d, look):
    look("coulter counter cells per well", w["cells_per_well"], 12000.0, 28000.0, stops=False)
def act_s2(w, d):
    w["probe_vol_ul"] = d["set_probe_ul"] + w["probe_pipette_off_ul"]
def check_s2(w, d, look):
    look("pipette dispensed probe volume, ul", w["probe_vol_ul"], 8.0, 12.0, stops=False)
def act_s3(w, d):
    w["oil_vol_ul"] = d["set_oil_ul"] + w["oil_pipette_off_ul"]
def check_s3(w, d, look):
    look("overlay oil volume, ul", w["oil_vol_ul"], 80.0, 120.0)
def act_s4(w, d):
    w["plate_c"] = d["set_plate_c"] + w["thermostat_off_c"]
def check_s4(w, d, look):
    look("reader block temperature, C", w["plate_c"], 36.0, 38.0)
def act_s5(w, d):
    pa = w["probe_conc"] * w["probe_vol_ul"]
    d["sig_baseline"] = _phos(pa, w["reader_gain"], w["lamp_intensity"], w["dark_offset"], 0.0, 1.0, 1.0)
def check_s5(w, d, look):
    pa = w["probe_conc"] * w["probe_vol_ul"]
    sig = _phos(pa, w["reader_gain"], w["lamp_intensity"], w["dark_offset"], 0.0, 1.0, 1.0)
    look("baseline phosphorescence, counts", sig, 1.5, 3.5, stops=False)
def act_s6(w, d):
    w["elapsed_min"] = d["set_incubation_min"]
    w["o2_start_frac"] = 1.0
    well_c = w["plate_c"] + w["temp_gradient_c"]
    tf = math.exp(-((well_c - 37.0) / 10.0) ** 2)
    oil_cov = min(1.0, max(0.0, w["oil_vol_ul"] / 100.0))
    md = w["media_depth_mm"]
    if md <= 1.0e-6:
        back = (1.0 - oil_cov) * 3.0e6
    else:
        back = (1.0 - oil_cov) * (3.0 / md)
    leak = min(1.0, max(0.0, w["seal_gap_frac"] + back))
    seal = 1.0 - leak
    cells_factor = max(0.0, w["cells_per_well"]) / 20000.0
    time_factor = w["elapsed_min"] / 180.0
    d["run_mult"] = seal * tf * cells_factor * time_factor
    d["elapsed_stored"] = w["elapsed_min"]
def check_s6(w, d, look):
    look("logged well temperature during incubation, C", w["plate_c"], 36.0, 38.0, stops=False)
def act_s7(w, d):
    d["end_gain"] = w["reader_gain"] * w["endpoint_gain_drift"]
    d["end_lamp"] = w["lamp_intensity"]
    d["end_dark"] = w["dark_offset"]
    d["end_stray"] = w["stray_light"]
    ro = w["refocus_off"]
    d["end_focus"] = 1.0 / (1.0 + ro * ro)
    d["end_probe"] = max(0.0, w["probe_conc"] * w["probe_vol_ul"])
    d["end_bleach"] = min(1.0, max(0.0, w["photobleach_frac"]))
def check_s7(w, d, look):
    look("endpoint well temperature, C", w["plate_c"], 36.0, 38.0)
def result(w, d, effect):
    drop = min(1.0, max(0.0, effect * d["run_mult"]))
    o2_end = max(0.0, min(1.0, 1.0 - drop))
    pa = d["end_probe"] * (1.0 - d["end_bleach"])
    sig_end = _phos(pa, d["end_gain"], d["end_lamp"], d["end_dark"], d["end_stray"], d["end_focus"], o2_end)
    base = d["sig_baseline"]
    t = d["elapsed_stored"]
    if t <= 1.0e-9:
        return 0.0
    return (sig_end - base) / t * 100.0
FLAT = 1.0
