NAME = "Rat treadmill lactate session"
SUMMARY = "A matched pair of rats, one given a test compound and one given vehicle, runs side by side on a motorised inclined treadmill for 20 minutes. Tail blood is taken at rest and one minute after the belt stops, and lactate is read on a handheld strip meter. The result is how much smaller the lactate rise is in the treated rat than in the vehicle rat, in mmol/L."
STEPS = [
    {"id": "s1", "does": "Switch on the lactate meter, open a strip vial and run the control solution"},
    {"id": "s2", "does": "Set belt speed, incline and grid current, and time the empty belt by its tape mark"},
    {"id": "s3", "does": "Weigh the rats and give compound or vehicle by gavage"},
    {"id": "s4", "does": "Settle the rats in their lanes on the still belt and take the resting tail blood readings"},
    {"id": "s5", "does": "Start the belt and run both rats for 20 minutes"},
    {"id": "s6", "does": "Stop the belt and draw tail blood into fluoride capillary tubes one minute later"},
    {"id": "s7", "does": "Read the tubes on the lactate meter and work out the difference in lactate rise"},
]

def start():
    w = {
        "strip_activity": 1.0,
        "control_true_mM": 4.0,
        "thermistor_off_c": 0.0,
        "meter_zero_mM": 0.0,
        "room_c": 22.0,
        "roller_mm": 60.0,
        "encoder_gain": 1.0,
        "motor_rpm": 0.0,
        "bench_tilt_deg": 0.0,
        "incline_deg": 0.0,
        "grid_ma": 0.0,
        "balance_off_g": 0.0,
        "treated_mass_g": 300.0,
        "stock_mg_ml": 2.0,
        "vehicle_drug_mg_ml": 0.0,
        "given_ml": 0.0,
        "dose_lost_frac": 0.0,
        "rest_treated_mM": 1.2,
        "rest_vehicle_mM": 1.2,
        "rest_tail_fluid_frac": 0.0,
        "wait_min": 0.0,
        "belt_slip_frac": 0.0,
        "run_min": 0.0,
        "treated_rest_frac": 0.03,
        "vehicle_rest_frac": 0.03,
        "grid_shunt_frac": 0.0,
        "delay_treated_min": 0.0,
        "delay_vehicle_min": 0.0,
        "post_tail_fluid_frac": 0.0,
        "tube_ul": 0.0,
        "fluoride_frac": 1.0,
        "tube_wait_min": 0.0,
        "strip_drop_ul": 0.0,
        "sample_below_room_c": 0.0,
    }
    d = {
        "control_label_mM": 4.0,
        "control_read_mM": 0.0,
        "set_mpm": 20.0,
        "roller_nominal_mm": 60.0,
        "set_incline_deg": 10.0,
        "set_grid_ma": 0.5,
        "dose_mg_kg": 10.0,
        "stock_label_mg_ml": 2.0,
        "mass_read_g": 0.0,
        "dose_ml": 0.0,
        "wait_set_min": 60.0,
        "base_read_treated_mM": 0.0,
        "base_read_vehicle_mM": 0.0,
        "run_set_min": 20.0,
        "off_belt_treated": 0.0,
        "off_belt_vehicle": 0.0,
        "rise_treated_mM": 0.0,
        "rise_vehicle_mM": 0.0,
        "drug_on_treated": 0.0,
        "drug_on_vehicle": 0.0,
        "delay_set_min": 1.0,
        "tube_set_ul": 20.0,
        "tube_rest_treated_mM": 0.0,
        "tube_rest_vehicle_mM": 0.0,
        "tube_rise_treated_mM": 0.0,
        "tube_rise_vehicle_mM": 0.0,
        "tube_wait_set_min": 10.0,
        "strip_drop_set_ul": 1.0,
        "tube_added_mM": 0.0,
        "post_gain": 1.0,
        "post_fill": 1.0,
        "post_zero_mM": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["strip_activity", "control_true_mM", "thermistor_off_c", "meter_zero_mM", "room_c"],
    "s2": ["roller_mm", "encoder_gain", "motor_rpm", "bench_tilt_deg", "incline_deg", "grid_ma"],
    "s3": ["balance_off_g", "treated_mass_g", "stock_mg_ml", "vehicle_drug_mg_ml", "given_ml", "dose_lost_frac"],
    "s4": ["rest_treated_mM", "rest_vehicle_mM", "rest_tail_fluid_frac", "wait_min"],
    "s5": ["belt_slip_frac", "run_min", "treated_rest_frac", "vehicle_rest_frac", "grid_shunt_frac"],
    "s6": ["delay_treated_min", "delay_vehicle_min", "post_tail_fluid_frac", "tube_ul", "fluoride_frac"],
    "s7": ["tube_wait_min", "strip_drop_ul", "sample_below_room_c"],
}

TYPICAL = {
    "strip_activity": 0.03,
    "control_true_mM": 0.1,
    "thermistor_off_c": 0.5,
    "meter_zero_mM": 0.1,
    "room_c": 1.0,
    "roller_mm": 0.3,
    "encoder_gain": 0.01,
    "motor_rpm": 1.0,
    "bench_tilt_deg": 0.3,
    "incline_deg": 0.3,
    "grid_ma": 0.03,
    "balance_off_g": 0.3,
    "treated_mass_g": 5.0,
    "stock_mg_ml": 0.06,
    "vehicle_drug_mg_ml": 0.01,
    "given_ml": 0.03,
    "dose_lost_frac": 0.03,
    "rest_treated_mM": 0.2,
    "rest_vehicle_mM": 0.2,
    "rest_tail_fluid_frac": 0.03,
    "wait_min": 3.0,
    "belt_slip_frac": 0.01,
    "run_min": 0.2,
    "treated_rest_frac": 0.02,
    "vehicle_rest_frac": 0.02,
    "grid_shunt_frac": 0.05,
    "delay_treated_min": 0.3,
    "delay_vehicle_min": 0.3,
    "post_tail_fluid_frac": 0.03,
    "tube_ul": 2.0,
    "fluoride_frac": 0.05,
    "tube_wait_min": 3.0,
    "strip_drop_ul": 0.2,
    "sample_below_room_c": 1.0,
}

DRIFTS = ["strip_activity", "thermistor_off_c", "meter_zero_mM", "room_c", "encoder_gain", "motor_rpm", "incline_deg", "grid_ma", "belt_slip_frac", "grid_shunt_frac"]

def act_s1(w, d):
    kinetics = max(0.1, 1.0 + 0.03 * (w["room_c"] - 22.0))
    correction = max(0.1, 1.0 + 0.03 * (w["room_c"] + w["thermistor_off_c"] - 22.0))
    raw = w["control_true_mM"] * w["strip_activity"] * kinetics / correction + w["meter_zero_mM"]
    d["control_read_mM"] = min(25.0, max(0.5, raw))

def check_s1(w, d, look):
    look("control solution on the lactate meter, mmol/L", d["control_read_mM"], d["control_label_mM"] - 0.6, d["control_label_mM"] + 0.6)
    look("meter's own temperature display, C", w["room_c"] + w["thermistor_off_c"], 15.0, 35.0)
    look("room thermometer, C", w["room_c"], 19.0, 25.0, stops=False)

def act_s2(w, d):
    target_rpm = d["set_mpm"] * 1000.0 / (math.pi * d["roller_nominal_mm"])
    w["motor_rpm"] = target_rpm / max(0.01, w["encoder_gain"])
    w["incline_deg"] = d["set_incline_deg"] + w["bench_tilt_deg"]
    w["grid_ma"] = d["set_grid_ma"]

def check_s2(w, d, look):
    look("belt speed on the console from the motor encoder, m/min", w["motor_rpm"] * w["encoder_gain"] * math.pi * d["roller_nominal_mm"] / 1000.0, 19.5, 20.5)
    look("empty belt speed from tape mark laps and stopwatch, m/min", w["motor_rpm"] * math.pi * w["roller_mm"] / 1000.0, 19.0, 21.0)
    look("incline on the frame scale, degrees", w["incline_deg"] - w["bench_tilt_deg"], 9.5, 10.5)
    look("grid current on a meter across the dry bars, mA", w["grid_ma"], 0.4, 0.6)

def act_s3(w, d):
    d["mass_read_g"] = w["treated_mass_g"] + w["balance_off_g"]
    d["dose_ml"] = max(0.0, d["mass_read_g"] / 1000.0 * d["dose_mg_kg"] / d["stock_label_mg_ml"])
    w["given_ml"] = d["dose_ml"]

def check_s3(w, d, look):
    look("200 g check weight on the balance, g", 200.0 + w["balance_off_g"], 199.0, 201.0)
    look("treated rat on the balance, g", d["mass_read_g"], 250.0, 350.0)
    look("syringe volume given minus volume calculated, ml", w["given_ml"] - d["dose_ml"], -0.1, 0.1)

def act_s4(w, d):
    w["wait_min"] = d["wait_set_min"]
    kinetics = max(0.1, 1.0 + 0.03 * (w["room_c"] - 22.0))
    correction = max(0.1, 1.0 + 0.03 * (w["room_c"] + w["thermistor_off_c"] - 22.0))
    gain = w["strip_activity"] * kinetics / correction
    blood = 1.0 - min(1.0, max(0.0, w["rest_tail_fluid_frac"]))
    d["base_read_treated_mM"] = min(25.0, max(0.5, w["rest_treated_mM"] * blood * gain + w["meter_zero_mM"]))
    d["base_read_vehicle_mM"] = min(25.0, max(0.5, w["rest_vehicle_mM"] * blood * gain + w["meter_zero_mM"]))

def check_s4(w, d, look):
    look("resting lactate of the treated rat on the meter, mmol/L", d["base_read_treated_mM"], 0.6, 2.5)
    look("resting lactate of the vehicle rat on the meter, mmol/L", d["base_read_vehicle_mM"], 0.6, 2.5)
    look("minutes since dosing by the wall clock", w["wait_min"], 50.0, 75.0)

def act_s5(w, d):
    w["run_min"] = d["run_set_min"]
    belt = w["motor_rpm"] * math.pi * w["roller_mm"] / 1000.0 * (1.0 - min(1.0, max(0.0, w["belt_slip_frac"])))
    slope = min(30.0, max(-30.0, w["incline_deg"]))
    load = belt * max(0.1, 1.0 + 4.0 * math.sin(math.radians(slope)))
    usual = 20.0 * (1.0 + 4.0 * math.sin(math.radians(10.0)))
    intensity = min(2.0, max(0.0, load / usual))
    minutes = min(1000.0, max(0.0, w["run_min"]))
    build = 1.0 - math.exp(-minutes / 6.0)
    felt_ma = w["grid_ma"] * (1.0 - min(1.0, max(0.0, w["grid_shunt_frac"])))
    urge = min(1.0, max(0.0, felt_ma / 0.3))
    off_t = min(1.0, max(0.0, w["treated_rest_frac"]))
    off_v = min(1.0, max(0.0, w["vehicle_rest_frac"]))
    d["off_belt_treated"] = off_t + (1.0 - off_t) * 0.7 * (1.0 - urge)
    d["off_belt_vehicle"] = off_v + (1.0 - off_v) * 0.7 * (1.0 - urge)
    full_rise = 5.0 * intensity * intensity * intensity * build
    d["rise_treated_mM"] = full_rise * (1.0 - d["off_belt_treated"])
    d["rise_vehicle_mM"] = full_rise * (1.0 - d["off_belt_vehicle"])
    kept = 1.0 - min(1.0, max(0.0, w["dose_lost_frac"]))
    dose_t = w["given_ml"] * kept * w["stock_mg_ml"] / max(0.001, w["treated_mass_g"] / 1000.0)
    dose_t = min(1000000.0, max(0.0, dose_t))
    dose_v = d["dose_mg_kg"] / d["stock_label_mg_ml"] * w["vehicle_drug_mg_ml"]
    dose_v = min(1000000.0, max(0.0, dose_v))
    off_peak = (w["wait_min"] + minutes / 2.0 - 70.0) / 45.0
    timing = math.exp(-off_peak * off_peak) if w["wait_min"] + minutes > 0.0 else 0.0
    d["drug_on_treated"] = min(1.0, 1.3 * dose_t / (dose_t + 3.0)) * timing
    d["drug_on_vehicle"] = min(1.0, 1.3 * dose_v / (dose_v + 3.0)) * timing

def check_s5(w, d, look):
    look("belt speed on the console during the run, m/min", w["motor_rpm"] * w["encoder_gain"] * math.pi * d["roller_nominal_mm"] / 1000.0, 19.5, 20.5)
    look("run time on the bench stopwatch, min", w["run_min"], 19.5, 20.5)
    look("treated lane time on the grid from the lane counter, s", d["off_belt_treated"] * w["run_min"] * 60.0, 0.0, 180.0)
    look("vehicle lane time on the grid from the lane counter, s", d["off_belt_vehicle"] * w["run_min"] * 60.0, 0.0, 180.0)

def act_s6(w, d):
    w["delay_treated_min"] = d["delay_set_min"]
    w["delay_vehicle_min"] = d["delay_set_min"]
    w["tube_ul"] = d["tube_set_ul"]
    blood = 1.0 - min(1.0, max(0.0, w["post_tail_fluid_frac"]))
    left_t = math.exp(-max(0.0, w["delay_treated_min"]) * math.log(2.0) / 15.0)
    left_v = math.exp(-max(0.0, w["delay_vehicle_min"]) * math.log(2.0) / 15.0)
    d["tube_rest_treated_mM"] = w["rest_treated_mM"] * blood
    d["tube_rest_vehicle_mM"] = w["rest_vehicle_mM"] * blood
    d["tube_rise_treated_mM"] = d["rise_treated_mM"] * left_t * blood
    d["tube_rise_vehicle_mM"] = d["rise_vehicle_mM"] * left_v * blood

def check_s6(w, d, look):
    look("treated rat draw time after belt stop, written from the timer, min", w["delay_treated_min"], 0.5, 2.0, stops=False)
    look("vehicle rat draw time after belt stop, written from the timer, min", w["delay_vehicle_min"], 0.5, 2.0, stops=False)
    look("blood level against the capillary fill line, ul", w["tube_ul"], 14.0, 26.0)

def act_s7(w, d):
    w["tube_wait_min"] = d["tube_wait_set_min"]
    w["strip_drop_ul"] = d["strip_drop_set_ul"]
    blocked = min(1.0, max(0.0, w["fluoride_frac"]))
    d["tube_added_mM"] = 0.01 * (1.0 - 0.9 * blocked) * max(0.0, w["tube_wait_min"])
    strip_c = w["room_c"] - 0.5 * w["sample_below_room_c"]
    kinetics = max(0.1, 1.0 + 0.03 * (strip_c - 22.0))
    correction = max(0.1, 1.0 + 0.03 * (w["room_c"] + w["thermistor_off_c"] - 22.0))
    d["post_gain"] = w["strip_activity"] * kinetics / correction
    d["post_fill"] = min(1.0, max(0.0, min(w["strip_drop_ul"], w["tube_ul"]) / 0.3))
    d["post_zero_mM"] = w["meter_zero_mM"]

def check_s7(w, d, look):
    look("strip fill sensed by the meter's fill electrode, fraction", d["post_fill"], 0.95, 1.05)
    look("meter's own temperature display at the final readings, C", w["room_c"] + w["thermistor_off_c"], 15.0, 35.0)
    look("minutes from draw to strip, from the written times", w["tube_wait_min"], 0.0, 30.0, stops=False)

def result(w, d, effect):
    left_t = 1.0 - 0.45 * effect * d["drug_on_treated"]
    left_v = 1.0 - 0.45 * effect * d["drug_on_vehicle"]
    tube_t = d["tube_rest_treated_mM"] + d["tube_rise_treated_mM"] * left_t + d["tube_added_mM"]
    tube_v = d["tube_rest_vehicle_mM"] + d["tube_rise_vehicle_mM"] * left_v + d["tube_added_mM"]
    gain = d["post_gain"] * d["post_fill"]
    read_t = min(25.0, max(0.5, tube_t * gain + d["post_zero_mM"]))
    read_v = min(25.0, max(0.5, tube_v * gain + d["post_zero_mM"]))
    return (read_v - d["base_read_vehicle_mM"]) - (read_t - d["base_read_treated_mM"])

FLAT = 1.0
