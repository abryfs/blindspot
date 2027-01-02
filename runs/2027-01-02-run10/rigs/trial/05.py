NAME = "Stopped-flow enzyme kinetics"
SUMMARY = "A stopped-flow spectrophotometer mixes a dehydrogenase with a smaller amount of NADH in milliseconds and follows the loss of absorbance at 340 nm. Shots without and then with a candidate activator are each fitted to a single exponential. The result is the increase in observed rate constant with the activator, in per second."
STEPS = [
    {"id": "s1", "does": "Warm up the lamp, set the monochromator to 340 nm and the circulator to 25 C, then store the detector dark level and the buffer blank"},
    {"id": "s2", "does": "Adjust the buffer to pH 7.5 and dilute the enzyme stock into it"},
    {"id": "s3", "does": "Dilute NADH and split it into a reference portion with DMSO and a portion with the activator in DMSO"},
    {"id": "s4", "does": "Load the enzyme and the reference NADH into the drive syringes, flush the lines, clear bubbles and let them reach temperature"},
    {"id": "s5", "does": "Fire the reference shots, average the traces and fit the reference rate constant"},
    {"id": "s6", "does": "Change the NADH syringe to the portion with activator and flush the line"},
    {"id": "s7", "does": "Fire the activator shots, average and fit the traces, and read the increase in rate constant over the reference"},
]


def start():
    w = {
        "cell_temp_c": 21.0,
        "bath_sensor_off_c": 0.0,
        "block_probe_off_c": 0.0,
        "wavelength_off_nm": 0.0,
        "lamp_level": 1.0,
        "detector_dark_v": 0.02,
        "stray_light_frac": 0.002,
        "buffer_ph": 7.0,
        "ph_meter_off": 0.0,
        "enzyme_stock_um": 400.0,
        "enzyme_pipette_gain": 1.0,
        "enzyme_um": 0.0,
        "enzyme_active_frac": 0.9,
        "nadh_stock_um": 2000.0,
        "nadh_um": 0.0,
        "activator_stock_mm": 10.0,
        "activator_um": 0.0,
        "activator_dissolved_frac": 0.98,
        "dmso_extra_pct": 0.0,
        "line_flush_ul": 0.0,
        "bubble_ul": 0.0,
        "sample_lag_c": 0.0,
        "regulator_off_bar": 0.0,
        "plunger_leak_frac": 0.0,
        "shot_volume_ul": 120.0,
        "trigger_late_ms": 0.0,
        "clock_scale": 1.0,
        "swap_flush_ul": 0.0,
        "swap_bubble_ul": 0.0,
        "activator_adsorbed_frac": 0.02,
        "mixer_blocked_frac": 0.0,
        "room_light_v": 0.0,
        "scatter_rise_a_per_s": 0.0,
    }
    d = {
        "set_temp_c": 25.0,
        "detector_gain_v": 8.0,
        "dark_stored_v": 0.0,
        "blank_stored_v": 8.0,
        "set_ph": 7.5,
        "enzyme_ul": 200.0,
        "nadh_ul": 20.0,
        "activator_ul": 20.0,
        "final_ul": 2000.0,
        "set_flush_ul": 400.0,
        "wait_min": 10.0,
        "set_drive_bar": 8.0,
        "ref_start_a": 0.0,
        "k_ref": 0.0,
        "shots_planned": 5.0,
        "ref_shots_done": 0.0,
        "act_shots_done": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["cell_temp_c", "bath_sensor_off_c", "block_probe_off_c", "wavelength_off_nm", "lamp_level", "detector_dark_v", "stray_light_frac"],
    "s2": ["buffer_ph", "ph_meter_off", "enzyme_stock_um", "enzyme_pipette_gain", "enzyme_um", "enzyme_active_frac"],
    "s3": ["nadh_stock_um", "nadh_um", "activator_stock_mm", "activator_um", "activator_dissolved_frac", "dmso_extra_pct"],
    "s4": ["line_flush_ul", "bubble_ul", "sample_lag_c"],
    "s5": ["regulator_off_bar", "plunger_leak_frac", "shot_volume_ul", "trigger_late_ms", "clock_scale"],
    "s6": ["swap_flush_ul", "swap_bubble_ul", "activator_adsorbed_frac"],
    "s7": ["mixer_blocked_frac", "room_light_v", "scatter_rise_a_per_s"],
}
TYPICAL = {
    "cell_temp_c": 0.2,
    "bath_sensor_off_c": 0.2,
    "block_probe_off_c": 0.2,
    "wavelength_off_nm": 1.0,
    "lamp_level": 0.02,
    "detector_dark_v": 0.01,
    "stray_light_frac": 0.001,
    "buffer_ph": 0.05,
    "ph_meter_off": 0.05,
    "enzyme_stock_um": 20.0,
    "enzyme_pipette_gain": 0.02,
    "enzyme_um": 1.5,
    "enzyme_active_frac": 0.05,
    "nadh_stock_um": 60.0,
    "nadh_um": 0.6,
    "activator_stock_mm": 0.5,
    "activator_um": 4.0,
    "activator_dissolved_frac": 0.02,
    "dmso_extra_pct": 0.1,
    "line_flush_ul": 30.0,
    "bubble_ul": 0.2,
    "sample_lag_c": 0.3,
    "regulator_off_bar": 0.2,
    "plunger_leak_frac": 0.01,
    "shot_volume_ul": 5.0,
    "trigger_late_ms": 0.2,
    "clock_scale": 0.002,
    "swap_flush_ul": 30.0,
    "swap_bubble_ul": 0.2,
    "activator_adsorbed_frac": 0.03,
    "mixer_blocked_frac": 0.02,
    "room_light_v": 0.02,
    "scatter_rise_a_per_s": 0.005,
}
DRIFTS = [
    "cell_temp_c",
    "wavelength_off_nm",
    "lamp_level",
    "detector_dark_v",
    "enzyme_active_frac",
    "nadh_um",
    "activator_dissolved_frac",
    "bubble_ul",
    "regulator_off_bar",
    "plunger_leak_frac",
    "swap_bubble_ul",
    "activator_adsorbed_frac",
]
LIMITS = {
    "cell_temp_c": [2.0, 90.0],
    "bath_sensor_off_c": [-20.0, 20.0],
    "block_probe_off_c": [-20.0, 20.0],
    "wavelength_off_nm": [-140.0, 400.0],
    "lamp_level": [0.0, 2.0],
    "detector_dark_v": [0.0, 10.0],
    "stray_light_frac": [0.0, 1.0],
    "buffer_ph": [0.0, 14.0],
    "ph_meter_off": [-3.0, 3.0],
    "enzyme_stock_um": [0.0, 2000.0],
    "enzyme_pipette_gain": [0.0, 2.0],
    "enzyme_um": [0.0, 2000.0],
    "enzyme_active_frac": [0.0, 1.0],
    "nadh_stock_um": [0.0, 20000.0],
    "nadh_um": [0.0, 20000.0],
    "activator_stock_mm": [0.0, 100.0],
    "activator_um": [0.0, 100000.0],
    "activator_dissolved_frac": [0.0, 1.0],
    "dmso_extra_pct": [-1.0, 99.0],
    "line_flush_ul": [0.0, 2000.0],
    "bubble_ul": [0.0, 200.0],
    "sample_lag_c": [-88.0, 40.0],
    "regulator_off_bar": [-8.0, 4.0],
    "plunger_leak_frac": [0.0, 1.0],
    "shot_volume_ul": [0.0, 500.0],
    "trigger_late_ms": [-10.0, 100.0],
    "clock_scale": [0.5, 2.0],
    "swap_flush_ul": [0.0, 2000.0],
    "swap_bubble_ul": [0.0, 200.0],
    "activator_adsorbed_frac": [0.0, 1.0],
    "mixer_blocked_frac": [0.0, 1.0],
    "room_light_v": [0.0, 10.0],
    "scatter_rise_a_per_s": [0.0, 5.0],
}


def act_s1(w, d):
    w["cell_temp_c"] = min(90.0, max(2.0, d["set_temp_c"] + w["bath_sensor_off_c"]))
    d["dark_stored_v"] = min(10.0, max(0.0, w["detector_dark_v"]))
    d["blank_stored_v"] = min(10.0, max(0.0, d["detector_gain_v"] * w["lamp_level"] + w["detector_dark_v"]))


def check_s1(w, d, look):
    look("circulator display, C", w["cell_temp_c"] - w["bath_sensor_off_c"], 24.7, 25.3)
    look("cell block probe, C", w["cell_temp_c"] + w["block_probe_off_c"], 24.3, 25.7)
    look("detector dark level, V", d["dark_stored_v"], -0.05, 0.1)
    look("detector voltage on buffer, V", d["blank_stored_v"], 7.0, 9.0)


def act_s2(w, d):
    w["buffer_ph"] = min(14.0, max(0.0, d["set_ph"] - w["ph_meter_off"]))
    w["enzyme_um"] = max(0.0, w["enzyme_stock_um"] * w["enzyme_pipette_gain"] * d["enzyme_ul"] / d["final_ul"])


def check_s2(w, d, look):
    look("pH meter in the buffer", w["buffer_ph"] + w["ph_meter_off"], 7.45, 7.55)
    look("enzyme A280 on the bench spectrophotometer", 0.045 * w["enzyme_um"], 1.5, 2.1)


def act_s3(w, d):
    w["nadh_um"] = max(0.0, w["nadh_stock_um"] * d["nadh_ul"] / d["final_ul"])
    w["activator_um"] = max(0.0, w["activator_stock_mm"] * 1000.0 * d["activator_ul"] / d["final_ul"])


def check_s3(w, d, look):
    look("NADH A340 on the bench spectrophotometer", 0.00622 * w["nadh_um"], 0.11, 0.14)
    look("activator solution turbidity, A600", 0.002 * w["activator_um"] * (1.0 - w["activator_dissolved_frac"]), -0.01, 0.03, stops=False)


def act_s4(w, d):
    w["line_flush_ul"] = d["set_flush_ul"]
    w["sample_lag_c"] = (4.0 - w["cell_temp_c"]) * math.exp(-d["wait_min"] / 2.5)


def check_s4(w, d, look):
    look("flushed volume from ram travel, ul", w["line_flush_ul"], 320.0, 480.0)
    look("absorbance jump after a test push, A", 0.003 * w["bubble_ul"], -0.002, 0.003)


def act_s5(w, d):
    temp = min(100.0, max(-5.0, w["cell_temp_c"] + w["sample_lag_c"]))
    heat = 2.0 ** ((temp - 25.0) / 10.0) / (1.0 + math.exp((temp - 50.0) / 2.0))
    ph = min(14.0, max(0.0, w["buffer_ph"]))
    acid = 1.063 / (1.0 + 10.0 ** (6.0 - ph) + 10.0 ** (ph - 9.0))
    leak = min(1.0, max(0.0, w["plunger_leak_frac"]))
    fresh = 1.0 - math.exp(-min(10000.0, max(0.0, w["shot_volume_ul"])) / 25.0)
    filled = 1.0 - math.exp(-min(10000.0, max(0.0, w["line_flush_ul"])) / 80.0)
    enzyme = max(0.0, w["enzyme_um"]) * min(1.0, max(0.0, w["enzyme_active_frac"])) * (1.0 - leak) / (2.0 - leak) * fresh * filled
    nadh = max(0.0, w["nadh_um"]) / (2.0 - leak) * fresh * filled
    k = 60.0 * heat * acid * enzyme / (enzyme + 5.0)
    used = min(1.0, enzyme / max(nadh, 1e-9))
    pressure = max(0.05, d["set_drive_bar"] + w["regulator_off_bar"])
    dead = 0.002 / math.sqrt(pressure / 8.0)
    eps = 0.00622 * math.exp(-0.5 * (min(500.0, abs(w["wavelength_off_nm"])) / 25.0) ** 2)
    stray = min(1.0, max(0.0, w["stray_light_frac"]))
    span = max(1e-6, d["blank_stored_v"] - d["dark_stored_v"])
    means = []
    for j in range(3):
        total = 0.0
        for i in range(12):
            t = 0.002 + (12 * j + i + 0.5) * 0.001
            real = max(0.0, t * w["clock_scale"] + w["trigger_late_ms"] / 1000.0)
            left = 1.0 - used + used * math.exp(-min(700.0, k * (real + dead)))
            a = eps * nadh * left + 0.003 * max(0.0, w["bubble_ul"]) * math.exp(-min(700.0, real / 0.01))
            light = (1.0 - stray) * 10.0 ** (-min(6.0, max(0.0, a))) + stray
            volts = min(10.0, max(0.0, d["detector_gain_v"] * w["lamp_level"] * light + w["detector_dark_v"]))
            total += -math.log10(max(1e-6, (volts - d["dark_stored_v"]) / span))
        means.append(total / 12.0)
    first = means[0] - means[1]
    second = means[1] - means[2]
    fitted = 0.0
    if first * second > 0.0 and abs(first) > 1e-7 and abs(second) > 1e-7:
        fitted = min(1000.0, max(0.0, math.log(first / second) / 0.012))
    d["ref_start_a"] = means[0]
    d["k_ref"] = fitted
    d["ref_shots_done"] = d["shots_planned"]


def check_s5(w, d, look):
    pressure = max(0.05, d["set_drive_bar"] + w["regulator_off_bar"])
    flow = 10.0 * math.sqrt(pressure / 8.0)
    look("cell block probe during reference shots, C", w["cell_temp_c"] + w["block_probe_off_c"], 24.3, 25.7)
    look("drive time from ram position trace, ms", w["shot_volume_ul"] / flow, 10.0, 14.0)
    look("early absorbance of reference trace, A", d["ref_start_a"], 0.025, 0.055)
    look("fitted reference rate constant, per s", d["k_ref"], 33.0, 60.0)


def act_s6(w, d):
    w["swap_flush_ul"] = d["set_flush_ul"]
    w["sample_lag_c"] = 0.3 * w["sample_lag_c"]


def check_s6(w, d, look):
    look("flushed volume after syringe change from ram travel, ul", w["swap_flush_ul"], 320.0, 480.0)
    look("absorbance jump after a test push, A", 0.003 * (w["bubble_ul"] + w["swap_bubble_ul"]), -0.002, 0.003)


def act_s7(w, d):
    d["act_shots_done"] = d["shots_planned"]


def check_s7(w, d, look):
    pressure = max(0.05, d["set_drive_bar"] + w["regulator_off_bar"])
    flow = 10.0 * math.sqrt(pressure / 8.0)
    resting = min(10.0, max(0.0, d["detector_gain_v"] * w["lamp_level"] + w["detector_dark_v"] + w["room_light_v"]))
    look("cell block probe during activator shots, C", w["cell_temp_c"] + w["block_probe_off_c"], 24.3, 25.7)
    look("drive time from ram position trace, ms", w["shot_volume_ul"] / flow, 10.0, 14.0)
    look("detector voltage between shots, V", resting, 7.0, 9.0, stops=False)


def result(w, d, effect):
    temp = min(100.0, max(-5.0, w["cell_temp_c"] + w["sample_lag_c"]))
    heat = 2.0 ** ((temp - 25.0) / 10.0) / (1.0 + math.exp((temp - 50.0) / 2.0))
    ph = min(14.0, max(0.0, w["buffer_ph"]))
    acid = 1.063 / (1.0 + 10.0 ** (6.0 - ph) + 10.0 ** (ph - 9.0))
    leak = min(1.0, max(0.0, w["plunger_leak_frac"]))
    fresh = 1.0 - math.exp(-min(10000.0, max(0.0, w["shot_volume_ul"])) / 25.0)
    swapped = 1.0 - math.exp(-min(10000.0, max(0.0, w["swap_flush_ul"])) / 80.0)
    enzyme = max(0.0, w["enzyme_um"]) * min(1.0, max(0.0, w["enzyme_active_frac"])) * (1.0 - leak) / (2.0 - leak) * fresh
    nadh = max(0.0, w["nadh_um"]) / (2.0 - leak) * fresh
    free = min(1.0, max(0.0, w["activator_dissolved_frac"])) * (1.0 - min(1.0, max(0.0, w["activator_adsorbed_frac"])))
    activator = max(0.0, w["activator_um"]) * free * swapped * fresh / (2.0 - leak)
    solvent = min(1.05, max(0.0, 1.0 - 0.05 * w["dmso_extra_pct"]))
    k = 60.0 * heat * acid * solvent * enzyme / (enzyme + 5.0)
    k = k * (1.0 + effect * activator / (activator + 5.0))
    k = k / (1.0 + k * 0.02 * min(1.0, max(0.0, w["mixer_blocked_frac"])))
    used = min(1.0, enzyme / max(nadh, 1e-9))
    pressure = max(0.05, d["set_drive_bar"] + w["regulator_off_bar"])
    dead = 0.002 / math.sqrt(pressure / 8.0)
    eps = 0.00622 * math.exp(-0.5 * (min(500.0, abs(w["wavelength_off_nm"])) / 25.0) ** 2)
    stray = min(1.0, max(0.0, w["stray_light_frac"]))
    bubbles = max(0.0, w["bubble_ul"]) + max(0.0, w["swap_bubble_ul"])
    span = max(1e-6, d["blank_stored_v"] - d["dark_stored_v"])
    means = []
    for j in range(3):
        total = 0.0
        for i in range(12):
            t = 0.002 + (12 * j + i + 0.5) * 0.001
            real = max(0.0, t * w["clock_scale"] + w["trigger_late_ms"] / 1000.0)
            left = 1.0 - used + used * math.exp(-min(700.0, k * (real + dead)))
            a = eps * nadh * left + 0.003 * bubbles * math.exp(-min(700.0, real / 0.01)) + w["scatter_rise_a_per_s"] * real
            light = (1.0 - stray) * 10.0 ** (-min(6.0, max(0.0, a))) + stray
            volts = min(10.0, max(0.0, d["detector_gain_v"] * w["lamp_level"] * light + w["detector_dark_v"] + w["room_light_v"]))
            total += -math.log10(max(1e-6, (volts - d["dark_stored_v"]) / span))
        means.append(total / 12.0)
    first = means[0] - means[1]
    second = means[1] - means[2]
    fitted = 0.0
    if first * second > 0.0 and abs(first) > 1e-7 and abs(second) > 1e-7:
        fitted = min(1000.0, max(0.0, math.log(first / second) / 0.012))
    return fitted - d["k_ref"]


FLAT = 20.0
