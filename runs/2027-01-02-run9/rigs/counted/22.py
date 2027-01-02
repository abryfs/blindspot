NAME = "LC-MS/MS calibration and sample run"
SUMMARY = "A triple quadrupole mass spectrometer with a liquid chromatograph is tuned, calibrated with plasma standards and an isotope-labelled internal standard, and used to measure a metabolite in treated and control plasma. The result is the reported rise of the metabolite in treated over control samples, in ng/ml."
STEPS = [
    {"id": "s1", "does": "Bring the source to temperature and spray voltage, turn the gases on and confirm the vacuum"},
    {"id": "s2", "does": "Infuse the tuning calibrant and calibrate the mass axis and peak width"},
    {"id": "s3", "does": "Start the mobile phase and equilibrate the column"},
    {"id": "s4", "does": "Spike the calibration standards from the stock, thaw the QC pool and add internal standard"},
    {"id": "s5", "does": "Thaw, aliquot and extract the study samples with internal standard and reconstitute them"},
    {"id": "s6", "does": "Cool the autosampler, run the calibrators, blank and opening QC, and fit the curve"},
    {"id": "s7", "does": "Run the queue of treated and control samples and the closing QC"},
    {"id": "s8", "does": "Integrate the sample peaks and read the reported rise of treated over control"},
]


def start():
    w = {
        "pressure_utorr": 5.0,
        "gauge_gain": 1.0,
        "source_c": 120.0,
        "source_tc_off_c": 0.0,
        "spray_kv": 0.0,
        "spray_off_kv": 0.0,
        "source_clean": 1.0,
        "calibrant_mass_off_da": 0.0,
        "mass_shift_da": 0.12,
        "peak_width_da": 0.8,
        "infusion_delivery": 1.0,
        "multiplier_gain": 1.0,
        "organic_frac": 0.0,
        "pump_flow_ml_min": 0.0,
        "leak_frac": 0.0,
        "column_c": 22.0,
        "column_tc_off_c": 0.0,
        "column_block": 1.0,
        "stock_ng_ml": 10000.0,
        "cal_pipette_gain": 1.0,
        "balance_gain": 1.0,
        "cal_is_ul": 0.0,
        "qc_ng_ml": 50.0,
        "sample_ul": 0.0,
        "sample_is_ul": 0.0,
        "sample_dilution": 1.0,
        "sample_intact_frac": 0.98,
        "sample_recovery": 0.85,
        "recon_ul": 0.0,
        "carryover_frac": 0.0005,
        "inject_delivery": 1.0,
        "is_impurity_frac": 0.002,
        "background_area": 100.0,
        "autosampler_c": 22.0,
        "autosampler_tc_off_c": 0.0,
        "swap_frac": 0.0,
        "matrix_suppression": 0.2,
        "queue_hours": 6.0,
        "window_off_min": 0.0,
        "analyte_cut_frac": 0.0,
        "is_cut_frac": 0.0,
    }
    d = {
        "gas_load_utorr": 18.0,
        "set_source_c": 350.0,
        "set_spray_kv": 4.5,
        "set_width_da": 0.7,
        "set_organic_frac": 0.45,
        "set_flow_ml_min": 0.4,
        "set_column_c": 40.0,
        "label_stock_ng_ml": 10000.0,
        "set_is_ul": 20.0,
        "set_sample_ul": 100.0,
        "entered_dilution": 1.0,
        "set_recon_ul": 100.0,
        "set_autosampler_c": 6.0,
        "expected_rt_min": 3.0,
        "slope": 0.0,
        "intercept": 0.0,
        "worst_backcalc_pct": 0.0,
        "blank_area": 0.0,
        "lloq_area": 0.0,
        "cal_is_area": 0.0,
        "cal_rt_min": 0.0,
        "qc_open_ng_ml": 0.0,
        "qc_close_ng_ml": 0.0,
        "sample_rt_min": 0.0,
        "sample_sens": 0.0,
        "sample_background": 0.0,
        "sample_capture": 0.0,
        "sample_is_area": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["pressure_utorr", "gauge_gain", "source_c", "source_tc_off_c", "spray_kv", "spray_off_kv", "source_clean"],
    "s2": ["calibrant_mass_off_da", "mass_shift_da", "peak_width_da", "infusion_delivery", "multiplier_gain"],
    "s3": ["organic_frac", "pump_flow_ml_min", "leak_frac", "column_c", "column_tc_off_c", "column_block"],
    "s4": ["stock_ng_ml", "cal_pipette_gain", "balance_gain", "cal_is_ul", "qc_ng_ml"],
    "s5": ["sample_ul", "sample_is_ul", "sample_dilution", "sample_intact_frac", "sample_recovery", "recon_ul"],
    "s6": ["carryover_frac", "inject_delivery", "is_impurity_frac", "background_area", "autosampler_c", "autosampler_tc_off_c"],
    "s7": ["swap_frac", "matrix_suppression", "queue_hours"],
    "s8": ["window_off_min", "analyte_cut_frac", "is_cut_frac"],
}

TYPICAL = {
    "pressure_utorr": 2.0,
    "gauge_gain": 0.1,
    "source_c": 5.0,
    "source_tc_off_c": 5.0,
    "spray_kv": 0.1,
    "spray_off_kv": 0.05,
    "source_clean": 0.05,
    "calibrant_mass_off_da": 0.02,
    "mass_shift_da": 0.03,
    "peak_width_da": 0.05,
    "infusion_delivery": 0.05,
    "multiplier_gain": 0.05,
    "organic_frac": 0.005,
    "pump_flow_ml_min": 0.005,
    "leak_frac": 0.01,
    "column_c": 1.0,
    "column_tc_off_c": 1.0,
    "column_block": 0.05,
    "stock_ng_ml": 200.0,
    "cal_pipette_gain": 0.01,
    "balance_gain": 0.001,
    "cal_is_ul": 0.4,
    "qc_ng_ml": 1.5,
    "sample_ul": 2.0,
    "sample_is_ul": 0.4,
    "sample_dilution": 0.02,
    "sample_intact_frac": 0.02,
    "sample_recovery": 0.05,
    "recon_ul": 3.0,
    "carryover_frac": 0.0005,
    "inject_delivery": 0.02,
    "is_impurity_frac": 0.001,
    "background_area": 50.0,
    "autosampler_c": 1.0,
    "autosampler_tc_off_c": 1.0,
    "swap_frac": 0.02,
    "matrix_suppression": 0.05,
    "queue_hours": 1.0,
    "window_off_min": 0.05,
    "analyte_cut_frac": 0.02,
    "is_cut_frac": 0.02,
}

DRIFTS = [
    "pressure_utorr",
    "source_c",
    "spray_kv",
    "source_clean",
    "mass_shift_da",
    "peak_width_da",
    "multiplier_gain",
    "organic_frac",
    "pump_flow_ml_min",
    "leak_frac",
    "column_c",
    "column_block",
    "inject_delivery",
    "background_area",
    "autosampler_c",
]

LIMITS = {
    "pressure_utorr": [0.0, 1000.0],
    "gauge_gain": [0.0, 5.0],
    "source_c": [15.0, 550.0],
    "source_tc_off_c": [-200.0, 200.0],
    "spray_kv": [0.0, 6.0],
    "spray_off_kv": [-3.0, 1.5],
    "source_clean": [0.0, 1.2],
    "calibrant_mass_off_da": [-2.0, 2.0],
    "mass_shift_da": [-3.0, 3.0],
    "peak_width_da": [0.1, 4.0],
    "infusion_delivery": [0.0, 2.0],
    "multiplier_gain": [0.0, 5.0],
    "organic_frac": [0.0, 1.0],
    "pump_flow_ml_min": [0.0, 2.0],
    "leak_frac": [0.0, 1.0],
    "column_c": [10.0, 90.0],
    "column_tc_off_c": [-25.0, 40.0],
    "column_block": [0.2, 4.0],
    "stock_ng_ml": [0.0, 50000.0],
    "cal_pipette_gain": [0.0, 2.0],
    "balance_gain": [0.5, 1.5],
    "cal_is_ul": [0.0, 100.0],
    "qc_ng_ml": [0.0, 500.0],
    "sample_ul": [0.0, 200.0],
    "sample_is_ul": [0.0, 100.0],
    "sample_dilution": [1.0, 20.0],
    "sample_intact_frac": [0.0, 1.0],
    "sample_recovery": [0.0, 1.0],
    "recon_ul": [0.0, 500.0],
    "carryover_frac": [0.0, 1.0],
    "inject_delivery": [0.0, 2.0],
    "is_impurity_frac": [0.0, 1.0],
    "background_area": [0.0, 1000000.0],
    "autosampler_c": [2.0, 45.0],
    "autosampler_tc_off_c": [-4.0, 30.0],
    "swap_frac": [0.0, 1.0],
    "matrix_suppression": [0.0, 1.0],
    "queue_hours": [0.0, 96.0],
    "window_off_min": [-3.0, 3.0],
    "analyte_cut_frac": [0.0, 1.0],
    "is_cut_frac": [0.0, 1.0],
}


def act_s1(w, d):
    w["pressure_utorr"] = d["gas_load_utorr"]
    w["source_c"] = d["set_source_c"] + w["source_tc_off_c"]
    w["spray_kv"] = d["set_spray_kv"] + w["spray_off_kv"]


def check_s1(w, d, look):
    look("analyser ion gauge, microtorr", w["pressure_utorr"] * w["gauge_gain"], 8.0, 35.0)
    look("source heater thermocouple, C", w["source_c"] - w["source_tc_off_c"], 340.0, 360.0)
    look("spray supply voltage readback, kV", w["spray_kv"] - w["spray_off_kv"], 4.3, 4.7)


def act_s2(w, d):
    signal = w["infusion_delivery"] * w["multiplier_gain"] * w["source_clean"]
    if signal > 0.1:
        w["mass_shift_da"] = -w["calibrant_mass_off_da"]
        w["peak_width_da"] = d["set_width_da"]


def check_s2(w, d, look):
    look("calibrant peak minus table mass, Da", w["calibrant_mass_off_da"] + w["mass_shift_da"], -0.1, 0.1)
    look("calibrant peak width at half height, Da", w["peak_width_da"], 0.55, 0.85)
    t = (w["source_c"] - 350.0) / 150.0
    v = (w["spray_kv"] - 4.5) / 1.5
    vac = math.exp(max(-50.0, min(1.0, -(w["pressure_utorr"] - 18.0) / 60.0)))
    signal = w["infusion_delivery"] * w["multiplier_gain"] * w["source_clean"] * vac * math.exp(-v * v) / (1.0 + t * t)
    look("calibrant ion intensity, percent of reference tune", 100.0 * signal, 60.0, 160.0)


def act_s3(w, d):
    w["organic_frac"] = d["set_organic_frac"]
    w["pump_flow_ml_min"] = d["set_flow_ml_min"]
    w["column_c"] = d["set_column_c"] + w["column_tc_off_c"]


def check_s3(w, d, look):
    flow = w["pump_flow_ml_min"] * (1.0 - w["leak_frac"])
    visc = math.exp(max(-5.0, min(5.0, -0.015 * (w["column_c"] - 40.0))))
    look("pump pressure at equilibrium, bar", 280.0 * flow / 0.4 * w["column_block"] * visc, 220.0, 340.0)
    look("column oven sensor, C", w["column_c"] - w["column_tc_off_c"], 38.0, 42.0)


def act_s4(w, d):
    w["cal_is_ul"] = d["set_is_ul"]


def check_s4(w, d, look):
    look("balance reading of 100 mg check weight, mg", 100.0 * w["balance_gain"], 99.5, 100.5)
    look("weighed water from 100 ul standards pipette, mg", 100.0 * w["cal_pipette_gain"] * w["balance_gain"], 97.0, 103.0)


def act_s5(w, d):
    w["sample_ul"] = d["set_sample_ul"]
    w["sample_is_ul"] = d["set_is_ul"]
    w["sample_dilution"] = d["entered_dilution"]
    w["recon_ul"] = d["set_recon_ul"]


def check_s5(w, d, look):
    look("plasma level in extraction tubes by eye, ul", w["sample_ul"], 70.0, 130.0)
    look("liquid level in autosampler vials by eye, ul", w["recon_ul"], 60.0, 150.0, stops=False)


def act_s6(w, d):
    w["autosampler_c"] = d["set_autosampler_c"] + w["autosampler_tc_off_c"]
    t = (w["source_c"] - 350.0) / 150.0
    v = (w["spray_kv"] - 4.5) / 1.5
    vac = math.exp(max(-50.0, min(1.0, -(w["pressure_utorr"] - 18.0) / 60.0)))
    width = max(0.05, w["peak_width_da"])
    m = w["mass_shift_da"] / (0.6 * width)
    flow = max(0.0, w["pump_flow_ml_min"] * (1.0 - w["leak_frac"]))
    sens = vac * math.exp(-v * v) / (1.0 + t * t) * math.exp(-m * m * m * m) * min(2.0, width / 0.7)
    sens = max(0.0, sens * w["source_clean"] * w["multiplier_gain"] * w["inject_delivery"] * min(1.0, flow / 0.1))
    k = 2.0 * math.exp(max(-20.0, min(20.0, -8.0 * (w["organic_frac"] - 0.45) - 0.02 * (w["column_c"] - 40.0))))
    rt = 0.4 / max(0.01, flow) * (1.0 + k)
    x = (rt - d["expected_rt_min"]) / 0.5
    capture = math.exp(-x * x * x * x)
    unit = 1000.0 * sens * capture
    background = max(0.0, w["background_area"] * width / 0.7)
    is_raw = max(0.0, min(1e12, unit * 50.0 * w["cal_is_ul"] / 20.0))
    is_area = is_raw / (1.0 + is_raw / 2e7)
    spike = w["stock_ng_ml"] / d["label_stock_ng_ml"] * w["cal_pipette_gain"]
    levels = [5.0, 20.0, 50.0, 100.0, 200.0]
    ratios = []
    area = 0.0
    for c in levels:
        raw = max(0.0, min(1e12, unit * c * spike + background + w["is_impurity_frac"] * is_raw))
        area = raw / (1.0 + raw / 2e7)
        if c == 5.0:
            d["lloq_area"] = area
        ratios.append(area / max(1.0, is_area))
    sw = sum(1.0 / c for c in levels)
    swx = float(len(levels))
    swxx = sum(levels)
    swy = sum(r / c for r, c in zip(ratios, levels))
    swxy = sum(ratios)
    slope = (sw * swxy - swx * swy) / (sw * swxx - swx * swx)
    intercept = (swy - slope * swx) / sw
    d["slope"] = slope
    d["intercept"] = intercept
    worst = 0.0
    for r, c in zip(ratios, levels):
        found = (r - intercept) / slope if abs(slope) > 1e-9 else 0.0
        worst = max(worst, abs(100.0 * (found / c - 1.0)))
    d["worst_backcalc_pct"] = worst
    d["blank_area"] = max(0.0, w["carryover_frac"] * area + background)
    d["cal_is_area"] = is_area
    d["cal_rt_min"] = rt
    raw = max(0.0, min(1e12, unit * w["qc_ng_ml"] + background + w["is_impurity_frac"] * is_raw))
    ratio = raw / (1.0 + raw / 2e7) / max(1.0, is_area)
    d["qc_open_ng_ml"] = (ratio - intercept) / slope if abs(slope) > 1e-9 else 0.0


def check_s6(w, d, look):
    look("worst calibrator back-calculation error, percent", d["worst_backcalc_pct"], 0.0, 15.0)
    look("blank after top calibrator, percent of lowest calibrator area", 100.0 * d["blank_area"] / max(1.0, d["lloq_area"]), 0.0, 20.0)
    look("internal standard area in calibrators, counts", d["cal_is_area"], 20000.0, 120000.0)
    look("calibrator retention time, min", d["cal_rt_min"], 2.8, 3.2)
    look("opening QC found, ng/ml", d["qc_open_ng_ml"], 42.5, 57.5)
    look("autosampler tray sensor, C", w["autosampler_c"] - w["autosampler_tc_off_c"], 2.0, 10.0)


def act_s7(w, d):
    t = (w["source_c"] - 350.0) / 150.0
    v = (w["spray_kv"] - 4.5) / 1.5
    vac = math.exp(max(-50.0, min(1.0, -(w["pressure_utorr"] - 18.0) / 60.0)))
    width = max(0.05, w["peak_width_da"])
    m = w["mass_shift_da"] / (0.6 * width)
    flow = max(0.0, w["pump_flow_ml_min"] * (1.0 - w["leak_frac"]))
    sens = vac * math.exp(-v * v) / (1.0 + t * t) * math.exp(-m * m * m * m) * min(2.0, width / 0.7)
    sens = max(0.0, sens * w["source_clean"] * w["multiplier_gain"] * w["inject_delivery"] * min(1.0, flow / 0.1))
    k = 2.0 * math.exp(max(-20.0, min(20.0, -8.0 * (w["organic_frac"] - 0.45) - 0.02 * (w["column_c"] - 40.0))))
    rt = 0.4 / max(0.01, flow) * (1.0 + k)
    rate = 0.002 * math.exp(max(-20.0, min(20.0, 0.08 * (w["autosampler_c"] - 6.0))))
    left = math.exp(-max(0.0, rate * w["queue_hours"]))
    background = max(0.0, w["background_area"] * width / 0.7)
    wetted = 100.0 / max(20.0, w["recon_ul"]) if w["recon_ul"] >= 5.0 else 0.0
    d["sample_rt_min"] = rt
    d["sample_background"] = background
    d["sample_sens"] = max(0.0, sens * left * w["sample_recovery"] * (1.0 - w["matrix_suppression"]) * wetted)
    x = (rt - d["expected_rt_min"]) / 0.5
    unit = 1000.0 * sens * left * math.exp(-x * x * x * x)
    is_raw = max(0.0, min(1e12, unit * 50.0 * w["cal_is_ul"] / 20.0))
    raw = max(0.0, min(1e12, unit * w["qc_ng_ml"] + background + w["is_impurity_frac"] * is_raw))
    ratio = raw / (1.0 + raw / 2e7) / max(1.0, is_raw / (1.0 + is_raw / 2e7))
    d["qc_close_ng_ml"] = (ratio - d["intercept"]) / d["slope"] if abs(d["slope"]) > 1e-9 else 0.0


def check_s7(w, d, look):
    flow = w["pump_flow_ml_min"] * (1.0 - w["leak_frac"])
    visc = math.exp(max(-5.0, min(5.0, -0.015 * (w["column_c"] - 40.0))))
    look("pump pressure trace over the queue, bar", 280.0 * flow / 0.4 * w["column_block"] * visc, 200.0, 360.0)
    look("analyser ion gauge log over the queue, microtorr", w["pressure_utorr"] * w["gauge_gain"], 8.0, 35.0)
    look("source heater thermocouple log, C", w["source_c"] - w["source_tc_off_c"], 340.0, 360.0)
    look("spray supply voltage log, kV", w["spray_kv"] - w["spray_off_kv"], 4.3, 4.7)
    look("column oven log, C", w["column_c"] - w["column_tc_off_c"], 38.0, 42.0, stops=False)
    look("autosampler tray log, C", w["autosampler_c"] - w["autosampler_tc_off_c"], 2.0, 10.0, stops=False)
    look("closing QC found, ng/ml", d["qc_close_ng_ml"], 42.5, 57.5)


def act_s8(w, d):
    x = (d["sample_rt_min"] - d["expected_rt_min"] - w["window_off_min"]) / 0.5
    d["sample_capture"] = math.exp(-x * x * x * x)
    raw = max(0.0, min(1e12, 1000.0 * d["sample_sens"] * 50.0 * w["sample_is_ul"] / 20.0))
    area = raw / (1.0 + raw / 2e7)
    d["sample_is_area"] = max(0.0, area * d["sample_capture"] * (1.0 - w["is_cut_frac"]))


def check_s8(w, d, look):
    look("sample internal standard area, percent of calibrator mean", 100.0 * d["sample_is_area"] / max(1.0, d["cal_is_area"]), 50.0, 150.0)
    look("sample retention time, min", d["sample_rt_min"], 2.8, 3.2)


def result(w, d, effect):
    control = 20.0
    treated = 20.0 + 40.0 * effect
    f = w["swap_frac"]
    in_treated = treated * (1.0 - f) + control * f
    in_control = control * (1.0 - f) + treated * f
    load = w["sample_ul"] / 100.0 * w["sample_intact_frac"] / max(0.01, w["sample_dilution"])
    unit = 1000.0 * d["sample_sens"] * load
    is_raw = 1000.0 * d["sample_sens"] * 50.0 * w["sample_is_ul"] / 20.0
    keep = d["sample_capture"] * (1.0 - w["analyte_cut_frac"])
    found = []
    for own, before in ((in_treated, in_control), (in_control, in_treated)):
        raw = unit * own + w["carryover_frac"] * unit * before + w["is_impurity_frac"] * is_raw
        raw = max(0.0, min(1e12, raw))
        area = max(0.0, raw / (1.0 + raw / 2e7) * keep + d["sample_background"])
        ratio = area / max(1.0, d["sample_is_area"])
        conc = (ratio - d["intercept"]) / d["slope"] if abs(d["slope"]) > 1e-9 else 0.0
        found.append(max(0.0, conc) * d["entered_dilution"])
    return found[0] - found[1]


FLAT = 20.0
