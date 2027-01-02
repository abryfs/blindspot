NAME = "Refrigerated plasma shipment with temperature logger"
SUMMARY = "Plasma aliquots from treated and control groups are shipped at 2 to 8 C in an insulated box with conditioned ice packs and a temperature logger, then assayed by ELISA at the receiving lab. The result is the treated minus control difference in a heat-labile peptide, in pg/ml."
STEPS = [
    {"id": "s1", "does": "Aliquot and label treated and control plasma, and put the tubes in the lab fridge overnight"},
    {"id": "s2", "does": "Take the ice packs from the freezer and condition them on the bench until they sweat"},
    {"id": "s3", "does": "Set up the temperature logger, start it and let it settle in the fridge"},
    {"id": "s4", "does": "Pack tubes, refrigerated gel packs, spacer, ice packs and logger into the insulated box and close it"},
    {"id": "s5", "does": "Courier collects the box and carries it to the depot, 15 hours"},
    {"id": "s6", "does": "Box travels from depot to the receiving lab, is opened, the logger is stopped and downloaded, and the tubes go into the fridge"},
    {"id": "s7", "does": "Pipette samples, standards and kit control into the ELISA plate and incubate"},
    {"id": "s8", "does": "Stop the plate, read absorbance and calculate the treated minus control difference"},
]


def start():
    w = {
        "treated_ml": 0.0,
        "control_ml": 0.0,
        "swap_frac": 0.0,
        "bench_h": 0.5,
        "fridge_off_c": 0.0,
        "fridge_c": 5.0,
        "room_c": 22.0,
        "freezer_off_c": 0.0,
        "condition_err_h": 0.0,
        "pack_kg": 0.0,
        "pack_c": -20.0,
        "frozen_frac": 1.0,
        "ir_off_c": 0.0,
        "logger_off_c": 0.0,
        "logger_clock_off_h": 0.0,
        "logger_battery_v": 3.0,
        "payload_c": 5.0,
        "payload_kg": 0.0,
        "probe_contact": 0.0,
        "tube_contact": 0.0,
        "lid_gap_frac": 0.0,
        "ambient_c": 22.0,
        "wall_ua_w_k": 0.4,
        "leak_frac": 0.0,
        "delay_h": 0.0,
        "unpack_h": 0.25,
        "rcv_fridge_off_c": 0.0,
        "rcv_fridge_c": 5.0,
        "pip_off_ul": 0.0,
        "treated_ul": 0.0,
        "control_ul": 0.0,
        "std_ul": 0.0,
        "std_strength": 1.0,
        "plate_off_c": 0.0,
        "plate_c": 25.0,
        "reader_gain": 1.0,
        "reader_zero_od": 0.0,
        "bubble_od": 0.0,
    }
    d = {
        "aliquot_ml": 0.5,
        "fridge_set_c": 5.0,
        "hold_h": 12.0,
        "freezer_set_c": -20.0,
        "condition_h": 1.0,
        "pack_count": 6.0,
        "pack_each_kg": 0.5,
        "payload_set_kg": 4.0,
        "shell_kg": 1.5,
        "log_every_min": 15.0,
        "leg_h": 15.0,
        "elapsed_h": 0.0,
        "log_hours": 0.0,
        "log_min_c": 99.0,
        "log_max_c": -99.0,
        "sample_min_c": 99.0,
        "kept_frac": 1.0,
        "rcv_set_c": 5.0,
        "rcv_hold_h": 18.0,
        "well_ul": 50.0,
        "replicates": 3.0,
        "plate_set_c": 25.0,
        "std_nominal": 200.0,
        "qc_nominal": 100.0,
        "color": 1.0,
        "blank_od": 0.0,
        "std_od": 0.0,
        "qc_conc": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["treated_ml", "control_ml", "swap_frac", "bench_h", "fridge_off_c", "fridge_c"],
    "s2": ["room_c", "freezer_off_c", "condition_err_h", "pack_kg", "pack_c", "frozen_frac", "ir_off_c"],
    "s3": ["logger_off_c", "logger_clock_off_h", "logger_battery_v"],
    "s4": ["payload_c", "payload_kg", "probe_contact", "tube_contact", "lid_gap_frac"],
    "s5": ["ambient_c", "wall_ua_w_k", "leak_frac"],
    "s6": ["delay_h", "unpack_h", "rcv_fridge_off_c", "rcv_fridge_c"],
    "s7": ["pip_off_ul", "treated_ul", "control_ul", "std_ul", "std_strength", "plate_off_c", "plate_c"],
    "s8": ["reader_gain", "reader_zero_od", "bubble_od"],
}

TYPICAL = {
    "treated_ml": 0.01,
    "control_ml": 0.01,
    "swap_frac": 0.02,
    "bench_h": 0.25,
    "fridge_off_c": 0.5,
    "fridge_c": 0.5,
    "room_c": 1.0,
    "freezer_off_c": 1.0,
    "condition_err_h": 0.1,
    "pack_kg": 0.05,
    "pack_c": 0.5,
    "frozen_frac": 0.03,
    "ir_off_c": 0.5,
    "logger_off_c": 0.3,
    "logger_clock_off_h": 0.05,
    "logger_battery_v": 0.05,
    "payload_c": 0.5,
    "payload_kg": 0.1,
    "probe_contact": 0.05,
    "tube_contact": 0.05,
    "lid_gap_frac": 0.01,
    "ambient_c": 3.0,
    "wall_ua_w_k": 0.03,
    "leak_frac": 0.02,
    "delay_h": 2.0,
    "unpack_h": 0.1,
    "rcv_fridge_off_c": 0.5,
    "rcv_fridge_c": 0.5,
    "pip_off_ul": 0.5,
    "treated_ul": 1.0,
    "control_ul": 1.0,
    "std_ul": 1.0,
    "std_strength": 0.04,
    "plate_off_c": 0.5,
    "plate_c": 0.5,
    "reader_gain": 0.01,
    "reader_zero_od": 0.005,
    "bubble_od": 0.01,
}

DRIFTS = [
    "fridge_c", "room_c", "pack_c", "frozen_frac", "logger_off_c",
    "logger_clock_off_h", "logger_battery_v", "payload_c", "probe_contact",
    "tube_contact", "lid_gap_frac", "ambient_c", "wall_ua_w_k", "leak_frac",
    "rcv_fridge_c", "plate_c", "reader_gain", "reader_zero_od",
]

LIMITS = {
    "treated_ml": [0.0, 2.0],
    "control_ml": [0.0, 2.0],
    "swap_frac": [0.0, 1.0],
    "bench_h": [0.0, 72.0],
    "fridge_off_c": [-10.0, 30.0],
    "fridge_c": [-10.0, 40.0],
    "room_c": [5.0, 40.0],
    "freezer_off_c": [-20.0, 45.0],
    "condition_err_h": [-1.0, 24.0],
    "pack_kg": [0.0, 6.0],
    "pack_c": [-40.0, 60.0],
    "frozen_frac": [0.0, 1.0],
    "ir_off_c": [-15.0, 15.0],
    "logger_off_c": [-20.0, 20.0],
    "logger_clock_off_h": [-24.0, 24.0],
    "logger_battery_v": [0.0, 3.3],
    "payload_c": [-40.0, 60.0],
    "payload_kg": [0.0, 10.0],
    "probe_contact": [0.0, 1.0],
    "tube_contact": [0.0, 1.0],
    "lid_gap_frac": [0.0, 1.0],
    "ambient_c": [-40.0, 60.0],
    "wall_ua_w_k": [0.05, 10.0],
    "leak_frac": [0.0, 1.0],
    "delay_h": [0.0, 240.0],
    "unpack_h": [0.0, 72.0],
    "rcv_fridge_off_c": [-10.0, 30.0],
    "rcv_fridge_c": [-10.0, 40.0],
    "pip_off_ul": [-50.0, 50.0],
    "treated_ul": [0.0, 300.0],
    "control_ul": [0.0, 300.0],
    "std_ul": [0.0, 300.0],
    "std_strength": [0.0, 3.0],
    "plate_off_c": [-20.0, 35.0],
    "plate_c": [4.0, 60.0],
    "reader_gain": [0.0, 2.0],
    "reader_zero_od": [-0.5, 4.0],
    "bubble_od": [0.0, 4.0],
}


def _clip(x, lo, hi):
    return max(lo, min(hi, x))


def _kept(temp_c, hours):
    rate = 0.0015 * math.exp(0.125 * (_clip(temp_c, -40.0, 80.0) - 5.0))
    return math.exp(-rate * _clip(hours, 0.0, 1000.0))


def _freeze(temp_c):
    return 1.0 - 0.5 * _clip((-0.6 - temp_c) / 2.0, 0.0, 1.0)


def _record(w, d, dt_h):
    air = w["payload_c"]
    pack = w["pack_c"]
    sample = air + _clip(w["tube_contact"], 0.0, 1.0) * (pack - air)
    d["sample_min_c"] = min(d["sample_min_c"], sample)
    d["kept_frac"] *= _kept(sample, dt_h)
    running = w["logger_battery_v"] >= 2.4
    started = d["elapsed_h"] + w["logger_clock_off_h"] >= -0.001
    if running and started:
        sensed = air + _clip(w["probe_contact"], 0.0, 1.0) * (pack - air)
        shown = _clip(sensed + w["logger_off_c"], -40.0, 85.0)
        d["log_min_c"] = min(d["log_min_c"], shown)
        d["log_max_c"] = max(d["log_max_c"], shown)
        d["log_hours"] += dt_h


def _travel(w, d, hours):
    hours = _clip(hours, 0.0, 300.0)
    n = int(hours * 60.0 / d["log_every_min"]) + 1
    dt_h = hours / n
    dt_s = dt_h * 3600.0
    for _ in range(n):
        _record(w, d, dt_h)
        air = _clip(w["payload_c"], -40.0, 60.0)
        pack = _clip(w["pack_c"], -40.0, 60.0)
        outside = _clip(w["ambient_c"], -40.0, 60.0)
        frozen = _clip(w["frozen_frac"], 0.0, 1.0)
        pack_kg = _clip(w["pack_kg"], 0.0, 6.0)
        leak = _clip(w["wall_ua_w_k"], 0.05, 10.0) + 5.0 * _clip(w["lid_gap_frac"], 0.0, 1.0)
        to_pack = 1.36 if pack_kg > 0.01 else 0.0
        heat_cap = 4180.0 * _clip(w["payload_kg"], 0.0, 10.0) + 500.0
        air = (heat_cap * air + dt_s * (leak * outside + to_pack * pack)) / (heat_cap + dt_s * (leak + to_pack))
        if to_pack > 0.0:
            g = to_pack * dt_s
            at_melting = pack == 0.0 and ((air > 0.0 and frozen > 0.0) or (air < 0.0 and frozen < 1.0))
            if at_melting:
                frozen = _clip(frozen - g * air / (334000.0 * pack_kg), 0.0, 1.0)
            else:
                pack_cap = pack_kg * (2100.0 if pack < 0.0 else 4180.0)
                new_pack = pack + (air - pack) * g / (pack_cap + g)
                if pack < 0.0 and new_pack > 0.0 and frozen > 0.0:
                    new_pack = 0.0
                if pack > 0.0 and new_pack < 0.0 and frozen < 1.0:
                    new_pack = 0.0
                pack = new_pack
        else:
            pack = air
        w["payload_c"] = air
        w["pack_c"] = pack
        w["frozen_frac"] = frozen
        d["elapsed_h"] += dt_h
    _record(w, d, 0.0)


def _absorb(w, d, conc, ul, extra):
    true_od = 0.05 + 0.008 * conc * ul / d["well_ul"] * d["color"] + extra
    return _clip(w["reader_zero_od"] + w["reader_gain"] * true_od, -0.5, 4.0)


def _to_conc(d, od):
    span = d["std_od"] - d["blank_od"]
    if span < 0.02:
        return 0.0
    return d["std_nominal"] * (od - d["blank_od"]) / span


def act_s1(w, d):
    w["treated_ml"] = d["aliquot_ml"]
    w["control_ml"] = d["aliquot_ml"]
    w["swap_frac"] = _clip(w["swap_frac"], 0.0, 1.0)
    w["bench_h"] = max(0.0, w["bench_h"])
    w["fridge_c"] = _clip(d["fridge_set_c"] + w["fridge_off_c"], -10.0, 40.0)


def check_s1(w, d, look):
    look("volume against the marks on the treated tubes, ml", w["treated_ml"], 0.4, 0.6, stops=False)
    look("volume against the marks on the control tubes, ml", w["control_ml"], 0.4, 0.6, stops=False)
    look("lab fridge display, C", w["fridge_c"] - w["fridge_off_c"], 2.0, 8.0)


def act_s2(w, d):
    w["pack_kg"] = d["pack_count"] * d["pack_each_kg"]
    freezer = _clip(d["freezer_set_c"] + w["freezer_off_c"], -40.0, 25.0)
    hours = _clip(d["condition_h"] + w["condition_err_h"], 0.0, 48.0)
    room = _clip(w["room_c"], 5.0, 40.0)
    warmed = room + (freezer - room) * math.exp(-hours / 1.66)
    if freezer >= 0.0:
        w["frozen_frac"] = 0.0
    else:
        w["frozen_frac"] = _clip(1.0 - 0.05 * max(0.0, warmed), 0.0, 1.0)
    if w["frozen_frac"] > 0.0:
        w["pack_c"] = min(0.0, warmed)
    else:
        w["pack_c"] = warmed


def check_s2(w, d, look):
    look("infrared thermometer on an ice pack, C", w["pack_c"] + w["ir_off_c"], -5.0, 2.0)


def act_s3(w, d):
    d["elapsed_h"] = 0.0
    d["log_hours"] = 0.0
    d["log_min_c"] = 99.0
    d["log_max_c"] = -99.0


def check_s3(w, d, look):
    alive = w["logger_battery_v"] >= 2.4
    shown = _clip(w["fridge_c"] + w["logger_off_c"], -40.0, 85.0) if alive else 0.0
    look("logger display after settling in the fridge, C", shown, 2.0, 8.0)
    look("logger battery at set-up, V", w["logger_battery_v"], 2.7, 3.4)
    look("logger clock minus lab clock, h", w["logger_clock_off_h"], -0.5, 0.5, stops=False)


def act_s4(w, d):
    d["kept_frac"] = _kept(w["room_c"], w["bench_h"]) * _kept(w["fridge_c"], d["hold_h"]) * _freeze(w["fridge_c"])
    w["payload_c"] = _clip(w["fridge_c"], -40.0, 60.0)
    w["payload_kg"] = d["payload_set_kg"]
    w["probe_contact"] = _clip(w["probe_contact"], 0.0, 1.0)
    w["tube_contact"] = _clip(w["tube_contact"], 0.0, 1.0)
    w["lid_gap_frac"] = _clip(w["lid_gap_frac"], 0.0, 1.0)


def check_s4(w, d, look):
    look("lab fridge display when the tubes are taken out, C", w["fridge_c"] - w["fridge_off_c"], 2.0, 8.0)
    look("packed box on the shipping scale, kg", w["pack_kg"] + w["payload_kg"] + d["shell_kg"], 7.5, 9.5)


def act_s5(w, d):
    w["leak_frac"] = _clip(w["leak_frac"], 0.0, 1.0)
    _travel(w, d, d["leg_h"])


def act_s6(w, d):
    _travel(w, d, d["leg_h"] + max(0.0, w["delay_h"]))
    d["kept_frac"] *= _freeze(d["sample_min_c"])
    w["unpack_h"] = max(0.0, w["unpack_h"])
    w["rcv_fridge_c"] = _clip(d["rcv_set_c"] + w["rcv_fridge_off_c"], -10.0, 40.0)


def check_s6(w, d, look):
    has_log = d["log_max_c"] >= d["log_min_c"]
    look("lowest temperature in the logger file, C", d["log_min_c"] if has_log else 0.0, 2.0, 8.0)
    look("highest temperature in the logger file, C", d["log_max_c"] if has_log else 0.0, 2.0, 8.0)
    look("hours of data in the logger file, h", d["log_hours"], 28.0, 40.0)
    look("volume against the marks on received tubes, ml", w["treated_ml"] * (1.0 - _clip(w["leak_frac"], 0.0, 1.0)), 0.4, 0.6, stops=False)
    look("receiving fridge display, C", w["rcv_fridge_c"] - w["rcv_fridge_off_c"], 2.0, 8.0)


def act_s7(w, d):
    d["kept_frac"] *= _kept(w["room_c"], w["unpack_h"]) * _kept(w["rcv_fridge_c"], d["rcv_hold_h"]) * _freeze(w["rcv_fridge_c"])
    delivered = _clip(d["well_ul"] + w["pip_off_ul"], 0.0, 300.0)
    left = 1.0 - _clip(w["leak_frac"], 0.0, 1.0)
    w["treated_ul"] = min(delivered, max(0.0, w["treated_ml"]) * left * 1000.0 / d["replicates"])
    w["control_ul"] = min(delivered, max(0.0, w["control_ml"]) * left * 1000.0 / d["replicates"])
    w["std_ul"] = delivered
    w["std_strength"] = max(0.0, w["std_strength"])
    w["plate_c"] = _clip(d["plate_set_c"] + w["plate_off_c"], 4.0, 60.0)


def check_s7(w, d, look):
    look("receiving fridge display when the tubes are taken out, C", w["rcv_fridge_c"] - w["rcv_fridge_off_c"], 2.0, 8.0)
    look("plate incubator display, C", w["plate_c"] - w["plate_off_c"], 23.0, 27.0)


def act_s8(w, d):
    plate = _clip(w["plate_c"], 0.0, 80.0)
    d["color"] = math.exp(0.04 * (plate - 25.0)) if plate < 55.0 else 0.0
    d["blank_od"] = _absorb(w, d, 0.0, d["well_ul"], 0.0)
    d["std_od"] = _absorb(w, d, d["std_nominal"] * w["std_strength"], w["std_ul"], 0.0)
    qc_ul = _clip(d["well_ul"] + w["pip_off_ul"], 0.0, 300.0)
    d["qc_conc"] = _to_conc(d, _absorb(w, d, d["qc_nominal"], qc_ul, 0.0))


def check_s8(w, d, look):
    look("plate incubator display at the end of incubation, C", w["plate_c"] - w["plate_off_c"], 23.0, 27.0)
    look("blank wells, OD", d["blank_od"], 0.0, 0.15)
    look("top standard wells, OD", d["std_od"], 1.0, 2.5)
    look("kit control, pg/ml", d["qc_conc"], 80.0, 120.0)


def result(w, d, effect):
    control_conc = 100.0 * d["kept_frac"]
    treated_conc = (100.0 + 80.0 * effect) * d["kept_frac"]
    swap = _clip(w["swap_frac"], 0.0, 1.0)
    in_treated = (1.0 - swap) * treated_conc + swap * control_conc
    in_control = (1.0 - swap) * control_conc + swap * treated_conc
    treated_od = _absorb(w, d, in_treated, w["treated_ul"], w["bubble_od"])
    control_od = _absorb(w, d, in_control, w["control_ul"], 0.0)
    return _to_conc(d, treated_od) - _to_conc(d, control_od)


FLAT = 40.0
