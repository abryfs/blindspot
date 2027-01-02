NAME = "SPRI bead cleanup on a magnet"
SUMMARY = "DNA in a 50 ul sample is bound to paramagnetic beads in a PEG and salt mix, held on a magnet, washed with ethanol and eluted into a small volume of buffer. The eluate is read on a benchtop fluorometer calibrated with two standards. The result is the percentage of the input DNA recovered, worked out from the entered input concentration and the set volumes."
STEPS = [
    {"id": "s1", "does": "Take the bead reagent from the fridge, let it stand at room temperature for 30 min and vortex it"},
    {"id": "s2", "does": "Pipette 50 ul of DNA sample into the well"},
    {"id": "s3", "does": "Add 90 ul of beads (1.8x) and mix by pipetting"},
    {"id": "s4", "does": "Incubate off the magnet for 5 min by the bench timer"},
    {"id": "s5", "does": "Put the plate on the magnet for 5 min until the liquid is clear"},
    {"id": "s6", "does": "Remove the supernatant, wash twice with 200 ul of 80 percent ethanol and take off the last ethanol"},
    {"id": "s7", "does": "Air dry the pellet on the magnet for 5 min"},
    {"id": "s8", "does": "Resuspend the beads in 25 ul of elution buffer off the magnet, wait 2 min, return to the magnet and transfer the eluate"},
    {"id": "s9", "does": "Read two standards and then 2 ul of eluate on the fluorometer and work out the recovery"},
]

def start():
    w = {
        "room_c": 21.0,
        "room_thermometer_off_c": 0.0,
        "bead_stand_error_min": 0.0,
        "bead_temp_c": 4.0,
        "bead_evenness": 1.0,
        "bead_capacity_rel": 1.0,
        "sample_ul": 0.0,
        "p200_gain": 1.0,
        "stock_ng_ul": 20.0,
        "bead_ul": 0.0,
        "bead_draw_frac": 1.0,
        "bead_drawn_conc_rel": 0.0,
        "mix_evenness": 1.0,
        "incubation_min": 0.0,
        "incubation_late_min": 0.0,
        "timer_rate": 1.0,
        "well_temp_c": 21.0,
        "magnet_min": 0.0,
        "magnet_pull_rel": 1.0,
        "plate_seat_gap_mm": 0.0,
        "supernatant_left_ul": 2.0,
        "pellet_lost_frac": 0.02,
        "ethanol_frac": 0.80,
        "ethanol_ul": 0.0,
        "ethanol_left_ul": 3.0,
        "dry_min": 0.0,
        "dry_late_min": 0.0,
        "airflow_rel": 1.0,
        "elution_ul": 0.0,
        "elute_resuspended_frac": 0.97,
        "elute_min": 0.0,
        "buffer_ph": 8.0,
        "eluate_bead_carry_frac": 0.01,
        "assay_ul": 0.0,
        "p20_gain": 1.0,
        "dye_strength_rel": 1.0,
        "qubit_gain": 1.0,
        "std_high_ng_ul": 10.0,
        "tube_background_rfu": 50.0,
        "assay_tube_extra_rfu": 0.0,
    }
    d = {
        "bead_stand_set_min": 30.0,
        "sample_set_ul": 50.0,
        "stock_entered_ng_ul": 20.0,
        "bead_set_ul": 90.0,
        "incubation_set_min": 5.0,
        "magnet_set_min": 5.0,
        "ethanol_set_ul": 200.0,
        "dry_set_min": 5.0,
        "elution_set_ul": 25.0,
        "elute_set_min": 2.0,
        "assay_set_ul": 2.0,
        "std_set_ul": 10.0,
        "std_entered_ng_ul": 10.0,
        "dna_in_well_ng": 0.0,
        "bound_frac": 0.0,
        "settled_frac": 0.0,
        "washed_frac": 0.0,
        "salt_left_ul": 0.0,
        "ethanol_remaining_ul": 0.0,
        "overdry_factor": 0.0,
        "eluate_ng_ul": 0.0,
        "std_low_rfu": 0.0,
        "std_high_rfu": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["room_c", "room_thermometer_off_c", "bead_stand_error_min", "bead_temp_c", "bead_evenness", "bead_capacity_rel"],
    "s2": ["sample_ul", "p200_gain", "stock_ng_ul"],
    "s3": ["bead_ul", "bead_draw_frac", "bead_drawn_conc_rel", "mix_evenness"],
    "s4": ["incubation_min", "incubation_late_min", "timer_rate", "well_temp_c"],
    "s5": ["magnet_min", "magnet_pull_rel", "plate_seat_gap_mm"],
    "s6": ["supernatant_left_ul", "pellet_lost_frac", "ethanol_frac", "ethanol_ul", "ethanol_left_ul"],
    "s7": ["dry_min", "dry_late_min", "airflow_rel"],
    "s8": ["elution_ul", "elute_resuspended_frac", "elute_min", "buffer_ph", "eluate_bead_carry_frac"],
    "s9": ["assay_ul", "p20_gain", "dye_strength_rel", "qubit_gain", "std_high_ng_ul", "tube_background_rfu", "assay_tube_extra_rfu"],
}

TYPICAL = {
    "room_c": 1.0,
    "room_thermometer_off_c": 0.5,
    "bead_stand_error_min": 3.0,
    "bead_temp_c": 1.0,
    "bead_evenness": 0.05,
    "bead_capacity_rel": 0.05,
    "sample_ul": 0.8,
    "p200_gain": 0.01,
    "stock_ng_ul": 1.0,
    "bead_ul": 2.0,
    "bead_draw_frac": 0.02,
    "bead_drawn_conc_rel": 0.05,
    "mix_evenness": 0.03,
    "incubation_min": 0.3,
    "incubation_late_min": 0.5,
    "timer_rate": 0.002,
    "well_temp_c": 1.0,
    "magnet_min": 0.3,
    "magnet_pull_rel": 0.05,
    "plate_seat_gap_mm": 0.2,
    "supernatant_left_ul": 1.0,
    "pellet_lost_frac": 0.02,
    "ethanol_frac": 0.02,
    "ethanol_ul": 4.0,
    "ethanol_left_ul": 1.0,
    "dry_min": 0.5,
    "dry_late_min": 0.5,
    "airflow_rel": 0.1,
    "elution_ul": 0.5,
    "elute_resuspended_frac": 0.02,
    "elute_min": 0.2,
    "buffer_ph": 0.1,
    "eluate_bead_carry_frac": 0.01,
    "assay_ul": 0.05,
    "p20_gain": 0.015,
    "dye_strength_rel": 0.03,
    "qubit_gain": 0.01,
    "std_high_ng_ul": 0.2,
    "tube_background_rfu": 5.0,
    "assay_tube_extra_rfu": 5.0,
}

DRIFTS = ["room_c", "bead_temp_c", "bead_evenness", "p200_gain", "well_temp_c", "plate_seat_gap_mm", "airflow_rel", "qubit_gain"]

def act_s1(w, d):
    stand = min(500.0, max(0.0, d["bead_stand_set_min"] + w["bead_stand_error_min"]))
    w["bead_temp_c"] = w["room_c"] + (w["bead_temp_c"] - w["room_c"]) * math.exp(-stand / 8.0)

def check_s1(w, d, look):
    look("room thermometer, C", w["room_c"] + w["room_thermometer_off_c"], 18.0, 26.0)
    look("bead bottle evenly brown by eye, 0 to 1", w["bead_evenness"], 0.7, 1.3)

def act_s2(w, d):
    w["sample_ul"] = d["sample_set_ul"] * w["p200_gain"]

def check_s2(w, d, look):
    look("sample level in the well by eye, ul", 5.0 * round(w["sample_ul"] / 5.0), 40.0, 60.0)

def act_s3(w, d):
    w["bead_ul"] = d["bead_set_ul"] * w["p200_gain"] * w["bead_draw_frac"]
    w["bead_drawn_conc_rel"] = w["bead_evenness"] * w["bead_capacity_rel"]

def check_s3(w, d, look):
    look("total level in the well by eye, ul", 10.0 * round((w["sample_ul"] + w["bead_ul"]) / 10.0), 110.0, 170.0)
    look("mix evenly brown by eye, 0 to 1", w["mix_evenness"], 0.7, 1.3)

def act_s4(w, d):
    w["incubation_min"] = d["incubation_set_min"] / max(0.05, w["timer_rate"]) + w["incubation_late_min"]
    sample = max(0.0, w["sample_ul"])
    beads = max(0.0, w["bead_ul"])
    w["well_temp_c"] = (sample * w["room_c"] + beads * w["bead_temp_c"]) / max(1e-6, sample + beads)

def check_s4(w, d, look):
    look("bench timer at the end of binding, min", w["incubation_min"] * w["timer_rate"], 4.5, 10.0)

def act_s5(w, d):
    ratio = max(0.0, w["bead_ul"]) / max(1e-6, w["sample_ul"])
    ratio_f = min(1.0, max(0.0, (ratio - 0.4) / 0.8))
    held = min(500.0, max(0.0, w["incubation_min"]))
    time_f = 1.0 - math.exp(-held / 1.2)
    cold = max(0.0, 18.0 - w["well_temp_c"])
    hot = max(0.0, w["well_temp_c"] - 30.0)
    temp_f = max(0.0, 1.0 - 0.03 * cold - 0.03 * hot)
    bead_amount = max(0.0, w["bead_ul"]) / d["bead_set_ul"] * max(0.0, w["bead_drawn_conc_rel"])
    bead_f = min(1.0, 2.5 * bead_amount)
    mix_f = min(1.0, max(0.0, w["mix_evenness"]))
    d["bound_frac"] = ratio_f * time_f * temp_f * bead_f * mix_f
    d["dna_in_well_ng"] = max(0.0, w["sample_ul"]) * max(0.0, w["stock_ng_ul"])
    w["magnet_min"] = d["magnet_set_min"] / max(0.05, w["timer_rate"])

def check_s5(w, d, look):
    gap = min(200.0, max(0.0, w["plate_seat_gap_mm"]))
    pull = max(0.0, w["magnet_pull_rel"]) * math.exp(-gap / 2.0)
    settle = min(500.0, max(0.0, w["magnet_min"]) * pull / 0.8)
    look("bench timer on the magnet, min", w["magnet_min"] * w["timer_rate"], 4.5, 10.0)
    look("cloudiness of the liquid by eye, 0 to 1", math.exp(-settle), 0.0, 0.15)

def act_s6(w, d):
    gap = min(200.0, max(0.0, w["plate_seat_gap_mm"]))
    pull = max(0.0, w["magnet_pull_rel"]) * math.exp(-gap / 2.0)
    settle = min(500.0, max(0.0, w["magnet_min"]) * pull / 0.8)
    d["settled_frac"] = 1.0 - math.exp(-settle)
    w["ethanol_ul"] = d["ethanol_set_ul"] * w["p200_gain"]

def check_s6(w, d, look):
    kept = d["settled_frac"] * (1.0 - min(1.0, max(0.0, w["pellet_lost_frac"])))
    look("brown pellet still in place by eye, 0 to 1", kept, 0.7, 1.0)
    look("ethanol left in the well by eye, ul", float(round(w["ethanol_left_ul"])), 0.0, 8.0)

def act_s7(w, d):
    lost = min(1.0, max(0.0, w["pellet_lost_frac"]))
    dissolved = min(1.0, 4.0 * max(0.0, 0.70 - w["ethanol_frac"]))
    d["washed_frac"] = (1.0 - lost) * (1.0 - dissolved)
    d["salt_left_ul"] = max(0.0, w["supernatant_left_ul"]) / (1.0 + max(0.0, w["ethanol_ul"]) / 10.0)
    w["dry_min"] = d["dry_set_min"] / max(0.05, w["timer_rate"]) + w["dry_late_min"]

def check_s7(w, d, look):
    rate = max(0.01, w["airflow_rel"] * max(0.1, 1.0 + 0.03 * (w["room_c"] - 21.0)))
    left = max(0.0, w["ethanol_left_ul"])
    dried = max(0.0, w["dry_min"])
    if left - rate * dried > 0.3:
        surface = 0.0
    elif dried - left / rate > 8.0:
        surface = 2.0
    else:
        surface = 1.0
    look("bench timer at the end of drying, min", w["dry_min"] * w["timer_rate"], 4.0, 8.0)
    look("pellet surface by eye, 0 shiny 1 matte 2 cracked", surface, 0.5, 1.5)

def act_s8(w, d):
    rate = max(0.01, w["airflow_rel"] * max(0.1, 1.0 + 0.03 * (w["room_c"] - 21.0)))
    left = max(0.0, w["ethanol_left_ul"])
    dried = max(0.0, w["dry_min"])
    d["ethanol_remaining_ul"] = max(0.0, left - rate * dried)
    over = max(0.0, dried - left / rate)
    d["overdry_factor"] = max(0.1, 1.0 - 0.04 * max(0.0, over - 4.0))
    w["elution_ul"] = d["elution_set_ul"] * w["p200_gain"]
    w["elute_min"] = d["elute_set_min"] / max(0.05, w["timer_rate"])

def check_s8(w, d, look):
    look("bench timer at the end of elution, min", w["elute_min"] * w["timer_rate"], 1.8, 5.0)
    look("eluate level by eye, ul", 5.0 * round(w["elution_ul"] / 5.0), 20.0, 30.0)
    look("brown tint in the eluate by eye, 0 to 1", w["eluate_bead_carry_frac"], 0.0, 0.10)

def act_s9(w, d):
    volume = max(0.0, w["elution_ul"])
    total = max(0.5, volume + d["ethanol_remaining_ul"])
    cover_f = min(1.0, volume / 15.0)
    salt_f = max(0.0, 1.0 - 2.0 * d["salt_left_ul"] / total)
    ethanol_f = max(0.0, 1.0 - 2.0 * d["ethanol_remaining_ul"] / total)
    soak = min(500.0, max(0.0, w["elute_min"]))
    soak_f = 1.0 - math.exp(-soak / 0.5)
    ph_f = max(0.0, 1.0 - 0.3 * max(0.0, 7.0 - w["buffer_ph"]))
    mix_f = min(1.0, max(0.0, w["elute_resuspended_frac"]))
    carry_f = 1.0 - min(1.0, max(0.0, w["eluate_bead_carry_frac"]))
    released = cover_f * salt_f * ethanol_f * soak_f * ph_f * mix_f * carry_f * d["overdry_factor"]
    on_beads = d["dna_in_well_ng"] * d["bound_frac"] * d["settled_frac"] * d["washed_frac"]
    d["eluate_ng_ul"] = on_beads * released / total
    w["assay_ul"] = d["assay_set_ul"] * w["p20_gain"]
    dye = max(0.0, w["dye_strength_rel"])
    std_ng = max(0.0, w["std_high_ng_ul"]) * max(0.0, d["std_set_ul"] * w["p20_gain"])
    d["std_low_rfu"] = w["qubit_gain"] * w["tube_background_rfu"]
    d["std_high_rfu"] = w["qubit_gain"] * (w["tube_background_rfu"] + 20.0 * dye * min(std_ng, 150.0 * dye))

def check_s9(w, d, look):
    look("fluorometer standard 1, RFU", d["std_low_rfu"], 20.0, 100.0)
    look("fluorometer standard 2, RFU", d["std_high_rfu"], 1200.0, 3000.0)

def result(w, d, effect):
    dye = max(0.0, w["dye_strength_rel"])
    tube_ng = effect * d["eluate_ng_ul"] * max(0.0, w["assay_ul"])
    clear = 1.0 - min(1.0, max(0.0, w["eluate_bead_carry_frac"]))
    light = 20.0 * dye * min(tube_ng, 150.0 * dye) * clear
    sample_rfu = w["qubit_gain"] * (w["tube_background_rfu"] + w["assay_tube_extra_rfu"] + light)
    span = d["std_high_rfu"] - d["std_low_rfu"]
    if span < 1e-6:
        return 0.0
    read_ng = (sample_rfu - d["std_low_rfu"]) / span * d["std_entered_ng_ul"] * d["std_set_ul"]
    read_ng = min(150.0, max(0.0, read_ng))
    eluate_read_ng_ul = read_ng / d["assay_set_ul"]
    input_ng = d["stock_entered_ng_ul"] * d["sample_set_ul"]
    return 100.0 * eluate_read_ng_ul * d["elution_set_ul"] / input_ng

FLAT = 50.0
