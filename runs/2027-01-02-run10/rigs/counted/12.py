NAME = "Treadmill VO2peak test with breath-by-breath gas analysis"
SUMMARY = "A participant runs an incline ramp to exhaustion on a treadmill while a metabolic cart measures expired volume with a turbine and O2 and CO2 with calibrated gas analysers. The result is the change in peak oxygen uptake, in ml/kg/min, from the same person's recorded test before an endurance training programme."
STEPS = [
    {"id": "s1", "does": "Switch on the metabolic cart, let the analyser block warm for 40 minutes, and enter the barometric pressure from the room weather station"},
    {"id": "s2", "does": "Calibrate the O2 and CO2 analysers on room air and certified cylinder gas, and measure the sample line delay"},
    {"id": "s3", "does": "Calibrate the flow turbine with strokes of a 3 litre syringe"},
    {"id": "s4", "does": "Screen the participant for recent hard exercise, weigh them, and enter body mass"},
    {"id": "s5", "does": "Fit the mask, sample line and heart rate strap, and check for leaks"},
    {"id": "s6", "does": "Start the belt and run a steady warm-up at 10 km/h and 1 percent grade"},
    {"id": "s7", "does": "Raise the grade by 1 percent each minute until the participant stops, recording gas exchange throughout"},
    {"id": "s8", "does": "Take a fingertip lactate sample and re-read the cylinder gas to check analyser drift"},
    {"id": "s9", "does": "Average the highest 30 seconds, divide by body mass, and read the change from the recorded pre-training value"},
]


def start():
    w = {
        "room_c": 21.0,
        "room_rh_pct": 45.0,
        "pb_mmhg": 752.0,
        "barometer_off_mmhg": 0.0,
        "analyser_block_c": 21.0,
        "room_co2_pct": 0.06,
        "cyl_o2_pct": 16.0,
        "cyl_co2_pct": 5.0,
        "o2_cell_gain": 1.0,
        "o2_cell_zero_pct": 0.0,
        "co2_cell_gain": 1.0,
        "co2_cell_zero_pct": 0.0,
        "dryer_extra_h2o_frac": 0.0,
        "sample_flow_ml_min": 200.0,
        "turbine_pulses_per_l": 100.0,
        "syringe_l": 3.0,
        "syringe_stroke_frac": 1.0,
        "scale_off_kg": 0.0,
        "clothing_kg": 0.5,
        "mass_entry_slip_kg": 0.0,
        "hours_since_hard_exercise": 48.0,
        "mask_leak_frac": 0.0,
        "port_room_air_frac": 0.0,
        "strap_contact_frac": 1.0,
        "belt_kmh": 0.0,
        "belt_speed_err_frac": 0.0,
        "grade_err_pct": 0.0,
        "rail_support_frac": 0.0,
        "early_stop_min": 0.0,
        "turbine_spit_loss_frac": 0.0,
        "line_water_block_frac": 0.0,
        "lactate_meter_err_frac": 0.0,
        "sweat_dilution_frac": 0.0,
        "lactate_late_min": 0.0,
        "baseline_record_err_mlkgmin": 0.0,
        "stray_breath_frac": 0.0,
    }
    d = {
        "block_set_c": 45.0,
        "warmup_min": 40.0,
        "pb_entered_mmhg": 760.0,
        "air_o2_pct": 20.93,
        "air_co2_pct": 0.04,
        "cert_o2_pct": 16.0,
        "cert_co2_pct": 5.0,
        "o2_slope": 1.0,
        "o2_offset": 0.0,
        "co2_slope": 1.0,
        "co2_offset": 0.0,
        "delay_s": 1.5,
        "syringe_nominal_l": 3.0,
        "pulses_per_l": 100.0,
        "clothing_allow_kg": 0.5,
        "mass_kg": 70.0,
        "rest_factor": 1.0,
        "belt_set_kmh": 10.0,
        "warm_grade_pct": 1.0,
        "grade_rate_pct_min": 1.0,
        "ramp_plan_min": 12.0,
        "ramp_done_min": 0.0,
        "ramp_peak_demand": 0.0,
        "lactate_mmol": 0.0,
        "post_o2_pct": 0.0,
        "post_co2_pct": 0.0,
        "baseline_true_mlkgmin": 48.0,
        "baseline_used_mlkgmin": 48.0,
    }
    for k in _RAMP_KEYS:
        d["ramp_" + k] = w[k]
    return w, d


_RAMP_KEYS = [
    "room_c", "room_rh_pct", "pb_mmhg", "analyser_block_c", "room_co2_pct",
    "o2_cell_gain", "o2_cell_zero_pct", "co2_cell_gain", "co2_cell_zero_pct",
    "dryer_extra_h2o_frac", "sample_flow_ml_min", "turbine_pulses_per_l",
    "mask_leak_frac", "port_room_air_frac", "strap_contact_frac",
    "turbine_spit_loss_frac", "line_water_block_frac",
]

OWNS = {
    "s1": ["room_c", "room_rh_pct", "pb_mmhg", "barometer_off_mmhg", "analyser_block_c"],
    "s2": ["room_co2_pct", "cyl_o2_pct", "cyl_co2_pct", "o2_cell_gain", "o2_cell_zero_pct", "co2_cell_gain", "co2_cell_zero_pct", "dryer_extra_h2o_frac", "sample_flow_ml_min"],
    "s3": ["turbine_pulses_per_l", "syringe_l", "syringe_stroke_frac"],
    "s4": ["scale_off_kg", "clothing_kg", "mass_entry_slip_kg", "hours_since_hard_exercise"],
    "s5": ["mask_leak_frac", "port_room_air_frac", "strap_contact_frac"],
    "s6": ["belt_kmh", "belt_speed_err_frac", "grade_err_pct", "rail_support_frac"],
    "s7": ["early_stop_min", "turbine_spit_loss_frac", "line_water_block_frac"],
    "s8": ["lactate_meter_err_frac", "sweat_dilution_frac", "lactate_late_min"],
    "s9": ["baseline_record_err_mlkgmin", "stray_breath_frac"],
}

TYPICAL = {
    "room_c": 1.0,
    "room_rh_pct": 5.0,
    "pb_mmhg": 2.0,
    "barometer_off_mmhg": 1.0,
    "analyser_block_c": 0.3,
    "room_co2_pct": 0.03,
    "cyl_o2_pct": 0.02,
    "cyl_co2_pct": 0.02,
    "o2_cell_gain": 0.003,
    "o2_cell_zero_pct": 0.02,
    "co2_cell_gain": 0.005,
    "co2_cell_zero_pct": 0.02,
    "dryer_extra_h2o_frac": 0.001,
    "sample_flow_ml_min": 2.0,
    "turbine_pulses_per_l": 1.0,
    "syringe_l": 0.015,
    "syringe_stroke_frac": 0.005,
    "scale_off_kg": 0.1,
    "clothing_kg": 0.2,
    "mass_entry_slip_kg": 0.1,
    "hours_since_hard_exercise": 6.0,
    "mask_leak_frac": 0.01,
    "port_room_air_frac": 0.005,
    "strap_contact_frac": 0.05,
    "belt_kmh": 0.1,
    "belt_speed_err_frac": 0.01,
    "grade_err_pct": 0.2,
    "rail_support_frac": 0.01,
    "early_stop_min": 0.5,
    "turbine_spit_loss_frac": 0.01,
    "line_water_block_frac": 0.01,
    "lactate_meter_err_frac": 0.05,
    "sweat_dilution_frac": 0.03,
    "lactate_late_min": 0.5,
    "baseline_record_err_mlkgmin": 0.8,
    "stray_breath_frac": 0.01,
}

DRIFTS = [
    "room_c", "room_rh_pct", "pb_mmhg", "analyser_block_c", "room_co2_pct",
    "o2_cell_gain", "o2_cell_zero_pct", "co2_cell_gain", "co2_cell_zero_pct",
    "dryer_extra_h2o_frac", "sample_flow_ml_min", "turbine_pulses_per_l",
    "mask_leak_frac", "port_room_air_frac", "strap_contact_frac",
    "belt_kmh", "grade_err_pct", "rail_support_frac",
]

LIMITS = {
    "room_c": [5.0, 45.0],
    "room_rh_pct": [0.0, 100.0],
    "pb_mmhg": [500.0, 810.0],
    "barometer_off_mmhg": [-200.0, 200.0],
    "analyser_block_c": [5.0, 70.0],
    "room_co2_pct": [0.03, 5.0],
    "cyl_o2_pct": [0.0, 100.0],
    "cyl_co2_pct": [0.0, 100.0],
    "o2_cell_gain": [0.0, 2.0],
    "o2_cell_zero_pct": [-10.0, 10.0],
    "co2_cell_gain": [0.0, 2.0],
    "co2_cell_zero_pct": [-5.0, 5.0],
    "dryer_extra_h2o_frac": [0.0, 0.06],
    "sample_flow_ml_min": [0.0, 400.0],
    "turbine_pulses_per_l": [0.0, 150.0],
    "syringe_l": [0.0, 3.3],
    "syringe_stroke_frac": [0.0, 1.0],
    "scale_off_kg": [-20.0, 20.0],
    "clothing_kg": [0.0, 10.0],
    "mass_entry_slip_kg": [-69.0, 700.0],
    "hours_since_hard_exercise": [0.0, 1000.0],
    "mask_leak_frac": [0.0, 1.0],
    "port_room_air_frac": [0.0, 1.0],
    "strap_contact_frac": [0.0, 1.0],
    "belt_kmh": [0.0, 25.0],
    "belt_speed_err_frac": [-0.5, 0.5],
    "grade_err_pct": [-10.0, 10.0],
    "rail_support_frac": [0.0, 0.6],
    "early_stop_min": [0.0, 12.0],
    "turbine_spit_loss_frac": [0.0, 1.0],
    "line_water_block_frac": [0.0, 1.0],
    "lactate_meter_err_frac": [-1.0, 1.0],
    "sweat_dilution_frac": [0.0, 1.0],
    "lactate_late_min": [0.0, 60.0],
    "baseline_record_err_mlkgmin": [-40.0, 40.0],
    "stray_breath_frac": [-0.5, 1.0],
}


def _clamp(x, lo, hi):
    return max(lo, min(hi, x))


def _psat(t):
    t = _clamp(t, -20.0, 95.0)
    return 4.58 * math.exp(17.27 * t / (t + 237.3))


def _wet_scale(s):
    pb = max(300.0, s["pb_mmhg"])
    h2o = s["room_rh_pct"] / 100.0 * _psat(s["room_c"]) / pb + s["dryer_extra_h2o_frac"]
    return (1.0 - _clamp(h2o, 0.0, 0.9)) * pb / 760.0


def _o2_signal(pct, s):
    warm = 1.0 - 0.004 * (s["analyser_block_c"] - 45.0)
    return pct * _wet_scale(s) * s["o2_cell_gain"] * warm + s["o2_cell_zero_pct"]


def _co2_signal(pct, s):
    warm = 1.0 - 0.003 * (s["analyser_block_c"] - 45.0)
    return pct * _wet_scale(s) * s["co2_cell_gain"] * warm + s["co2_cell_zero_pct"]


def _o2_reading(pct, s, d):
    return d["o2_slope"] * _o2_signal(pct, s) + d["o2_offset"]


def _co2_reading(pct, s, d):
    return d["co2_slope"] * _co2_signal(pct, s) + d["co2_offset"]


def _two_point(sig_a, sig_b, val_a, val_b):
    gap = sig_a - sig_b
    if abs(gap) < 1e-6:
        return 1.0, 0.0
    slope = (val_a - val_b) / gap
    return slope, val_a - slope * sig_a


def _room_o2(s):
    return max(0.0, 20.93 - (s["room_co2_pct"] - 0.04))


def _line_delay(flow):
    return 60.0 * 5.0 / max(1.0, flow)


def _cart(s, d, vo2_kg, rer, equivalent):
    vo2 = max(1.0, vo2_kg) * 70.0 / 1000.0
    vco2 = vo2 * rer
    ve = vo2 * equivalent * 0.826
    vi = ve + vo2 - vco2
    fio2 = _room_o2(s)
    fico2 = _clamp(s["room_co2_pct"], 0.0, 20.0)
    feo2 = max(0.0, 100.0 * (vi * fio2 / 100.0 - vo2) / ve)
    feco2 = 100.0 * (vi * fico2 / 100.0 + vco2) / ve
    flow = s["sample_flow_ml_min"] * (1.0 - s["line_water_block_frac"])
    misaligned = abs(_line_delay(flow) - d["delay_s"]) / 1.2
    mix = _clamp(s["port_room_air_frac"] + misaligned, 0.0, 1.0)
    o2 = _o2_reading(feo2 * (1.0 - mix) + fio2 * mix, s, d) / 100.0
    co2 = _co2_reading(feco2 * (1.0 - mix) + fico2 * mix, s, d) / 100.0
    gas_c = _clamp(34.0 + 0.25 * (s["room_c"] - 21.0), 0.0, 45.0)
    dry = max(50.0, s["pb_mmhg"] - _psat(gas_c))
    litres = ve * (1.0 - _clamp(s["mask_leak_frac"], 0.0, 1.0)) * 760.0 / dry * (273.15 + gas_c) / 273.15
    pulses = litres * s["turbine_pulses_per_l"] * (1.0 - _clamp(s["turbine_spit_loss_frac"], 0.0, 1.0))
    vol = pulses / max(0.001, d["pulses_per_l"])
    ve_m = vol * max(0.0, d["pb_entered_mmhg"] - _psat(34.0)) / 760.0 * 273.15 / 307.15
    air_o2 = d["air_o2_pct"] / 100.0
    air_co2 = d["air_co2_pct"] / 100.0
    vi_m = ve_m * (1.0 - o2 - co2) / (1.0 - air_o2 - air_co2)
    return {
        "vo2": vi_m * air_o2 - ve_m * o2,
        "vco2": ve_m * co2 - vi_m * air_co2,
        "ve": vol,
        "co2_pct": co2 * 100.0,
    }


def _rer_shown(m):
    return m["vco2"] / m["vo2"] if m["vo2"] > 0.01 else 0.0


def _demand(w, grade):
    v = max(0.0, w["belt_kmh"]) * 1000.0 / 60.0
    cost = 3.5 + 0.2 * v + 0.9 * v * max(0.0, grade) / 100.0
    return cost * (1.0 - _clamp(w["rail_support_frac"], 0.0, 1.0))


def _ramp_state(d):
    return {k: d["ramp_" + k] for k in _RAMP_KEYS}


def _nearness(demand, capacity):
    reached = _clamp(demand / max(1.0, capacity), 0.0, 1.0)
    return _clamp((reached - 0.77) / 0.23, 0.0, 1.0)


def act_s1(w, d):
    gap = d["block_set_c"] - w["room_c"]
    w["analyser_block_c"] = d["block_set_c"] - gap * math.exp(-d["warmup_min"] / 8.0)
    d["pb_entered_mmhg"] = w["pb_mmhg"] + w["barometer_off_mmhg"]


def check_s1(w, d, look):
    look("weather station temperature, C", w["room_c"], 18.0, 24.0)
    look("weather station humidity, percent", w["room_rh_pct"], 25.0, 65.0, stops=False)
    look("barometric pressure entered, mmHg", d["pb_entered_mmhg"], 730.0, 780.0)
    look("analyser block temperature, C", w["analyser_block_c"], 43.5, 46.5)


def act_s2(w, d):
    d["o2_slope"], d["o2_offset"] = _two_point(
        _o2_signal(_room_o2(w), w), _o2_signal(w["cyl_o2_pct"], w),
        d["air_o2_pct"], d["cert_o2_pct"])
    d["co2_slope"], d["co2_offset"] = _two_point(
        _co2_signal(w["cyl_co2_pct"], w), _co2_signal(w["room_co2_pct"], w),
        d["cert_co2_pct"], d["air_co2_pct"])
    d["delay_s"] = _line_delay(w["sample_flow_ml_min"])


def check_s2(w, d, look):
    look("O2 calibration gain factor", d["o2_slope"], 0.9, 1.15)
    look("CO2 calibration gain factor", d["co2_slope"], 0.9, 1.15)
    look("cylinder O2 re-read after calibration, percent", _o2_reading(w["cyl_o2_pct"], w, d), 15.95, 16.05)
    look("cylinder CO2 re-read after calibration, percent", _co2_reading(w["cyl_co2_pct"], w, d), 4.95, 5.05)
    look("sample line delay, s", d["delay_s"], 1.2, 1.8)


def act_s3(w, d):
    pulses = w["turbine_pulses_per_l"] * w["syringe_l"] * w["syringe_stroke_frac"]
    d["pulses_per_l"] = pulses / d["syringe_nominal_l"]


def check_s3(w, d, look):
    pulses = w["turbine_pulses_per_l"] * w["syringe_l"] * w["syringe_stroke_frac"]
    look("turbine calibration factor, pulses per litre", d["pulses_per_l"], 95.0, 105.0)
    look("verification stroke volume, L", pulses / max(0.001, d["pulses_per_l"]), 2.91, 3.09)


def act_s4(w, d):
    shown = 70.0 + w["clothing_kg"] + w["scale_off_kg"]
    d["mass_kg"] = shown - d["clothing_allow_kg"] + w["mass_entry_slip_kg"]
    hours = max(0.0, w["hours_since_hard_exercise"])
    d["rest_factor"] = 1.0 - 0.08 * math.exp(-hours / 12.0)


def check_s4(w, d, look):
    look("body mass entered, against first visit, kg", d["mass_kg"], 67.0, 73.0)
    look("hours since hard exercise, as reported", w["hours_since_hard_exercise"], 24.0, 336.0)


def act_s5(w, d):
    pass


def check_s5(w, d, look):
    rest = _cart(w, d, 3.5, 0.85, 27.0)
    look("air felt escaping with mask outlet blocked, 0 no 1 yes", 1.0 if w["mask_leak_frac"] > 0.05 else 0.0, 0.0, 0.0)
    look("resting heart rate from strap, bpm", 65.0 * _clamp(w["strap_contact_frac"] / 0.6, 0.0, 1.0), 45.0, 100.0)
    look("resting mixed expired CO2, percent", rest["co2_pct"], 3.0, 5.0, stops=False)


def act_s6(w, d):
    w["belt_kmh"] = max(0.0, d["belt_set_kmh"] * (1.0 + w["belt_speed_err_frac"]))


def check_s6(w, d, look):
    m = _cart(w, d, _demand(w, d["warm_grade_pct"] + w["grade_err_pct"]), 0.88, 27.0)
    look("treadmill speed display, km/h", w["belt_kmh"] / max(0.05, 1.0 + w["belt_speed_err_frac"]), 9.8, 10.2)
    look("warm-up oxygen uptake, ml/kg/min", m["vo2"] * 1000.0 / max(1.0, d["mass_kg"]), 33.0, 44.0)
    look("warm-up respiratory exchange ratio", _rer_shown(m), 0.75, 1.0)


def act_s7(w, d):
    d["ramp_done_min"] = max(0.0, d["ramp_plan_min"] - w["early_stop_min"])
    grade = d["warm_grade_pct"] + d["grade_rate_pct_min"] * d["ramp_done_min"] + w["grade_err_pct"]
    d["ramp_peak_demand"] = _demand(w, grade)
    for k in _RAMP_KEYS:
        d["ramp_" + k] = w[k]


def check_s7(w, d, look):
    s = _ramp_state(d)
    demand = d["ramp_peak_demand"]
    near = _nearness(demand, 50.0)
    m = _cart(s, d, min(50.0, demand), 0.88 + 0.27 * near, 27.0 + 5.0 * near)
    pulse = (150.0 + 40.0 * near) * _clamp(s["strap_contact_frac"] / 0.6, 0.0, 1.0)
    look("ramp duration, min", d["ramp_done_min"], 8.0, 14.0)
    look("peak respiratory exchange ratio", _rer_shown(m), 1.05, 1.35)
    look("peak heart rate, bpm", pulse, 172.0, 208.0)
    look("peak ventilation, L/min", m["ve"], 80.0, 160.0, stops=False)


def act_s8(w, d):
    near = _nearness(d["ramp_peak_demand"], 50.0)
    blood = (2.0 + 8.0 * near) * math.exp(-0.03 * max(0.0, w["lactate_late_min"]))
    drop = blood * (1.0 - _clamp(w["sweat_dilution_frac"], 0.0, 1.0))
    d["lactate_mmol"] = max(0.0, drop * (1.0 + w["lactate_meter_err_frac"]))
    d["post_o2_pct"] = _o2_reading(w["cyl_o2_pct"], w, d)
    d["post_co2_pct"] = _co2_reading(w["cyl_co2_pct"], w, d)


def check_s8(w, d, look):
    look("fingertip lactate, mmol/L", d["lactate_mmol"], 7.0, 18.0, stops=False)
    look("cylinder O2 after the test, percent", d["post_o2_pct"], 15.85, 16.15)
    look("cylinder CO2 after the test, percent", d["post_co2_pct"], 4.85, 5.15)


def act_s9(w, d):
    d["baseline_used_mlkgmin"] = d["baseline_true_mlkgmin"] + w["baseline_record_err_mlkgmin"]


def check_s9(w, d, look):
    look("pre-training VO2peak on file, ml/kg/min", d["baseline_used_mlkgmin"], 30.0, 70.0, stops=False)


def result(w, d, effect):
    s = _ramp_state(d)
    heat = 1.0 - _clamp(0.006 * (s["room_c"] - 24.0), 0.0, 0.4)
    capacity = (48.0 + 5.0 * effect) * d["rest_factor"] * heat
    demand = d["ramp_peak_demand"]
    near = _nearness(demand, capacity)
    m = _cart(s, d, min(capacity, demand), 0.88 + 0.27 * near, 27.0 + 5.0 * near)
    peak = m["vo2"] * 1000.0 / max(1.0, d["mass_kg"]) * (1.0 + w["stray_breath_frac"])
    return peak - d["baseline_used_mlkgmin"]


FLAT = 2.5
