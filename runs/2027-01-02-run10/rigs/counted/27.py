NAME = "Leaf gas exchange with a portable analyser"
SUMMARY = "A portable infrared gas analyser with a clamp-on leaf chamber measures net CO2 uptake of an untreated leaf and then of a treated leaf under the same light, CO2, temperature and flow. Uptake is worked out from the flow, the CO2 difference between the reference and sample cells, the water vapour dilution and the scanned leaf area. The result is the treated minus the untreated net assimilation rate, in umol CO2 per m2 per s."
STEPS = [
    {"id": "s1", "does": "Warm up the analyser, switch the scrub columns fully in and zero both cells on scrubbed air"},
    {"id": "s2", "does": "Run the CO2 standard cylinder through both cells and set the span"},
    {"id": "s3", "does": "Set flow, reference CO2, humidity, block temperature and light, and let the closed empty chamber settle"},
    {"id": "s4", "does": "Match the sample cell to the reference cell and breathe round the gasket as a leak test"},
    {"id": "s5", "does": "Clamp the untreated leaf, wait for a steady rate and log it"},
    {"id": "s6", "does": "Match again on the empty chamber, clamp the treated leaf and let it acclimate"},
    {"id": "s7", "does": "Log the treated leaf"},
    {"id": "s8", "does": "Cut out the clamped leaf pieces, scan their areas, recompute both rates and read the difference"},
]


def start():
    w = {
        "optics_c": 22.0,
        "scrub_co2_ppm": 0.0,
        "scrub_h2o_mmol": 0.0,
        "ref_off_ppm": 0.0,
        "sam_off_ppm": 0.0,
        "sam_h2o_off_mmol": 0.0,
        "cyl_ppm": 400.0,
        "cyl_fill_frac": 1.0,
        "room_co2_ppm": 430.0,
        "ref_gain": 1.0,
        "sam_gain": 1.0,
        "flow_umol": 0.0,
        "flow_meter_gain": 1.0,
        "ref_co2_ppm": 0.0,
        "cartridge_g": 7.0,
        "ref_h2o_mmol": 10.0,
        "block_c": 22.0,
        "block_sensor_off_c": 0.0,
        "par_umol": 0.0,
        "par_sensor_gain": 1.0,
        "match_mix_frac": 1.0,
        "gasket_leak_umol": 0.5,
        "ctrl_area_cm2": 4.5,
        "ctrl_clamp_leak_umol": 1.0,
        "ctrl_leaf_c": 22.0,
        "leaf_tc_off_c": 0.0,
        "ctrl_light_min": 0.0,
        "rematch_mix_frac": 1.0,
        "trt_area_cm2": 4.5,
        "trt_clamp_leak_umol": 1.0,
        "trt_leaf_c": 22.0,
        "trt_light_min": 0.0,
        "trt_dose_frac": 1.0,
        "bump_leak_umol": 0.0,
        "breath_ppm": 0.0,
        "meter_gain": 1.0,
        "meter_dirt_cm2": 0.0,
        "ctrl_cut_frac": 1.0,
        "trt_cut_frac": 1.0,
    }
    d = {
        "set_optics_c": 51.5,
        "zero_ref": 0.0,
        "zero_sam": 0.0,
        "zero_h2o": 0.0,
        "cyl_label_ppm": 400.0,
        "span_ref": 1.0,
        "span_sam": 1.0,
        "set_flow": 500.0,
        "set_co2": 400.0,
        "set_h2o": 15.0,
        "set_block_c": 25.0,
        "set_par": 1500.0,
        "match_co2": 0.0,
        "match_h2o": 0.0,
        "wait_min": 20.0,
        "entered_area_cm2": 4.5,
        "ctrl_uptake": 0.0,
        "ctrl_slope": 0.0,
        "trt_induction": 0.0,
        "trt_slope": 0.0,
        "block_at_clamp_c": 25.0,
        "trt_k": 0.0,
        "trt_q": 450.0,
        "trt_g": 500.0,
        "trt_m": 0.0,
        "trt_dose": 0.0,
        "trt_wet": 1.0,
        "trt_dry": 1.0,
        "trt_sam_slope": 1.0,
        "trt_sam_base": 0.0,
        "trt_ref_read": 0.0,
        "trt_flow_read": 0.0,
        "ctrl_area_read": 4.5,
        "trt_area_read": 4.5,
    }
    return w, d


OWNS = {
    "s1": ["optics_c", "scrub_co2_ppm", "scrub_h2o_mmol", "ref_off_ppm", "sam_off_ppm", "sam_h2o_off_mmol"],
    "s2": ["cyl_ppm", "cyl_fill_frac", "room_co2_ppm", "ref_gain", "sam_gain"],
    "s3": ["flow_umol", "flow_meter_gain", "ref_co2_ppm", "cartridge_g", "ref_h2o_mmol", "block_c", "block_sensor_off_c", "par_umol", "par_sensor_gain"],
    "s4": ["match_mix_frac", "gasket_leak_umol"],
    "s5": ["ctrl_area_cm2", "ctrl_clamp_leak_umol", "ctrl_leaf_c", "leaf_tc_off_c", "ctrl_light_min"],
    "s6": ["rematch_mix_frac", "trt_area_cm2", "trt_clamp_leak_umol", "trt_leaf_c", "trt_light_min", "trt_dose_frac"],
    "s7": ["bump_leak_umol", "breath_ppm"],
    "s8": ["meter_gain", "meter_dirt_cm2", "ctrl_cut_frac", "trt_cut_frac"],
}

TYPICAL = {
    "optics_c": 0.2,
    "scrub_co2_ppm": 0.5,
    "scrub_h2o_mmol": 0.05,
    "ref_off_ppm": 0.3,
    "sam_off_ppm": 0.3,
    "sam_h2o_off_mmol": 0.05,
    "cyl_ppm": 4.0,
    "cyl_fill_frac": 0.01,
    "room_co2_ppm": 25.0,
    "ref_gain": 0.005,
    "sam_gain": 0.005,
    "flow_umol": 3.0,
    "flow_meter_gain": 0.01,
    "ref_co2_ppm": 1.0,
    "cartridge_g": 0.5,
    "ref_h2o_mmol": 0.5,
    "block_c": 0.2,
    "block_sensor_off_c": 0.2,
    "par_umol": 15.0,
    "par_sensor_gain": 0.03,
    "match_mix_frac": 0.01,
    "gasket_leak_umol": 0.3,
    "ctrl_area_cm2": 0.2,
    "ctrl_clamp_leak_umol": 0.7,
    "ctrl_leaf_c": 0.4,
    "leaf_tc_off_c": 0.3,
    "ctrl_light_min": 2.0,
    "rematch_mix_frac": 0.01,
    "trt_area_cm2": 0.2,
    "trt_clamp_leak_umol": 0.7,
    "trt_leaf_c": 0.4,
    "trt_light_min": 2.0,
    "trt_dose_frac": 0.05,
    "bump_leak_umol": 0.5,
    "breath_ppm": 50.0,
    "meter_gain": 0.01,
    "meter_dirt_cm2": 0.03,
    "ctrl_cut_frac": 0.03,
    "trt_cut_frac": 0.03,
}

DRIFTS = [
    "optics_c", "ref_off_ppm", "sam_off_ppm", "sam_h2o_off_mmol", "room_co2_ppm",
    "ref_gain", "sam_gain", "flow_umol", "flow_meter_gain", "ref_co2_ppm",
    "cartridge_g", "ref_h2o_mmol", "block_c", "block_sensor_off_c", "par_umol",
    "par_sensor_gain", "gasket_leak_umol", "leaf_tc_off_c", "trt_clamp_leak_umol",
    "trt_leaf_c",
]

LIMITS = {
    "optics_c": [0.0, 65.0],
    "scrub_co2_ppm": [0.0, 2000.0],
    "scrub_h2o_mmol": [0.0, 40.0],
    "ref_off_ppm": [-200.0, 200.0],
    "sam_off_ppm": [-200.0, 200.0],
    "sam_h2o_off_mmol": [-20.0, 20.0],
    "cyl_ppm": [0.0, 5000.0],
    "cyl_fill_frac": [0.0, 1.0],
    "room_co2_ppm": [300.0, 5000.0],
    "ref_gain": [0.0, 2.0],
    "sam_gain": [0.0, 2.0],
    "flow_umol": [0.0, 1700.0],
    "flow_meter_gain": [0.0, 3.0],
    "ref_co2_ppm": [0.0, 2000.0],
    "cartridge_g": [0.0, 8.0],
    "ref_h2o_mmol": [0.0, 60.0],
    "block_c": [5.0, 50.0],
    "block_sensor_off_c": [-20.0, 20.0],
    "par_umol": [0.0, 2500.0],
    "par_sensor_gain": [0.0, 3.0],
    "match_mix_frac": [0.0, 1.0],
    "gasket_leak_umol": [0.0, 500.0],
    "ctrl_area_cm2": [0.0, 6.0],
    "ctrl_clamp_leak_umol": [0.0, 500.0],
    "ctrl_leaf_c": [5.0, 50.0],
    "leaf_tc_off_c": [-20.0, 20.0],
    "ctrl_light_min": [0.0, 240.0],
    "rematch_mix_frac": [0.0, 1.0],
    "trt_area_cm2": [0.0, 6.0],
    "trt_clamp_leak_umol": [0.0, 500.0],
    "trt_leaf_c": [5.0, 50.0],
    "trt_light_min": [0.0, 240.0],
    "trt_dose_frac": [0.0, 1.0],
    "bump_leak_umol": [0.0, 500.0],
    "breath_ppm": [0.0, 40000.0],
    "meter_gain": [0.0, 3.0],
    "meter_dirt_cm2": [0.0, 20.0],
    "ctrl_cut_frac": [0.0, 2.0],
    "trt_cut_frac": [0.0, 2.0],
}


def act_s1(w, d):
    w["optics_c"] = d["set_optics_c"]
    dt = w["optics_c"] - 51.5
    warm = 1.0 + 0.001 * dt
    d["zero_ref"] = w["scrub_co2_ppm"] * w["ref_gain"] * warm + w["ref_off_ppm"]
    d["zero_sam"] = w["scrub_co2_ppm"] * w["sam_gain"] * warm + w["sam_off_ppm"] + 0.1 * dt
    d["zero_h2o"] = w["scrub_h2o_mmol"] + w["sam_h2o_off_mmol"]


def check_s1(w, d, look):
    look("analyser optics temperature, C", w["optics_c"], 50.5, 52.5)
    look("zero shift stored for the reference CO2 cell, ppm", d["zero_ref"], -10.0, 10.0)
    look("zero shift stored for the sample CO2 cell, ppm", d["zero_sam"], -10.0, 10.0)
    look("zero shift stored for sample water vapour, mmol/mol", d["zero_h2o"], -1.0, 1.0)


def act_s2(w, d):
    dt = w["optics_c"] - 51.5
    warm = 1.0 + 0.001 * dt
    f = min(1.0, max(0.0, w["cyl_fill_frac"]))
    gas = f * w["cyl_ppm"] + (1.0 - f) * w["room_co2_ppm"]
    raw_ref = gas * w["ref_gain"] * warm + w["ref_off_ppm"] - d["zero_ref"]
    raw_sam = gas * w["sam_gain"] * warm + w["sam_off_ppm"] + 0.1 * dt - d["zero_sam"]
    d["span_ref"] = min(1.25, max(0.8, d["cyl_label_ppm"] / max(1.0, raw_ref)))
    d["span_sam"] = min(1.25, max(0.8, d["cyl_label_ppm"] / max(1.0, raw_sam)))


def check_s2(w, d, look):
    look("span factor of the reference CO2 cell", d["span_ref"], 0.95, 1.05)
    look("span factor of the sample CO2 cell", d["span_sam"], 0.95, 1.05)


def act_s3(w, d):
    dt = w["optics_c"] - 51.5
    warm = 1.0 + 0.001 * dt
    w["flow_umol"] = min(1700.0, max(0.0, d["set_flow"] / max(0.01, w["flow_meter_gain"])))
    wanted = (d["set_co2"] / max(0.01, d["span_ref"]) + d["zero_ref"] - w["ref_off_ppm"]) / max(0.01, w["ref_gain"] * warm)
    supply = 2000.0 * min(1.0, max(0.0, w["cartridge_g"] / 0.5))
    w["ref_co2_ppm"] = min(supply, max(0.0, wanted))
    w["ref_h2o_mmol"] = d["set_h2o"]
    w["block_c"] = min(50.0, max(5.0, d["set_block_c"] - w["block_sensor_off_c"]))
    w["par_umol"] = min(2500.0, max(0.0, d["set_par"] / max(0.01, w["par_sensor_gain"])))


def check_s3(w, d, look):
    warm = 1.0 + 0.001 * (w["optics_c"] - 51.5)
    ref = (w["ref_co2_ppm"] * w["ref_gain"] * warm + w["ref_off_ppm"] - d["zero_ref"]) * d["span_ref"]
    look("flow meter, umol/s", w["flow_umol"] * w["flow_meter_gain"], 485.0, 515.0)
    look("reference CO2, ppm", ref, 392.0, 408.0)
    look("reference water vapour, mmol/mol", w["ref_h2o_mmol"], 12.0, 18.0)
    look("block thermistor, C", w["block_c"] + w["block_sensor_off_c"], 24.0, 26.0)
    look("light sensor in the chamber head, umol/m2/s", w["par_umol"] * w["par_sensor_gain"], 1425.0, 1575.0)


def act_s4(w, d):
    dt = w["optics_c"] - 51.5
    warm = 1.0 + 0.001 * dt
    flow = max(1.0, w["flow_umol"])
    leak = max(0.0, w["gasket_leak_umol"])
    chamber = (flow * w["ref_co2_ppm"] + leak * w["room_co2_ppm"]) / (flow + leak)
    f = min(1.0, max(0.0, w["match_mix_frac"]))
    gas = f * w["ref_co2_ppm"] + (1.0 - f) * chamber
    ref = (w["ref_co2_ppm"] * w["ref_gain"] * warm + w["ref_off_ppm"] - d["zero_ref"]) * d["span_ref"]
    sam = (gas * w["sam_gain"] * warm + w["sam_off_ppm"] + 0.1 * dt - d["zero_sam"]) * d["span_sam"]
    d["match_co2"] = ref - sam
    d["match_h2o"] = d["zero_h2o"] - w["sam_h2o_off_mmol"]


def check_s4(w, d, look):
    warm = 1.0 + 0.001 * (w["optics_c"] - 51.5)
    flow = max(1.0, w["flow_umol"])
    leak = max(0.0, w["gasket_leak_umol"])
    rise = 5000.0 * leak / (flow + leak) * w["sam_gain"] * warm * d["span_sam"]
    look("CO2 match adjustment, ppm", d["match_co2"], -5.0, 5.0)
    look("water vapour match adjustment, mmol/mol", d["match_h2o"], -0.5, 0.5)
    look("rise in sample CO2 when breathing round the gasket, ppm", rise, -1.0, 20.0)


def act_s5(w, d):
    w["ctrl_leaf_c"] = min(50.0, max(5.0, w["block_c"] + 0.5))
    w["ctrl_light_min"] = d["wait_min"]
    supply = 2000.0 * min(1.0, max(0.0, w["cartridge_g"] / 0.5))
    w["ref_co2_ppm"] = min(w["ref_co2_ppm"], supply)
    dt = w["optics_c"] - 51.5
    warm = 1.0 + 0.001 * dt
    par = max(0.0, w["par_umol"])
    light = par / (par + 300.0)
    minutes = min(1000.0, max(0.0, w["ctrl_light_min"]))
    left = 0.7 * math.exp(-minutes / 5.0 * light / 0.833)
    induction = 1.0 - left
    d["ctrl_slope"] = 100.0 * left * light / 0.833 / 5.0 / induction
    leaf = min(60.0, max(-10.0, w["ctrl_leaf_c"]))
    heat = math.exp(-((leaf - 27.0) / 12.0) * ((leaf - 27.0) / 12.0))
    k = 38.0 * light * heat * induction
    flow = max(1.0, w["flow_umol"])
    leak = max(0.0, w["gasket_leak_umol"]) + max(0.0, w["ctrl_clamp_leak_umol"])
    area = max(0.0, w["ctrl_area_cm2"])
    q = 100.0 * area
    g = flow + leak
    m = flow * max(0.0, w["ref_co2_ppm"]) + leak * max(0.0, w["room_co2_ppm"]) + 1.5 * q
    b = 200.0 * g - m + q * k
    co2 = (-b + math.sqrt(max(0.0, b * b + 800.0 * g * m))) / (2.0 * g)
    inside = 1000.0 * 0.6108 * math.exp(17.27 * leaf / (leaf + 237.3)) / 101.0
    wr = min(200.0, max(0.0, w["ref_h2o_mmol"]))
    r = 30.0 * area / flow
    ws = (wr + r * inside) / (1.0 + r)
    ws_read = min(500.0, max(0.0, ws + w["sam_h2o_off_mmol"] - d["zero_h2o"] + d["match_h2o"]))
    cell = co2 * (1000.0 - ws) / (1000.0 - wr)
    ref = (w["ref_co2_ppm"] * w["ref_gain"] * warm + w["ref_off_ppm"] - d["zero_ref"]) * d["span_ref"]
    sam = (cell * w["sam_gain"] * warm + w["sam_off_ppm"] + 0.1 * dt - d["zero_sam"]) * d["span_sam"] + d["match_co2"]
    diff = ref - sam * (1000.0 - wr) / (1000.0 - ws_read)
    d["ctrl_uptake"] = w["flow_umol"] * w["flow_meter_gain"] * diff / 100.0


def check_s5(w, d, look):
    warm = 1.0 + 0.001 * (w["optics_c"] - 51.5)
    ref = (w["ref_co2_ppm"] * w["ref_gain"] * warm + w["ref_off_ppm"] - d["zero_ref"]) * d["span_ref"]
    look("leaf thermocouple, untreated leaf, C", w["ctrl_leaf_c"] + w["leaf_tc_off_c"], 23.5, 27.5)
    look("flow meter at the untreated log, umol/s", w["flow_umol"] * w["flow_meter_gain"], 485.0, 515.0)
    look("reference CO2 at the untreated log, ppm", ref, 392.0, 408.0)
    look("light sensor at the untreated log, umol/m2/s", w["par_umol"] * w["par_sensor_gain"], 1425.0, 1575.0)
    look("slope of the rate before the untreated log, % per min", d["ctrl_slope"], -1.0, 1.0)
    look("net assimilation on screen with the entered area, umol/m2/s", d["ctrl_uptake"] / max(0.1, d["entered_area_cm2"]), 10.0, 30.0)


def act_s6(w, d):
    dt = w["optics_c"] - 51.5
    warm = 1.0 + 0.001 * dt
    flow = max(1.0, w["flow_umol"])
    leak = max(0.0, w["gasket_leak_umol"])
    chamber = (flow * w["ref_co2_ppm"] + leak * w["room_co2_ppm"]) / (flow + leak)
    f = min(1.0, max(0.0, w["rematch_mix_frac"]))
    gas = f * w["ref_co2_ppm"] + (1.0 - f) * chamber
    ref = (w["ref_co2_ppm"] * w["ref_gain"] * warm + w["ref_off_ppm"] - d["zero_ref"]) * d["span_ref"]
    sam = (gas * w["sam_gain"] * warm + w["sam_off_ppm"] + 0.1 * dt - d["zero_sam"]) * d["span_sam"]
    d["match_co2"] = ref - sam
    d["match_h2o"] = d["zero_h2o"] - w["sam_h2o_off_mmol"]
    w["trt_leaf_c"] = min(50.0, max(5.0, w["block_c"] + 0.5))
    d["block_at_clamp_c"] = w["block_c"]
    w["trt_light_min"] = d["wait_min"]
    par = max(0.0, w["par_umol"])
    light = par / (par + 300.0)
    minutes = min(1000.0, max(0.0, w["trt_light_min"]))
    left = 0.7 * math.exp(-minutes / 5.0 * light / 0.833)
    d["trt_induction"] = 1.0 - left
    d["trt_slope"] = 100.0 * left * light / 0.833 / 5.0 / (1.0 - left)


def check_s6(w, d, look):
    look("CO2 match adjustment, second match, ppm", d["match_co2"], -5.0, 5.0)
    look("water vapour match adjustment, second match, mmol/mol", d["match_h2o"], -0.5, 0.5)
    look("leaf thermocouple, treated leaf, C", w["trt_leaf_c"] + w["leaf_tc_off_c"], 23.5, 27.5)
    look("slope of the rate at the end of acclimation, % per min", d["trt_slope"], -1.0, 1.0)


def act_s7(w, d):
    w["trt_leaf_c"] = min(50.0, max(5.0, w["trt_leaf_c"] + w["block_c"] - d["block_at_clamp_c"]))
    supply = 2000.0 * min(1.0, max(0.0, w["cartridge_g"] / 0.5))
    w["ref_co2_ppm"] = min(w["ref_co2_ppm"], supply)
    dt = w["optics_c"] - 51.5
    warm = 1.0 + 0.001 * dt
    par = max(0.0, w["par_umol"])
    light = par / (par + 300.0)
    leaf = min(60.0, max(-10.0, w["trt_leaf_c"]))
    heat = math.exp(-((leaf - 27.0) / 12.0) * ((leaf - 27.0) / 12.0))
    flow = max(1.0, w["flow_umol"])
    leak = max(0.0, w["gasket_leak_umol"]) + max(0.0, w["trt_clamp_leak_umol"]) + max(0.0, w["bump_leak_umol"])
    around = max(0.0, w["room_co2_ppm"]) + max(0.0, w["breath_ppm"])
    area = max(0.0, w["trt_area_cm2"])
    d["trt_k"] = 38.0 * light * heat * d["trt_induction"]
    d["trt_q"] = 100.0 * area
    d["trt_g"] = flow + leak
    d["trt_m"] = flow * max(0.0, w["ref_co2_ppm"]) + leak * around + 1.5 * d["trt_q"]
    d["trt_dose"] = min(1.0, max(0.0, w["trt_dose_frac"]))
    inside = 1000.0 * 0.6108 * math.exp(17.27 * leaf / (leaf + 237.3)) / 101.0
    wr = min(200.0, max(0.0, w["ref_h2o_mmol"]))
    r = 30.0 * area / flow
    ws = (wr + r * inside) / (1.0 + r)
    ws_read = min(500.0, max(0.0, ws + w["sam_h2o_off_mmol"] - d["zero_h2o"] + d["match_h2o"]))
    d["trt_wet"] = (1000.0 - ws) / (1000.0 - wr)
    d["trt_dry"] = (1000.0 - wr) / (1000.0 - ws_read)
    d["trt_sam_slope"] = w["sam_gain"] * warm * d["span_sam"]
    d["trt_sam_base"] = (w["sam_off_ppm"] + 0.1 * dt - d["zero_sam"]) * d["span_sam"] + d["match_co2"]
    d["trt_ref_read"] = (w["ref_co2_ppm"] * w["ref_gain"] * warm + w["ref_off_ppm"] - d["zero_ref"]) * d["span_ref"]
    d["trt_flow_read"] = w["flow_umol"] * w["flow_meter_gain"]


def check_s7(w, d, look):
    look("analyser optics temperature at the treated log, C", w["optics_c"], 50.5, 52.5)
    look("flow meter at the treated log, umol/s", d["trt_flow_read"], 485.0, 515.0)
    look("reference CO2 at the treated log, ppm", d["trt_ref_read"], 392.0, 408.0)
    look("light sensor at the treated log, umol/m2/s", w["par_umol"] * w["par_sensor_gain"], 1425.0, 1575.0)
    look("block thermistor at the treated log, C", w["block_c"] + w["block_sensor_off_c"], 24.0, 26.0)
    look("leaf thermocouple at the treated log, C", w["trt_leaf_c"] + w["leaf_tc_off_c"], 23.5, 27.5)
    look("reference water vapour at the treated log, mmol/mol", w["ref_h2o_mmol"], 12.0, 18.0, stops=False)


def act_s8(w, d):
    d["ctrl_area_read"] = max(0.0, w["ctrl_area_cm2"]) * w["ctrl_cut_frac"] * w["meter_gain"] + w["meter_dirt_cm2"]
    d["trt_area_read"] = max(0.0, w["trt_area_cm2"]) * w["trt_cut_frac"] * w["meter_gain"] + w["meter_dirt_cm2"]


def check_s8(w, d, look):
    look("area meter on the 10 cm2 calibration disc, cm2", 10.0 * w["meter_gain"] + w["meter_dirt_cm2"], 9.7, 10.3)
    look("scanned area of the untreated piece, cm2", d["ctrl_area_read"], 3.5, 6.0)
    look("scanned area of the treated piece, cm2", d["trt_area_read"], 3.5, 6.0)


def result(w, d, effect):
    k = d["trt_k"] * (1.0 + 0.35 * effect * d["trt_dose"])
    g = max(1.0, d["trt_g"])
    m = d["trt_m"]
    b = 200.0 * g - m + d["trt_q"] * k
    co2 = (-b + math.sqrt(max(0.0, b * b + 800.0 * g * m))) / (2.0 * g)
    sam = co2 * d["trt_wet"] * d["trt_sam_slope"] + d["trt_sam_base"]
    uptake = d["trt_flow_read"] * (d["trt_ref_read"] - sam * d["trt_dry"]) / 100.0
    treated = uptake / max(0.1, d["trt_area_read"])
    untreated = d["ctrl_uptake"] / max(0.1, d["ctrl_area_read"])
    return treated - untreated


FLAT = 3.0
