NAME = "Hydroponic nutrient dosing run"
SUMMARY = "Two recirculating reservoirs are filled, dosed with the same base nutrients to a conductivity set point and brought to the same pH, and one also receives an iron chelate supplement. Lettuce is grown on both for 21 days under lamps, then cut and weighed. The result is the mean fresh shoot mass of the supplemented plants minus that of the control plants, in grams per plant."
STEPS = [
    {"id": "s1", "does": "Calibrate the conductivity probe in a 1.413 mS/cm standard and the pH probe in pH 7.00 and 4.01 buffers"},
    {"id": "s2", "does": "Fill the control and treated reservoirs with 100 L of reverse osmosis water each through the flow meter and bring them to 20 C with the chiller"},
    {"id": "s3", "does": "Run the stock A and stock B peristaltic pumps into each reservoir until the controller reads 1.6 mS/cm"},
    {"id": "s4", "does": "Dose acid into each reservoir until the controller reads pH 5.8"},
    {"id": "s5", "does": "Measure out the iron chelate stock and add it to the treated reservoir only"},
    {"id": "s6", "does": "Transplant 12 seedlings to each channel, set the flow, lamps, lamp timer, aeration and room temperature"},
    {"id": "s7", "does": "Grow for 21 days with the loggers running, then cut and blot the shoots"},
    {"id": "s8", "does": "Tare the tub, weigh the 12 shoots of each group and read the difference in mean fresh mass"}
]

def start():
    w = {
        "ec_cell_gain": 1.0,
        "ec_std_ms": 1.413,
        "std_temp_c": 22.0,
        "probe_temp_off_c": 0.0,
        "ph_slope_mv": 58.0,
        "ph_offset_mv": 0.0,
        "ph_buffer7": 7.0,
        "ph_buffer4": 4.01,
        "fill_meter_gain": 1.0,
        "ctrl_water_l": 0.0,
        "treat_water_l": 0.0,
        "source_ec_ms": 0.02,
        "chiller_off_c": 0.0,
        "water_c": 18.0,
        "stock_a_g_l": 200.0,
        "stock_b_g_l": 200.0,
        "pump_a_ml_s": 2.0,
        "pump_b_ml_s": 2.0,
        "ctrl_salt_a_g": 0.0,
        "ctrl_salt_b_g": 0.0,
        "treat_salt_a_g": 0.0,
        "treat_salt_b_g": 0.0,
        "raw_ph": 6.6,
        "acid_mol_l": 1.0,
        "ctrl_ph": 6.6,
        "treat_ph": 6.6,
        "supp_cylinder_gain": 1.0,
        "supp_stock_mg_ml": 10.0,
        "supp_active_frac": 0.98,
        "treat_supp_mg": 0.0,
        "ctrl_supp_mg": 0.0,
        "ctrl_seedling_g": 0.0,
        "treat_seedling_g": 0.0,
        "ctrl_flow_l_min": 0.0,
        "treat_flow_l_min": 0.0,
        "quantum_gain": 1.0,
        "ctrl_ppfd": 0.0,
        "treat_ppfd": 0.0,
        "air_sensor_off_c": 0.0,
        "air_c": 20.0,
        "oxygen_mg_l": 7.0,
        "photoperiod_h": 0.0,
        "harvest_slip_days": 0.0,
        "ctrl_wet_g": 0.0,
        "treat_wet_g": 0.0,
        "balance_gain": 1.0,
        "balance_zero_g": 0.0,
        "tub_g": 300.0,
        "ctrl_wilt_frac": 0.01,
        "treat_wilt_frac": 0.01
    }
    d = {
        "ec_std_label": 1.413,
        "buffer7_label": 7.0,
        "buffer4_label": 4.01,
        "ec_cal": 1.0,
        "ph_cal_offset_mv": 0.0,
        "ph_cal_slope_mv": 59.16,
        "fill_set_l": 100.0,
        "water_set_c": 20.0,
        "ec_set_ms": 1.6,
        "dose_max_s": 400.0,
        "ctrl_run_s": 0.0,
        "treat_run_s": 0.0,
        "ph_set": 5.8,
        "acid_max_ml": 200.0,
        "ctrl_acid_ml": 0.0,
        "treat_acid_ml": 0.0,
        "supp_set_ml": 50.0,
        "seedling_pick_g": 2.0,
        "flow_set_l_min": 2.0,
        "ppfd_set": 200.0,
        "air_set_c": 22.0,
        "oxygen_set_mg_l": 8.0,
        "timer_h": 16.0,
        "days_planned": 21.0,
        "ctrl_start_g": 0.0,
        "treat_start_g": 0.0,
        "ctrl_gain_g": 0.0,
        "treat_gain_g": 0.0,
        "ctrl_supp_uptake": 0.0,
        "treat_supp_uptake": 0.0,
        "blot_left_g": 1.0,
        "tare_g": 0.0,
        "plants": 12.0
    }
    return w, d

OWNS = {
    "s1": ["ec_cell_gain", "ec_std_ms", "std_temp_c", "probe_temp_off_c", "ph_slope_mv", "ph_offset_mv", "ph_buffer7", "ph_buffer4"],
    "s2": ["fill_meter_gain", "ctrl_water_l", "treat_water_l", "source_ec_ms", "chiller_off_c", "water_c"],
    "s3": ["stock_a_g_l", "stock_b_g_l", "pump_a_ml_s", "pump_b_ml_s", "ctrl_salt_a_g", "ctrl_salt_b_g", "treat_salt_a_g", "treat_salt_b_g"],
    "s4": ["raw_ph", "acid_mol_l", "ctrl_ph", "treat_ph"],
    "s5": ["supp_cylinder_gain", "supp_stock_mg_ml", "supp_active_frac", "treat_supp_mg", "ctrl_supp_mg"],
    "s6": ["ctrl_seedling_g", "treat_seedling_g", "ctrl_flow_l_min", "treat_flow_l_min", "quantum_gain", "ctrl_ppfd", "treat_ppfd", "air_sensor_off_c", "air_c", "oxygen_mg_l", "photoperiod_h"],
    "s7": ["harvest_slip_days", "ctrl_wet_g", "treat_wet_g"],
    "s8": ["balance_gain", "balance_zero_g", "tub_g", "ctrl_wilt_frac", "treat_wilt_frac"]
}

TYPICAL = {
    "ec_cell_gain": 0.02,
    "ec_std_ms": 0.014,
    "std_temp_c": 1.0,
    "probe_temp_off_c": 0.3,
    "ph_slope_mv": 1.0,
    "ph_offset_mv": 3.0,
    "ph_buffer7": 0.02,
    "ph_buffer4": 0.02,
    "fill_meter_gain": 0.015,
    "ctrl_water_l": 1.5,
    "treat_water_l": 1.5,
    "source_ec_ms": 0.01,
    "chiller_off_c": 0.3,
    "water_c": 0.5,
    "stock_a_g_l": 4.0,
    "stock_b_g_l": 4.0,
    "pump_a_ml_s": 0.06,
    "pump_b_ml_s": 0.06,
    "ctrl_salt_a_g": 2.0,
    "ctrl_salt_b_g": 2.0,
    "treat_salt_a_g": 2.0,
    "treat_salt_b_g": 2.0,
    "raw_ph": 0.1,
    "acid_mol_l": 0.03,
    "ctrl_ph": 0.1,
    "treat_ph": 0.1,
    "supp_cylinder_gain": 0.01,
    "supp_stock_mg_ml": 0.2,
    "supp_active_frac": 0.02,
    "treat_supp_mg": 10.0,
    "ctrl_supp_mg": 2.0,
    "ctrl_seedling_g": 0.05,
    "treat_seedling_g": 0.05,
    "ctrl_flow_l_min": 0.1,
    "treat_flow_l_min": 0.1,
    "quantum_gain": 0.03,
    "ctrl_ppfd": 6.0,
    "treat_ppfd": 6.0,
    "air_sensor_off_c": 0.4,
    "air_c": 0.7,
    "oxygen_mg_l": 0.3,
    "photoperiod_h": 0.1,
    "harvest_slip_days": 0.1,
    "ctrl_wet_g": 0.4,
    "treat_wet_g": 0.4,
    "balance_gain": 0.0005,
    "balance_zero_g": 0.3,
    "tub_g": 1.0,
    "ctrl_wilt_frac": 0.005,
    "treat_wilt_frac": 0.005
}

DRIFTS = [
    "ec_cell_gain", "probe_temp_off_c", "ph_slope_mv", "ph_offset_mv",
    "ctrl_water_l", "treat_water_l", "chiller_off_c", "water_c",
    "ctrl_salt_a_g", "ctrl_salt_b_g", "treat_salt_a_g", "treat_salt_b_g",
    "ctrl_ph", "treat_ph", "supp_active_frac", "ctrl_supp_mg", "treat_supp_mg",
    "ctrl_flow_l_min", "treat_flow_l_min", "ctrl_ppfd", "treat_ppfd",
    "air_sensor_off_c", "air_c", "oxygen_mg_l", "photoperiod_h",
    "ctrl_wet_g", "treat_wet_g", "balance_gain", "balance_zero_g",
    "tub_g", "ctrl_wilt_frac", "treat_wilt_frac"
]

LIMITS = {
    "ec_cell_gain": [0.0, 3.0],
    "ec_std_ms": [0.0, 20.0],
    "std_temp_c": [5.0, 40.0],
    "probe_temp_off_c": [-20.0, 20.0],
    "ph_slope_mv": [0.0, 62.0],
    "ph_offset_mv": [-400.0, 400.0],
    "ph_buffer7": [0.0, 14.0],
    "ph_buffer4": [0.0, 14.0],
    "fill_meter_gain": [0.0, 3.0],
    "ctrl_water_l": [0.0, 120.0],
    "treat_water_l": [0.0, 120.0],
    "source_ec_ms": [0.0, 5.0],
    "chiller_off_c": [-20.0, 20.0],
    "water_c": [4.0, 35.0],
    "stock_a_g_l": [0.0, 600.0],
    "stock_b_g_l": [0.0, 600.0],
    "pump_a_ml_s": [0.0, 5.0],
    "pump_b_ml_s": [0.0, 5.0],
    "ctrl_salt_a_g": [0.0, 1200.0],
    "ctrl_salt_b_g": [0.0, 1200.0],
    "treat_salt_a_g": [0.0, 1200.0],
    "treat_salt_b_g": [0.0, 1200.0],
    "raw_ph": [0.0, 14.0],
    "acid_mol_l": [0.0, 15.0],
    "ctrl_ph": [0.0, 14.0],
    "treat_ph": [0.0, 14.0],
    "supp_cylinder_gain": [0.0, 2.0],
    "supp_stock_mg_ml": [0.0, 100.0],
    "supp_active_frac": [0.0, 1.0],
    "treat_supp_mg": [0.0, 10000.0],
    "ctrl_supp_mg": [0.0, 10000.0],
    "ctrl_seedling_g": [0.0, 10.0],
    "treat_seedling_g": [0.0, 10.0],
    "ctrl_flow_l_min": [0.0, 6.0],
    "treat_flow_l_min": [0.0, 6.0],
    "quantum_gain": [0.0, 3.0],
    "ctrl_ppfd": [0.0, 600.0],
    "treat_ppfd": [0.0, 600.0],
    "air_sensor_off_c": [-20.0, 20.0],
    "air_c": [5.0, 45.0],
    "oxygen_mg_l": [0.0, 14.0],
    "photoperiod_h": [0.0, 24.0],
    "harvest_slip_days": [-21.0, 30.0],
    "ctrl_wet_g": [0.0, 40.0],
    "treat_wet_g": [0.0, 40.0],
    "balance_gain": [0.0, 2.0],
    "balance_zero_g": [-500.0, 500.0],
    "tub_g": [0.0, 2000.0],
    "ctrl_wilt_frac": [0.0, 1.0],
    "treat_wilt_frac": [0.0, 1.0]
}

def act_s1(w, d):
    true_comp = max(0.05, 1.0 + 0.02 * (w["std_temp_c"] - 25.0))
    meter_comp = max(0.05, 1.0 + 0.02 * (w["std_temp_c"] + w["probe_temp_off_c"] - 25.0))
    raw = w["ec_std_ms"] * true_comp * w["ec_cell_gain"] / meter_comp
    d["ec_cal"] = d["ec_std_label"] / max(raw, 0.01)
    mv7 = w["ph_offset_mv"] - w["ph_slope_mv"] * (w["ph_buffer7"] - 7.0)
    mv4 = w["ph_offset_mv"] - w["ph_slope_mv"] * (w["ph_buffer4"] - 7.0)
    d["ph_cal_offset_mv"] = mv7
    d["ph_cal_slope_mv"] = max(1.0, (mv4 - mv7) / (d["buffer7_label"] - d["buffer4_label"]))

def check_s1(w, d, look):
    look("conductivity cell factor found by calibration", d["ec_cal"], 0.85, 1.15)
    look("pH electrode slope, percent of 59.16 mV", 100.0 * d["ph_cal_slope_mv"] / 59.16, 92.0, 103.0)
    look("pH electrode offset in pH 7 buffer, mV", d["ph_cal_offset_mv"], -30.0, 30.0)
    look("standard temperature on the meter, C", w["std_temp_c"] + w["probe_temp_off_c"], 18.0, 28.0, stops=False)

def act_s2(w, d):
    filled = d["fill_set_l"] / max(w["fill_meter_gain"], 0.01)
    filled = min(120.0, max(0.0, filled))
    w["ctrl_water_l"] = filled
    w["treat_water_l"] = filled
    w["water_c"] = min(35.0, max(4.0, d["water_set_c"] - w["chiller_off_c"]))

def check_s2(w, d, look):
    look("control reservoir sight tube, L", w["ctrl_water_l"], 94.0, 106.0)
    look("treated reservoir sight tube, L", w["treat_water_l"], 94.0, 106.0)
    look("source water conductivity on the meter, mS/cm", w["source_ec_ms"] * w["ec_cell_gain"] * d["ec_cal"], 0.0, 0.08)
    look("chiller display, C", w["water_c"] + w["chiller_off_c"], 19.0, 21.0)
    look("water temperature on the meter probe, C", w["water_c"] + w["probe_temp_off_c"], 18.0, 22.0, stops=False)

def act_s3(w, d):
    true_comp = max(0.05, 1.0 + 0.02 * (w["water_c"] - 25.0))
    meter_comp = max(0.05, 1.0 + 0.02 * (w["water_c"] + w["probe_temp_off_c"] - 25.0))
    sense = w["ec_cell_gain"] * d["ec_cal"] * true_comp / meter_comp
    stop_ec = d["ec_set_ms"] / max(sense, 0.000001)
    a_rate = max(0.0, w["pump_a_ml_s"] * w["stock_a_g_l"] / 1000.0)
    b_rate = max(0.0, w["pump_b_ml_s"] * w["stock_b_g_l"] / 1000.0)
    for tank in ("ctrl", "treat"):
        need_g = (stop_ec - w["source_ec_ms"]) * max(0.0, w[tank + "_water_l"]) / 1.2
        run = need_g / max(a_rate + b_rate, 0.000001)
        run = min(d["dose_max_s"], max(0.0, run))
        d[tank + "_run_s"] = run
        w[tank + "_salt_a_g"] = min(1200.0, run * a_rate)
        w[tank + "_salt_b_g"] = min(1200.0, run * b_rate)

def check_s3(w, d, look):
    true_comp = max(0.05, 1.0 + 0.02 * (w["water_c"] - 25.0))
    meter_comp = max(0.05, 1.0 + 0.02 * (w["water_c"] + w["probe_temp_off_c"] - 25.0))
    sense = w["ec_cell_gain"] * d["ec_cal"] * true_comp / meter_comp
    for tank, label in (("ctrl", "control"), ("treat", "treated")):
        ec = w["source_ec_ms"] + 1.2 * (w[tank + "_salt_a_g"] + w[tank + "_salt_b_g"]) / max(w[tank + "_water_l"], 1.0)
        look(label + " reservoir conductivity on the controller, mS/cm", ec * sense, 1.5, 1.7)
        look(label + " reservoir stock pump run time, s", d[tank + "_run_s"], 130.0, 200.0, stops=False)

def act_s4(w, d):
    stop_mv = d["ph_cal_offset_mv"] - d["ph_cal_slope_mv"] * (d["ph_set"] - 7.0)
    stop_ph = 7.0 - (stop_mv - w["ph_offset_mv"]) / max(w["ph_slope_mv"], 0.001)
    for tank in ("ctrl", "treat"):
        capacity = 0.5 * max(w[tank + "_water_l"], 1.0)
        strength = max(w["acid_mol_l"], 0.0)
        largest_drop = d["acid_max_ml"] * strength / capacity
        final = min(w["raw_ph"], max(stop_ph, w["raw_ph"] - largest_drop))
        final = min(14.0, max(0.0, final))
        used = (w["raw_ph"] - final) * capacity / max(strength, 0.000001)
        if stop_ph < w["raw_ph"] and strength <= 0.000001:
            used = d["acid_max_ml"]
        d[tank + "_acid_ml"] = min(d["acid_max_ml"], max(0.0, used))
        w[tank + "_ph"] = final

def check_s4(w, d, look):
    for tank, label in (("ctrl", "control"), ("treat", "treated")):
        mv = w["ph_offset_mv"] - w["ph_slope_mv"] * (w[tank + "_ph"] - 7.0)
        shown = 7.0 - (mv - d["ph_cal_offset_mv"]) / max(d["ph_cal_slope_mv"], 1.0)
        look(label + " reservoir pH on the controller", shown, 5.6, 6.0)
        look(label + " reservoir acid pump total, ml", d[tank + "_acid_ml"], 20.0, 70.0, stops=False)

def act_s5(w, d):
    delivered_ml = max(0.0, d["supp_set_ml"] * w["supp_cylinder_gain"])
    w["treat_supp_mg"] = min(10000.0, max(0.0, delivered_ml * w["supp_stock_mg_ml"]))

def check_s5(w, d, look):
    look("chelate stock level in the measuring cylinder, ml", d["supp_set_ml"], 49.0, 51.0)

def act_s6(w, d):
    w["ctrl_seedling_g"] = d["seedling_pick_g"]
    w["treat_seedling_g"] = d["seedling_pick_g"]
    w["ctrl_flow_l_min"] = d["flow_set_l_min"]
    w["treat_flow_l_min"] = d["flow_set_l_min"]
    light = d["ppfd_set"] / max(w["quantum_gain"], 0.01)
    light = min(600.0, max(0.0, light))
    w["ctrl_ppfd"] = light
    w["treat_ppfd"] = light
    w["air_c"] = min(45.0, max(5.0, d["air_set_c"] - w["air_sensor_off_c"]))
    w["oxygen_mg_l"] = d["oxygen_set_mg_l"]
    w["photoperiod_h"] = d["timer_h"]

def check_s6(w, d, look):
    look("control seedling mean mass, g", w["ctrl_seedling_g"], 1.8, 2.2, stops=False)
    look("treated seedling mean mass, g", w["treat_seedling_g"], 1.8, 2.2, stops=False)
    look("control channel rotameter, L/min", w["ctrl_flow_l_min"], 1.6, 2.4)
    look("treated channel rotameter, L/min", w["treat_flow_l_min"], 1.6, 2.4)
    look("control canopy light on the quantum sensor, umol/m2/s", w["ctrl_ppfd"] * w["quantum_gain"], 180.0, 220.0)
    look("treated canopy light on the quantum sensor, umol/m2/s", w["treat_ppfd"] * w["quantum_gain"], 180.0, 220.0)
    look("room controller display, C", w["air_c"] + w["air_sensor_off_c"], 20.5, 23.5)

def act_s7(w, d):
    def clamp(x, low, high):
        return min(high, max(low, x))
    def saturating(x):
        x = clamp(x, 0.0, 1000.0)
        return 1.15 * x / (x + 0.15)
    def bell(x, best, width):
        z = clamp((x - best) / width, -20.0, 20.0)
        return math.exp(-z * z)
    days = clamp(d["days_planned"] + w["harvest_slip_days"], 0.0, 60.0)
    for tank in ("ctrl", "treat"):
        volume = max(w[tank + "_water_l"], 1.0)
        a_rel = w[tank + "_salt_a_g"] / volume / 0.658
        b_rel = w[tank + "_salt_b_g"] / volume / 0.658
        ec = w["source_ec_ms"] + 1.2 * (w[tank + "_salt_a_g"] + w[tank + "_salt_b_g"]) / volume
        salt_excess = clamp((ec - 2.5) / 2.0, 0.0, 1000.0)
        ph = clamp(w[tank + "_ph"], 0.0, 14.0)
        held = 1.0 / (1.0 + math.exp(2.0 * (ph - 7.5)))
        supp = clamp(w[tank + "_supp_mg"] * w["supp_active_frac"] * held / volume, 0.0, 100000.0)
        iron_excess = max(0.0, supp - 20.0) / 20.0
        light = clamp(w[tank + "_ppfd"] * w["photoperiod_h"] / 3200.0, 0.0, 1000.0)
        rate = saturating(min(a_rel, b_rel)) / (1.0 + salt_excess * salt_excess)
        rate = rate * bell(ph, 5.8, 1.2) * bell(w["water_c"], 20.0, 8.0)
        rate = rate * bell(w["air_c"], 22.0, 9.0) * 2.0 * light / (1.0 + light)
        rate = rate * saturating(w[tank + "_flow_l_min"] / 2.0) * saturating(w["oxygen_mg_l"] / 8.0)
        rate = rate * clamp(w[tank + "_water_l"] / 10.0, 0.0, 1.0) / (1.0 + iron_excess * iron_excess)
        seedling = clamp(w[tank + "_seedling_g"], 0.0, 1000.0)
        d[tank + "_start_g"] = seedling
        d[tank + "_gain_g"] = seedling * 59.0 * rate * days / 21.0
        supp_rel = supp / 5.0
        d[tank + "_supp_uptake"] = 1.25 * supp_rel / (supp_rel + 0.25)
    w["ctrl_wet_g"] = d["blot_left_g"]
    w["treat_wet_g"] = d["blot_left_g"]

def check_s7(w, d, look):
    true_comp = max(0.05, 1.0 + 0.02 * (w["water_c"] - 25.0))
    meter_comp = max(0.05, 1.0 + 0.02 * (w["water_c"] + w["probe_temp_off_c"] - 25.0))
    sense = w["ec_cell_gain"] * d["ec_cal"] * true_comp / meter_comp
    for tank, label in (("ctrl", "control"), ("treat", "treated")):
        ec = w["source_ec_ms"] + 1.2 * (w[tank + "_salt_a_g"] + w[tank + "_salt_b_g"]) / max(w[tank + "_water_l"], 1.0)
        mv = w["ph_offset_mv"] - w["ph_slope_mv"] * (w[tank + "_ph"] - 7.0)
        shown = 7.0 - (mv - d["ph_cal_offset_mv"]) / max(d["ph_cal_slope_mv"], 1.0)
        look(label + " reservoir logged conductivity, mS/cm", ec * sense, 1.35, 1.85)
        look(label + " reservoir logged pH", shown, 5.4, 6.3)
        look(label + " reservoir sight tube during growth, L", w[tank + "_water_l"], 85.0, 110.0, stops=False)
        look(label + " channel rotameter during growth, L/min", w[tank + "_flow_l_min"], 1.5, 2.5, stops=False)
    look("logged water temperature, C", w["water_c"] + w["probe_temp_off_c"], 17.5, 22.5)
    look("logged room temperature, C", w["air_c"] + w["air_sensor_off_c"], 20.0, 24.0)
    look("dissolved oxygen on the handheld meter, mg/L", w["oxygen_mg_l"], 6.0, 10.0, stops=False)
    look("lamp hours per day from the light logger", w["photoperiod_h"], 15.5, 16.5, stops=False)
    look("days from transplant to harvest in the log", d["days_planned"] + w["harvest_slip_days"], 20.5, 21.5, stops=False)

def act_s8(w, d):
    d["tare_g"] = w["balance_gain"] * w["tub_g"] + w["balance_zero_g"]

def check_s8(w, d, look):
    shown = w["balance_gain"] * (w["tub_g"] + 1000.0) + w["balance_zero_g"] - d["tare_g"]
    look("1000 g check weight in the tared tub, g", shown, 997.0, 1003.0)
    look("empty tub mass before taring, g", d["tare_g"], 280.0, 320.0, stops=False)

def result(w, d, effect):
    means = {}
    for tank in ("ctrl", "treat"):
        shoot = d[tank + "_start_g"] + d[tank + "_gain_g"] * (1.0 + 0.3 * effect * d[tank + "_supp_uptake"])
        kept = 1.0 - min(1.0, max(0.0, w[tank + "_wilt_frac"]))
        load = (shoot + max(0.0, w[tank + "_wet_g"])) * kept * d["plants"]
        gross = w["balance_gain"] * (w["tub_g"] + load) + w["balance_zero_g"]
        gross = min(6200.0, gross)
        means[tank] = (gross - d["tare_g"]) / d["plants"]
    return means["treat"] - means["ctrl"]

FLAT = 15.0
