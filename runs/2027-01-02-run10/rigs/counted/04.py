NAME = "Automated capillary western"
SUMMARY = "Control and treated cell lysates are quantified, denatured and run in an automated capillary western instrument, which separates the proteins by size, fixes them to the capillary wall with UV and probes them with antibodies. The target protein is read by chemiluminescence and a loading control by near-infrared fluorescence in the same capillary. The result is the fold change of the normalised target peak area, treated over control."
STEPS = [
    {"id": "s1", "does": "Measure the protein in both lysates by BCA assay and dilute each to 1 mg/ml"},
    {"id": "s2", "does": "Add fluorescent master mix with DTT and denature at 95 C for 5 minutes"},
    {"id": "s3", "does": "Pipette samples, antibodies, luminol-peroxide and wash buffer into the assay plate"},
    {"id": "s4", "does": "Spin the plate to clear bubbles and load the plate and capillary cartridge"},
    {"id": "s5", "does": "Instrument draws matrix and sample into the capillaries and separates at 375 V for 25 minutes"},
    {"id": "s6", "does": "Instrument fixes the proteins to the capillary wall with UV and washes out the matrix"},
    {"id": "s7", "does": "Instrument incubates with primary then secondary antibodies, with washes"},
    {"id": "s8", "does": "Instrument images the capillaries and the software reports the normalised fold change"},
]

def start():
    w = {
        "stock_c_mgml": 4.0,
        "stock_t_mgml": 4.4,
        "bca_gain": 1.0,
        "bca_blank_off_mgml": 0.0,
        "dil_pip_off_ul": 0.0,
        "dil_c_mgml": 0.0,
        "dil_t_mgml": 0.0,
        "intact_c_frac": 1.0,
        "intact_t_frac": 1.0,
        "mm_ul": 2.0,
        "mm_dtt_mM": 200.0,
        "block_sensor_off_c": 0.0,
        "block_short_c": 0.0,
        "denature_min": 5.0,
        "samp_c_mgml": 0.0,
        "samp_t_mgml": 0.0,
        "well_c_ul": 0.0,
        "well_t_ul": 0.0,
        "carry_c_in_t_frac": 0.0,
        "ab1_well_ul": 0.0,
        "ab1_ugml": 20.0,
        "norm_ab_ugml": 5.0,
        "hrp_frac": 1.0,
        "lum_activity_frac": 1.0,
        "wash_buf_ul": 0.0,
        "spin_short_g": 0.0,
        "spin_min": 5.0,
        "bubble_frac": 0.3,
        "cap_intact_frac": 1.0,
        "vac_leak_frac": 0.0,
        "draw_c_nl": 0.0,
        "draw_t_nl": 0.0,
        "volt_off_v": 0.0,
        "sep_min": 25.0,
        "cabinet_c": 25.0,
        "run_buf_ionic_frac": 1.0,
        "uv_lamp_frac": 1.0,
        "uv_s": 200.0,
        "matrix_left_frac": 1.0,
        "ab1_min": 30.0,
        "ab2_min": 30.0,
        "unbound_frac": 0.02,
        "ccd_gain": 1.0,
        "nir_gain": 1.0,
        "stray_counts": 0.0,
        "exposure_off_s": 0.0,
        "baseline_err_counts": 0.0,
    }
    d = {
        "dil_target_mgml": 1.0,
        "dil_final_ul": 50.0,
        "bca_c_mgml": 0.0,
        "bca_t_mgml": 0.0,
        "lysate_part_ul": 8.0,
        "block_set_c": 95.0,
        "denat": 0.0,
        "std_dye": 0.0,
        "intact_c_kept": 0.0,
        "intact_t_kept": 0.0,
        "well_set_ul": 3.0,
        "ab1_set_ul": 10.0,
        "wash_set_ul": 500.0,
        "spin_set_g": 1000.0,
        "draw_set_nl": 40.0,
        "volt_set_v": 375.0,
        "migration": 0.0,
        "in_window": 0.0,
        "immob": 0.0,
        "bound_t": 0.0,
        "bound_n": 0.0,
        "background": 0.0,
        "exposure_set_s": 16.0,
        "norm_c_area": 0.0,
        "norm_t_area": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["stock_c_mgml", "stock_t_mgml", "bca_gain", "bca_blank_off_mgml", "dil_pip_off_ul", "dil_c_mgml", "dil_t_mgml", "intact_c_frac", "intact_t_frac"],
    "s2": ["mm_ul", "mm_dtt_mM", "block_sensor_off_c", "block_short_c", "denature_min", "samp_c_mgml", "samp_t_mgml"],
    "s3": ["well_c_ul", "well_t_ul", "carry_c_in_t_frac", "ab1_well_ul", "ab1_ugml", "norm_ab_ugml", "hrp_frac", "lum_activity_frac", "wash_buf_ul"],
    "s4": ["spin_short_g", "spin_min", "bubble_frac", "cap_intact_frac"],
    "s5": ["vac_leak_frac", "draw_c_nl", "draw_t_nl", "volt_off_v", "sep_min", "cabinet_c", "run_buf_ionic_frac"],
    "s6": ["uv_lamp_frac", "uv_s", "matrix_left_frac"],
    "s7": ["ab1_min", "ab2_min", "unbound_frac"],
    "s8": ["ccd_gain", "nir_gain", "stray_counts", "exposure_off_s", "baseline_err_counts"],
}

TYPICAL = {
    "stock_c_mgml": 0.2,
    "stock_t_mgml": 0.2,
    "bca_gain": 0.04,
    "bca_blank_off_mgml": 0.03,
    "dil_pip_off_ul": 0.2,
    "dil_c_mgml": 0.03,
    "dil_t_mgml": 0.03,
    "intact_c_frac": 0.03,
    "intact_t_frac": 0.03,
    "mm_ul": 0.05,
    "mm_dtt_mM": 10.0,
    "block_sensor_off_c": 1.0,
    "block_short_c": 0.5,
    "denature_min": 0.2,
    "samp_c_mgml": 0.02,
    "samp_t_mgml": 0.02,
    "well_c_ul": 0.1,
    "well_t_ul": 0.1,
    "carry_c_in_t_frac": 0.01,
    "ab1_well_ul": 0.3,
    "ab1_ugml": 1.0,
    "norm_ab_ugml": 0.25,
    "hrp_frac": 0.05,
    "lum_activity_frac": 0.05,
    "wash_buf_ul": 10.0,
    "spin_short_g": 10.0,
    "spin_min": 0.2,
    "bubble_frac": 0.02,
    "cap_intact_frac": 0.01,
    "vac_leak_frac": 0.02,
    "draw_c_nl": 1.0,
    "draw_t_nl": 1.0,
    "volt_off_v": 4.0,
    "sep_min": 0.1,
    "cabinet_c": 1.0,
    "run_buf_ionic_frac": 0.03,
    "uv_lamp_frac": 0.05,
    "uv_s": 1.0,
    "matrix_left_frac": 0.01,
    "ab1_min": 0.2,
    "ab2_min": 0.2,
    "unbound_frac": 0.005,
    "ccd_gain": 0.02,
    "nir_gain": 0.02,
    "stray_counts": 50.0,
    "exposure_off_s": 0.05,
    "baseline_err_counts": 800.0,
}

DRIFTS = ["intact_c_frac", "intact_t_frac", "hrp_frac", "lum_activity_frac", "cap_intact_frac", "vac_leak_frac", "cabinet_c", "run_buf_ionic_frac", "uv_lamp_frac"]

LIMITS = {
    "stock_c_mgml": [0.0, 20.0],
    "stock_t_mgml": [0.0, 20.0],
    "bca_gain": [0.0, 3.0],
    "bca_blank_off_mgml": [-2.0, 2.0],
    "dil_pip_off_ul": [-50.0, 50.0],
    "dil_c_mgml": [0.0, 20.0],
    "dil_t_mgml": [0.0, 20.0],
    "intact_c_frac": [0.0, 1.0],
    "intact_t_frac": [0.0, 1.0],
    "mm_ul": [0.0, 20.0],
    "mm_dtt_mM": [0.0, 1000.0],
    "block_sensor_off_c": [-30.0, 15.0],
    "block_short_c": [0.0, 75.0],
    "denature_min": [0.0, 60.0],
    "samp_c_mgml": [0.0, 20.0],
    "samp_t_mgml": [0.0, 20.0],
    "well_c_ul": [0.0, 20.0],
    "well_t_ul": [0.0, 20.0],
    "carry_c_in_t_frac": [0.0, 1.0],
    "ab1_well_ul": [0.0, 20.0],
    "ab1_ugml": [0.0, 1000.0],
    "norm_ab_ugml": [0.0, 1000.0],
    "hrp_frac": [0.0, 1.0],
    "lum_activity_frac": [0.0, 1.0],
    "wash_buf_ul": [0.0, 1000.0],
    "spin_short_g": [-2000.0, 1000.0],
    "spin_min": [0.0, 60.0],
    "bubble_frac": [0.0, 1.0],
    "cap_intact_frac": [0.0, 1.0],
    "vac_leak_frac": [0.0, 1.0],
    "draw_c_nl": [0.0, 40.0],
    "draw_t_nl": [0.0, 40.0],
    "volt_off_v": [-375.0, 225.0],
    "sep_min": [0.0, 120.0],
    "cabinet_c": [4.0, 50.0],
    "run_buf_ionic_frac": [0.0, 5.0],
    "uv_lamp_frac": [0.0, 1.5],
    "uv_s": [0.0, 1000.0],
    "matrix_left_frac": [0.0, 1.0],
    "ab1_min": [0.0, 240.0],
    "ab2_min": [0.0, 240.0],
    "unbound_frac": [0.0, 1.0],
    "ccd_gain": [0.0, 3.0],
    "nir_gain": [0.0, 3.0],
    "stray_counts": [0.0, 60000.0],
    "exposure_off_s": [-16.0, 500.0],
    "baseline_err_counts": [-100000.0, 100000.0],
}

def act_s1(w, d):
    final = d["dil_final_ul"]
    for lane in ("c", "t"):
        stock = max(0.0, w["stock_" + lane + "_mgml"])
        measured = stock * w["bca_gain"] + w["bca_blank_off_mgml"]
        d["bca_" + lane + "_mgml"] = measured
        planned = min(final, d["dil_target_mgml"] * final / max(measured, 0.05))
        taken = max(0.0, planned + w["dil_pip_off_ul"])
        w["dil_" + lane + "_mgml"] = stock * taken / max(taken + final - planned, 1e-6)

def check_s1(w, d, look):
    look("BCA check standard, nominal 1 mg/ml BSA, mg/ml", 1.0 * w["bca_gain"] + w["bca_blank_off_mgml"], 0.85, 1.15)
    look("BCA plate reader, control lysate, mg/ml", d["bca_c_mgml"], 1.5, 10.0)
    look("BCA plate reader, treated lysate, mg/ml", d["bca_t_mgml"], 1.5, 10.0)

def act_s2(w, d):
    part = d["lysate_part_ul"]
    mm = max(0.0, w["mm_ul"])
    total = max(part + mm, 1e-6)
    w["samp_c_mgml"] = max(0.0, w["dil_c_mgml"]) * part / total
    w["samp_t_mgml"] = max(0.0, w["dil_t_mgml"]) * part / total
    dtt = max(0.0, w["mm_dtt_mM"]) * mm / total
    temp = d["block_set_c"] + w["block_sensor_off_c"] - w["block_short_c"]
    temp = min(110.0, max(20.0, temp))
    rate = 1.2 * math.exp((temp - 95.0) * 0.08)
    unfolded = 1.0 - math.exp(-rate * max(0.0, w["denature_min"]))
    d["denat"] = unfolded * dtt / (dtt + 2.0)
    d["std_dye"] = mm / total / 0.2
    d["intact_c_kept"] = min(1.0, max(0.0, w["intact_c_frac"]))
    d["intact_t_kept"] = min(1.0, max(0.0, w["intact_t_frac"]))

def check_s2(w, d, look):
    look("heat block display, C", d["block_set_c"] - w["block_short_c"], 93.0, 97.0)
    look("bench timer at the end of heating, min", w["denature_min"], 4.5, 7.0)

def act_s3(w, d):
    w["well_c_ul"] = d["well_set_ul"]
    w["well_t_ul"] = d["well_set_ul"]
    w["ab1_well_ul"] = d["ab1_set_ul"]
    w["wash_buf_ul"] = d["wash_set_ul"]

def check_s3(w, d, look):
    look("control sample well filled, by eye, ul", w["well_c_ul"], 1.5, 5.0)
    look("treated sample well filled, by eye, ul", w["well_t_ul"], 1.5, 5.0)
    look("primary antibody well filled, by eye, ul", w["ab1_well_ul"], 6.0, 14.0)
    look("wash buffer wells filled, by eye, ul", w["wash_buf_ul"], 350.0, 650.0)

def act_s4(w, d):
    g = max(0.0, d["spin_set_g"] - w["spin_short_g"])
    start_bubbles = min(1.0, max(0.0, w["bubble_frac"]))
    w["bubble_frac"] = start_bubbles * math.exp(-g * max(0.0, w["spin_min"]) / 1000.0)

def check_s4(w, d, look):
    look("centrifuge display from rotor speed, g", d["spin_set_g"] - w["spin_short_g"], 900.0, 1100.0)
    look("bubbles seen from under the plate, fraction of well", w["bubble_frac"], 0.0, 0.15)
    look("capillaries whole and straight in the cartridge, by eye, fraction", w["cap_intact_frac"], 0.9, 1.0)

def act_s5(w, d):
    pull = min(1.0, max(0.0, 1.0 - w["vac_leak_frac"]))
    clear = 1.0 - min(1.0, max(0.0, w["bubble_frac"]))
    cap = min(1.0, max(0.0, w["cap_intact_frac"]))
    for lane in ("c", "t"):
        reach = min(1.0, max(0.0, w["well_" + lane + "_ul"] - 1.0))
        w["draw_" + lane + "_nl"] = d["draw_set_nl"] * pull * clear * cap * reach
    volt = min(1000.0, max(0.0, d["volt_set_v"] + w["volt_off_v"]))
    warm = max(0.0, 1.0 + 0.02 * (w["cabinet_c"] - 25.0))
    ionic = max(0.05, w["run_buf_ionic_frac"])
    moved = volt / 375.0 * max(0.0, w["sep_min"]) / 25.0 * warm / ionic ** 0.3
    d["migration"] = moved
    d["in_window"] = max(0.0, min(1.0, (moved - 0.5) / 0.25, (1.5 - moved) / 0.25))

def check_s5(w, d, look):
    volt = min(1000.0, max(0.0, d["volt_set_v"] + w["volt_off_v"]))
    warm = max(0.0, 1.0 + 0.02 * (w["cabinet_c"] - 25.0))
    current = 250.0 * volt / 375.0 * max(0.0, w["run_buf_ionic_frac"]) * warm * w["cap_intact_frac"]
    look("separation current trace, uA", current, 150.0, 350.0)
    look("vacuum manifold pressure sensor, percent of set", 100.0 * (1.0 - w["vac_leak_frac"]), 80.0, 110.0)
    look("instrument cabinet temperature sensor, C", w["cabinet_c"], 18.0, 30.0)
    look("fluorescent standards position in the separation movie, relative to expected", d["migration"], 0.8, 1.2, stops=False)

def act_s6(w, d):
    dose = max(0.0, w["uv_lamp_frac"]) * max(0.0, w["uv_s"]) / 200.0
    d["immob"] = 1.0 - math.exp(-2.0 * dose)
    pull = min(1.0, max(0.0, 1.0 - w["vac_leak_frac"]))
    wash = min(1.0, max(0.0, w["wash_buf_ul"] / 300.0))
    w["matrix_left_frac"] = math.exp(-6.0 * pull * wash)

def check_s6(w, d, look):
    look("UV exposure time in the run log, s", w["uv_s"], 180.0, 220.0)
    look("fluorescent standards peak height after fixing, counts", 1000.0 * d["std_dye"] * d["immob"] * w["cap_intact_frac"], 500.0, 1400.0, stops=False)

def act_s7(w, d):
    pull = min(1.0, max(0.0, 1.0 - w["vac_leak_frac"]))
    cap = min(1.0, max(0.0, w["cap_intact_frac"]))
    free = 1.0 - min(1.0, max(0.0, w["matrix_left_frac"]))
    filled = min(1.0, max(0.0, w["ab1_well_ul"] / 8.0))
    rate = max(0.0, 1.0 + 0.03 * (w["cabinet_c"] - 25.0)) / 8.0
    first = 1.0 - math.exp(-rate * max(0.0, w["ab1_min"]))
    second = 1.0 - math.exp(-rate * max(0.0, w["ab2_min"]))
    ab = max(0.0, w["ab1_ugml"])
    nab = max(0.0, w["norm_ab_ugml"])
    hrp = max(0.0, w["hrp_frac"])
    reach = pull * cap * free * filled
    d["bound_t"] = reach * ab / (ab + 5.0) * first * second * hrp
    d["bound_n"] = reach * nab / (nab + 1.0) * first * second
    wash = min(1.0, max(0.0, w["wash_buf_ul"] / 300.0)) * pull
    d["background"] = hrp * (max(0.0, w["unbound_frac"]) + 0.5 * (1.0 - wash))

def check_s7(w, d, look):
    look("primary incubation time in the run log, min", w["ab1_min"], 28.0, 32.0)
    look("secondary incubation time in the run log, min", w["ab2_min"], 28.0, 32.0)
    look("vacuum manifold pressure sensor during washes, percent of set", 100.0 * (1.0 - w["vac_leak_frac"]), 80.0, 110.0)
    look("instrument cabinet temperature sensor, C", w["cabinet_c"], 18.0, 30.0)

def act_s8(w, d):
    mix = min(1.0, max(0.0, w["carry_c_in_t_frac"]))
    conc_c = max(0.0, w["samp_c_mgml"])
    conc_t = (1.0 - mix) * max(0.0, w["samp_t_mgml"]) + mix * conc_c
    load_c = conc_c / 0.8 * max(0.0, w["draw_c_nl"]) / 40.0
    load_t = conc_t / 0.8 * max(0.0, w["draw_t_nl"]) / 40.0
    unit = 80000.0 * d["denat"] * d["immob"] * d["in_window"] * d["bound_n"]
    gain = max(0.0, w["nir_gain"])
    d["norm_c_area"] = max(200.0, min(600000.0, gain * (load_c * unit + 1200.0)))
    d["norm_t_area"] = max(200.0, min(600000.0, gain * (load_t * unit + 1200.0)))

def check_s8(w, d, look):
    haze = max(0.0, w["stray_counts"]) + 20000.0 * d["background"] * max(0.0, w["lum_activity_frac"])
    look("loading control peak area, control lane, counts", d["norm_c_area"], 25000.0, 110000.0)
    look("loading control peak area, treated lane, counts", d["norm_t_area"], 25000.0, 110000.0)
    look("chemiluminescence baseline level, counts", haze * max(0.0, w["ccd_gain"]), 0.0, 3000.0, stops=False)

def result(w, d, effect):
    mix = min(1.0, max(0.0, w["carry_c_in_t_frac"]))
    conc_c = max(0.0, w["samp_c_mgml"]) / 0.8
    conc_t = max(0.0, w["samp_t_mgml"]) / 0.8
    level_c = 1.0
    level_t = 1.0 + 1.5 * effect
    in_c = conc_c * level_c * d["intact_c_kept"]
    in_t = (1.0 - mix) * conc_t * level_t * d["intact_t_kept"] + mix * in_c
    amount_c = in_c * max(0.0, w["draw_c_nl"]) / 40.0
    amount_t = in_t * max(0.0, w["draw_t_nl"]) / 40.0
    lum = max(0.0, w["lum_activity_frac"])
    unit = 80000.0 * d["denat"] * d["immob"] * d["in_window"] * d["bound_t"] * lum
    exposure = max(0.0, d["exposure_set_s"] + w["exposure_off_s"]) / 16.0
    haze = max(0.0, w["stray_counts"]) + 20000.0 * d["background"] * lum
    gain = max(0.0, w["ccd_gain"])
    areas = []
    for amount in (amount_c, amount_t):
        light = max(0.0, amount * unit)
        light = light / (1.0 + light / 1500000.0)
        counts = min(600000.0, gain * (exposure * light + 1200.0 + 0.5 * haze))
        areas.append(max(200.0, counts - w["baseline_err_counts"]))
    ratio_c = areas[0] / max(200.0, d["norm_c_area"])
    ratio_t = areas[1] / max(200.0, d["norm_t_area"])
    return ratio_t / max(ratio_c, 1e-9)

FLAT = 1.5
