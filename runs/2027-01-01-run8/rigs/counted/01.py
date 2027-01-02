NAME = "Two-laser flow cytometer with FITC/PE compensation"
SUMMARY = "A bench flow cytometer is started, checked with QC beads, compensated from single-stained controls and gated on an FMO control. Stimulated and unstimulated blood cells stained for CD4-FITC, CD69-PE and a red viability dye are then acquired. The result is the percentage of live CD4+ cells that are CD69+ in the stimulated tube minus that in the unstimulated tube."
STEPS = [
    {"id": "s1", "does": "Start the cytometer, bring up sheath pressure and let the lasers warm up"},
    {"id": "s2", "does": "Run QC beads so the software sets the detector voltages and the laser delay"},
    {"id": "s3", "does": "Count the cells, stain them with CD4-FITC, CD69-PE and viability dye, wash and resuspend"},
    {"id": "s4", "does": "Record the single-stained compensation controls and calculate the spillover matrix"},
    {"id": "s5", "does": "Run the PE FMO control and place the CD69 gate"},
    {"id": "s6", "does": "Acquire the unstimulated tube and then the stimulated tube"},
    {"id": "s7", "does": "Apply the matrix and gates in the analysis software and read the difference in percent CD69+"},
]


def start():
    w = {
        "laser_mw": 0.0,
        "photodiode_off_mw": 0.0,
        "laser_offset_um": 0.0,
        "sheath_psi": 0.0,
        "sheath_sensor_off_psi": 0.0,
        "flowcell_bubble_frac": 0.0,
        "room_temp_c": 22.0,
        "bead_brightness_rel": 1.0,
        "pmt_fitc_sens": 1.0,
        "pmt_pe_sens": 1.0,
        "red_delay_err_us": 0.0,
        "counter_err_rel": 0.0,
        "cells_stained_m": 0.0,
        "cells_m_per_ml": 0.0,
        "pipette_off_ul": 0.0,
        "fitc_ab_ul": 0.0,
        "pe_ab_ul": 0.0,
        "residual_ab_frac": 0.02,
        "dead_frac": 0.08,
        "dye_bleached_frac": 0.0,
        "ctl_fitc_spill_match": 1.0,
        "ctl_fitc_pe_contam_frac": 0.0,
        "ctl_background_mismatch": 0.0,
        "ctl_stain_rel": 1.0,
        "fmo_stain_rel": 1.0,
        "fmo_pe_contam_frac": 0.0,
        "gate_hand_off": 0.0,
        "sample_flow_rel": 1.0,
        "clog_frac": 0.0,
        "carryover_frac": 0.002,
        "matrix_applied_rel": 1.0,
        "analysis_gate_shift": 0.0,
        "viability_gate_rel": 1.0,
        "label_mix_frac": 0.0,
    }
    d = {
        "set_laser_mw": 50.0,
        "set_sheath_psi": 12.0,
        "bead_target": 20000.0,
        "volt_fitc": 500.0,
        "volt_pe": 500.0,
        "bead_fitc_mfi": 0.0,
        "bead_pe_mfi": 0.0,
        "bead_cv_pct": 0.0,
        "delay_us": 30.0,
        "set_cells_m": 1.0,
        "set_ab_ul": 5.0,
        "ctl_f_pos_fitc": 0.0,
        "ctl_f_pos_pe": 0.0,
        "ctl_neg_fitc": 0.0,
        "ctl_neg_pe": 0.0,
        "ctl_p_pos_fitc": 0.0,
        "ctl_p_pos_pe": 0.0,
        "comp_fitc_in_pe": 0.0,
        "comp_pe_in_fitc": 0.0,
        "fitc_gate": 3000.0,
        "pe_gate": 0.0,
        "fmo_positive_pct": 0.0,
        "set_sample_ul_min": 60.0,
        "max_seconds": 300.0,
        "target_events": 50000.0,
        "event_rate_hz": 0.0,
        "events": 0.0,
        "acq_gain_fitc": 0.0,
        "acq_gain_pe": 0.0,
        "acq_fitc_signal": 0.0,
        "acq_pe_signal": 0.0,
        "acq_background": 0.0,
        "acq_dead_frac": 0.0,
        "acq_red_capture": 0.0,
        "acq_carryover": 0.0,
        "viability_gate": 1500.0,
    }
    return w, d


OWNS = {
    "s1": ["laser_mw", "photodiode_off_mw", "laser_offset_um", "sheath_psi",
           "sheath_sensor_off_psi", "flowcell_bubble_frac", "room_temp_c"],
    "s2": ["bead_brightness_rel", "pmt_fitc_sens", "pmt_pe_sens", "red_delay_err_us"],
    "s3": ["counter_err_rel", "cells_stained_m", "cells_m_per_ml", "pipette_off_ul",
           "fitc_ab_ul", "pe_ab_ul", "residual_ab_frac", "dead_frac", "dye_bleached_frac"],
    "s4": ["ctl_fitc_spill_match", "ctl_fitc_pe_contam_frac",
           "ctl_background_mismatch", "ctl_stain_rel"],
    "s5": ["fmo_stain_rel", "fmo_pe_contam_frac", "gate_hand_off"],
    "s6": ["sample_flow_rel", "clog_frac", "carryover_frac"],
    "s7": ["matrix_applied_rel", "analysis_gate_shift", "viability_gate_rel", "label_mix_frac"],
}

TYPICAL = {
    "laser_mw": 0.5,
    "photodiode_off_mw": 0.5,
    "laser_offset_um": 2.0,
    "sheath_psi": 0.1,
    "sheath_sensor_off_psi": 0.1,
    "flowcell_bubble_frac": 0.01,
    "room_temp_c": 1.0,
    "bead_brightness_rel": 0.03,
    "pmt_fitc_sens": 0.02,
    "pmt_pe_sens": 0.02,
    "red_delay_err_us": 0.3,
    "counter_err_rel": 0.1,
    "cells_stained_m": 0.1,
    "cells_m_per_ml": 0.1,
    "pipette_off_ul": 0.1,
    "fitc_ab_ul": 0.1,
    "pe_ab_ul": 0.1,
    "residual_ab_frac": 0.01,
    "dead_frac": 0.02,
    "dye_bleached_frac": 0.03,
    "ctl_fitc_spill_match": 0.03,
    "ctl_fitc_pe_contam_frac": 0.002,
    "ctl_background_mismatch": 30.0,
    "ctl_stain_rel": 0.1,
    "fmo_stain_rel": 0.05,
    "fmo_pe_contam_frac": 0.003,
    "gate_hand_off": 40.0,
    "sample_flow_rel": 0.05,
    "clog_frac": 0.03,
    "carryover_frac": 0.002,
    "matrix_applied_rel": 0.01,
    "analysis_gate_shift": 40.0,
    "viability_gate_rel": 0.1,
    "label_mix_frac": 0.005,
}

DRIFTS = ["laser_mw", "laser_offset_um", "sheath_psi", "flowcell_bubble_frac", "room_temp_c",
          "pmt_fitc_sens", "pmt_pe_sens", "cells_m_per_ml", "dead_frac",
          "dye_bleached_frac", "clog_frac"]


def act_s1(w, d):
    w["laser_mw"] = max(0.0, d["set_laser_mw"] - w["photodiode_off_mw"])
    w["sheath_psi"] = max(0.0, d["set_sheath_psi"] - w["sheath_sensor_off_psi"])


def check_s1(w, d, look):
    look("laser power readback from the head photodiode, mW",
         w["laser_mw"] + w["photodiode_off_mw"], 47.0, 53.0)
    look("sheath pressure from the line transducer, psi",
         w["sheath_psi"] + w["sheath_sensor_off_psi"], 11.0, 13.0)
    look("room thermometer, C", w["room_temp_c"], 18.0, 26.0, stops=False)


def act_s2(w, d):
    off = min(abs(w["laser_offset_um"]), 1000.0)
    bubble = min(max(w["flowcell_bubble_frac"], 0.0), 1.0)
    temp = min(max(1.0 - 0.005 * (w["room_temp_c"] - 22.0), 0.1), 2.0)
    power = min(max(w["laser_mw"], 0.0), 1000.0) / 50.0
    light = power * math.exp(-2.0 * (off / 30.0) ** 2) * (1.0 - bubble) * temp
    sf = min(max(w["pmt_fitc_sens"], 0.0), 100.0)
    sp = min(max(w["pmt_pe_sens"], 0.0), 100.0)
    bead = 20000.0 * min(max(w["bead_brightness_rel"], 0.0), 100.0)
    at500_f = bead * light * sf
    at500_p = bead * light * sp
    vf = 500.0 * (d["bead_target"] / max(at500_f, 0.000001)) ** (1.0 / 7.0)
    vp = 500.0 * (d["bead_target"] / max(at500_p, 0.000001)) ** (1.0 / 7.0)
    d["volt_fitc"] = min(max(vf, 300.0), 900.0)
    d["volt_pe"] = min(max(vp, 300.0), 900.0)
    d["bead_fitc_mfi"] = min(at500_f * (d["volt_fitc"] / 500.0) ** 7, 262143.0)
    d["bead_pe_mfi"] = min(at500_p * (d["volt_pe"] / 500.0) ** 7, 262143.0)
    d["bead_cv_pct"] = math.sqrt(1.8 ** 2 + (0.25 * off) ** 2 + (30.0 * bubble) ** 2)
    psi = min(max(w["sheath_psi"], 0.1), 1000.0)
    d["delay_us"] = 30.0 * math.sqrt(12.0 / psi) + min(max(w["red_delay_err_us"], -1000.0), 1000.0)


def check_s2(w, d, look):
    look("QC bead median, FITC detector", d["bead_fitc_mfi"], 18000.0, 22000.0)
    look("QC bead median, PE detector", d["bead_pe_mfi"], 18000.0, 22000.0)
    look("QC bead CV, percent", d["bead_cv_pct"], 0.0, 4.0)
    look("FITC detector voltage chosen by the software, V", d["volt_fitc"], 450.0, 560.0)
    look("PE detector voltage chosen by the software, V", d["volt_pe"], 450.0, 560.0)
    look("red laser delay chosen by the software, us", d["delay_us"], 25.0, 36.0, stops=False)


def act_s3(w, d):
    true_cells = d["set_cells_m"] / max(1.0 + w["counter_err_rel"], 0.01)
    w["cells_stained_m"] = true_cells
    w["cells_m_per_ml"] = true_cells
    w["fitc_ab_ul"] = max(0.0, d["set_ab_ul"] + w["pipette_off_ul"])
    w["pe_ab_ul"] = max(0.0, d["set_ab_ul"] + w["pipette_off_ul"])


def check_s3(w, d, look):
    look("cell counter, million per ml",
         w["cells_m_per_ml"] * max(1.0 + w["counter_err_rel"], 0.01), 0.7, 1.4)
    look("trypan blue viability, percent",
         100.0 * (1.0 - min(max(w["dead_frac"], 0.0), 1.0)), 80.0, 100.0)


def act_s4(w, d):
    off = min(abs(w["laser_offset_um"]), 1000.0)
    bubble = min(max(w["flowcell_bubble_frac"], 0.0), 1.0)
    temp = min(max(1.0 - 0.005 * (w["room_temp_c"] - 22.0), 0.1), 2.0)
    power = min(max(w["laser_mw"], 0.0), 1000.0) / 50.0
    light = power * math.exp(-2.0 * (off / 30.0) ** 2) * (1.0 - bubble) * temp
    gf = light * min(max(w["pmt_fitc_sens"], 0.0), 100.0) * (d["volt_fitc"] / 500.0) ** 7
    gp = light * min(max(w["pmt_pe_sens"], 0.0), 100.0) * (d["volt_pe"] / 500.0) ** 7
    dye = 30000.0 * min(max(w["ctl_stain_rel"], 0.0), 100.0)
    match = min(max(w["ctl_fitc_spill_match"], 0.0), 10.0)
    contam = 30000.0 * min(max(w["ctl_fitc_pe_contam_frac"], 0.0), 1.0)
    mismatch = min(max(w["ctl_background_mismatch"], -100000.0), 100000.0)
    top = 262143.0
    d["ctl_neg_fitc"] = min(100.0 * gf, top)
    d["ctl_neg_pe"] = min(100.0 * gp, top)
    d["ctl_f_pos_fitc"] = min((100.0 + dye + 0.02 * contam) * gf, top)
    d["ctl_f_pos_pe"] = min((100.0 + mismatch + 0.2 * match * dye + contam) * gp, top)
    d["ctl_p_pos_fitc"] = min((100.0 + mismatch + 0.02 * dye) * gf, top)
    d["ctl_p_pos_pe"] = min((100.0 + dye) * gp, top)
    span_f = d["ctl_f_pos_fitc"] - d["ctl_neg_fitc"]
    span_p = d["ctl_p_pos_pe"] - d["ctl_neg_pe"]
    fp = (d["ctl_f_pos_pe"] - d["ctl_neg_pe"]) / span_f if span_f > 1.0 else 0.0
    pf = (d["ctl_p_pos_fitc"] - d["ctl_neg_fitc"]) / span_p if span_p > 1.0 else 0.0
    d["comp_fitc_in_pe"] = min(max(fp, 0.0), 2.0)
    d["comp_pe_in_fitc"] = min(max(pf, 0.0), 2.0)


def check_s4(w, d, look):
    look("FITC control positive peak, FITC detector", d["ctl_f_pos_fitc"], 10000.0, 200000.0)
    look("PE control positive peak, PE detector", d["ctl_p_pos_pe"], 10000.0, 200000.0)
    look("FITC spillover into PE, percent", 100.0 * d["comp_fitc_in_pe"], 10.0, 35.0)
    look("PE spillover into FITC, percent", 100.0 * d["comp_pe_in_fitc"], 0.0, 6.0)
    look("compensated PE median of FITC control, positive minus negative",
         (d["ctl_f_pos_pe"] - d["ctl_neg_pe"])
         - d["comp_fitc_in_pe"] * (d["ctl_f_pos_fitc"] - d["ctl_neg_fitc"]),
         -200.0, 200.0)


def act_s5(w, d):
    off = min(abs(w["laser_offset_um"]), 1000.0)
    bubble = min(max(w["flowcell_bubble_frac"], 0.0), 1.0)
    temp = min(max(1.0 - 0.005 * (w["room_temp_c"] - 22.0), 0.1), 2.0)
    power = min(max(w["laser_mw"], 0.0), 1000.0) / 50.0
    light = power * math.exp(-2.0 * (off / 30.0) ** 2) * (1.0 - bubble) * temp
    gf = light * min(max(w["pmt_fitc_sens"], 0.0), 100.0) * (d["volt_fitc"] / 500.0) ** 7
    gp = light * min(max(w["pmt_pe_sens"], 0.0), 100.0) * (d["volt_pe"] / 500.0) ** 7
    cells = min(max(w["cells_stained_m"], 0.01), 1000.0)
    ab = min(max(w["fitc_ab_ul"], 0.0), 1000.0) / 5.0 / cells
    kept = 1.0 - min(max(w["dye_bleached_frac"], 0.0), 1.0)
    fitc = 20000.0 * 1.15 * ab / (ab + 0.15) * kept
    fitc = fitc * min(max(w["fmo_stain_rel"], 0.0), 100.0)
    pe = 8000.0 * min(max(w["fmo_pe_contam_frac"], 0.0), 1.0) * kept
    back = 100.0 + 3000.0 * min(max(w["residual_ab_frac"], 0.0), 1.0)
    raw_f = min((back + fitc + 0.02 * pe) * gf, 262143.0)
    raw_p = min((back + pe + 0.2 * fitc) * gp, 262143.0)
    fp = d["comp_fitc_in_pe"]
    det = 1.0 - fp * d["comp_pe_in_fitc"]
    if abs(det) < 0.05:
        det = 0.05
    mean = (raw_p - fp * raw_f) / det
    slope = 0.2 * gp - fp * gf
    sd = math.sqrt(3600.0 + 8.0 * raw_p + (0.25 * slope * fitc) ** 2
                   + (0.35 * pe * gp) ** 2) / abs(det)
    d["pe_gate"] = mean + 2.33 * sd + w["gate_hand_off"]
    d["fmo_positive_pct"] = 50.0 * (1.0 - math.erf((d["pe_gate"] - mean) / sd / math.sqrt(2.0)))


def check_s5(w, d, look):
    look("FMO events inside the CD69 gate, percent", d["fmo_positive_pct"], 0.1, 2.5)
    look("CD69 gate position, PE channel", d["pe_gate"], 200.0, 2000.0, stops=False)


def act_s6(w, d):
    off = min(abs(w["laser_offset_um"]), 1000.0)
    bubble = min(max(w["flowcell_bubble_frac"], 0.0), 1.0)
    temp = min(max(1.0 - 0.005 * (w["room_temp_c"] - 22.0), 0.1), 2.0)
    power = min(max(w["laser_mw"], 0.0), 1000.0) / 50.0
    light = power * math.exp(-2.0 * (off / 30.0) ** 2) * (1.0 - bubble) * temp
    flow = min(max(w["sample_flow_rel"], 0.0), 100.0)
    psi = min(max(w["sheath_psi"], 0.1), 1000.0)
    core_sq = 49.0 * flow * math.sqrt(12.0 / psi)
    light = light * math.exp(-2.0 * (core_sq - 49.0) / 900.0)
    d["acq_gain_fitc"] = light * min(max(w["pmt_fitc_sens"], 0.0), 100.0) * (d["volt_fitc"] / 500.0) ** 7
    d["acq_gain_pe"] = light * min(max(w["pmt_pe_sens"], 0.0), 100.0) * (d["volt_pe"] / 500.0) ** 7
    cells = min(max(w["cells_stained_m"], 0.01), 1000.0)
    ab_f = min(max(w["fitc_ab_ul"], 0.0), 1000.0) / 5.0 / cells
    ab_p = min(max(w["pe_ab_ul"], 0.0), 1000.0) / 5.0 / cells
    kept = 1.0 - min(max(w["dye_bleached_frac"], 0.0), 1.0)
    d["acq_fitc_signal"] = 20000.0 * 1.15 * ab_f / (ab_f + 0.15) * kept
    d["acq_pe_signal"] = 8000.0 * 1.15 * ab_p / (ab_p + 0.15) * kept
    d["acq_background"] = 100.0 + 3000.0 * min(max(w["residual_ab_frac"], 0.0), 1.0)
    d["acq_dead_frac"] = min(max(w["dead_frac"], 0.0), 1.0)
    miss = d["delay_us"] - 30.0 * math.sqrt(12.0 / psi)
    d["acq_red_capture"] = math.exp(-(miss / 3.0) ** 2)
    d["acq_carryover"] = min(max(w["carryover_frac"], 0.0), 1.0)
    conc = min(max(w["cells_m_per_ml"], 0.0), 1000.0)
    is_open = 1.0 - min(max(w["clog_frac"], 0.0), 1.0)
    arriving = conc * 1000.0 * d["set_sample_ul_min"] * flow / 60.0 * is_open
    d["event_rate_hz"] = arriving * math.exp(-arriving * 0.00001)
    d["events"] = min(d["target_events"], d["event_rate_hz"] * d["max_seconds"])


def check_s6(w, d, look):
    look("event rate, per second", d["event_rate_hz"], 300.0, 3000.0)
    look("events recorded per tube", d["events"], 20000.0, 50000.0)
    look("CD4+ peak median, FITC detector",
         min((d["acq_background"] + d["acq_fitc_signal"]) * d["acq_gain_fitc"], 262143.0),
         10000.0, 40000.0, stops=False)


def act_s7(w, d):
    d["viability_gate"] = 1500.0 * min(max(w["viability_gate_rel"], 0.0001), 10000.0)


def check_s7(w, d, look):
    gate = d["viability_gate"]
    root = 0.5 * math.sqrt(2.0)
    live_in = 0.5 * (1.0 + math.erf(math.log(gate / 150.0) / root))
    dead_in = 0.5 * (1.0 + math.erf(math.log(gate / (150.0 + 10000.0 * d["acq_red_capture"])) / root))
    dead = d["acq_dead_frac"]
    look("events in the live gate, percent",
         100.0 * ((1.0 - dead) * live_in + dead * dead_in), 75.0, 99.0)
    look("FITC into PE value shown in the analysis workspace, percent",
         100.0 * d["comp_fitc_in_pe"] * w["matrix_applied_rel"], 10.0, 35.0, stops=False)


def result(w, d, effect):
    gf = d["acq_gain_fitc"]
    gp = d["acq_gain_pe"]
    applied = min(max(w["matrix_applied_rel"], 0.0), 100.0)
    fp = d["comp_fitc_in_pe"] * applied
    pf = d["comp_pe_in_fitc"] * applied
    det = 1.0 - fp * pf
    if abs(det) < 0.05:
        det = 0.05
    pe_gate = d["pe_gate"] + w["analysis_gate_shift"]
    gate = d["viability_gate"]
    root2 = math.sqrt(2.0)
    live_in = 0.5 * (1.0 + math.erf(math.log(gate / 150.0) / (0.5 * root2)))
    dead_in = 0.5 * (1.0 + math.erf(
        math.log(gate / (150.0 + 10000.0 * d["acq_red_capture"])) / (0.5 * root2)))
    dead = d["acq_dead_frac"]
    back = d["acq_background"]
    percents = []
    for true_frac in (0.03, 0.03 + 0.42 * effect):
        live = (1.0 - dead) * live_in
        groups = [
            (0.4 * live * true_frac, d["acq_fitc_signal"], d["acq_pe_signal"]),
            (0.4 * live * (1.0 - true_frac), d["acq_fitc_signal"], 0.0),
            (0.6 * live * true_frac, 0.0, d["acq_pe_signal"]),
            (0.6 * live * (1.0 - true_frac), 0.0, 0.0),
            (dead * dead_in, 0.3 * d["acq_fitc_signal"], 0.5 * d["acq_pe_signal"]),
        ]
        parent = 0.0
        positive = 0.0
        for share, fitc, pe in groups:
            raw_f = min((back + fitc + 0.02 * pe) * gf, 262143.0)
            raw_p = min((back + pe + 0.2 * fitc) * gp, 262143.0)
            comp_f = (raw_f - pf * raw_p) / det
            comp_p = (raw_p - fp * raw_f) / det
            slope_f = 0.02 * gf - pf * gp
            slope_p = 0.2 * gp - fp * gf
            sd_f = math.sqrt(3600.0 + 8.0 * raw_f + (0.25 * fitc * gf) ** 2
                             + (0.35 * slope_f * pe) ** 2) / abs(det)
            sd_p = math.sqrt(3600.0 + 8.0 * raw_p + (0.35 * pe * gp) ** 2
                             + (0.25 * slope_p * fitc) ** 2) / abs(det)
            in_f = 0.5 * (1.0 + math.erf((comp_f - d["fitc_gate"]) / sd_f / root2))
            in_p = 0.5 * (1.0 + math.erf((comp_p - pe_gate) / sd_p / root2))
            parent += share * in_f
            positive += share * in_f * in_p
        if parent * d["events"] < 20.0:
            return 0.0
        percents.append(100.0 * positive / parent)
    unstim, stim = percents
    carry = d["acq_carryover"]
    stim = (1.0 - carry) * stim + carry * unstim
    mix = min(max(w["label_mix_frac"], 0.0), 1.0)
    shown_stim = (1.0 - mix) * stim + mix * unstim
    shown_unstim = (1.0 - mix) * unstim + mix * stim
    return shown_stim - shown_unstim


FLAT = 15.0
