NAME = "Water bath enzyme incubation"
SUMMARY = "Tubes of enzyme and coloured substrate, with and without an activator compound, are incubated in a 37 C water bath for 30 minutes and then quenched. A plate reader measures the colour formed. The result is the absorbance of the treated tube minus that of the untreated tube."
STEPS = [
    {"id": "s1", "does": "Fill the water bath to the mark and heat it to 37 C"},
    {"id": "s2", "does": "Make the reaction buffer with substrate and titrate it to pH 7.4"},
    {"id": "s3", "does": "Pipette 10 ul of enzyme into the treated and untreated tubes"},
    {"id": "s4", "does": "Add the activator to the treated tube and plain vehicle to the untreated tube"},
    {"id": "s5", "does": "Seat the tubes in the rack and lower the rack into the bath"},
    {"id": "s6", "does": "Incubate for 30 minutes on the bench timer"},
    {"id": "s7", "does": "Add 50 ul of quench to each tube and hold the tubes until the reader is free"},
    {"id": "s8", "does": "Read the absorbance of both tubes in the plate reader and subtract"},
]

def start():
    w = {
        "controller_off_c": 0.0,
        "bath_c": 20.0,
        "bath_level_mm": 0.0,
        "bench_ph_off": 0.0,
        "buffer_ph": 8.2,
        "substrate_mm": 0.0,
        "pipette_gain": 1.0,
        "enzyme_u_per_ul": 1.0,
        "enzyme_ul": 0.0,
        "activator_stock_strength": 1.0,
        "activator_um": 0.0,
        "untreated_activator_um": 0.0,
        "rack_height_mm": 0.0,
        "timer_frac_off": 0.0,
        "incubated_min": 0.0,
        "tube_mean_c": 20.0,
        "reaction_ph": 7.4,
        "acting_units": 0.0,
        "quench_ul": 0.0,
        "runon_min": 0.0,
        "colour_left": 1.0,
        "reader_gain": 1.0,
        "reader_wave_off_nm": 0.0,
    }
    d = {
        "set_c": 37.0,
        "set_level_mm": 120.0,
        "set_ph": 7.4,
        "set_substrate_mm": 2.0,
        "set_enzyme_ul": 10.0,
        "set_activator_um": 10.0,
        "set_rack_mm": 60.0,
        "set_min": 30.0,
        "set_quench_ul": 50.0,
        "hold_min": 240.0,
    }
    return w, d

OWNS = {
    "s1": ["controller_off_c", "bath_c", "bath_level_mm"],
    "s2": ["bench_ph_off", "buffer_ph", "substrate_mm"],
    "s3": ["pipette_gain", "enzyme_u_per_ul", "enzyme_ul"],
    "s4": ["activator_stock_strength", "activator_um", "untreated_activator_um"],
    "s5": ["rack_height_mm"],
    "s6": ["timer_frac_off", "incubated_min", "tube_mean_c", "reaction_ph", "acting_units"],
    "s7": ["quench_ul", "runon_min", "colour_left"],
    "s8": ["reader_gain", "reader_wave_off_nm"],
}

TYPICAL = {
    "controller_off_c": 0.15,
    "bath_c": 0.15,
    "bath_level_mm": 2.0,
    "bench_ph_off": 0.03,
    "buffer_ph": 0.03,
    "substrate_mm": 0.04,
    "pipette_gain": 0.015,
    "enzyme_u_per_ul": 0.02,
    "enzyme_ul": 0.15,
    "activator_stock_strength": 0.02,
    "activator_um": 0.2,
    "untreated_activator_um": 0.01,
    "rack_height_mm": 2.0,
    "timer_frac_off": 0.005,
    "incubated_min": 0.3,
    "tube_mean_c": 0.15,
    "reaction_ph": 0.03,
    "acting_units": 0.2,
    "quench_ul": 1.0,
    "runon_min": 0.3,
    "colour_left": 0.01,
    "reader_gain": 0.01,
    "reader_wave_off_nm": 0.5,
}

DRIFTS = ["bath_c", "bath_level_mm", "buffer_ph", "enzyme_u_per_ul", "colour_left"]

def act_s1(w, d):
    w["bath_level_mm"] = d["set_level_mm"]
    w["bath_c"] = d["set_c"] + w["controller_off_c"]

def check_s1(w, d, look):
    look("controller probe error in a triple-point and gallium cell, C", w["controller_off_c"], -0.5, 0.5)
    look("reference platinum thermometer in the bath, C", w["bath_c"], 36.5, 37.5)
    look("float gauge for bath water level, mm", w["bath_level_mm"], 112.0, 128.0)

def act_s2(w, d):
    w["substrate_mm"] = d["set_substrate_mm"]
    w["buffer_ph"] = d["set_ph"] + w["bench_ph_off"]

def check_s2(w, d, look):
    look("bench pH meter error in certified buffer, pH", w["bench_ph_off"], -0.1, 0.1)
    look("second pH meter in the reaction buffer, pH", w["buffer_ph"], 7.3, 7.5)
    look("substrate by liquid chromatography, mM", w["substrate_mm"], 1.85, 2.15)

def act_s3(w, d):
    w["enzyme_ul"] = d["set_enzyme_ul"] * w["pipette_gain"]

def check_s3(w, d, look):
    look("pipette delivery weighed on the balance, fraction of set volume", w["pipette_gain"], 0.95, 1.05)
    look("enzyme volume from tube weight gain, ul", w["enzyme_ul"], 9.5, 10.5)
    look("active-site titration of the enzyme stock, U per ul", w["enzyme_u_per_ul"], 0.93, 1.07)

def act_s4(w, d):
    w["activator_um"] = d["set_activator_um"] * w["pipette_gain"] * w["activator_stock_strength"]

def check_s4(w, d, look):
    look("activator stock by quantitative NMR, fraction of label", w["activator_stock_strength"], 0.93, 1.07)
    look("activator in the treated tube by mass spectrometry, uM", w["activator_um"], 9.2, 10.8)
    look("activator in the untreated tube by mass spectrometry, uM", w["untreated_activator_um"], -0.05, 0.05)

def act_s5(w, d):
    w["rack_height_mm"] = d["set_rack_mm"]

def check_s5(w, d, look):
    look("laser distance from bath floor to tube bottoms, mm", w["rack_height_mm"], 52.0, 68.0)
    look("reference platinum thermometer at loading, C", w["bath_c"], 36.5, 37.5)
    look("float gauge at loading, mm", w["bath_level_mm"], 112.0, 128.0)
    look("second pH meter in the buffer at loading, pH", w["buffer_ph"], 7.3, 7.5)
    look("active-site titration of the enzyme at loading, U per ul", w["enzyme_u_per_ul"], 0.93, 1.07)

def act_s6(w, d):
    w["incubated_min"] = d["set_min"] * (1.0 + w["timer_frac_off"])
    wet_mm = w["bath_level_mm"] - w["rack_height_mm"]
    cover = min(1.0, max(0.0, wet_mm / 40.0))
    room_c = 22.0
    w["tube_mean_c"] = room_c + (w["bath_c"] - room_c) * cover
    w["reaction_ph"] = w["buffer_ph"]
    w["acting_units"] = w["enzyme_u_per_ul"] * w["enzyme_ul"]

def check_s6(w, d, look):
    look("bench timer error against the radio clock, fraction", w["timer_frac_off"], -0.02, 0.02)
    look("time in the bath by radio clock and rack switch, min", w["incubated_min"], 29.0, 31.0)
    look("mean of the thermocouple inside a companion tube, C", w["tube_mean_c"], 36.5, 37.5)
    look("microelectrode in a companion tube, pH", w["reaction_ph"], 7.3, 7.5)
    look("active-site titration of a companion tube, U", w["acting_units"], 9.2, 10.8)
    look("reference platinum thermometer at the end of incubation, C", w["bath_c"], 36.5, 37.5)
    look("float gauge at the end of incubation, mm", w["bath_level_mm"], 112.0, 128.0)
    look("second pH meter in the buffer at the end of incubation, pH", w["buffer_ph"], 7.3, 7.5)
    look("active-site titration of the enzyme at the end of incubation, U per ul", w["enzyme_u_per_ul"], 0.93, 1.07)

def act_s7(w, d):
    w["quench_ul"] = d["set_quench_ul"]
    stopped = min(1.0, max(0.0, w["quench_ul"] / 40.0))
    w["runon_min"] = d["hold_min"] * (1.0 - stopped)

def check_s7(w, d, look):
    look("quench volume from tube weight gain, ul", w["quench_ul"], 46.0, 54.0)
    look("run-on after quench from timed chromatography aliquots, min", w["runon_min"], -1.0, 1.0)
    look("coloured product surviving by chromatography, fraction", w["colour_left"], 0.95, 1.05)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    look("plate reader on certified grey glass, fraction of stated absorbance", w["reader_gain"], 0.96, 1.04)
    look("plate reader wavelength error on holmium glass, nm", w["reader_wave_off_nm"], -2.0, 2.0)
    look("coloured product surviving at the time of reading by chromatography, fraction", w["colour_left"], 0.95, 1.05)
    look("reference platinum thermometer at the close of the run, C", w["bath_c"], 36.5, 37.5)
    look("float gauge at the close of the run, mm", w["bath_level_mm"], 112.0, 128.0)
    look("second pH meter in the buffer at the close of the run, pH", w["buffer_ph"], 7.3, 7.5)
    look("active-site titration of the enzyme at the close of the run, U per ul", w["enzyme_u_per_ul"], 0.93, 1.07)

def result(w, d, effect):
    off_c = w["tube_mean_c"] - 37.0
    width_c = 4.0 if off_c > 0.0 else 6.0
    x = off_c / width_c
    heat = math.exp(-x * x)
    y = (w["reaction_ph"] - 7.4) / 0.6
    acid = math.exp(-y * y)
    units = max(0.0, w["acting_units"])
    minutes = max(0.0, w["incubated_min"]) + max(0.0, w["runon_min"])
    base = 0.01 * (units / 10.0) * heat * acid * minutes
    z = w["reader_wave_off_nm"] / 12.0
    seen = max(0.0, w["reader_gain"]) * math.exp(-z * z)
    seen = seen * max(0.0, w["colour_left"]) * max(0.0, w["substrate_mm"]) * 1.5
    readings = []
    for dose in (w["activator_um"], w["untreated_activator_um"]):
        a = min(1000000.0, max(0.0, dose))
        bound = a / (a + 2.0) / (1.0 + (a / 60.0) * (a / 60.0))
        turnover = min(50.0, max(0.0, base * (1.0 + 1.85 * effect * bound)))
        readings.append(min(2.5, seen * (1.0 - math.exp(-turnover))))
    return readings[0] - readings[1]

FLAT = 0.4
