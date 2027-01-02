NAME = "Gravimetric pipette calibration check"
SUMMARY = "A 1000 ul air-displacement pipette is checked by weighing ten deliveries of pure water on an analytical balance. The mean net mass is corrected for evaporation and converted with the Z factor for water temperature and air pressure. The result is the mean delivered volume in microlitres, and a mean below the lower tolerance is read as the pipette not delivering its set volume."
STEPS = [
    {"id": "s1", "does": "Leave water, pipette and tips in the weighing room overnight, then read water temperature, room temperature, humidity and air pressure"},
    {"id": "s2", "does": "Level the warmed-up balance, run its internal adjustment and weigh a 20 g check weight"},
    {"id": "s3", "does": "Put the weighing vessel with a layer of water and its evaporation trap on the pan, close the draught shield and tare"},
    {"id": "s4", "does": "Set the pipette to 1000 ul, fit a new tip and watch a filled tip for drips"},
    {"id": "s5", "does": "Pre-wet the tip and aspirate water for each of the ten deliveries"},
    {"id": "s6", "does": "Dispense each of the ten deliveries into the tared vessel and record the net masses"},
    {"id": "s7", "does": "Run a ten minute evaporation blank, then read the room, the water and the check weight again"},
    {"id": "s8", "does": "Enter masses, temperature and pressure in the calibration sheet and read the mean volume"},
]


def start():
    w = {
        "room_c": 21.0,
        "water_c": 18.0,
        "pipette_c": 23.0,
        "equilibration_h": 12.0,
        "humidity_pct": 50.0,
        "pressure_hpa": 1013.0,
        "water_probe_off_c": 0.0,
        "room_sensor_off_c": 0.0,
        "hygrometer_off_pct": 0.0,
        "barometer_off_hpa": 0.0,
        "tilt_mrad": 0.0,
        "warmup_h": 24.0,
        "cell_sens": 1.0,
        "internal_weight_err_ppm": 0.0,
        "check_weight_err_mg": 0.0,
        "vessel_water_ml": 0.0,
        "trap_open_frac": 0.05,
        "draught_mg": 0.0,
        "zero_creep_mg_min": 0.0,
        "dial_ul": 500.0,
        "dial_misread_ul": 0.0,
        "tip_leak_frac": 0.0,
        "prewet_rinses": 5.0,
        "immersion_mm": 3.0,
        "dwell_s": 1.0,
        "hand_warming_c": 0.0,
        "plunger_overtravel_ul": 0.0,
        "aspirated_ul": 0.0,
        "tip_film_ul": 0.0,
        "outside_drop_ul": 0.0,
        "splash_ul": 0.0,
        "static_shift_mg": 0.0,
        "cycle_min": 0.5,
        "blank_time_err_min": 0.0,
        "blank_disturb_mg": 0.0,
        "end_probe_err_c": 0.0,
        "typed_temp_err_c": 0.0,
        "typed_pressure_err_hpa": 0.0,
        "reading_slip_mg": 0.0,
        "z_err_rel": 0.0,
    }
    d = {
        "supplied_water_c": 18.0,
        "pipette_store_c": 23.0,
        "water_read_start_c": 0.0,
        "water_read_end_c": 0.0,
        "pressure_read_hpa": 0.0,
        "adjust_factor": 1.0,
        "check_weight_mg": 20000.0,
        "vessel_set_ml": 10.0,
        "set_ul": 1000.0,
        "blank_set_min": 10.0,
        "cycle_read_min": 0.0,
        "net_from_aspirated_mg": 0.0,
        "net_from_other_mg": 0.0,
        "blank_loss_mg_min": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["room_c", "water_c", "pipette_c", "equilibration_h", "humidity_pct", "pressure_hpa", "water_probe_off_c", "room_sensor_off_c", "hygrometer_off_pct", "barometer_off_hpa"],
    "s2": ["tilt_mrad", "warmup_h", "cell_sens", "internal_weight_err_ppm", "check_weight_err_mg"],
    "s3": ["vessel_water_ml", "trap_open_frac", "draught_mg", "zero_creep_mg_min"],
    "s4": ["dial_ul", "dial_misread_ul", "tip_leak_frac"],
    "s5": ["prewet_rinses", "immersion_mm", "dwell_s", "hand_warming_c", "plunger_overtravel_ul", "aspirated_ul"],
    "s6": ["tip_film_ul", "outside_drop_ul", "splash_ul", "static_shift_mg", "cycle_min"],
    "s7": ["blank_time_err_min", "blank_disturb_mg", "end_probe_err_c"],
    "s8": ["typed_temp_err_c", "typed_pressure_err_hpa", "reading_slip_mg", "z_err_rel"],
}

TYPICAL = {
    "room_c": 0.5,
    "water_c": 0.3,
    "pipette_c": 0.3,
    "equilibration_h": 2.0,
    "humidity_pct": 5.0,
    "pressure_hpa": 5.0,
    "water_probe_off_c": 0.1,
    "room_sensor_off_c": 0.3,
    "hygrometer_off_pct": 2.0,
    "barometer_off_hpa": 1.0,
    "tilt_mrad": 0.2,
    "warmup_h": 4.0,
    "cell_sens": 0.00001,
    "internal_weight_err_ppm": 5.0,
    "check_weight_err_mg": 0.05,
    "vessel_water_ml": 1.0,
    "trap_open_frac": 0.02,
    "draught_mg": 0.02,
    "zero_creep_mg_min": 0.01,
    "dial_ul": 0.5,
    "dial_misread_ul": 0.5,
    "tip_leak_frac": 0.0005,
    "prewet_rinses": 1.0,
    "immersion_mm": 1.0,
    "dwell_s": 0.3,
    "hand_warming_c": 0.3,
    "plunger_overtravel_ul": 1.0,
    "aspirated_ul": 1.0,
    "tip_film_ul": 0.5,
    "outside_drop_ul": 0.3,
    "splash_ul": 0.2,
    "static_shift_mg": 0.05,
    "cycle_min": 0.1,
    "blank_time_err_min": 0.2,
    "blank_disturb_mg": 0.05,
    "end_probe_err_c": 0.1,
    "typed_temp_err_c": 0.1,
    "typed_pressure_err_hpa": 1.0,
    "reading_slip_mg": 0.1,
    "z_err_rel": 0.0001,
}

DRIFTS = [
    "room_c",
    "water_c",
    "pipette_c",
    "humidity_pct",
    "pressure_hpa",
    "water_probe_off_c",
    "room_sensor_off_c",
    "tilt_mrad",
    "cell_sens",
    "vessel_water_ml",
    "trap_open_frac",
    "draught_mg",
    "zero_creep_mg_min",
    "dial_ul",
    "tip_leak_frac",
]

LIMITS = {
    "room_c": [5.0, 45.0],
    "water_c": [0.0, 60.0],
    "pipette_c": [5.0, 45.0],
    "equilibration_h": [0.0, 100.0],
    "humidity_pct": [0.0, 100.0],
    "pressure_hpa": [600.0, 1085.0],
    "water_probe_off_c": [-20.0, 20.0],
    "room_sensor_off_c": [-20.0, 20.0],
    "hygrometer_off_pct": [-50.0, 50.0],
    "barometer_off_hpa": [-200.0, 200.0],
    "tilt_mrad": [-100.0, 100.0],
    "warmup_h": [0.0, 1000.0],
    "cell_sens": [0.0, 1.5],
    "internal_weight_err_ppm": [-10000.0, 10000.0],
    "check_weight_err_mg": [-100.0, 100.0],
    "vessel_water_ml": [0.0, 50.0],
    "trap_open_frac": [0.0, 1.0],
    "draught_mg": [-50.0, 50.0],
    "zero_creep_mg_min": [-20.0, 20.0],
    "dial_ul": [100.0, 1050.0],
    "dial_misread_ul": [-900.0, 50.0],
    "tip_leak_frac": [0.0, 1.0],
    "prewet_rinses": [0.0, 20.0],
    "immersion_mm": [0.0, 60.0],
    "dwell_s": [0.0, 30.0],
    "hand_warming_c": [-5.0, 12.0],
    "plunger_overtravel_ul": [0.0, 200.0],
    "aspirated_ul": [0.0, 1250.0],
    "tip_film_ul": [0.0, 1000.0],
    "outside_drop_ul": [0.0, 50.0],
    "splash_ul": [0.0, 1000.0],
    "static_shift_mg": [-100.0, 100.0],
    "cycle_min": [0.1, 30.0],
    "blank_time_err_min": [-10.0, 60.0],
    "blank_disturb_mg": [-1000.0, 1000.0],
    "end_probe_err_c": [-20.0, 20.0],
    "typed_temp_err_c": [-100.0, 100.0],
    "typed_pressure_err_hpa": [-1000.0, 1000.0],
    "reading_slip_mg": [-1000.0, 1000.0],
    "z_err_rel": [-0.1, 0.1],
}


def act_s1(w, d):
    hours = max(0.0, w["equilibration_h"])
    w["water_c"] = w["room_c"] + (d["supplied_water_c"] - w["room_c"]) * math.exp(-hours / 1.0)
    w["pipette_c"] = w["room_c"] + (d["pipette_store_c"] - w["room_c"]) * math.exp(-hours / 0.5)
    d["water_read_start_c"] = round(w["water_c"] + w["water_probe_off_c"], 1)
    d["pressure_read_hpa"] = round(w["pressure_hpa"] + w["barometer_off_hpa"], 0)


def check_s1(w, d, look):
    look("water thermometer at start, C", d["water_read_start_c"], 17.0, 25.0)
    look("room temperature on the thermohygrometer, C", w["room_c"] + w["room_sensor_off_c"], 17.0, 25.0)
    look("relative humidity on the thermohygrometer, %", w["humidity_pct"] + w["hygrometer_off_pct"], 40.0, 80.0)
    look("barometer, hPa", d["pressure_read_hpa"], 940.0, 1060.0, stops=False)


def act_s2(w, d):
    tilt = min(1.5, max(-1.5, w["tilt_mrad"] / 1000.0))
    signal = w["cell_sens"] * math.cos(tilt) * (1.0 + w["internal_weight_err_ppm"] * 1e-6)
    d["adjust_factor"] = min(1.1, max(0.9, 1.0 / max(1e-6, signal)))


def check_s2(w, d, look):
    tilt = min(1.5, max(-1.5, w["tilt_mrad"] / 1000.0))
    gain = w["cell_sens"] * math.cos(tilt) * d["adjust_factor"]
    look("bubble level off centre, mrad", w["tilt_mrad"], -1.0, 1.0)
    look("20 g check weight on the balance, mg", round(gain * (d["check_weight_mg"] + w["check_weight_err_mg"]), 2), 19998.0, 20002.0)


def act_s3(w, d):
    w["vessel_water_ml"] = d["vessel_set_ml"]


def check_s3(w, d, look):
    tw = min(100.0, max(0.0, w["water_c"]))
    tr = min(100.0, max(0.0, w["room_c"]))
    rh = min(100.0, max(0.0, w["humidity_pct"])) / 100.0
    deficit = 6.112 * math.exp(17.62 * tw / (243.12 + tw)) - rh * 6.112 * math.exp(17.62 * tr / (243.12 + tr))
    dry = 0.3 * min(1.0, max(0.0, 1.0 - w["vessel_water_ml"] / 3.0))
    exposed = min(1.0, max(0.0, w["trap_open_frac"]) + dry)
    evaporation = 1.7 * exposed * deficit / 12.0
    creep = w["zero_creep_mg_min"] + 2.0 * math.exp(-max(0.0, w["warmup_h"]) / 0.5)
    look("water layer in the vessel by eye, ml", w["vessel_water_ml"], 5.0, 20.0)
    look("tared display after one minute, mg", round(creep - evaporation + w["draught_mg"], 2), -0.3, 0.3)
    look("spread of the display while settling, mg", abs(w["draught_mg"]), 0.0, 0.1)


def act_s4(w, d):
    w["dial_ul"] = min(1050.0, max(100.0, d["set_ul"] + w["dial_misread_ul"]))


def check_s4(w, d, look):
    look("volume counter as read by the operator, ul", w["dial_ul"] - w["dial_misread_ul"], 999.0, 1001.0)
    look("drop on the filled tip after 20 s by eye, ul", w["dial_ul"] * w["tip_leak_frac"], 0.0, 10.0)


def act_s5(w, d):
    dial = min(1050.0, max(0.0, w["dial_ul"]))
    rh = min(100.0, max(0.0, w["humidity_pct"])) / 100.0
    leak = min(1.0, max(0.0, w["tip_leak_frac"]))
    warm = w["pipette_c"] + w["hand_warming_c"] - w["water_c"]
    unwetted = 8.0 * (1.0 - rh) * math.exp(-max(0.0, w["prewet_rinses"]))
    unfilled = 0.05 * math.exp(-max(0.0, w["dwell_s"]) / 0.15)
    air_drawn = min(1.0, max(0.0, 1.0 - w["immersion_mm"]))
    volume = dial * (1.0 + 0.0015 * warm - unfilled)
    volume = volume + w["plunger_overtravel_ul"] - unwetted - 0.3 * (w["immersion_mm"] - 3.0)
    volume = volume * (1.0 - leak) * (1.0 - air_drawn)
    w["aspirated_ul"] = min(1250.0, max(0.0, volume))


def check_s5(w, d, look):
    look("liquid level in the tip by eye, ul", w["aspirated_ul"], 950.0, 1050.0)


def act_s6(w, d):
    tw = min(100.0, max(0.0, w["water_c"]))
    tr = min(100.0, max(0.0, w["room_c"]))
    rh = min(100.0, max(0.0, w["humidity_pct"])) / 100.0
    pressure = min(2000.0, max(0.0, w["pressure_hpa"]))
    water_density = (999.85308 + 0.0632693 * tw - 0.008523829 * tw ** 2 + 0.00006943248 * tw ** 3 - 0.0000003821216 * tw ** 4) / 1000.0
    air_density = (0.34848 * pressure - 0.9 * rh * math.exp(0.061 * tr)) / (tr + 273.15) / 1000.0
    buoyancy = (1.0 - air_density / water_density) / (1.0 - air_density / 8.0)
    tilt = min(1.5, max(-1.5, w["tilt_mrad"] / 1000.0))
    gain = w["cell_sens"] * math.cos(tilt) * d["adjust_factor"]
    deficit = 6.112 * math.exp(17.62 * tw / (243.12 + tw)) - rh * 6.112 * math.exp(17.62 * tr / (243.12 + tr))
    dry = 0.3 * min(1.0, max(0.0, 1.0 - w["vessel_water_ml"] / 3.0))
    exposed = min(1.0, max(0.0, w["trap_open_frac"]) + dry)
    evaporation = 1.7 * exposed * deficit / 12.0
    creep = w["zero_creep_mg_min"] + 2.0 * math.exp(-max(0.0, w["warmup_h"]) / 0.5)
    minutes = max(0.0, w["cycle_min"])
    lost = min(max(0.0, w["aspirated_ul"]), max(0.0, w["tip_film_ul"]) + max(0.0, w["splash_ul"]))
    extra = max(0.0, w["outside_drop_ul"]) - lost
    d["net_from_aspirated_mg"] = gain * buoyancy * water_density * w["aspirated_ul"]
    d["net_from_other_mg"] = gain * (buoyancy * water_density * extra - evaporation * minutes) + creep * minutes + w["static_shift_mg"] + w["draught_mg"]
    d["cycle_read_min"] = round(minutes, 2)


def check_s6(w, d, look):
    look("spread of the display at each reading, mg", abs(w["draught_mg"]), 0.0, 0.1)
    look("mean cycle time from the balance time stamps, min", d["cycle_read_min"], 0.2, 1.0, stops=False)


def act_s7(w, d):
    tw = min(100.0, max(0.0, w["water_c"]))
    tr = min(100.0, max(0.0, w["room_c"]))
    rh = min(100.0, max(0.0, w["humidity_pct"])) / 100.0
    tilt = min(1.5, max(-1.5, w["tilt_mrad"] / 1000.0))
    gain = w["cell_sens"] * math.cos(tilt) * d["adjust_factor"]
    deficit = 6.112 * math.exp(17.62 * tw / (243.12 + tw)) - rh * 6.112 * math.exp(17.62 * tr / (243.12 + tr))
    dry = 0.3 * min(1.0, max(0.0, 1.0 - w["vessel_water_ml"] / 3.0))
    exposed = min(1.0, max(0.0, w["trap_open_frac"]) + dry)
    evaporation = 1.7 * exposed * deficit / 12.0
    creep = w["zero_creep_mg_min"] + 2.0 * math.exp(-max(0.0, w["warmup_h"]) / 0.5)
    minutes = max(0.0, d["blank_set_min"] + w["blank_time_err_min"])
    change = gain * (w["blank_disturb_mg"] - evaporation * minutes) + creep * minutes + w["draught_mg"]
    d["blank_loss_mg_min"] = -round(change, 2) / max(0.1, d["blank_set_min"])
    d["water_read_end_c"] = round(w["water_c"] + w["water_probe_off_c"] + w["end_probe_err_c"], 1)


def check_s7(w, d, look):
    tilt = min(1.5, max(-1.5, w["tilt_mrad"] / 1000.0))
    gain = w["cell_sens"] * math.cos(tilt) * d["adjust_factor"]
    look("evaporation blank, mg per min", d["blank_loss_mg_min"], -0.05, 0.3)
    look("water thermometer at end, C", d["water_read_end_c"], 17.0, 25.0)
    look("water temperature change from start to end, C", d["water_read_end_c"] - d["water_read_start_c"], -0.5, 0.5)
    look("room temperature at end, C", w["room_c"] + w["room_sensor_off_c"], 17.0, 25.0)
    look("relative humidity at end, %", w["humidity_pct"] + w["hygrometer_off_pct"], 40.0, 80.0, stops=False)
    look("20 g check weight at end, mg", round(gain * (d["check_weight_mg"] + w["check_weight_err_mg"]), 2), 19998.0, 20002.0)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    look("temperature in the calibration sheet, C", 0.5 * (d["water_read_start_c"] + d["water_read_end_c"]) + w["typed_temp_err_c"], 15.0, 30.0)
    look("pressure in the calibration sheet, hPa", d["pressure_read_hpa"] + w["typed_pressure_err_hpa"], 800.0, 1100.0)


def result(w, d, effect):
    t = 0.5 * (d["water_read_start_c"] + d["water_read_end_c"]) + w["typed_temp_err_c"]
    t = min(100.0, max(0.0, t))
    p = min(2000.0, max(0.0, d["pressure_read_hpa"] + w["typed_pressure_err_hpa"]))
    water_density = (999.85308 + 0.0632693 * t - 0.008523829 * t ** 2 + 0.00006943248 * t ** 3 - 0.0000003821216 * t ** 4) / 1000.0
    air_density = (0.34848 * p - 0.45 * math.exp(0.061 * t)) / (t + 273.15) / 1000.0
    z = (1.0 - air_density / 8.0) / (water_density - air_density) * (1.0 + w["z_err_rel"])
    net = d["net_from_aspirated_mg"] * (0.97 + 0.03 * effect) + d["net_from_other_mg"]
    recorded = round(net, 2) + w["reading_slip_mg"]
    corrected = recorded + d["blank_loss_mg_min"] * d["cycle_read_min"]
    return corrected * z


FLAT = 992.0
