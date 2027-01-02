NAME = "Sucrose gradient sedimentation with fraction collection"
SUMMARY = "A treated enzyme sample is layered on a 5 to 20 percent sucrose gradient, spun in a swinging bucket ultracentrifuge rotor and pumped out from the top into 24 fractions. Each fraction is assayed for enzyme activity in a plate reader. The result is the percentage of the recovered activity found in the heavy fractions 17 to 22, where the assembled 19S complex runs, as opposed to the free 7S enzyme."
STEPS = [
    {"id": "s1", "does": "Weigh out and dissolve the 5 and 20 percent sucrose solutions and check them on the refractometer"},
    {"id": "s2", "does": "Pour the linear gradient into the centrifuge tube and chill it in the cold room"},
    {"id": "s3", "does": "Measure the protein in the treated sample and layer 300 ul on top of the gradient"},
    {"id": "s4", "does": "Balance the opposite tubes and load the buckets on the chilled rotor"},
    {"id": "s5", "does": "Start the ultracentrifuge at 40000 rpm and 4 C and check it once it is at speed"},
    {"id": "s6", "does": "Let the 12 hour run finish, slow down without hard braking, read the run log and take the tubes out"},
    {"id": "s7", "does": "Pump the gradient out from the top into 0.5 ml fractions and check some of them on the refractometer"},
    {"id": "s8", "does": "Pipette each fraction into the assay plate, add substrate and start the incubation at 37 C"},
    {"id": "s9", "does": "Stop the reaction after 30 minutes, read the plate and calculate the percentage of activity in the heavy fractions"},
]


def start():
    w = {
        "balance_gain": 1.0,
        "light_pct": 0.0,
        "heavy_pct": 0.0,
        "refract_off_pct": 0.0,
        "gradient_ml": 0.0,
        "mixed_frac": 0.03,
        "gradient_c": 4.0,
        "sample_mg_ml": 2.0,
        "nano_off_mg_ml": 0.0,
        "sample_glycerol_pct": 2.0,
        "pipette_gain": 1.0,
        "sample_ul": 0.0,
        "layer_mix_mm": 0.5,
        "imbalance_g": 0.0,
        "pan_off_g": 0.0,
        "rotor_start_c": 4.0,
        "rotor_krpm": 0.0,
        "speed_off_krpm": 0.0,
        "rotor_c": 4.0,
        "ir_off_c": 0.0,
        "vacuum_um": 760000.0,
        "timer_off_h": 0.0,
        "stop_jolt_mm": 0.5,
        "stand_h": 0.5,
        "pump_gain": 1.0,
        "fraction_ml": 0.0,
        "dead_ml": 0.15,
        "collect_mix_ml": 0.1,
        "assay_ul": 0.0,
        "plate_c": 22.0,
        "plate_off_c": 0.0,
        "substrate_od": 3.0,
        "blank_extra_od": 0.0,
        "read_late_min": 0.0,
        "reader_gain": 1.0,
        "reader_off_od": 0.0,
    }
    d = {
        "set_light_pct": 5.0,
        "set_heavy_pct": 20.0,
        "set_gradient_ml": 11.6,
        "set_sample_ul": 300.0,
        "set_diff_g": 0.0,
        "set_krpm": 40.0,
        "set_c": 4.0,
        "pump_base_um": 10.0,
        "set_h": 12.0,
        "set_flow_ml_min": 0.75,
        "set_tube_s": 40.0,
        "entered_dead_ml": 0.15,
        "set_assay_ul": 20.0,
        "set_plate_c": 37.0,
        "set_plate_min": 30.0,
        "heavy_first": 17.0,
        "heavy_last": 22.0,
        "free_band_ml": 0.0,
        "complex_band_ml": 0.0,
        "run_sd_mm": 1.0,
        "band_sd_ml": 1.0,
        "active_frac": 1.0,
        "od_per_mg_ml": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["balance_gain", "light_pct", "heavy_pct", "refract_off_pct"],
    "s2": ["gradient_ml", "mixed_frac", "gradient_c"],
    "s3": ["sample_mg_ml", "nano_off_mg_ml", "sample_glycerol_pct", "pipette_gain", "sample_ul", "layer_mix_mm"],
    "s4": ["imbalance_g", "pan_off_g", "rotor_start_c"],
    "s5": ["rotor_krpm", "speed_off_krpm", "rotor_c", "ir_off_c", "vacuum_um"],
    "s6": ["timer_off_h", "stop_jolt_mm", "stand_h"],
    "s7": ["pump_gain", "fraction_ml", "dead_ml", "collect_mix_ml"],
    "s8": ["assay_ul", "plate_c", "plate_off_c", "substrate_od", "blank_extra_od"],
    "s9": ["read_late_min", "reader_gain", "reader_off_od"],
}

TYPICAL = {
    "balance_gain": 0.005,
    "light_pct": 0.1,
    "heavy_pct": 0.2,
    "refract_off_pct": 0.1,
    "gradient_ml": 0.1,
    "mixed_frac": 0.03,
    "gradient_c": 1.0,
    "sample_mg_ml": 0.1,
    "nano_off_mg_ml": 0.05,
    "sample_glycerol_pct": 0.3,
    "pipette_gain": 0.02,
    "sample_ul": 6.0,
    "layer_mix_mm": 0.5,
    "imbalance_g": 0.02,
    "pan_off_g": 0.01,
    "rotor_start_c": 1.0,
    "rotor_krpm": 0.05,
    "speed_off_krpm": 0.05,
    "rotor_c": 0.5,
    "ir_off_c": 0.5,
    "vacuum_um": 5.0,
    "timer_off_h": 0.02,
    "stop_jolt_mm": 0.5,
    "stand_h": 0.3,
    "pump_gain": 0.02,
    "fraction_ml": 0.01,
    "dead_ml": 0.05,
    "collect_mix_ml": 0.05,
    "assay_ul": 0.4,
    "plate_c": 0.5,
    "plate_off_c": 0.3,
    "substrate_od": 0.15,
    "blank_extra_od": 0.01,
    "read_late_min": 1.0,
    "reader_gain": 0.02,
    "reader_off_od": 0.005,
}

DRIFTS = [
    "refract_off_pct",
    "mixed_frac",
    "gradient_c",
    "rotor_start_c",
    "rotor_krpm",
    "rotor_c",
    "vacuum_um",
    "plate_c",
    "reader_gain",
    "reader_off_od",
]

LIMITS = {
    "balance_gain": [0.0, 3.0],
    "light_pct": [0.0, 66.0],
    "heavy_pct": [0.0, 66.0],
    "refract_off_pct": [-20.0, 20.0],
    "gradient_ml": [0.0, 13.2],
    "mixed_frac": [0.0, 1.0],
    "gradient_c": [0.0, 40.0],
    "sample_mg_ml": [0.0, 100.0],
    "nano_off_mg_ml": [-20.0, 20.0],
    "sample_glycerol_pct": [0.0, 100.0],
    "pipette_gain": [0.0, 2.0],
    "sample_ul": [0.0, 1000.0],
    "layer_mix_mm": [0.0, 80.0],
    "imbalance_g": [-15.0, 15.0],
    "pan_off_g": [-5.0, 5.0],
    "rotor_start_c": [0.0, 40.0],
    "rotor_krpm": [0.0, 41.0],
    "speed_off_krpm": [-40.0, 1.0],
    "rotor_c": [0.0, 45.0],
    "ir_off_c": [-20.0, 20.0],
    "vacuum_um": [0.0, 760000.0],
    "timer_off_h": [-12.0, 72.0],
    "stop_jolt_mm": [0.0, 80.0],
    "stand_h": [0.0, 72.0],
    "pump_gain": [0.0, 3.0],
    "fraction_ml": [0.0, 2.0],
    "dead_ml": [0.0, 3.0],
    "collect_mix_ml": [0.0, 10.0],
    "assay_ul": [0.0, 200.0],
    "plate_c": [4.0, 70.0],
    "plate_off_c": [-20.0, 20.0],
    "substrate_od": [0.0, 10.0],
    "blank_extra_od": [0.0, 4.0],
    "read_late_min": [-30.0, 600.0],
    "reader_gain": [0.0, 3.0],
    "reader_off_od": [-1.0, 1.0],
}


def _clip(x, low, high):
    return max(low, min(high, x))


def _total_ml(w):
    return _clip(w["gradient_ml"] + w["sample_ul"] / 1000.0, 0.0, 13.2)


def _sucrose_at(w, depth_ml):
    grad = max(0.1, w["gradient_ml"])
    along = _clip((depth_ml - w["sample_ul"] / 1000.0) / grad, 0.0, 1.0)
    light = _clip(w["light_pct"], 0.0, 66.0)
    heavy = _clip(w["heavy_pct"], 0.0, 66.0)
    linear = light + (heavy - light) * along
    mean = 0.5 * (light + heavy)
    return linear + _clip(w["mixed_frac"], 0.0, 1.0) * (mean - linear)


def _density(pct):
    return 1.0 + 0.0039 * pct + 0.000013 * pct * pct


def _viscosity(pct, temp_c):
    kelvin = _clip(temp_c, -5.0, 90.0) + 273.15
    water = 0.02414 * 10.0 ** (247.8 / (kelvin - 140.0))
    return water * math.exp(0.0245 * pct + 0.00043 * pct * pct)


def _sediment(w, svedberg, hours):
    area = 0.154
    height = _total_ml(w) / area
    meniscus = 153.0 - height
    omega = _clip(w["rotor_krpm"], 0.0, 100.0) * 1000.0 * 2.0 * math.pi / 60.0
    begin_c = 0.5 * (w["gradient_c"] + w["rotor_start_c"])
    depth = _clip(w["sample_ul"] / 1000.0 / area / 2.0, 0.0, 80.0)
    steps = 200
    dt_h = hours / steps
    for i in range(steps):
        temp = w["rotor_c"] + (begin_c - w["rotor_c"]) * math.exp(-(i + 0.5) * dt_h)
        pct = _sucrose_at(w, depth * area)
        buoyant = (1.37 - _density(pct)) / 0.372
        speed = svedberg * 1e-13 * omega * omega * (meniscus + depth) * buoyant * 1.002 / _viscosity(pct, temp)
        depth = _clip(depth + speed * dt_h * 3600.0, 0.0, height + 60.0)
    return depth * area


def _below(x, centre, sd):
    return 0.5 * (1.0 + math.erf((x - centre) / (sd * math.sqrt(2.0))))


def _colour(w, d, mg_ml):
    top = max(0.0, w["substrate_od"])
    if top < 1e-6:
        return 0.0
    made = max(0.0, d["od_per_mg_ml"] * mg_ml)
    return top * (1.0 - math.exp(-min(500.0, made / top)))


def _reader(w, colour):
    return min(4.0, w["reader_gain"] * (0.05 + colour) + w["reader_off_od"])


def act_s1(w, d):
    w["light_pct"] = _clip(d["set_light_pct"] * w["balance_gain"], 0.0, 66.0)
    w["heavy_pct"] = _clip(d["set_heavy_pct"] * w["balance_gain"], 0.0, 66.0)


def check_s1(w, d, look):
    look("refractometer on the light solution, percent sucrose", w["light_pct"] + w["refract_off_pct"], 4.5, 5.5)
    look("refractometer on the heavy solution, percent sucrose", w["heavy_pct"] + w["refract_off_pct"], 19.3, 20.7)


def act_s2(w, d):
    w["gradient_ml"] = d["set_gradient_ml"]


def check_s2(w, d, look):
    look("ruler, liquid surface below the tube rim, mm", 89.0 - w["gradient_ml"] / 0.154, 11.0, 16.5)


def act_s3(w, d):
    w["sample_ul"] = _clip(d["set_sample_ul"] * w["pipette_gain"], 0.0, 1000.0)


def check_s3(w, d, look):
    look("microvolume spectrophotometer A280 protein, mg/ml", w["sample_mg_ml"] + w["nano_off_mg_ml"], 1.5, 2.5)


def act_s4(w, d):
    w["imbalance_g"] = _clip(d["set_diff_g"] - w["pan_off_g"], -15.0, 15.0)


def check_s4(w, d, look):
    look("pan balance, difference between opposite buckets, g", w["imbalance_g"] + w["pan_off_g"], -0.1, 0.1)


def act_s5(w, d):
    w["rotor_krpm"] = _clip(d["set_krpm"] + w["speed_off_krpm"], 0.0, 41.0)
    w["rotor_c"] = _clip(d["set_c"] + w["ir_off_c"], 0.0, 45.0)
    w["vacuum_um"] = d["pump_base_um"]


def check_s5(w, d, look):
    look("centrifuge display, speed, thousand rpm", w["rotor_krpm"] - w["speed_off_krpm"], 39.8, 40.2)
    look("centrifuge display, rotor temperature by infrared sensor, C", w["rotor_c"] - w["ir_off_c"], 2.0, 6.0)
    look("centrifuge display, chamber vacuum, micron", w["vacuum_um"], 0.0, 50.0)


def act_s6(w, d):
    friction = _clip(0.01 * (w["vacuum_um"] - 50.0), 0.0, 25.0)
    w["rotor_c"] = _clip(w["rotor_c"] + friction, 0.0, 45.0)
    hours = _clip(d["set_h"] + w["timer_off_h"], 0.0, 100.0)
    d["free_band_ml"] = _sediment(w, 7.0, hours)
    d["complex_band_ml"] = _sediment(w, 19.0, hours)
    span = (w["heavy_pct"] - w["light_pct"]) * (1.0 - _clip(w["mixed_frac"], 0.0, 1.0))
    convection = 15.0 * _clip(1.0 - span / 7.0, 0.0, 2.0)
    sample_density = 1.0 + 0.0025 * w["sample_glycerol_pct"] + 0.0003 * w["sample_mg_ml"]
    top_density = _density(_sucrose_at(w, w["sample_ul"] / 1000.0))
    streaming = _clip(1500.0 * (sample_density - top_density), 0.0, 40.0)
    diffusion = 2.5 * math.sqrt(hours / 12.0)
    layer = _clip(w["sample_ul"] / 1000.0 / 0.154, 0.0, 80.0) / 3.46
    mixing = _clip(w["layer_mix_mm"], 0.0, 80.0)
    shaking = _clip(10.0 * abs(w["imbalance_g"]), 0.0, 40.0)
    d["run_sd_mm"] = math.sqrt(diffusion ** 2 + layer ** 2 + mixing ** 2 + shaking ** 2 + convection ** 2 + streaming ** 2)
    loss = 0.004 * hours * 3.0 ** ((_clip(w["rotor_c"], -10.0, 60.0) - 4.0) / 10.0)
    d["active_frac"] = math.exp(-min(500.0, loss))


def check_s6(w, d, look):
    look("run log, speed, thousand rpm", w["rotor_krpm"] - w["speed_off_krpm"], 39.8, 40.2)
    look("run log, rotor temperature, C", w["rotor_c"] - w["ir_off_c"], 2.0, 6.0)
    look("run log, chamber vacuum, micron", w["vacuum_um"], 0.0, 50.0)
    look("start and stop times written in the rotor logbook, h", d["set_h"] + w["timer_off_h"], 11.5, 12.5, stops=False)


def act_s7(w, d):
    w["fraction_ml"] = _clip(d["set_flow_ml_min"] * w["pump_gain"] * d["set_tube_s"] / 60.0, 0.0, 2.0)
    jolt = _clip(w["stop_jolt_mm"], 0.0, 80.0)
    standing = 0.5 * math.sqrt(_clip(w["stand_h"], 0.0, 200.0))
    d["band_sd_ml"] = 0.154 * math.sqrt(d["run_sd_mm"] ** 2 + jolt ** 2 + standing ** 2)


def check_s7(w, d, look):
    size = max(0.02, w["fraction_ml"])
    shift = w["dead_ml"] - d["entered_dead_ml"]
    look("graduations on a collection tube, ml", w["fraction_ml"], 0.44, 0.56)
    look("number of fractions until air comes through", math.ceil(_total_ml(w) / size), 22.0, 26.0)
    look("refractometer on fraction 2, percent sucrose", _sucrose_at(w, 1.5 * size - shift) + w["refract_off_pct"], 4.5, 7.5)
    look("refractometer on fraction 22, percent sucrose", _sucrose_at(w, 21.5 * size - shift) + w["refract_off_pct"], 16.5, 20.0)


def act_s8(w, d):
    w["assay_ul"] = d["set_assay_ul"]
    w["plate_c"] = _clip(d["set_plate_c"] + w["plate_off_c"], 4.0, 70.0)


def check_s8(w, d, look):
    look("plate incubator display, C", w["plate_c"] - w["plate_off_c"], 36.0, 38.0)


def act_s9(w, d):
    minutes = _clip(d["set_plate_min"] + w["read_late_min"], 0.0, 1000.0)
    temp = _clip(w["plate_c"], 0.0, 90.0)
    warm = 2.0 ** ((temp - 37.0) / 10.0) / (1.0 + math.exp((temp - 52.0) / 2.0))
    d["od_per_mg_ml"] = 3.0 * max(0.0, w["assay_ul"]) / 20.0 * minutes / 30.0 * warm


def check_s9(w, d, look):
    look("plate reader, blank wells, OD", _reader(w, max(0.0, w["blank_extra_od"])), 0.02, 0.12)
    look("plate reader, positive control well, OD", _reader(w, _colour(w, d, 0.25)), 0.5, 0.95)


def result(w, d, effect):
    complexed = 0.08 + 0.55 * effect
    size = w["fraction_ml"]
    if size < 0.02:
        return 0.0
    active_mg = max(0.0, w["sample_mg_ml"]) * max(0.0, w["sample_ul"]) / 1000.0 * d["active_frac"]
    shift = w["dead_ml"] - d["entered_dead_ml"]
    end_ml = _total_ml(w) + shift
    sd = math.sqrt(d["band_sd_ml"] ** 2 + _clip(w["collect_mix_ml"], 0.0, 50.0) ** 2)
    sd = max(0.01, sd)
    free_at = d["free_band_ml"] + shift
    complex_at = d["complex_band_ml"] + shift
    blank = _reader(w, max(0.0, w["blank_extra_od"]))
    total = 0.0
    heavy = 0.0
    for number in range(1, 25):
        low = min(end_ml, (number - 1) * size)
        high = min(end_ml, number * size)
        free_part = _below(high, free_at, sd) - _below(low, free_at, sd)
        complex_part = _below(high, complex_at, sd) - _below(low, complex_at, sd)
        mg_ml = active_mg * ((1.0 - complexed) * free_part + complexed * complex_part) / size
        net = max(0.0, _reader(w, _colour(w, d, mg_ml)) - blank)
        total += net
        if d["heavy_first"] <= number <= d["heavy_last"]:
            heavy += net
    if total < 0.1:
        return 0.0
    return 100.0 * heavy / total


FLAT = 30.0
