NAME = "Conductivity meter calibration and sample reading"
SUMMARY = "A bench conductivity meter with a two-plate dip cell is calibrated in a 1413 uS/cm potassium chloride standard at 25 C and checked in a 500 uS/cm standard. A water sample from a batch treated to release salt is then diluted five-fold, brought to 25 C and read. The result is the temperature-compensated conductivity of the undiluted sample in uS/cm, which is about 1500 if the treatment does nothing and about 4500 if it works."
STEPS = [
    {"id": "s1", "does": "Switch on the meter and the water bath, set the bath to 25 C and let both settle"},
    {"id": "s2", "does": "Rinse the conductivity cell with deionised water, look over the plates and cable, blot dry and read it in air"},
    {"id": "s3", "does": "Pour 50 ml of the 1413 uS/cm standard into a beaker and stand it in the bath for 15 minutes"},
    {"id": "s4", "does": "Lower the cell into the standard, wait for it to settle and run the one-point calibration"},
    {"id": "s5", "does": "Rinse the cell and read the 500 uS/cm check standard"},
    {"id": "s6", "does": "Pipette 20 ml of sample into a tared flask on the balance, add 80 ml of deionised water and mix"},
    {"id": "s7", "does": "Pour 50 ml of the diluted sample into a clean beaker and stand it in the bath for 15 minutes"},
    {"id": "s8", "does": "Rinse the cell, lower it into the diluted sample, wait for it to settle and read the conductivity"},
]


def start():
    w = {
        "room_c": 21.5,
        "bath_c": 21.5,
        "bath_control_off_c": 0.0,
        "bath_therm_off_c": 0.0,
        "cell_k_per_cm": 1.0,
        "plate_fouling_ohm": 1.0,
        "lead_ohm": 0.5,
        "leak_us": 0.0,
        "rinse_us": 1.0,
        "meter_gain": 1.0,
        "std_us25": 1413.0,
        "std_ml": 0.0,
        "std_beaker_water_ml": 0.1,
        "std_wait_min": 15.0,
        "std_c": 21.5,
        "cal_depth_mm": 42.0,
        "cal_bubble_frac": 0.0,
        "cal_carry_ml": 0.1,
        "cal_settle_s": 90.0,
        "probe_therm_off_c": 0.0,
        "chk_us25": 500.0,
        "chk_lag_c": 0.1,
        "chk_bubble_frac": 0.0,
        "chk_carry_ml": 0.05,
        "sample_ml": 0.0,
        "pipette_off_ml": 0.0,
        "diluent_ml": 0.0,
        "mix_frac": 1.0,
        "balance_off_g": 0.0,
        "sample_wait_min": 15.0,
        "sample_poured_ml": 0.0,
        "sample_beaker_water_ml": 0.1,
        "sample_c": 21.5,
        "read_depth_mm": 42.0,
        "read_bubble_frac": 0.0,
        "read_carry_ml": 0.1,
        "read_settle_s": 90.0,
    }
    d = {
        "bath_set_c": 25.0,
        "std_label_us25": 1413.0,
        "std_table_alpha": 0.0191,
        "sample_alpha": 0.02,
        "std_pour_ml": 50.0,
        "chk_pour_ml": 50.0,
        "chk_depth_mm": 42.0,
        "pipette_set_ml": 20.0,
        "diluent_set_ml": 80.0,
        "sample_pour_ml": 50.0,
        "dilution_factor": 5.0,
        "k_stored": 1.0,
        "k_found": 1.0,
        "cal_temp_c": 0.0,
        "chk_read_us25": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["room_c", "bath_c", "bath_control_off_c", "bath_therm_off_c"],
    "s2": ["cell_k_per_cm", "plate_fouling_ohm", "lead_ohm", "leak_us", "rinse_us", "meter_gain"],
    "s3": ["std_us25", "std_ml", "std_beaker_water_ml", "std_wait_min", "std_c"],
    "s4": ["cal_depth_mm", "cal_bubble_frac", "cal_carry_ml", "cal_settle_s", "probe_therm_off_c"],
    "s5": ["chk_us25", "chk_lag_c", "chk_bubble_frac", "chk_carry_ml"],
    "s6": ["sample_ml", "pipette_off_ml", "diluent_ml", "mix_frac", "balance_off_g"],
    "s7": ["sample_wait_min", "sample_poured_ml", "sample_beaker_water_ml", "sample_c"],
    "s8": ["read_depth_mm", "read_bubble_frac", "read_carry_ml", "read_settle_s"],
}

TYPICAL = {
    "room_c": 1.0,
    "bath_c": 0.2,
    "bath_control_off_c": 0.1,
    "bath_therm_off_c": 0.1,
    "cell_k_per_cm": 0.02,
    "plate_fouling_ohm": 1.0,
    "lead_ohm": 0.2,
    "leak_us": 0.2,
    "rinse_us": 0.5,
    "meter_gain": 0.005,
    "std_us25": 7.0,
    "std_ml": 2.0,
    "std_beaker_water_ml": 0.1,
    "std_wait_min": 2.0,
    "std_c": 0.2,
    "cal_depth_mm": 3.0,
    "cal_bubble_frac": 0.01,
    "cal_carry_ml": 0.1,
    "cal_settle_s": 15.0,
    "probe_therm_off_c": 0.1,
    "chk_us25": 3.0,
    "chk_lag_c": 0.1,
    "chk_bubble_frac": 0.01,
    "chk_carry_ml": 0.05,
    "sample_ml": 0.1,
    "pipette_off_ml": 0.05,
    "diluent_ml": 0.3,
    "mix_frac": 0.02,
    "balance_off_g": 0.02,
    "sample_wait_min": 2.0,
    "sample_poured_ml": 2.0,
    "sample_beaker_water_ml": 0.1,
    "sample_c": 0.2,
    "read_depth_mm": 3.0,
    "read_bubble_frac": 0.01,
    "read_carry_ml": 0.1,
    "read_settle_s": 15.0,
}

DRIFTS = [
    "room_c",
    "bath_c",
    "bath_control_off_c",
    "plate_fouling_ohm",
    "lead_ohm",
    "leak_us",
    "rinse_us",
    "meter_gain",
    "std_c",
    "probe_therm_off_c",
    "sample_c",
]

LIMITS = {
    "room_c": [10.0, 40.0],
    "bath_c": [10.0, 100.0],
    "bath_control_off_c": [-20.0, 75.0],
    "bath_therm_off_c": [-20.0, 20.0],
    "cell_k_per_cm": [0.1, 10.0],
    "plate_fouling_ohm": [0.0, 100000.0],
    "lead_ohm": [0.0, 1000000.0],
    "leak_us": [0.0, 10000.0],
    "rinse_us": [0.055, 2000.0],
    "meter_gain": [0.0, 2.0],
    "std_us25": [0.0, 110000.0],
    "std_ml": [0.0, 70.0],
    "std_beaker_water_ml": [0.0, 30.0],
    "std_wait_min": [0.0, 240.0],
    "std_c": [10.0, 100.0],
    "cal_depth_mm": [0.0, 70.0],
    "cal_bubble_frac": [0.0, 1.0],
    "cal_carry_ml": [0.0, 10.0],
    "cal_settle_s": [0.0, 3600.0],
    "probe_therm_off_c": [-30.0, 30.0],
    "chk_us25": [0.0, 110000.0],
    "chk_lag_c": [-20.0, 20.0],
    "chk_bubble_frac": [0.0, 1.0],
    "chk_carry_ml": [0.0, 10.0],
    "sample_ml": [0.0, 40.0],
    "pipette_off_ml": [-20.0, 20.0],
    "diluent_ml": [0.0, 200.0],
    "mix_frac": [0.0, 1.0],
    "balance_off_g": [-50.0, 50.0],
    "sample_wait_min": [0.0, 240.0],
    "sample_poured_ml": [0.0, 70.0],
    "sample_beaker_water_ml": [0.0, 30.0],
    "sample_c": [10.0, 100.0],
    "read_depth_mm": [0.0, 70.0],
    "read_bubble_frac": [0.0, 1.0],
    "read_carry_ml": [0.0, 10.0],
    "read_settle_s": [0.0, 3600.0],
}


def act_s1(w, d):
    reached = max(w["room_c"], d["bath_set_c"] + w["bath_control_off_c"])
    w["bath_c"] = min(100.0, max(10.0, reached))


def check_s1(w, d, look):
    look("bath controller display, C", w["bath_c"] - w["bath_control_off_c"], 24.7, 25.3)
    look("glass thermometer hung in the bath, C", w["bath_c"] + w["bath_therm_off_c"], 24.5, 25.5)


def act_s2(w, d):
    pass


def check_s2(w, d, look):
    look("water purifier conductivity display, uS/cm", w["rinse_us"], 0.0, 5.0)
    look("meter reading with the dry cell in air, uS/cm", w["leak_us"] * w["meter_gain"] * d["k_stored"], -1.0, 2.0)


def act_s3(w, d):
    w["std_ml"] = d["std_pour_ml"]
    left = math.exp(-max(0.0, w["std_wait_min"]) / 4.0)
    w["std_c"] = w["bath_c"] + (w["room_c"] - w["bath_c"]) * left


def check_s3(w, d, look):
    look("standard level against the beaker graduations, ml", w["std_ml"] + w["std_beaker_water_ml"], 45.0, 55.0)
    look("bench timer for the standard in the bath, min", w["std_wait_min"], 10.0, 40.0)


def act_s4(w, d):
    water = max(0.0, w["std_beaker_water_ml"]) + max(0.0, w["cal_carry_ml"])
    poured = max(0.0, w["std_ml"])
    total = max(1e-6, poured + water)
    us25 = (max(0.0, w["std_us25"]) * poured + max(0.0, w["rinse_us"]) * water) / total
    kappa = us25 * max(0.0, 1.0 + 0.0191 * (w["std_c"] - 25.0))
    height_mm = total
    depth = min(w["cal_depth_mm"], height_mm)
    wetted = min(1.0, max(0.0, depth / 35.0)) * min(1.0, max(0.0, 1.0 - w["cal_bubble_frac"]))
    path = kappa * wetted
    g = max(0.0, w["leak_us"])
    if path > 1e-9:
        ohms = max(0.001, w["cell_k_per_cm"]) * 1e6 / path + max(0.0, w["lead_ohm"]) + max(0.0, w["plate_fouling_ohm"])
        g = g + 1e6 / max(1e-6, ohms)
    g_read = g * w["meter_gain"]
    left = math.exp(-max(0.0, w["cal_settle_s"]) / 15.0)
    sensor_c = w["std_c"] + (w["room_c"] - w["std_c"]) * left
    d["cal_temp_c"] = sensor_c + w["probe_therm_off_c"]
    expected = d["std_label_us25"] * max(0.1, 1.0 + d["std_table_alpha"] * (d["cal_temp_c"] - 25.0))
    d["k_found"] = expected / max(1e-3, g_read)
    if 0.5 <= d["k_found"] <= 1.5:
        d["k_stored"] = d["k_found"]


def check_s4(w, d, look):
    look("meter temperature display in the standard, C", d["cal_temp_c"], 24.0, 26.0)
    look("cell constant found by the calibration, per cm", d["k_found"], 0.9, 1.1)


def act_s5(w, d):
    poured = max(1e-6, d["chk_pour_ml"])
    carry = max(0.0, w["chk_carry_ml"])
    us25 = (max(0.0, w["chk_us25"]) * poured + max(0.0, w["std_us25"]) * carry) / (poured + carry)
    liquid_c = w["bath_c"] - w["chk_lag_c"]
    kappa = us25 * max(0.0, 1.0 + 0.0191 * (liquid_c - 25.0))
    depth = min(d["chk_depth_mm"], poured + carry)
    wetted = min(1.0, max(0.0, depth / 35.0)) * min(1.0, max(0.0, 1.0 - w["chk_bubble_frac"]))
    path = kappa * wetted
    g = max(0.0, w["leak_us"])
    if path > 1e-9:
        ohms = max(0.001, w["cell_k_per_cm"]) * 1e6 / path + max(0.0, w["lead_ohm"]) + max(0.0, w["plate_fouling_ohm"])
        g = g + 1e6 / max(1e-6, ohms)
    shown_c = liquid_c + w["probe_therm_off_c"]
    d["chk_read_us25"] = g * w["meter_gain"] * d["k_stored"] / max(0.1, 1.0 + d["sample_alpha"] * (shown_c - 25.0))


def check_s5(w, d, look):
    look("meter reading of the 500 uS/cm check standard, uS/cm", d["chk_read_us25"], 485.0, 515.0)


def act_s6(w, d):
    w["sample_ml"] = min(40.0, max(0.0, d["pipette_set_ml"] + w["pipette_off_ml"]))
    w["diluent_ml"] = d["diluent_set_ml"]


def check_s6(w, d, look):
    look("balance after the sample is pipetted, g", w["sample_ml"] * 0.998 + w["balance_off_g"], 19.6, 20.4)
    look("balance after the water is added, g", (w["sample_ml"] + w["diluent_ml"]) * 0.998 + w["balance_off_g"], 98.5, 101.5)


def act_s7(w, d):
    available = max(0.0, w["sample_ml"] + w["diluent_ml"])
    w["sample_poured_ml"] = min(d["sample_pour_ml"], available)
    left = math.exp(-max(0.0, w["sample_wait_min"]) / 4.0)
    w["sample_c"] = w["bath_c"] + (w["room_c"] - w["bath_c"]) * left


def check_s7(w, d, look):
    look("sample level against the beaker graduations, ml", w["sample_poured_ml"] + w["sample_beaker_water_ml"], 45.0, 55.0)
    look("bench timer for the sample in the bath, min", w["sample_wait_min"], 10.0, 40.0)
    look("bath controller display while the sample warms, C", w["bath_c"] - w["bath_control_off_c"], 24.7, 25.3)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    settle = max(0.0, w["read_settle_s"])
    gap = w["room_c"] - w["sample_c"]
    now_c = w["sample_c"] + gap * math.exp(-settle / 15.0)
    before_c = w["sample_c"] + gap * math.exp(-max(0.0, settle - 10.0) / 15.0)
    look("meter temperature display in the sample, C", now_c + w["probe_therm_off_c"], 24.0, 26.0)
    look("change in the temperature display over the last ten seconds, C", now_c - before_c, -0.1, 0.1)


def result(w, d, effect):
    neat_us25 = 1500.0 + 3000.0 * effect
    sample = max(0.0, w["sample_ml"])
    diluent = max(0.0, w["diluent_ml"])
    rinse = max(0.0, w["rinse_us"])
    share = sample / max(1e-6, sample + diluent) * min(1.0, max(0.0, w["mix_frac"]))
    portion_us25 = neat_us25 * share + rinse * (1.0 - share)
    poured = max(0.0, w["sample_poured_ml"])
    water = max(0.0, w["sample_beaker_water_ml"]) + max(0.0, w["read_carry_ml"])
    total = max(1e-6, poured + water)
    us25 = (portion_us25 * poured + rinse * water) / total
    kappa = us25 * max(0.0, 1.0 + 0.0205 * (w["sample_c"] - 25.0))
    depth = min(w["read_depth_mm"], total)
    wetted = min(1.0, max(0.0, depth / 35.0)) * min(1.0, max(0.0, 1.0 - w["read_bubble_frac"]))
    path = kappa * wetted
    g = max(0.0, w["leak_us"])
    if path > 1e-9:
        ohms = max(0.001, w["cell_k_per_cm"]) * 1e6 / path + max(0.0, w["lead_ohm"]) + max(0.0, w["plate_fouling_ohm"])
        g = g + 1e6 / max(1e-6, ohms)
    left = math.exp(-max(0.0, w["read_settle_s"]) / 15.0)
    shown_c = w["sample_c"] + (w["room_c"] - w["sample_c"]) * left + w["probe_therm_off_c"]
    reading = g * w["meter_gain"] * d["k_stored"] / max(0.1, 1.0 + d["sample_alpha"] * (shown_c - 25.0))
    return reading * d["dilution_factor"]


FLAT = 3000.0
