NAME = "Agarose gel digest assay"
SUMMARY = "Plasmid DNA treated with a cutting enzyme is run beside an uncut control on a 1 percent agarose gel, stained and photographed in a gel imager. The result is the background-corrected brightness of the released 1000 bp fragment, treated lane minus uncut lane, in thousands of counts times mm. A clear band means the enzyme cut the plasmid."
STEPS = [
    {"id": "s1", "does": "Measure the DNA concentration of the samples on the microvolume spectrophotometer"},
    {"id": "s2", "does": "Dilute the TAE buffer stock to 1x and weigh the agarose"},
    {"id": "s3", "does": "Melt the agarose in buffer, pour the gel, let it set and pull the comb"},
    {"id": "s4", "does": "Mix samples with loading dye and pipette 500 ng into each well, with a ladder alongside"},
    {"id": "s5", "does": "Run the gel at 100 V for 60 minutes"},
    {"id": "s6", "does": "Stain the gel in diluted fluorescent DNA stain for 30 minutes"},
    {"id": "s7", "does": "Photograph the gel in the imager through the emission filter"},
    {"id": "s8", "does": "Place boxes at the 1000 bp ladder position and read the band brightness in both lanes"}
]

def start():
    w = {
        "dna_ng_ul": 50.0,
        "residue_a260": 0.0,
        "balance_off_g": 0.0,
        "agarose_g": 0.0,
        "stock_x": 50.0,
        "buffer_x": 0.0,
        "water_lost_ml": 2.0,
        "gel_ml": 0.0,
        "well_hold": 1.0,
        "pipette_off_ul": 0.0,
        "loaded_ul": 0.0,
        "sample_sunk": 1.0,
        "supply_off_v": 0.0,
        "lead_ohm": 5.0,
        "buffer_c": 22.0,
        "run_min": 0.0,
        "band_mm": 0.0,
        "band_sigma_mm": 0.8,
        "lane_skew_mm": 0.0,
        "stain_stock_x": 10000.0,
        "stain_x": 0.0,
        "stain_min": 0.0,
        "stain_bound": 0.0,
        "lamp_rel": 1.0,
        "filter_pass": 1.0,
        "focus_blur_mm": 0.2,
        "exposure_s": 0.0,
        "camera_dark": 300.0,
        "stray_counts": 0.0,
        "box_slip_mm": 0.0,
        "background_tilt": 0.0
    }
    d = {
        "conc_read": 0.0,
        "target_ng": 500.0,
        "dial_ul": 0.0,
        "set_agarose_g": 1.0,
        "stock_ml": 20.0,
        "buffer_total_ml": 1000.0,
        "set_gel_ml": 100.0,
        "set_v": 100.0,
        "set_run_min": 60.0,
        "stain_ul": 10.0,
        "stain_bath_ul": 100000.0,
        "set_stain_min": 30.0,
        "set_exposure_s": 1.0,
        "box_mm": 0.0,
        "box_half_mm": 3.0
    }
    return w, d

OWNS = {
    "s1": ["dna_ng_ul", "residue_a260"],
    "s2": ["balance_off_g", "agarose_g", "stock_x", "buffer_x"],
    "s3": ["water_lost_ml", "gel_ml", "well_hold"],
    "s4": ["pipette_off_ul", "loaded_ul", "sample_sunk"],
    "s5": ["supply_off_v", "lead_ohm", "buffer_c", "run_min", "band_mm", "band_sigma_mm", "lane_skew_mm"],
    "s6": ["stain_stock_x", "stain_x", "stain_min", "stain_bound"],
    "s7": ["lamp_rel", "filter_pass", "focus_blur_mm", "exposure_s", "camera_dark", "stray_counts"],
    "s8": ["box_slip_mm", "background_tilt"]
}

TYPICAL = {
    "dna_ng_ul": 2.0,
    "residue_a260": 0.03,
    "balance_off_g": 0.01,
    "agarose_g": 0.01,
    "stock_x": 1.0,
    "buffer_x": 0.03,
    "water_lost_ml": 1.0,
    "gel_ml": 1.5,
    "well_hold": 0.03,
    "pipette_off_ul": 0.2,
    "loaded_ul": 0.2,
    "sample_sunk": 0.03,
    "supply_off_v": 1.0,
    "lead_ohm": 5.0,
    "buffer_c": 1.5,
    "run_min": 1.0,
    "band_mm": 1.0,
    "band_sigma_mm": 0.1,
    "lane_skew_mm": 0.4,
    "stain_stock_x": 500.0,
    "stain_x": 0.05,
    "stain_min": 2.0,
    "stain_bound": 0.03,
    "lamp_rel": 0.05,
    "filter_pass": 0.03,
    "focus_blur_mm": 0.1,
    "exposure_s": 0.01,
    "camera_dark": 20.0,
    "stray_counts": 50.0,
    "box_slip_mm": 0.3,
    "background_tilt": 50.0
}

DRIFTS = ["buffer_x", "buffer_c", "band_sigma_mm", "stain_bound"]

def act_s1(w, d):
    d["conc_read"] = 50.0 * (w["dna_ng_ul"] / 50.0 + w["residue_a260"])

def check_s1(w, d, look):
    a260 = w["dna_ng_ul"] / 50.0 + w["residue_a260"]
    a280 = w["dna_ng_ul"] / 50.0 / 1.85 + 1.2 * w["residue_a260"]
    ratio = a260 / a280 if a280 > 0.001 else 0.0
    look("spectrophotometer DNA concentration, ng/ul", 50.0 * a260, 35.0, 70.0)
    look("spectrophotometer 260/280 ratio", ratio, 1.7, 2.0)

def act_s2(w, d):
    w["agarose_g"] = max(0.0, d["set_agarose_g"] - w["balance_off_g"])
    w["buffer_x"] = max(0.0, w["stock_x"] * d["stock_ml"] / d["buffer_total_ml"])

def check_s2(w, d, look):
    look("balance display, g agarose", w["agarose_g"] + w["balance_off_g"], 0.97, 1.03)

def act_s3(w, d):
    w["gel_ml"] = max(0.0, d["set_gel_ml"] - w["water_lost_ml"])

def check_s3(w, d, look):
    look("molten gel level against the flask marks, ml", w["gel_ml"], 85.0, 110.0)

def act_s4(w, d):
    wanted = d["target_ng"] / max(d["conc_read"], 1.0)
    d["dial_ul"] = min(20.0, max(1.0, wanted))
    w["loaded_ul"] = max(0.0, d["dial_ul"] + w["pipette_off_ul"])

def check_s4(w, d, look):
    look("volume shown on the pipette, ul", d["dial_ul"], 5.0, 15.0)
    seen = 1.0 if w["sample_sunk"] * w["well_hold"] > 0.4 and w["loaded_ul"] > 2.0 else 0.0
    look("blue dye seen lying in the sample wells, 1 yes 0 no", seen, 1.0, 1.0)

def act_s5(w, d):
    w["run_min"] = d["set_run_min"]
    volts = d["set_v"] + w["supply_off_v"]
    siemens = max(1e-9, w["buffer_x"] * max(0.1, 1.0 + 0.02 * (w["buffer_c"] - 25.0)) / 1250.0)
    tank_ohm = 1.0 / siemens
    lead = max(0.0, w["lead_ohm"])
    amps = volts / (tank_ohm + lead)
    gel_volts = amps * tank_ohm
    watts = abs(amps * gel_volts)
    w["buffer_c"] = min(100.0, w["buffer_c"] + watts)
    pct = 100.0 * w["agarose_g"] / max(1.0, w["gel_ml"])
    pct = min(20.0, max(0.0, pct))
    warm = max(0.1, 1.0 + 0.02 * (w["buffer_c"] - 30.0))
    minutes = max(0.0, w["run_min"])
    w["band_mm"] = 45.0 * gel_volts / 100.0 * minutes / 60.0 * math.exp(-0.6 * (pct - 1.0)) * warm
    smear = 0.5 * max(0.0, w["buffer_c"] - 60.0)
    if pct < 0.4:
        smear = smear + 5.0
    w["band_sigma_mm"] = max(0.1, w["band_sigma_mm"]) + 0.2 * minutes / 60.0 + smear

def check_s5(w, d, look):
    volts = d["set_v"] + w["supply_off_v"]
    siemens = max(1e-9, w["buffer_x"] * max(0.1, 1.0 + 0.02 * (w["buffer_c"] - 25.0)) / 1250.0)
    amps = volts / (1.0 / siemens + max(0.0, w["lead_ohm"]))
    look("power supply voltage display, V", volts - w["supply_off_v"], 98.0, 102.0)
    look("power supply current display, mA", 1000.0 * amps, 60.0, 120.0)
    look("blue dye front from the wells by ruler, mm", 1.5 * w["band_mm"], 50.0, 85.0)

def act_s6(w, d):
    w["stain_x"] = max(0.0, w["stain_stock_x"] * d["stain_ul"] / d["stain_bath_ul"])
    w["stain_min"] = d["set_stain_min"]
    minutes = max(0.0, w["stain_min"])
    w["stain_bound"] = (1.0 - math.exp(-min(50.0, minutes / 12.0))) * w["stain_x"] / (w["stain_x"] + 0.3)
    w["band_sigma_mm"] = w["band_sigma_mm"] + 0.004 * minutes

def check_s6(w, d, look):
    look("bench timer at the end of staining, min", w["stain_min"], 25.0, 40.0)

def act_s7(w, d):
    w["exposure_s"] = d["set_exposure_s"]

def check_s7(w, d, look):
    light = max(0.0, w["lamp_rel"]) * max(0.0, w["filter_pass"]) * max(0.0, w["exposure_s"])
    sigma = max(0.1, w["band_sigma_mm"])
    blur = w["focus_blur_mm"]
    width = math.sqrt(sigma * sigma + blur * blur)
    ng = max(0.0, w["dna_ng_ul"]) * max(0.0, w["loaded_ul"]) * max(0.0, w["well_hold"]) * max(0.0, w["sample_sunk"])
    on_gel = 1.0 if 3.0 < w["band_mm"] < 95.0 else 0.0
    base = w["camera_dark"] + w["stray_counts"] + 1500.0 * max(0.0, w["stain_x"]) * light
    peak = 115.0 * ng * on_gel * max(0.0, w["stain_bound"]) * light / width
    look("brightest pixel in the image, counts", min(65535.0, max(0.0, base + peak)), 8000.0, 65000.0)
    look("empty gel background in the image, counts", min(65535.0, max(0.0, base)), 500.0, 6000.0, stops=False)

def act_s8(w, d):
    d["box_mm"] = w["band_mm"]

def check_s8(w, d, look):
    light = max(0.0, w["lamp_rel"]) * max(0.0, w["filter_pass"]) * max(0.0, w["exposure_s"])
    on_gel = 1.0 if 3.0 < w["band_mm"] < 95.0 else 0.0
    ladder = 60.0 * 115.0 * max(0.0, w["stain_bound"]) * light * on_gel * 2.507 / 1000.0
    look("ladder 1000 bp band distance in the image, mm", d["box_mm"], 35.0, 58.0)
    look("ladder 1000 bp band brightness, thousand counts mm", ladder, 6.0, 25.0, stops=False)

def result(w, d, effect):
    light = max(0.0, w["lamp_rel"]) * max(0.0, w["filter_pass"]) * max(0.0, w["exposure_s"])
    sigma = max(0.1, w["band_sigma_mm"])
    blur = w["focus_blur_mm"]
    width = math.sqrt(sigma * sigma + blur * blur)
    ng = max(0.0, w["dna_ng_ul"]) * max(0.0, w["loaded_ul"]) * max(0.0, w["well_hold"]) * max(0.0, w["sample_sunk"])
    fragment_ng = 0.25 * ng * effect
    on_gel = 1.0 if 3.0 < w["band_mm"] < 95.0 else 0.0
    base = w["camera_dark"] + w["stray_counts"] + 1500.0 * max(0.0, w["stain_x"]) * light
    headroom = min(65535.0, max(0.0, 65535.0 - base))
    peak = 115.0 * fragment_ng * on_gel * max(0.0, w["stain_bound"]) * light / width
    peak = min(peak, headroom)
    gap = 0.45 * w["band_mm"] / (4.0 * width)
    resolved = 1.0 - math.exp(-min(50.0, gap * gap))
    off = w["band_mm"] + w["lane_skew_mm"] - (d["box_mm"] + w["box_slip_mm"])
    half = d["box_half_mm"]
    spread = width * math.sqrt(2.0)
    caught = 0.5 * (math.erf((half - off) / spread) + math.erf((half + off) / spread))
    band = peak * width * 2.507 * caught * resolved
    return (band + w["background_tilt"] * 2.0 * half) / 1000.0

FLAT = 10.0
