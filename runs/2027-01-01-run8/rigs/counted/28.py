NAME = "Two-sample RT-qPCR with plasmid standard curve"
SUMMARY = "RNA from treated and control cells is quantified, reverse transcribed and amplified with a hydrolysis probe beside a five-point tenfold plasmid standard curve. Threshold cycles are turned into target copies per ng of input RNA using the fitted curve. The result is the log2 ratio of treated to control, about 2 when the treatment raises expression fourfold and about 0 when it does nothing."
STEPS = [
    {"id": "s1", "does": "Measure both RNA stocks on the microvolume spectrophotometer, run an aliquot on the electrophoresis chip, and dilute each to 100 ng/ul"},
    {"id": "s2", "does": "Reverse transcribe 5 ul of each RNA at 50 C, with a no-enzyme control, and bring each reaction to 100 ul with water"},
    {"id": "s3", "does": "Make five serial tenfold dilutions of the plasmid standard, 10 ul into 90 ul"},
    {"id": "s4", "does": "Make the master mix with polymerase, passive reference dye, primers and probe"},
    {"id": "s5", "does": "Load the plate in triplicate with 16 ul of mix and 4 ul of standard, sample, no-enzyme control or water"},
    {"id": "s6", "does": "Seal the plate with optical film and spin it"},
    {"id": "s7", "does": "Run 40 cycles of 95 C and 60 C in the real-time cycler, reading reporter and reference dye each cycle"},
    {"id": "s8", "does": "Set baseline and threshold, fit the standard curve, and read the log2 ratio of treated to control"},
]


def start():
    w = {
        "rna_t_ng_ul": 400.0,
        "rna_c_ng_ul": 380.0,
        "phenol_t_ng_ul": 0.0,
        "phenol_c_ng_ul": 0.0,
        "blank_residue_ng_ul": 0.0,
        "spec_path_rel": 1.0,
        "gdna_copies_per_ng": 0.05,
        "rna_intact_t": 0.95,
        "rna_intact_c": 0.95,
        "work_t_ng_ul": 0.0,
        "work_c_ng_ul": 0.0,
        "p10_gain_rel": 1.0,
        "rna_in_err_t_ul": 0.0,
        "rna_in_err_c_ul": 0.0,
        "rt_off_c": 0.0,
        "rt_short_c": 0.0,
        "rt_enzyme_rel": 1.0,
        "cdna_t_ng_ul": 0.0,
        "cdna_c_ng_ul": 0.0,
        "std_stock_copies_ul": 1.0e7,
        "std_transfer_ul": 0.0,
        "std_diluent_ul": 0.0,
        "std_mix_frac": 1.0,
        "std_wall_loss_frac": 0.0,
        "primer_stock_um": 10.0,
        "primer_add_ul": 0.0,
        "probe_add_ul": 0.0,
        "probe_intact_frac": 1.0,
        "mix_enzyme_rel": 1.0,
        "rox_rel": 1.0,
        "mix_contam_copies": 0.0,
        "mix_well_ul": 0.0,
        "tmpl_t_ul": 0.0,
        "tmpl_c_ul": 0.0,
        "tmpl_s_ul": 0.0,
        "tmpl_t_scatter_ul": 0.04,
        "mixup_t_frac": 0.0,
        "bubble_start_frac": 0.05,
        "spin_short_rpm": 0.0,
        "bubble_left_frac": 0.0,
        "seal_gap_frac": 0.0,
        "seal_haze_frac": 0.0,
        "block_hi_off_c": 0.0,
        "block_lo_off_c": 0.0,
        "block_short_c": 0.0,
        "zone_t_off_c": 0.0,
        "lid_short_c": 0.0,
        "lamp_rel": 1.0,
        "optic_t_rel": 1.0,
        "block_bg_counts": 0.0,
        "thresh_off_drn": 0.0,
        "baseline_slope_drn": 0.0,
    }
    d = {
        "set_work_ng_ul": 100.0,
        "meas_t_ng_ul": 0.0,
        "meas_c_ng_ul": 0.0,
        "phenol_work_t": 0.0,
        "phenol_work_c": 0.0,
        "set_rna_in_ul": 5.0,
        "set_rt_c": 50.0,
        "rt_final_ul": 100.0,
        "gdna_t_cp_ul": 0.0,
        "gdna_c_cp_ul": 0.0,
        "set_std_transfer_ul": 10.0,
        "set_std_diluent_ul": 90.0,
        "label_std_copies_ul": 1.0e7,
        "set_primer_ul": 24.0,
        "set_probe_ul": 15.0,
        "probe_label_um": 10.0,
        "mix_total_ul": 480.0,
        "wells": 27.0,
        "set_mix_ul": 16.0,
        "set_tmpl_ul": 4.0,
        "set_rpm": 2000.0,
        "rotor_cm": 10.0,
        "set_denat_c": 95.0,
        "set_anneal_c": 60.0,
        "set_lid_c": 105.0,
        "set_threshold_drn": 0.2,
        "rox_raw": 0.0,
        "eff_s": 0.0,
        "eff_t": 0.0,
        "eff_c": 0.0,
        "gain_s": 0.0,
        "gain_t": 0.0,
        "gain_c": 0.0,
        "plat_s": 0.0,
        "plat_t": 0.0,
        "plat_c": 0.0,
        "n_s1": 0.0,
        "n_s2": 0.0,
        "n_s3": 0.0,
        "n_s4": 0.0,
        "n_s5": 0.0,
        "n_c": 0.0,
        "n_ntc": 0.0,
        "n_nrt": 0.0,
        "ng_t_loaded": 0.0,
        "n_t_other": 0.0,
        "sd_ct_t": 0.0,
        "thr_used": 0.2,
        "slope_used": 0.0,
        "curve_slope": 0.0,
        "curve_int": 0.0,
        "curve_r2": 0.0,
        "ct_c": 40.0,
        "ct_ntc": 40.0,
        "ct_nrt": 40.0,
    }
    return w, d


OWNS = {
    "s1": ["rna_t_ng_ul", "rna_c_ng_ul", "phenol_t_ng_ul", "phenol_c_ng_ul", "blank_residue_ng_ul", "spec_path_rel", "gdna_copies_per_ng", "rna_intact_t", "rna_intact_c", "work_t_ng_ul", "work_c_ng_ul"],
    "s2": ["p10_gain_rel", "rna_in_err_t_ul", "rna_in_err_c_ul", "rt_off_c", "rt_short_c", "rt_enzyme_rel", "cdna_t_ng_ul", "cdna_c_ng_ul"],
    "s3": ["std_stock_copies_ul", "std_transfer_ul", "std_diluent_ul", "std_mix_frac", "std_wall_loss_frac"],
    "s4": ["primer_stock_um", "primer_add_ul", "probe_add_ul", "probe_intact_frac", "mix_enzyme_rel", "rox_rel", "mix_contam_copies"],
    "s5": ["mix_well_ul", "tmpl_t_ul", "tmpl_c_ul", "tmpl_s_ul", "tmpl_t_scatter_ul", "mixup_t_frac"],
    "s6": ["bubble_start_frac", "spin_short_rpm", "bubble_left_frac", "seal_gap_frac", "seal_haze_frac"],
    "s7": ["block_hi_off_c", "block_lo_off_c", "block_short_c", "zone_t_off_c", "lid_short_c", "lamp_rel", "optic_t_rel", "block_bg_counts"],
    "s8": ["thresh_off_drn", "baseline_slope_drn"],
}

TYPICAL = {
    "rna_t_ng_ul": 20.0,
    "rna_c_ng_ul": 20.0,
    "phenol_t_ng_ul": 5.0,
    "phenol_c_ng_ul": 5.0,
    "blank_residue_ng_ul": 2.0,
    "spec_path_rel": 0.02,
    "gdna_copies_per_ng": 0.03,
    "rna_intact_t": 0.03,
    "rna_intact_c": 0.03,
    "work_t_ng_ul": 3.0,
    "work_c_ng_ul": 3.0,
    "p10_gain_rel": 0.015,
    "rna_in_err_t_ul": 0.1,
    "rna_in_err_c_ul": 0.1,
    "rt_off_c": 0.5,
    "rt_short_c": 0.3,
    "rt_enzyme_rel": 0.1,
    "cdna_t_ng_ul": 0.1,
    "cdna_c_ng_ul": 0.1,
    "std_stock_copies_ul": 1.0e6,
    "std_transfer_ul": 0.2,
    "std_diluent_ul": 1.0,
    "std_mix_frac": 0.02,
    "std_wall_loss_frac": 0.05,
    "primer_stock_um": 0.5,
    "primer_add_ul": 0.4,
    "probe_add_ul": 0.3,
    "probe_intact_frac": 0.03,
    "mix_enzyme_rel": 0.05,
    "rox_rel": 0.03,
    "mix_contam_copies": 0.2,
    "mix_well_ul": 0.3,
    "tmpl_t_ul": 0.1,
    "tmpl_c_ul": 0.1,
    "tmpl_s_ul": 0.1,
    "tmpl_t_scatter_ul": 0.05,
    "mixup_t_frac": 0.01,
    "bubble_start_frac": 0.03,
    "spin_short_rpm": 20.0,
    "bubble_left_frac": 0.01,
    "seal_gap_frac": 0.01,
    "seal_haze_frac": 0.03,
    "block_hi_off_c": 0.3,
    "block_lo_off_c": 0.3,
    "block_short_c": 0.1,
    "zone_t_off_c": 0.2,
    "lid_short_c": 0.5,
    "lamp_rel": 0.05,
    "optic_t_rel": 0.03,
    "block_bg_counts": 100.0,
    "thresh_off_drn": 0.02,
    "baseline_slope_drn": 0.0005,
}

DRIFTS = ["rna_intact_t", "rna_intact_c", "cdna_t_ng_ul", "cdna_c_ng_ul", "probe_intact_frac", "mix_enzyme_rel", "seal_gap_frac", "bubble_left_frac", "lamp_rel"]


def act_s1(w, d):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    path = lim(w["spec_path_rel"], 0.0, 100.0)
    residue = lim(w["blank_residue_ng_ul"], -1.0e5, 1.0e5)
    for k in ("t", "c"):
        rna = lim(w["rna_" + k + "_ng_ul"], 0.0, 1.0e5)
        phenol = lim(w["phenol_" + k + "_ng_ul"], 0.0, 1.0e5)
        a260 = (rna + phenol - residue) * path / 40.0
        d["meas_" + k + "_ng_ul"] = a260 * 40.0
        part = min(1.0, d["set_work_ng_ul"] / max(1.0, d["meas_" + k + "_ng_ul"]))
        w["work_" + k + "_ng_ul"] = rna * part
        d["phenol_work_" + k] = phenol * part


def check_s1(w, d, look):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    for k, name in (("t", "treated"), ("c", "control")):
        rna = lim(w["rna_" + k + "_ng_ul"], 0.0, 1.0e5)
        phenol = lim(w["phenol_" + k + "_ng_ul"], 0.0, 1.0e5)
        a260 = (rna + phenol) / 40.0
        a280 = rna / 84.0 + phenol / 48.0
        a230 = rna / 86.0 + 3.0 * phenol / 40.0
        look("spectrophotometer RNA, " + name + ", ng/ul", d["meas_" + k + "_ng_ul"], 100.0, 2000.0)
        look("A260/A280, " + name, a260 / max(a280, 1.0e-6), 1.8, 2.2)
        look("A260/A230, " + name, a260 / max(a230, 1.0e-6), 1.7, 2.5)
        look("RNA integrity number from the chip, " + name, 10.0 * lim(w["rna_intact_" + k], 0.0, 1.0), 7.0, 10.0)


def act_s2(w, d):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    gain = lim(w["p10_gain_rel"], 0.0, 10.0)
    temp = lim(d["set_rt_c"] - lim(w["rt_short_c"], -200.0, 200.0) + lim(w["rt_off_c"], -200.0, 200.0), 0.0, 150.0)
    enzyme = lim(w["rt_enzyme_rel"], 0.0, 100.0)
    warm = math.exp(-((temp - 50.0) / 12.0) ** 2)
    active = 1.1 * enzyme / (enzyme + 0.1)
    for k in ("t", "c"):
        vol = lim(d["set_rna_in_ul"] * gain + lim(w["rna_in_err_" + k + "_ul"], -100.0, 100.0), 0.0, 20.0)
        loaded = lim(w["work_" + k + "_ng_ul"], 0.0, 1.0e5) * vol / d["rt_final_ul"]
        phenol = lim(d["phenol_work_" + k], 0.0, 1.0e5) * vol / 20.0
        clean = 1.0 / (1.0 + (phenol / 30.0) ** 2)
        intact = lim(w["rna_intact_" + k], 0.0, 1.0) / 0.95
        made = min(1.0, 0.5 * warm * active * clean * intact)
        w["cdna_" + k + "_ng_ul"] = loaded * made
        d["gdna_" + k + "_cp_ul"] = loaded * lim(w["gdna_copies_per_ng"], 0.0, 1.0e6)


def check_s2(w, d, look):
    look("reverse transcription block display, C", d["set_rt_c"] - w["rt_short_c"], 49.0, 51.0)


def act_s3(w, d):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    w["std_transfer_ul"] = d["set_std_transfer_ul"] * lim(w["p10_gain_rel"], 0.0, 10.0)
    w["std_diluent_ul"] = d["set_std_diluent_ul"]


def check_s3(w, d, look):
    look("level in the last dilution tube by eye, ul", w["std_transfer_ul"] + w["std_diluent_ul"], 80.0, 120.0, stops=False)


def act_s4(w, d):
    w["primer_add_ul"] = d["set_primer_ul"]
    w["probe_add_ul"] = d["set_probe_ul"]


def act_s5(w, d):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    gain = lim(w["p10_gain_rel"], 0.0, 10.0)
    w["mix_well_ul"] = d["set_mix_ul"]
    w["tmpl_t_ul"] = d["set_tmpl_ul"] * gain
    w["tmpl_c_ul"] = d["set_tmpl_ul"] * gain
    w["tmpl_s_ul"] = d["set_tmpl_ul"] * gain


def check_s5(w, d, look):
    look("master mix left in the tube by eye, ul", max(0.0, d["mix_total_ul"] - d["wells"] * w["mix_well_ul"]), 10.0, 100.0, stops=False)


def act_s6(w, d):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    rpm = lim(d["set_rpm"] - w["spin_short_rpm"], 0.0, 6000.0)
    rcf = 1.118e-5 * d["rotor_cm"] * rpm * rpm
    w["bubble_left_frac"] = lim(w["bubble_start_frac"], 0.0, 1.0) * math.exp(-rcf / 150.0)


def check_s6(w, d, look):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    look("plate spinner speed display, rpm", d["set_rpm"] - w["spin_short_rpm"], 1800.0, 2200.0)
    look("bubbles seen from below the plate, fraction of wells", lim(w["bubble_left_frac"], 0.0, 1.0), 0.0, 0.08)
    look("film edge seen lifted, fraction", lim(w["seal_gap_frac"], 0.0, 1.0), 0.0, 0.1)


def act_s7(w, d):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    short = lim(w["block_short_c"], -200.0, 200.0)
    denat = d["set_denat_c"] - short + lim(w["block_hi_off_c"], -200.0, 200.0)
    anneal = d["set_anneal_c"] - short + lim(w["block_lo_off_c"], -200.0, 200.0)
    lid = d["set_lid_c"] - lim(w["lid_short_c"], -200.0, 200.0)
    gap = lim(w["seal_gap_frac"], 0.0, 1.0)
    lost = lim(0.7 * gap + max(0.0, 95.0 - lid) / 60.0, 0.0, 0.95)
    bubble = lim(w["bubble_left_frac"], 0.0, 1.0)
    haze = lim(w["seal_haze_frac"], 0.0, 1.0)
    rox = lim(w["rox_rel"], 0.0, 100.0)
    lamp = lim(w["lamp_rel"], 0.0, 100.0)
    light = 20000.0 * lamp * rox * (1.0 - bubble) * (1.0 - haze)
    stray = 300.0 + lim(w["block_bg_counts"], 0.0, 1.0e7)
    d["rox_raw"] = light + stray
    seen = light / (light + stray)
    intact = lim(w["probe_intact_frac"], 0.0, 1.0)
    enzyme = lim(w["mix_enzyme_rel"], 0.0, 100.0)
    mix = lim(w["mix_well_ul"], 0.0, 200.0)
    primer_mix = 1000.0 * lim(w["primer_stock_um"], 0.0, 1.0e4) * lim(w["primer_add_ul"], 0.0, 1.0e3) / d["mix_total_ul"]
    probe_mix = 1000.0 * d["probe_label_um"] * lim(w["probe_add_ul"], 0.0, 1.0e3) / d["mix_total_ul"]
    zone = lim(w["zone_t_off_c"], -200.0, 200.0)
    optic = lim(w["optic_t_rel"], 0.0, 100.0)
    for k, extra, view in (("s", 0.0, 1.0), ("t", zone, optic), ("c", 0.0, 1.0)):
        vol = max(0.1, mix + lim(w["tmpl_" + k + "_ul"], 0.0, 200.0))
        share = mix / vol
        hot = lim(denat + extra, 0.0, 150.0)
        cool = lim(anneal + extra, 0.0, 150.0)
        melt = 1.0 / (1.0 + math.exp(88.0 - hot))
        cooked = 1.0 / (1.0 + (max(0.0, hot - 95.0) / 6.0) ** 4)
        bind = math.exp(-((cool - 60.0) / 12.0) ** 2)
        primer = primer_mix * share
        pol = enzyme * share / 0.8
        eff = 0.96 * melt * cooked * bind * (1.05 * primer / (primer + 20.0)) * (1.05 * pol / (pol + 0.05)) * (1.0 - lost)
        d["eff_" + k] = lim(eff, 0.0, 1.0)
        probe = probe_mix * share * intact
        dye = max(0.01, rox)
        d["gain_" + k] = 2.0e-12 * (20.0 / vol) * (probe / 250.0) * view * seen / dye
        d["plat_" + k] = 4.0 * (probe / 250.0) * min(1.0, primer / 300.0) * view * seen / dye
    contam = lim(w["mix_contam_copies"], 0.0, 1.0e12)
    transfer = lim(w["std_transfer_ul"], 0.0, 1.0e4)
    diluent = lim(w["std_diluent_ul"], 0.0, 1.0e4)
    step = transfer * lim(w["std_mix_frac"], 0.0, 1.0) / max(1.0e-6, transfer + diluent)
    stock = lim(w["std_stock_copies_ul"], 0.0, 1.0e13)
    wall = lim(w["std_wall_loss_frac"], 0.0, 1.0)
    vol_s = lim(w["tmpl_s_ul"], 0.0, 200.0)
    for i in range(1, 6):
        kept = 1.0 - wall * (i / 5.0) ** 3
        d["n_s" + str(i)] = stock * step ** i * kept * vol_s + contam
    vol_t = lim(w["tmpl_t_ul"], 0.0, 200.0)
    vol_c = lim(w["tmpl_c_ul"], 0.0, 200.0)
    cdna_t = lim(w["cdna_t_ng_ul"], 0.0, 1.0e6)
    cdna_c = lim(w["cdna_c_ng_ul"], 0.0, 1.0e6)
    mixup = lim(w["mixup_t_frac"], 0.0, 1.0)
    rel = lim(w["tmpl_t_scatter_ul"], 0.0, 200.0) / max(0.01, vol_t)
    uneven = max(0.0, 1.0 - rel * rel) ** (1.0 / 3.0)
    d["n_c"] = vol_c * (cdna_c * 500.0 + d["gdna_c_cp_ul"]) + contam
    d["n_ntc"] = contam
    d["n_nrt"] = vol_c * d["gdna_c_cp_ul"] + contam
    d["ng_t_loaded"] = vol_t * uneven * (1.0 - mixup) * cdna_t
    d["n_t_other"] = vol_t * uneven * ((1.0 - mixup) * d["gdna_t_cp_ul"] + mixup * (cdna_c * 500.0 + d["gdna_c_cp_ul"])) + contam
    per_cycle = max(0.01, math.log(1.0 + d["eff_t"]))
    d["sd_ct_t"] = min(20.0, math.sqrt(0.08 ** 2 + (rel / per_cycle) ** 2 + (3.0 * bubble) ** 2))


def check_s7(w, d, look):
    look("cycler block display at denaturation, C", d["set_denat_c"] - w["block_short_c"], 94.5, 95.5)
    look("cycler block display at annealing, C", d["set_anneal_c"] - w["block_short_c"], 59.5, 60.5)
    look("heated lid display, C", d["set_lid_c"] - w["lid_short_c"], 100.0, 110.0)
    look("raw reference dye signal, counts", d["rox_raw"], 8000.0, 40000.0, stops=False)


def act_s8(w, d):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    thr = lim(d["set_threshold_drn"] + w["thresh_off_drn"], 0.001, 1.0e6)
    tilt = lim(w["baseline_slope_drn"], -1.0e3, 1.0e3)
    d["thr_used"] = thr
    d["slope_used"] = tilt

    def cross(n, k):
        eff, gain, plat = d["eff_" + k], d["gain_" + k], d["plat_" + k]

        def at(level):
            if n <= 1.0e-9 or eff <= 0.01 or gain <= 1.0e-30 or plat <= level:
                return 40.0
            need = level * plat / (plat - level)
            return lim(math.log(need / (gain * n)) / math.log(1.0 + eff), 1.0, 40.0)

        ct = at(thr)
        ct = at(max(1.0e-4, thr - tilt * (ct - 9.0)))
        if tilt > 1.0e-9:
            ct = min(ct, 9.0 + thr / tilt)
        return lim(ct, 1.0, 40.0)

    xs, ys = [], []
    for i in range(1, 6):
        ct = cross(d["n_s" + str(i)], "s")
        if ct < 40.0:
            xs.append(math.log10(d["label_std_copies_ul"] * 0.1 ** i * d["set_tmpl_ul"]))
            ys.append(ct)
    d["curve_slope"], d["curve_int"], d["curve_r2"] = 0.0, 0.0, 0.0
    if len(xs) >= 3:
        mx = sum(xs) / len(xs)
        my = sum(ys) / len(ys)
        sxx = sum((x - mx) ** 2 for x in xs)
        syy = sum((y - my) ** 2 for y in ys)
        sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        d["curve_slope"] = sxy / sxx
        d["curve_int"] = my - d["curve_slope"] * mx
        if syy > 1.0e-9:
            d["curve_r2"] = min(1.0, sxy * sxy / (sxx * syy))
    d["ct_c"] = cross(d["n_c"], "c")
    d["ct_ntc"] = cross(d["n_ntc"], "c")
    d["ct_nrt"] = cross(d["n_nrt"], "c")


def check_s8(w, d, look):
    look("standard curve slope, cycles per decade", d["curve_slope"], -3.6, -3.1)
    look("standard curve R squared", d["curve_r2"], 0.985, 1.0)
    look("water control Ct, 40 means none", d["ct_ntc"], 38.0, 40.0)
    look("no-reverse-transcriptase control Ct, 40 means none", d["ct_nrt"], 33.0, 40.0)
    look("control sample Ct", d["ct_c"], 17.0, 31.0)
    look("SD of the treated triplicate, cycles", d["sd_ct_t"], 0.0, 0.3)


def result(w, d, effect):
    lim = lambda x, lo, hi: max(lo, min(hi, x))
    thr, tilt = d["thr_used"], d["slope_used"]
    eff, gain, plat = d["eff_t"], d["gain_t"], d["plat_t"]
    n = d["ng_t_loaded"] * 500.0 * (1.0 + 3.0 * effect) + d["n_t_other"]

    def at(level):
        if n <= 1.0e-9 or eff <= 0.01 or gain <= 1.0e-30 or plat <= level:
            return 40.0
        need = level * plat / (plat - level)
        return lim(math.log(need / (gain * n)) / math.log(1.0 + eff), 1.0, 40.0)

    ct_t = at(thr)
    ct_t = at(max(1.0e-4, thr - tilt * (ct_t - 9.0)))
    if tilt > 1.0e-9:
        ct_t = min(ct_t, 9.0 + thr / tilt)
    ct_t = lim(ct_t, 1.0, 40.0)
    if ct_t >= 40.0 or d["ct_c"] >= 40.0 or d["curve_slope"] > -0.5:
        return 0.0
    log_t = (ct_t - d["curve_int"]) / d["curve_slope"]
    log_c = (d["ct_c"] - d["curve_int"]) / d["curve_slope"]
    return (log_t - log_c) * math.log(10.0) / math.log(2.0)


FLAT = 1.0
