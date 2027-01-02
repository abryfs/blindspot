NAME = "Soil moisture sensor calibration and pot weighing"
SUMMARY = "A capacitance soil moisture sensor is calibrated against weighed soil pots, then used on a control pot and a pot mixed with a water-holding amendment after both have been watered to the same weight and dried for five days. The result is the extra volumetric water content of the amended pot over the control, in percent by volume."
STEPS = [
    {"id": "s1", "does": "Level and tare the bench balance and adjust its span with the 2 kg calibration weight"},
    {"id": "s2", "does": "Oven dry a 200 g subsample of the air-dry soil at 105 C for 24 h and weigh it to get the soil's starting moisture"},
    {"id": "s3", "does": "Weigh the empty pots, fill both with the same dry-equivalent mass of soil, mix the amendment into one and pack to the line"},
    {"id": "s4", "does": "Read the sensor in an air-dry and a wetted calibration pot of known water content and fit the calibration line"},
    {"id": "s5", "does": "Water the control and amended pots on the balance to their target weights and let them drain"},
    {"id": "s6", "does": "Dry both pots for 120 h in the controlled chamber at 25 C and 50 percent humidity"},
    {"id": "s7", "does": "Weigh the control pot, insert the sensor in each pot and read the difference in water content"},
]


def start():
    w = {
        "bal_zero_g": 0.0,
        "bal_span_err": 0.0,
        "bal_tilt_deg": 0.0,
        "cal_weight_err_g": 0.0,
        "oven_c": 20.0,
        "oven_offset_c": 0.0,
        "oven_lost_h": 0.0,
        "airdry_gg": 0.02,
        "sample_regain_g": 0.0,
        "soil_ctl_g": 0.0,
        "soil_amd_g": 0.0,
        "spill_ctl_g": 0.0,
        "spill_amd_g": 0.0,
        "pot_ctl_g": 180.0,
        "pot_amd_g": 180.0,
        "amend_g": 0.0,
        "amend_err_g": 0.0,
        "amend_mix": 1.0,
        "vol_ctl_l": 2.0,
        "vol_amd_l": 2.0,
        "cal_vol_l": 2.0,
        "cal_uneven": 0.0,
        "cal_contact": 1.0,
        "sensor_gain": 1.0,
        "sensor_offset_mv": 0.0,
        "supply_v": 3.3,
        "lab_c": 20.0,
        "cal_ec": 0.5,
        "water_ctl_g": 0.0,
        "water_amd_g": 0.0,
        "drain_ctl_g": 0.0,
        "drain_amd_g": 0.0,
        "irrig_ec": 0.5,
        "chamber_c": 20.0,
        "chamber_c_offset": 0.0,
        "chamber_rh": 45.0,
        "chamber_rh_offset": 0.0,
        "fan_ms": 0.5,
        "chamber_lost_h": 0.0,
        "bench_pos_ctl": 1.0,
        "bench_pos_amd": 1.0,
        "contact_ctl": 1.0,
        "contact_amd": 1.0,
        "uneven_ctl": 0.0,
        "uneven_amd": 0.0,
        "pot_warm_c": 0.0,
    }
    d = {
        "cal_weight_g": 2000.0,
        "tare_g": 0.0,
        "cal_factor": 1.0,
        "oven_set_c": 105.0,
        "oven_set_h": 24.0,
        "sample_g": 200.0,
        "mass_before_g": 0.0,
        "mass_22h_g": 0.0,
        "mass_after_g": 0.0,
        "airdry_meas": 0.0,
        "dry_soil_g": 2600.0,
        "amend_set_g": 13.0,
        "pot_ctl_meas_g": 0.0,
        "pot_amd_meas_g": 0.0,
        "vol_entered_l": 2.0,
        "cal_water_g": 600.0,
        "cal_mv_dry": 0.0,
        "cal_mv_wet": 0.0,
        "cal_slope": 1.0,
        "cal_intercept": 0.0,
        "water_set_g": 600.0,
        "chamber_set_c": 25.0,
        "chamber_set_rh": 50.0,
        "drydown_h": 120.0,
        "left_ctl_g": 0.0,
        "bound_amd_g": 0.0,
        "avail_amd_g": 0.0,
        "demand_amd_g": 0.0,
        "mv_ctl": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["bal_zero_g", "bal_span_err", "bal_tilt_deg", "cal_weight_err_g"],
    "s2": ["oven_c", "oven_offset_c", "oven_lost_h", "airdry_gg", "sample_regain_g"],
    "s3": ["soil_ctl_g", "soil_amd_g", "spill_ctl_g", "spill_amd_g", "pot_ctl_g", "pot_amd_g", "amend_g", "amend_err_g", "amend_mix", "vol_ctl_l", "vol_amd_l"],
    "s4": ["cal_vol_l", "cal_uneven", "cal_contact", "sensor_gain", "sensor_offset_mv", "supply_v", "lab_c", "cal_ec"],
    "s5": ["water_ctl_g", "water_amd_g", "drain_ctl_g", "drain_amd_g", "irrig_ec"],
    "s6": ["chamber_c", "chamber_c_offset", "chamber_rh", "chamber_rh_offset", "fan_ms", "chamber_lost_h", "bench_pos_ctl", "bench_pos_amd"],
    "s7": ["contact_ctl", "contact_amd", "uneven_ctl", "uneven_amd", "pot_warm_c"],
}

TYPICAL = {
    "bal_zero_g": 0.3,
    "bal_span_err": 0.0003,
    "bal_tilt_deg": 0.2,
    "cal_weight_err_g": 0.1,
    "oven_c": 2.0,
    "oven_offset_c": 2.0,
    "oven_lost_h": 0.5,
    "airdry_gg": 0.003,
    "sample_regain_g": 0.1,
    "soil_ctl_g": 3.0,
    "soil_amd_g": 3.0,
    "spill_ctl_g": 2.0,
    "spill_amd_g": 2.0,
    "pot_ctl_g": 2.0,
    "pot_amd_g": 2.0,
    "amend_g": 0.3,
    "amend_err_g": 0.3,
    "amend_mix": 0.05,
    "vol_ctl_l": 0.03,
    "vol_amd_l": 0.03,
    "cal_vol_l": 0.03,
    "cal_uneven": 0.007,
    "cal_contact": 0.02,
    "sensor_gain": 0.02,
    "sensor_offset_mv": 3.0,
    "supply_v": 0.02,
    "lab_c": 1.0,
    "cal_ec": 0.1,
    "water_ctl_g": 4.0,
    "water_amd_g": 4.0,
    "drain_ctl_g": 3.0,
    "drain_amd_g": 3.0,
    "irrig_ec": 0.1,
    "chamber_c": 0.5,
    "chamber_c_offset": 0.5,
    "chamber_rh": 3.0,
    "chamber_rh_offset": 3.0,
    "fan_ms": 0.05,
    "chamber_lost_h": 1.0,
    "bench_pos_ctl": 0.04,
    "bench_pos_amd": 0.04,
    "contact_ctl": 0.02,
    "contact_amd": 0.02,
    "uneven_ctl": 0.005,
    "uneven_amd": 0.005,
    "pot_warm_c": 1.0,
}

DRIFTS = [
    "bal_zero_g", "bal_span_err", "bal_tilt_deg", "oven_c", "oven_offset_c",
    "sensor_gain", "sensor_offset_mv", "supply_v", "lab_c",
    "chamber_c", "chamber_c_offset", "chamber_rh", "chamber_rh_offset", "fan_ms",
    "contact_ctl", "contact_amd", "pot_warm_c",
]


def act_s1(w, d):
    d["tare_g"] = w["bal_zero_g"]
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    raw = (d["cal_weight_g"] + w["cal_weight_err_g"]) * k + w["bal_zero_g"] - d["tare_g"]
    d["cal_factor"] = d["cal_weight_g"] / max(20.0, raw)


def check_s1(w, d, look):
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    look("balance level bubble, degrees off level", abs(w["bal_tilt_deg"]), 0.0, 1.0)
    look("empty pan after tare, g", (w["bal_zero_g"] - d["tare_g"]) * d["cal_factor"], -0.5, 0.5)
    raw = (d["cal_weight_g"] + w["cal_weight_err_g"]) * k + w["bal_zero_g"] - d["tare_g"]
    look("2 kg calibration weight after span adjustment, g", raw * d["cal_factor"], 1999.0, 2001.0)


def act_s2(w, d):
    w["oven_c"] = d["oven_set_c"] + w["oven_offset_c"]
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    zero = w["bal_zero_g"] - d["tare_g"]
    a = max(0.0, w["airdry_gg"])
    water = d["sample_g"] * a / (1.0 + a)
    solids = d["sample_g"] - water
    rate = 0.35 * math.exp(max(-20.0, min(5.0, (w["oven_c"] - 105.0) / 25.0)))
    hours = max(0.0, d["oven_set_h"] - w["oven_lost_h"])
    early = max(0.0, hours - 2.0)
    burn = solids * min(0.1, max(0.0, 0.0005 * (w["oven_c"] - 130.0)))
    at_22 = solids + water * math.exp(-min(600.0, rate * early)) - burn * min(1.0, early / 24.0)
    at_24 = solids + water * math.exp(-min(600.0, rate * hours)) - burn * min(1.0, hours / 24.0)
    d["mass_before_g"] = (d["sample_g"] * k + zero) * d["cal_factor"]
    d["mass_22h_g"] = ((at_22 + w["sample_regain_g"]) * k + zero) * d["cal_factor"]
    d["mass_after_g"] = ((at_24 + w["sample_regain_g"]) * k + zero) * d["cal_factor"]
    d["airdry_meas"] = max(0.0, (d["mass_before_g"] - d["mass_after_g"]) / max(1.0, d["mass_after_g"]))


def check_s2(w, d, look):
    look("oven display, C", w["oven_c"] - w["oven_offset_c"], 102.0, 108.0)
    look("subsample mass change between 22 h and 24 h, g", d["mass_22h_g"] - d["mass_after_g"], -0.2, 0.2)
    look("air-dry soil moisture from subsample, g/g", d["airdry_meas"], 0.005, 0.05)


def act_s3(w, d):
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    zero = w["bal_zero_g"] - d["tare_g"]
    d["pot_ctl_meas_g"] = (w["pot_ctl_g"] * k + zero) * d["cal_factor"]
    d["pot_amd_meas_g"] = (w["pot_amd_g"] * k + zero) * d["cal_factor"]
    fill = d["dry_soil_g"] * (1.0 + d["airdry_meas"]) / (k * d["cal_factor"])
    w["soil_ctl_g"] = max(0.0, fill - w["spill_ctl_g"])
    w["soil_amd_g"] = max(0.0, fill - w["spill_amd_g"])
    w["amend_g"] = max(0.0, d["amend_set_g"] + w["amend_err_g"])


def check_s3(w, d, look):
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    zero = w["bal_zero_g"] - d["tare_g"]
    fill = d["dry_soil_g"] * (1.0 + d["airdry_meas"])
    ctl = ((w["pot_ctl_g"] + w["soil_ctl_g"]) * k + zero) * d["cal_factor"] - d["pot_ctl_meas_g"]
    amd = ((w["pot_amd_g"] + w["soil_amd_g"] + w["amend_g"]) * k + zero) * d["cal_factor"] - d["pot_amd_meas_g"]
    look("control pot soil, g away from target", ctl - fill, -10.0, 10.0)
    look("amended pot soil and amendment, g away from target", amd - fill - d["amend_set_g"], -10.0, 10.0)
    look("control pot soil height by ruler, mm", w["vol_ctl_l"] * 75.0, 143.0, 157.0)
    look("amended pot soil height by ruler, mm", w["vol_amd_l"] * 75.0, 143.0, 157.0)


def act_s4(w, d):
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    g = k * d["cal_factor"]
    a = max(0.0, w["airdry_gg"])
    fill = d["dry_soil_g"] * (1.0 + d["airdry_meas"]) / g
    natural = fill * a / (1.0 + a)
    vol_ml = max(100.0, w["cal_vol_l"] * 1000.0)
    theta_dry = max(0.0, min(0.6, natural / vol_ml))
    theta_wet = max(0.0, min(0.6, (natural + d["cal_water_g"] / g) / vol_ml + w["cal_uneven"]))
    contact = max(0.0, min(1.2, w["cal_contact"]))
    scale = w["sensor_gain"] * contact * (1.0 + 0.003 * (w["lab_c"] - 20.0)) * w["supply_v"] / 3.3
    salt = 60.0 * max(0.0, w["cal_ec"])
    mv_dry = w["sensor_offset_mv"] + scale * (300.0 * (0.6 + 8.1 * theta_dry) + salt * theta_dry)
    mv_wet = w["sensor_offset_mv"] + scale * (300.0 * (0.6 + 8.1 * theta_wet) + salt * theta_wet)
    d["cal_mv_dry"] = max(0.0, min(2500.0, mv_dry))
    d["cal_mv_wet"] = max(0.0, min(2500.0, mv_wet))
    known_dry = d["airdry_meas"] * d["dry_soil_g"] / (d["vol_entered_l"] * 1000.0)
    known_step = d["cal_water_g"] / (d["vol_entered_l"] * 1000.0)
    d["cal_slope"] = (d["cal_mv_wet"] - d["cal_mv_dry"]) / known_step
    d["cal_intercept"] = d["cal_mv_dry"] - d["cal_slope"] * known_dry


def check_s4(w, d, look):
    look("sensor output held in air, mV", w["sensor_offset_mv"], -15.0, 15.0)
    look("sensor supply at the logger terminals, V", w["supply_v"], 3.2, 3.4)
    look("sensor output in air-dry calibration pot, mV", d["cal_mv_dry"], 180.0, 320.0, stops=False)
    look("calibration slope, mV per m3/m3", d["cal_slope"], 2050.0, 2850.0)
    look("lab thermometer, C", w["lab_c"], 17.0, 24.0, stops=False)


def act_s5(w, d):
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    zero = w["bal_zero_g"] - d["tare_g"]
    a = max(0.0, w["airdry_gg"])
    target_ctl = d["pot_ctl_meas_g"] + d["dry_soil_g"] + d["water_set_g"]
    target_amd = d["pot_amd_meas_g"] + d["dry_soil_g"] + d["amend_set_g"] + d["water_set_g"]
    gross_ctl = (target_ctl / d["cal_factor"] - zero) / k
    gross_amd = (target_amd / d["cal_factor"] - zero) / k
    dry_ctl = w["soil_ctl_g"] / (1.0 + a)
    dry_amd = w["soil_amd_g"] / (1.0 + a)
    got_ctl = max(w["soil_ctl_g"] - dry_ctl, gross_ctl - w["pot_ctl_g"] - dry_ctl)
    got_amd = max(w["soil_amd_g"] - dry_amd, gross_amd - w["pot_amd_g"] - dry_amd - w["amend_g"])
    hold_ctl = 500.0 * max(0.1, w["vol_ctl_l"])
    hold_amd = 500.0 * max(0.1, w["vol_amd_l"])
    w["water_ctl_g"] = max(0.0, min(hold_ctl, got_ctl - w["drain_ctl_g"]))
    w["water_amd_g"] = max(0.0, min(hold_amd, got_amd - w["drain_amd_g"]))


def check_s5(w, d, look):
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    zero = w["bal_zero_g"] - d["tare_g"]
    a = max(0.0, w["airdry_gg"])
    true_ctl = w["pot_ctl_g"] + w["soil_ctl_g"] / (1.0 + a) + w["water_ctl_g"]
    true_amd = w["pot_amd_g"] + w["soil_amd_g"] / (1.0 + a) + w["amend_g"] + w["water_amd_g"]
    target_ctl = d["pot_ctl_meas_g"] + d["dry_soil_g"] + d["water_set_g"]
    target_amd = d["pot_amd_meas_g"] + d["dry_soil_g"] + d["amend_set_g"] + d["water_set_g"]
    look("control pot after draining, g away from target", (true_ctl * k + zero) * d["cal_factor"] - target_ctl, -15.0, 15.0)
    look("amended pot after draining, g away from target", (true_amd * k + zero) * d["cal_factor"] - target_amd, -15.0, 15.0)


def act_s6(w, d):
    w["chamber_c"] = d["chamber_set_c"] + w["chamber_c_offset"]
    w["chamber_rh"] = max(0.0, min(100.0, d["chamber_set_rh"] + w["chamber_rh_offset"]))
    t = max(-30.0, min(90.0, w["chamber_c"]))
    vpd = 0.6108 * math.exp(17.27 * t / (t + 237.3)) * (1.0 - w["chamber_rh"] / 100.0)
    air = 0.5 + max(0.0, w["fan_ms"])
    hours = max(0.0, d["drydown_h"] - w["chamber_lost_h"])
    demand = 2.84 * vpd * air * hours
    bound_ctl = max(0.0, min(60.0, w["water_ctl_g"]))
    avail_ctl = max(0.0, w["water_ctl_g"] - 60.0)
    demand_ctl = demand * max(0.0, w["bench_pos_ctl"])
    d["left_ctl_g"] = bound_ctl + avail_ctl * math.exp(-min(600.0, demand_ctl / max(1.0, avail_ctl)))
    d["bound_amd_g"] = max(0.0, min(60.0, w["water_amd_g"]))
    d["avail_amd_g"] = max(0.0, w["water_amd_g"] - 60.0)
    d["demand_amd_g"] = demand * max(0.0, w["bench_pos_amd"])


def check_s6(w, d, look):
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    look("chamber temperature display, C", w["chamber_c"] - w["chamber_c_offset"], 24.0, 26.0)
    look("chamber humidity display, percent", w["chamber_rh"] - w["chamber_rh_offset"], 45.0, 55.0)
    look("control pot weight lost over the dry-down, g", (w["water_ctl_g"] - d["left_ctl_g"]) * k * d["cal_factor"], 250.0, 430.0, stops=False)


def act_s7(w, d):
    vol_ml = max(100.0, w["vol_ctl_l"] * 1000.0)
    theta = max(0.0, min(0.6, d["left_ctl_g"] / vol_ml + w["uneven_ctl"]))
    contact = max(0.0, min(1.2, w["contact_ctl"]))
    soil_c = w["lab_c"] + w["pot_warm_c"]
    scale = w["sensor_gain"] * contact * (1.0 + 0.003 * (soil_c - 20.0)) * w["supply_v"] / 3.3
    salt = 60.0 * max(0.0, w["irrig_ec"])
    mv = w["sensor_offset_mv"] + scale * (300.0 * (0.6 + 8.1 * theta) + salt * theta)
    d["mv_ctl"] = max(0.0, min(2500.0, mv))


def check_s7(w, d, look):
    k = max(0.05, (1.0 + w["bal_span_err"]) * math.cos(math.radians(w["bal_tilt_deg"])))
    zero = w["bal_zero_g"] - d["tare_g"]
    slope = d["cal_slope"]
    if abs(slope) < 1.0:
        slope = 1.0
    a = max(0.0, w["airdry_gg"])
    gross = w["pot_ctl_g"] + w["soil_ctl_g"] / (1.0 + a) + d["left_ctl_g"]
    shown = (gross * k + zero) * d["cal_factor"]
    weighed = (shown - d["pot_ctl_meas_g"] - d["dry_soil_g"]) / (d["vol_entered_l"] * 1000.0)
    sensed = (d["mv_ctl"] - d["cal_intercept"]) / slope
    weight = ((d["cal_weight_g"] + w["cal_weight_err_g"]) * k + zero) * d["cal_factor"]
    look("2 kg weight re-read at the end of the run, g", weight, 1997.0, 2003.0)
    look("control pot final weight, g", shown, 2900.0, 3180.0, stops=False)
    look("control pot water content, sensor minus weighing, m3/m3", sensed - weighed, -0.04, 0.04)


def result(w, d, effect):
    dose = max(0.0, min(1.2, w["amend_g"] / 13.0)) * max(0.0, min(1.0, w["amend_mix"]))
    slowed = 1.0 - 0.4 * effect * dose
    x = d["demand_amd_g"] * slowed / max(1.0, d["avail_amd_g"])
    left = d["bound_amd_g"] + d["avail_amd_g"] * math.exp(-max(0.0, min(600.0, x)))
    vol_ml = max(100.0, w["vol_amd_l"] * 1000.0)
    theta = max(0.0, min(0.6, left / vol_ml + w["uneven_amd"]))
    contact = max(0.0, min(1.2, w["contact_amd"]))
    soil_c = w["lab_c"] + w["pot_warm_c"]
    scale = w["sensor_gain"] * contact * (1.0 + 0.003 * (soil_c - 20.0)) * w["supply_v"] / 3.3
    salt = 60.0 * max(0.0, w["irrig_ec"])
    mv = w["sensor_offset_mv"] + scale * (300.0 * (0.6 + 8.1 * theta) + salt * theta)
    mv_amd = max(0.0, min(2500.0, mv))
    slope = d["cal_slope"]
    if abs(slope) < 1.0:
        return 0.0
    return 100.0 * (mv_amd - d["mv_ctl"]) / slope


FLAT = 2.5
