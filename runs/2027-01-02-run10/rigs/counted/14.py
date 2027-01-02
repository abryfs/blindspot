NAME = "Cone-and-plate rotational rheometer"
SUMMARY = "A liquid carrying a thickening additive is sheared between a 50 mm, 1 degree cone and a Peltier plate at 25 C on an air-bearing rotational rheometer. The instrument turns motor torque and cone speed into a shear viscosity using the stored cone geometry. The result is the viscosity of the treated liquid in mPa.s at 100 1/s, where the liquid without a working additive reads about 100."
STEPS = [
    {"id": "s1", "does": "Open the air supply, switch on the rheometer and run the free-rotation torque check"},
    {"id": "s2", "does": "Mount the 50 mm, 1 degree cone and load its stored geometry values"},
    {"id": "s3", "does": "Start the coolant, set the Peltier plate to 25 C and let it settle"},
    {"id": "s4", "does": "Wipe the plate and cone and zero the gap by touching down"},
    {"id": "s5", "does": "Measure a certified standard oil, compare it with its certificate, then clean and dry the plate and cone"},
    {"id": "s6", "does": "Weigh the additive into the liquid, mix it, and pipette the sample onto the plate"},
    {"id": "s7", "does": "Lower the cone to the measuring gap and trim the excess at the rim"},
    {"id": "s8", "does": "Fit the solvent trap and start the rest for temperature and structure recovery"},
    {"id": "s9", "does": "End the rest, shear at 100 1/s and read the viscosity"},
]


def start():
    w = {
        "air_bar": 0.0,
        "residual_torque_unm": 0.0,
        "torque_gain": 1.0,
        "encoder_gain": 1.0,
        "cone_radius_mm": 25.0,
        "cone_angle_deg": 1.0,
        "cone_trunc_mm": 0.1,
        "plate_c": 22.0,
        "pt100_off_c": 0.0,
        "coolant_lpm": 0.0,
        "zero_debris_mm": 0.0,
        "lift_gain": 1.0,
        "oil_mpas": 200.0,
        "oil_fill_frac": 0.0,
        "solvent_left_ml": 0.0,
        "dose_pct": 0.0,
        "dissolved_frac": 1.0,
        "sample_ml": 0.0,
        "bubble_frac": 0.0,
        "sample_load_c": 22.0,
        "gap_mm": 50.0,
        "rim_fill_frac": 0.0,
        "overhang_mm": 0.0,
        "hold_s": 0.0,
        "hood_off_c": 0.0,
        "trap_open_frac": 0.0,
        "motor_rad_s": 0.0,
        "slip_frac": 0.0,
        "point_s": 0.0,
    }
    d = {
        "air_set_bar": 5.0,
        "radius_mm": 25.0,
        "angle_deg": 1.0,
        "trunc_mm": 0.1,
        "set_c": 25.0,
        "coolant_set_lpm": 0.6,
        "oil_cert_mpas": 200.0,
        "dose_set_pct": 1.0,
        "sample_set_ml": 0.65,
        "hold_set_s": 180.0,
        "rate_set_1s": 100.0,
        "point_set_s": 30.0,
        "start_lag_c": 0.0,
        "rebuilt_frac": 1.0,
        "lost_frac": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["air_bar", "residual_torque_unm", "torque_gain", "encoder_gain"],
    "s2": ["cone_radius_mm", "cone_angle_deg", "cone_trunc_mm"],
    "s3": ["plate_c", "pt100_off_c", "coolant_lpm"],
    "s4": ["zero_debris_mm", "lift_gain"],
    "s5": ["oil_mpas", "oil_fill_frac", "solvent_left_ml"],
    "s6": ["dose_pct", "dissolved_frac", "sample_ml", "bubble_frac", "sample_load_c"],
    "s7": ["gap_mm", "rim_fill_frac", "overhang_mm"],
    "s8": ["hold_s", "hood_off_c", "trap_open_frac"],
    "s9": ["motor_rad_s", "slip_frac", "point_s"],
}

TYPICAL = {
    "air_bar": 0.1,
    "residual_torque_unm": 0.1,
    "torque_gain": 0.005,
    "encoder_gain": 0.001,
    "cone_radius_mm": 0.02,
    "cone_angle_deg": 0.005,
    "cone_trunc_mm": 0.001,
    "plate_c": 0.05,
    "pt100_off_c": 0.1,
    "coolant_lpm": 0.05,
    "zero_debris_mm": 0.002,
    "lift_gain": 0.005,
    "oil_mpas": 1.0,
    "oil_fill_frac": 0.01,
    "solvent_left_ml": 0.003,
    "dose_pct": 0.01,
    "dissolved_frac": 0.02,
    "sample_ml": 0.02,
    "bubble_frac": 0.005,
    "sample_load_c": 1.0,
    "gap_mm": 0.001,
    "rim_fill_frac": 0.01,
    "overhang_mm": 0.1,
    "hold_s": 5.0,
    "hood_off_c": 0.1,
    "trap_open_frac": 0.05,
    "motor_rad_s": 0.002,
    "slip_frac": 0.01,
    "point_s": 1.0,
}

DRIFTS = [
    "air_bar",
    "residual_torque_unm",
    "torque_gain",
    "plate_c",
    "pt100_off_c",
    "coolant_lpm",
    "bubble_frac",
    "gap_mm",
    "rim_fill_frac",
    "overhang_mm",
    "hood_off_c",
    "trap_open_frac",
]

LIMITS = {
    "air_bar": [0.0, 10.0],
    "residual_torque_unm": [-200.0, 200.0],
    "torque_gain": [0.0, 2.0],
    "encoder_gain": [0.5, 1.5],
    "cone_radius_mm": [10.0, 30.0],
    "cone_angle_deg": [0.3, 5.0],
    "cone_trunc_mm": [0.0, 0.5],
    "plate_c": [-40.0, 200.0],
    "pt100_off_c": [-20.0, 20.0],
    "coolant_lpm": [0.0, 5.0],
    "zero_debris_mm": [0.0, 2.0],
    "lift_gain": [0.5, 1.5],
    "oil_mpas": [0.0, 2000.0],
    "oil_fill_frac": [0.0, 1.0],
    "solvent_left_ml": [0.0, 2.0],
    "dose_pct": [0.0, 20.0],
    "dissolved_frac": [0.0, 1.0],
    "sample_ml": [0.0, 5.0],
    "bubble_frac": [0.0, 1.0],
    "sample_load_c": [0.0, 100.0],
    "gap_mm": [0.0, 200.0],
    "rim_fill_frac": [0.0, 1.0],
    "overhang_mm": [0.0, 10.0],
    "hold_s": [0.0, 36000.0],
    "hood_off_c": [-20.0, 20.0],
    "trap_open_frac": [0.0, 1.0],
    "motor_rad_s": [0.0, 314.0],
    "slip_frac": [0.0, 1.0],
    "point_s": [0.0, 3600.0],
}


def act_s1(w, d):
    w["air_bar"] = d["air_set_bar"]


def check_s1(w, d, look):
    drag = 400.0 * max(0.0, 3.5 - max(0.0, w["air_bar"]))
    look("air supply gauge, bar", w["air_bar"], 4.5, 6.0)
    look("torque in free rotation without a sample, uN.m", drag * w["torque_gain"] + w["residual_torque_unm"], -1.0, 1.0)


def act_s2(w, d):
    pass


def check_s2(w, d, look):
    look("cone angle read from the cone's chip, deg", d["angle_deg"], 0.97, 1.03, stops=False)
    look("cone radius read from the cone's chip, mm", d["radius_mm"], 24.9, 25.1, stops=False)


def act_s3(w, d):
    w["coolant_lpm"] = d["coolant_set_lpm"]
    w["plate_c"] = min(200.0, max(-40.0, d["set_c"] + w["pt100_off_c"]))


def check_s3(w, d, look):
    look("Peltier plate temperature display, C", w["plate_c"] - w["pt100_off_c"], 24.9, 25.1)
    look("coolant flow indicator, l/min", w["coolant_lpm"], 0.4, 1.5, stops=False)


def act_s4(w, d):
    pass


def check_s4(w, d, look):
    seen = w["zero_debris_mm"] if w["zero_debris_mm"] >= 0.05 else 0.0
    look("height of residue seen by eye on the plate, mm", seen, 0.0, 0.049)


def act_s5(w, d):
    w["oil_fill_frac"] = 1.0
    if w["coolant_lpm"] < 0.3:
        hot = d["set_c"] + w["pt100_off_c"] + 30.0 * (1.0 - max(0.0, w["coolant_lpm"]) / 0.3)
        w["plate_c"] = min(200.0, max(w["plate_c"], hot))


def check_s5(w, d, look):
    k = 2.0 / 3.0 * math.pi * 1e-6
    radius = min(100.0, max(1.0, w["cone_radius_mm"]))
    slope = math.tan(math.radians(min(20.0, max(0.05, w["cone_angle_deg"]))))
    gap = min(200.0, max(0.0, d["trunc_mm"] * w["lift_gain"] + w["zero_debris_mm"]))
    extra = (gap - min(5.0, max(0.0, w["cone_trunc_mm"]))) / (radius * slope)
    gap_factor = 1.0 / max(0.1, 1.0 + 1.5 * extra)
    nominal_slope = math.tan(math.radians(d["angle_deg"]))
    speed = d["rate_set_1s"] * nominal_slope * w["encoder_gain"]
    rate = max(0.0, speed) / slope * gap_factor
    temp = min(250.0, max(-50.0, w["plate_c"]))
    eta = max(0.0, w["oil_mpas"]) * math.exp(-0.055 * (temp - 25.0))
    fill = min(1.0, max(0.0, w["oil_fill_frac"]))
    drag = 400.0 * max(0.0, 3.5 - max(0.0, w["air_bar"]))
    torque = (k * radius * radius * radius * fill * eta * rate + drag) * w["torque_gain"] + w["residual_torque_unm"]
    torque = min(200000.0, max(-200000.0, torque))
    value = torque / (k * d["radius_mm"] ** 3 * d["rate_set_1s"])
    look("viscosity of the standard oil, certificate 200 mPa.s", value, 190.0, 210.0)
    look("plate temperature display during the oil run, C", w["plate_c"] - w["pt100_off_c"], 24.9, 25.1)


def act_s6(w, d):
    w["dose_pct"] = d["dose_set_pct"]
    w["sample_ml"] = d["sample_set_ml"]


def check_s6(w, d, look):
    look("additive by balance, percent of the liquid", w["dose_pct"], 0.97, 1.03)
    look("additive dissolved, judged by eye as a fraction", w["dissolved_frac"], 0.8, 1.0, stops=False)
    seen = w["bubble_frac"] if w["bubble_frac"] >= 0.03 else 0.0
    look("bubbles seen in the loaded sample, fraction", seen, 0.0, 0.029)


def act_s7(w, d):
    w["gap_mm"] = min(200.0, max(0.0, d["trunc_mm"] * w["lift_gain"] + w["zero_debris_mm"]))
    radius = min(100.0, max(1.0, w["cone_radius_mm"]))
    slope = math.tan(math.radians(min(20.0, max(0.05, w["cone_angle_deg"]))))
    lifted = max(0.0, w["gap_mm"] - w["cone_trunc_mm"])
    needed = (2.0 / 3.0 * math.pi * radius * radius * radius * slope + math.pi * radius * radius * lifted) / 1000.0
    w["rim_fill_frac"] = min(1.0, max(0.0, w["sample_ml"]) / max(1e-6, needed))
    w["overhang_mm"] = 0.0


def check_s7(w, d, look):
    lift = w["lift_gain"] if w["lift_gain"] > 0.01 else 0.01
    look("gap display, mm", (w["gap_mm"] - w["zero_debris_mm"]) / lift, 0.098, 0.102)
    look("gap filled to the rim, judged by eye as a fraction", w["rim_fill_frac"], 0.95, 1.0)
    look("sample standing out past the rim, by eye, mm", w["overhang_mm"], 0.0, 0.7)


def act_s8(w, d):
    w["hold_s"] = d["hold_set_s"]
    w["trap_open_frac"] = 0.0
    if w["coolant_lpm"] < 0.3:
        hot = d["set_c"] + w["pt100_off_c"] + 30.0 * (1.0 - max(0.0, w["coolant_lpm"]) / 0.3)
        w["plate_c"] = min(200.0, max(w["plate_c"], hot))


def check_s8(w, d, look):
    look("plate temperature display at the start of the rest, C", w["plate_c"] - w["pt100_off_c"], 24.9, 25.1)
    look("solvent trap seating, by eye, fraction open", w["trap_open_frac"], 0.0, 0.3, stops=False)


def act_s9(w, d):
    if w["coolant_lpm"] < 0.3:
        hot = d["set_c"] + w["pt100_off_c"] + 30.0 * (1.0 - max(0.0, w["coolant_lpm"]) / 0.3)
        w["plate_c"] = min(200.0, max(w["plate_c"], hot))
    hold = min(1e6, max(0.0, w["hold_s"]))
    d["start_lag_c"] = (w["sample_load_c"] - w["plate_c"]) * math.exp(-hold / 10.0)
    d["rebuilt_frac"] = 1.0 - 0.3 * math.exp(-hold / 20.0)
    opening = min(1.0, max(0.0, w["trap_open_frac"]))
    d["lost_frac"] = min(0.95, (2e-6 + 2e-4 * opening) * hold)
    w["motor_rad_s"] = min(314.0, max(0.0, d["rate_set_1s"] * math.tan(math.radians(d["angle_deg"])) * w["encoder_gain"]))
    w["point_s"] = d["point_set_s"]


def check_s9(w, d, look):
    encoder = max(0.01, w["encoder_gain"])
    shown_rate = w["motor_rad_s"] / encoder / math.tan(math.radians(d["angle_deg"]))
    look("plate temperature display through the rest and the run, C", w["plate_c"] - w["pt100_off_c"], 24.9, 25.1)
    look("shear rate from the speed encoder, 1/s", shown_rate, 99.0, 101.0)
    look("air supply pressure switch, bar", w["air_bar"], 4.5, 6.0)
    look("rest time in the run log, s", w["hold_s"], 170.0, 200.0, stops=False)
    look("measuring point duration in the run log, s", w["point_s"], 25.0, 35.0, stops=False)
    look("gap still filled to the rim after the run, by eye", w["rim_fill_frac"], 0.95, 1.0, stops=False)


def result(w, d, effect):
    k = 2.0 / 3.0 * math.pi * 1e-6
    radius = min(100.0, max(1.0, w["cone_radius_mm"]))
    slope = math.tan(math.radians(min(20.0, max(0.05, w["cone_angle_deg"]))))
    gap = min(200.0, max(0.0, w["gap_mm"]))
    extra = (gap - min(5.0, max(0.0, w["cone_trunc_mm"]))) / (radius * slope)
    gap_factor = 1.0 / max(0.1, 1.0 + 1.5 * extra)
    speed = min(314.0, max(0.0, w["motor_rad_s"]))
    shown_rate = speed / max(0.01, w["encoder_gain"]) / math.tan(math.radians(d["angle_deg"]))
    if shown_rate < 1e-6:
        return 0.0
    rate = speed / slope * gap_factor
    dose = min(20.0, max(0.0, w["dose_pct"])) * min(1.0, max(0.0, w["dissolved_frac"]))
    eta = 100.0 * (1.0 + 0.6 * effect * min(3.0, dose))
    temp = min(250.0, max(-50.0, w["plate_c"] + w["hood_off_c"] + d["start_lag_c"]))
    eta = eta * math.exp(-0.025 * (temp - 25.0))
    eta = eta * (max(0.001, rate) / 100.0) ** -0.1
    sample = min(100.0, max(0.0, w["sample_ml"]))
    solvent = min(100.0, max(0.0, w["solvent_left_ml"]))
    strength = sample / max(1e-6, sample + solvent)
    eta = eta * strength ** 2.5
    kept = 1.0 - min(0.95, max(0.0, d["lost_frac"]))
    eta = eta * kept ** -2.5 * d["rebuilt_frac"]
    eta = eta * (1.0 - min(1.0, max(0.0, w["bubble_frac"])))
    fill = min(1.0, max(0.0, w["rim_fill_frac"])) * kept
    rim = 1.0 + min(10.0, max(0.0, w["overhang_mm"])) / radius
    grip = 1.0 - min(1.0, max(0.0, w["slip_frac"]))
    settled = 1.0 - math.exp(-min(1e5, max(0.0, w["point_s"])) / 2.0)
    sample_torque = k * radius * radius * radius * fill * rim * eta * rate * grip * settled
    drag = 400.0 * max(0.0, 3.5 - max(0.0, w["air_bar"]))
    rub = 200.0 * max(0.0, 1.0 - gap / 0.005)
    torque = (sample_torque + drag + rub) * w["torque_gain"] + w["residual_torque_unm"]
    torque = min(200000.0, max(-200000.0, torque))
    return torque / (k * d["radius_mm"] ** 3 * shown_rate)


FLAT = 130.0
