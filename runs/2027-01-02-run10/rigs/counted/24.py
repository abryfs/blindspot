NAME = "LAMP run in a dry heat block"
SUMMARY = "A loop-mediated isothermal amplification reaction and a no-template control are held at 65 C in a dry heat block for 30 minutes, then heat-killed at 80 C. The double-stranded DNA made is measured with a dye in a two-point calibrated benchtop fluorometer. The result is the DNA concentration in the sample reaction, in ng/ul."
STEPS = [
    {"id": "s1", "does": "Thaw the reagents on ice and make the master mix with enzyme, primers, magnesium and dNTPs"},
    {"id": "s2", "does": "Mix and dispense 23 ul of master mix into the sample tube and the no-template control tube"},
    {"id": "s3", "does": "Add 2 ul of template to the sample tube and 2 ul of water to the control, cap and spin down"},
    {"id": "s4", "does": "Preheat the dry block to 65 C and check it with a probe in a water-filled tube"},
    {"id": "s5", "does": "Seat the tubes in the block and start the bench timer"},
    {"id": "s6", "does": "When the timer reaches 30 minutes, move the tubes to the second block at 80 C"},
    {"id": "s7", "does": "After 5 minutes take the tubes out, cool them, and dilute 2 ul of each, and 10 ul of the DNA standard, into dye solution"},
    {"id": "s8", "does": "Read the blank and the DNA standard to calibrate the fluorometer"},
    {"id": "s9", "does": "Read the control and the sample in the fluorometer and record the DNA concentration"},
]

def start():
    w = {
        "p20_gain": 1.0,
        "p200_gain": 1.0,
        "enzyme_activity": 1.0,
        "enzyme_u": 0.0,
        "primer_um": 0.0,
        "mg_mm": 0.0,
        "dntp_mm": 0.0,
        "mix_ul": 0.0,
        "ntc_mix_ul": 0.0,
        "mix_evenness": 1.0,
        "template_ul": 0.0,
        "template_copies_per_ul": 500.0,
        "carry_sample_copies": 0.0,
        "carry_ntc_copies": 0.0,
        "inhibition": 0.0,
        "cap_leak_ul_per_min": 0.0,
        "block_c": 22.0,
        "block_sensor_off_c": 0.0,
        "probe_off_c": 0.0,
        "room_c": 22.0,
        "tube_gap_c": 0.5,
        "timer_rate": 1.0,
        "start_delay_min": 0.0,
        "pull_late_min": 0.0,
        "kill_block_c": 22.0,
        "kill_sensor_off_c": 0.0,
        "product_ul": 0.0,
        "ntc_product_ul": 0.0,
        "std_ul": 0.0,
        "dye_ul": 0.0,
        "dye_strength": 1.0,
        "bench_min": 10.0,
        "std_ng_per_ul": 100.0,
        "tube_glow_rfu": 50.0,
        "lamp_gain": 1.0,
        "smear_frac": 0.0,
        "read_tube_c": 22.0,
        "stray_rfu": 0.0,
    }
    d = {
        "enzyme_set_u": 8.0,
        "primer_set_um": 1.6,
        "mg_set_mm": 8.0,
        "dntp_set_mm": 1.4,
        "mix_set_ul": 23.0,
        "template_set_ul": 2.0,
        "block_set_c": 65.0,
        "kill_set_c": 80.0,
        "timer_set_min": 30.0,
        "timer_shown_min": 0.0,
        "product_set_ul": 2.0,
        "std_set_ul": 10.0,
        "dye_set_ul": 198.0,
        "std_dye_set_ul": 190.0,
        "std_dye_ul": 0.0,
        "std_label_ng_per_ul": 100.0,
        "sample_left_ul": 0.0,
        "sample_decades": 0.0,
        "ntc_decades": 0.0,
        "sample_yield_ng_per_ul": 0.0,
        "ntc_yield_ng_per_ul": 0.0,
        "target_copies": 0.0,
        "sample_carry": 0.0,
        "ntc_carry": 0.0,
        "blank_rfu": 0.0,
        "std_rfu": 0.0,
        "ntc_rfu": 0.0,
        "ntc_ng_per_ul": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["p20_gain", "p200_gain", "enzyme_activity", "enzyme_u", "primer_um", "mg_mm", "dntp_mm"],
    "s2": ["mix_ul", "ntc_mix_ul", "mix_evenness"],
    "s3": ["template_ul", "template_copies_per_ul", "carry_sample_copies", "carry_ntc_copies", "inhibition", "cap_leak_ul_per_min"],
    "s4": ["block_c", "block_sensor_off_c", "probe_off_c", "room_c"],
    "s5": ["tube_gap_c", "timer_rate", "start_delay_min"],
    "s6": ["pull_late_min", "kill_block_c", "kill_sensor_off_c"],
    "s7": ["product_ul", "ntc_product_ul", "std_ul", "dye_ul", "dye_strength", "bench_min"],
    "s8": ["std_ng_per_ul", "tube_glow_rfu", "lamp_gain"],
    "s9": ["smear_frac", "read_tube_c", "stray_rfu"],
}

TYPICAL = {
    "p20_gain": 0.02,
    "p200_gain": 0.01,
    "enzyme_activity": 0.05,
    "enzyme_u": 0.3,
    "primer_um": 0.05,
    "mg_mm": 0.2,
    "dntp_mm": 0.04,
    "mix_ul": 0.4,
    "ntc_mix_ul": 0.4,
    "mix_evenness": 0.04,
    "template_ul": 0.1,
    "template_copies_per_ul": 75.0,
    "carry_sample_copies": 0.02,
    "carry_ntc_copies": 0.02,
    "inhibition": 0.03,
    "cap_leak_ul_per_min": 0.02,
    "block_c": 0.3,
    "block_sensor_off_c": 0.3,
    "probe_off_c": 0.3,
    "room_c": 1.5,
    "tube_gap_c": 0.3,
    "timer_rate": 0.001,
    "start_delay_min": 0.3,
    "pull_late_min": 0.5,
    "kill_block_c": 0.5,
    "kill_sensor_off_c": 0.5,
    "product_ul": 0.08,
    "ntc_product_ul": 0.08,
    "std_ul": 0.15,
    "dye_ul": 2.0,
    "dye_strength": 0.03,
    "bench_min": 4.0,
    "std_ng_per_ul": 3.0,
    "tube_glow_rfu": 5.0,
    "lamp_gain": 0.01,
    "smear_frac": 0.01,
    "read_tube_c": 1.0,
    "stray_rfu": 5.0,
}

DRIFTS = [
    "p20_gain",
    "p200_gain",
    "enzyme_activity",
    "cap_leak_ul_per_min",
    "block_c",
    "block_sensor_off_c",
    "probe_off_c",
    "room_c",
    "tube_gap_c",
    "timer_rate",
    "kill_block_c",
    "kill_sensor_off_c",
    "dye_strength",
    "tube_glow_rfu",
    "lamp_gain",
    "read_tube_c",
    "stray_rfu",
]

LIMITS = {
    "p20_gain": [0.0, 1.5],
    "p200_gain": [0.0, 1.5],
    "enzyme_activity": [0.0, 1.0],
    "enzyme_u": [0.0, 80.0],
    "primer_um": [0.0, 20.0],
    "mg_mm": [0.0, 100.0],
    "dntp_mm": [0.0, 10.0],
    "mix_ul": [0.0, 200.0],
    "ntc_mix_ul": [0.0, 200.0],
    "mix_evenness": [0.0, 1.0],
    "template_ul": [0.0, 20.0],
    "template_copies_per_ul": [0.0, 1.0e9],
    "carry_sample_copies": [0.0, 1.0e9],
    "carry_ntc_copies": [0.0, 1.0e9],
    "inhibition": [0.0, 1.0],
    "cap_leak_ul_per_min": [0.0, 2.0],
    "block_c": [5.0, 110.0],
    "block_sensor_off_c": [-30.0, 30.0],
    "probe_off_c": [-20.0, 20.0],
    "room_c": [5.0, 40.0],
    "tube_gap_c": [0.0, 43.0],
    "timer_rate": [0.0, 2.0],
    "start_delay_min": [0.0, 120.0],
    "pull_late_min": [-30.0, 900.0],
    "kill_block_c": [5.0, 110.0],
    "kill_sensor_off_c": [-30.0, 30.0],
    "product_ul": [0.0, 20.0],
    "ntc_product_ul": [0.0, 20.0],
    "std_ul": [0.0, 20.0],
    "dye_ul": [0.0, 500.0],
    "dye_strength": [0.0, 5.0],
    "bench_min": [0.0, 1440.0],
    "std_ng_per_ul": [0.0, 1000.0],
    "tube_glow_rfu": [0.0, 65000.0],
    "lamp_gain": [0.0, 3.0],
    "smear_frac": [0.0, 1.0],
    "read_tube_c": [0.0, 95.0],
    "stray_rfu": [0.0, 65000.0],
}

def act_s1(w, d):
    small = min(1.5, max(0.0, w["p20_gain"]))
    large = min(1.5, max(0.0, w["p200_gain"]))
    w["enzyme_u"] = d["enzyme_set_u"] * small
    w["mg_mm"] = d["mg_set_mm"] * small
    w["primer_um"] = d["primer_set_um"] * large
    w["dntp_mm"] = d["dntp_set_mm"] * large

def act_s2(w, d):
    large = min(1.5, max(0.0, w["p200_gain"]))
    w["mix_ul"] = d["mix_set_ul"] * large
    w["ntc_mix_ul"] = d["mix_set_ul"] * large

def check_s2(w, d, look):
    look("sample tube level by eye, ul", w["mix_ul"], 17.0, 30.0)
    look("control tube level by eye, ul", w["ntc_mix_ul"], 17.0, 30.0)

def act_s3(w, d):
    small = min(1.5, max(0.0, w["p20_gain"]))
    w["template_ul"] = d["template_set_ul"] * small

def check_s3(w, d, look):
    look("template seen in the pipette tip, ul", w["template_ul"], 1.0, 3.0)

def act_s4(w, d):
    w["block_c"] = min(110.0, max(5.0, w["room_c"], d["block_set_c"] - w["block_sensor_off_c"]))

def check_s4(w, d, look):
    look("block display, C", w["block_c"] + w["block_sensor_off_c"], 64.0, 66.0)
    well = w["block_c"] - 0.5 * (w["block_c"] - w["room_c"]) / 43.0
    look("probe in water-filled tube, C", well + w["probe_off_c"], 63.0, 66.5)

def act_s5(w, d):
    d["timer_shown_min"] = 0.0

def check_s5(w, d, look):
    look("block display after loading, C", w["block_c"] + w["block_sensor_off_c"], 64.0, 66.0)

def act_s6(w, d):
    d["timer_shown_min"] = max(0.0, d["timer_set_min"] + w["pull_late_min"])
    hold = d["timer_shown_min"] / max(0.05, w["timer_rate"]) + max(0.0, w["start_delay_min"])
    tube_c = w["block_c"] - w["tube_gap_c"] * (w["block_c"] - w["room_c"]) / 43.0
    off = min(100.0, max(-100.0, (tube_c - 65.0) / 6.0))
    warm = math.exp(-min(50.0, off * off))
    alive = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, tube_c - 72.0))))
    added = max(0.0, w["template_ul"])
    for tag in ("sample", "ntc"):
        if tag == "sample":
            mix = max(0.0, w["mix_ul"])
            lost = max(0.0, w["cap_leak_ul_per_min"]) * hold
            free = 1.0 - min(1.0, max(0.0, w["inhibition"]))
        else:
            mix = max(0.0, w["ntc_mix_ul"])
            lost = 0.0
            free = 1.0
        total = mix + added
        left = max(1.0, total * 0.1, total - lost)
        conc = (mix / 23.0) * 25.0 / left
        units = max(0.0, w["enzyme_u"]) / 8.0 * min(1.0, max(0.0, w["enzyme_activity"])) * min(1.0, max(0.0, w["mix_evenness"])) * conc
        enzyme = units * 1.25 / (units + 0.25)
        primer = max(0.0, w["primer_um"]) * conc
        priming = primer * 1.125 / (primer + 0.2)
        mg_off = min(100.0, max(-100.0, (w["mg_mm"] * conc - 8.0) / 4.0))
        salt = math.exp(-min(50.0, mg_off * mg_off))
        speed = 0.5 * warm * alive * enzyme * priming * salt * free
        d[tag + "_decades"] = speed * max(0.0, hold - 1.0)
        d[tag + "_yield_ng_per_ul"] = 300.0 * max(0.0, w["dntp_mm"]) * conc / 1.4
        if tag == "sample":
            d["sample_left_ul"] = left
    d["target_copies"] = added * max(0.0, w["template_copies_per_ul"])
    d["sample_carry"] = max(0.0, w["carry_sample_copies"])
    d["ntc_carry"] = max(0.0, w["carry_ntc_copies"])
    w["kill_block_c"] = min(110.0, max(5.0, w["room_c"], d["kill_set_c"] - w["kill_sensor_off_c"]))

def check_s6(w, d, look):
    look("bench timer when tubes were moved, min", d["timer_shown_min"], 29.0, 33.0)
    look("65 C block display at the end of the hold, C", w["block_c"] + w["block_sensor_off_c"], 64.0, 66.0)
    look("80 C block display, C", w["kill_block_c"] + w["kill_sensor_off_c"], 78.0, 82.0)
    look("sample tube level by eye after the hold, ul", d["sample_left_ul"], 18.0, 32.0, stops=False)

def act_s7(w, d):
    kill_c = w["kill_block_c"] - w["tube_gap_c"] * (w["kill_block_c"] - w["room_c"]) / 43.0
    residual = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, kill_c - 72.0))))
    extra = residual * max(0.0, w["bench_min"]) * 0.02 * min(1.0, max(0.0, w["enzyme_activity"]))
    d["sample_decades"] = d["sample_decades"] + extra
    d["ntc_decades"] = d["ntc_decades"] + extra
    small = min(1.5, max(0.0, w["p20_gain"]))
    large = min(1.5, max(0.0, w["p200_gain"]))
    w["product_ul"] = d["product_set_ul"] * small
    w["ntc_product_ul"] = d["product_set_ul"] * small
    w["std_ul"] = d["std_set_ul"] * small
    w["dye_ul"] = d["dye_set_ul"] * large
    d["std_dye_ul"] = d["std_dye_set_ul"] * large

def check_s7(w, d, look):
    look("assay tube level by eye, ul", w["dye_ul"] + w["product_ul"], 160.0, 240.0)

def act_s8(w, d):
    dye = max(0.0, w["dye_strength"])
    bright = dye * 1.1 / (dye + 0.1)
    heat = max(0.0, 1.0 - 0.01 * (w["room_c"] - 22.0))
    vol = max(0.001, max(0.0, w["std_ul"]) + max(0.0, d["std_dye_ul"]))
    dna = max(0.0, w["std_ng_per_ul"]) * max(0.0, w["std_ul"]) / vol * 1000.0
    bound = min(dna, 12000.0 * dye)
    gain = max(0.0, w["lamp_gain"])
    glow = max(0.0, w["tube_glow_rfu"])
    d["blank_rfu"] = min(65000.0, gain * glow)
    d["std_rfu"] = min(65000.0, gain * (glow + bound * bright * heat))

def check_s8(w, d, look):
    look("blank raw fluorescence, RFU", d["blank_rfu"], 10.0, 200.0)
    look("standard over blank, ratio", d["std_rfu"] / max(1.0, d["blank_rfu"]), 10.0, 1000.0)
    look("standard raw fluorescence, RFU", d["std_rfu"], 3500.0, 6500.0, stops=False)

def act_s9(w, d):
    copies = max(0.0, d["ntc_carry"])
    seeded = (1.0 - math.exp(-min(50.0, copies))) / (1.0 + math.exp(min(50.0, max(-50.0, -1.5 * (math.log10(max(1.0, copies)) + d["ntc_decades"] - 11.0)))))
    unseeded = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, -1.5 * (d["ntc_decades"] - 21.0)))))
    made = d["ntc_yield_ng_per_ul"] * max(seeded, unseeded)
    dye = max(0.0, w["dye_strength"])
    bright = dye * 1.1 / (dye + 0.1)
    heat = max(0.0, 1.0 - 0.01 * (w["read_tube_c"] - 22.0))
    part = max(0.0, w["ntc_product_ul"])
    vol = max(0.001, part + max(0.0, w["dye_ul"]))
    bound = min(made * part / vol * 1000.0, 12000.0 * dye)
    light = max(0.0, w["tube_glow_rfu"]) + bound * bright * heat
    d["ntc_rfu"] = min(65000.0, max(0.0, w["lamp_gain"] * light + w["stray_rfu"]))
    span = d["std_rfu"] - d["blank_rfu"]
    std_total = d["std_label_ng_per_ul"] * d["std_set_ul"]
    if span < 1.0:
        d["ntc_ng_per_ul"] = 0.0
    else:
        d["ntc_ng_per_ul"] = max(0.0, (d["ntc_rfu"] - d["blank_rfu"]) / span * std_total / d["product_set_ul"])

def check_s9(w, d, look):
    look("no-template control, ng/ul", d["ntc_ng_per_ul"], 0.0, 50.0)

def result(w, d, effect):
    copies = max(0.0, d["target_copies"] * effect + d["sample_carry"])
    seeded = (1.0 - math.exp(-min(50.0, copies))) / (1.0 + math.exp(min(50.0, max(-50.0, -1.5 * (math.log10(max(1.0, copies)) + d["sample_decades"] - 11.0)))))
    unseeded = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, -1.5 * (d["sample_decades"] - 21.0)))))
    made = d["sample_yield_ng_per_ul"] * max(seeded, unseeded)
    dye = max(0.0, w["dye_strength"])
    bright = dye * 1.1 / (dye + 0.1)
    heat = max(0.0, 1.0 - 0.01 * (w["read_tube_c"] - 22.0))
    part = max(0.0, w["product_ul"])
    vol = max(0.001, part + max(0.0, w["dye_ul"]))
    bound = min(made * part / vol * 1000.0, 12000.0 * dye)
    clear = 1.0 - min(1.0, max(0.0, w["smear_frac"]))
    light = (max(0.0, w["tube_glow_rfu"]) + bound * bright * heat) * clear
    rfu = min(65000.0, max(0.0, w["lamp_gain"] * light + w["stray_rfu"]))
    span = d["std_rfu"] - d["blank_rfu"]
    if span < 1.0:
        return 0.0
    std_total = d["std_label_ng_per_ul"] * d["std_set_ul"]
    return max(0.0, (rfu - d["blank_rfu"]) / span * std_total / d["product_set_ul"])

FLAT = 100.0
