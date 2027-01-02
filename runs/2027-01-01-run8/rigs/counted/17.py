NAME = "Rotary evaporator solvent removal"
SUMMARY = "A rotary evaporator strips ethyl acetate from an extract under controlled vacuum, and the residue is dried at full pump vacuum in the tared flask. The flask is then weighed, and the result is the isolated yield as a percentage of the theoretical mass."
STEPS = [
    {"id": "s1", "does": "Check the balance with a 200 g weight and weigh the empty evaporating flask"},
    {"id": "s2", "does": "Filter the extract off its drying agent into the flask"},
    {"id": "s3", "does": "Heat the water bath and cool the condenser with the chiller"},
    {"id": "s4", "does": "Clip the flask to the vapour duct, start rotation and lower it into the bath"},
    {"id": "s5", "does": "Start the pump and let the vacuum controller bring the pressure to its set point"},
    {"id": "s6", "does": "Distil off the solvent for the set time and inspect the receiver and bump trap"},
    {"id": "s7", "does": "Open the vacuum fully and dry the residue for the set time"},
    {"id": "s8", "does": "Vent, wipe and cool the flask, then weigh it and calculate the isolated yield"},
]


def start():
    w = {
        "balance_span_err": 0.0,
        "balance_zero_g": 0.0,
        "flask_g": 185.4,
        "flask_damp_g": 0.0,
        "solution_ml": 0.0,
        "transfer_left_frac": 0.01,
        "drying_agent_g": 0.01,
        "bath_c": 22.0,
        "bath_probe_off_c": 0.0,
        "coolant_c": 22.0,
        "coolant_probe_off_c": 0.0,
        "bath_level_frac": 0.9,
        "rpm": 0.0,
        "drive_slip_frac": 0.0,
        "joint_leak_mbar_l_s": 0.05,
        "flask_immersion_frac": 0.0,
        "pressure_mbar": 1013.0,
        "gauge_off_mbar": 0.0,
        "pump_ultimate_mbar": 8.0,
        "pump_speed_l_s": 0.4,
        "distil_time_err_min": 0.0,
        "vapour_c": 22.0,
        "distillate_ml": 0.0,
        "solvent_left_ml": 0.0,
        "bumped_frac": 0.0,
        "dry_pressure_mbar": 1013.0,
        "dry_time_err_min": 0.0,
        "solvent_left_g": 0.0,
        "occluded_solvent_g": 0.01,
        "bath_water_on_flask_g": 0.005,
        "flask_temp_c": 22.0,
        "balance_draft_g": 0.0,
        "vent_blown_frac": 0.0,
    }
    d = {
        "tare_g": 0.0,
        "theory_g": 2.0,
        "extract_ml": 150.0,
        "flask_size_ml": 500.0,
        "bath_set_c": 50.0,
        "coolant_set_c": 5.0,
        "rpm_set": 150.0,
        "immersion_set_frac": 0.7,
        "pressure_set_mbar": 150.0,
        "distil_min": 30.0,
        "dry_min": 30.0,
        "cool_min": 30.0,
        "cooked_frac": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["balance_span_err", "balance_zero_g", "flask_g", "flask_damp_g"],
    "s2": ["solution_ml", "transfer_left_frac", "drying_agent_g"],
    "s3": ["bath_c", "bath_probe_off_c", "coolant_c", "coolant_probe_off_c", "bath_level_frac"],
    "s4": ["rpm", "drive_slip_frac", "joint_leak_mbar_l_s", "flask_immersion_frac"],
    "s5": ["pressure_mbar", "gauge_off_mbar", "pump_ultimate_mbar", "pump_speed_l_s"],
    "s6": ["distil_time_err_min", "vapour_c", "distillate_ml", "solvent_left_ml", "bumped_frac"],
    "s7": ["dry_pressure_mbar", "dry_time_err_min", "solvent_left_g", "occluded_solvent_g"],
    "s8": ["bath_water_on_flask_g", "flask_temp_c", "balance_draft_g", "vent_blown_frac"],
}

TYPICAL = {
    "balance_span_err": 0.00001,
    "balance_zero_g": 0.001,
    "flask_g": 0.5,
    "flask_damp_g": 0.005,
    "solution_ml": 2.0,
    "transfer_left_frac": 0.01,
    "drying_agent_g": 0.005,
    "bath_c": 1.0,
    "bath_probe_off_c": 1.0,
    "coolant_c": 1.0,
    "coolant_probe_off_c": 0.5,
    "bath_level_frac": 0.05,
    "rpm": 5.0,
    "drive_slip_frac": 0.02,
    "joint_leak_mbar_l_s": 0.05,
    "flask_immersion_frac": 0.05,
    "pressure_mbar": 3.0,
    "gauge_off_mbar": 2.0,
    "pump_ultimate_mbar": 2.0,
    "pump_speed_l_s": 0.04,
    "distil_time_err_min": 1.0,
    "vapour_c": 1.0,
    "distillate_ml": 3.0,
    "solvent_left_ml": 1.0,
    "bumped_frac": 0.01,
    "dry_pressure_mbar": 2.0,
    "dry_time_err_min": 1.0,
    "solvent_left_g": 0.01,
    "occluded_solvent_g": 0.005,
    "bath_water_on_flask_g": 0.005,
    "flask_temp_c": 1.0,
    "balance_draft_g": 0.001,
    "vent_blown_frac": 0.005,
}

DRIFTS = [
    "balance_span_err",
    "balance_zero_g",
    "bath_c",
    "coolant_c",
    "bath_level_frac",
    "rpm",
    "joint_leak_mbar_l_s",
    "pressure_mbar",
    "gauge_off_mbar",
    "flask_temp_c",
]


def act_s1(w, d):
    d["tare_g"] = (w["flask_g"] + w["flask_damp_g"]) * (1.0 + w["balance_span_err"]) + w["balance_zero_g"]


def check_s1(w, d, look):
    look("balance display with the 200 g check weight, g", 200.0 * (1.0 + w["balance_span_err"]) + w["balance_zero_g"], 199.99, 200.01)
    look("empty flask weight written in the notebook, g", d["tare_g"], 150.0, 220.0, stops=False)


def act_s2(w, d):
    left = min(1.0, max(0.0, w["transfer_left_frac"]))
    w["solution_ml"] = d["extract_ml"] * (1.0 - left)


def check_s2(w, d, look):
    look("liquid level judged by eye in the flask, ml", w["solution_ml"], 100.0, 250.0)


def act_s3(w, d):
    w["bath_c"] = d["bath_set_c"] + w["bath_probe_off_c"]
    w["coolant_c"] = d["coolant_set_c"] + w["coolant_probe_off_c"]


def check_s3(w, d, look):
    look("bath display, C", w["bath_c"] - w["bath_probe_off_c"], 48.0, 52.0)
    look("chiller display, C", w["coolant_c"] - w["coolant_probe_off_c"], 3.0, 8.0)
    look("bath water level seen against the rim, fraction", w["bath_level_frac"], 0.6, 1.05)


def act_s4(w, d):
    w["rpm"] = d["rpm_set"] * max(0.01, 1.0 - w["drive_slip_frac"])
    w["flask_immersion_frac"] = d["immersion_set_frac"]


def check_s4(w, d, look):
    look("rotation display from the motor encoder, rpm", w["rpm"] / max(0.01, 1.0 - w["drive_slip_frac"]), 130.0, 170.0)


def act_s5(w, d):
    leak = max(0.0, w["joint_leak_mbar_l_s"])
    speed = max(0.01, w["pump_speed_l_s"])
    lowest = max(0.1, w["pump_ultimate_mbar"]) + leak / speed
    wanted = d["pressure_set_mbar"] - w["gauge_off_mbar"]
    w["pressure_mbar"] = min(1013.0, max(lowest, wanted))


def check_s5(w, d, look):
    look("vacuum controller display, mbar", w["pressure_mbar"] + w["gauge_off_mbar"], 140.0, 160.0)


def act_s6(w, d):
    p = min(2000.0, max(0.5, w["pressure_mbar"]))
    boil_c = 1244.95 / (7.10179 - math.log10(p / 1.33322)) - 217.881
    bath = min(300.0, max(-50.0, w["bath_c"]))
    superheat = bath - boil_c
    rpm = min(1000.0, max(0.0, w["rpm"]))
    stir = min(1.2, math.sqrt(rpm / 150.0))
    level = min(1.1, max(0.0, w["bath_level_frac"] / 0.9))
    dip = min(1.3, max(0.0, w["flask_immersion_frac"] / 0.7))
    condensing = min(1.0, max(0.0, (boil_c - w["coolant_c"]) / 10.0))
    rate = 0.35 * max(0.0, superheat) * stir * level * dip * (0.3 + 0.7 * condensing)
    minutes = min(1000.0, max(0.0, d["distil_min"] + w["distil_time_err_min"]))
    volume = max(0.0, w["solution_ml"])
    left = min(volume, max(3.0, volume - rate * minutes))
    w["solvent_left_ml"] = left
    w["distillate_ml"] = (volume - left) * condensing * 0.97
    w["vapour_c"] = boil_c if rate > 0.0 else 22.0
    fill = volume / max(1.0, d["flask_size_ml"])
    bump = min(0.8, max(0.0, (superheat - 32.0) / 40.0))
    bump += min(0.8, max(0.0, (fill - 0.5) / 0.5))
    bump += 0.3 * min(1.0, max(0.0, (60.0 - rpm) / 60.0))
    w["bumped_frac"] = min(0.95, max(0.0, bump))
    cooked = 0.002 * math.exp(min(20.0, max(-50.0, (bath - 70.0) / 8.0))) * minutes / 30.0
    d["cooked_frac"] = min(1.0, max(0.0, cooked))


def check_s6(w, d, look):
    look("bath display during distillation, C", w["bath_c"] - w["bath_probe_off_c"], 47.0, 53.0)
    look("vapour thermometer in the duct, C", w["vapour_c"], 22.0, 36.0, stops=False)
    look("distillate in the receiving flask, ml", w["distillate_ml"], 115.0, 165.0)
    look("liquid seen in the bump trap, ml", w["bumped_frac"] * w["solution_ml"], -0.1, 3.0)


def act_s7(w, d):
    leak = max(0.0, w["joint_leak_mbar_l_s"])
    speed = max(0.01, w["pump_speed_l_s"])
    lowest = max(0.1, w["pump_ultimate_mbar"]) + leak / speed
    w["dry_pressure_mbar"] = min(1013.0, lowest)
    bath = min(300.0, max(-50.0, w["bath_c"]))
    vapour_mbar = 1.33322 * math.exp(2.302585 * (7.10179 - 1244.95 / (bath + 217.881)))
    drive = min(1.0, max(0.0, 1.0 - w["dry_pressure_mbar"] / max(0.001, vapour_mbar)))
    minutes = min(1000.0, max(0.0, d["dry_min"] + w["dry_time_err_min"]))
    left = max(0.0, w["solvent_left_ml"])
    decay = 0.3 * minutes * drive / (1.0 + left / 20.0)
    w["solvent_left_g"] = 0.9 * left * math.exp(-min(500.0, max(0.0, decay))) + max(0.0, w["occluded_solvent_g"])
    surge = min(0.6, max(0.0, (left - 20.0) / 200.0))
    w["bumped_frac"] = min(0.95, max(0.0, w["bumped_frac"] + surge))
    cooked = 0.002 * math.exp(min(20.0, max(-50.0, (bath - 70.0) / 8.0))) * minutes / 30.0
    d["cooked_frac"] = min(1.0, max(0.0, d["cooked_frac"] + cooked))


def check_s7(w, d, look):
    look("vacuum controller display during drying, mbar", w["dry_pressure_mbar"] + w["gauge_off_mbar"], 0.0, 20.0)


def act_s8(w, d):
    bath = min(300.0, max(-50.0, w["bath_c"]))
    cooling = min(500.0, max(0.0, d["cool_min"] / 6.0))
    w["flask_temp_c"] = 22.0 + (bath - 22.0) * math.exp(-cooling)


def check_s8(w, d, look):
    look("balance display with the pan empty, g", w["balance_zero_g"] + w["balance_draft_g"], -0.01, 0.01)


def result(w, d, effect):
    poured = min(1.0, max(0.0, w["solution_ml"] / max(0.000001, d["extract_ml"])))
    kept = 1.0 - min(1.0, max(0.0, w["bumped_frac"]))
    kept *= 1.0 - min(1.0, max(0.0, w["vent_blown_frac"]))
    intact = 1.0 - min(1.0, max(0.0, d["cooked_frac"]))
    product = effect * 0.85 * d["theory_g"] * poured * intact
    other = 0.03 * poured + max(0.0, w["drying_agent_g"])
    residue = (product + other) * kept
    on_pan = w["flask_g"] + residue + max(0.0, w["solvent_left_g"]) + max(0.0, w["bath_water_on_flask_g"])
    gross = on_pan * (1.0 + w["balance_span_err"]) + w["balance_zero_g"] + w["balance_draft_g"]
    gross -= 0.0008 * (w["flask_temp_c"] - 22.0)
    return 100.0 * (gross - d["tare_g"]) / max(0.000001, d["theory_g"])


FLAT = 50.0
