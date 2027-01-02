NAME = "MultiWellPatchClamp"
SUMMARY = "An automated planar patch clamp station fills a multi-well chip, catches and seals a cell on each aperture by suction, breaks into whole-cell, dispenses a test compound, and steps the command voltage while a feedback amplifier records the membrane current. The reported outcome is the peak compound-evoked current, in picoamps, read from the digitised trace."
STEPS = [
    {"id": "s1", "does": "Fill the well with external and internal solution, set bath temperature, and null the electrode offset"},
    {"id": "s2", "does": "Apply the holding potential and record the zero-current electrode offset"},
    {"id": "s3", "does": "Seed cells and apply capture suction to draw one onto the aperture"},
    {"id": "s4", "does": "Apply seal-forming suction and measure the seal resistance"},
    {"id": "s5", "does": "Break in to whole-cell and measure series resistance and membrane capacitance"},
    {"id": "s6", "does": "Dispense the test compound into the well and let it mix"},
    {"id": "s7", "does": "Step the command voltage, record the current trace, and read the peak response"},
]
def start():
    w = {
        "ext_fill_ul": 0.0, "int_fill_ul": 0.0, "electrode_offset_v": 0.0, "temp_c": 20.0,
        "holding_v": 0.0, "amp_offset_i_pa": 0.0, "dac_gain": 1.0,
        "cell_count": 0.0, "capture_suction_mbar": 0.0, "aperture_res_mohm": 0.0,
        "seal_suction_mbar": 0.0, "seal_res_gohm": 0.0, "leak_offset_pa": 0.0,
        "breakin_suction_mbar": 0.0, "series_res_mohm": 0.0, "membrane_cap_pf": 0.0,
        "compound_conc_um": 0.0, "dispense_volume_ul": 0.0, "mix_fraction": 0.0,
        "command_step_v": 0.0, "amp_gain": 1.0, "filter_fraction": 1.0, "adc_gain": 1.0,
    }
    d = {
        "set_ext_ul": 100.0, "set_int_ul": 100.0, "set_temp_c": 25.0,
        "set_holding_v": -0.08, "set_step_v": 0.04,
        "set_cell_count": 5.0, "set_capture_mbar": 70.0,
        "set_seal_mbar": 200.0, "set_breakin_mbar": 300.0,
        "set_compound_um": 10.0, "set_dispense_ul": 50.0,
        "comp_frac": 0.8,
        "stored_seal_gohm": 0.0, "stored_series_mohm": 0.0, "stored_cap_pf": 0.0,
    }
    return w, d
OWNS = {
    "s1": ["ext_fill_ul", "int_fill_ul", "electrode_offset_v", "temp_c"],
    "s2": ["holding_v", "amp_offset_i_pa", "dac_gain"],
    "s3": ["cell_count", "capture_suction_mbar", "aperture_res_mohm"],
    "s4": ["seal_suction_mbar", "seal_res_gohm", "leak_offset_pa"],
    "s5": ["breakin_suction_mbar", "series_res_mohm", "membrane_cap_pf"],
    "s6": ["compound_conc_um", "dispense_volume_ul", "mix_fraction"],
    "s7": ["command_step_v", "amp_gain", "filter_fraction", "adc_gain"],
}
TYPICAL = {
    "ext_fill_ul": 2.0, "int_fill_ul": 2.0, "electrode_offset_v": 0.001, "temp_c": 0.3,
    "holding_v": 0.001, "amp_offset_i_pa": 5.0, "dac_gain": 0.005,
    "cell_count": 1.0, "capture_suction_mbar": 3.0, "aperture_res_mohm": 0.2,
    "seal_suction_mbar": 5.0, "seal_res_gohm": 0.1, "leak_offset_pa": 10.0,
    "breakin_suction_mbar": 5.0, "series_res_mohm": 0.5, "membrane_cap_pf": 1.0,
    "compound_conc_um": 0.2, "dispense_volume_ul": 1.0, "mix_fraction": 0.02,
    "command_step_v": 0.001, "amp_gain": 0.01, "filter_fraction": 0.01, "adc_gain": 0.01,
}
DRIFTS = ["temp_c", "electrode_offset_v", "seal_res_gohm", "series_res_mohm"]
LIMITS = {
    "ext_fill_ul": [0.0, 500.0], "int_fill_ul": [0.0, 500.0],
    "electrode_offset_v": [-0.5, 0.5], "temp_c": [0.0, 60.0],
    "holding_v": [-0.5, 0.5], "amp_offset_i_pa": [-1000.0, 1000.0], "dac_gain": [0.0, 2.0],
    "cell_count": [0.0, 1000.0], "capture_suction_mbar": [0.0, 1000.0], "aperture_res_mohm": [0.0, 1000.0],
    "seal_suction_mbar": [0.0, 1000.0], "seal_res_gohm": [0.0, 1000.0], "leak_offset_pa": [-5000.0, 5000.0],
    "breakin_suction_mbar": [0.0, 1000.0], "series_res_mohm": [0.0, 1000.0], "membrane_cap_pf": [0.0, 500.0],
    "compound_conc_um": [0.0, 10000.0], "dispense_volume_ul": [0.0, 500.0], "mix_fraction": [0.0, 1.0],
    "command_step_v": [-0.5, 0.5], "amp_gain": [0.0, 2.0], "filter_fraction": [0.0, 1.0], "adc_gain": [0.0, 2.0],
}
def _clamp(x, lo, hi):
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x
def _inv(x):
    if x > 1e-9 or x < -1e-9:
        return 1.0 / x
    return 0.0
def act_s1(w, d):
    w["ext_fill_ul"] = d["set_ext_ul"]
    w["int_fill_ul"] = d["set_int_ul"]
    w["temp_c"] = d["set_temp_c"]
    w["electrode_offset_v"] = 0.0
def check_s1(w, d, look):
    look("bath thermistor, C", w["temp_c"], 22.0, 28.0)
    look("well fill optical level, uL", w["ext_fill_ul"], 80.0, 120.0, stops=False)
    look("electrode offset after null, mV", w["electrode_offset_v"] * 1000.0, -5.0, 5.0)
def act_s2(w, d):
    w["dac_gain"] = 1.0
    w["amp_offset_i_pa"] = 0.0
    w["holding_v"] = d["set_holding_v"] * w["dac_gain"]
def check_s2(w, d, look):
    look("zero-current offset, pA", w["amp_offset_i_pa"], -50.0, 50.0, stops=False)
def act_s3(w, d):
    w["cell_count"] = d["set_cell_count"]
    w["capture_suction_mbar"] = d["set_capture_mbar"]
    w["aperture_res_mohm"] = 2.0
def check_s3(w, d, look):
    look("open aperture resistance, MOhm", w["aperture_res_mohm"], 1.0, 4.0)
def act_s4(w, d):
    w["seal_suction_mbar"] = d["set_seal_mbar"]
    w["seal_res_gohm"] = 1.5
    w["leak_offset_pa"] = 0.0
    d["stored_seal_gohm"] = w["seal_res_gohm"]
def check_s4(w, d, look):
    look("seal resistance, GOhm", w["seal_res_gohm"], 0.5, 1000.0)
def act_s5(w, d):
    w["breakin_suction_mbar"] = d["set_breakin_mbar"]
    w["series_res_mohm"] = 8.0
    w["membrane_cap_pf"] = 15.0
    d["stored_series_mohm"] = w["series_res_mohm"]
    d["stored_cap_pf"] = w["membrane_cap_pf"]
def check_s5(w, d, look):
    look("series resistance, MOhm", w["series_res_mohm"], 2.0, 15.0)
    look("membrane capacitance, pF", w["membrane_cap_pf"], 5.0, 40.0)
def act_s6(w, d):
    w["compound_conc_um"] = d["set_compound_um"]
    w["dispense_volume_ul"] = d["set_dispense_ul"]
    w["mix_fraction"] = 1.0
def check_s6(w, d, look):
    look("compound dispense, uL", w["dispense_volume_ul"], 40.0, 60.0, stops=False)
def act_s7(w, d):
    w["command_step_v"] = d["set_step_v"] * w["dac_gain"]
    w["amp_gain"] = 1.0
    w["filter_fraction"] = 1.0
    w["adc_gain"] = 1.0
def check_s7(w, d, look):
    look("seal during recording, GOhm", w["seal_res_gohm"], 0.5, 1000.0)
def result(w, d, effect):
    vm = w["command_step_v"] - w["electrode_offset_v"]
    conc = max(0.0, w["compound_conc_um"]) * _clamp(w["mix_fraction"], 0.0, 1.0)
    ec50 = 1.0
    dose = conc / (conc + ec50)
    exp = _clamp((w["temp_c"] - 25.0) / 10.0, -10.0, 10.0)
    temp_factor = 2.0 ** exp
    g = 50e-9 * _clamp(effect, 0.0, 1.0) * dose * temp_factor
    rs_eff = (w["series_res_mohm"] - d["comp_frac"] * d["stored_series_mohm"]) * 1e6
    denom = 1.0 + g * rs_eff
    if -1e-12 < denom < 1e-12:
        denom = 1e-12
    i_channel_pa = (g * vm / denom) * 1e12
    capture = _clamp(w["cell_count"] / 3.0, 0.0, 1.0) * _clamp(w["capture_suction_mbar"] / 50.0, 0.0, 1.0)
    access = _clamp(w["breakin_suction_mbar"] / 100.0, 0.0, 1.0)
    denom_sq = w["seal_res_gohm"] + 0.5
    seal_quality = w["seal_res_gohm"] / denom_sq if denom_sq > 1e-9 else 0.0
    seal_quality = _clamp(seal_quality, 0.0, 1.0)
    gate = capture * access * seal_quality
    residual_leak = vm * (_inv(w["seal_res_gohm"]) - _inv(d["stored_seal_gohm"])) * 1000.0
    raw = i_channel_pa * gate + residual_leak + w["amp_offset_i_pa"] + w["leak_offset_pa"]
    measured = raw * w["amp_gain"] * _clamp(w["filter_fraction"], 0.0, 1.0) * w["adc_gain"]
    return measured
FLAT = 400.0
