NAME = "Blood gas analyser, arterial pO2"
SUMMARY = "Arterial blood is drawn from a ventilated rat with injured lungs, treated or untreated, and run on a bench blood gas analyser with a Clark pO2 electrode at 37 C. The electrode is calibrated on two humidified gases and checked with a control ampoule before the sample is run. The result is the arterial pO2 in mmHg, corrected to the entered body temperature; a working treatment raises it."
STEPS = [
    {"id": "s1", "does": "Warm the measuring chamber to 37 C and read the built-in barometer"},
    {"id": "s2", "does": "Calibrate the pO2 electrode on the zero gas and the 20 percent oxygen gas"},
    {"id": "s3", "does": "Open a quality control ampoule and run it against its assigned range"},
    {"id": "s4", "does": "Note inspired oxygen and body temperature, clear the arterial line and draw 1 ml into a heparin syringe"},
    {"id": "s5", "does": "Expel the air, cap the syringe and turn it to mix the heparin"},
    {"id": "s6", "does": "Carry the capped syringe to the analyser at room temperature"},
    {"id": "s7", "does": "Enter the body temperature and let the analyser aspirate the sample"},
    {"id": "s8", "does": "Let the electrode settle and read the temperature corrected pO2"},
]

def start():
    w = {
        "chamber_c": 22.0,
        "thermistor_err_c": 0.0,
        "warm_min": 60.0,
        "baro_mmhg": 760.0,
        "baro_err_mmhg": 0.0,
        "gas_hi_o2_frac": 0.20,
        "gas_lo_o2_frac": 0.0,
        "gas_humid_frac": 1.0,
        "electrode_pa_per_mmhg": 12.0,
        "electrode_zero_pa": 5.0,
        "electrode_tau_s": 8.0,
        "qc_po2_mmhg": 100.0,
        "qc_ampoule_c": 25.0,
        "qc_air_frac": 0.02,
        "inspired_o2_frac": 0.30,
        "o2_monitor_err_frac": 0.0,
        "body_c": 37.0,
        "body_probe_err_c": 0.0,
        "venous_frac": 0.0,
        "flush_frac": 0.01,
        "drawn_ml": 1.0,
        "heparin_iu": 50.0,
        "bubble_ml": 0.01,
        "mix_turns": 10.0,
        "clot_frac": 0.0,
        "delay_min": 8.0,
        "syringe_c": 22.0,
        "wall_leak_per_min": 0.0005,
        "label_clock_err_min": 0.0,
        "pump_gain": 1.0,
        "aspirated_ul": 0.0,
        "intake_air_frac": 0.0,
        "rinse_left_frac": 0.01,
        "entry_err_c": 0.0,
        "read_s": 60.0,
        "amp_shift_pa": 0.0,
        "preheat_tau_s": 10.0,
    }
    d = {
        "chamber_set_c": 37.0,
        "baro_read_mmhg": 760.0,
        "label_hi_frac": 0.20,
        "label_lo_frac": 0.0,
        "cal_gas_s": 90.0,
        "cal_slope_pa_per_mmhg": 12.0,
        "cal_zero_pa": 5.0,
        "probe_read_c": 37.0,
        "drawn_gain": 1.0,
        "held_air_frac": 0.0,
        "held_loss_mmhg": 0.0,
        "aspirate_set_ul": 95.0,
        "entered_body_c": 37.0,
    }
    return w, d

OWNS = {
    "s1": ["chamber_c", "thermistor_err_c", "warm_min", "baro_mmhg", "baro_err_mmhg"],
    "s2": ["gas_hi_o2_frac", "gas_lo_o2_frac", "gas_humid_frac", "electrode_pa_per_mmhg", "electrode_zero_pa", "electrode_tau_s"],
    "s3": ["qc_po2_mmhg", "qc_ampoule_c", "qc_air_frac"],
    "s4": ["inspired_o2_frac", "o2_monitor_err_frac", "body_c", "body_probe_err_c", "venous_frac", "flush_frac", "drawn_ml", "heparin_iu"],
    "s5": ["bubble_ml", "mix_turns", "clot_frac"],
    "s6": ["delay_min", "syringe_c", "wall_leak_per_min", "label_clock_err_min"],
    "s7": ["pump_gain", "aspirated_ul", "intake_air_frac", "rinse_left_frac", "entry_err_c"],
    "s8": ["read_s", "amp_shift_pa", "preheat_tau_s"],
}

TYPICAL = {
    "chamber_c": 0.1,
    "thermistor_err_c": 0.1,
    "warm_min": 10.0,
    "baro_mmhg": 5.0,
    "baro_err_mmhg": 1.5,
    "gas_hi_o2_frac": 0.001,
    "gas_lo_o2_frac": 0.0005,
    "gas_humid_frac": 0.03,
    "electrode_pa_per_mmhg": 0.2,
    "electrode_zero_pa": 2.0,
    "electrode_tau_s": 1.5,
    "qc_po2_mmhg": 1.5,
    "qc_ampoule_c": 1.0,
    "qc_air_frac": 0.02,
    "inspired_o2_frac": 0.005,
    "o2_monitor_err_frac": 0.005,
    "body_c": 0.3,
    "body_probe_err_c": 0.2,
    "venous_frac": 0.02,
    "flush_frac": 0.01,
    "drawn_ml": 0.1,
    "heparin_iu": 5.0,
    "bubble_ml": 0.01,
    "mix_turns": 2.0,
    "clot_frac": 0.02,
    "delay_min": 3.0,
    "syringe_c": 1.5,
    "wall_leak_per_min": 0.0002,
    "label_clock_err_min": 1.0,
    "pump_gain": 0.03,
    "aspirated_ul": 3.0,
    "intake_air_frac": 0.01,
    "rinse_left_frac": 0.005,
    "entry_err_c": 0.1,
    "read_s": 3.0,
    "amp_shift_pa": 3.0,
    "preheat_tau_s": 1.5,
}

DRIFTS = [
    "chamber_c",
    "baro_mmhg",
    "gas_humid_frac",
    "electrode_pa_per_mmhg",
    "electrode_zero_pa",
    "electrode_tau_s",
    "inspired_o2_frac",
    "body_c",
    "clot_frac",
    "syringe_c",
    "amp_shift_pa",
]

LIMITS = {
    "chamber_c": [10.0, 45.0],
    "thermistor_err_c": [-8.0, 15.0],
    "warm_min": [0.0, 1440.0],
    "baro_mmhg": [500.0, 800.0],
    "baro_err_mmhg": [-100.0, 100.0],
    "gas_hi_o2_frac": [0.0, 1.0],
    "gas_lo_o2_frac": [0.0, 1.0],
    "gas_humid_frac": [0.0, 1.0],
    "electrode_pa_per_mmhg": [0.0, 40.0],
    "electrode_zero_pa": [-50.0, 200.0],
    "electrode_tau_s": [1.0, 600.0],
    "qc_po2_mmhg": [0.0, 400.0],
    "qc_ampoule_c": [0.0, 45.0],
    "qc_air_frac": [0.0, 1.0],
    "inspired_o2_frac": [0.0, 1.0],
    "o2_monitor_err_frac": [-0.3, 0.3],
    "body_c": [15.0, 43.0],
    "body_probe_err_c": [-15.0, 10.0],
    "venous_frac": [0.0, 1.0],
    "flush_frac": [0.0, 1.0],
    "drawn_ml": [0.0, 3.0],
    "heparin_iu": [0.0, 1000.0],
    "bubble_ml": [0.0, 2.0],
    "mix_turns": [0.0, 100.0],
    "clot_frac": [0.0, 1.0],
    "delay_min": [0.0, 240.0],
    "syringe_c": [0.0, 40.0],
    "wall_leak_per_min": [0.0, 0.05],
    "label_clock_err_min": [-120.0, 120.0],
    "pump_gain": [0.0, 1.5],
    "aspirated_ul": [0.0, 300.0],
    "intake_air_frac": [0.0, 1.0],
    "rinse_left_frac": [0.0, 1.0],
    "entry_err_c": [-20.0, 20.0],
    "read_s": [0.0, 300.0],
    "amp_shift_pa": [-200.0, 200.0],
    "preheat_tau_s": [1.0, 300.0],
}

def act_s1(w, d):
    target = d["chamber_set_c"] - w["thermistor_err_c"]
    warmed = 1.0 - math.exp(max(-50.0, min(0.0, -w["warm_min"] / 8.0)))
    w["chamber_c"] = max(10.0, min(45.0, 22.0 + (target - 22.0) * warmed))
    d["baro_read_mmhg"] = w["baro_mmhg"] + w["baro_err_mmhg"]

def check_s1(w, d, look):
    look("chamber temperature display, C", w["chamber_c"] + w["thermistor_err_c"], 36.8, 37.2)
    look("analyser barometer, mmHg", d["baro_read_mmhg"], 720.0, 790.0)

def act_s2(w, d):
    vapour = max(0.0, 47.0 + 2.6 * (w["chamber_c"] - 37.0)) * w["gas_humid_frac"]
    dry = max(0.0, w["baro_mmhg"] - vapour)
    p_lo = w["gas_lo_o2_frac"] * dry
    p_hi = w["gas_hi_o2_frac"] * dry
    settled = 1.0 - math.exp(max(-50.0, min(0.0, -d["cal_gas_s"] / max(0.1, w["electrode_tau_s"]))))
    sens = w["electrode_pa_per_mmhg"] * math.exp(max(-50.0, min(50.0, 0.03 * (w["chamber_c"] - 37.0))))
    seen_lo = 149.0 + (p_lo - 149.0) * settled
    seen_hi = seen_lo + (p_hi - seen_lo) * settled
    i_lo = w["electrode_zero_pa"] + sens * seen_lo
    i_hi = w["electrode_zero_pa"] + sens * seen_hi
    assumed_dry = d["baro_read_mmhg"] - 47.0
    a_lo = d["label_lo_frac"] * assumed_dry
    a_hi = d["label_hi_frac"] * assumed_dry
    span = a_hi - a_lo
    if abs(span) < 1e-6:
        span = 1e-6
    d["cal_slope_pa_per_mmhg"] = (i_hi - i_lo) / span
    d["cal_zero_pa"] = i_lo - d["cal_slope_pa_per_mmhg"] * a_lo

def check_s2(w, d, look):
    look("calibration sensitivity, pA per mmHg", d["cal_slope_pa_per_mmhg"], 8.0, 16.0)
    look("calibration zero current, pA", d["cal_zero_pa"], -10.0, 25.0)

def act_s3(w, d):
    pass

def check_s3(w, d, look):
    p = w["qc_po2_mmhg"] * (1.0 - 0.01 * (w["qc_ampoule_c"] - 25.0))
    p = max(0.0, p)
    p = p + (149.0 - p) * w["qc_air_frac"]
    p = p * math.exp(max(-50.0, min(50.0, 0.012 * (w["chamber_c"] - 37.0))))
    settled = 1.0 - math.exp(max(-50.0, min(0.0, -60.0 / max(0.1, w["electrode_tau_s"]))))
    p = 149.0 + (p - 149.0) * settled
    sens = w["electrode_pa_per_mmhg"] * math.exp(max(-50.0, min(50.0, 0.03 * (w["chamber_c"] - 37.0))))
    current = w["electrode_zero_pa"] + sens * p
    slope = d["cal_slope_pa_per_mmhg"]
    shown = (current - d["cal_zero_pa"]) / slope if abs(slope) > 1e-6 else 0.0
    look("control ampoule pO2, mmHg", shown, 92.0, 108.0)

def act_s4(w, d):
    inspired = max(0.0, w["inspired_o2_frac"] * max(0.0, w["baro_mmhg"] - 47.0))
    to_37 = math.exp(max(-50.0, min(50.0, 0.065 * (37.0 - w["body_c"]))))
    d["drawn_gain"] = inspired / (0.30 * 713.0) * to_37
    d["probe_read_c"] = w["body_c"] + w["body_probe_err_c"]

def check_s4(w, d, look):
    look("inspired oxygen monitor, fraction", w["inspired_o2_frac"] + w["o2_monitor_err_frac"], 0.28, 0.32)
    look("rectal probe, C", d["probe_read_c"], 36.0, 38.5)
    look("blood volume on the syringe barrel, ml", w["drawn_ml"], 0.7, 1.3)

def act_s5(w, d):
    strength = w["heparin_iu"] / max(0.05, w["drawn_ml"])
    covered = max(0.0, min(1.0, strength / 20.0))
    mixed = max(0.0, min(1.0, w["mix_turns"] / 5.0))
    w["clot_frac"] = max(0.0, min(1.0, max(w["clot_frac"], 1.0 - covered * mixed)))

def check_s5(w, d, look):
    look("air left in the syringe by eye, ml", w["bubble_ml"], 0.0, 0.05)
    look("turns counted while mixing", w["mix_turns"], 5.0, 20.0, stops=False)

def act_s6(w, d):
    minutes = max(0.0, w["delay_min"])
    rate = w["wall_leak_per_min"] + 0.15 * w["bubble_ml"] / max(0.05, w["drawn_ml"])
    d["held_air_frac"] = 1.0 - math.exp(max(-50.0, min(0.0, -rate * minutes)))
    d["held_loss_mmhg"] = 0.2 * minutes * math.exp(max(-50.0, min(50.0, 0.08 * (w["syringe_c"] - 22.0))))

def check_s6(w, d, look):
    look("minutes from the time on the label to the analyser clock", w["delay_min"] + w["label_clock_err_min"], 0.0, 30.0)

def act_s7(w, d):
    wanted = d["aspirate_set_ul"] * w["pump_gain"] * (1.0 - w["clot_frac"])
    w["aspirated_ul"] = max(0.0, min(300.0, wanted, 1000.0 * w["drawn_ml"]))
    d["entered_body_c"] = d["probe_read_c"] + w["entry_err_c"]

def check_s7(w, d, look):
    look("sample volume from the liquid sensor, ul", w["aspirated_ul"], 80.0, 115.0)
    look("air in the sample path from the bubble detector, fraction", w["intake_air_frac"], 0.0, 0.08)
    look("body temperature entered on the screen, C", d["entered_body_c"], 30.0, 43.0)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    look("chamber temperature display at the reading, C", w["chamber_c"] + w["thermistor_err_c"], 36.8, 37.2)
    vapour = max(0.0, 47.0 + 2.6 * (w["chamber_c"] - 37.0)) * w["gas_humid_frac"]
    p = w["gas_hi_o2_frac"] * max(0.0, w["baro_mmhg"] - vapour)
    settled = 1.0 - math.exp(max(-50.0, min(0.0, -d["cal_gas_s"] / max(0.1, w["electrode_tau_s"]))))
    p = 100.0 + (p - 100.0) * settled
    sens = w["electrode_pa_per_mmhg"] * math.exp(max(-50.0, min(50.0, 0.03 * (w["chamber_c"] - 37.0))))
    current = w["electrode_zero_pa"] + w["amp_shift_pa"] + sens * p
    slope = d["cal_slope_pa_per_mmhg"]
    shown = (current - d["cal_zero_pa"]) / slope if abs(slope) > 1e-6 else 0.0
    assigned = d["label_hi_frac"] * (d["baro_read_mmhg"] - 47.0)
    look("drift at the one point recalibration after the sample, mmHg", shown - assigned, -6.0, 6.0)

def result(w, d, effect):
    air = 0.209 * max(0.0, w["baro_mmhg"] - 47.0)
    p = (62.0 + 38.0 * effect) * d["drawn_gain"]
    p = p + (40.0 - p) * w["venous_frac"]
    p = p + (air - p) * w["flush_frac"]
    p = p + (air - p) * d["held_air_frac"]
    p = max(0.0, p - d["held_loss_mmhg"])
    p = p + (149.0 - p) * w["rinse_left_frac"]
    covered = max(0.0, min(1.0, w["aspirated_ul"] / 65.0)) * (1.0 - w["intake_air_frac"])
    p = air + (p - air) * covered
    seconds = max(0.0, w["read_s"])
    lag = math.exp(max(-50.0, min(0.0, -seconds / max(0.1, w["preheat_tau_s"]))))
    sample_c = w["chamber_c"] + (w["syringe_c"] - w["chamber_c"]) * lag
    p = p * math.exp(max(-50.0, min(50.0, 0.065 * (sample_c - 37.0))))
    settled = 1.0 - math.exp(max(-50.0, min(0.0, -seconds / max(0.1, w["electrode_tau_s"]))))
    p = 149.0 + (p - 149.0) * settled
    sens = w["electrode_pa_per_mmhg"] * math.exp(max(-50.0, min(50.0, 0.03 * (w["chamber_c"] - 37.0))))
    current = w["electrode_zero_pa"] + w["amp_shift_pa"] + sens * p
    slope = d["cal_slope_pa_per_mmhg"]
    if abs(slope) < 1e-6:
        return 0.0
    at_37 = (current - d["cal_zero_pa"]) / slope
    reported = at_37 * math.exp(max(-50.0, min(50.0, 0.065 * (d["entered_body_c"] - 37.0))))
    return max(0.0, min(800.0, reported))

FLAT = 80.0
