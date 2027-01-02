NAME = "Rotary evaporator solvent removal"
SUMMARY = "An ethyl acetate extract from a reaction run under new conditions is evaporated on a rotary evaporator and dried on a high vacuum line. The flask is weighed empty and again with the dry residue, and the difference gives the isolated yield in percent of theory. A high yield is read as the new conditions working."
STEPS = [
    {"id": "s1", "does": "Check the balance with a 100 g weight and weigh the clean, empty 250 ml round-bottom flask"},
    {"id": "s2", "does": "Filter the dried ethyl acetate extract into the flask, about 100 ml with rinses"},
    {"id": "s3", "does": "Fill the water bath and heat it to 50 C"},
    {"id": "s4", "does": "Start the recirculating chiller at 10 C and run coolant through the condenser"},
    {"id": "s5", "does": "Clip the flask to the vapour duct, start rotation at 120 rpm and lower it into the bath"},
    {"id": "s6", "does": "Bring the vacuum down to 160 mbar on the controller while watching for bumping"},
    {"id": "s7", "does": "Evaporate for 25 minutes until distillation has stopped"},
    {"id": "s8", "does": "Vent, take the flask off and open it to the high vacuum line"},
    {"id": "s9", "does": "After 60 minutes take the flask off the line, wipe it, weigh it and calculate the yield"},
]


def start():
    w = {
        "flask_g": 110.0,
        "flask_wet_g": 0.0,
        "balance_zero_g": 0.0,
        "balance_gain": 1.0,
        "solution_ml": 0.0,
        "transfer_fraction": 0.97,
        "water_ml": 0.5,
        "fines_g": 0.005,
        "bath_c": 20.0,
        "bath_sensor_off_c": 0.0,
        "bath_level_cm": 0.0,
        "coolant_c": 20.0,
        "chiller_sensor_off_c": 0.0,
        "coolant_flow_lpm": 0.0,
        "rotation_rpm": 0.0,
        "drive_slip": 0.0,
        "immersed_fraction": 0.0,
        "joint_leak_mbar_lps": 0.5,
        "pressure_mbar": 1013.0,
        "gauge_off_mbar": 0.0,
        "pump_lps": 0.5,
        "bumped_fraction": 0.0,
        "evap_time_off_min": 0.0,
        "solvent_left_ml": 0.0,
        "vapour_probe_off_c": 0.0,
        "decomposed_fraction": 0.0,
        "line_mbar": 0.3,
        "pirani_gain": 1.0,
        "foamed_fraction": 0.0,
        "dry_time_off_min": 0.0,
        "outside_wet_g": 0.0,
        "flask_over_room_c": 0.0,
    }
    d = {
        "tare_g": 0.0,
        "set_solution_ml": 100.0,
        "set_bath_c": 50.0,
        "fill_level_cm": 10.0,
        "set_coolant_c": 10.0,
        "chiller_pump_lpm": 3.0,
        "set_rpm": 120.0,
        "lift_immersed_fraction": 0.45,
        "set_mbar": 160.0,
        "evap_timer_min": 25.0,
        "line_base_mbar": 0.3,
        "dry_timer_min": 60.0,
        "theory_g": 1.0,
        "received_ml": 0.0,
        "kept_fraction": 0.0,
        "solvent_g": 0.0,
        "wet_left_g": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["flask_g", "flask_wet_g", "balance_zero_g", "balance_gain"],
    "s2": ["solution_ml", "transfer_fraction", "water_ml", "fines_g"],
    "s3": ["bath_c", "bath_sensor_off_c", "bath_level_cm"],
    "s4": ["coolant_c", "chiller_sensor_off_c", "coolant_flow_lpm"],
    "s5": ["rotation_rpm", "drive_slip", "immersed_fraction", "joint_leak_mbar_lps"],
    "s6": ["pressure_mbar", "gauge_off_mbar", "pump_lps", "bumped_fraction"],
    "s7": ["evap_time_off_min", "solvent_left_ml", "vapour_probe_off_c", "decomposed_fraction"],
    "s8": ["line_mbar", "pirani_gain", "foamed_fraction"],
    "s9": ["dry_time_off_min", "outside_wet_g", "flask_over_room_c"],
}

TYPICAL = {
    "flask_g": 0.5,
    "flask_wet_g": 0.005,
    "balance_zero_g": 0.001,
    "balance_gain": 0.00001,
    "solution_ml": 5.0,
    "transfer_fraction": 0.01,
    "water_ml": 0.3,
    "fines_g": 0.003,
    "bath_c": 1.0,
    "bath_sensor_off_c": 1.0,
    "bath_level_cm": 0.5,
    "coolant_c": 0.5,
    "chiller_sensor_off_c": 0.5,
    "coolant_flow_lpm": 0.3,
    "rotation_rpm": 3.0,
    "drive_slip": 0.01,
    "immersed_fraction": 0.05,
    "joint_leak_mbar_lps": 0.3,
    "pressure_mbar": 3.0,
    "gauge_off_mbar": 3.0,
    "pump_lps": 0.05,
    "bumped_fraction": 0.005,
    "evap_time_off_min": 1.0,
    "solvent_left_ml": 0.5,
    "vapour_probe_off_c": 1.0,
    "decomposed_fraction": 0.005,
    "line_mbar": 0.1,
    "pirani_gain": 0.1,
    "foamed_fraction": 0.005,
    "dry_time_off_min": 5.0,
    "outside_wet_g": 0.003,
    "flask_over_room_c": 1.0,
}

DRIFTS = [
    "balance_zero_g",
    "bath_c",
    "bath_level_cm",
    "coolant_c",
    "coolant_flow_lpm",
    "rotation_rpm",
    "drive_slip",
    "immersed_fraction",
    "joint_leak_mbar_lps",
    "pressure_mbar",
    "pump_lps",
    "bumped_fraction",
    "line_mbar",
]

LIMITS = {
    "flask_g": [50.0, 200.0],
    "flask_wet_g": [0.0, 20.0],
    "balance_zero_g": [-5.0, 5.0],
    "balance_gain": [0.9, 1.1],
    "solution_ml": [0.0, 250.0],
    "transfer_fraction": [0.0, 1.0],
    "water_ml": [0.0, 50.0],
    "fines_g": [0.0, 5.0],
    "bath_c": [5.0, 100.0],
    "bath_sensor_off_c": [-50.0, 50.0],
    "bath_level_cm": [0.0, 14.0],
    "coolant_c": [-20.0, 40.0],
    "chiller_sensor_off_c": [-20.0, 20.0],
    "coolant_flow_lpm": [0.0, 10.0],
    "rotation_rpm": [0.0, 280.0],
    "drive_slip": [0.0, 1.0],
    "immersed_fraction": [0.0, 1.0],
    "joint_leak_mbar_lps": [0.0, 1000.0],
    "pressure_mbar": [1.0, 1013.0],
    "gauge_off_mbar": [-150.0, 150.0],
    "pump_lps": [0.0, 2.0],
    "bumped_fraction": [0.0, 1.0],
    "evap_time_off_min": [-25.0, 120.0],
    "solvent_left_ml": [0.0, 250.0],
    "vapour_probe_off_c": [-30.0, 30.0],
    "decomposed_fraction": [0.0, 1.0],
    "line_mbar": [0.001, 1013.0],
    "pirani_gain": [0.2, 5.0],
    "foamed_fraction": [0.0, 1.0],
    "dry_time_off_min": [-60.0, 1000.0],
    "outside_wet_g": [0.0, 10.0],
    "flask_over_room_c": [-15.0, 60.0],
}


def act_s1(w, d):
    d["tare_g"] = round((w["flask_g"] + w["flask_wet_g"]) * w["balance_gain"] + w["balance_zero_g"], 3)


def check_s1(w, d, look):
    look("balance display with the 100 g check weight, g", 100.0 * w["balance_gain"] + w["balance_zero_g"], 99.99, 100.01)
    look("balance display, empty flask, g", d["tare_g"], 100.0, 120.0, stops=False)


def act_s2(w, d):
    w["solution_ml"] = d["set_solution_ml"]


def check_s2(w, d, look):
    look("liquid level in the 250 ml flask judged by eye, ml", w["solution_ml"] + w["water_ml"], 75.0, 130.0)


def act_s3(w, d):
    w["bath_level_cm"] = d["fill_level_cm"]
    w["bath_c"] = min(95.0, max(15.0, d["set_bath_c"] - w["bath_sensor_off_c"]))


def check_s3(w, d, look):
    look("bath temperature display, C", w["bath_c"] + w["bath_sensor_off_c"], 47.0, 53.0)
    look("bath water level by eye, cm", w["bath_level_cm"], 7.0, 12.5)


def act_s4(w, d):
    w["coolant_c"] = min(40.0, max(-20.0, d["set_coolant_c"] - w["chiller_sensor_off_c"]))
    w["coolant_flow_lpm"] = d["chiller_pump_lpm"]


def check_s4(w, d, look):
    look("chiller temperature display, C", w["coolant_c"] + w["chiller_sensor_off_c"], 7.0, 13.0)


def act_s5(w, d):
    w["rotation_rpm"] = d["set_rpm"]
    w["immersed_fraction"] = d["lift_immersed_fraction"]


def check_s5(w, d, look):
    look("rotation display from the motor encoder, rpm", w["rotation_rpm"], 105.0, 135.0)


def act_s6(w, d):
    lowest = 5.0 + max(0.0, w["joint_leak_mbar_lps"]) / max(0.001, w["pump_lps"])
    w["pressure_mbar"] = min(1013.0, max(2.0, d["set_mbar"] - w["gauge_off_mbar"], lowest))
    p_mmhg = max(0.01, w["pressure_mbar"] * 0.75006)
    boil_c = 1244.95 / max(0.5, 7.10179 - math.log10(p_mmhg)) - 217.881
    flask_rpm = w["rotation_rpm"] * (1.0 - w["drive_slip"])
    lost = 0.03 * max(0.0, w["bath_c"] - boil_c - 30.0)
    lost += 1.5 * max(0.0, (w["solution_ml"] + w["water_ml"]) / 250.0 - 0.6)
    if flask_rpm < 40.0 and w["bath_c"] > boil_c:
        lost += 0.2
    w["bumped_fraction"] = min(0.9, max(0.0, lost))


def check_s6(w, d, look):
    look("vacuum controller display, mbar", w["pressure_mbar"] + w["gauge_off_mbar"], 148.0, 172.0)
    look("liquid seen in the bump trap, ml", w["bumped_fraction"] * w["solution_ml"], 0.0, 3.0)


def act_s7(w, d):
    lowest = 5.0 + max(0.0, w["joint_leak_mbar_lps"]) / max(0.001, w["pump_lps"])
    w["pressure_mbar"] = min(1013.0, max(1.0, w["pressure_mbar"], lowest))
    p_mmhg = max(0.01, w["pressure_mbar"] * 0.75006)
    boil_c = 1244.95 / max(0.5, 7.10179 - math.log10(p_mmhg)) - 217.881
    minutes = max(0.0, d["evap_timer_min"] + w["evap_time_off_min"])
    flask_rpm = w["rotation_rpm"] * (1.0 - w["drive_slip"])
    film = min(1.0, max(0.2, flask_rpm / 100.0))
    contact = min(1.0, max(0.1, w["immersed_fraction"] / 0.4)) * min(1.0, max(0.1, w["bath_level_cm"] / 8.0))
    condensed = min(1.0, max(0.0, (boil_c - w["coolant_c"]) / 10.0)) * min(1.0, max(0.0, w["coolant_flow_lpm"]))
    rate = 0.3 * max(0.0, w["bath_c"] - boil_c) * film * contact * (0.3 + 0.7 * condensed)
    in_flask = max(0.0, w["solution_ml"] * (1.0 - w["bumped_fraction"]))
    left = max(min(1.0, in_flask), in_flask - rate * minutes)
    d["received_ml"] = 0.97 * (in_flask - left) * condensed
    w["solvent_left_ml"] = min(250.0, max(0.0, left + 0.7 * w["water_ml"]))
    w["decomposed_fraction"] = min(1.0, max(0.0, 0.02 * max(0.0, w["bath_c"] - 60.0) * minutes / 25.0))
    poured = min(1.0, max(0.0, w["solution_ml"] / max(0.001, d["set_solution_ml"])))
    d["kept_fraction"] = poured * min(1.0, max(0.0, w["transfer_fraction"])) * min(1.0, max(0.0, 1.0 - w["bumped_fraction"]))


def check_s7(w, d, look):
    p_mmhg = max(0.01, w["pressure_mbar"] * 0.75006)
    boil_c = 1244.95 / max(0.5, 7.10179 - math.log10(p_mmhg)) - 217.881
    vapour_c = boil_c if w["bath_c"] > boil_c else 22.0
    look("bath temperature display during the run, C", w["bath_c"] + w["bath_sensor_off_c"], 47.0, 53.0)
    look("vacuum controller display during the run, mbar", w["pressure_mbar"] + w["gauge_off_mbar"], 148.0, 172.0)
    look("chiller temperature display during the run, C", w["coolant_c"] + w["chiller_sensor_off_c"], 7.0, 13.0)
    look("rotation display during the run, rpm", w["rotation_rpm"], 105.0, 135.0)
    look("vapour temperature probe, C", vapour_c + w["vapour_probe_off_c"], 25.0, 35.0, stops=False)
    look("liquid seen in the bump trap at the end, ml", w["bumped_fraction"] * w["solution_ml"], 0.0, 3.0)
    look("solvent in the receiving flask by its graduations, ml", d["received_ml"], 70.0, 125.0)
    look("liquid still seen in the flask, ml", w["solvent_left_ml"], 0.0, 5.0)


def act_s8(w, d):
    w["line_mbar"] = d["line_base_mbar"] + 0.02 * min(50.0, max(0.0, w["solvent_left_ml"]))
    w["foamed_fraction"] = min(0.8, max(0.0, (w["solvent_left_ml"] - 10.0) / 100.0))


def check_s8(w, d, look):
    look("Pirani gauge on the vacuum line, mbar", w["line_mbar"] * w["pirani_gain"], 0.0, 1.0)


def act_s9(w, d):
    minutes = max(0.0, d["dry_timer_min"] + w["dry_time_off_min"])
    speed = 0.08 * min(1.0, max(0.0, 1.0 - w["line_mbar"] / 50.0))
    remaining = math.exp(-speed * minutes)
    d["solvent_g"] = 0.9 * max(0.0, w["solvent_left_ml"]) * remaining
    d["wet_left_g"] = max(0.0, w["flask_wet_g"]) * remaining
    d["kept_fraction"] = d["kept_fraction"] * min(1.0, max(0.0, 1.0 - w["decomposed_fraction"])) * min(1.0, max(0.0, 1.0 - w["foamed_fraction"]))


def check_s9(w, d, look):
    look("Pirani gauge at the end of drying, mbar", w["line_mbar"] * w["pirani_gain"], 0.0, 1.0)
    look("balance display with the pan empty, g", w["balance_zero_g"], -0.005, 0.005)


def result(w, d, effect):
    product_g = effect * 0.85 * d["theory_g"] * d["kept_fraction"]
    load_g = w["flask_g"] + d["wet_left_g"] + product_g + w["fines_g"] + d["solvent_g"] + w["outside_wet_g"]
    convection_g = 0.0003 * w["flask_over_room_c"]
    gross_g = round((load_g - convection_g) * w["balance_gain"] + w["balance_zero_g"], 3)
    return 100.0 * (gross_g - d["tare_g"]) / d["theory_g"]


FLAT = 50.0
