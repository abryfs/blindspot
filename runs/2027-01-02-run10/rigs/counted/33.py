NAME = "Langendorff heart rig"
SUMMARY = "An excised rodent heart is cannulated by the aorta and perfused backwards with warm, oxygenated Krebs-Henseleit buffer held at a set pressure, with a fluid-filled balloon in the left ventricle. After a drug infusion and a timed global ischemia, the recorder reports the left ventricular developed pressure recovered on reperfusion, in mmHg."
STEPS = [
    {"id": "s1", "does": "Warm and oxygenate the Krebs-Henseleit buffer to 37 C"},
    {"id": "s2", "does": "Zero and span-calibrate the left-ventricular pressure transducer against a reference"},
    {"id": "s3", "does": "Cannulate the aorta and start retrograde perfusion at the set pressure"},
    {"id": "s4", "does": "Insert and inflate the left-ventricular balloon to the set volume"},
    {"id": "s5", "does": "Stabilize and measure coronary flow by timed collection"},
    {"id": "s6", "does": "Infuse the treatment drug into the perfusion line"},
    {"id": "s7", "does": "Clamp inflow for the set global ischemia, then reperfuse"},
    {"id": "s8", "does": "Record the left-ventricular developed pressure at reperfusion"},
]
def start():
    w = {
        "buffer_temp_c": 20.0,
        "heater_offset_c": 0.0,
        "o2_partial_kpa": 0.0,
        "o2_electrode_offset_kpa": 0.0,
        "transducer_zero_mmHg": 0.0,
        "transducer_gain": 1.0,
        "calib_ref_mmHg": 100.0,
        "perfusion_pressure_mmHg": 0.0,
        "pump_offset_mmHg": 0.0,
        "cannula_leak_frac": 0.0,
        "balloon_volume_ul": 0.0,
        "syringe_offset_ul": 0.0,
        "balloon_seat_frac": 1.0,
        "coronary_flow_mlmin": 0.0,
        "flow_timer_offset_s": 0.0,
        "collect_offset_ml": 0.0,
        "heart_temp_c": 20.0,
        "drug_conc_um": 0.0,
        "infusion_pump_offset_frac": 0.0,
        "stock_conc_offset_um": 0.0,
        "ischemia_min": 0.0,
        "timer_offset_min": 0.0,
        "reoxy_frac": 1.0,
        "amp_gain": 1.0,
        "adc_zero_mmHg": 0.0,
        "recorder_offset_mmHg": 0.0,
    }
    d = {
        "set_temp_c": 37.0,
        "set_o2_kpa": 95.0,
        "set_perfusion_mmHg": 70.0,
        "set_balloon_ul": 80.0,
        "set_drug_um": 10.0,
        "stock_conc_um": 10.0,
        "set_ischemia_min": 30.0,
        "set_reperfusion_min": 30.0,
        "collect_time_s": 60.0,
        "stored_zero_mmHg": 0.0,
        "stored_scale": 1.0,
        "meas_flow_mlmin": 0.0,
        "recovery_untreated": 0.0,
        "recovery_treated": 0.0,
    }
    return w, d
OWNS = {
    "s1": ["buffer_temp_c", "heater_offset_c", "o2_partial_kpa", "o2_electrode_offset_kpa"],
    "s2": ["transducer_zero_mmHg", "transducer_gain", "calib_ref_mmHg"],
    "s3": ["perfusion_pressure_mmHg", "pump_offset_mmHg", "cannula_leak_frac"],
    "s4": ["balloon_volume_ul", "syringe_offset_ul", "balloon_seat_frac"],
    "s5": ["coronary_flow_mlmin", "flow_timer_offset_s", "collect_offset_ml", "heart_temp_c"],
    "s6": ["drug_conc_um", "infusion_pump_offset_frac", "stock_conc_offset_um"],
    "s7": ["ischemia_min", "timer_offset_min", "reoxy_frac"],
    "s8": ["amp_gain", "adc_zero_mmHg", "recorder_offset_mmHg"],
}
TYPICAL = {
    "buffer_temp_c": 0.2,
    "heater_offset_c": 0.3,
    "o2_partial_kpa": 3.0,
    "o2_electrode_offset_kpa": 2.0,
    "transducer_zero_mmHg": 0.5,
    "transducer_gain": 0.02,
    "calib_ref_mmHg": 1.0,
    "perfusion_pressure_mmHg": 1.5,
    "pump_offset_mmHg": 1.0,
    "cannula_leak_frac": 0.02,
    "balloon_volume_ul": 3.0,
    "syringe_offset_ul": 2.0,
    "balloon_seat_frac": 0.02,
    "coronary_flow_mlmin": 0.5,
    "flow_timer_offset_s": 1.0,
    "collect_offset_ml": 0.3,
    "heart_temp_c": 0.2,
    "drug_conc_um": 0.3,
    "infusion_pump_offset_frac": 0.03,
    "stock_conc_offset_um": 0.3,
    "ischemia_min": 0.5,
    "timer_offset_min": 0.3,
    "reoxy_frac": 0.02,
    "amp_gain": 0.02,
    "adc_zero_mmHg": 1.0,
    "recorder_offset_mmHg": 0.5,
}
DRIFTS = ["buffer_temp_c", "o2_partial_kpa", "perfusion_pressure_mmHg", "heart_temp_c"]
LIMITS = {
    "buffer_temp_c": [0.0, 100.0],
    "heater_offset_c": [-20.0, 20.0],
    "o2_partial_kpa": [0.0, 150.0],
    "o2_electrode_offset_kpa": [-50.0, 50.0],
    "transducer_zero_mmHg": [-100.0, 100.0],
    "transducer_gain": [0.0, 5.0],
    "calib_ref_mmHg": [0.0, 400.0],
    "perfusion_pressure_mmHg": [0.0, 300.0],
    "pump_offset_mmHg": [-100.0, 100.0],
    "cannula_leak_frac": [0.0, 1.0],
    "balloon_volume_ul": [0.0, 1000.0],
    "syringe_offset_ul": [-200.0, 200.0],
    "balloon_seat_frac": [0.0, 1.0],
    "coronary_flow_mlmin": [0.0, 60.0],
    "flow_timer_offset_s": [-60.0, 60.0],
    "collect_offset_ml": [-10.0, 10.0],
    "heart_temp_c": [0.0, 100.0],
    "drug_conc_um": [0.0, 1000.0],
    "infusion_pump_offset_frac": [-1.0, 5.0],
    "stock_conc_offset_um": [-10.0, 100.0],
    "ischemia_min": [0.0, 600.0],
    "timer_offset_min": [-30.0, 600.0],
    "reoxy_frac": [0.0, 1.0],
    "amp_gain": [0.0, 5.0],
    "adc_zero_mmHg": [-200.0, 200.0],
    "recorder_offset_mmHg": [-50.0, 50.0],
}
def _clamp(x, lo, hi):
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x
def act_s1(w, d):
    w["buffer_temp_c"] = d["set_temp_c"] + w["heater_offset_c"]
    w["o2_partial_kpa"] = d["set_o2_kpa"]
def check_s1(w, d, look):
    look("bath thermometer, C", w["buffer_temp_c"], 36.5, 37.5)
    look("dissolved O2 electrode, kPa", w["o2_partial_kpa"] + w["o2_electrode_offset_kpa"], 80.0, 110.0, stops=False)
def act_s2(w, d):
    raw_zero = w["transducer_zero_mmHg"]
    raw_ref = w["calib_ref_mmHg"] * w["transducer_gain"] + w["transducer_zero_mmHg"]
    span = raw_ref - raw_zero
    d["stored_zero_mmHg"] = raw_zero
    if abs(span) > 1e-9:
        d["stored_scale"] = w["calib_ref_mmHg"] / span
    else:
        d["stored_scale"] = 0.0
def check_s2(w, d, look):
    look("reference read-back before scaling, mmHg", w["calib_ref_mmHg"] * w["transducer_gain"] + w["transducer_zero_mmHg"], 95.0, 105.0, stops=False)
def act_s3(w, d):
    w["perfusion_pressure_mmHg"] = d["set_perfusion_mmHg"] + w["pump_offset_mmHg"]
def check_s3(w, d, look):
    look("aortic line pressure gauge, mmHg", w["perfusion_pressure_mmHg"], 65.0, 75.0)
def act_s4(w, d):
    w["balloon_volume_ul"] = d["set_balloon_ul"] + w["syringe_offset_ul"]
def check_s4(w, d, look):
    look("balloon syringe graduation, uL", w["balloon_volume_ul"], 70.0, 90.0, stops=False)
def act_s5(w, d):
    eff_perf = w["perfusion_pressure_mmHg"] * (1.0 - _clamp(w["cannula_leak_frac"], 0.0, 1.0))
    if eff_perf < 0.0:
        eff_perf = 0.0
    w["coronary_flow_mlmin"] = eff_perf * 0.2
    w["heart_temp_c"] = w["buffer_temp_c"]
    collected = w["coronary_flow_mlmin"] * (d["collect_time_s"] / 60.0) + w["collect_offset_ml"]
    meas_time = (d["collect_time_s"] + w["flow_timer_offset_s"]) / 60.0
    if abs(meas_time) > 1e-9:
        d["meas_flow_mlmin"] = collected / meas_time
    else:
        d["meas_flow_mlmin"] = 0.0
def check_s5(w, d, look):
    look("coronary flow, timed collection, mL/min", d["meas_flow_mlmin"], 8.0, 20.0)
    look("myocardial thermocouple, C", w["heart_temp_c"], 36.5, 37.5, stops=False)
def act_s6(w, d):
    true_stock = d["stock_conc_um"] + w["stock_conc_offset_um"]
    if true_stock < 0.0:
        true_stock = 0.0
    if abs(d["stock_conc_um"]) > 1e-9:
        ratio = true_stock / d["stock_conc_um"]
    else:
        ratio = 0.0
    w["drug_conc_um"] = d["set_drug_um"] * ratio * (1.0 + w["infusion_pump_offset_frac"])
    if w["drug_conc_um"] < 0.0:
        w["drug_conc_um"] = 0.0
def act_s7(w, d):
    w["ischemia_min"] = d["set_ischemia_min"] + w["timer_offset_min"]
    if w["ischemia_min"] < 0.0:
        w["ischemia_min"] = 0.0
    ro = _clamp(w["reoxy_frac"], 0.0, 1.0)
    d["recovery_untreated"] = _clamp(ro * (1.0 - w["ischemia_min"] / 40.0), 0.0, 1.0)
    d["recovery_treated"] = _clamp(ro * (1.0 - w["ischemia_min"] / 120.0), 0.0, 1.0)
def act_s8(w, d):
    pass
def result(w, d, effect):
    p_max = 140.0
    temp_factor = _clamp(1.0 - abs(w["heart_temp_c"] - 37.0) / 10.0, 0.0, 1.0)
    o2_factor = _clamp(w["o2_partial_kpa"] / 60.0, 0.0, 1.0)
    flow_factor = _clamp(w["coronary_flow_mlmin"] / 10.0, 0.0, 1.0)
    preload = _clamp(w["balloon_volume_ul"] / 60.0, 0.0, 1.0) * _clamp(w["balloon_seat_frac"], 0.0, 1.0)
    setd = d["set_drug_um"]
    if setd > 1e-9:
        drug_frac = _clamp(w["drug_conc_um"] / setd, 0.0, 1.0)
    else:
        drug_frac = 0.0
    benefit = _clamp(effect, 0.0, 1.0) * drug_frac
    recovery = d["recovery_untreated"] + benefit * (d["recovery_treated"] - d["recovery_untreated"])
    recovery = _clamp(recovery, 0.0, 1.0)
    p_true = p_max * temp_factor * o2_factor * flow_factor * preload * recovery
    raw = p_true * w["transducer_gain"] + w["transducer_zero_mmHg"]
    reported = (raw - d["stored_zero_mmHg"]) * d["stored_scale"]
    final = reported * w["amp_gain"] + w["adc_zero_mmHg"] + w["recorder_offset_mmHg"]
    return final
FLAT = 50.0
