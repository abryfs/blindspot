NAME = "Bead mill yeast lysis with BCA protein readout"
SUMMARY = "A wet yeast pellet is shaken with glass beads in cold buffer in a benchtop bead mill, then the lysate is cleared by centrifugation. The supernatant is diluted and its protein is measured by BCA assay against a BSA standard. The result is the soluble protein released, in mg per g of wet cells."
STEPS = [
    {"id": "s1", "does": "Weigh 100 mg of wet yeast pellet into a tared 2 ml screw-cap tube"},
    {"id": "s2", "does": "Add 500 ul of cold lysis buffer and stand the tube in the ice bucket"},
    {"id": "s3", "does": "Add one scoop of 0.5 mm glass beads and weigh the filled tube contents"},
    {"id": "s4", "does": "Cap the tube, clamp it in the mill holder and close the lid"},
    {"id": "s5", "does": "Run four 30 s bursts at 6.0 m/s with 120 s rests on ice between them"},
    {"id": "s6", "does": "Clear the lysate at 14000 g for 10 min at 4 C"},
    {"id": "s7", "does": "Dilute the supernatant 1 in 20 and pipette it and the BSA standard into a plate with BCA reagent"},
    {"id": "s8", "does": "Incubate the plate at 37 C for 30 min"},
    {"id": "s9", "does": "Read absorbance at 562 nm and calculate protein released per g of wet cells"},
]


def start():
    w = {
        "pellet_mg": 0.0,
        "balance_zero_mg": 0.0,
        "balance_gain": 1.0,
        "pellet_medium_frac": 0.1,
        "buffer_ul": 0.0,
        "p1000_gain": 1.0,
        "bath_c": 1.0,
        "lysate_c": 20.0,
        "dtt_mm": 0.0,
        "bead_mg": 0.0,
        "scoop_fill_frac": 1.0,
        "bead_diam_mm": 0.5,
        "clamp_play_mm": 0.0,
        "cap_leak_frac": 0.0,
        "lid_gap_mm": 0.0,
        "mill_tacho_gain": 1.0,
        "belt_slip_frac": 0.0,
        "ramp_s": 3.0,
        "rest_short_s": 0.0,
        "ir_off_c": 0.0,
        "room_c": 22.0,
        "spin_tacho_gain": 1.0,
        "spin_short_s": 0.0,
        "rotor_lag_c": 0.0,
        "chamber_off_c": 0.0,
        "chamber_rise_c": 0.0,
        "sample_ul": 0.0,
        "p20_gain": 1.0,
        "diluent_ul": 0.0,
        "pellet_carry_frac": 0.0,
        "std_strength_frac": 1.0,
        "well_fill_frac": 1.0,
        "incubator_off_c": 0.0,
        "incubator_rise_c": 0.0,
        "incubate_short_min": 0.0,
        "edge_cool_c": 0.0,
        "reader_stray_frac": 0.0,
        "wavelength_off_nm": 0.0,
        "well_smudge_abs": 0.0,
    }
    d = {
        "target_pellet_mg": 100.0,
        "weighed_mg": 0.0,
        "check_weight_mg": 200.0,
        "set_buffer_ul": 500.0,
        "scoop_nominal_mg": 850.0,
        "set_speed_ms": 6.0,
        "set_burst_s": 30.0,
        "set_rest_s": 120.0,
        "set_cycles": 4.0,
        "mill_display_ms": 0.0,
        "mill_run_s": 0.0,
        "broken_frac": 0.0,
        "soluble_frac": 1.0,
        "set_rcf": 14000.0,
        "set_spin_s": 600.0,
        "set_spin_c": 4.0,
        "spin_display_rcf": 0.0,
        "cleared_frac": 0.0,
        "set_sample_ul": 10.0,
        "set_diluent_ul": 190.0,
        "dilution_entered": 20.0,
        "set_incubator_c": 37.0,
        "set_incubate_min": 30.0,
        "colour_std": 0.0,
        "colour_sample": 0.0,
        "std_label_mg_ml": 1.0,
        "blank_abs": 0.0,
        "std_abs": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["pellet_mg", "balance_zero_mg", "balance_gain", "pellet_medium_frac"],
    "s2": ["buffer_ul", "p1000_gain", "bath_c", "lysate_c", "dtt_mm"],
    "s3": ["bead_mg", "scoop_fill_frac", "bead_diam_mm"],
    "s4": ["clamp_play_mm", "cap_leak_frac", "lid_gap_mm"],
    "s5": ["mill_tacho_gain", "belt_slip_frac", "ramp_s", "rest_short_s", "ir_off_c", "room_c"],
    "s6": ["spin_tacho_gain", "spin_short_s", "rotor_lag_c", "chamber_off_c", "chamber_rise_c"],
    "s7": ["sample_ul", "p20_gain", "diluent_ul", "pellet_carry_frac", "std_strength_frac", "well_fill_frac"],
    "s8": ["incubator_off_c", "incubator_rise_c", "incubate_short_min", "edge_cool_c"],
    "s9": ["reader_stray_frac", "wavelength_off_nm", "well_smudge_abs"],
}

TYPICAL = {
    "pellet_mg": 2.0,
    "balance_zero_mg": 0.3,
    "balance_gain": 0.001,
    "pellet_medium_frac": 0.04,
    "buffer_ul": 5.0,
    "p1000_gain": 0.01,
    "bath_c": 1.0,
    "lysate_c": 1.5,
    "dtt_mm": 0.2,
    "bead_mg": 25.0,
    "scoop_fill_frac": 0.03,
    "bead_diam_mm": 0.03,
    "clamp_play_mm": 0.2,
    "cap_leak_frac": 0.01,
    "lid_gap_mm": 0.3,
    "mill_tacho_gain": 0.01,
    "belt_slip_frac": 0.02,
    "ramp_s": 1.0,
    "rest_short_s": 10.0,
    "ir_off_c": 1.0,
    "room_c": 1.5,
    "spin_tacho_gain": 0.01,
    "spin_short_s": 5.0,
    "rotor_lag_c": 1.0,
    "chamber_off_c": 1.0,
    "chamber_rise_c": 0.7,
    "sample_ul": 0.2,
    "p20_gain": 0.015,
    "diluent_ul": 2.0,
    "pellet_carry_frac": 0.005,
    "std_strength_frac": 0.03,
    "well_fill_frac": 0.02,
    "incubator_off_c": 0.5,
    "incubator_rise_c": 0.3,
    "incubate_short_min": 0.5,
    "edge_cool_c": 0.4,
    "reader_stray_frac": 0.0005,
    "wavelength_off_nm": 1.0,
    "well_smudge_abs": 0.01,
}

DRIFTS = ["balance_zero_mg", "bath_c", "lysate_c", "room_c", "clamp_play_mm", "cap_leak_frac"]

LIMITS = {
    "pellet_mg": [0.0, 1500.0],
    "balance_zero_mg": [-500.0, 500.0],
    "balance_gain": [0.5, 1.5],
    "pellet_medium_frac": [0.0, 1.0],
    "buffer_ul": [0.0, 1500.0],
    "p1000_gain": [0.0, 1.5],
    "bath_c": [0.0, 40.0],
    "lysate_c": [-10.0, 99.0],
    "dtt_mm": [0.0, 100.0],
    "bead_mg": [0.0, 3000.0],
    "scoop_fill_frac": [0.0, 2.0],
    "bead_diam_mm": [0.05, 5.0],
    "clamp_play_mm": [0.0, 20.0],
    "cap_leak_frac": [0.0, 1.0],
    "lid_gap_mm": [0.0, 200.0],
    "mill_tacho_gain": [0.5, 2.0],
    "belt_slip_frac": [0.0, 1.0],
    "ramp_s": [0.0, 30.0],
    "rest_short_s": [-1800.0, 120.0],
    "ir_off_c": [-20.0, 20.0],
    "room_c": [5.0, 45.0],
    "spin_tacho_gain": [0.5, 2.0],
    "spin_short_s": [-3000.0, 600.0],
    "rotor_lag_c": [0.0, 25.0],
    "chamber_off_c": [-20.0, 14.0],
    "chamber_rise_c": [-14.0, 36.0],
    "sample_ul": [0.0, 20.0],
    "p20_gain": [0.0, 1.5],
    "diluent_ul": [0.0, 1000.0],
    "pellet_carry_frac": [0.0, 1.0],
    "std_strength_frac": [0.0, 3.0],
    "well_fill_frac": [0.0, 3.0],
    "incubator_off_c": [-30.0, 30.0],
    "incubator_rise_c": [-32.0, 40.0],
    "incubate_short_min": [-600.0, 30.0],
    "edge_cool_c": [0.0, 20.0],
    "reader_stray_frac": [0.0, 1.0],
    "wavelength_off_nm": [-100.0, 100.0],
    "well_smudge_abs": [0.0, 3.0],
}


def act_s1(w, d):
    gain = max(0.05, w["balance_gain"])
    w["pellet_mg"] = min(1500.0, max(0.0, (d["target_pellet_mg"] - w["balance_zero_mg"]) / gain))
    d["weighed_mg"] = w["pellet_mg"] * w["balance_gain"] + w["balance_zero_mg"]


def check_s1(w, d, look):
    look("balance display with the 200 mg check weight, mg", d["check_weight_mg"] * w["balance_gain"] + w["balance_zero_mg"], 199.0, 201.0)
    look("balance display for the pellet, mg", w["pellet_mg"] * w["balance_gain"] + w["balance_zero_mg"], 95.0, 105.0)


def act_s2(w, d):
    w["buffer_ul"] = min(1500.0, max(0.0, d["set_buffer_ul"] * w["p1000_gain"]))
    w["lysate_c"] = min(99.0, max(-10.0, w["bath_c"]))


def check_s2(w, d, look):
    look("liquid level against the tube graduations, ul", w["buffer_ul"] + w["pellet_mg"], 450.0, 750.0, stops=False)
    look("glass thermometer in the ice bucket, C", w["bath_c"], -0.5, 5.0)


def act_s3(w, d):
    w["bead_mg"] = min(3000.0, max(0.0, d["scoop_nominal_mg"] * w["scoop_fill_frac"]))


def check_s3(w, d, look):
    contents = w["pellet_mg"] + 1.02 * w["buffer_ul"] + w["bead_mg"]
    look("balance display for tube contents, mg", contents * w["balance_gain"] + w["balance_zero_mg"], 1380.0, 1540.0)


def act_s4(w, d):
    pass


def check_s4(w, d, look):
    look("lid interlock switch, 1 is closed", 1.0 if w["lid_gap_mm"] < 3.0 else 0.0, 1.0, 1.0)
    look("play felt when the tube holder is tugged, mm", w["clamp_play_mm"], 0.0, 1.0)


def act_s5(w, d):
    running = 1.0 if w["lid_gap_mm"] < 3.0 else 0.0
    motor = running * min(7.0, max(0.0, d["set_speed_ms"] / max(0.05, w["mill_tacho_gain"])))
    slip = min(1.0, max(0.0, w["belt_slip_frac"]))
    play = min(10.0, max(0.0, w["clamp_play_mm"]))
    speed = motor * (1.0 - slip) * (1.0 - 0.1 * play)
    burst = min(d["set_burst_s"], max(0.0, d["set_burst_s"] - w["ramp_s"]))
    rest = min(3000.0, max(0.0, d["set_rest_s"] - w["rest_short_s"]))
    cycles = int(min(20.0, max(0.0, d["set_cycles"])))
    bead = min(5.0, max(0.0, w["bead_mg"] / 850.0))
    size = min(20.0, max(0.0, w["bead_diam_mm"] / 0.5))
    bath = min(40.0, max(0.0, w["bath_c"]))
    temp = min(99.0, max(-10.0, w["lysate_c"]))
    peak = temp
    for i in range(cycles):
        if i > 0:
            temp = bath + (temp - bath) * math.exp(-rest / 60.0)
        temp = min(99.0, temp + 0.3 * (speed / 6.0) ** 3 * burst * min(2.0, bead))
        peak = max(peak, temp)
    w["lysate_c"] = temp
    leak = min(1.0, max(0.0, w["cap_leak_frac"]))
    liquid = max(0.0, w["buffer_ul"] + 0.75 * w["pellet_mg"]) * (1.0 - leak)
    filled = liquid + max(0.0, w["bead_mg"]) / 2.5
    headspace = min(1.0, max(0.0, (1900.0 - filled) / 700.0))
    wetting = min(1.0, liquid / 300.0)
    dose = 2.3 * (burst * cycles / 108.0) * (speed / 6.0) ** 2
    dose = dose * bead * math.exp(1.0 - bead) * size * math.exp(1.0 - size) * headspace * wetting
    d["broken_frac"] = 1.0 - math.exp(-min(50.0, max(0.0, dose)))
    d["soluble_frac"] = 1.0 / (1.0 + math.exp((peak - 42.0) / 4.0))
    d["mill_display_ms"] = motor * w["mill_tacho_gain"]
    d["mill_run_s"] = running * d["set_burst_s"] * cycles


def check_s5(w, d, look):
    look("mill speed display from the motor tachometer, m/s", d["mill_display_ms"], 5.9, 6.1)
    look("total run time on the mill display, s", d["mill_run_s"], 118.0, 122.0)
    look("infrared thermometer on the tube wall after the last burst, C", 0.9 * w["lysate_c"] + 0.1 * w["room_c"] + w["ir_off_c"], 2.0, 25.0)
    look("glass thermometer in the ice bucket after the run, C", w["bath_c"], -0.5, 5.0, stops=False)
    leak = min(1.0, max(0.0, w["cap_leak_frac"]))
    level = (w["buffer_ul"] + w["pellet_mg"]) * (1.0 - leak) + w["bead_mg"] / 2.5
    look("level in the tube after the run against the graduations, ul", level, 750.0, 1150.0)


def act_s6(w, d):
    gain = max(0.05, w["spin_tacho_gain"])
    rcf = min(21000.0, d["set_rcf"] / (gain * gain))
    seconds = min(3600.0, max(0.0, d["set_spin_s"] - w["spin_short_s"]))
    d["cleared_frac"] = 1.0 - math.exp(-min(50.0, rcf * seconds / 1500000.0))
    d["spin_display_rcf"] = rcf * w["spin_tacho_gain"] * w["spin_tacho_gain"]
    rotor = d["set_spin_c"] - w["chamber_off_c"] + w["chamber_rise_c"] + w["rotor_lag_c"]
    rotor = min(45.0, max(-10.0, rotor))
    before = min(99.0, max(-10.0, w["lysate_c"]))
    mean_c = 0.8 * rotor + 0.2 * before
    loss = 0.0004 * (seconds / 60.0) * 2.0 ** ((mean_c - 4.0) / 10.0)
    d["soluble_frac"] = d["soluble_frac"] * math.exp(-min(50.0, loss))
    w["lysate_c"] = rotor


def check_s6(w, d, look):
    look("centrifuge display of relative force, g", d["spin_display_rcf"], 13800.0, 14200.0)
    look("centrifuge display of chamber temperature, C", d["set_spin_c"] + w["chamber_rise_c"], 1.0, 8.0)
    look("centrifuge run time on the display, s", d["set_spin_s"] - w["spin_short_s"], 570.0, 660.0, stops=False)


def act_s7(w, d):
    leak = min(1.0, max(0.0, w["cap_leak_frac"]))
    available = 0.8 * max(0.0, w["buffer_ul"] + 0.75 * w["pellet_mg"]) * (1.0 - leak)
    w["sample_ul"] = min(20.0, available, max(0.0, d["set_sample_ul"] * w["p20_gain"]))
    w["diluent_ul"] = d["set_diluent_ul"]


def check_s7(w, d, look):
    look("supernatant seen in the pipette tip, ul", w["sample_ul"], 7.0, 13.0)
    look("diluted sample level in its tube by eye, ul", w["sample_ul"] + w["diluent_ul"], 150.0, 250.0, stops=False)


def act_s8(w, d):
    temp = d["set_incubator_c"] - w["incubator_off_c"] + w["incubator_rise_c"]
    temp = min(80.0, max(4.0, temp))
    edge = min(80.0, max(4.0, temp - w["edge_cool_c"]))
    minutes = min(700.0, max(0.0, d["set_incubate_min"] - w["incubate_short_min"]))
    growth = math.sqrt(minutes / 30.0)
    d["colour_std"] = min(2.5, growth * 2.0 ** ((temp - 37.0) / 15.0))
    d["colour_sample"] = min(2.5, growth * 2.0 ** ((edge - 37.0) / 15.0))


def check_s8(w, d, look):
    look("incubator display, C", d["set_incubator_c"] + w["incubator_rise_c"], 36.0, 38.0)
    look("bench timer at the end of incubation, min", d["set_incubate_min"] - w["incubate_short_min"], 27.0, 35.0, stops=False)


def act_s9(w, d):
    off = min(200.0, max(-200.0, w["wavelength_off_nm"]))
    band = math.exp(-(off / 60.0) ** 2)
    stray = min(1.0, max(0.0, w["reader_stray_frac"]))
    strength = min(10.0, max(0.0, w["std_strength_frac"]))
    true_std = min(4.0, 0.1 + 0.6 * d["std_label_mg_ml"] * strength * d["colour_std"] * band)
    d["blank_abs"] = -math.log10(10.0 ** (-0.1) + stray)
    d["std_abs"] = -math.log10(10.0 ** (-true_std) + stray)


def check_s9(w, d, look):
    look("blank well absorbance at 562 nm", d["blank_abs"], 0.05, 0.2)
    look("1 mg/ml BSA standard, blank-corrected absorbance", d["std_abs"] - d["blank_abs"], 0.45, 0.8)


def result(w, d, effect):
    medium = min(1.0, max(0.0, w["pellet_medium_frac"]))
    pellet = max(0.0, w["pellet_mg"])
    total_mg = 65.0 * pellet * (1.0 - medium) / 1000.0
    released = 0.05 + 0.95 * effect * d["broken_frac"]
    soluble_mg = total_mg * released * d["soluble_frac"]
    solid_mg = max(0.0, total_mg - soluble_mg)
    carried = min(1.0, max(0.0, 1.0 - d["cleared_frac"] + max(0.0, w["pellet_carry_frac"])))
    buffer = max(0.0, w["buffer_ul"])
    liquid_ul = max(1.0, buffer + 0.75 * pellet)
    conc = min(300.0, (soluble_mg + solid_mg * carried) / (liquid_ul / 1000.0))
    dtt = max(0.0, w["dtt_mm"]) * buffer / liquid_ul
    sample = max(0.0, w["sample_ul"])
    diluent = max(0.0, w["diluent_ul"])
    dilution = sample / max(0.001, sample + diluent)
    fill = min(10.0, max(0.0, w["well_fill_frac"]))
    off = min(200.0, max(-200.0, w["wavelength_off_nm"]))
    band = math.exp(-(off / 60.0) ** 2)
    stray = min(1.0, max(0.0, w["reader_stray_frac"]))
    colour = (0.6 * conc + 0.5 * dtt) * dilution * fill * d["colour_sample"] * band
    true_abs = min(4.0, 0.1 + colour + max(0.0, w["well_smudge_abs"]))
    sample_abs = -math.log10(10.0 ** (-true_abs) + stray)
    slope = max(0.02, (d["std_abs"] - d["blank_abs"]) / d["std_label_mg_ml"])
    read_conc = (sample_abs - d["blank_abs"]) / slope
    weighed = max(1.0, d["weighed_mg"])
    volume_ml = (d["set_buffer_ul"] + weighed) / 1000.0
    return read_conc * d["dilution_entered"] * volume_ml / (weighed / 1000.0)


FLAT = 20.0
