NAME = "Agarose gel with imaging"
SUMMARY = "DNA from a treated sample is run on a 1.5% agarose gel beside a ladder and an untreated control, then photographed on a blue-light or UV imager. If the treatment works, a 1000 bp fragment is cut into two 500 bp halves that run as one faster band. The result is the amount of DNA in that cut band, in ng, estimated by densitometry against a ladder band of known mass."
STEPS = [
    {"id": "s1", "does": "Weigh agarose, boil it in 1x TAE and top the flask back up to the mark"},
    {"id": "s2", "does": "Add the DNA stain, pour the gel with a comb and pull the comb once it has set"},
    {"id": "s3", "does": "Read the DNA concentration on the spectrophotometer and dilute the samples into loading dye"},
    {"id": "s4", "does": "Load the ladder, the untreated control and the treated sample into the wells"},
    {"id": "s5", "does": "Run the gel at 100 V for 60 minutes"},
    {"id": "s6", "does": "Place the gel in the imager, switch on the lamp and focus on the live preview"},
    {"id": "s7", "does": "Take the exposure and save the image"},
    {"id": "s8", "does": "Draw boxes on the bands, subtract background and read the cut band against the ladder"},
]

def start():
    w = {
        "balance_off_g": 0.0,
        "agarose_g": 0.0,
        "boil_loss_ml": 0.0,
        "buffer_ml": 0.0,
        "tae_x": 1.0,
        "gel_pct": 0.0,
        "stain_strength": 1.0,
        "stain_x": 0.0,
        "well_hold": 1.0,
        "stock_ng_ul": 100.0,
        "rna_ng_ul": 0.0,
        "spec_off_a": 0.0,
        "pipette_gain": 1.0,
        "mix_ng_ul": 0.0,
        "load_gain": 1.0,
        "loaded_ng": 0.0,
        "ladder_ng": 0.0,
        "psu_off_v": 0.0,
        "lead_drop_v": 0.0,
        "gel_v": 0.0,
        "room_c": 22.0,
        "buffer_c": 22.0,
        "run_min": 0.0,
        "dye_mm": 0.0,
        "uncut_mm": 0.0,
        "cut_mm": 0.0,
        "band_mm": 1.0,
        "lamp_rel": 1.0,
        "lamp_even": 1.0,
        "filter_pass": 1.0,
        "focus_off_mm": 0.0,
        "exp_s": 0.0,
        "dark_counts": 200.0,
        "box_off_mm": 0.0,
        "bg_diff_counts": 0.0,
    }
    d = {
        "agarose_set_g": 1.5,
        "buffer_set_ml": 100.0,
        "stain_ul": 10.0,
        "target_ng_ul": 10.0,
        "mix_ul": 40.0,
        "a260": 0.0,
        "a280": 0.0,
        "read_ng_ul": 0.0,
        "dna_ul": 0.0,
        "load_ul": 20.0,
        "ladder_band_ng": 100.0,
        "set_v": 100.0,
        "timer_min": 60.0,
        "electrode_gap_cm": 20.0,
        "gel_len_mm": 90.0,
        "exposure_s": 2.0,
        "dark_stored": 200.0,
        "full_scale": 65535.0,
        "box_half_mm": 3.0,
        "detect_counts": 300.0,
    }
    return w, d

OWNS = {
    "s1": ["balance_off_g", "agarose_g", "boil_loss_ml", "buffer_ml", "tae_x"],
    "s2": ["gel_pct", "stain_strength", "stain_x", "well_hold"],
    "s3": ["stock_ng_ul", "rna_ng_ul", "spec_off_a", "pipette_gain", "mix_ng_ul"],
    "s4": ["load_gain", "loaded_ng", "ladder_ng"],
    "s5": ["psu_off_v", "lead_drop_v", "gel_v", "room_c", "buffer_c", "run_min", "dye_mm", "uncut_mm", "cut_mm", "band_mm"],
    "s6": ["lamp_rel", "lamp_even", "filter_pass", "focus_off_mm"],
    "s7": ["exp_s", "dark_counts"],
    "s8": ["box_off_mm", "bg_diff_counts"],
}

TYPICAL = {
    "balance_off_g": 0.01,
    "agarose_g": 0.02,
    "boil_loss_ml": 2.0,
    "buffer_ml": 2.0,
    "tae_x": 0.05,
    "gel_pct": 0.03,
    "stain_strength": 0.1,
    "stain_x": 0.1,
    "well_hold": 0.03,
    "stock_ng_ul": 5.0,
    "rna_ng_ul": 5.0,
    "spec_off_a": 0.02,
    "pipette_gain": 0.03,
    "mix_ng_ul": 0.4,
    "load_gain": 0.04,
    "loaded_ng": 8.0,
    "ladder_ng": 5.0,
    "psu_off_v": 1.0,
    "lead_drop_v": 1.0,
    "gel_v": 1.0,
    "room_c": 1.5,
    "buffer_c": 2.0,
    "run_min": 1.0,
    "dye_mm": 1.0,
    "uncut_mm": 0.5,
    "cut_mm": 0.5,
    "band_mm": 0.1,
    "lamp_rel": 0.05,
    "lamp_even": 0.05,
    "filter_pass": 0.03,
    "focus_off_mm": 0.2,
    "exp_s": 0.02,
    "dark_counts": 20.0,
    "box_off_mm": 0.3,
    "bg_diff_counts": 150.0,
}

DRIFTS = ["balance_off_g", "tae_x", "stain_x", "spec_off_a", "psu_off_v", "lead_drop_v", "room_c", "buffer_c", "band_mm", "lamp_rel", "lamp_even", "focus_off_mm", "dark_counts"]

def act_s1(w, d):
    w["agarose_g"] = max(0.0, d["agarose_set_g"] - w["balance_off_g"])
    w["buffer_ml"] = max(1.0, d["buffer_set_ml"] - w["boil_loss_ml"])

def check_s1(w, d, look):
    look("balance display, g", w["agarose_g"] + w["balance_off_g"], 1.45, 1.55)
    look("flask level against the graduation after topping up, ml", w["buffer_ml"], 90.0, 110.0)

def act_s2(w, d):
    volume = max(1.0, w["buffer_ml"])
    w["gel_pct"] = 100.0 * w["agarose_g"] / volume
    w["stain_x"] = d["stain_ul"] * w["stain_strength"] * 10.0 / volume

def act_s3(w, d):
    d["a260"] = w["stock_ng_ul"] / 50.0 + w["rna_ng_ul"] / 40.0 + w["spec_off_a"]
    d["a280"] = w["stock_ng_ul"] / 50.0 / 1.8 + w["rna_ng_ul"] / 40.0 / 2.1 + w["spec_off_a"]
    d["read_ng_ul"] = d["a260"] * 50.0
    d["dna_ul"] = min(35.0, d["target_ng_ul"] * d["mix_ul"] / max(1.0, d["read_ng_ul"]))
    w["mix_ng_ul"] = max(0.0, w["stock_ng_ul"] * d["dna_ul"] * w["pipette_gain"] / d["mix_ul"])

def check_s3(w, d, look):
    look("spectrophotometer DNA concentration, ng/ul", d["read_ng_ul"], 30.0, 300.0)
    look("spectrophotometer A260/A280 ratio", d["a260"] / max(0.001, d["a280"]), 1.7, 2.0)

def act_s4(w, d):
    w["loaded_ng"] = max(0.0, w["mix_ng_ul"] * d["load_ul"] * w["load_gain"] * w["well_hold"])
    w["ladder_ng"] = d["ladder_band_ng"]

def check_s4(w, d, look):
    look("dyed sample sitting in the well, judged by eye, ul", d["load_ul"] * w["load_gain"] * w["well_hold"], 13.0, 24.0)

def act_s5(w, d):
    w["gel_v"] = max(0.0, d["set_v"] + w["psu_off_v"] - w["lead_drop_v"])
    w["run_min"] = d["timer_min"]
    salt = max(0.0, w["tae_x"])
    w["buffer_c"] = w["room_c"] + 5.0 * (w["gel_v"] / 100.0) ** 2 * salt
    field = w["gel_v"] / d["electrode_gap_cm"]
    warm = max(0.1, 1.0 + 0.02 * (w["buffer_c"] - 25.0))
    carry = 1.05 * salt / (salt + 0.05)
    free_mm = 10.0 * 3.2e-4 * field * w["run_min"] * 60.0 * warm * carry
    w["dye_mm"] = free_mm * 10.0 ** (-0.08 * w["gel_pct"])
    w["uncut_mm"] = free_mm * 10.0 ** (-0.18 * w["gel_pct"])
    w["cut_mm"] = free_mm * 10.0 ** (-0.11 * w["gel_pct"])
    w["band_mm"] = 1.0 + 0.1 * max(0.0, w["buffer_c"] - 40.0) + max(0.0, w["loaded_ng"] - 400.0) / 200.0

def check_s5(w, d, look):
    look("power supply voltage display, V", w["gel_v"] + w["lead_drop_v"] - w["psu_off_v"], 98.0, 102.0)
    amps = 80.0 * w["gel_v"] / 100.0 * w["tae_x"] * (1.0 + 0.02 * (w["buffer_c"] - 25.0))
    look("power supply current display, mA", amps, 50.0, 130.0)
    look("dye front distance from the wells by ruler, mm", w["dye_mm"], 32.0, 60.0)

def act_s6(w, d):
    pass

def check_s6(w, d, look):
    look("width of a ladder band on the live preview, mm", math.sqrt(w["band_mm"] ** 2 + w["focus_off_mm"] ** 2), 0.5, 2.0)

def act_s7(w, d):
    w["exp_s"] = d["exposure_s"]

def check_s7(w, d, look):
    stain = max(0.0, w["stain_x"])
    light = max(0.0, w["lamp_rel"] * w["filter_pass"] * w["exp_s"])
    gain = 60.0 * light * 1.5 * stain / (stain + 0.5)
    width = max(0.1, math.sqrt(w["band_mm"] ** 2 + w["focus_off_mm"] ** 2))
    glow = 1000.0 * light * stain
    brightest = max(gain * w["ladder_ng"], gain * w["loaded_ng"] * w["lamp_even"]) / width
    raw = min(d["full_scale"], brightest + glow + w["dark_counts"])
    look("brightest pixel reported by the imaging software, counts", raw - d["dark_stored"], 4000.0, 60000.0)
    look("exposure time saved with the image, s", d["exposure_s"], 0.5, 10.0, stops=False)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    stain = max(0.0, w["stain_x"])
    light = max(0.0, w["lamp_rel"] * w["filter_pass"] * w["exp_s"])
    gain = 60.0 * light * 1.5 * stain / (stain + 0.5)
    width = max(0.1, math.sqrt(w["band_mm"] ** 2 + w["focus_off_mm"] ** 2))
    room = max(0.0, d["full_scale"] - w["dark_counts"] - 1000.0 * light * stain)
    ladder = min(room, gain * w["ladder_ng"] / width)
    control = min(room, gain * w["loaded_ng"] * w["lamp_even"] / width)
    look("ladder reference band above local background, counts", ladder, 2000.0, 60000.0)
    look("uncut control band read against the ladder, ng", d["ladder_band_ng"] * control / max(1.0, ladder), 120.0, 280.0, stops=False)

def result(w, d, effect):
    stain = max(0.0, w["stain_x"])
    light = max(0.0, w["lamp_rel"] * w["filter_pass"] * w["exp_s"])
    gain = 60.0 * light * 1.5 * stain / (stain + 0.5)
    width = max(0.1, math.sqrt(w["band_mm"] ** 2 + w["focus_off_mm"] ** 2))
    room = max(0.0, d["full_scale"] - w["dark_counts"] - 1000.0 * light * stain)
    ladder = min(room, gain * w["ladder_ng"] / width)
    cut_ng = w["loaded_ng"] * (0.03 + 0.8 * effect)
    cut = min(room, gain * cut_ng * w["lamp_even"] / width) - w["bg_diff_counts"]
    if ladder < d["detect_counts"] or cut < d["detect_counts"]:
        return 0.0
    if w["cut_mm"] > d["gel_len_mm"]:
        return 0.0
    resolution = (w["cut_mm"] - w["uncut_mm"]) / (4.0 * width)
    resolved = min(1.0, max(0.0, (resolution - 0.3) / 0.3))
    scale = math.sqrt(2.0) * width
    inside = 0.5 * (math.erf((d["box_half_mm"] - w["box_off_mm"]) / scale) + math.erf((d["box_half_mm"] + w["box_off_mm"]) / scale))
    return d["ladder_band_ng"] * cut / ladder * resolved * inside

FLAT = 60.0
