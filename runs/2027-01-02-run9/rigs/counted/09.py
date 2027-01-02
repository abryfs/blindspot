NAME = "HeatShockXform"
SUMMARY = "Chemically competent E. coli are thawed on ice, mixed with plasmid DNA, given a 42 C heat shock, recovered in SOC, and spread on selective agar. After overnight growth an imaging colony counter reports the number of transformant colonies on the plate."
STEPS = [{"id": "s1", "does": "Thaw a competent-cell aliquot on crushed ice"}, {"id": "s2", "does": "Add plasmid DNA, mix, incubate on ice"}, {"id": "s3", "does": "Heat shock in the 42 C water bath for 45 s"}, {"id": "s4", "does": "Return the tube to ice to recover"}, {"id": "s5", "does": "Add SOC and outgrow at 37 C with shaking for 1 h"}, {"id": "s6", "does": "Spread 100 ul on a selective agar plate"}, {"id": "s7", "does": "Incubate the plate at 37 C overnight"}, {"id": "s8", "does": "Read the colony count on the imaging counter"}]
def _surv(x, k):
    return 1.0 / (1.0 + (max(0.0, x) / k) ** 2)
def _gauss(x, c, wd):
    return math.exp(-((x - c) / wd) ** 2)
def start():
    w = {
        "cell_viable": 1.0e8, "competency": 2.5e-5, "thaw_warm_c": 0.0, "ice1_c": 2.0,
        "dna_volume_ul": 2.0, "dna_conc": 25.0, "mix_fraction": 1.0, "ice2_c": 2.0,
        "bath_offset_c": 0.0, "bath_c": 42.0, "tube_lag_c": 0.5, "tube_c": 42.0, "shock_seconds": 45.0,
        "ice3_c": 2.0, "ice_recovery_seconds": 120.0, "membrane_reseal": 1.0,
        "soc_volume_ul": 950.0, "outgrow_offset_c": 0.0, "outgrow_c": 37.0, "outgrow_seconds": 3600.0,
        "spread_volume_ul": 100.0, "plate_abx_conc": 50.0, "agar_c": 25.0, "spread_survival": 1.0,
        "plate_incubator_offset_c": 0.0, "plate_incubator_c": 37.0, "plate_incubate_seconds": 64800.0,
        "counter_gain": 1.0, "counter_threshold_offset": 0.0, "counter_background": 0.0,
    }
    d = {
        "set_dna_ul": 2.0, "set_bath_c": 42.0, "set_shock_s": 45.0, "set_soc_ul": 950.0,
        "set_outgrow_c": 37.0, "set_outgrow_s": 3600.0, "set_spread_ul": 100.0,
        "set_plate_c": 37.0, "set_plate_s": 64800.0, "cells_ul": 50.0,
        "thaw_keep": 0.0, "bind": 0.0, "uptake": 0.0, "heat_keep": 0.0, "reseal": 0.0,
        "recovery": 0.0, "total_ul": 0.0, "plate_keep": 0.0, "plate_fraction": 0.0, "plate_growth": 0.0,
    }
    return w, d
OWNS = {
    "s1": ["cell_viable", "competency", "thaw_warm_c", "ice1_c"],
    "s2": ["dna_volume_ul", "dna_conc", "mix_fraction", "ice2_c"],
    "s3": ["bath_offset_c", "bath_c", "tube_lag_c", "tube_c", "shock_seconds"],
    "s4": ["ice3_c", "ice_recovery_seconds", "membrane_reseal"],
    "s5": ["soc_volume_ul", "outgrow_offset_c", "outgrow_c", "outgrow_seconds"],
    "s6": ["spread_volume_ul", "plate_abx_conc", "agar_c", "spread_survival"],
    "s7": ["plate_incubator_offset_c", "plate_incubator_c", "plate_incubate_seconds"],
    "s8": ["counter_gain", "counter_threshold_offset", "counter_background"],
}
TYPICAL = {
    "cell_viable": 5.0e6, "competency": 2.0e-6, "thaw_warm_c": 1.0, "ice1_c": 1.0,
    "dna_volume_ul": 0.2, "dna_conc": 2.0, "mix_fraction": 0.03, "ice2_c": 1.0,
    "bath_offset_c": 0.5, "bath_c": 0.5, "tube_lag_c": 0.3, "tube_c": 0.5, "shock_seconds": 3.0,
    "ice3_c": 1.0, "ice_recovery_seconds": 10.0, "membrane_reseal": 0.03,
    "soc_volume_ul": 20.0, "outgrow_offset_c": 0.3, "outgrow_c": 0.3, "outgrow_seconds": 120.0,
    "spread_volume_ul": 5.0, "plate_abx_conc": 3.0, "agar_c": 1.0, "spread_survival": 0.03,
    "plate_incubator_offset_c": 0.3, "plate_incubator_c": 0.3, "plate_incubate_seconds": 600.0,
    "counter_gain": 0.03, "counter_threshold_offset": 0.5, "counter_background": 1.0,
}
DRIFTS = ["ice1_c", "ice2_c", "ice3_c", "bath_c", "tube_c", "outgrow_c", "agar_c", "plate_incubator_c"]
LIMITS = {
    "cell_viable": [0.0, 1.0e10], "competency": [0.0, 1.0], "thaw_warm_c": [-20.0, 40.0], "ice1_c": [-5.0, 40.0],
    "dna_volume_ul": [0.0, 100.0], "dna_conc": [0.0, 5000.0], "mix_fraction": [0.0, 1.0], "ice2_c": [-5.0, 40.0],
    "bath_offset_c": [-30.0, 30.0], "bath_c": [0.0, 100.0], "tube_lag_c": [0.0, 60.0], "tube_c": [0.0, 100.0], "shock_seconds": [0.0, 3600.0],
    "ice3_c": [-5.0, 40.0], "ice_recovery_seconds": [0.0, 3600.0], "membrane_reseal": [0.0, 1.0],
    "soc_volume_ul": [0.0, 5000.0], "outgrow_offset_c": [-30.0, 30.0], "outgrow_c": [0.0, 80.0], "outgrow_seconds": [0.0, 86400.0],
    "spread_volume_ul": [0.0, 1000.0], "plate_abx_conc": [0.0, 10000.0], "agar_c": [0.0, 100.0], "spread_survival": [0.0, 1.0],
    "plate_incubator_offset_c": [-30.0, 30.0], "plate_incubator_c": [0.0, 80.0], "plate_incubate_seconds": [0.0, 604800.0],
    "counter_gain": [0.0, 5.0], "counter_threshold_offset": [-10.0, 50.0], "counter_background": [0.0, 1000.0],
}
def act_s1(w, d):
    d["thaw_keep"] = _surv(w["thaw_warm_c"], 8.0) * _surv(w["ice1_c"] - 4.0, 6.0)
def check_s1(w, d, look):
    look("ice-bucket thermometer probe, C", w["ice1_c"], 0.0, 6.0, stops=True)
def act_s2(w, d):
    w["dna_volume_ul"] = d["set_dna_ul"]
    d["bind"] = max(0.0, w["mix_fraction"]) * _surv(w["ice2_c"] - 6.0, 6.0)
def check_s2(w, d, look):
    look("nanodrop A260-derived plasmid, ng/ul", w["dna_conc"], 10.0, 100.0, stops=False)
def act_s3(w, d):
    w["bath_c"] = d["set_bath_c"] + w["bath_offset_c"]
    w["shock_seconds"] = d["set_shock_s"]
    w["tube_c"] = w["bath_c"] - max(0.0, w["tube_lag_c"])
    pore = _gauss(w["tube_c"], 42.0, 7.0)
    time_ok = 1.0 - math.exp(-max(0.0, w["shock_seconds"]) / 15.0)
    d["uptake"] = pore * time_ok * d["bind"]
    d["heat_keep"] = _surv(w["tube_c"] - 46.0, 5.0) * _surv(w["shock_seconds"] - 60.0, 60.0)
def check_s3(w, d, look):
    look("independent bath thermometer in water, C", w["bath_c"], 41.0, 43.0, stops=True)
    look("shock stopwatch, s", w["shock_seconds"], 30.0, 60.0, stops=False)
def act_s4(w, d):
    d["reseal"] = max(0.0, w["membrane_reseal"]) * _surv(w["ice3_c"] - 6.0, 6.0) * min(1.0, max(0.0, w["ice_recovery_seconds"]) / 60.0)
def check_s4(w, d, look):
    look("recovery stopwatch, s", w["ice_recovery_seconds"], 60.0, 300.0, stops=False)
def act_s5(w, d):
    w["soc_volume_ul"] = d["set_soc_ul"]
    w["outgrow_c"] = d["set_outgrow_c"] + w["outgrow_offset_c"]
    w["outgrow_seconds"] = d["set_outgrow_s"]
    d["recovery"] = _gauss(w["outgrow_c"], 37.0, 8.0) * min(1.0, max(0.0, w["outgrow_seconds"]) / 3000.0)
    d["total_ul"] = d["cells_ul"] + max(0.0, w["dna_volume_ul"]) + max(0.0, w["soc_volume_ul"])
def check_s5(w, d, look):
    look("shaker-incubator setpoint display, C", w["outgrow_c"] - w["outgrow_offset_c"], 36.0, 38.0, stops=False)
def act_s6(w, d):
    w["spread_volume_ul"] = d["set_spread_ul"]
    spread_keep = max(0.0, w["spread_survival"]) * _surv(w["agar_c"] - 40.0, 8.0)
    d["plate_keep"] = spread_keep * _surv(w["plate_abx_conc"] - 150.0, 60.0)
    d["plate_fraction"] = max(0.0, w["spread_volume_ul"]) / max(1e-9, d["total_ul"])
def check_s6(w, d, look):
    look("IR gun on agar surface, C", w["agar_c"], 18.0, 30.0, stops=False)
def act_s7(w, d):
    w["plate_incubator_c"] = d["set_plate_c"] + w["plate_incubator_offset_c"]
    w["plate_incubate_seconds"] = d["set_plate_s"]
    d["plate_growth"] = _gauss(w["plate_incubator_c"], 37.0, 7.0) * min(1.0, max(0.0, w["plate_incubate_seconds"]) / 43200.0)
def check_s7(w, d, look):
    look("incubator chart-logger probe, C", w["plate_incubator_c"], 35.5, 38.5, stops=False)
def act_s8(w, d):
    pass
def result(w, d, effect):
    base = effect * max(0.0, w["cell_viable"]) * max(0.0, w["competency"])
    dna_amt = max(0.0, w["dna_volume_ul"]) * max(0.0, w["dna_conc"])
    dna_f = 1.0 - math.exp(-dna_amt / 10.0)
    colonies = base * dna_f * d["thaw_keep"] * d["uptake"] * d["heat_keep"] * d["reseal"] * d["recovery"] * d["plate_keep"] * d["plate_fraction"] * d["plate_growth"]
    detect = max(0.0, w["counter_gain"]) * _surv(w["counter_threshold_offset"], 3.0)
    counted = colonies * detect + max(0.0, w["counter_background"])
    return max(0.0, counted)
FLAT = 20.0
