NAME = "Sandwich ELISA with standard curve"
SUMMARY = "A 96-well plate is coated with capture antibody, blocked, loaded with a cytokine standard series and with diluted samples from treated and control cultures, then developed with biotinylated antibody, streptavidin-HRP and TMB. The absorbances are turned into concentrations with the standard curve on the same plate. The result is the cytokine concentration in treated samples minus that in control samples, in pg/ml."
STEPS = [
    {"id": "s1", "does": "Dilute capture antibody in pH 9.6 carbonate buffer, pipette 100 ul per well and leave the plate in the fridge overnight"},
    {"id": "s2", "does": "Empty the plate, weigh BSA for the blocking buffer and block the wells for 60 min"},
    {"id": "s3", "does": "Reconstitute the lyophilised standard, let it dissolve and make the two-fold dilution series"},
    {"id": "s4", "does": "Load standards, QC pool and diluted samples and incubate 120 min on the shaking incubator"},
    {"id": "s5", "does": "Wash the plate four times on the plate washer and blot it"},
    {"id": "s6", "does": "Incubate with biotinylated detection antibody and then with streptavidin-HRP"},
    {"id": "s7", "does": "Wash again on the same washer program, add TMB and develop for 15 min at room temperature"},
    {"id": "s8", "does": "Add stop solution, read the plate at 450 nm with 570 nm reference and read the samples off the standard curve"},
]


def start():
    w = {
        "p200_err": 0.0,
        "capture_stock_mg_ml": 0.5,
        "coat_ug_ml": 0.0,
        "coat_ul": 0.0,
        "ph_meter_off": 0.0,
        "coat_ph": 9.6,
        "fridge_off_c": 0.0,
        "fridge_c": 4.0,
        "coat_h": 0.0,
        "balance_off_g": 0.0,
        "block_bsa_pct": 0.0,
        "block_ul": 0.0,
        "block_min": 0.0,
        "p1000_err": 0.0,
        "std_vial_ng": 10.0,
        "std_recon_ml": 0.0,
        "std_rest_min": 0.0,
        "serial_transfer_ul": 0.0,
        "serial_diluent_ul": 0.0,
        "well_std_ul": 0.0,
        "well_sample_ul": 0.0,
        "sample_dilution": 1.0,
        "sample_lost_frac": 0.0,
        "incub_off_c": 0.0,
        "incub_c": 22.0,
        "shaker_rpm": 0.0,
        "incub_min": 0.0,
        "washer_pump_err": 0.0,
        "nozzle_off_mm": 0.0,
        "wash_ul": 0.0,
        "wash_residual_ul": 0.0,
        "wash_cycles_done": 0.0,
        "detect_ab_ng_ml": 0.0,
        "detect_ul": 0.0,
        "detect_min": 0.0,
        "hrp_dilution": 200.0,
        "hrp_activity": 1.0,
        "hrp_min": 0.0,
        "tmb_ul": 0.0,
        "tmb_strength": 1.0,
        "tmb_preoxidised_od": 0.0,
        "room_off_c": 0.0,
        "room_c": 22.0,
        "tmb_min": 0.0,
        "stop_ul": 0.0,
        "read_delay_min": 0.0,
        "reader_gain_err": 0.0,
        "filter_off_nm": 0.0,
        "stray_light_frac": 0.0003,
        "plate_haze_od": 0.04,
    }
    d = {
        "capture_label_mg_ml": 0.5,
        "coat_set_ug_ml": 2.0,
        "coat_set_ul": 100.0,
        "coat_set_ph": 9.6,
        "fridge_set_c": 4.0,
        "coat_set_h": 16.0,
        "bsa_set_g": 0.5,
        "block_buffer_ml": 50.0,
        "block_set_ul": 300.0,
        "block_set_min": 60.0,
        "std_recon_set_ml": 1.0,
        "std_rest_set_min": 15.0,
        "std_predilution": 10.0,
        "serial_set_ul": 250.0,
        "well_set_ul": 100.0,
        "sample_dilution_entered": 2.0,
        "incub_set_c": 25.0,
        "shaker_set_rpm": 500.0,
        "incub_set_min": 120.0,
        "wash_set_ul": 300.0,
        "wash_set_cycles": 4.0,
        "detect_set_ng_ml": 200.0,
        "detect_set_min": 60.0,
        "hrp_set_dilution": 200.0,
        "hrp_set_min": 20.0,
        "tmb_set_ul": 100.0,
        "room_set_c": 22.0,
        "tmb_set_min": 15.0,
        "stop_set_ul": 50.0,
        "read_delay_set_min": 5.0,
        "std_top_entered_pg_ml": 1000.0,
        "std_ratio_entered": 2.0,
        "lod_od_above_blank": 0.05,
        "coat_done": 0.0,
        "unblocked": 1.0,
        "bound_done": 0.0,
        "coat_kept": 1.0,
        "label_done": 0.0,
        "hrp_left": 0.0,
        "develop_done": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["p200_err", "capture_stock_mg_ml", "coat_ug_ml", "coat_ul", "ph_meter_off", "coat_ph", "fridge_off_c", "fridge_c", "coat_h"],
    "s2": ["balance_off_g", "block_bsa_pct", "block_ul", "block_min"],
    "s3": ["p1000_err", "std_vial_ng", "std_recon_ml", "std_rest_min", "serial_transfer_ul", "serial_diluent_ul"],
    "s4": ["well_std_ul", "well_sample_ul", "sample_dilution", "sample_lost_frac", "incub_off_c", "incub_c", "shaker_rpm", "incub_min"],
    "s5": ["washer_pump_err", "nozzle_off_mm", "wash_ul", "wash_residual_ul", "wash_cycles_done"],
    "s6": ["detect_ab_ng_ml", "detect_ul", "detect_min", "hrp_dilution", "hrp_activity", "hrp_min"],
    "s7": ["tmb_ul", "tmb_strength", "tmb_preoxidised_od", "room_off_c", "room_c", "tmb_min"],
    "s8": ["stop_ul", "read_delay_min", "reader_gain_err", "filter_off_nm", "stray_light_frac", "plate_haze_od"],
}

TYPICAL = {
    "p200_err": 0.02,
    "capture_stock_mg_ml": 0.03,
    "coat_ug_ml": 0.1,
    "coat_ul": 3.0,
    "ph_meter_off": 0.05,
    "coat_ph": 0.05,
    "fridge_off_c": 1.0,
    "fridge_c": 1.0,
    "coat_h": 1.0,
    "balance_off_g": 0.003,
    "block_bsa_pct": 0.03,
    "block_ul": 8.0,
    "block_min": 5.0,
    "p1000_err": 0.01,
    "std_vial_ng": 0.5,
    "std_recon_ml": 0.01,
    "std_rest_min": 2.0,
    "serial_transfer_ul": 4.0,
    "serial_diluent_ul": 4.0,
    "well_std_ul": 3.0,
    "well_sample_ul": 3.0,
    "sample_dilution": 0.05,
    "sample_lost_frac": 0.03,
    "incub_off_c": 0.5,
    "incub_c": 0.5,
    "shaker_rpm": 15.0,
    "incub_min": 3.0,
    "washer_pump_err": 0.03,
    "nozzle_off_mm": 0.1,
    "wash_ul": 10.0,
    "wash_residual_ul": 2.0,
    "wash_cycles_done": 0.2,
    "detect_ab_ng_ml": 10.0,
    "detect_ul": 3.0,
    "detect_min": 3.0,
    "hrp_dilution": 8.0,
    "hrp_activity": 0.05,
    "hrp_min": 1.0,
    "tmb_ul": 3.0,
    "tmb_strength": 0.04,
    "tmb_preoxidised_od": 0.01,
    "room_off_c": 1.0,
    "room_c": 1.0,
    "tmb_min": 0.5,
    "stop_ul": 2.0,
    "read_delay_min": 2.0,
    "reader_gain_err": 0.01,
    "filter_off_nm": 1.0,
    "stray_light_frac": 0.0001,
    "plate_haze_od": 0.005,
}

DRIFTS = ["fridge_c", "incub_c", "room_c"]


def act_s1(w, d):
    w["coat_ug_ml"] = d["coat_set_ug_ml"] * w["capture_stock_mg_ml"] / d["capture_label_mg_ml"]
    w["coat_ul"] = max(0.0, d["coat_set_ul"] * (1.0 + w["p200_err"]))
    w["coat_ph"] = d["coat_set_ph"] - w["ph_meter_off"]
    w["fridge_c"] = d["fridge_set_c"] + w["fridge_off_c"]
    w["coat_h"] = d["coat_set_h"]


def check_s1(w, d, look):
    look("pH meter in the coating buffer", w["coat_ph"] + w["ph_meter_off"], 9.4, 9.8)
    look("fridge door display, C", w["fridge_c"] - w["fridge_off_c"], 2.0, 8.0)
    look("coating time from the notebook, h", w["coat_h"], 12.0, 24.0, stops=False)


def act_s2(w, d):
    amount = min(100.0, max(0.0, w["coat_ug_ml"] * w["coat_ul"] / 200.0))
    cover = 1.15 * amount / (amount + 0.15)
    ph_gap = min(20.0, max(-20.0, w["coat_ph"] - 9.6))
    ph_part = math.exp(-(ph_gap / 2.0) * (ph_gap / 2.0))
    hours = min(1000.0, max(0.0, w["coat_h"]))
    time_part = 1.0 - math.exp(-hours / 4.0)
    temp = min(200.0, max(-100.0, w["fridge_c"]))
    temp_part = 1.0 / (1.0 + math.exp((temp - 50.0) / 3.0))
    if temp < -2.0:
        temp_part = temp_part * 0.6
    d["coat_done"] = cover * ph_part * time_part * temp_part
    true_g = d["bsa_set_g"] - w["balance_off_g"]
    w["block_bsa_pct"] = max(0.0, 100.0 * true_g / d["block_buffer_ml"])
    w["block_ul"] = max(0.0, d["block_set_ul"] * (1.0 + w["p200_err"]))
    w["block_min"] = d["block_set_min"]


def check_s2(w, d, look):
    look("balance display for the BSA, g", w["block_bsa_pct"] * d["block_buffer_ml"] / 100.0 + w["balance_off_g"], 0.48, 0.52)
    look("bench timer for blocking, min", w["block_min"], 45.0, 120.0)


def act_s3(w, d):
    w["std_recon_ml"] = max(0.0, d["std_recon_set_ml"] * (1.0 + w["p1000_err"]))
    w["std_rest_min"] = d["std_rest_set_min"]
    w["serial_transfer_ul"] = max(0.0, d["serial_set_ul"] * (1.0 + w["p1000_err"]))
    w["serial_diluent_ul"] = max(0.0, d["serial_set_ul"] * (1.0 + w["p1000_err"]))


def check_s3(w, d, look):
    look("volume set on the P1000 for the standard, ml", d["std_recon_set_ml"], 0.99, 1.01)
    look("bench timer for dissolving the standard, min", w["std_rest_min"], 10.0, 30.0)


def act_s4(w, d):
    bsa = min(100.0, max(0.0, w["block_bsa_pct"]))
    minutes = min(10000.0, max(0.0, w["block_min"]))
    reach = min(1.0, max(0.0, w["block_ul"] / 200.0))
    blocked = reach * min(1.0, 1.05 * bsa / (bsa + 0.05)) * (1.0 - math.exp(-minutes / 12.0))
    d["unblocked"] = 1.0 - blocked
    w["well_std_ul"] = max(0.0, d["well_set_ul"] * (1.0 + w["p200_err"]))
    w["well_sample_ul"] = max(0.0, d["well_set_ul"] * (1.0 + w["p200_err"]))
    w["sample_dilution"] = d["sample_dilution_entered"]
    w["incub_c"] = d["incub_set_c"] + w["incub_off_c"]
    w["shaker_rpm"] = d["shaker_set_rpm"]
    w["incub_min"] = d["incub_set_min"]


def check_s4(w, d, look):
    look("incubator display, C", w["incub_c"] - w["incub_off_c"], 23.0, 27.0)
    look("shaker speed display, rpm", w["shaker_rpm"], 400.0, 600.0)
    look("bench timer for the sample incubation, min", w["incub_min"], 110.0, 135.0)
    look("well fill level by eye, ul", 20.0 * round(min(1000.0, max(0.0, w["well_sample_ul"])) / 20.0), 70.0, 130.0, stops=False)


def act_s5(w, d):
    temp = min(150.0, max(-50.0, w["incub_c"]))
    temp_part = math.exp(0.04 * (temp - 25.0)) / (1.0 + math.exp((temp - 55.0) / 2.5))
    mix_part = 0.5 + 0.5 * min(1.0, max(0.0, w["shaker_rpm"] / 400.0))
    minutes = min(10000.0, max(0.0, w["incub_min"]))
    d["bound_done"] = 1.0 - math.exp(-0.02 * temp_part * mix_part * minutes)
    w["wash_ul"] = max(0.0, d["wash_set_ul"] * (1.0 + w["washer_pump_err"]))
    w["wash_residual_ul"] = max(0.0, 4.0 + 30.0 * w["nozzle_off_mm"])
    w["wash_cycles_done"] = d["wash_set_cycles"]


def check_s5(w, d, look):
    look("cycles finished on the washer screen", w["wash_cycles_done"], 3.5, 6.5)
    look("liquid left after blotting by eye, ul", 10.0 * round(min(1000.0, max(0.0, w["wash_residual_ul"])) / 10.0), 0.0, 20.0)


def act_s6(w, d):
    scrape = min(1.0, max(0.0, (-w["nozzle_off_mm"] - 0.3) / 0.5))
    d["coat_kept"] = 1.0 - 0.9 * scrape
    w["detect_ab_ng_ml"] = d["detect_set_ng_ml"]
    w["detect_ul"] = max(0.0, d["well_set_ul"] * (1.0 + w["p200_err"]))
    w["detect_min"] = d["detect_set_min"]
    w["hrp_dilution"] = d["hrp_set_dilution"]
    w["hrp_min"] = d["hrp_set_min"]


def check_s6(w, d, look):
    look("bench timer for the detection antibody, min", w["detect_min"], 50.0, 75.0)
    look("bench timer for streptavidin-HRP, min", w["hrp_min"], 15.0, 30.0)
    look("incubator display during detection, C", w["incub_c"] - w["incub_off_c"], 23.0, 27.0)


def act_s7(w, d):
    temp = min(150.0, max(-50.0, w["incub_c"]))
    temp_part = math.exp(0.04 * (temp - 25.0)) / (1.0 + math.exp((temp - 55.0) / 2.5))
    volume = min(350.0, max(0.0, w["detect_ul"]))
    residual = min(350.0, max(0.0, w["wash_residual_ul"]))
    undiluted = volume / max(1e-6, volume + residual)
    antibody = min(1000.0, max(0.0, w["detect_ab_ng_ml"] / 200.0)) * undiluted * min(1.0, volume / 50.0)
    antibody_part = 1.3 * antibody / (antibody + 0.3)
    detect_minutes = min(10000.0, max(0.0, w["detect_min"]))
    hrp_minutes = min(10000.0, max(0.0, w["hrp_min"]))
    hrp = min(200.0, 200.0 / max(1.0, w["hrp_dilution"])) * min(100.0, max(0.0, w["hrp_activity"]))
    d["label_done"] = antibody_part * (1.0 - math.exp(-temp_part * detect_minutes / 20.0)) * (1.0 - math.exp(-temp_part * hrp_minutes / 6.0)) * hrp
    wash = min(1000.0, max(0.0, w["wash_ul"]))
    carried = residual / max(1e-6, wash + residual)
    cycles = min(50.0, max(0.0, w["wash_cycles_done"]))
    d["hrp_left"] = hrp * carried ** cycles
    w["tmb_ul"] = max(0.0, d["tmb_set_ul"] * (1.0 + w["p200_err"]))
    w["room_c"] = d["room_set_c"] + w["room_off_c"]
    w["tmb_min"] = d["tmb_set_min"]


def check_s7(w, d, look):
    look("bench timer for TMB, min", w["tmb_min"], 12.0, 18.0)
    look("wall thermometer, C", w["room_c"], 18.0, 26.0, stops=False)
    look("blue tint of the TMB in the trough by eye, OD", round(min(10.0, max(0.0, w["tmb_preoxidised_od"])), 1), 0.0, 0.25)


def act_s8(w, d):
    temp = min(100.0, max(-20.0, w["room_c"]))
    minutes = min(1000.0, max(0.0, w["tmb_min"]))
    strength = min(20.0, max(0.0, w["tmb_strength"]))
    wetted = min(1.0, max(0.0, w["tmb_ul"] / 60.0))
    d["develop_done"] = min(50.0, strength * wetted * math.exp(0.05 * (temp - 22.0)) * minutes / 15.0)
    w["stop_ul"] = max(0.0, d["stop_set_ul"] * (1.0 + w["p200_err"]))
    w["read_delay_min"] = d["read_delay_set_min"]


def check_s8(w, d, look):
    look("blank wells, OD 450-570", result(w, d, 0.0, "blank"), -0.02, 0.15)
    look("top standard, OD 450-570", result(w, d, 0.0, "top"), 1.0, 3.4)
    look("QC pool read off the curve, pg/ml", result(w, d, 0.0, "qc"), 150.0, 250.0)
    look("empty plastic at 570 nm, OD", result(w, d, 0.0, "reference"), 0.0, 0.1, stops=False)
    look("minutes from stop to read", w["read_delay_min"], 0.0, 15.0, stops=False)


def result(w, d, effect, report="difference"):
    rest = min(10000.0, max(0.0, w["std_rest_min"]))
    dissolved = 1.0 - math.exp(-rest / 3.0)
    vial = min(1e6, max(0.0, w["std_vial_ng"]))
    top = vial * dissolved * 1000.0 / max(1e-3, w["std_recon_ml"]) / d["std_predilution"]
    transfer = min(1e6, max(1e-3, w["serial_transfer_ul"]))
    diluent = min(1e6, max(0.0, w["serial_diluent_ul"]))
    ratio = (transfer + diluent) / transfer
    kept = 1.0 - min(1.0, max(0.0, w["sample_lost_frac"]))
    dilution = max(1.0, w["sample_dilution"])
    std_ul = min(350.0, max(0.0, w["well_std_ul"]))
    sample_ul = min(350.0, max(0.0, w["well_sample_ul"]))

    control_true = 120.0
    treated_true = 120.0 + 360.0 * effect
    wells = [(0.0, std_ul)]
    entered = [0.0]
    for i in range(6, -1, -1):
        wells.append((top / ratio ** i, std_ul))
        entered.append(d["std_top_entered_pg_ml"] / d["std_ratio_entered"] ** i)
    wells.append((control_true * kept / dilution, sample_ul))
    wells.append((treated_true * kept / dilution, sample_ul))
    wells.append((200.0, sample_ul))

    full_signal = 6.7 * d["coat_done"] * d["coat_kept"] * d["bound_done"] * d["label_done"] * d["develop_done"]
    background = 0.02 + 6.0 * d["unblocked"] * d["label_done"] * d["develop_done"]
    background += 200.0 * d["hrp_left"] * d["develop_done"]
    background += min(50.0, max(0.0, w["tmb_preoxidised_od"]))
    acid = 0.35 + 0.65 * min(1.0, max(0.0, w["stop_ul"] / 40.0))
    fade = math.exp(-0.003 * min(100000.0, max(0.0, w["read_delay_min"])))
    filter_gap = min(500.0, max(-500.0, w["filter_off_nm"])) / 30.0
    seen = acid * fade * math.exp(-filter_gap * filter_gap)
    haze = min(50.0, max(0.0, w["plate_haze_od"]))
    stray = min(1000.0, max(0.0, w["stray_light_frac"]))
    gain = 1.0 + min(10.0, max(-1.0, w["reader_gain_err"]))
    light_570 = (10.0 ** (-haze) + stray) / (1.0 + stray)
    od_570 = min(4.0, -gain * math.log10(light_570))

    ods = []
    for conc, volume in wells:
        analyte = min(1e9, max(0.0, conc)) * volume / 100.0
        colour = min(50.0, full_signal * analyte / (analyte + 1500.0) + background) * seen
        light_450 = (10.0 ** (-(colour + haze)) + stray) / (1.0 + stray)
        od_450 = min(4.0, -gain * math.log10(light_450))
        ods.append(round(od_450 - od_570, 3))

    curve = ods[:8]
    if report == "blank":
        return curve[0]
    if report == "top":
        return curve[7]
    if report == "reference":
        return round(od_570, 3)

    found = []
    for od in ods[8:]:
        od = max(od, curve[0] + d["lod_od_above_blank"])
        conc = entered[7]
        for i in range(7):
            low_od = curve[i]
            high_od = curve[i + 1]
            if high_od > low_od and low_od <= od <= high_od:
                conc = entered[i] + (entered[i + 1] - entered[i]) * (od - low_od) / (high_od - low_od)
                break
        found.append(conc)
    if report == "qc":
        return found[2]
    return (found[1] - found[0]) * d["sample_dilution_entered"]


FLAT = 150.0
