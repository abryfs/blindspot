NAME = "Thermogravimetric analysis of a stabilised polymer"
SUMMARY = "A few milligrams of polystyrene powder containing a stabiliser are dried and then heated at 10 C/min under nitrogen on a thermobalance. The software finds the temperature at which 5 percent of the dry mass has been lost. The result is the shift of that temperature, in C, from the stored run of the untreated polymer."
STEPS = [
    {"id": "s1", "does": "Verify the thermobalance with a nickel Curie point run and a 100 mg check weight"},
    {"id": "s2", "does": "Open the nitrogen cylinder and set the purge flow to 100 ml/min"},
    {"id": "s3", "does": "Hang the flame-cleaned platinum pan, let the balance settle and tare it"},
    {"id": "s4", "does": "Load about 10 mg of the treated polymer powder and read its mass"},
    {"id": "s5", "does": "Close the furnace, purge for 10 minutes, dry at 110 C for 20 minutes and store the dry mass"},
    {"id": "s6", "does": "Heat at 10 C/min to 600 C under nitrogen while recording mass and temperature"},
    {"id": "s7", "does": "Read the 5 percent mass loss temperature from the curve and subtract that of the stored untreated run"},
]


def start():
    w = {
        "tc_off_c": 0.0,
        "tc_gap_mm": 2.0,
        "curie_std_err_c": 0.0,
        "balance_gain": 1.0,
        "checkweight_err_mg": 0.0,
        "mfc_gain": 1.0,
        "cylinder_bar": 120.0,
        "n2_o2_pct": 0.001,
        "seal_leak_ml_min": 0.05,
        "pan_mg": 200.0,
        "pan_residue_mg": 0.0,
        "hang_drag_frac": 0.0,
        "balance_zero_mg": 0.0,
        "sample_mg": 0.0,
        "moisture_mg": 0.05,
        "static_mg": 0.0,
        "treated_frac": 1.0,
        "furnace_c": 25.0,
        "heater_frac": 1.0,
        "hold_timer_off_min": 0.0,
        "furnace_o2_pct": 20.9,
        "rate_scale": 1.0,
        "buoyancy_mg": 0.02,
        "vibration_mg": 0.005,
        "ref_err_c": 0.0,
        "cursor_off_pct": 0.0,
        "smoothing_shift_c": 0.0,
    }
    d = {
        "curie_nominal_c": 358.2,
        "checkweight_mg": 100.0,
        "set_flow_ml_min": 100.0,
        "set_load_mg": 10.0,
        "set_purge_min": 10.0,
        "set_hold_c": 110.0,
        "set_hold_min": 20.0,
        "set_rate_c_min": 10.0,
        "set_end_c": 600.0,
        "set_loss_pct": 5.0,
        "ref_t5_c": 393.0,
        "tare_mg": 0.0,
        "loaded_mg": 0.0,
        "dry_mg": 0.0,
        "held_c": 25.0,
        "held_min": 0.0,
        "held_span": 1.0,
        "run_start_c": 110.0,
        "run_end_c": 110.0,
        "run_rate": 10.0,
        "run_tc_off_c": 0.0,
        "run_lag_c": 0.0,
        "run_o2_pct": 0.0,
        "run_span": 1.0,
        "run_zero_mg": 0.0,
        "run_pan_mg": 0.0,
        "run_residue_mg": 0.0,
        "run_sample_mg": 0.0,
        "run_water_mg": 0.0,
        "run_static_mg": 0.0,
        "run_buoyancy_mg": 0.0,
        "run_noise_mg": 0.0,
        "run_treated_frac": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["tc_off_c", "tc_gap_mm", "curie_std_err_c", "balance_gain", "checkweight_err_mg"],
    "s2": ["mfc_gain", "cylinder_bar", "n2_o2_pct", "seal_leak_ml_min"],
    "s3": ["pan_mg", "pan_residue_mg", "hang_drag_frac", "balance_zero_mg"],
    "s4": ["sample_mg", "moisture_mg", "static_mg", "treated_frac"],
    "s5": ["furnace_c", "heater_frac", "hold_timer_off_min", "furnace_o2_pct"],
    "s6": ["rate_scale", "buoyancy_mg", "vibration_mg"],
    "s7": ["ref_err_c", "cursor_off_pct", "smoothing_shift_c"],
}

TYPICAL = {
    "tc_off_c": 1.0,
    "tc_gap_mm": 0.5,
    "curie_std_err_c": 0.5,
    "balance_gain": 0.0001,
    "checkweight_err_mg": 0.01,
    "mfc_gain": 0.02,
    "cylinder_bar": 10.0,
    "n2_o2_pct": 0.0005,
    "seal_leak_ml_min": 0.03,
    "pan_mg": 1.0,
    "pan_residue_mg": 0.01,
    "hang_drag_frac": 0.00005,
    "balance_zero_mg": 0.01,
    "sample_mg": 0.5,
    "moisture_mg": 0.02,
    "static_mg": 0.01,
    "treated_frac": 0.02,
    "furnace_c": 1.0,
    "heater_frac": 0.03,
    "hold_timer_off_min": 0.1,
    "furnace_o2_pct": 0.01,
    "rate_scale": 0.005,
    "buoyancy_mg": 0.01,
    "vibration_mg": 0.003,
    "ref_err_c": 1.0,
    "cursor_off_pct": 0.1,
    "smoothing_shift_c": 0.3,
}

DRIFTS = [
    "tc_off_c",
    "tc_gap_mm",
    "balance_gain",
    "mfc_gain",
    "cylinder_bar",
    "seal_leak_ml_min",
    "hang_drag_frac",
    "balance_zero_mg",
    "static_mg",
    "furnace_c",
    "heater_frac",
]

LIMITS = {
    "tc_off_c": [-300.0, 300.0],
    "tc_gap_mm": [0.0, 20.0],
    "curie_std_err_c": [-50.0, 50.0],
    "balance_gain": [0.0, 2.0],
    "checkweight_err_mg": [-100.0, 100.0],
    "mfc_gain": [0.0, 3.0],
    "cylinder_bar": [0.0, 230.0],
    "n2_o2_pct": [0.0, 100.0],
    "seal_leak_ml_min": [0.0, 200.0],
    "pan_mg": [0.0, 1000.0],
    "pan_residue_mg": [0.0, 50.0],
    "hang_drag_frac": [0.0, 1.0],
    "balance_zero_mg": [-50.0, 50.0],
    "sample_mg": [0.0, 100.0],
    "moisture_mg": [0.0, 20.0],
    "static_mg": [-5.0, 5.0],
    "treated_frac": [0.0, 1.0],
    "furnace_c": [10.0, 1100.0],
    "heater_frac": [0.0, 1.0],
    "hold_timer_off_min": [-20.0, 600.0],
    "furnace_o2_pct": [0.0, 100.0],
    "rate_scale": [0.0, 5.0],
    "buoyancy_mg": [-1.0, 1.0],
    "vibration_mg": [0.0, 10.0],
    "ref_err_c": [-200.0, 200.0],
    "cursor_off_pct": [-5.0, 95.0],
    "smoothing_shift_c": [-50.0, 50.0],
}

FLAT = 12.0


def _clip(x, low, high):
    return max(low, min(high, x))


def _flow(w, d):
    supply = _clip(w["cylinder_bar"] / 3.0, 0.0, 1.0)
    return _clip(d["set_flow_ml_min"] * w["mfc_gain"] * supply, 0.0, 1000.0)


def _mfc_display(w, d):
    if w["mfc_gain"] <= 1e-6:
        return 0.0
    return _flow(w, d) / w["mfc_gain"]


def _oxygen_after(w, d, before, minutes):
    flow = _flow(w, d)
    air = _clip(w["seal_leak_ml_min"], 0.0, 1000.0) + 2.0 * max(0.0, 1.0 - flow / 20.0)
    total = flow + air
    if total <= 1e-9:
        return _clip(before, 0.0, 100.0)
    steady = (flow * w["n2_o2_pct"] + air * 20.9) / total
    left = math.exp(-_clip(total * max(0.0, minutes) / 150.0, 0.0, 500.0))
    return _clip(steady + (before - steady) * left, 0.0, 100.0)


def _span(w):
    return w["balance_gain"] * (1.0 - _clip(w["hang_drag_frac"], 0.0, 1.0))


def _balance(w, load_mg):
    return _span(w) * load_mg + w["balance_zero_mg"]


def _pan_load(w):
    return w["pan_mg"] + w["pan_residue_mg"] + w["sample_mg"] + w["moisture_mg"] + w["static_mg"]


def _reach(w):
    return 25.0 + 1075.0 * _clip(w["heater_frac"], 0.0, 1.0)


def _decay_rate(temp_c, o2_pct, protection):
    kelvin = _clip(temp_c + 273.15, 200.0, 1500.0)
    power = -24056.0 * (1.0 / kelvin - 1.0 / 663.15) - 1.3 * _clip(protection, 0.0, 1.0)
    return 0.0244 * math.exp(_clip(power, -200.0, 50.0)) * (1.0 + 14.0 * _clip(o2_pct, 0.0, 100.0))


def _survives(rate, minutes):
    return math.exp(-_clip(rate * max(0.0, minutes), 0.0, 500.0))


def act_s1(w, d):
    pass


def check_s1(w, d, look):
    curie = d["curie_nominal_c"] + w["curie_std_err_c"] + w["tc_off_c"] + 0.3 * w["tc_gap_mm"]
    look("nickel Curie point on the temperature axis, C", curie, 355.2, 361.2)
    look("check weight on the balance, mg", (d["checkweight_mg"] + w["checkweight_err_mg"]) * w["balance_gain"], 99.95, 100.05)


def act_s2(w, d):
    pass


def check_s2(w, d, look):
    look("mass flow controller display, ml/min", _mfc_display(w, d), 95.0, 105.0)
    look("nitrogen cylinder gauge, bar", w["cylinder_bar"], 20.0, 230.0)


def act_s3(w, d):
    d["tare_mg"] = _balance(w, w["pan_mg"] + w["pan_residue_mg"])


def check_s3(w, d, look):
    gross = _balance(w, w["pan_mg"] + w["pan_residue_mg"])
    look("gross mass of the empty pan, mg", gross, 190.0, 210.0)
    look("tared display after settling, mg", gross - d["tare_mg"], -0.02, 0.02)


def act_s4(w, d):
    w["sample_mg"] = d["set_load_mg"]


def check_s4(w, d, look):
    look("sample mass on the tared balance, mg", _balance(w, _pan_load(w)) - d["tare_mg"], 8.0, 12.0)


def act_s5(w, d):
    d["loaded_mg"] = _balance(w, _pan_load(w)) - d["tare_mg"]
    minutes = max(0.0, d["set_hold_min"] + w["hold_timer_off_min"])
    w["furnace_c"] = _clip(d["set_hold_c"] - w["tc_off_c"], 15.0, _reach(w))
    w["furnace_o2_pct"] = _oxygen_after(w, d, w["furnace_o2_pct"], d["set_purge_min"] + minutes)
    drying = 0.3 * math.exp(_clip(0.04 * (w["furnace_c"] - 110.0), -50.0, 50.0))
    w["moisture_mg"] = w["moisture_mg"] * _survives(drying, minutes)
    d["held_c"] = w["furnace_c"]
    d["held_min"] = minutes
    d["held_span"] = _span(w)
    d["dry_mg"] = _balance(w, _pan_load(w)) - d["tare_mg"]


def check_s5(w, d, look):
    look("sample thermocouple at the end of the hold, C", w["furnace_c"] + w["tc_off_c"], 108.0, 112.0)
    look("length of the hold in the run log, min", d["held_min"], 19.0, 21.0)
    loss = 0.0
    if abs(d["loaded_mg"]) > 1e-6:
        loss = 100.0 * (d["loaded_mg"] - d["dry_mg"]) / d["loaded_mg"]
    look("mass lost on drying, percent", loss, -0.2, 3.0)


def act_s6(w, d):
    rate = _clip(min(d["set_rate_c_min"] * w["rate_scale"], 50.0 * w["heater_frac"]), 0.01, 100.0)
    w["furnace_o2_pct"] = _oxygen_after(w, d, w["furnace_o2_pct"], 20.0)
    d["run_start_c"] = _clip(w["furnace_c"] + w["tc_off_c"], 0.0, 1400.0)
    d["run_end_c"] = _clip(min(d["set_end_c"], _reach(w) + w["tc_off_c"]), 0.0, 1400.0)
    d["run_rate"] = rate
    d["run_tc_off_c"] = w["tc_off_c"]
    d["run_lag_c"] = (0.03 * w["tc_gap_mm"] + 0.01 * w["sample_mg"]) * rate
    d["run_o2_pct"] = w["furnace_o2_pct"]
    d["run_span"] = _span(w)
    d["run_zero_mg"] = w["balance_zero_mg"]
    d["run_pan_mg"] = w["pan_mg"]
    d["run_residue_mg"] = w["pan_residue_mg"]
    d["run_sample_mg"] = w["sample_mg"]
    d["run_water_mg"] = w["moisture_mg"]
    d["run_static_mg"] = w["static_mg"]
    d["run_buoyancy_mg"] = w["buoyancy_mg"]
    d["run_noise_mg"] = abs(w["vibration_mg"])
    d["run_treated_frac"] = w["treated_frac"]
    w["furnace_c"] = _clip(d["run_end_c"] - w["tc_off_c"], 15.0, _reach(w))


def check_s6(w, d, look):
    look("mean heating rate from the temperature trace, C/min", d["run_rate"], 9.8, 10.2)
    look("sample thermocouple at the end of the ramp, C", w["furnace_c"] + w["tc_off_c"], 595.0, 605.0)
    look("purge flow in the run log, ml/min", _mfc_display(w, d), 95.0, 105.0)
    look("noise on the mass trace, mg", d["run_span"] * d["run_noise_mg"], 0.0, 0.03, stops=False)


def act_s7(w, d):
    pass


def check_s7(w, d, look):
    look("5 percent loss temperature in the stored untreated run, C", d["ref_t5_c"] + w["ref_err_c"], 388.0, 398.0)
    look("dry mass in the report, mg", d["dry_mg"], 7.5, 12.0, stops=False)


def _loss_temperature(d, effect, loss_pct):
    protection = effect * _clip(d["run_treated_frac"], 0.0, 1.0)
    o2 = d["run_o2_pct"]
    left = _survives(_decay_rate(d["held_c"], o2, protection), d["held_min"])
    dry = d["dry_mg"] - d["held_span"] * d["run_sample_mg"] * (1.0 - left)
    if not dry > 0.1:
        return None
    target = 100.0 - loss_pct
    shown = d["run_start_c"]
    end = d["run_end_c"]
    shift = d["run_tc_off_c"] + d["run_lag_c"]
    left = left * _survives(_decay_rate(shown - shift, o2, protection), 1.0)
    previous = None
    while shown <= end:
        true_c = shown - shift
        water = d["run_water_mg"] * _clip(1.0 - (true_c - 110.0) / 60.0, 0.0, 1.0)
        static = d["run_static_mg"] * _clip(1.0 - (true_c - 110.0) / 90.0, 0.0, 1.0)
        residue = d["run_residue_mg"] * _clip(1.0 - (true_c - 250.0) / 150.0, 0.0, 1.0)
        lift = d["run_buoyancy_mg"] * _clip((shown - 110.0) / 490.0, 0.0, 2.0)
        load = d["run_pan_mg"] + d["run_sample_mg"] * left + water + static + residue + lift
        signal = d["run_span"] * (load - 0.3 * d["run_noise_mg"]) + d["run_zero_mg"] - d["tare_mg"]
        percent = 100.0 * signal / dry
        if percent <= target:
            if previous is None or previous - percent <= 1e-12:
                return shown
            return shown - 1.0 + _clip((previous - target) / (previous - percent), 0.0, 1.0)
        previous = percent
        left = left * _survives(_decay_rate(true_c + 0.5, o2, protection), 1.0 / max(0.01, d["run_rate"]))
        shown += 1.0
    return None


def result(w, d, effect):
    found = _loss_temperature(d, effect, d["set_loss_pct"] + w["cursor_off_pct"])
    if found is None:
        return 0.0
    return found + w["smoothing_shift_c"] - (d["ref_t5_c"] + w["ref_err_c"])
