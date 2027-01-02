NAME = "Inhibitor weighing and stock solution preparation"
SUMMARY = "A powdered enzyme inhibitor is weighed by difference on an analytical balance, made up to a 10 mM stock in DMSO, checked by UV absorbance, frozen and later diluted using the concentration on its label. The diluted stock is incubated with the enzyme in a plate. The result is the fractional inhibition of the enzyme signal compared with vehicle wells."
STEPS = [
    {"id": "s1", "does": "Level the warmed-up balance, run its internal adjustment and read a 20 g check weight"},
    {"id": "s2", "does": "Tare a weighing boat and add powder until the display shows about 25 mg"},
    {"id": "s3", "does": "Tip the powder into a 5 ml volumetric flask and weigh the boat again to get the mass by difference"},
    {"id": "s4", "does": "Fill the flask to the mark with DMSO"},
    {"id": "s5", "does": "Sonicate the flask in a warm bath and inspect it for undissolved solid"},
    {"id": "s6", "does": "Read the UV absorbance of a 1 in 500 dilution, label the stock with its calculated concentration, aliquot and freeze"},
    {"id": "s7", "does": "Thaw and mix an aliquot and dilute it in buffer to 100 uM using the label concentration"},
    {"id": "s8", "does": "Add the working solution to enzyme in the plate and incubate for 30 min at 25 C"},
    {"id": "s9", "does": "Add substrate, read the fluorescence of blank, vehicle and treated wells and calculate fractional inhibition"},
]


def start():
    w = {
        "bal_sens": 1.0,
        "bal_tilt_deg": 0.0,
        "int_weight_err_mg": 0.0,
        "check_weight_err_mg": 0.0,
        "powder_mg": 0.0,
        "powder_active_frac": 0.98,
        "static_mg": 0.0,
        "bal_zero_mg": 0.0,
        "left_on_boat_mg": 0.05,
        "spilled_mg": 0.0,
        "flask_powder_mg": 0.0,
        "flask_cap_err_ml": 0.0,
        "meniscus_err_ml": 0.0,
        "solvent_c": 21.0,
        "dmso_water_frac": 0.001,
        "stock_ml": 0.0,
        "bath_c": 21.0,
        "bath_probe_off_c": 0.0,
        "sonic_power": 1.0,
        "sonic_min": 0.0,
        "stock_mM": 0.0,
        "qc_pip_rel": 0.0,
        "spec_blank_off": 0.0,
        "freezer_c": -20.0,
        "store_days": 7.0,
        "thaw_mix_frac": 1.0,
        "take_pip_rel": 0.0,
        "buffer_rel": 0.0,
        "work_uM": 0.0,
        "well_pip_rel": 0.0,
        "plate_c": 21.0,
        "incub_min": 0.0,
        "enzyme_act": 1.0,
        "well_uM": 0.0,
        "bg_rfu": 200.0,
        "treated_glow_rfu": 0.0,
        "reader_gain": 1.0,
        "substrate_rel": 1.0,
    }
    d = {
        "int_weight_mg": 200000.0,
        "check_weight_mg": 20000.0,
        "bal_gain": 1.0,
        "target_mg": 25.0,
        "gross_read_mg": 0.0,
        "residue_read_mg": 0.0,
        "mass_read_mg": 0.0,
        "coa_active_frac": 0.98,
        "mol_weight": 500.0,
        "flask_ml": 5.0,
        "bath_set_c": 30.0,
        "sonic_set_min": 10.0,
        "qc_dilution": 500.0,
        "ext_coeff": 20000.0,
        "qc_abs": 0.0,
        "label_mM": 0.0,
        "work_target_uM": 100.0,
        "work_total_ul": 1000.0,
        "take_ul": 0.0,
        "buffer_ul": 0.0,
        "intact_frac": 1.0,
        "well_take_ul": 10.0,
        "well_mix_ul": 90.0,
        "plate_set_c": 25.0,
        "incub_set_min": 30.0,
        "bound_frac": 0.0,
        "alive_frac": 1.0,
        "blank_rfu": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["bal_sens", "bal_tilt_deg", "int_weight_err_mg", "check_weight_err_mg"],
    "s2": ["powder_mg", "powder_active_frac", "static_mg", "bal_zero_mg"],
    "s3": ["left_on_boat_mg", "spilled_mg", "flask_powder_mg"],
    "s4": ["flask_cap_err_ml", "meniscus_err_ml", "solvent_c", "dmso_water_frac", "stock_ml"],
    "s5": ["bath_c", "bath_probe_off_c", "sonic_power", "sonic_min", "stock_mM"],
    "s6": ["qc_pip_rel", "spec_blank_off", "freezer_c"],
    "s7": ["store_days", "thaw_mix_frac", "take_pip_rel", "buffer_rel", "work_uM"],
    "s8": ["well_pip_rel", "plate_c", "incub_min", "enzyme_act", "well_uM"],
    "s9": ["bg_rfu", "treated_glow_rfu", "reader_gain", "substrate_rel"],
}

TYPICAL = {
    "bal_sens": 0.0002,
    "bal_tilt_deg": 0.1,
    "int_weight_err_mg": 0.5,
    "check_weight_err_mg": 0.1,
    "powder_mg": 0.1,
    "powder_active_frac": 0.01,
    "static_mg": 0.1,
    "bal_zero_mg": 0.05,
    "left_on_boat_mg": 0.05,
    "spilled_mg": 0.1,
    "flask_powder_mg": 0.1,
    "flask_cap_err_ml": 0.02,
    "meniscus_err_ml": 0.01,
    "solvent_c": 1.0,
    "dmso_water_frac": 0.003,
    "stock_ml": 0.02,
    "bath_c": 1.0,
    "bath_probe_off_c": 0.5,
    "sonic_power": 0.1,
    "sonic_min": 0.5,
    "stock_mM": 0.1,
    "qc_pip_rel": 0.02,
    "spec_blank_off": 0.005,
    "freezer_c": 2.0,
    "store_days": 1.0,
    "thaw_mix_frac": 0.02,
    "take_pip_rel": 0.02,
    "buffer_rel": 0.01,
    "work_uM": 2.0,
    "well_pip_rel": 0.03,
    "plate_c": 0.5,
    "incub_min": 1.0,
    "enzyme_act": 0.1,
    "well_uM": 0.3,
    "bg_rfu": 30.0,
    "treated_glow_rfu": 50.0,
    "reader_gain": 0.05,
    "substrate_rel": 0.05,
}

DRIFTS = ["bal_sens", "bal_tilt_deg", "bal_zero_mg", "solvent_c", "dmso_water_frac", "bath_c", "stock_mM", "freezer_c", "work_uM", "plate_c", "enzyme_act"]


def act_s1(w, d):
    tilt = max(-89.0, min(89.0, w["bal_tilt_deg"]))
    signal = (d["int_weight_mg"] + w["int_weight_err_mg"]) * w["bal_sens"] * math.cos(math.radians(tilt))
    d["bal_gain"] = d["int_weight_mg"] / max(1.0, signal)


def check_s1(w, d, look):
    tilt = max(-89.0, min(89.0, w["bal_tilt_deg"]))
    look("balance level bubble, degrees off level", w["bal_tilt_deg"], -0.5, 0.5)
    signal = (d["check_weight_mg"] + w["check_weight_err_mg"]) * w["bal_sens"] * math.cos(math.radians(tilt))
    look("balance display with 20 g check weight, mg", signal * d["bal_gain"], 19990.0, 20010.0)


def act_s2(w, d):
    tilt = max(-89.0, min(89.0, w["bal_tilt_deg"]))
    response = max(1e-9, w["bal_sens"] * math.cos(math.radians(tilt)))
    gain = max(1e-9, d["bal_gain"])
    needed = (d["target_mg"] / gain - w["bal_zero_mg"] - w["static_mg"]) / response
    w["powder_mg"] = max(0.0, min(100.0, needed))
    d["gross_read_mg"] = (w["powder_mg"] * response + w["bal_zero_mg"] + w["static_mg"]) * d["bal_gain"]


def check_s2(w, d, look):
    tilt = max(-89.0, min(89.0, w["bal_tilt_deg"]))
    force = w["powder_mg"] * w["bal_sens"] * math.cos(math.radians(tilt)) + w["bal_zero_mg"] + w["static_mg"]
    look("balance display with powder on tared boat, mg", force * d["bal_gain"], 24.0, 26.0)


def act_s3(w, d):
    tilt = max(-89.0, min(89.0, w["bal_tilt_deg"]))
    left = max(0.0, min(max(0.0, w["powder_mg"]), w["left_on_boat_mg"]))
    w["flask_powder_mg"] = max(0.0, w["powder_mg"] - left - max(0.0, w["spilled_mg"]))
    force = left * w["bal_sens"] * math.cos(math.radians(tilt)) + w["bal_zero_mg"]
    d["residue_read_mg"] = force * d["bal_gain"]
    d["mass_read_mg"] = d["gross_read_mg"] - d["residue_read_mg"]


def check_s3(w, d, look):
    look("balance display with emptied boat, mg", d["residue_read_mg"], -0.5, 0.5)
    look("powder mass by difference, mg", d["mass_read_mg"], 23.5, 26.5)


def act_s4(w, d):
    filled = d["flask_ml"] + w["flask_cap_err_ml"] + w["meniscus_err_ml"]
    shrink = 1.0 - 0.00093 * (w["solvent_c"] - 20.0)
    w["stock_ml"] = max(0.05, filled * max(0.1, shrink))


def check_s4(w, d, look):
    look("meniscus against the flask mark by eye, ml", w["meniscus_err_ml"], -0.05, 0.05)
    look("bench thermometer beside the solvent, C", w["solvent_c"], 18.5, 25.0, stops=False)


def act_s5(w, d):
    w["bath_c"] = d["bath_set_c"] - w["bath_probe_off_c"]
    w["sonic_min"] = d["sonic_set_min"]
    warm = max(-50.0, min(100.0, w["bath_c"] - 30.0))
    rate = 0.6 * max(0.0, w["sonic_power"]) * math.exp(0.04 * warm)
    exposure = max(0.0, min(700.0, rate * max(0.0, w["sonic_min"])))
    total = max(0.0, w["flask_powder_mg"]) * max(0.0, w["powder_active_frac"]) / d["mol_weight"] / max(0.05, w["stock_ml"]) * 1000.0
    water = max(0.0, min(1.0, w["dmso_water_frac"]))
    limit = 60.0 * math.exp(-30.0 * water) * math.exp(0.02 * warm)
    w["stock_mM"] = min(total * (1.0 - math.exp(-exposure)), limit)


def check_s5(w, d, look):
    look("sonicator bath display, C", w["bath_c"] + w["bath_probe_off_c"], 27.0, 33.0)
    total = max(0.0, w["flask_powder_mg"]) * max(0.0, w["powder_active_frac"]) / d["mol_weight"] / max(0.05, w["stock_ml"]) * 1000.0
    solid = max(0.0, total - w["stock_mM"]) * d["mol_weight"] / 1000.0
    look("undissolved solid seen against the light, mg per ml", solid, 0.0, 0.2)


def act_s6(w, d):
    d["label_mM"] = d["mass_read_mg"] * d["coa_active_frac"] / d["mol_weight"] / d["flask_ml"] * 1000.0
    molar = max(0.0, w["stock_mM"]) / 1000.0 * max(0.0, 1.0 + w["qc_pip_rel"]) / d["qc_dilution"]
    d["qc_abs"] = min(3.5, molar * d["ext_coeff"] + w["spec_blank_off"])


def check_s6(w, d, look):
    look("UV absorbance of 1 in 500 dilution", d["qc_abs"], 0.35, 0.43, stops=False)
    look("freezer display, C", w["freezer_c"], -25.0, -15.0)


def act_s7(w, d):
    warm = max(-100.0, min(150.0, w["freezer_c"] + 20.0))
    loss = 0.002 * math.exp(0.09 * warm) * max(0.0, w["store_days"])
    d["intact_frac"] = math.exp(-min(700.0, loss))
    wanted = d["work_target_uM"] * d["work_total_ul"] / (max(1e-6, d["label_mM"]) * 1000.0)
    d["take_ul"] = max(0.5, min(100.0, wanted))
    d["buffer_ul"] = d["work_total_ul"] - d["take_ul"]
    taken = d["take_ul"] * max(0.0, 1.0 + w["take_pip_rel"])
    buffer = d["buffer_ul"] * max(0.0, 1.0 + w["buffer_rel"])
    drawn_uM = max(0.0, w["stock_mM"]) * 1000.0 * d["intact_frac"] * max(0.0, w["thaw_mix_frac"])
    w["work_uM"] = drawn_uM * taken / max(1e-6, taken + buffer)


def check_s7(w, d, look):
    look("volume set on the stock pipette, ul", d["take_ul"], 8.0, 13.0)
    filled = d["take_ul"] * max(0.0, 1.0 + w["take_pip_rel"]) + d["buffer_ul"] * max(0.0, 1.0 + w["buffer_rel"])
    look("liquid level against tube graduations, ul", filled, 900.0, 1100.0, stops=False)


def act_s8(w, d):
    w["plate_c"] = d["plate_set_c"]
    w["incub_min"] = d["incub_set_min"]
    added = d["well_take_ul"] * max(0.0, 1.0 + w["well_pip_rel"])
    w["well_uM"] = max(0.0, w["work_uM"]) * added / (added + d["well_mix_ul"])
    dose = max(0.0, min(1000000.0, w["well_uM"]))
    occupancy = dose * dose / (dose * dose + 25.0)
    warm = max(-50.0, min(100.0, w["plate_c"] - 25.0))
    exposure = 0.15 * math.exp(0.05 * warm) * max(0.0, w["incub_min"])
    d["bound_frac"] = occupancy * (1.0 - math.exp(-min(700.0, exposure)))
    d["alive_frac"] = 1.0 / (1.0 + math.exp(0.5 * (warm - 20.0)))


def check_s8(w, d, look):
    look("plate incubator display, C", w["plate_c"], 23.5, 26.5)
    look("incubation timer, min", w["incub_min"], 27.0, 33.0)


def act_s9(w, d):
    d["blank_rfu"] = max(0.0, min(65000.0, max(0.0, w["bg_rfu"]) * max(0.0, w["reader_gain"])))


def check_s9(w, d, look):
    substrate = max(0.0, min(1000000.0, w["substrate_rel"]))
    speed = 2.0 * substrate / (1.0 + substrate)
    light = 20000.0 * max(0.0, w["enzyme_act"]) * d["alive_frac"] * speed + max(0.0, w["bg_rfu"])
    look("blank wells, RFU", d["blank_rfu"], 50.0, 1000.0)
    look("vehicle wells, RFU", min(65000.0, light * max(0.0, w["reader_gain"])), 10000.0, 40000.0)


def result(w, d, effect):
    substrate = max(0.0, min(1000000.0, w["substrate_rel"]))
    speed = 2.0 * substrate / (1.0 + substrate)
    full = min(1e12, 20000.0 * max(0.0, w["enzyme_act"]) * d["alive_frac"] * speed)
    gain = max(0.0, min(1e12, w["reader_gain"]))
    background = max(0.0, min(1e12, w["bg_rfu"]))
    glow = max(0.0, min(1e12, w["treated_glow_rfu"]))
    vehicle = min(65000.0, (full + background) * gain)
    treated = min(65000.0, (full * (1.0 - effect * d["bound_frac"]) + background + glow) * gain)
    span = vehicle - d["blank_rfu"]
    if span < 500.0:
        return 0.0
    return max(-1.0, min(1.0, 1.0 - (treated - d["blank_rfu"]) / span))


FLAT = 0.5
