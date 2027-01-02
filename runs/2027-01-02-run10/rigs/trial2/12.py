NAME = "Hydrogel tensile test"
SUMMARY = "A methacrylated alginate gel is cast, UV cured and soaked overnight in a calcium bath that is meant to stiffen it. A strip is punched out, measured, clamped in a small tensile frame with a 10 N load cell and pulled at constant speed. The result is the Young's modulus in kPa, from the slope of the stress-strain trace between 5 and 15 percent strain."
STEPS = [
    {"id": "s1", "does": "Weigh the polymer powder, dissolve it in buffer and add the photoinitiator stock"},
    {"id": "s2", "does": "Cast the solution between glass plates with a 2 mm spacer and cure it under the UV lamp"},
    {"id": "s3", "does": "Put the gel sheet in the calcium bath in the incubator at 25 C overnight"},
    {"id": "s4", "does": "Take the sheet out, blot it and punch a 10 mm wide strip"},
    {"id": "s5", "does": "Measure strip width, and thickness between two glass slides, with digital calipers and enter them"},
    {"id": "s6", "does": "Tare the warmed-up load cell and hang the 50 g check weight"},
    {"id": "s7", "does": "Set the grip separation to 30 mm and clamp the strip in the pneumatic grips"},
    {"id": "s8", "does": "Raise the crosshead to a 0.01 N preload and zero the extension"},
    {"id": "s9", "does": "Pull at 10 mm/min to 20 percent strain while recording, and read the fitted modulus"},
]


def start():
    w = {
        "balance_off_g": 0.0,
        "polymer_g": 0.0,
        "water_ml": 0.0,
        "initiator_ml": 0.0,
        "spacer_mm": 2.0,
        "lamp_mw_cm2": 10.0,
        "radiometer_gain": 1.0,
        "cure_s": 0.0,
        "bubble_frac": 0.01,
        "bath_ca_mm": 0.0,
        "incubator_off_c": 0.0,
        "bath_c": 22.0,
        "soak_h": 0.0,
        "strip_w_mm": 0.0,
        "strip_t_mm": 0.0,
        "nick_mm": 0.0,
        "film_mm": 0.02,
        "caliper_off_mm": 0.0,
        "slide_pair_mm": 2.0,
        "press_frac": 0.02,
        "cell_gain": 1.0,
        "cell_zero_n": 0.03,
        "check_mass_g": 50.0,
        "gap_off_mm": 0.0,
        "grip_gap_mm": 50.0,
        "tilt_deg": 0.5,
        "regulator_off_bar": 0.0,
        "grip_bar": 0.0,
        "bench_min": 0.0,
        "slack_mm": 1.0,
        "preload_n": 0.0,
        "room_rh": 45.0,
        "room_c": 22.0,
        "speed_mm_min": 0.0,
        "travel_gain": 1.0,
        "cell_drift_n_min": 0.0,
    }
    d = {
        "set_polymer_g": 2.0,
        "set_water_ml": 18.0,
        "set_initiator_ml": 0.2,
        "set_cure_s": 300.0,
        "set_ca_mm": 100.0,
        "set_bath_c": 25.0,
        "set_soak_h": 16.0,
        "die_mm": 10.0,
        "slide_pair_entered_mm": 2.0,
        "width_mm": 0.0,
        "thick_mm": 0.0,
        "uptake": 0.0,
        "tare_n": 0.0,
        "set_gap_mm": 30.0,
        "set_grip_bar": 1.0,
        "plan_bench_min": 6.0,
        "set_preload_n": 0.01,
        "dry_loss": 0.0,
        "set_speed_mm_min": 10.0,
        "gauge_mm": 30.0,
        "fit_low": 0.05,
        "fit_high": 0.15,
        "end_strain": 0.20,
    }
    return w, d


OWNS = {
    "s1": ["balance_off_g", "polymer_g", "water_ml", "initiator_ml"],
    "s2": ["spacer_mm", "lamp_mw_cm2", "radiometer_gain", "cure_s", "bubble_frac"],
    "s3": ["bath_ca_mm", "incubator_off_c", "bath_c", "soak_h"],
    "s4": ["strip_w_mm", "strip_t_mm", "nick_mm", "film_mm"],
    "s5": ["caliper_off_mm", "slide_pair_mm", "press_frac"],
    "s6": ["cell_gain", "cell_zero_n", "check_mass_g"],
    "s7": ["gap_off_mm", "grip_gap_mm", "tilt_deg", "regulator_off_bar", "grip_bar", "bench_min"],
    "s8": ["slack_mm", "preload_n", "room_rh"],
    "s9": ["room_c", "speed_mm_min", "travel_gain", "cell_drift_n_min"],
}

TYPICAL = {
    "balance_off_g": 0.01,
    "polymer_g": 0.02,
    "water_ml": 0.2,
    "initiator_ml": 0.005,
    "spacer_mm": 0.05,
    "lamp_mw_cm2": 0.5,
    "radiometer_gain": 0.05,
    "cure_s": 5.0,
    "bubble_frac": 0.01,
    "bath_ca_mm": 3.0,
    "incubator_off_c": 0.5,
    "bath_c": 0.5,
    "soak_h": 0.5,
    "strip_w_mm": 0.15,
    "strip_t_mm": 0.05,
    "nick_mm": 0.1,
    "film_mm": 0.02,
    "caliper_off_mm": 0.01,
    "slide_pair_mm": 0.02,
    "press_frac": 0.02,
    "cell_gain": 0.005,
    "cell_zero_n": 0.003,
    "check_mass_g": 0.05,
    "gap_off_mm": 0.2,
    "grip_gap_mm": 0.3,
    "tilt_deg": 1.0,
    "regulator_off_bar": 0.05,
    "grip_bar": 0.05,
    "bench_min": 2.0,
    "slack_mm": 0.1,
    "preload_n": 0.003,
    "room_rh": 5.0,
    "room_c": 1.0,
    "speed_mm_min": 0.05,
    "travel_gain": 0.003,
    "cell_drift_n_min": 0.002,
}

DRIFTS = ["bath_c", "cell_zero_n", "grip_bar", "slack_mm", "room_rh", "room_c", "cell_drift_n_min"]

LIMITS = {
    "balance_off_g": [-5.0, 5.0],
    "polymer_g": [0.0, 20.0],
    "water_ml": [0.0, 100.0],
    "initiator_ml": [0.0, 5.0],
    "spacer_mm": [0.1, 10.0],
    "lamp_mw_cm2": [0.0, 50.0],
    "radiometer_gain": [0.0, 3.0],
    "cure_s": [0.0, 7200.0],
    "bubble_frac": [0.0, 1.0],
    "bath_ca_mm": [0.0, 5000.0],
    "incubator_off_c": [-20.0, 35.0],
    "bath_c": [4.0, 60.0],
    "soak_h": [0.0, 200.0],
    "strip_w_mm": [0.0, 30.0],
    "strip_t_mm": [0.0, 12.0],
    "nick_mm": [0.0, 10.0],
    "film_mm": [0.0, 1.0],
    "caliper_off_mm": [-10.0, 10.0],
    "slide_pair_mm": [0.2, 6.0],
    "press_frac": [0.0, 1.0],
    "cell_gain": [0.0, 3.0],
    "cell_zero_n": [-10.0, 10.0],
    "check_mass_g": [0.0, 500.0],
    "gap_off_mm": [-25.0, 100.0],
    "grip_gap_mm": [1.0, 300.0],
    "tilt_deg": [0.0, 45.0],
    "regulator_off_bar": [-1.0, 7.0],
    "grip_bar": [0.0, 8.0],
    "bench_min": [0.0, 600.0],
    "slack_mm": [0.0, 20.0],
    "preload_n": [0.0, 10.0],
    "room_rh": [0.0, 100.0],
    "room_c": [5.0, 45.0],
    "speed_mm_min": [0.0, 500.0],
    "travel_gain": [0.0, 2.0],
    "cell_drift_n_min": [-5.0, 5.0],
}


def act_s1(w, d):
    w["polymer_g"] = max(0.0, d["set_polymer_g"] - w["balance_off_g"])
    w["water_ml"] = d["set_water_ml"]
    w["initiator_ml"] = d["set_initiator_ml"]


def check_s1(w, d, look):
    look("balance display for the polymer, g", w["polymer_g"] + w["balance_off_g"], 1.95, 2.05)
    look("buffer level in the measuring cylinder, ml", w["water_ml"], 17.5, 18.5)


def act_s2(w, d):
    w["cure_s"] = d["set_cure_s"]


def check_s2(w, d, look):
    look("UV radiometer at the plate, mW/cm2", w["lamp_mw_cm2"] * w["radiometer_gain"], 8.5, 11.5)
    look("lamp exposure timer, s", w["cure_s"], 290.0, 310.0)
    look("bubbles seen in the sheet, fraction of area", w["bubble_frac"], 0.0, 0.05)


def act_s3(w, d):
    w["bath_ca_mm"] = d["set_ca_mm"]
    w["bath_c"] = min(60.0, max(4.0, d["set_bath_c"] + w["incubator_off_c"]))
    w["soak_h"] = d["set_soak_h"]


def check_s3(w, d, look):
    look("incubator display at loading, C", w["bath_c"] - w["incubator_off_c"], 24.0, 26.0)


def act_s4(w, d):
    ca = max(0.0, w["bath_ca_mm"])
    warm = min(50.0, max(-50.0, w["bath_c"] - 25.0))
    half = max(0.01, w["spacer_mm"]) / 2.0
    tau_h = 3.0 * half * half * math.exp(-0.025 * warm)
    filled = 1.0 - math.exp(-max(0.0, w["soak_h"]) / max(1e-6, tau_h))
    d["uptake"] = ca / (ca + 20.0) * filled
    w["strip_w_mm"] = d["die_mm"]
    w["strip_t_mm"] = max(0.0, w["spacer_mm"])


def check_s4(w, d, look):
    look("incubator display at unloading, C", w["bath_c"] - w["incubator_off_c"], 24.0, 26.0)
    look("soak time from the notebook clock times, h", w["soak_h"], 14.0, 20.0)
    look("edge nicks seen on the strip, mm", w["nick_mm"], 0.0, 0.5)


def act_s5(w, d):
    d["width_mm"] = w["strip_w_mm"] + w["caliper_off_mm"]
    squeezed = w["strip_t_mm"] * (1.0 - w["press_frac"])
    stack = squeezed + w["film_mm"] + w["slide_pair_mm"] + w["caliper_off_mm"]
    d["thick_mm"] = stack - d["slide_pair_entered_mm"]


def check_s5(w, d, look):
    look("calipers closed, mm", w["caliper_off_mm"], -0.03, 0.03)
    look("strip width by calipers, mm", d["width_mm"], 9.5, 10.5)
    look("strip thickness, slides subtracted, mm", d["thick_mm"], 1.8, 2.2)


def act_s6(w, d):
    d["tare_n"] = w["cell_zero_n"]


def check_s6(w, d, look):
    shown = w["cell_gain"] * w["check_mass_g"] * 0.00980665 + w["cell_zero_n"] - d["tare_n"]
    look("load readout with the 50 g weight, N", shown, 0.480, 0.500)


def act_s7(w, d):
    w["grip_gap_mm"] = max(1.0, d["set_gap_mm"] + w["gap_off_mm"])
    w["grip_bar"] = min(8.0, max(0.0, d["set_grip_bar"] + w["regulator_off_bar"]))
    w["bench_min"] = d["plan_bench_min"]


def check_s7(w, d, look):
    look("software grip separation, mm", w["grip_gap_mm"] - w["gap_off_mm"], 29.5, 30.5)
    look("grip separation by steel ruler, mm", w["grip_gap_mm"], 29.0, 31.0)
    look("grip air gauge, bar", w["grip_bar"] - w["regulator_off_bar"], 0.8, 1.2)
    look("strip alignment by eye, degrees", w["tilt_deg"], 0.0, 4.0)


def act_s8(w, d):
    shift = w["cell_zero_n"] - d["tare_n"]
    if shift >= d["set_preload_n"]:
        w["preload_n"] = 0.0
    else:
        w["slack_mm"] = 0.0
        need = (d["set_preload_n"] - shift) / max(0.001, w["cell_gain"])
        w["preload_n"] = min(10.0, max(0.0, need))
    dryness = min(1.0, max(0.0, 1.0 - w["room_rh"] / 100.0))
    d["dry_loss"] = min(0.85, 0.006 * dryness * max(0.0, w["bench_min"]))


def check_s8(w, d, look):
    shown = w["cell_gain"] * w["preload_n"] + w["cell_zero_n"] - d["tare_n"]
    look("load readout at preload, N", shown, 0.005, 0.02)
    look("room hygrometer, percent", w["room_rh"], 30.0, 65.0, stops=False)


def act_s9(w, d):
    w["speed_mm_min"] = d["set_speed_mm_min"]


def check_s9(w, d, look):
    look("crosshead speed from the encoder, mm/min", w["speed_mm_min"], 9.8, 10.2)
    look("room thermometer, C", w["room_c"], 19.0, 25.0, stops=False)
    look("grip air gauge at the end, bar", w["grip_bar"] - w["regulator_off_bar"], 0.8, 1.2, stops=False)
    minutes = d["end_strain"] * d["gauge_mm"] / max(0.001, w["speed_mm_min"])
    empty = w["cell_zero_n"] + w["cell_drift_n_min"] * minutes - d["tare_n"]
    look("load readout with the strip removed, N", min(12.0, max(-12.0, empty)), -0.02, 0.02, stops=False)


def result(w, d, effect):
    powder = max(0.0, w["polymer_g"])
    solids = powder / max(1e-9, powder + max(0.0, w["water_ml"]))
    dose = max(0.0, w["lamp_mw_cm2"]) * max(0.0, w["cure_s"]) / 1000.0
    cured = 1.0 - math.exp(-dose * max(0.0, w["initiator_ml"]) / 0.2)
    solid_part = min(1.0, max(0.0, 1.0 - w["bubble_frac"]))
    covalent = 40.0 * (solids / 0.1) ** 2.25 * cured
    ionic = 65.0 * effect * d["uptake"] * min(2.0, solids / 0.1)
    kept = 1.0 - d["dry_loss"]
    thermal = min(1.5, max(0.05, 1.0 - 0.01 * (w["room_c"] - 22.0)))
    length = max(0.1, w["grip_gap_mm"])
    speed = max(0.001, w["speed_mm_min"])
    travel = max(0.0, w["travel_gain"])
    rate = max(1e-6, speed * travel / length * 3.0)
    modulus = (covalent + ionic) * solid_part ** 2 * kept ** -2.25 * thermal * rate ** 0.05
    modulus = max(1e-6, modulus)
    area = max(1e-6, max(0.0, w["strip_w_mm"]) * max(0.0, w["strip_t_mm"]) * kept)
    tilt = min(45.0, abs(w["tilt_deg"]))
    stiffness = modulus * 0.001 * area * math.cos(math.radians(tilt)) ** 2
    pressure = max(0.0, w["grip_bar"])
    crush = min(1.0, (2.0 / max(0.01, pressure)) ** 2)
    break_strain = 0.6 * crush / ((1.0 + max(0.0, w["nick_mm"])) * (1.0 + tilt / 10.0))
    hold = 1.5 * pressure
    pre_strain = max(0.0, w["preload_n"]) / stiffness
    readings = []
    for nominal in (d["fit_low"], d["fit_high"]):
        position = nominal * d["gauge_mm"]
        stretch = max(0.0, position * travel - max(0.0, w["slack_mm"]))
        strain = stretch / length + pre_strain
        force = 0.0 if strain > break_strain else min(hold, stiffness * strain)
        shown = w["cell_gain"] * force + w["cell_zero_n"] + w["cell_drift_n_min"] * position / speed - d["tare_n"]
        readings.append(min(12.0, max(-12.0, shown)))
    entered_area = max(0.01, d["width_mm"]) * max(0.01, d["thick_mm"])
    return (readings[1] - readings[0]) / (d["fit_high"] - d["fit_low"]) / entered_area * 1000.0


FLAT = 60.0
