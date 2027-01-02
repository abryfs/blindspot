NAME = "Stream oxygen survey with a multiparameter sonde"
SUMMARY = "A hand-held multiparameter sonde is calibrated at the vehicle and used to log dissolved oxygen in a small stream, upstream of a trial aerator and then downstream of it. The optical oxygen sensor responds to oxygen partial pressure, and the meter turns this into mg/L using its own temperature, conductivity and stored calibration. The result is the downstream reading minus the upstream reading, in mg/L."
STEPS = [
    {"id": "s1", "does": "Calibrate the optical oxygen sensor in the damp calibration cup, using the pressure from the handset barometer"},
    {"id": "s2", "does": "Rinse the sonde and calibrate conductivity in the 1413 uS/cm standard"},
    {"id": "s3", "does": "Lower the sonde at the upstream station until the handset shows the working depth"},
    {"id": "s4", "does": "Let the sensors settle and log the upstream dissolved oxygen"},
    {"id": "s5", "does": "Start the aerator and set the air flow on the rotameter"},
    {"id": "s6", "does": "Wait for the aerated water to travel down to the downstream station"},
    {"id": "s7", "does": "Lower the sonde at the marked downstream station to the working depth"},
    {"id": "s8", "does": "Let the sensors settle, log the downstream dissolved oxygen and subtract the upstream value"},
]


def start():
    w = {
        "air_mmhg": 755.0,
        "barometer_off_mmhg": 0.0,
        "cup_temp_c": 20.0,
        "thermistor_off_c": 0.0,
        "cup_humidity": 1.0,
        "cap_sensitivity": 1.0,
        "std_us": 1413.0,
        "std_temp_c": 20.0,
        "cell_k": 1.0,
        "river_c": 16.0,
        "river_us": 400.0,
        "depth_off_m": 0.0,
        "up_depth_m": 0.0,
        "river_do_mgl": 5.5,
        "response_s": 40.0,
        "up_cut_short_min": 0.0,
        "up_settle_min": 0.0,
        "up_bubble": 0.0,
        "air_lpm": 0.0,
        "rotameter_gain": 1.0,
        "hose_leak": 0.0,
        "wait_cut_short_min": 0.0,
        "wait_min": 0.0,
        "stream_ms": 0.3,
        "reach_m": 150.0,
        "down_depth_m": 0.0,
        "down_lateral_m": 0.0,
        "plume_half_m": 2.0,
        "down_cut_short_min": 0.0,
        "down_settle_min": 0.0,
        "sensor_film": 0.0,
        "down_bubble": 0.0,
    }
    d = {
        "entered_mmhg": 760.0,
        "do_gain": 1.0,
        "std_label_us": 1413.0,
        "cond_cal": 1.0,
        "depth_set_m": 0.4,
        "settle_set_min": 5.0,
        "up_mgl": 0.0,
        "flow_set_lpm": 40.0,
        "wait_set_min": 30.0,
        "transfer": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["air_mmhg", "barometer_off_mmhg", "cup_temp_c", "thermistor_off_c", "cup_humidity", "cap_sensitivity"],
    "s2": ["std_us", "std_temp_c", "cell_k"],
    "s3": ["river_c", "river_us", "depth_off_m", "up_depth_m"],
    "s4": ["river_do_mgl", "response_s", "up_cut_short_min", "up_settle_min", "up_bubble"],
    "s5": ["air_lpm", "rotameter_gain", "hose_leak"],
    "s6": ["wait_cut_short_min", "wait_min", "stream_ms", "reach_m"],
    "s7": ["down_depth_m", "down_lateral_m", "plume_half_m"],
    "s8": ["down_cut_short_min", "down_settle_min", "sensor_film", "down_bubble"],
}

TYPICAL = {
    "air_mmhg": 3.0,
    "barometer_off_mmhg": 2.0,
    "cup_temp_c": 1.0,
    "thermistor_off_c": 0.1,
    "cup_humidity": 0.05,
    "cap_sensitivity": 0.02,
    "std_us": 10.0,
    "std_temp_c": 1.0,
    "cell_k": 0.02,
    "river_c": 0.5,
    "river_us": 15.0,
    "depth_off_m": 0.02,
    "up_depth_m": 0.03,
    "river_do_mgl": 0.15,
    "response_s": 5.0,
    "up_cut_short_min": 0.5,
    "up_settle_min": 0.5,
    "up_bubble": 0.01,
    "air_lpm": 1.5,
    "rotameter_gain": 0.04,
    "hose_leak": 0.03,
    "wait_cut_short_min": 2.0,
    "wait_min": 2.0,
    "stream_ms": 0.03,
    "reach_m": 3.0,
    "down_depth_m": 0.03,
    "down_lateral_m": 0.2,
    "plume_half_m": 0.2,
    "down_cut_short_min": 0.5,
    "down_settle_min": 0.5,
    "sensor_film": 0.01,
    "down_bubble": 0.01,
}

DRIFTS = [
    "air_mmhg",
    "barometer_off_mmhg",
    "cup_temp_c",
    "thermistor_off_c",
    "cap_sensitivity",
    "cell_k",
    "river_c",
    "river_us",
    "depth_off_m",
    "up_depth_m",
    "river_do_mgl",
    "response_s",
    "air_lpm",
    "rotameter_gain",
    "hose_leak",
    "stream_ms",
    "down_depth_m",
    "down_lateral_m",
    "plume_half_m",
]


def act_s1(w, d):
    d["entered_mmhg"] = w["air_mmhg"] + w["barometer_off_mmhg"]
    t = min(60.0, max(-5.0, w["cup_temp_c"]))
    r = min(60.0, max(-5.0, w["cup_temp_c"] + w["thermistor_off_c"]))
    vapour = 4.58 * math.exp(17.27 * t / (t + 237.3))
    vapour_read = 4.58 * math.exp(17.27 * r / (r + 237.3))
    humidity = min(1.0, max(0.0, w["cup_humidity"]))
    sensed = 0.2095 * (w["air_mmhg"] - humidity * vapour) * w["cap_sensitivity"]
    expected = 0.2095 * (d["entered_mmhg"] - vapour_read)
    d["do_gain"] = expected / max(1.0, sensed)


def check_s1(w, d, look):
    look("handset barometer, mmHg", w["air_mmhg"] + w["barometer_off_mmhg"], 735.0, 775.0)
    look("sonde temperature in the cup, C", w["cup_temp_c"] + w["thermistor_off_c"], 10.0, 30.0)
    look("oxygen calibration gain shown by the handset", d["do_gain"], 0.85, 1.15)


def act_s2(w, d):
    t = min(60.0, max(-5.0, w["std_temp_c"]))
    r = min(60.0, max(-5.0, w["std_temp_c"] + w["thermistor_off_c"]))
    sensed = w["std_us"] * (1.0 + 0.0191 * (t - 25.0)) * w["cell_k"]
    expected = d["std_label_us"] * (1.0 + 0.0191 * (r - 25.0))
    d["cond_cal"] = expected / max(1.0, sensed)


def check_s2(w, d, look):
    look("cell constant after calibration, per cm", 5.0 * d["cond_cal"], 4.5, 5.5)
    look("sonde temperature in the standard, C", w["std_temp_c"] + w["thermistor_off_c"], 10.0, 30.0, stops=False)


def act_s3(w, d):
    w["up_depth_m"] = d["depth_set_m"] - w["depth_off_m"]


def check_s3(w, d, look):
    t = min(60.0, max(-5.0, w["river_c"]))
    r = min(60.0, max(-5.0, w["river_c"] + w["thermistor_off_c"]))
    cond = w["river_us"] * (1.0 + 0.0191 * (t - 25.0)) * w["cell_k"] * d["cond_cal"] / (1.0 + 0.0191 * (r - 25.0))
    cond = cond * min(1.0, max(0.0, w["up_depth_m"] / 0.05))
    look("sonde depth upstream, m", w["up_depth_m"] + w["depth_off_m"], 0.3, 0.5)
    look("water temperature upstream, C", w["river_c"] + w["thermistor_off_c"], 8.0, 24.0)
    look("specific conductance upstream, uS/cm", cond, 300.0, 500.0)


def act_s4(w, d):
    w["up_settle_min"] = d["settle_set_min"] - w["up_cut_short_min"]
    t = min(60.0, max(-5.0, w["river_c"]))
    r = min(60.0, max(-5.0, w["river_c"] + w["thermistor_off_c"]))
    vapour = 4.58 * math.exp(17.27 * t / (t + 237.3))
    vapour_read = 4.58 * math.exp(17.27 * r / (r + 237.3))
    salt = min(40.0, max(0.0, 0.0005 * w["river_us"]))
    wet = min(1.0, max(0.0, w["up_depth_m"] / 0.05))
    in_bed = min(1.0, max(0.0, (w["up_depth_m"] - 0.8) / 0.2))
    bubble = min(1.0, max(0.0, w["up_bubble"]))
    solubility = 468.0 / (31.6 + t) * (1.0 - 0.006 * salt)
    water = max(0.0, w["river_do_mgl"]) / solubility * 0.2095 * (760.0 - vapour) * (1.0 - 0.5 * in_bed)
    air = 0.2095 * max(0.0, w["air_mmhg"] - vapour)
    touching = wet * (1.0 - bubble)
    face = touching * water + (1.0 - touching) * air
    lag = math.exp(-min(700.0, max(0.0, w["up_settle_min"] * 60.0) / max(1.0, w["response_s"])))
    sensed = (face + (air - face) * lag) * w["cap_sensitivity"]
    cond = wet * w["river_us"] * (1.0 + 0.0191 * (t - 25.0)) * w["cell_k"] * d["cond_cal"] / (1.0 + 0.0191 * (r - 25.0))
    salt_read = min(40.0, max(0.0, 0.0005 * cond))
    fraction = sensed * d["do_gain"] / (0.2095 * (760.0 - vapour_read))
    d["up_mgl"] = fraction * 468.0 / (31.6 + r) * (1.0 - 0.006 * salt_read)


def check_s4(w, d, look):
    t = min(60.0, max(-5.0, w["river_c"]))
    seconds = max(0.0, w["up_settle_min"] * 60.0)
    tau = max(1.0, w["response_s"])
    now = math.exp(-min(700.0, seconds / tau))
    before = math.exp(-min(700.0, max(0.0, seconds - 30.0) / tau))
    gap = 100.0 * (1.0 - max(0.0, w["river_do_mgl"]) * (31.6 + t) / 468.0)
    look("logged upstream dissolved oxygen, mg/L", d["up_mgl"], 4.0, 7.5)
    look("oxygen change over the last 30 s, % saturation", gap * (now - before) * w["cap_sensitivity"] * d["do_gain"], -1.0, 1.0)
    look("upstream settling time from the log, min", w["up_settle_min"], 4.0, 8.0, stops=False)


def act_s5(w, d):
    w["air_lpm"] = d["flow_set_lpm"] / max(0.05, w["rotameter_gain"])


def check_s5(w, d, look):
    leak = min(1.0, max(0.0, w["hose_leak"]))
    look("rotameter air flow, L/min", w["air_lpm"] * w["rotameter_gain"], 36.0, 44.0)
    look("air line pressure gauge, kPa", 8.0 + 12.0 * max(0.0, w["air_lpm"]) * (1.0 - leak) / 40.0, 15.0, 25.0, stops=False)


def act_s6(w, d):
    w["wait_min"] = d["wait_set_min"] - w["wait_cut_short_min"]
    travel_min = max(0.1, w["reach_m"]) / (60.0 * max(0.001, w["stream_ms"]))
    arrived = min(1.0, max(0.0, (w["wait_min"] / travel_min - 0.7) / 0.6))
    leak = min(1.0, max(0.0, w["hose_leak"]))
    delivered = max(0.0, w["air_lpm"]) * (1.0 - leak)
    d["transfer"] = arrived * (1.0 - math.exp(-min(700.0, delivered / 40.0)))


def check_s6(w, d, look):
    look("waiting time on the watch, min", w["wait_min"], 25.0, 45.0)
    look("float speed at the surface, m/s", w["stream_ms"] / 0.85, 0.2, 0.6, stops=False)
    look("rotameter air flow at the end of the wait, L/min", w["air_lpm"] * w["rotameter_gain"], 34.0, 46.0, stops=False)


def act_s7(w, d):
    w["down_depth_m"] = d["depth_set_m"] - w["depth_off_m"]


def check_s7(w, d, look):
    t = min(60.0, max(-5.0, w["river_c"]))
    r = min(60.0, max(-5.0, w["river_c"] + w["thermistor_off_c"]))
    cond = w["river_us"] * (1.0 + 0.0191 * (t - 25.0)) * w["cell_k"] * d["cond_cal"] / (1.0 + 0.0191 * (r - 25.0))
    cond = cond * min(1.0, max(0.0, w["down_depth_m"] / 0.05))
    look("sonde depth downstream, m", w["down_depth_m"] + w["depth_off_m"], 0.3, 0.5)
    look("specific conductance downstream, uS/cm", cond, 300.0, 500.0)
    look("tape distance from the station line, m", w["down_lateral_m"], -0.7, 0.7, stops=False)


def act_s8(w, d):
    w["down_settle_min"] = d["settle_set_min"] - w["down_cut_short_min"]


def check_s8(w, d, look):
    look("water temperature downstream, C", w["river_c"] + w["thermistor_off_c"], 8.0, 24.0)
    look("sonde depth during the downstream log, m", w["down_depth_m"] + w["depth_off_m"], 0.3, 0.5)
    look("downstream settling time from the log, min", w["down_settle_min"], 4.0, 8.0, stops=False)


def result(w, d, effect):
    t = min(60.0, max(-5.0, w["river_c"]))
    r = min(60.0, max(-5.0, w["river_c"] + w["thermistor_off_c"]))
    vapour = 4.58 * math.exp(17.27 * t / (t + 237.3))
    vapour_read = 4.58 * math.exp(17.27 * r / (r + 237.3))
    salt = min(40.0, max(0.0, 0.0005 * w["river_us"]))
    solubility = 468.0 / (31.6 + t) * (1.0 - 0.006 * salt)
    background = max(0.0, w["river_do_mgl"])
    deficit = max(0.0, solubility * max(0.0, w["air_mmhg"]) / 760.0 - background)
    spread = min(20.0, abs(w["down_lateral_m"]) / max(0.01, w["plume_half_m"]))
    in_plume = math.exp(-spread * spread)
    oxygen = background + effect * d["transfer"] * deficit * in_plume
    wet = min(1.0, max(0.0, w["down_depth_m"] / 0.05))
    in_bed = min(1.0, max(0.0, (w["down_depth_m"] - 0.8) / 0.2))
    bubble = min(1.0, max(0.0, w["down_bubble"]))
    film = min(1.0, max(0.0, w["sensor_film"]))
    water = oxygen / solubility * 0.2095 * (760.0 - vapour) * (1.0 - 0.5 * in_bed)
    air = 0.2095 * max(0.0, w["air_mmhg"] - vapour)
    touching = wet * (1.0 - bubble)
    face = (touching * water + (1.0 - touching) * air) * (1.0 - film)
    lag = math.exp(-min(700.0, max(0.0, w["down_settle_min"] * 60.0) / max(1.0, w["response_s"])))
    sensed = (face + (air - face) * lag) * w["cap_sensitivity"]
    cond = wet * w["river_us"] * (1.0 + 0.0191 * (t - 25.0)) * w["cell_k"] * d["cond_cal"] / (1.0 + 0.0191 * (r - 25.0))
    salt_read = min(40.0, max(0.0, 0.0005 * cond))
    fraction = sensed * d["do_gain"] / (0.2095 * (760.0 - vapour_read))
    down_mgl = fraction * 468.0 / (31.6 + r) * (1.0 - 0.006 * salt_read)
    return down_mgl - d["up_mgl"]


FLAT = 1.0
