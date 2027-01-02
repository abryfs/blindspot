NAME = "Probe sonicator DNA shearing run"
SUMMARY = "Genomic DNA is diluted in TE, held in an ice bath and sheared with a pulsed 3 mm microtip sonicator. An aliquot is run on an automated tape electrophoresis instrument. The result is the percentage of the lane signal that falls between 150 and 700 bp."

STEPS = [
    {"id": "s1", "does": "Thaw the genomic DNA stock and measure its concentration on the fluorometer"},
    {"id": "s2", "does": "Dilute the DNA with TE to 300 ul at 20 ng/ul in a 1.5 ml tube"},
    {"id": "s3", "does": "Seat the tube in the ice bath and lower the microtip into the liquid"},
    {"id": "s4", "does": "Set the amplitude on the generator, inspect the tip and fire a short test pulse in air"},
    {"id": "s5", "does": "Start the pulse program, 5 s on and 15 s off, and watch the first cycles"},
    {"id": "s6", "does": "Let the program run through 36 cycles to its end and raise the probe"},
    {"id": "s7", "does": "Spin the tube down and mix 1 ul of sample with 10 ul of tape sample buffer"},
    {"id": "s8", "does": "Run the tape with its ladder and read the percentage of signal between 150 and 700 bp"},
]


def start():
    w = {
        "stock_ng_ul": 100.0,
        "stock_length_bp": 20000.0,
        "fluorometer_gain": 1.0,
        "dna_ul": 0.0,
        "te_ul": 0.0,
        "pipette_gain": 1.0,
        "bath_c": 21.0,
        "thermometer_off_c": 0.0,
        "ice_gap_frac": 0.0,
        "tip_height_mm": 30.0,
        "wall_gap_mm": 1.5,
        "amplitude_gain": 1.0,
        "tip_pitting_frac": 0.05,
        "joint_loose_frac": 0.0,
        "pulse_on_s": 0.0,
        "pulse_off_s": 0.0,
        "foam_frac": 0.0,
        "cycles_done": 0.0,
        "lost_ul": 0.0,
        "sample_load_ul": 0.0,
        "buffer_load_ul": 0.0,
        "unmixed_frac": 0.0,
        "ladder_scale": 1.0,
        "dye_gain": 1.0,
        "baseline_fu": 0.0,
    }
    d = {
        "stock_read_ng_ul": 0.0,
        "target_ng_ul": 20.0,
        "set_volume_ul": 300.0,
        "plan_dna_ul": 0.0,
        "set_tip_height_mm": 5.0,
        "set_amplitude_pct": 30.0,
        "set_on_s": 5.0,
        "set_off_s": 15.0,
        "set_cycles": 36.0,
        "run_acoustic_w": 0.0,
        "run_electric_w": 0.0,
        "run_peak_c": 0.0,
        "run_melted_frac": 0.0,
        "run_foam_frac": 0.0,
        "set_sample_load_ul": 1.0,
        "set_buffer_load_ul": 10.0,
        "window_low_bp": 150.0,
        "window_high_bp": 700.0,
    }
    return w, d


OWNS = {
    "s1": ["stock_ng_ul", "stock_length_bp", "fluorometer_gain"],
    "s2": ["dna_ul", "te_ul", "pipette_gain"],
    "s3": ["bath_c", "thermometer_off_c", "ice_gap_frac", "tip_height_mm", "wall_gap_mm"],
    "s4": ["amplitude_gain", "tip_pitting_frac", "joint_loose_frac"],
    "s5": ["pulse_on_s", "pulse_off_s", "foam_frac"],
    "s6": ["cycles_done", "lost_ul"],
    "s7": ["sample_load_ul", "buffer_load_ul", "unmixed_frac"],
    "s8": ["ladder_scale", "dye_gain", "baseline_fu"],
}

TYPICAL = {
    "stock_ng_ul": 5.0,
    "stock_length_bp": 3000.0,
    "fluorometer_gain": 0.05,
    "dna_ul": 1.0,
    "te_ul": 3.0,
    "pipette_gain": 0.02,
    "bath_c": 0.5,
    "thermometer_off_c": 0.5,
    "ice_gap_frac": 0.1,
    "tip_height_mm": 1.0,
    "wall_gap_mm": 0.4,
    "amplitude_gain": 0.05,
    "tip_pitting_frac": 0.05,
    "joint_loose_frac": 0.03,
    "pulse_on_s": 0.05,
    "pulse_off_s": 0.1,
    "foam_frac": 0.03,
    "cycles_done": 1.0,
    "lost_ul": 4.0,
    "sample_load_ul": 0.1,
    "buffer_load_ul": 0.3,
    "unmixed_frac": 0.05,
    "ladder_scale": 0.05,
    "dye_gain": 0.1,
    "baseline_fu": 1.0,
}

DRIFTS = [
    "bath_c",
    "thermometer_off_c",
    "ice_gap_frac",
    "tip_height_mm",
    "wall_gap_mm",
    "amplitude_gain",
    "tip_pitting_frac",
    "joint_loose_frac",
    "foam_frac",
]

LIMITS = {
    "stock_ng_ul": [0.0, 2000.0],
    "stock_length_bp": [10.0, 200000.0],
    "fluorometer_gain": [0.0, 5.0],
    "dna_ul": [0.0, 1000.0],
    "te_ul": [0.0, 1000.0],
    "pipette_gain": [0.0, 2.0],
    "bath_c": [0.0, 40.0],
    "thermometer_off_c": [-20.0, 20.0],
    "ice_gap_frac": [0.0, 1.0],
    "tip_height_mm": [0.0, 40.0],
    "wall_gap_mm": [0.0, 3.0],
    "amplitude_gain": [0.0, 1.5],
    "tip_pitting_frac": [0.0, 1.0],
    "joint_loose_frac": [0.0, 1.0],
    "pulse_on_s": [0.0, 60.0],
    "pulse_off_s": [0.0, 120.0],
    "foam_frac": [0.0, 1.0],
    "cycles_done": [0.0, 500.0],
    "lost_ul": [0.0, 1000.0],
    "sample_load_ul": [0.0, 10.0],
    "buffer_load_ul": [0.0, 50.0],
    "unmixed_frac": [0.0, 1.0],
    "ladder_scale": [0.2, 5.0],
    "dye_gain": [0.0, 5.0],
    "baseline_fu": [-50.0, 500.0],
}


def act_s1(w, d):
    d["stock_read_ng_ul"] = max(0.0, w["stock_ng_ul"] * w["fluorometer_gain"])


def check_s1(w, d, look):
    look("fluorometer, stock DNA, ng/ul", d["stock_read_ng_ul"], 50.0, 200.0)


def act_s2(w, d):
    wanted = d["target_ng_ul"] * d["set_volume_ul"] / max(d["stock_read_ng_ul"], 0.001)
    d["plan_dna_ul"] = min(d["set_volume_ul"], max(0.0, wanted))
    gain = min(2.0, max(0.0, w["pipette_gain"]))
    w["dna_ul"] = d["plan_dna_ul"] * gain
    w["te_ul"] = (d["set_volume_ul"] - d["plan_dna_ul"]) * gain


def check_s2(w, d, look):
    look("liquid level against the tube graduations, ul", w["dna_ul"] + w["te_ul"], 250.0, 350.0)


def act_s3(w, d):
    w["bath_c"] = 1.0
    w["tip_height_mm"] = d["set_tip_height_mm"]


def check_s3(w, d, look):
    look("thermometer in the ice bath, C", w["bath_c"] + w["thermometer_off_c"], -1.0, 4.0)
    look("tip height above the tube bottom judged by eye, mm", w["tip_height_mm"], 3.0, 7.0)


def act_s4(w, d):
    d["set_amplitude_pct"] = 30.0


def check_s4(w, d, look):
    drive = d["set_amplitude_pct"] / 30.0
    loose = min(1.0, max(0.0, w["joint_loose_frac"]))
    gain = min(5.0, max(0.0, w["amplitude_gain"]))
    look("amplitude shown on the generator, %", d["set_amplitude_pct"], 29.0, 31.0)
    look("generator power during the test pulse in air, W", 2.0 * drive * drive * gain * gain * (1.0 + 4.0 * loose), 1.0, 3.5)
    look("pitted share of the tip face judged by eye", w["tip_pitting_frac"], 0.0, 0.3)


def act_s5(w, d):
    w["pulse_on_s"] = d["set_on_s"]
    w["pulse_off_s"] = d["set_off_s"]
    volume = min(5000.0, max(0.0, w["dna_ul"] + w["te_ul"]))
    submerged = 14.0 * math.sqrt(volume / 300.0) - w["tip_height_mm"]
    exposed = min(1.0, max(0.0, (5.0 - submerged) / 5.0))
    w["foam_frac"] = min(1.0, max(0.0, w["foam_frac"], exposed))


def check_s5(w, d, look):
    volume = min(5000.0, max(0.0, w["dna_ul"] + w["te_ul"]))
    submerged = 14.0 * math.sqrt(volume / 300.0) - w["tip_height_mm"]
    wetted = min(1.0, max(0.0, submerged / 5.0))
    foam = min(1.0, max(0.0, w["foam_frac"]))
    loose = min(1.0, max(0.0, w["joint_loose_frac"]))
    pitting = min(1.0, max(0.0, w["tip_pitting_frac"]))
    gain = min(5.0, max(0.0, w["amplitude_gain"]))
    drive = d["set_amplitude_pct"] / 30.0 * gain
    motion = drive * (1.0 - 0.6 * pitting) * (1.0 - loose)
    load = 3.0 * motion * motion * wetted * (1.0 - 0.9 * foam)
    idle = 2.0 * drive * drive * (1.0 + 4.0 * loose)
    look("generator power during a pulse, W", idle + load, 3.0, 8.0)
    look("foam in the tube judged by eye, share of the liquid", w["foam_frac"], 0.0, 0.2)
    look("pulse length timed against the wall clock, s", w["pulse_on_s"], 4.0, 6.0, stops=False)


def act_s6(w, d):
    w["cycles_done"] = d["set_cycles"]
    w["bath_c"] = min(40.0, max(0.0, w["bath_c"] + 0.5))
    volume = min(5000.0, max(0.0, w["dna_ul"] + w["te_ul"]))
    submerged = 14.0 * math.sqrt(volume / 300.0) - w["tip_height_mm"]
    wetted = min(1.0, max(0.0, submerged / 5.0))
    exposed = min(1.0, max(0.0, (5.0 - submerged) / 5.0))
    foam = min(1.0, max(0.0, w["foam_frac"], exposed))
    w["foam_frac"] = foam
    w["lost_ul"] = min(volume, 5.0 + 40.0 * foam)
    loose = min(1.0, max(0.0, w["joint_loose_frac"]))
    pitting = min(1.0, max(0.0, w["tip_pitting_frac"]))
    gain = min(5.0, max(0.0, w["amplitude_gain"]))
    drive = d["set_amplitude_pct"] / 30.0 * gain
    motion = drive * (1.0 - 0.6 * pitting) * (1.0 - loose)
    load = 3.0 * motion * motion * wetted * (1.0 - 0.9 * foam)
    idle = 2.0 * drive * drive * (1.0 + 4.0 * loose)
    clearance = max(0.0, min(w["wall_gap_mm"], w["tip_height_mm"]))
    into_liquid = min(1.0, 0.3 + 0.7 * clearance / 0.5)
    on = min(3600.0, max(0.0, w["pulse_on_s"]))
    off = min(3600.0, max(0.0, w["pulse_off_s"]))
    gap = min(1.0, max(0.0, w["ice_gap_frac"]))
    cooling = 0.1 * (1.0 - 0.8 * gap)
    heat = load * into_liquid
    mean_rise = heat * on / max(on + off, 0.1) / cooling
    pulse_rise = 0.7 * heat * on / (max(volume, 10.0) * 0.00418)
    peak = min(100.0, max(0.0, w["bath_c"] + mean_rise + pulse_rise))
    cavitation = min(1.1, max(0.1, 1.0 - 0.008 * (peak - 17.0)))
    d["run_peak_c"] = peak
    d["run_acoustic_w"] = heat * cavitation
    d["run_electric_w"] = idle + load
    d["run_melted_frac"] = 1.0 / (1.0 + math.exp(-(peak - 85.0) / 3.0))
    d["run_foam_frac"] = foam


def check_s6(w, d, look):
    look("cycle count on the generator", w["cycles_done"], 35.5, 36.5)
    look("total energy on the generator display, J", d["run_electric_w"] * w["cycles_done"] * w["pulse_on_s"], 600.0, 1300.0, stops=False)
    look("thermometer in the ice bath at the end of the run, C", w["bath_c"] + w["thermometer_off_c"], -1.0, 6.0, stops=False)


def act_s7(w, d):
    w["sample_load_ul"] = d["set_sample_load_ul"]
    w["buffer_load_ul"] = d["set_buffer_load_ul"]


def check_s7(w, d, look):
    look("level after the spin against the tube graduations, ul", max(0.0, w["dna_ul"] + w["te_ul"] - w["lost_ul"]), 230.0, 350.0)
    look("level in the tape strip tube judged by eye, ul", w["sample_load_ul"] + w["buffer_load_ul"], 8.0, 14.0)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    volume = max(0.0, w["dna_ul"]) + max(0.0, w["te_ul"])
    conc = max(0.0, w["stock_ng_ul"]) * max(0.0, w["dna_ul"]) / max(volume, 0.001)
    if volume - w["lost_ul"] <= 1.0:
        conc = 0.0
    sample = max(0.0, w["sample_load_ul"])
    buffer = max(0.0, w["buffer_load_ul"])
    total = max(sample + buffer, 0.001)
    mixed = 1.0 - min(1.0, max(0.0, w["unmixed_frac"]))
    gain = max(0.0, w["dye_gain"])
    signal = min(5000.0, 55.0 * conc * sample / total * mixed * gain * (1.0 - 0.8 * d["run_melted_frac"]))
    marker = 55.0 * buffer / total * gain
    look("marker peak height, FU", marker, 20.0, 150.0)
    look("sample concentration from the tape software, ng/ul", 10.0 * max(0.0, signal + w["baseline_fu"]) / max(marker, 0.01), 5.0, 50.0)


def result(w, d, effect):
    volume = max(0.0, w["dna_ul"]) + max(0.0, w["te_ul"])
    conc = max(0.0, w["stock_ng_ul"]) * max(0.0, w["dna_ul"]) / max(volume, 0.001)
    if volume - w["lost_ul"] <= 1.0:
        conc = 0.0
    sheared_volume = max(10.0, volume - 0.5 * max(0.0, w["lost_ul"]))
    on_time = max(0.0, w["cycles_done"]) * max(0.0, w["pulse_on_s"])
    energy = d["run_acoustic_w"] * on_time / sheared_volume
    intact = max(1.0, w["stock_length_bp"])
    breaks = max(0.0, effect) * 0.0024 * energy
    shortest = 120.0
    if intact > shortest:
        length = shortest + 1.0 / (1.0 / max(intact - shortest, 0.001) + breaks)
    else:
        length = intact
    sample = max(0.0, w["sample_load_ul"])
    buffer = max(0.0, w["buffer_load_ul"])
    mixed = 1.0 - min(1.0, max(0.0, w["unmixed_frac"]))
    loaded = conc * sample / max(sample + buffer, 0.001) * mixed
    overload = 1.0 + min(1.0, 0.1 * max(0.0, loaded / 4.5 - 1.0))
    shift = max(0.001, w["ladder_scale"]) * overload * (1.0 + 0.3 * d["run_melted_frac"])
    spread = 0.5 * math.sqrt(2.0)
    shares = []
    for size in (length, intact):
        seen = max(0.001, size * shift)
        upper = 0.5 * (1.0 + math.erf(math.log(d["window_high_bp"] / seen) / spread))
        lower = 0.5 * (1.0 + math.erf(math.log(d["window_low_bp"] / seen) / spread))
        shares.append(upper - lower)
    missed = min(1.0, 0.02 + 0.5 * d["run_foam_frac"])
    in_window = (1.0 - missed) * shares[0] + missed * shares[1]
    signal = min(5000.0, 55.0 * loaded * max(0.0, w["dye_gain"]) * (1.0 - 0.8 * d["run_melted_frac"]))
    background = 1.0 + w["baseline_fu"]
    region = signal * in_window + 0.2 * background
    lane = signal + background
    if lane <= 0.01:
        return 0.0
    return min(100.0, max(0.0, 100.0 * region / lane))


FLAT = 50.0
