NAME = "Heat-sealed 96-well PCR with dye readout"
SUMMARY = "Genomic DNA from treated cells is amplified by end-point PCR in a heat-sealed 96-well plate on a thermal cycler, using primers that only give product if the treatment made its intended edit. The product is measured with a double-stranded DNA dye in a fluorescence plate reader against a DNA standard. The result is the product concentration in the PCR well, in ng/ul."
STEPS = [
    {"id": "s1", "does": "Measure the DNA stock on the microvolume spectrophotometer, dilute it to the working concentration, and pipette master mix and template into the plate"},
    {"id": "s2", "does": "Lay film on the plate and heat-seal it in the plate sealer"},
    {"id": "s3", "does": "Spin the sealed plate to bring liquid down and clear bubbles"},
    {"id": "s4", "does": "Seat the plate in the cycler, close the heated lid and run the hot-start hold at 95 C"},
    {"id": "s5", "does": "Run 32 cycles of denaturation, annealing and extension"},
    {"id": "s6", "does": "Hold the plate cold in the cycler, then spin it again and peel the film"},
    {"id": "s7", "does": "Transfer 2 ul of each reaction and of the DNA standard into dye solution and incubate in the dark"},
    {"id": "s8", "does": "Read fluorescence in the plate reader and convert it to ng/ul with the standard"},
]


def start():
    w = {
        "dna_ng_ul": 40.0,
        "rna_ng_ul": 2.0,
        "salt_mm": 1.0,
        "nano_zero_ng_ul": 0.0,
        "mix_pipette_err": 0.0,
        "template_pipette_err": 0.0,
        "mix_ul": 0.0,
        "template_ul": 0.0,
        "air_bubble_ul": 2.0,
        "polymerase_activity": 1.0,
        "contam_copies": 0.0,
        "platen_c": 23.0,
        "platen_sensor_off_c": 0.0,
        "dwell_s": 0.0,
        "air_bar": 0.0,
        "gauge_off_bar": 0.0,
        "film_offset_mm": 0.0,
        "seal_leak": 1.0,
        "plate_warp_mm": 0.0,
        "spin_rpm": 0.0,
        "spin_s": 0.0,
        "bubble_ul": 0.0,
        "wall_ul": 0.0,
        "block_c": 23.0,
        "block_sensor_off_c": 0.0,
        "lid_c": 23.0,
        "lid_sensor_off_c": 0.0,
        "seat_gap_mm": 0.0,
        "hot_start_s": 0.0,
        "denature_c": 23.0,
        "anneal_c": 23.0,
        "extend_s": 0.0,
        "cycles_done": 0.0,
        "water_lost_ul": 0.0,
        "condensate_ul": 0.0,
        "hold_c": 23.0,
        "hold_h": 0.0,
        "respin_rpm": 0.0,
        "peel_loss_ul": 0.0,
        "splash_in_ul": 0.0,
        "aliquot_pipette_err": 0.0,
        "aliquot_ul": 0.0,
        "dye_ul": 0.0,
        "dye_strength": 1.0,
        "dark_min": 0.0,
        "std_true_ng_ul": 50.0,
        "lamp_gain": 1.0,
        "reader_background": 300.0,
        "well_block_frac": 0.0,
    }
    d = {
        "work_ng_ul": 4.0,
        "nano_ng_ul": 0.0,
        "dilution": 1.0,
        "mix_set_ul": 20.0,
        "template_set_ul": 5.0,
        "platen_set_c": 170.0,
        "dwell_set_s": 2.5,
        "air_set_bar": 4.0,
        "spin_set_rpm": 1500.0,
        "spin_set_s": 60.0,
        "rotor_cm": 17.3,
        "hot_start_set_c": 95.0,
        "hot_start_set_s": 180.0,
        "lid_set_c": 105.0,
        "denature_set_c": 95.0,
        "anneal_set_c": 60.0,
        "extend_set_c": 72.0,
        "extend_set_s": 30.0,
        "cycles_set": 32.0,
        "hold_set_c": 10.0,
        "hold_set_h": 8.0,
        "aliquot_set_ul": 2.0,
        "dye_set_ul": 198.0,
        "dark_set_min": 5.0,
        "std_label_ng_ul": 50.0,
        "active_frac": 0.0,
        "mix_eff": 0.0,
        "sample_eff": 0.0,
        "cycles_run": 0.0,
        "smear_ng": 0.0,
        "product_kept": 0.0,
        "recovered_ul": 0.0,
        "dye_bound": 0.0,
        "blank_counts": 0.0,
        "std_counts": 0.0,
        "counts_per_ng": 1.0,
    }
    return w, d


OWNS = {
    "s1": ["dna_ng_ul", "rna_ng_ul", "salt_mm", "nano_zero_ng_ul", "mix_pipette_err", "template_pipette_err", "mix_ul", "template_ul", "air_bubble_ul", "polymerase_activity", "contam_copies"],
    "s2": ["platen_c", "platen_sensor_off_c", "dwell_s", "air_bar", "gauge_off_bar", "film_offset_mm", "seal_leak", "plate_warp_mm"],
    "s3": ["spin_rpm", "spin_s", "bubble_ul", "wall_ul"],
    "s4": ["block_c", "block_sensor_off_c", "lid_c", "lid_sensor_off_c", "seat_gap_mm", "hot_start_s"],
    "s5": ["denature_c", "anneal_c", "extend_s", "cycles_done", "water_lost_ul", "condensate_ul"],
    "s6": ["hold_c", "hold_h", "respin_rpm", "peel_loss_ul", "splash_in_ul"],
    "s7": ["aliquot_pipette_err", "aliquot_ul", "dye_ul", "dye_strength", "dark_min", "std_true_ng_ul"],
    "s8": ["lamp_gain", "reader_background", "well_block_frac"],
}

TYPICAL = {
    "dna_ng_ul": 2.0,
    "rna_ng_ul": 1.0,
    "salt_mm": 1.0,
    "nano_zero_ng_ul": 1.0,
    "mix_pipette_err": 0.02,
    "template_pipette_err": 0.03,
    "mix_ul": 0.4,
    "template_ul": 0.15,
    "air_bubble_ul": 1.0,
    "polymerase_activity": 0.05,
    "contam_copies": 3.0,
    "platen_c": 2.0,
    "platen_sensor_off_c": 2.0,
    "dwell_s": 0.1,
    "air_bar": 0.2,
    "gauge_off_bar": 0.1,
    "film_offset_mm": 0.5,
    "seal_leak": 0.01,
    "plate_warp_mm": 0.05,
    "spin_rpm": 20.0,
    "spin_s": 5.0,
    "bubble_ul": 0.2,
    "wall_ul": 0.2,
    "block_c": 0.3,
    "block_sensor_off_c": 0.3,
    "lid_c": 1.0,
    "lid_sensor_off_c": 1.0,
    "seat_gap_mm": 0.05,
    "hot_start_s": 2.0,
    "denature_c": 0.3,
    "anneal_c": 0.3,
    "extend_s": 0.5,
    "cycles_done": 1.0,
    "water_lost_ul": 0.5,
    "condensate_ul": 0.3,
    "hold_c": 0.5,
    "hold_h": 1.0,
    "respin_rpm": 20.0,
    "peel_loss_ul": 0.2,
    "splash_in_ul": 0.05,
    "aliquot_pipette_err": 0.04,
    "aliquot_ul": 0.08,
    "dye_ul": 3.0,
    "dye_strength": 0.05,
    "dark_min": 0.5,
    "std_true_ng_ul": 1.5,
    "lamp_gain": 0.03,
    "reader_background": 30.0,
    "well_block_frac": 0.02,
}

DRIFTS = [
    "polymerase_activity",
    "platen_c",
    "platen_sensor_off_c",
    "air_bar",
    "gauge_off_bar",
    "seal_leak",
    "block_c",
    "block_sensor_off_c",
    "lid_c",
    "lid_sensor_off_c",
    "hold_c",
    "dye_strength",
    "lamp_gain",
    "reader_background",
]


def act_s1(w, d):
    d["nano_ng_ul"] = w["dna_ng_ul"] + w["rna_ng_ul"] + w["nano_zero_ng_ul"]
    d["dilution"] = max(1.0, d["nano_ng_ul"] / d["work_ng_ul"])
    w["mix_ul"] = max(0.0, d["mix_set_ul"] * (1.0 + w["mix_pipette_err"]))
    w["template_ul"] = max(0.0, d["template_set_ul"] * (1.0 + w["template_pipette_err"]))


def check_s1(w, d, look):
    dna = max(0.0, w["dna_ng_ul"])
    rna = max(0.0, w["rna_ng_ul"])
    salt = max(0.0, w["salt_mm"])
    a260 = (dna + rna) * 0.02
    a280 = dna * 0.02 / 1.8 + rna * 0.02 / 2.0
    a230 = dna * 0.02 / 2.1 + rna * 0.02 / 2.2 + salt * 0.01
    look("spectrophotometer DNA stock from A260, ng/ul", d["nano_ng_ul"], 10.0, 200.0)
    look("spectrophotometer A260/A280", a260 / max(1e-6, a280), 1.7, 2.05)
    look("spectrophotometer A260/A230", a260 / max(1e-6, a230), 1.5, 2.5, stops=False)
    look("liquid level in the wells by eye, ul", w["mix_ul"] + w["template_ul"], 18.0, 32.0)


def act_s2(w, d):
    w["platen_c"] = d["platen_set_c"] + w["platen_sensor_off_c"]
    w["dwell_s"] = d["dwell_set_s"]
    w["air_bar"] = d["air_set_bar"] + w["gauge_off_bar"]
    press = min(1.0, max(0.0, w["air_bar"]) / 3.0)
    soak = 1.0 - math.exp(-max(0.0, w["dwell_s"]) / 1.2)
    joint_c = 23.0 + (w["platen_c"] - 23.0) * soak * press
    bond = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, (135.0 - joint_c) / 4.0))))
    uncovered = max(0.0, (abs(w["film_offset_mm"]) - 1.5) / 4.0)
    w["seal_leak"] = min(1.0, max(0.0, 1.0 - bond + uncovered))
    w["plate_warp_mm"] = 0.05 + min(3.0, max(0.0, joint_c - 172.0) * 0.03)


def check_s2(w, d, look):
    look("sealer platen temperature display, C", w["platen_c"] - w["platen_sensor_off_c"], 165.0, 175.0)
    look("sealer air pressure gauge, bar", w["air_bar"] - w["gauge_off_bar"], 3.5, 4.5)
    look("well rims showing a seal ring by eye, percent", 100.0 * (1.0 - w["seal_leak"]), 90.0, 100.0)


def act_s3(w, d):
    w["spin_rpm"] = d["spin_set_rpm"]
    w["spin_s"] = d["spin_set_s"]
    rcf = 1.118e-5 * d["rotor_cm"] * w["spin_rpm"] * w["spin_rpm"]
    left = math.exp(-min(50.0, rcf * max(0.0, w["spin_s"]) / 6000.0))
    w["bubble_ul"] = max(0.0, w["air_bubble_ul"]) * left
    w["wall_ul"] = 1.0 * left


def check_s3(w, d, look):
    look("centrifuge speed display, rpm", w["spin_rpm"], 1400.0, 1600.0)
    look("bubbles seen from under the plate, ul", w["bubble_ul"], -0.5, 1.5)


def act_s4(w, d):
    w["lid_c"] = d["lid_set_c"] + w["lid_sensor_off_c"]
    w["block_c"] = d["hot_start_set_c"] + w["block_sensor_off_c"]
    w["hot_start_s"] = d["hot_start_set_s"]


def check_s4(w, d, look):
    look("cycler lid temperature display, C", w["lid_c"] - w["lid_sensor_off_c"], 102.0, 108.0)
    look("cycler block temperature display, C", w["block_c"] - w["block_sensor_off_c"], 94.0, 96.0)
    look("hot-start hold time in the run log, s", w["hot_start_s"], 170.0, 190.0, stops=False)


def act_s5(w, d):
    lag = 4.0 * (max(0.0, w["plate_warp_mm"]) + max(0.0, w["seat_gap_mm"])) + 0.6 * max(0.0, w["bubble_ul"])
    hot_c = w["block_c"] - lag
    rate = math.exp(min(50.0, max(-50.0, (hot_c - 95.0) / 5.0))) / 40.0
    d["active_frac"] = 1.0 - math.exp(-min(50.0, rate * max(0.0, w["hot_start_s"])))
    w["denature_c"] = d["denature_set_c"] + w["block_sensor_off_c"]
    w["anneal_c"] = d["anneal_set_c"] + w["block_sensor_off_c"]
    w["block_c"] = d["extend_set_c"] + w["block_sensor_off_c"]
    w["extend_s"] = d["extend_set_s"]
    w["cycles_done"] = d["cycles_set"]
    total = max(0.0, w["mix_ul"]) + max(0.0, w["template_ul"])
    leak = min(1.0, max(0.0, w["seal_leak"]))
    w["water_lost_ul"] = total * (1.0 - math.exp(-3.0 * leak))
    w["condensate_ul"] = min(0.8 * (total - w["water_lost_ul"]), max(0.0, (101.0 - w["lid_c"]) * 0.25))


def check_s5(w, d, look):
    look("cycler display at denaturation, C", w["denature_c"] - w["block_sensor_off_c"], 94.0, 96.0)
    look("cycler display at annealing, C", w["anneal_c"] - w["block_sensor_off_c"], 59.0, 61.0)
    look("cycles completed in the run log", w["cycles_done"], 31.5, 32.5)
    look("extension time in the run log, s", w["extend_s"], 28.0, 32.0, stops=False)


def act_s6(w, d):
    mix = max(0.0, w["mix_ul"])
    template = max(0.0, w["template_ul"])
    total = mix + template
    lag = 4.0 * (max(0.0, w["plate_warp_mm"]) + max(0.0, w["seat_gap_mm"])) + 0.6 * max(0.0, w["bubble_ul"])
    melt_c = w["denature_c"] - lag
    bind_c = w["anneal_c"] - 0.5 * lag
    liquid = max(0.5, total - max(0.0, w["water_lost_ul"]) - max(0.0, w["condensate_ul"]) - max(0.0, w["wall_ul"]))
    strength = (mix / liquid) / (d["mix_set_ul"] / (d["mix_set_ul"] + d["template_set_ul"]))
    f_melt = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, 89.0 - melt_c))))
    f_prime = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, bind_c - 65.0))))
    f_specific = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, (48.0 - bind_c) / 2.0))))
    f_extend = 1.0 - math.exp(-min(50.0, max(0.0, w["extend_s"]) / 8.0))
    enzyme = max(0.0, w["polymerase_activity"]) * d["active_frac"] * min(1.0, mix / d["mix_set_ul"])
    f_enzyme = enzyme / (enzyme + 0.05)
    off = (strength - 1.0) / 0.35
    f_buffer = math.exp(-min(50.0, off * off))
    d["mix_eff"] = f_melt * f_prime * f_specific * f_extend * f_enzyme * f_buffer
    salt = max(0.0, w["salt_mm"]) / max(1.0, d["dilution"]) * template / liquid
    ratio = min(1e6, salt / 2.0)
    d["sample_eff"] = d["mix_eff"] / (1.0 + ratio * ratio)
    d["cycles_run"] = min(60.0, max(0.0, w["cycles_done"]))
    loose = 1.0 / (1.0 + math.exp(min(50.0, max(-50.0, bind_c - 52.0))))
    d["smear_ng"] = 500.0 * loose * f_melt * f_extend * f_enzyme * f_buffer * min(1.0, d["cycles_run"] / 32.0)
    w["hold_c"] = d["hold_set_c"] + w["block_sensor_off_c"]
    w["block_c"] = w["hold_c"]
    w["hold_h"] = d["hold_set_h"]
    w["respin_rpm"] = d["spin_set_rpm"]


def check_s6(w, d, look):
    left = w["mix_ul"] + w["template_ul"] - w["water_lost_ul"] - w["peel_loss_ul"] + w["splash_in_ul"]
    look("cycler display during the cold hold, C", w["hold_c"] - w["block_sensor_off_c"], 8.0, 12.0, stops=False)
    look("centrifuge speed display at the second spin, rpm", w["respin_rpm"], 1400.0, 1600.0)
    look("liquid level left in the wells by eye, ul", left, 17.0, 32.0)


def act_s7(w, d):
    decay = 0.002 * math.exp(min(50.0, max(-50.0, (w["hold_c"] - 10.0) / 14.4)))
    d["product_kept"] = math.exp(-min(50.0, decay * max(0.0, w["hold_h"])))
    rcf = 1.118e-5 * d["rotor_cm"] * w["respin_rpm"] * w["respin_rpm"]
    stuck = math.exp(-min(50.0, rcf * d["spin_set_s"] / 6000.0))
    total = max(0.0, w["mix_ul"]) + max(0.0, w["template_ul"])
    hung = (max(0.0, w["condensate_ul"]) + max(0.0, w["wall_ul"])) * stuck
    d["recovered_ul"] = max(0.0, total - max(0.0, w["water_lost_ul"]) - hung)
    left = max(0.0, d["recovered_ul"] - max(0.0, w["peel_loss_ul"]) + max(0.0, w["splash_in_ul"]))
    w["aliquot_ul"] = min(left, max(0.0, d["aliquot_set_ul"] * (1.0 + w["aliquot_pipette_err"])))
    w["dye_ul"] = d["dye_set_ul"]
    w["dark_min"] = d["dark_set_min"]


def check_s7(w, d, look):
    look("liquid in the tip by eye, ul", w["aliquot_ul"], 1.3, 2.7)
    look("level in the dye plate by eye, ul", w["dye_ul"] + w["aliquot_ul"], 160.0, 240.0)
    look("bench timer for the dark incubation, min", w["dark_min"], 4.0, 15.0, stops=False)


def act_s8(w, d):
    d["dye_bound"] = 1.0 - math.exp(-min(50.0, max(0.0, w["dark_min"]) / 1.5))
    gain = max(0.0, w["lamp_gain"]) * 400.0 * d["dye_bound"]
    std_ng = max(0.0, w["std_true_ng_ul"]) * d["aliquot_set_ul"]
    room = 10.0 * d["dye_set_ul"] * max(0.0, w["dye_strength"])
    lit = std_ng * (room / (std_ng + room + 1e-9))
    d["blank_counts"] = min(65000.0, max(0.0, w["reader_background"]))
    d["std_counts"] = min(65000.0, max(0.0, w["reader_background"]) + gain * lit)
    label_ng = d["std_label_ng_ul"] * d["aliquot_set_ul"]
    d["counts_per_ng"] = max(1.0, (d["std_counts"] - d["blank_counts"]) / label_ng)


def check_s8(w, d, look):
    look("blank well fluorescence, counts", d["blank_counts"], 50.0, 1500.0)
    look("DNA standard fluorescence, counts", d["std_counts"], 15000.0, 60000.0)
    gain = max(0.0, w["lamp_gain"]) * 400.0 * d["dye_bound"]
    room = 10.0 * max(0.0, w["dye_ul"]) * max(0.0, w["dye_strength"])
    limit_ng = 50.0 * max(0.0, w["mix_ul"])
    growth = math.exp(d["cycles_run"] * math.log(1.0 + min(1.0, max(0.0, d["mix_eff"]))))
    controls = [
        ("positive control well, ng/ul", 6000.0, 12.0, 45.0),
        ("no-template control well, ng/ul", 0.0, -2.0, 5.0),
    ]
    for label, copies, low, high in controls:
        made = (copies + max(0.0, w["contam_copies"])) * growth * 3.24e-10
        made = made * (limit_ng / (made + limit_ng + 1e-9))
        conc = (made * d["product_kept"] + d["smear_ng"]) / max(0.5, d["recovered_ul"])
        ng = conc * max(0.0, w["aliquot_ul"])
        lit = ng * (room / (ng + room + 1e-9))
        counts = min(65000.0, max(0.0, w["reader_background"]) + gain * lit)
        look(label, (counts - d["blank_counts"]) / d["counts_per_ng"] / d["aliquot_set_ul"], low, high)


def result(w, d, effect):
    template_ng = max(0.0, w["dna_ng_ul"]) / max(1.0, d["dilution"]) * max(0.0, w["template_ul"])
    copies = effect * template_ng * 330.0 + max(0.0, w["contam_copies"])
    growth = math.exp(d["cycles_run"] * math.log(1.0 + min(1.0, max(0.0, d["sample_eff"]))))
    limit_ng = 50.0 * max(0.0, w["mix_ul"])
    made = copies * growth * 3.24e-10
    made = made * (limit_ng / (made + limit_ng + 1e-9))
    liquid = max(0.5, d["recovered_ul"])
    conc = (made * d["product_kept"] + d["smear_ng"] + template_ng) / liquid
    splash = max(0.0, w["splash_in_ul"])
    share = splash / (splash + liquid)
    conc = conc * (1.0 - share) + 25.0 * share
    ng = conc * max(0.0, w["aliquot_ul"])
    room = 10.0 * max(0.0, w["dye_ul"]) * max(0.0, w["dye_strength"])
    lit = ng * (room / (ng + room + 1e-9))
    clear = 1.0 - min(1.0, max(0.0, w["well_block_frac"]))
    gain = max(0.0, w["lamp_gain"]) * 400.0 * d["dye_bound"]
    counts = min(65000.0, max(0.0, w["reader_background"]) + gain * lit * clear)
    return (counts - d["blank_counts"]) / d["counts_per_ng"] / d["aliquot_set_ul"]


FLAT = 10.0
