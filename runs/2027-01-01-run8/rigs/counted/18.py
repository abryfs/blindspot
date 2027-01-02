NAME = "Plate reader fluorescence kinetics run"
SUMMARY = "A 96-well plate reader follows the release of fluorescent AMC from a peptide substrate by a protease at 37 C, in wells with a test activator and in vehicle wells. Substrate is added by the on-board injector and the plate is read from above once a minute for 20 minutes. The result is the rate in treated wells minus the rate in vehicle wells, in nM AMC per minute, converted from counts with an AMC standard on the same plate."
STEPS = [
    {"id": "s1", "does": "Switch on the reader, let it run its self-test and heat the chamber to 37 C"},
    {"id": "s2", "does": "Adjust the assay buffer to pH 7.5 and dilute the substrate stock into it"},
    {"id": "s3", "does": "Thaw the enzyme, dilute it in assay buffer and hold it on ice"},
    {"id": "s4", "does": "Pipette enzyme, activator or vehicle, and AMC standard into the plate"},
    {"id": "s5", "does": "Load the plate in the reader and incubate for 15 minutes"},
    {"id": "s6", "does": "Let the reader set its gain on the standard well, then read the standard and blank wells"},
    {"id": "s7", "does": "Prime the injector, inject substrate into the wells and shake"},
    {"id": "s8", "does": "Read every minute for 20 minutes, fit the slopes and take treated minus vehicle"},
]

def start():
    w = {
        "block_c": 22.0,
        "block_sensor_off_c": 0.0,
        "lamp_rel": 1.0,
        "ref_diode_gain": 1.0,
        "ex_off_nm": 0.0,
        "dark_counts": 60.0,
        "ph_meter_off": 0.0,
        "buffer_ph": 7.9,
        "sub_stock_mM": 10.0,
        "sub_stock_ul": 0.0,
        "sub_buffer_ml": 0.0,
        "sub_free_amc_frac": 0.002,
        "enz_stock_nM": 1000.0,
        "enz_active_frac": 1.0,
        "enz_stock_ul": 0.0,
        "enz_buffer_ml": 0.0,
        "ice_c": 2.0,
        "ice_hold_min": 0.0,
        "enz_well_ul": 0.0,
        "cmpd_work_uM": 30.0,
        "cmpd_well_ul": 0.0,
        "carryover_frac": 0.0,
        "std_uM": 5.0,
        "std_well_ul": 0.0,
        "bench_c": 22.0,
        "well_c": 22.0,
        "preinc_min": 0.0,
        "evap_ul": 0.0,
        "plate_seat_mm": 0.0,
        "pmt_sens": 1.0,
        "focus_off_mm": 0.0,
        "plastic_glow_uM": 0.02,
        "inj_cal": 1.0,
        "inj_air_ul": 0.0,
        "inj_ul": 0.0,
        "sub_line_c": 24.0,
        "shake_s": 0.0,
        "bleach_per_read": 0.0005,
        "light_leak_counts": 0.0,
        "bubble_frac": 0.0,
    }
    d = {
        "set_c": 37.0,
        "dark_stored": 0.0,
        "set_ph": 7.5,
        "set_sub_stock_ul": 50.0,
        "set_sub_buffer_ml": 5.0,
        "set_enz_stock_ul": 12.0,
        "set_enz_buffer_ml": 4.0,
        "set_ice_min": 20.0,
        "set_well_ul": 50.0,
        "set_std_ul": 150.0,
        "set_preinc_min": 15.0,
        "gain_target": 45000.0,
        "gain": 1.0,
        "std_entered_uM": 5.0,
        "std_signal": 0.0,
        "blank_signal": 0.0,
        "set_inj_ul": 50.0,
        "set_shake_s": 5.0,
        "enz_kept": 1.0,
        "bound_frac": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["block_c", "block_sensor_off_c", "lamp_rel", "ref_diode_gain", "ex_off_nm", "dark_counts"],
    "s2": ["ph_meter_off", "buffer_ph", "sub_stock_mM", "sub_stock_ul", "sub_buffer_ml", "sub_free_amc_frac"],
    "s3": ["enz_stock_nM", "enz_active_frac", "enz_stock_ul", "enz_buffer_ml", "ice_c", "ice_hold_min"],
    "s4": ["enz_well_ul", "cmpd_work_uM", "cmpd_well_ul", "carryover_frac", "std_uM", "std_well_ul"],
    "s5": ["bench_c", "well_c", "preinc_min", "evap_ul", "plate_seat_mm"],
    "s6": ["pmt_sens", "focus_off_mm", "plastic_glow_uM"],
    "s7": ["inj_cal", "inj_air_ul", "inj_ul", "sub_line_c", "shake_s"],
    "s8": ["bleach_per_read", "light_leak_counts", "bubble_frac"],
}

TYPICAL = {
    "block_c": 0.3,
    "block_sensor_off_c": 0.3,
    "lamp_rel": 0.03,
    "ref_diode_gain": 0.02,
    "ex_off_nm": 1.0,
    "dark_counts": 10.0,
    "ph_meter_off": 0.03,
    "buffer_ph": 0.05,
    "sub_stock_mM": 0.5,
    "sub_stock_ul": 1.0,
    "sub_buffer_ml": 0.05,
    "sub_free_amc_frac": 0.001,
    "enz_stock_nM": 50.0,
    "enz_active_frac": 0.05,
    "enz_stock_ul": 0.3,
    "enz_buffer_ml": 0.04,
    "ice_c": 1.0,
    "ice_hold_min": 5.0,
    "enz_well_ul": 1.0,
    "cmpd_work_uM": 1.5,
    "cmpd_well_ul": 1.0,
    "carryover_frac": 0.002,
    "std_uM": 0.15,
    "std_well_ul": 2.0,
    "bench_c": 1.5,
    "well_c": 0.5,
    "preinc_min": 1.0,
    "evap_ul": 1.0,
    "plate_seat_mm": 0.2,
    "pmt_sens": 0.02,
    "focus_off_mm": 0.3,
    "plastic_glow_uM": 0.01,
    "inj_cal": 0.02,
    "inj_air_ul": 1.0,
    "inj_ul": 1.0,
    "sub_line_c": 1.5,
    "shake_s": 0.5,
    "bleach_per_read": 0.0005,
    "light_leak_counts": 20.0,
    "bubble_frac": 0.03,
}

DRIFTS = [
    "block_c", "block_sensor_off_c", "lamp_rel", "ref_diode_gain", "dark_counts",
    "sub_free_amc_frac", "enz_active_frac", "ice_c", "well_c", "evap_ul",
    "plate_seat_mm", "pmt_sens", "focus_off_mm", "sub_line_c",
    "light_leak_counts", "bubble_frac",
]

def act_s1(w, d):
    w["block_c"] = d["set_c"] - w["block_sensor_off_c"]
    d["dark_stored"] = w["dark_counts"]

def check_s1(w, d, look):
    look("chamber temperature on the reader display, C", w["block_c"] + w["block_sensor_off_c"], 36.5, 37.5)
    look("lamp reference diode in the self-test, percent of nominal", 100.0 * w["lamp_rel"] * w["ref_diode_gain"], 70.0, 130.0)
    look("lamp line position in the wavelength self-test, nm from nominal", w["ex_off_nm"], -3.0, 3.0)
    look("dark counts with the shutter closed", w["dark_counts"], 0.0, 200.0)

def act_s2(w, d):
    w["buffer_ph"] = d["set_ph"] - w["ph_meter_off"]
    w["sub_stock_ul"] = d["set_sub_stock_ul"]
    w["sub_buffer_ml"] = d["set_sub_buffer_ml"]

def check_s2(w, d, look):
    look("pH meter in the pH 7.00 standard", 7.0 + w["ph_meter_off"], 6.9, 7.1)
    look("assay buffer on the pH meter", w["buffer_ph"] + w["ph_meter_off"], 7.4, 7.6)
    look("substrate tube level against the graduations, ml", w["sub_buffer_ml"] + w["sub_stock_ul"] / 1000.0, 4.5, 5.5)

def act_s3(w, d):
    w["enz_stock_ul"] = d["set_enz_stock_ul"]
    w["enz_buffer_ml"] = d["set_enz_buffer_ml"]
    w["ice_hold_min"] = d["set_ice_min"]

def check_s3(w, d, look):
    look("enzyme tube level against the graduations, ml", w["enz_buffer_ml"] + w["enz_stock_ul"] / 1000.0, 3.6, 4.4)
    look("thermometer in the ice bucket, C", w["ice_c"], -1.0, 6.0, stops=False)

def act_s4(w, d):
    warm = max(-50.0, min(60.0, w["ice_c"] - 4.0))
    loss_rate = 0.0002 * math.exp(0.11 * warm)
    d["enz_kept"] = math.exp(-loss_rate * max(0.0, w["ice_hold_min"]))
    w["enz_well_ul"] = d["set_well_ul"]
    w["cmpd_well_ul"] = d["set_well_ul"]
    w["std_well_ul"] = d["set_std_ul"]

def check_s4(w, d, look):
    look("sample well level judged by eye, ul", w["enz_well_ul"] + w["cmpd_well_ul"], 80.0, 120.0)
    look("standard well level judged by eye, ul", w["std_well_ul"], 120.0, 180.0)

def act_s5(w, d):
    w["preinc_min"] = d["set_preinc_min"]
    left = math.exp(-max(0.0, w["preinc_min"]) / 3.5)
    w["well_c"] = w["block_c"] + (w["bench_c"] - w["block_c"]) * left
    w["evap_ul"] = w["evap_ul"] + 0.05 * max(0.0, w["preinc_min"])

def check_s5(w, d, look):
    look("chamber temperature on the display at the end of incubation, C", w["block_c"] + w["block_sensor_off_c"], 36.5, 37.5)
    look("incubation time on the run log, min", w["preinc_min"], 13.0, 20.0)

def act_s6(w, d):
    ex = w["ex_off_nm"] / 15.0
    focus = w["focus_off_mm"] / 4.0
    seat = w["plate_seat_mm"] / 2.5
    optics = max(0.0, w["pmt_sens"]) * max(0.0, w["lamp_rel"]) * math.exp(-ex * ex - focus * focus - seat * seat)
    std_glow = max(0.0, w["std_uM"]) * max(0.0, w["std_well_ul"]) / 150.0 + max(0.0, w["plastic_glow_uM"])
    blank_glow = max(0.0, w["plastic_glow_uM"])
    d["gain"] = max(0.5, min(100.0, d["gain_target"] / max(1.0, 1000.0 * optics * std_glow)))
    base = w["dark_counts"] + w["light_leak_counts"]
    std_raw = max(0.0, min(65535.0, base + 1000.0 * d["gain"] * optics * std_glow))
    blank_raw = max(0.0, min(65535.0, base + 1000.0 * d["gain"] * optics * blank_glow))
    ref = max(0.01, w["lamp_rel"] * w["ref_diode_gain"])
    d["std_signal"] = (std_raw - d["dark_stored"]) / ref
    d["blank_signal"] = (blank_raw - d["dark_stored"]) / ref

def check_s6(w, d, look):
    look("gain chosen by the reader", d["gain"], 4.0, 20.0)
    look("standard well, lamp-corrected counts", d["std_signal"], 30000.0, 62000.0)
    look("blank well, lamp-corrected counts", d["blank_signal"], -100.0, 2000.0)

def act_s7(w, d):
    minutes = max(0.0, w["preinc_min"])
    d["bound_frac"] = 1.0 - math.exp(-minutes / 3.0)
    hot = max(-60.0, min(60.0, w["well_c"] - 37.0))
    d["enz_kept"] = d["enz_kept"] * math.exp(-0.002 * math.exp(0.25 * hot) * minutes)
    w["inj_ul"] = max(0.0, d["set_inj_ul"] * w["inj_cal"] - max(0.0, w["inj_air_ul"]))
    w["shake_s"] = d["set_shake_s"]
    held = max(0.0, w["enz_well_ul"]) + max(0.0, w["cmpd_well_ul"])
    w["well_c"] = (held * w["well_c"] + w["inj_ul"] * w["sub_line_c"]) / max(1.0, held + w["inj_ul"])

def check_s7(w, d, look):
    look("injector test shots on the balance before the run, mg per shot", d["set_inj_ul"] * w["inj_cal"], 47.0, 53.0)
    look("shake time on the run log, s", w["shake_s"], 3.0, 10.0, stops=False)

def act_s8(w, d):
    w["light_leak_counts"] = max(0.0, w["light_leak_counts"])
    w["bubble_frac"] = max(0.0, min(1.0, w["bubble_frac"]))

def check_s8(w, d, look):
    vol = max(1.0, max(0.0, w["enz_well_ul"]) + max(0.0, w["cmpd_well_ul"]) + max(0.0, w["inj_ul"]) - w["evap_ul"])
    sub_ul = max(0.0, w["sub_stock_ul"])
    sub_work = 1000.0 * max(0.0, w["sub_stock_mM"]) * sub_ul / max(1.0, sub_ul + 1000.0 * max(0.0, w["sub_buffer_ml"]))
    sub_total = sub_work * max(0.0, w["inj_ul"]) / vol
    free = max(0.0, min(1.0, w["sub_free_amc_frac"]))
    mixed = 1.0 - math.exp(-max(0.0, w["shake_s"]))
    enz_ul = max(0.0, w["enz_stock_ul"])
    enz_work = max(0.0, w["enz_stock_nM"]) * enz_ul / max(1.0, enz_ul + 1000.0 * max(0.0, w["enz_buffer_ml"]))
    enz = enz_work * max(0.0, w["enz_well_ul"]) / vol * max(0.0, w["enz_active_frac"]) * d["enz_kept"]
    acid = w["buffer_ph"] - 7.5
    speed = 0.065 * enz * math.exp(-acid * acid)
    ex = w["ex_off_nm"] / 15.0
    focus = w["focus_off_mm"] / 4.0
    seat = w["plate_seat_mm"] / 2.5
    optics = max(0.0, w["pmt_sens"]) * max(0.0, w["lamp_rel"]) * math.exp(-ex * ex - focus * focus - seat * seat)
    ref = max(0.01, w["lamp_rel"] * w["ref_diode_gain"])
    bleach = max(0.0, min(1.0, w["bleach_per_read"]))
    left = sub_total * (1.0 - free) * mixed
    glow = sub_total * free
    top = 0.0
    total = 0.0
    raw = 0.0
    for t in range(1, 21):
        temp = w["block_c"] + (w["well_c"] - w["block_c"]) * math.exp(-(t - 0.5) / 3.5)
        temp = max(-50.0, min(150.0, temp))
        heat = 2.0 ** ((temp - 37.0) / 10.0) / (1.0 + math.exp((temp - 50.0) / 2.0))
        made = min(left, speed * heat * left / (left + 20.0))
        left = left - made
        glow = glow * (1.0 - bleach) + made
        raw = w["dark_counts"] + w["light_leak_counts"] + 1000.0 * d["gain"] * optics * (glow * vol / 150.0 + max(0.0, w["plastic_glow_uM"]))
        raw = max(0.0, min(65535.0, raw))
        if t >= 3:
            top = top + (t - 11.5) * (raw - d["dark_stored"]) / ref
            total = total + (t - 11.5) * (t - 11.5)
    per_uM = max(1.0, (d["std_signal"] - d["blank_signal"]) / d["std_entered_uM"])
    look("chamber temperature on the display during the read, C", w["block_c"] + w["block_sensor_off_c"], 36.5, 37.5)
    look("vehicle wells, raw counts at the last read", raw, 500.0, 60000.0)
    look("vehicle well rate against past runs, nM per min", 1000.0 * top / total / per_uM, 20.0, 55.0)
    look("lamp reference diode during the read, percent of nominal", 100.0 * w["lamp_rel"] * w["ref_diode_gain"], 70.0, 130.0, stops=False)

def result(w, d, effect):
    vol = max(1.0, max(0.0, w["enz_well_ul"]) + max(0.0, w["cmpd_well_ul"]) + max(0.0, w["inj_ul"]) - w["evap_ul"])
    sub_ul = max(0.0, w["sub_stock_ul"])
    sub_work = 1000.0 * max(0.0, w["sub_stock_mM"]) * sub_ul / max(1.0, sub_ul + 1000.0 * max(0.0, w["sub_buffer_ml"]))
    sub_total = sub_work * max(0.0, w["inj_ul"]) / vol
    free = max(0.0, min(1.0, w["sub_free_amc_frac"]))
    mixed = 1.0 - math.exp(-max(0.0, w["shake_s"]))
    enz_ul = max(0.0, w["enz_stock_ul"])
    enz_work = max(0.0, w["enz_stock_nM"]) * enz_ul / max(1.0, enz_ul + 1000.0 * max(0.0, w["enz_buffer_ml"]))
    enz = enz_work * max(0.0, w["enz_well_ul"]) / vol * max(0.0, w["enz_active_frac"]) * d["enz_kept"]
    acid = w["buffer_ph"] - 7.5
    speed = 0.065 * enz * math.exp(-acid * acid)
    ex = w["ex_off_nm"] / 15.0
    focus = w["focus_off_mm"] / 4.0
    seat = w["plate_seat_mm"] / 2.5
    optics = max(0.0, w["pmt_sens"]) * max(0.0, w["lamp_rel"]) * math.exp(-ex * ex - focus * focus - seat * seat)
    ref = max(0.01, w["lamp_rel"] * w["ref_diode_gain"])
    bleach = max(0.0, min(1.0, w["bleach_per_read"]))
    bubble = max(0.0, min(1.0, w["bubble_frac"]))
    cmpd = max(0.0, w["cmpd_work_uM"]) * max(0.0, w["cmpd_well_ul"]) / vol
    carried = cmpd * max(0.0, min(1.0, w["carryover_frac"]))
    per_uM = max(1.0, (d["std_signal"] - d["blank_signal"]) / d["std_entered_uM"])
    rates = []
    for dose, seen in ((cmpd, 1.0 - bubble), (carried, 1.0)):
        boost = 1.0 + 2.0 * effect * d["bound_frac"] * dose / (dose + 1.0)
        left = sub_total * (1.0 - free) * mixed
        glow = sub_total * free
        top = 0.0
        total = 0.0
        for t in range(1, 21):
            temp = w["block_c"] + (w["well_c"] - w["block_c"]) * math.exp(-(t - 0.5) / 3.5)
            temp = max(-50.0, min(150.0, temp))
            heat = 2.0 ** ((temp - 37.0) / 10.0) / (1.0 + math.exp((temp - 50.0) / 2.0))
            made = min(left, speed * boost * heat * left / (left + 20.0))
            left = left - made
            glow = glow * (1.0 - bleach) + made
            raw = w["dark_counts"] + w["light_leak_counts"] + 1000.0 * d["gain"] * optics * seen * (glow * vol / 150.0 + max(0.0, w["plastic_glow_uM"]))
            raw = max(0.0, min(65535.0, raw))
            if t >= 3:
                top = top + (t - 11.5) * (raw - d["dark_stored"]) / ref
                total = total + (t - 11.5) * (t - 11.5)
        rates.append(1000.0 * top / total / per_uM)
    return rates[0] - rates[1]

FLAT = 35.0
