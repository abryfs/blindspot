NAME = "Lyophilised reagent reconstitution and aliquoting"
SUMMARY = "A 1 mg vial of lyophilised protein is brought to room temperature, reconstituted, adjusted to 0.5 mg/ml by A280, split into 50 ul aliquots and stored at -80 C. One aliquot is then thawed, diluted and tested in a colour assay. The result is the mean A450 of the treated wells minus that of the vehicle wells."
STEPS = [
    {"id": "s1", "does": "Take the sealed vial from the -20 C freezer and let it stand 30 min at room temperature"},
    {"id": "s2", "does": "Spin the vial briefly to bring the cake down, then open it"},
    {"id": "s3", "does": "Add 1.00 ml of pH 7.4 diluent with a P1000 pipette"},
    {"id": "s4", "does": "Swirl gently, stand 15 min and look for undissolved material"},
    {"id": "s5", "does": "Read A280 on a microvolume spectrophotometer and top up with diluent to 0.5 mg/ml"},
    {"id": "s6", "does": "Dispense 30 aliquots of 50 ul into low-bind tubes in a cold rack and weigh one tube"},
    {"id": "s7", "does": "Snap freeze the aliquots and put them in the -80 C freezer for 14 days"},
    {"id": "s8", "does": "Thaw one aliquot, dilute all of it in 4.95 ml assay buffer, load 100 ul per well onto substrate and place the plate at 37 C"},
    {"id": "s9", "does": "After 30 min read the plate at 450 nm and subtract the vehicle wells from the treated wells"},
]

def start():
    w = {
        "vial_fill_ug": 1000.0,
        "cake_active_frac": 0.97,
        "room_c": 21.0,
        "room_probe_off_c": 0.0,
        "vial_c": -20.0,
        "spin_rpm": 0.0,
        "tach_err_frac": 0.0,
        "cake_lost_frac": 0.005,
        "condensed_ul": 0.0,
        "p1000_err_frac": 0.0,
        "diluent_ml": 0.0,
        "diluent_ph": 7.4,
        "ph_electrode_off_mv": 0.0,
        "wetted_frac": 0.995,
        "stand_min": 0.0,
        "foam_denatured_frac": 0.01,
        "a280_path_mm": 1.0,
        "a280_blank_abs": 0.0,
        "top_up_ml": 0.0,
        "repeater_err_frac": 0.0,
        "aliquot_ul": 0.0,
        "tube_bound_frac": 0.02,
        "rack_c": 1.0,
        "balance_err_frac": 0.0,
        "freezer_c": -80.0,
        "freezer_probe_off_c": 0.0,
        "logger_off_c": 0.0,
        "freeze_min": 1.5,
        "buffer_ml": 0.0,
        "well_ul": 0.0,
        "incubator_c": 37.0,
        "incubator_probe_off_c": 0.0,
        "thaw_stand_min": 10.0,
        "incub_min": 30.0,
        "reader_gain_err_frac": 0.0,
        "stray_light_frac": 0.001,
        "treated_haze_abs": 0.0,
    }
    d = {
        "equil_min": 30.0,
        "set_rpm": 6000.0,
        "set_diluent_ml": 1.0,
        "ph_zero_mv": 0.0,
        "ph_slope_mv": 59.16,
        "set_stand_min": 15.0,
        "ext_per_cm": 1.0,
        "nominal_path_mm": 1.0,
        "target_mg_ml": 0.5,
        "aliquot_count": 30.0,
        "set_aliquot_ul": 50.0,
        "rack_hold_min": 20.0,
        "set_freezer_c": -80.0,
        "storage_days": 14.0,
        "set_buffer_ml": 4.95,
        "set_well_ul": 100.0,
        "substrate_ul": 100.0,
        "set_incubator_c": 37.0,
        "cake_in_reach_ug": 0.0,
        "stock_mg_ml": 0.0,
        "stock_ml": 0.0,
        "measured_mg_ml": 0.0,
        "final_mg_ml": 0.0,
        "active_frac": 1.0,
        "warm_factor": 1.0,
    }
    return w, d

OWNS = {
    "s1": ["vial_fill_ug", "cake_active_frac", "room_c", "room_probe_off_c", "vial_c"],
    "s2": ["spin_rpm", "tach_err_frac", "cake_lost_frac", "condensed_ul"],
    "s3": ["p1000_err_frac", "diluent_ml", "diluent_ph", "ph_electrode_off_mv"],
    "s4": ["wetted_frac", "stand_min", "foam_denatured_frac"],
    "s5": ["a280_path_mm", "a280_blank_abs", "top_up_ml"],
    "s6": ["repeater_err_frac", "aliquot_ul", "tube_bound_frac", "rack_c", "balance_err_frac"],
    "s7": ["freezer_c", "freezer_probe_off_c", "logger_off_c", "freeze_min"],
    "s8": ["buffer_ml", "well_ul", "incubator_c", "incubator_probe_off_c", "thaw_stand_min"],
    "s9": ["incub_min", "reader_gain_err_frac", "stray_light_frac", "treated_haze_abs"],
}

TYPICAL = {
    "vial_fill_ug": 30.0,
    "cake_active_frac": 0.02,
    "room_c": 1.0,
    "room_probe_off_c": 0.5,
    "vial_c": 1.0,
    "spin_rpm": 50.0,
    "tach_err_frac": 0.01,
    "cake_lost_frac": 0.005,
    "condensed_ul": 0.5,
    "p1000_err_frac": 0.01,
    "diluent_ml": 0.01,
    "diluent_ph": 0.05,
    "ph_electrode_off_mv": 2.0,
    "wetted_frac": 0.005,
    "stand_min": 1.0,
    "foam_denatured_frac": 0.01,
    "a280_path_mm": 0.02,
    "a280_blank_abs": 0.001,
    "top_up_ml": 0.01,
    "repeater_err_frac": 0.01,
    "aliquot_ul": 0.5,
    "tube_bound_frac": 0.01,
    "rack_c": 1.0,
    "balance_err_frac": 0.001,
    "freezer_c": 2.0,
    "freezer_probe_off_c": 1.0,
    "logger_off_c": 0.5,
    "freeze_min": 0.5,
    "buffer_ml": 0.05,
    "well_ul": 2.0,
    "incubator_c": 0.3,
    "incubator_probe_off_c": 0.3,
    "thaw_stand_min": 2.0,
    "incub_min": 0.5,
    "reader_gain_err_frac": 0.01,
    "stray_light_frac": 0.0005,
    "treated_haze_abs": 0.005,
}

DRIFTS = ["room_c", "vial_c", "rack_c", "freezer_c", "incubator_c"]

LIMITS = {
    "vial_fill_ug": [0.0, 5000.0],
    "cake_active_frac": [0.0, 1.0],
    "room_c": [5.0, 45.0],
    "room_probe_off_c": [-20.0, 20.0],
    "vial_c": [-30.0, 45.0],
    "spin_rpm": [0.0, 15000.0],
    "tach_err_frac": [-0.5, 0.5],
    "cake_lost_frac": [0.0, 1.0],
    "condensed_ul": [0.0, 100.0],
    "p1000_err_frac": [-1.0, 0.5],
    "diluent_ml": [0.0, 3.0],
    "diluent_ph": [0.0, 14.0],
    "ph_electrode_off_mv": [-400.0, 400.0],
    "wetted_frac": [0.0, 1.0],
    "stand_min": [0.0, 1440.0],
    "foam_denatured_frac": [0.0, 1.0],
    "a280_path_mm": [0.0, 2.0],
    "a280_blank_abs": [-1.0, 1.0],
    "top_up_ml": [0.0, 3.0],
    "repeater_err_frac": [-1.0, 1.0],
    "aliquot_ul": [0.0, 500.0],
    "tube_bound_frac": [0.0, 1.0],
    "rack_c": [-20.0, 45.0],
    "balance_err_frac": [-0.5, 0.5],
    "freezer_c": [-90.0, 45.0],
    "freezer_probe_off_c": [-30.0, 30.0],
    "logger_off_c": [-30.0, 30.0],
    "freeze_min": [0.0, 600.0],
    "buffer_ml": [0.0, 10.0],
    "well_ul": [0.0, 250.0],
    "incubator_c": [5.0, 60.0],
    "incubator_probe_off_c": [-20.0, 20.0],
    "thaw_stand_min": [0.0, 1440.0],
    "incub_min": [0.0, 600.0],
    "reader_gain_err_frac": [-1.0, 1.0],
    "stray_light_frac": [0.0, 1.0],
    "treated_haze_abs": [0.0, 3.0],
}

def act_s1(w, d):
    w["vial_c"] = w["room_c"] + (w["vial_c"] - w["room_c"]) * math.exp(-d["equil_min"] / 6.0)

def check_s1(w, d, look):
    look("room thermometer, C", w["room_c"] + w["room_probe_off_c"], 18.0, 25.0)

def act_s2(w, d):
    w["spin_rpm"] = min(15000.0, max(0.0, d["set_rpm"] / max(0.1, 1.0 + w["tach_err_frac"])))
    w["condensed_ul"] = min(100.0, 0.4 * max(0.0, 9.0 - w["vial_c"]))

def check_s2(w, d, look):
    look("centrifuge speed display, rpm", w["spin_rpm"] * (1.0 + w["tach_err_frac"]), 5700.0, 6300.0)

def act_s3(w, d):
    ratio = min(20.0, max(0.0, w["spin_rpm"] / 1500.0))
    stuck = 0.3 * math.exp(-ratio * ratio)
    lost = min(1.0, max(0.0, w["cake_lost_frac"]))
    d["cake_in_reach_ug"] = max(0.0, w["vial_fill_ug"]) * (1.0 - lost) * (1.0 - stuck)
    w["diluent_ml"] = min(3.0, max(0.0, d["set_diluent_ml"] * (1.0 + w["p1000_err_frac"])))

def check_s3(w, d, look):
    mv = -59.16 * (w["diluent_ph"] - 7.0) + w["ph_electrode_off_mv"]
    look("pH meter on the diluent bottle, pH", 7.0 - (mv - d["ph_zero_mv"]) / d["ph_slope_mv"], 7.2, 7.6)

def act_s4(w, d):
    w["stand_min"] = d["set_stand_min"]

def check_s4(w, d, look):
    wetted = min(1.0, max(0.0, w["wetted_frac"]))
    stood = min(2000.0, max(0.0, w["stand_min"]))
    undissolved = 1.0 - wetted * (1.0 - math.exp(-stood / 3.0))
    look("undissolved material seen against the light, score 0 to 3", float(min(3, int(undissolved * 20.0))), 0.0, 0.5)

def act_s5(w, d):
    wetted = min(1.0, max(0.0, w["wetted_frac"]))
    stood = min(2000.0, max(0.0, w["stand_min"]))
    dissolved = wetted * (1.0 - math.exp(-stood / 3.0))
    volume = max(0.0, w["diluent_ml"]) + max(0.0, w["condensed_ul"]) / 1000.0
    total = d["cake_in_reach_ug"] / 1000.0 / max(1e-6, volume)
    stock = min(50.0, total * dissolved)
    suspended = min(50.0, total * (1.0 - dissolved))
    d["stock_mg_ml"] = stock
    d["stock_ml"] = volume
    room = min(100.0, max(-50.0, w["room_c"]))
    stand_loss = math.exp(-min(700.0, 0.0004 * 2.0 ** ((room - 21.0) / 10.0) * stood))
    ph_gap = min(20.0, max(-20.0, (w["diluent_ph"] - 7.4) / 2.0))
    active = min(1.0, max(0.0, w["cake_active_frac"]))
    active *= 1.0 - min(1.0, max(0.0, w["foam_denatured_frac"]))
    d["active_frac"] = active * stand_loss * math.exp(-ph_gap * ph_gap)
    raw = (stock + 0.3 * suspended) * d["ext_per_cm"] * max(0.0, w["a280_path_mm"]) / 10.0 + w["a280_blank_abs"]
    d["measured_mg_ml"] = raw / (d["ext_per_cm"] * d["nominal_path_mm"] / 10.0)
    wanted = max(0.0, d["set_diluent_ml"] * (d["measured_mg_ml"] / d["target_mg_ml"] - 1.0))
    w["top_up_ml"] = min(3.0, max(0.0, wanted * (1.0 + w["p1000_err_frac"])))

def check_s5(w, d, look):
    look("stock concentration from A280, mg/ml", d["measured_mg_ml"], 0.8, 1.2)
    look("diluent re-read as a sample, A280 at 1 mm", w["a280_blank_abs"], -0.005, 0.005, stops=False)

def act_s6(w, d):
    top_up = max(0.0, w["top_up_ml"])
    total_ml = d["stock_ml"] + top_up
    d["final_mg_ml"] = d["stock_mg_ml"] * d["stock_ml"] / max(1e-6, total_ml)
    available_ul = total_ml * 1000.0 / d["aliquot_count"]
    w["aliquot_ul"] = min(500.0, available_ul, max(0.0, d["set_aliquot_ul"] * (1.0 + w["repeater_err_frac"])))

def check_s6(w, d, look):
    look("net weight of one filled tube, mg", w["aliquot_ul"] * 1.005 * (1.0 + w["balance_err_frac"]), 47.0, 53.0)

def act_s7(w, d):
    rack = min(100.0, max(-50.0, w["rack_c"]))
    d["active_frac"] *= math.exp(-0.0005 * 2.0 ** ((rack - 1.0) / 10.0) * d["rack_hold_min"])
    w["freezer_c"] = min(45.0, max(-90.0, d["set_freezer_c"] - w["freezer_probe_off_c"]))

def check_s7(w, d, look):
    look("freezer door display, C", w["freezer_c"] + w["freezer_probe_off_c"], -86.0, -70.0)

def act_s8(w, d):
    freezing = min(10000.0, max(0.0, w["freeze_min"]))
    d["active_frac"] *= 0.98 - 0.25 * (1.0 - math.exp(-max(0.0, freezing - 2.0) / 20.0))
    cold = min(100.0, max(-120.0, w["freezer_c"]))
    d["active_frac"] *= math.exp(-min(700.0, 0.0005 * math.exp(0.06 * (cold + 80.0)) * d["storage_days"]))
    w["buffer_ml"] = d["set_buffer_ml"]
    w["well_ul"] = d["set_well_ul"]
    w["incubator_c"] = min(60.0, max(5.0, d["set_incubator_c"] - w["incubator_probe_off_c"]))

def check_s8(w, d, look):
    look("freezer monitoring logger over the storage period, C", w["freezer_c"] + w["logger_off_c"], -88.0, -65.0)
    look("incubator display, C", w["incubator_c"] + w["incubator_probe_off_c"], 36.0, 38.0)

def act_s9(w, d):
    thawed = min(100000.0, max(0.0, w["thaw_stand_min"]))
    d["active_frac"] *= math.exp(-0.001 * thawed)
    warm = min(150.0, max(-50.0, w["incubator_c"]))
    factor = 2.0 ** ((min(warm, 42.0) - 37.0) / 10.0)
    d["warm_factor"] = factor * math.exp(-0.3 * max(0.0, warm - 42.0))

def check_s9(w, d, look):
    look("incubator chart over the incubation, C", w["incubator_c"] + w["incubator_probe_off_c"], 36.0, 38.0)
    look("incubation time from plate reader time stamp, min", w["incub_min"], 27.0, 33.0, stops=False)
    minutes = min(100000.0, max(0.0, w["incub_min"]))
    progress = 1.0 - math.exp(-min(700.0, 0.03 * d["warm_factor"] * minutes))
    path = (min(1000.0, max(0.0, w["well_ul"])) + d["substrate_ul"]) / 200.0
    gain = min(10.0, max(0.0, 1.0 + w["reader_gain_err_frac"]))
    stray = min(1.0, max(0.0, w["stray_light_frac"]))
    vehicle = min(50.0, 0.04 + 0.1 * progress * path * gain)
    look("mean A450 of the vehicle wells", -math.log10(max(1e-4, (10.0 ** -vehicle + stray) / (1.0 + stray))), 0.04, 0.2)

def result(w, d, effect):
    aliquot = max(0.0, w["aliquot_ul"])
    bound = min(1.0, max(0.0, w["tube_bound_frac"]))
    active_ug = aliquot * d["final_mg_ml"] * (1.0 - bound) * d["active_frac"]
    working = active_ug / max(1e-6, max(0.0, w["buffer_ml"]) + aliquot / 1000.0)
    well = min(1000.0, max(0.0, w["well_ul"]))
    dose = working * well / (well + d["substrate_ul"])
    minutes = min(100000.0, max(0.0, w["incub_min"]))
    progress = 1.0 - math.exp(-min(700.0, 0.03 * d["warm_factor"] * minutes))
    path = (well + d["substrate_ul"]) / 200.0
    gain = min(10.0, max(0.0, 1.0 + w["reader_gain_err_frac"]))
    stray = min(1.0, max(0.0, w["stray_light_frac"]))
    background = 0.1 * progress
    colour = effect * 3.4 * progress * dose / (dose + 2.5)
    vehicle = min(50.0, 0.04 + background * path * gain)
    treated = min(50.0, 0.04 + (background + colour) * path * gain + max(0.0, w["treated_haze_abs"]))
    read_vehicle = -math.log10(max(1e-4, (10.0 ** -vehicle + stray) / (1.0 + stray)))
    read_treated = -math.log10(max(1e-4, (10.0 ** -treated + stray) / (1.0 + stray)))
    return read_treated - read_vehicle

FLAT = 0.4
