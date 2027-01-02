NAME = "TLC plate run with densitometer readout"
SUMMARY = "A treated reaction mixture and a weighed reference standard of the expected product are spotted on a silica gel F254 plate and developed in ethyl acetate and hexane. The dried plate is scanned at 254 nm, and the product peak in the sample lane is compared with the standard lane. The result is the apparent conversion to product in percent."
STEPS = [
    {"id": "s1", "does": "Weigh the product reference standard and dissolve it in a 10 ml volumetric flask"},
    {"id": "s2", "does": "Put the silica plate in the oven at 110 C for 30 minutes to activate it"},
    {"id": "s3", "does": "Take the plate out, cool it on the bench and pencil the origin and the finish line"},
    {"id": "s4", "does": "Measure ethyl acetate and hexane, fill the lined chamber and leave it closed to saturate"},
    {"id": "s5", "does": "Spot 2 ul of sample and 2 ul of standard on the origin with capillaries and let the spots dry"},
    {"id": "s6", "does": "Stand the plate in the chamber, close the lid and let the solvent rise"},
    {"id": "s7", "does": "Lift the plate out at the finish line, mark the solvent front and dry the plate in cool air"},
    {"id": "s8", "does": "Measure origin and front, scan both lanes at 254 nm and read the conversion from the product peak"}
]


def _clip(x, lo, hi):
    if x != x:
        return lo
    return max(lo, min(hi, x))


def _scan(w, d, prod_ug, sm_ug, start_mm, front_mm):
    origin = _clip(d["origin_read_mm"], 0.0, 100.0)
    span = max(1.0, _clip(d["front_read_mm"], 0.0, 100.0) - origin)
    start = _clip(start_mm, -50.0, 150.0)
    run = max(0.0, _clip(front_mm, -50.0, 150.0) - start)
    rf_p = 1.0 / (1.0 + 10.0 ** _clip(0.2688 + d["rm_shift"], -6.0, 6.0))
    rf_s = 1.0 / (1.0 + 10.0 ** _clip(-0.1761 + d["rm_shift"], -6.0, 6.0))
    y_p = start + rf_p * run
    y_s = start + rf_s * run
    spot = _clip(w["spot_mm"], 0.1, 50.0)
    wet = _clip(d["spot_wet_ul"], 0.0, 20.0)
    left = _clip(w["residual_solvent_frac"], 0.0, 1.0)
    thin = 200.0 / _clip(w["layer_um"], 10.0, 2000.0)
    sigma = math.sqrt((spot / 4.0) ** 2 + 1.44 * run / 70.0 * math.sqrt(thin) + (2.0 * wet) ** 2 + (5.0 * left) ** 2 + 0.01)
    miss = _clip(w["scan_x_off_mm"], -100.0, 100.0)
    root = sigma * math.sqrt(2.0)
    full = math.erf(3.0 / root)
    seen = 0.5 * (math.erf((3.0 - miss) / root) + math.erf((3.0 + miss) / root)) / max(1e-6, full)
    nm = _clip(w["wavelength_off_nm"], -200.0, 600.0)
    strength = 0.55 * math.exp(-0.5 * (nm / 15.0) ** 2) * seen * (1.0 - 0.5 * left)
    scale = strength / (sigma * math.sqrt(2.0 * math.pi))
    prod = _clip(prod_ug, 0.0, 1e6)
    sm = _clip(sm_ug, 0.0, 1e6)
    stray = _clip(w["stray_frac"], 0.0, 1.0) / _clip(w["lamp_rel"], 1e-6, 10.0)
    shift = _clip(w["stage_off_mm"], -100.0, 100.0)

    def trace(pos):
        y = pos + shift
        a = scale * (prod * math.exp(-0.5 * ((y - y_p) / sigma) ** 2) + sm * math.exp(-0.5 * ((y - y_s) / sigma) ** 2))
        a = _clip(a, 0.0, 50.0)
        return -math.log10((10.0 ** (-a) + stray) / (1.0 + stray))

    n = 80
    low = origin + 0.27 * span
    width = 0.16 * span
    vals = [trace(low + width * i / n) for i in range(n + 1)]
    area = 0.0
    for i in range(n + 1):
        base = vals[0] + (vals[n] - vals[0]) * i / n
        area += (vals[i] - base) * width / n
    best = 0.0
    best_rf = 0.0
    for i in range(201):
        v = trace(origin + span * i / 200.0)
        if v > best:
            best = v
            best_rf = i / 200.0
    if best < 0.01:
        best_rf = 0.0
    return max(0.0, area), best_rf


def _standard_lane(w, d):
    conc = _clip(w["std_mass_mg"], 0.0, 1e4) * _clip(d["std_purity_spotted"], 0.0, 1.0) / _clip(w["std_flask_ml"], 0.1, 1e4)
    ug = conc * _clip(w["std_ul"], 0.0, 1e3) * d["kept_frac"]
    return _scan(w, d, ug, 0.0, w["origin_mm"], w["front_mm"])


def start():
    w = {
        "std_mass_mg": 0.0,
        "balance_gain": 1.0,
        "std_flask_ml": 0.0,
        "std_purity": 0.98,
        "oven_c": 22.0,
        "oven_off_c": 0.0,
        "oven_min": 0.0,
        "layer_um": 200.0,
        "plate_water_frac": 0.11,
        "lab_rh_pct": 45.0,
        "origin_mm": 0.0,
        "finish_line_mm": 0.0,
        "etoac_ml": 0.0,
        "hexane_ml": 0.0,
        "eluent_depth_mm": 0.0,
        "chamber_sat": 0.0,
        "sample_ul": 0.0,
        "std_ul": 0.0,
        "spot_mm": 0.0,
        "spot_solvent_ul": 0.0,
        "sample_off_mm": 0.0,
        "tank_c": 22.0,
        "plate_tilt_mm": 0.0,
        "lid_gap_mm": 0.0,
        "front_mm": 0.0,
        "front_over_mm": 0.0,
        "residual_solvent_frac": 0.0,
        "lamp_rel": 1.0,
        "stray_frac": 0.002,
        "wavelength_off_nm": 0.0,
        "stage_off_mm": 0.0,
        "scan_x_off_mm": 0.0
    }
    d = {
        "set_std_mg": 10.0,
        "std_read_mg": 0.0,
        "set_flask_ml": 10.0,
        "label_purity": 0.98,
        "set_oven_c": 110.0,
        "set_oven_min": 30.0,
        "bench_cool_min": 5.0,
        "set_origin_mm": 10.0,
        "set_finish_mm": 80.0,
        "set_etoac_ml": 30.0,
        "set_hexane_ml": 70.0,
        "set_depth_mm": 5.0,
        "set_sat_min": 20.0,
        "set_sample_ul": 2.0,
        "set_std_ul": 2.0,
        "spotting_min": 10.0,
        "reaction_mg_ml": 1.0,
        "std_purity_spotted": 0.0,
        "kept_frac": 0.0,
        "spot_wet_ul": 0.0,
        "rm_shift": 0.0,
        "origin_read_mm": 0.0,
        "front_read_mm": 0.0
    }
    return w, d


OWNS = {
    "s1": ["std_mass_mg", "balance_gain", "std_flask_ml", "std_purity"],
    "s2": ["oven_c", "oven_off_c", "oven_min", "layer_um"],
    "s3": ["plate_water_frac", "lab_rh_pct", "origin_mm", "finish_line_mm"],
    "s4": ["etoac_ml", "hexane_ml", "eluent_depth_mm", "chamber_sat"],
    "s5": ["sample_ul", "std_ul", "spot_mm", "spot_solvent_ul", "sample_off_mm"],
    "s6": ["tank_c", "plate_tilt_mm", "lid_gap_mm"],
    "s7": ["front_mm", "front_over_mm", "residual_solvent_frac"],
    "s8": ["lamp_rel", "stray_frac", "wavelength_off_nm", "stage_off_mm", "scan_x_off_mm"]
}
TYPICAL = {
    "std_mass_mg": 0.1,
    "balance_gain": 0.002,
    "std_flask_ml": 0.05,
    "std_purity": 0.01,
    "oven_c": 2.0,
    "oven_off_c": 2.0,
    "oven_min": 2.0,
    "layer_um": 10.0,
    "plate_water_frac": 0.005,
    "lab_rh_pct": 5.0,
    "origin_mm": 0.5,
    "finish_line_mm": 0.5,
    "etoac_ml": 0.5,
    "hexane_ml": 0.7,
    "eluent_depth_mm": 0.5,
    "chamber_sat": 0.03,
    "sample_ul": 0.1,
    "std_ul": 0.1,
    "spot_mm": 0.4,
    "spot_solvent_ul": 0.05,
    "sample_off_mm": 0.3,
    "tank_c": 1.0,
    "plate_tilt_mm": 0.7,
    "lid_gap_mm": 0.2,
    "front_mm": 1.0,
    "front_over_mm": 1.0,
    "residual_solvent_frac": 0.01,
    "lamp_rel": 0.03,
    "stray_frac": 0.001,
    "wavelength_off_nm": 1.0,
    "stage_off_mm": 0.2,
    "scan_x_off_mm": 0.3
}
DRIFTS = ["std_purity", "oven_c", "plate_water_frac", "lab_rh_pct", "etoac_ml", "hexane_ml", "eluent_depth_mm", "chamber_sat", "spot_solvent_ul", "tank_c", "lid_gap_mm", "residual_solvent_frac", "lamp_rel", "stray_frac"]
LIMITS = {
    "std_mass_mg": [0.0, 100.0],
    "balance_gain": [0.5, 2.0],
    "std_flask_ml": [1.0, 100.0],
    "std_purity": [0.0, 1.0],
    "oven_c": [15.0, 250.0],
    "oven_off_c": [-90.0, 140.0],
    "oven_min": [0.0, 1000.0],
    "layer_um": [10.0, 2000.0],
    "plate_water_frac": [0.0, 0.4],
    "lab_rh_pct": [0.0, 100.0],
    "origin_mm": [0.0, 100.0],
    "finish_line_mm": [0.0, 100.0],
    "etoac_ml": [0.0, 250.0],
    "hexane_ml": [0.0, 250.0],
    "eluent_depth_mm": [0.0, 100.0],
    "chamber_sat": [0.0, 1.0],
    "sample_ul": [0.0, 20.0],
    "std_ul": [0.0, 20.0],
    "spot_mm": [0.0, 20.0],
    "spot_solvent_ul": [0.0, 20.0],
    "sample_off_mm": [-10.0, 90.0],
    "tank_c": [5.0, 45.0],
    "plate_tilt_mm": [-40.0, 40.0],
    "lid_gap_mm": [0.0, 50.0],
    "front_mm": [0.0, 100.0],
    "front_over_mm": [-80.0, 20.0],
    "residual_solvent_frac": [0.0, 1.0],
    "lamp_rel": [0.0, 2.0],
    "stray_frac": [0.0, 1.0],
    "wavelength_off_nm": [-64.0, 446.0],
    "stage_off_mm": [-100.0, 100.0],
    "scan_x_off_mm": [-100.0, 100.0]
}
LIMITS["std_flask_ml"] = [0.0, 100.0]


def act_s1(w, d):
    gain = _clip(w["balance_gain"], 0.01, 100.0)
    w["std_mass_mg"] = _clip(d["set_std_mg"] / gain, 0.0, 100.0)
    d["std_read_mg"] = w["std_mass_mg"] * gain
    w["std_flask_ml"] = d["set_flask_ml"]


def check_s1(w, d, look):
    look("balance display with the 100 mg check weight, mg", 100.0 * w["balance_gain"], 99.5, 100.5)
    look("balance display for the standard, mg", w["std_mass_mg"] * w["balance_gain"], 9.7, 10.3)


def act_s2(w, d):
    w["oven_c"] = _clip(d["set_oven_c"] + w["oven_off_c"], 15.0, 250.0)
    w["oven_min"] = d["set_oven_min"]


def check_s2(w, d, look):
    look("oven controller display, C", w["oven_c"] - w["oven_off_c"], 105.0, 115.0)


def act_s3(w, d):
    rate = 0.1 * math.exp(_clip((w["oven_c"] - 110.0) / 15.0, -20.0, 10.0))
    dry = math.exp(-_clip(rate * _clip(w["oven_min"], 0.0, 1e4), 0.0, 500.0))
    water = 0.02 + 0.09 * dry
    settle = 0.002 * _clip(w["lab_rh_pct"], 0.0, 100.0)
    w["plate_water_frac"] = water + (settle - water) * (1.0 - math.exp(-d["bench_cool_min"] / 60.0))
    w["origin_mm"] = d["set_origin_mm"]
    w["finish_line_mm"] = d["set_finish_mm"]


def check_s3(w, d, look):
    look("oven controller display as the plate comes out, C", w["oven_c"] - w["oven_off_c"], 105.0, 115.0)
    look("oven timer at removal, min", w["oven_min"], 25.0, 45.0)
    look("room hygrometer, %RH", w["lab_rh_pct"], 25.0, 60.0, stops=False)
    look("ruler, bottom edge to origin line, mm", w["origin_mm"], 8.5, 11.5)
    look("ruler, bottom edge to finish line, mm", w["finish_line_mm"], 77.0, 83.0)


def act_s4(w, d):
    w["etoac_ml"] = d["set_etoac_ml"]
    w["hexane_ml"] = d["set_hexane_ml"]
    w["eluent_depth_mm"] = d["set_depth_mm"]
    w["chamber_sat"] = 1.0 - math.exp(-d["set_sat_min"] / 7.0)


def check_s4(w, d, look):
    look("measuring cylinder, ethyl acetate, ml", w["etoac_ml"], 29.0, 31.0)
    look("measuring cylinder, hexane, ml", w["hexane_ml"], 68.0, 72.0)
    look("ruler against the chamber wall, solvent depth, mm", w["eluent_depth_mm"], 3.0, 7.0)


def act_s5(w, d):
    w["sample_ul"] = d["set_sample_ul"]
    w["std_ul"] = d["set_std_ul"]
    w["spot_mm"] = 3.0
    w["spot_solvent_ul"] = 0.05
    d["std_purity_spotted"] = _clip(w["std_purity"], 0.0, 1.0)
    water = _clip(w["plate_water_frac"], 0.0, 0.4)
    settle = 0.002 * _clip(w["lab_rh_pct"], 0.0, 100.0)
    w["plate_water_frac"] = water + (settle - water) * (1.0 - math.exp(-d["spotting_min"] / 60.0))


def check_s5(w, d, look):
    conc = _clip(w["std_mass_mg"], 0.0, 1e4) * _clip(d["std_purity_spotted"], 0.0, 1.0) / _clip(w["std_flask_ml"], 0.1, 1e4)
    dark = 0.0
    if w["sample_ul"] * d["reaction_mg_ml"] >= 0.2:
        dark += 1.0
    if w["std_ul"] * conc >= 0.2:
        dark += 1.0
    look("dark spots seen at the origin under the 254 nm hand lamp", dark, 2.0, 2.0)
    look("ruler, spot diameter, mm", w["spot_mm"], 1.5, 5.0)


def act_s6(w, d):
    half = _clip(w["spot_mm"], 0.1, 50.0) / 2.0
    clear = _clip(w["origin_mm"], 0.0, 100.0) - _clip(w["eluent_depth_mm"], 0.0, 100.0)
    d["kept_frac"] = _clip((clear + half) / (2.0 * half), 0.0, 1.0)
    d["spot_wet_ul"] = _clip(w["spot_solvent_ul"], 0.0, 20.0)


def check_s6(w, d, look):
    look("thermometer beside the chamber, C", w["tank_c"], 18.0, 26.0, stops=False)


def act_s7(w, d):
    etoac = _clip(w["etoac_ml"], 0.0, 1e4)
    hexane = _clip(w["hexane_ml"], 0.0, 1e4)
    total = etoac + hexane
    polar = etoac / total if total > 1e-9 else 0.0
    vapour = _clip(w["chamber_sat"], 0.0, 1.0) / (1.0 + 0.3 * _clip(w["lid_gap_mm"], 0.0, 1e3))
    sat_ref = 1.0 - math.exp(-20.0 / 7.0)
    shift = -4.0 * (polar - 0.30)
    shift -= 4.0 * (_clip(w["plate_water_frac"], 0.0, 0.4) - 0.039)
    shift -= 0.3 * (sat_ref - vapour)
    shift -= 0.005 * (_clip(w["tank_c"], -50.0, 150.0) - 22.0)
    shift -= 0.1 * (d["spot_wet_ul"] - 0.05)
    d["rm_shift"] = _clip(shift, -6.0, 6.0)
    depth = _clip(w["eluent_depth_mm"], 0.0, 100.0)
    if depth < 0.5 or total < 1.0:
        w["front_mm"] = depth
    else:
        w["front_mm"] = _clip(w["finish_line_mm"] + w["front_over_mm"], depth, 100.0)
    w["residual_solvent_frac"] = 0.01


def check_s7(w, d, look):
    look("ruler, bottom edge to solvent front, mm", w["front_mm"], 75.0, 85.0)
    rise = max(0.0, _clip(w["front_mm"], 0.0, 100.0) - _clip(w["eluent_depth_mm"], 0.0, 100.0))
    warm = _clip(1.0 + 0.01 * (_clip(w["tank_c"], -50.0, 150.0) - 22.0), 0.2, 3.0)
    look("bench timer, development time, min", rise * rise / (225.0 * warm), 15.0, 40.0, stops=False)


def act_s8(w, d):
    d["origin_read_mm"] = _clip(w["origin_mm"], 0.0, 100.0)
    d["front_read_mm"] = _clip(w["front_mm"], 0.0, 100.0)


def check_s8(w, d, look):
    area, rf = _standard_lane(w, d)
    look("densitometer signal on the blank track, counts", 1000.0 * (w["lamp_rel"] + w["stray_frac"]), 600.0, 1400.0)
    look("Rf of the standard peak on the scan", rf, 0.29, 0.41)
    look("area of the standard peak, AU mm", area, 0.7, 1.5)


def result(w, d, effect):
    std_area, std_rf = _standard_lane(w, d)
    conversion = 0.04 + 0.78 * effect
    loaded = _clip(w["sample_ul"], 0.0, 1e3) * d["reaction_mg_ml"] * d["kept_frac"]
    begin = _clip(w["origin_mm"], 0.0, 100.0) + _clip(w["sample_off_mm"], -100.0, 100.0)
    front = _clip(w["front_mm"], 0.0, 100.0) + _clip(w["plate_tilt_mm"], -100.0, 100.0)
    area, rf = _scan(w, d, conversion * loaded, (1.0 - conversion) * loaded, begin, front)
    smallest = 0.02 / _clip(w["lamp_rel"], 1e-6, 10.0)
    if std_area < smallest or area < smallest:
        return 0.0
    std_ug = d["std_read_mg"] * d["label_purity"] / d["set_flask_ml"] * d["set_std_ul"]
    sample_ug = d["set_sample_ul"] * d["reaction_mg_ml"]
    return 100.0 * area / std_area * std_ug / sample_ug


FLAT = 30.0
