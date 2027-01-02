NAME = "Heat-flux DSC of nucleated PLA film"
SUMMARY = "A heat-flux differential scanning calorimeter runs a heat-cool-heat cycle on a crimped pan of polylactide film containing a nucleating agent. The melting endotherm of the second heating is integrated and converted to percent crystallinity using the indium calibration and the weighed mass. The result is the gain in crystallinity, in percentage points, over the stored value for untreated film run by the same method."
STEPS = [
    {"id": "s1", "does": "Start the nitrogen purge and the refrigerated cooler and let the cell settle"},
    {"id": "s2", "does": "Run the indium standard and store the cell constant and temperature correction"},
    {"id": "s3", "does": "Tare an empty aluminium pan and weigh about 8 mg of film into it"},
    {"id": "s4", "does": "Crimp the lid on, reweigh the pan and pick a matching empty reference pan"},
    {"id": "s5", "does": "Place the sample and reference pans on the sensor and close the cell"},
    {"id": "s6", "does": "Heat to 200 C and hold for 3 minutes to erase the thermal history"},
    {"id": "s7", "does": "Cool at 10 C/min to 0 C so that the film crystallizes"},
    {"id": "s8", "does": "Heat again at 10 C/min, integrate the melting peak and read the crystallinity gain"},
]


def start():
    w = {
        "purge_ml_min": 0.0,
        "rotameter_error_frac": 0.0,
        "purge_oxygen_ppm": 5.0,
        "cooler_c": 20.0,
        "cooler_short_c": 0.0,
        "cell_residue_mg": 0.0,
        "sensor_uv_per_mw": 5.0,
        "thermocouple_offset_c": 0.4,
        "clock_fast_frac": 0.0,
        "indium_mg": 5.0,
        "indium_pan_gap_um": 0.0,
        "pan_mg": 50.0,
        "scoop_over_mg": 0.0,
        "sample_mg": 0.0,
        "balance_zero_mg": 0.0,
        "balance_span": 1.0,
        "film_water_frac": 0.001,
        "film_filler_frac": 0.02,
        "crimp_loss_mg": 0.0,
        "pan_gap_um": 0.0,
        "lid_leak_frac": 0.05,
        "ref_pan_mg": 50.0,
        "pan_offset_mm": 0.0,
        "ref_offset_mm": 0.0,
        "cell_lid_gap_mm": 0.0,
        "sensor_zero_uv": 0.0,
        "melt_c": 25.0,
        "furnace_short_c": 0.0,
        "hold_min": 0.0,
        "cool_rate_c_min": 0.0,
        "cool_stop_short_c": 0.0,
        "cool_end_c": 25.0,
        "heat_rate_c_min": 0.0,
        "baseline_bow_mw": 0.0,
        "pan_shift_mj": 0.0,
    }
    d = {
        "purge_set_ml_min": 50.0,
        "cooler_set_c": -90.0,
        "indium_entered_mg": 5.0,
        "last_uv_per_mw": 5.0,
        "uv_per_mw": 5.0,
        "indium_onset_raw_c": 156.6,
        "temp_corr_c": 0.0,
        "sample_target_mg": 8.0,
        "pan_tare_mg": 0.0,
        "entered_mg": 0.0,
        "entered_polymer_frac": 0.98,
        "crimped_gross_mg": 0.0,
        "melt_set_c": 200.0,
        "hold_set_min": 3.0,
        "erased_frac": 0.0,
        "intact_frac": 1.0,
        "cool_set_c_min": 10.0,
        "cool_end_set_c": 0.0,
        "growth_plain": 0.0,
        "growth_nucleated": 0.0,
        "heat_set_c_min": 10.0,
        "window_c": 50.0,
        "control_pct": 8.0,
    }
    return w, d


OWNS = {
    "s1": ["purge_ml_min", "rotameter_error_frac", "purge_oxygen_ppm", "cooler_c", "cooler_short_c", "cell_residue_mg"],
    "s2": ["sensor_uv_per_mw", "thermocouple_offset_c", "clock_fast_frac", "indium_mg", "indium_pan_gap_um"],
    "s3": ["pan_mg", "scoop_over_mg", "sample_mg", "balance_zero_mg", "balance_span", "film_water_frac", "film_filler_frac"],
    "s4": ["crimp_loss_mg", "pan_gap_um", "lid_leak_frac", "ref_pan_mg"],
    "s5": ["pan_offset_mm", "ref_offset_mm", "cell_lid_gap_mm", "sensor_zero_uv"],
    "s6": ["melt_c", "furnace_short_c", "hold_min"],
    "s7": ["cool_rate_c_min", "cool_stop_short_c", "cool_end_c"],
    "s8": ["heat_rate_c_min", "baseline_bow_mw", "pan_shift_mj"],
}

TYPICAL = {
    "purge_ml_min": 2.0,
    "rotameter_error_frac": 0.04,
    "purge_oxygen_ppm": 5.0,
    "cooler_c": 1.5,
    "cooler_short_c": 1.5,
    "cell_residue_mg": 0.02,
    "sensor_uv_per_mw": 0.05,
    "thermocouple_offset_c": 0.2,
    "clock_fast_frac": 0.0001,
    "indium_mg": 0.03,
    "indium_pan_gap_um": 2.0,
    "pan_mg": 0.1,
    "scoop_over_mg": 0.15,
    "sample_mg": 0.03,
    "balance_zero_mg": 0.01,
    "balance_span": 0.0005,
    "film_water_frac": 0.001,
    "film_filler_frac": 0.002,
    "crimp_loss_mg": 0.02,
    "pan_gap_um": 5.0,
    "lid_leak_frac": 0.02,
    "ref_pan_mg": 0.1,
    "pan_offset_mm": 0.2,
    "ref_offset_mm": 0.2,
    "cell_lid_gap_mm": 0.05,
    "sensor_zero_uv": 0.1,
    "melt_c": 0.3,
    "furnace_short_c": 0.3,
    "hold_min": 0.05,
    "cool_rate_c_min": 0.1,
    "cool_stop_short_c": 0.5,
    "cool_end_c": 0.5,
    "heat_rate_c_min": 0.1,
    "baseline_bow_mw": 0.01,
    "pan_shift_mj": 1.0,
}

DRIFTS = [
    "purge_ml_min",
    "purge_oxygen_ppm",
    "cooler_c",
    "cell_residue_mg",
    "sensor_uv_per_mw",
    "thermocouple_offset_c",
    "clock_fast_frac",
    "balance_zero_mg",
    "balance_span",
    "pan_gap_um",
    "lid_leak_frac",
    "pan_offset_mm",
    "ref_offset_mm",
    "cell_lid_gap_mm",
    "sensor_zero_uv",
    "baseline_bow_mw",
]


def act_s1(w, d):
    w["purge_ml_min"] = d["purge_set_ml_min"] / max(0.05, 1.0 + w["rotameter_error_frac"])
    w["cooler_c"] = d["cooler_set_c"] + w["cooler_short_c"]


def check_s1(w, d, look):
    look("purge rotameter, ml/min", w["purge_ml_min"] * (1.0 + w["rotameter_error_frac"]), 45.0, 55.0)
    look("cooler flange temperature, C", w["cooler_c"], -95.0, -80.0)


def act_s2(w, d):
    sens = max(0.0, w["sensor_uv_per_mw"] * (1.0 - 0.001 * (w["purge_ml_min"] - 50.0)))
    gap = max(0.0, w["indium_pan_gap_um"])
    heat_mj = max(0.0, w["indium_mg"]) * 28.6
    area_uvs = heat_mj * sens / (1.0 + gap / 200.0) * (1.0 + w["clock_fast_frac"])
    d["uv_per_mw"] = area_uvs / (d["indium_entered_mg"] * 28.6)
    d["indium_onset_raw_c"] = 156.6 + w["thermocouple_offset_c"] + 0.01 * gap
    d["temp_corr_c"] = 156.6 - d["indium_onset_raw_c"]


def check_s2(w, d, look):
    look("cell constant over last month's value", d["uv_per_mw"] / d["last_uv_per_mw"], 0.95, 1.05)
    look("indium onset before correction, C", d["indium_onset_raw_c"], 155.1, 158.1)


def act_s3(w, d):
    span = max(0.01, w["balance_span"])
    d["pan_tare_mg"] = w["balance_zero_mg"] + w["balance_span"] * w["pan_mg"]
    w["sample_mg"] = max(0.0, (d["sample_target_mg"] + w["scoop_over_mg"] - w["balance_zero_mg"]) / span)
    d["entered_mg"] = w["balance_zero_mg"] + w["balance_span"] * w["sample_mg"]


def check_s3(w, d, look):
    look("20 mg check weight on the balance, mg", w["balance_zero_mg"] + w["balance_span"] * 20.0, 19.95, 20.05)
    look("net film mass on the balance, mg", d["entered_mg"], 7.0, 9.0)


def act_s4(w, d):
    w["sample_mg"] = max(0.0, w["sample_mg"] - w["crimp_loss_mg"])
    d["crimped_gross_mg"] = w["balance_zero_mg"] + w["balance_span"] * (w["pan_mg"] + w["sample_mg"])


def check_s4(w, d, look):
    look("crimped pan weight less tare and film, mg", d["crimped_gross_mg"] - d["pan_tare_mg"] - d["entered_mg"], -0.1, 0.1)
    ref_reading = w["balance_zero_mg"] + w["balance_span"] * w["ref_pan_mg"]
    look("reference pan less sample pan, mg", ref_reading - d["pan_tare_mg"], -0.5, 0.5)


def act_s5(w, d):
    pass


def check_s5(w, d, look):
    standby_mw = 0.1 * (abs(w["pan_offset_mm"]) - abs(w["ref_offset_mm"])) + 0.01 * (w["pan_mg"] - w["ref_pan_mg"]) + 0.2 * w["cell_lid_gap_mm"]
    signal_uv = standby_mw * w["sensor_uv_per_mw"] + w["sensor_zero_uv"]
    look("standby heat flow with pans loaded, mW", signal_uv / max(0.01, d["uv_per_mw"]), -0.3, 0.3)


def act_s6(w, d):
    w["melt_c"] = d["melt_set_c"] - w["thermocouple_offset_c"] - d["temp_corr_c"] - w["furnace_short_c"]
    w["hold_min"] = d["hold_set_min"] / max(0.05, 1.0 + w["clock_fast_frac"])
    hold = max(0.0, w["hold_min"])
    melted = max(0.0, min(1.0, (w["melt_c"] - 165.0) / 15.0))
    d["erased_frac"] = melted * min(1.0, hold / 2.0)
    purge = max(0.0, min(500.0, w["purge_ml_min"]))
    ingress = 200000.0 * math.exp(-purge / 5.0) + 500.0 * max(0.0, w["cell_lid_gap_mm"])
    oxygen = max(0.0, min(210000.0, w["purge_oxygen_ppm"] + ingress))
    leak = max(0.0, min(1.0, w["lid_leak_frac"]))
    hotter = max(-200.0, min(200.0, w["melt_c"] - 200.0))
    rate = 0.002 * math.pow(2.0, hotter / 10.0) * (1.0 + oxygen * leak / 100.0)
    d["intact_frac"] = math.exp(-min(50.0, rate * hold))
    w["sample_mg"] = max(0.0, w["sample_mg"] * (1.0 - 0.5 * leak * (1.0 - d["intact_frac"])))


def check_s6(w, d, look):
    look("sample temperature display during the hold, C", w["melt_c"] + w["thermocouple_offset_c"] + d["temp_corr_c"], 198.0, 202.0)
    look("hold length in the run file, min", w["hold_min"] * (1.0 + w["clock_fast_frac"]), 2.8, 3.2, stops=False)


def act_s7(w, d):
    capacity = (30.0 - w["cooler_c"]) / 6.0
    w["cool_rate_c_min"] = max(0.1, min(capacity, d["cool_set_c_min"] * (1.0 + w["clock_fast_frac"])))
    wanted = d["cool_end_set_c"] - w["thermocouple_offset_c"] - d["temp_corr_c"] + w["cool_stop_short_c"]
    w["cool_end_c"] = max(wanted, w["cooler_c"] + 15.0)
    rate = w["cool_rate_c_min"]
    complete = max(0.0, min(1.0, (130.0 - w["cool_end_c"]) / 50.0))
    d["growth_plain"] = complete / (1.0 + (rate / 6.0) * (rate / 6.0))
    d["growth_nucleated"] = complete / (1.0 + (rate / 25.0) * (rate / 25.0))


def check_s7(w, d, look):
    look("mean cooling rate from the trace, C/min", w["cool_rate_c_min"] / max(0.05, 1.0 + w["clock_fast_frac"]), 9.5, 10.5)
    look("temperature display at the end of cooling, C", w["cool_end_c"] + w["thermocouple_offset_c"] + d["temp_corr_c"], -3.0, 3.0)


def act_s8(w, d):
    w["heat_rate_c_min"] = d["heat_set_c_min"] * (1.0 + w["clock_fast_frac"])


def check_s8(w, d, look):
    rate_shown = w["heat_rate_c_min"] / max(0.05, 1.0 + w["clock_fast_frac"])
    look("mean heating rate from the trace, C/min", rate_shown, 9.5, 10.5)
    onset = 168.0 + w["thermocouple_offset_c"] + d["temp_corr_c"] + 0.01 * max(0.0, w["pan_gap_um"])
    look("melting onset from the trace, C", onset, 165.0, 171.0, stops=False)
    bow_mw = w["baseline_bow_mw"] - 0.3 * max(0.0, w["cell_residue_mg"]) + 0.02 * w["cell_lid_gap_mm"]
    look("baseline curvature beside the peak, mW", bow_mw * w["sensor_uv_per_mw"] / max(0.01, d["uv_per_mw"]), -0.1, 0.1, stops=False)
    gross = w["balance_zero_mg"] + w["balance_span"] * (w["pan_mg"] + w["sample_mg"])
    look("pan weight change over the run, mg", gross - d["crimped_gross_mg"], -0.1, 0.1, stops=False)


def result(w, d, effect):
    grown = 30.0 * d["growth_plain"] + 31.3 * effect * d["growth_nucleated"]
    crystal_pct = d["erased_frac"] * grown + (1.0 - d["erased_frac"]) * 5.0
    crystal_pct = max(0.0, min(100.0, crystal_pct)) * d["intact_frac"]
    polymer_frac = max(0.0, min(1.0, 1.0 - w["film_water_frac"] - w["film_filler_frac"]))
    heat_mj = crystal_pct / 100.0 * 93.0 * max(0.0, w["sample_mg"]) * polymer_frac
    offset = w["pan_offset_mm"]
    capture = 1.0 / (1.0 + max(0.0, w["pan_gap_um"]) / 200.0 + 0.05 * offset * offset)
    window_s = 60.0 * d["window_c"] / max(0.1, w["heat_rate_c_min"])
    bow_mw = w["baseline_bow_mw"] - 0.3 * max(0.0, w["cell_residue_mg"]) + 0.02 * w["cell_lid_gap_mm"]
    sensed_mj = heat_mj * capture + 0.67 * bow_mw * window_s + w["pan_shift_mj"]
    sens = max(0.0, w["sensor_uv_per_mw"] * (1.0 - 0.001 * (w["purge_ml_min"] - 50.0)))
    area_uvs = sensed_mj * sens * (1.0 + w["clock_fast_frac"])
    measured_mj = area_uvs / max(0.01, d["uv_per_mw"])
    entered_polymer_mg = max(0.01, d["entered_mg"] * d["entered_polymer_frac"])
    measured_pct = 100.0 * measured_mj / (93.0 * entered_polymer_mg)
    return measured_pct - d["control_pct"]


FLAT = 10.0
