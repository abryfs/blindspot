NAME = "ELISA plate washer and dispenser run"
SUMMARY = "A 96-well ELISA plate is carried through sample capture, washing, enzyme conjugate, washing, substrate and stop, using an automatic plate washer and a peristaltic reagent dispenser. A plate reader measures absorbance at 450 nm. The result is the mean absorbance of the treated sample wells minus that of the untreated sample wells."
STEPS = [
    {"id": "s1", "does": "Make up wash buffer, start the vacuum pump, prime washer and dispenser, and weigh a test plate filled by the dispenser"},
    {"id": "s2", "does": "Pipette treated, untreated and control samples into the coated plate and incubate at 37 C for one hour"},
    {"id": "s3", "does": "Wash the plate three times on the plate washer to remove unbound sample"},
    {"id": "s4", "does": "Dispense 100 ul of enzyme conjugate per well and incubate at 37 C"},
    {"id": "s5", "does": "Wash the plate three times on the plate washer to remove unbound conjugate"},
    {"id": "s6", "does": "Flush the dispenser line and dispense 100 ul of TMB substrate per well"},
    {"id": "s7", "does": "Let the colour develop for 15 minutes at room temperature, then dispense 50 ul of stop solution per well"},
    {"id": "s8", "does": "Read absorbance at 450 nm and take treated wells minus untreated wells"}
]

def start():
    w = {
        "buffer_strength": 1.0,
        "buffer_ml": 1000.0,
        "vac_leak_mbar": 0.0,
        "vacuum_mbar": 0.0,
        "vac_gauge_off_mbar": 0.0,
        "tube_ul_per_step": 0.5,
        "line_air_ul": 0.0,
        "balance_gain": 1.0,
        "pipette_gain": 1.0,
        "sample_ul": 0.0,
        "sample_degraded_frac": 0.0,
        "wells_swapped_frac": 0.0,
        "coat_active": 1.0,
        "incub_sensor_off_c": 0.0,
        "incub_c": 22.0,
        "capture_c": 22.0,
        "wash_pump_gain": 1.0,
        "wash_nozzle_open": 1.0,
        "asp_height_off_mm": 0.0,
        "asp_tilt_mm": 0.0,
        "asp_clog_frac": 0.0,
        "wash1_ul": 0.0,
        "resid1_ul": 0.0,
        "conj_strength": 1.0,
        "conj_ul": 0.0,
        "conj_c": 22.0,
        "wash2_ul": 0.0,
        "resid2_ul": 0.0,
        "line_conj_left_frac": 0.0,
        "tmb_strength": 1.0,
        "tmb_ul": 0.0,
        "room_c": 22.0,
        "stop_late_min": 0.0,
        "develop_min": 0.0,
        "develop_c": 22.0,
        "stop_ul": 0.0,
        "lamp_counts": 40000.0,
        "dark_shift_counts": 0.0,
        "filter_off_nm": 0.0,
        "plate_shift_mm": 0.0
    }
    d = {
        "pump_vac_mbar": 600.0,
        "washer_prime_ml": 200.0,
        "cal_ul_per_step": 0.5,
        "test_ul": 100.0,
        "sample_set_ul": 100.0,
        "incub_set_c": 37.0,
        "wash_set_ul": 300.0,
        "wash_cycles": 3.0,
        "cycles_done": 0.0,
        "asp_height_mm": 0.5,
        "conj_set_ul": 100.0,
        "conj_log_ul": 0.0,
        "flush_ml": 15.0,
        "tmb_set_ul": 100.0,
        "tmb_log_ul": 0.0,
        "develop_set_min": 15.0,
        "stop_set_ul": 50.0,
        "i0_counts": 40000.0,
        "blank_od": 0.0,
        "positive_od": 0.0
    }
    return w, d

OWNS = {
    "s1": ["buffer_strength", "buffer_ml", "vac_leak_mbar", "vacuum_mbar", "vac_gauge_off_mbar", "tube_ul_per_step", "line_air_ul", "balance_gain"],
    "s2": ["pipette_gain", "sample_ul", "sample_degraded_frac", "wells_swapped_frac", "coat_active", "incub_sensor_off_c", "incub_c", "capture_c"],
    "s3": ["wash_pump_gain", "wash_nozzle_open", "asp_height_off_mm", "asp_tilt_mm", "asp_clog_frac", "wash1_ul", "resid1_ul"],
    "s4": ["conj_strength", "conj_ul", "conj_c"],
    "s5": ["wash2_ul", "resid2_ul"],
    "s6": ["line_conj_left_frac", "tmb_strength", "tmb_ul", "room_c"],
    "s7": ["stop_late_min", "develop_min", "develop_c", "stop_ul"],
    "s8": ["lamp_counts", "dark_shift_counts", "filter_off_nm", "plate_shift_mm"]
}

TYPICAL = {
    "buffer_strength": 0.05,
    "buffer_ml": 50.0,
    "vac_leak_mbar": 15.0,
    "vacuum_mbar": 15.0,
    "vac_gauge_off_mbar": 10.0,
    "tube_ul_per_step": 0.01,
    "line_air_ul": 50.0,
    "balance_gain": 0.001,
    "pipette_gain": 0.02,
    "sample_ul": 2.0,
    "sample_degraded_frac": 0.03,
    "wells_swapped_frac": 0.01,
    "coat_active": 0.04,
    "incub_sensor_off_c": 0.4,
    "incub_c": 0.4,
    "capture_c": 0.5,
    "wash_pump_gain": 0.03,
    "wash_nozzle_open": 0.02,
    "asp_height_off_mm": 0.08,
    "asp_tilt_mm": 0.05,
    "asp_clog_frac": 0.01,
    "wash1_ul": 10.0,
    "resid1_ul": 1.5,
    "conj_strength": 0.05,
    "conj_ul": 2.0,
    "conj_c": 0.5,
    "wash2_ul": 10.0,
    "resid2_ul": 1.5,
    "line_conj_left_frac": 0.00001,
    "tmb_strength": 0.03,
    "tmb_ul": 2.0,
    "room_c": 1.0,
    "stop_late_min": 0.3,
    "develop_min": 0.3,
    "develop_c": 1.0,
    "stop_ul": 1.5,
    "lamp_counts": 1000.0,
    "dark_shift_counts": 5.0,
    "filter_off_nm": 1.5,
    "plate_shift_mm": 0.2
}

DRIFTS = [
    "buffer_ml",
    "vac_leak_mbar",
    "vacuum_mbar",
    "vac_gauge_off_mbar",
    "tube_ul_per_step",
    "line_air_ul",
    "incub_sensor_off_c",
    "incub_c",
    "wash_pump_gain",
    "wash_nozzle_open",
    "asp_height_off_mm",
    "asp_clog_frac",
    "room_c",
    "lamp_counts",
    "dark_shift_counts"
]

def act_s1(w, d):
    w["buffer_ml"] = max(0.0, w["buffer_ml"] - d["washer_prime_ml"])
    w["vacuum_mbar"] = max(0.0, d["pump_vac_mbar"] - w["vac_leak_mbar"])

def check_s1(w, d, look):
    look("washer vacuum sensor at the waste bottle, mbar below atmosphere", w["vacuum_mbar"] + w["vac_gauge_off_mbar"], 450.0, 750.0)
    look("wash buffer level against the bottle marks, ml", w["buffer_ml"], 400.0, 2000.0)
    steps = d["test_ul"] / d["cal_ul_per_step"]
    per_well = max(0.0, steps * w["tube_ul_per_step"] - w["line_air_ul"] / 96.0)
    look("balance, weight gained by test plate after 96 x 100 ul of water, g", 96.0 * per_well * 0.001 * w["balance_gain"], 9.12, 10.08)

def act_s2(w, d):
    w["sample_ul"] = max(0.0, d["sample_set_ul"] * w["pipette_gain"])
    w["incub_c"] = d["incub_set_c"] + w["incub_sensor_off_c"]
    w["capture_c"] = w["incub_c"]

def check_s2(w, d, look):
    look("sample level across the wells judged by eye, ul", w["sample_ul"], 70.0, 130.0)
    look("incubator display during sample capture, C", w["incub_c"] - w["incub_sensor_off_c"], 36.0, 38.0)

def act_s3(w, d):
    flow = max(0.0, d["wash_set_ul"] * w["wash_pump_gain"] * w["wash_nozzle_open"])
    need = 96.0 * flow * d["wash_cycles"] / 1000.0
    usable = max(0.0, w["buffer_ml"] - 50.0)
    part = min(1.0, usable / need) if need > 0.0 else 0.0
    w["wash1_ul"] = min(350.0, flow * part)
    w["buffer_ml"] = max(0.0, w["buffer_ml"] - need * part)
    clear = d["asp_height_mm"] + w["asp_height_off_mm"]
    left = 3.0 + 32.0 * max(0.0, clear - 0.5)
    left += 300.0 * max(0.0, (400.0 - w["vacuum_mbar"]) / 400.0)
    left += 300.0 * max(0.0, w["asp_clog_frac"])
    w["resid1_ul"] = min(350.0, left)
    scrape = min(1.0, max(0.0, (0.2 - clear) / 0.5))
    w["coat_active"] = w["coat_active"] * (1.0 - 0.4 * scrape)
    d["cycles_done"] = d["wash_cycles"]

def check_s3(w, d, look):
    look("washer vacuum sensor during first wash, mbar below atmosphere", w["vacuum_mbar"] + w["vac_gauge_off_mbar"], 450.0, 750.0)
    look("washer log, cycles commanded in first wash", d["cycles_done"], 3.0, 3.0, stops=False)

def act_s4(w, d):
    steps = d["conj_set_ul"] / d["cal_ul_per_step"]
    w["conj_ul"] = max(0.0, steps * w["tube_ul_per_step"] - w["line_air_ul"] / 96.0)
    d["conj_log_ul"] = steps * d["cal_ul_per_step"]
    w["conj_c"] = w["incub_c"]

def check_s4(w, d, look):
    look("dispenser log, conjugate volume from pump steps, ul per well", d["conj_log_ul"], 95.0, 105.0, stops=False)
    look("incubator display during conjugate incubation, C", w["incub_c"] - w["incub_sensor_off_c"], 36.0, 38.0)

def act_s5(w, d):
    flow = max(0.0, d["wash_set_ul"] * w["wash_pump_gain"] * w["wash_nozzle_open"])
    need = 96.0 * flow * d["wash_cycles"] / 1000.0
    usable = max(0.0, w["buffer_ml"] - 50.0)
    part = min(1.0, usable / need) if need > 0.0 else 0.0
    w["wash2_ul"] = min(350.0, flow * part)
    w["buffer_ml"] = max(0.0, w["buffer_ml"] - need * part)
    clear = d["asp_height_mm"] + w["asp_height_off_mm"]
    left = 3.0 + 32.0 * max(0.0, clear - 0.5)
    left += 300.0 * max(0.0, (400.0 - w["vacuum_mbar"]) / 400.0)
    left += 300.0 * max(0.0, w["asp_clog_frac"])
    w["resid2_ul"] = min(350.0, left)
    scrape = min(1.0, max(0.0, (0.2 - clear) / 0.5))
    w["coat_active"] = w["coat_active"] * (1.0 - 0.4 * scrape)
    d["cycles_done"] = d["wash_cycles"]

def check_s5(w, d, look):
    look("washer vacuum sensor during second wash, mbar below atmosphere", w["vacuum_mbar"] + w["vac_gauge_off_mbar"], 450.0, 750.0)
    look("washer log, cycles commanded in second wash", d["cycles_done"], 3.0, 3.0, stops=False)
    look("liquid left in the wells judged by eye, ul", w["resid2_ul"], 0.0, 30.0)

def act_s6(w, d):
    w["line_conj_left_frac"] = w["line_conj_left_frac"] + math.exp(-d["flush_ml"] / 0.8)
    steps = d["tmb_set_ul"] / d["cal_ul_per_step"]
    w["tmb_ul"] = max(0.0, steps * w["tube_ul_per_step"] - w["line_air_ul"] / 96.0)
    d["tmb_log_ul"] = steps * d["cal_ul_per_step"]

def check_s6(w, d, look):
    look("blue colour of TMB in the tubing judged by eye, approximate OD", 150.0 * w["line_conj_left_frac"], 0.0, 0.2)
    look("dispenser log, TMB volume from pump steps, ul per well", d["tmb_log_ul"], 95.0, 105.0, stops=False)
    look("wall thermometer, C", w["room_c"], 18.0, 26.0, stops=False)

def act_s7(w, d):
    w["develop_min"] = max(0.0, d["develop_set_min"] + w["stop_late_min"])
    w["develop_c"] = w["room_c"]
    steps = d["stop_set_ul"] / d["cal_ul_per_step"]
    w["stop_ul"] = max(0.0, steps * w["tube_ul_per_step"] - w["line_air_ul"] / 96.0)

def check_s7(w, d, look):
    look("bench timer when stop solution went on, min", w["develop_min"], 13.0, 17.0)
    look("share of blue colour turned yellow judged by eye", min(1.0, max(0.0, w["stop_ul"] / 40.0)), 0.7, 1.0)

def act_s8(w, d):
    d["i0_counts"] = max(1.0, w["lamp_counts"])

def check_s8(w, d, look):
    look("reader self-test, lamp signal through empty light path, counts", w["lamp_counts"] + w["dark_shift_counts"], 20000.0, 60000.0)
    look("blank wells, OD 450", d["blank_od"], 0.0, 0.3)
    look("positive control wells, OD 450", d["positive_od"], 1.2, 3.0)

def result(w, d, effect):
    base = 40.0
    raised = base + 160.0 * effect
    swap = min(1.0, max(0.0, w["wells_swapped_frac"]))
    keep = min(1.0, max(0.0, 1.0 - w["sample_degraded_frac"]))
    treated_conc = ((1.0 - swap) * raised + swap * base) * keep
    control_conc = ((1.0 - swap) * base + swap * raised) * keep
    sample = max(0.0, w["sample_ul"])
    conj = max(0.0, w["conj_ul"])
    tmb = max(0.0, w["tmb_ul"])
    cycles = d["wash_cycles"]
    capture_heat = math.exp(-((w["capture_c"] - 37.0) / 20.0) ** 2)
    conj_heat = math.exp(-((w["conj_c"] - 37.0) / 20.0) ** 2)
    strength = max(0.0, w["buffer_strength"])
    stripped = min(1.0, 0.2 * max(0.0, strength - 2.0))

    def well(conc, side):
        r1 = min(350.0, max(1.0, w["resid1_ul"] + side * 16.0 * w["asp_tilt_mm"]))
        r2 = min(350.0, max(1.0, w["resid2_ul"] + side * 16.0 * w["asp_tilt_mm"]))
        carry1 = min(1.0, r1 / max(1.0, sample)) * (r1 / (r1 + max(0.0, w["wash1_ul"]))) ** cycles
        carry2 = min(1.0, r2 / max(1.0, conj)) * (r2 / (r2 + max(0.0, w["wash2_ul"]))) ** cycles
        captured = conc / (conc + 500.0) * min(1.3, sample / 100.0)
        captured = captured * max(0.0, w["coat_active"]) * capture_heat * (1.0 - stripped)
        dose = max(0.0, w["conj_strength"]) * (conj / 100.0) * conj / (conj + r1)
        labelled = captured * 1.3 * dose / (dose + 0.3) * conj_heat
        labelled = labelled / (1.0 + carry1 * conc / 20.0)
        sticking = dose * (0.02 + 0.3 * max(0.0, 1.0 - strength) ** 2)
        enzyme = labelled + sticking + 200.0 * carry2 * dose + 200.0 * max(0.0, w["line_conj_left_frac"])
        rate = 2.0 ** min(3.0, max(-5.0, (w["develop_c"] - 22.0) / 10.0))
        substrate = max(0.0, w["tmb_strength"])
        turnover = 2.1 * enzyme * substrate * rate * max(0.0, w["develop_min"]) / 15.0 * 100.0 / max(1.0, tmb)
        colour = 3.5 * tmb / 100.0 * substrate * (1.0 - math.exp(-turnover))
        yellow = 0.3 + 0.7 * min(1.0, max(0.0, w["stop_ul"] / 40.0))
        band = math.exp(-(w["filter_off_nm"] / 35.0) ** 2)
        true_od = 0.04 + colour * yellow * band
        missed = min(1.0, max(0.0, (abs(w["plate_shift_mm"]) - 1.5) / 3.0))
        passed = (1.0 - missed) * 10.0 ** (-true_od) + missed * 0.3 + 0.0003
        counts = max(1.0, max(0.0, w["lamp_counts"]) * passed + w["dark_shift_counts"])
        return -math.log10(counts / max(1.0, d["i0_counts"]))

    d["blank_od"] = well(0.0, -1.0)
    d["positive_od"] = well(400.0, -1.0)
    return well(treated_conc, 1.0) - well(control_conc, -1.0)

FLAT = 0.4
