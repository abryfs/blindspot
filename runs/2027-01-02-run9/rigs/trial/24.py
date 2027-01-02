NAME = "pH-stat titration of lipase activity"
SUMMARY = "An autotitrator holds a stirred tributyrin emulsion at pH 8.0 and 37 C by adding dilute NaOH as a lipase preparation releases butyric acid. The rate of base addition, less the blank rate measured before the enzyme goes in, is divided by the enzyme mass to give specific activity in U/mg. An active preparation gives about 100 U/mg and an inactive one gives about zero."

STEPS = [
    {"id": "s1", "does": "Fill the autotitrator burette with 0.05 M NaOH and purge the dosing line"},
    {"id": "s2", "does": "Standardise the NaOH by titrating a weighed portion of dried potassium hydrogen phthalate"},
    {"id": "s3", "does": "Calibrate the pH electrode in pH 7.00 and pH 10.01 buffers with the temperature probe alongside"},
    {"id": "s4", "does": "Put the tributyrin emulsion in the jacketed vessel, start the stirrer and bring it to 37 C"},
    {"id": "s5", "does": "Titrate the emulsion to pH 8.0 under nitrogen and record the blank rate of base addition"},
    {"id": "s6", "does": "Measure the enzyme stock by A280 and pipette 0.1 ml into the vessel"},
    {"id": "s7", "does": "Hold pH 8.0 for ten minutes while the burette volume is recorded"},
    {"id": "s8", "does": "Take the rate from the recorded volume, subtract the blank and read the specific activity"},
]


def start():
    w = {
        "naoh_molar": 0.05,
        "air_in_line_ml": 0.0,
        "fitting_leak_frac": 0.0,
        "burette_gain": 1.0,
        "balance_gain": 1.0,
        "khp_spilled_g": 0.0,
        "khp_purity": 1.0,
        "electrode_zero_mv": 5.0,
        "electrode_slope_frac": 0.985,
        "buffer7_ph": 7.00,
        "buffer10_ph": 10.01,
        "buffer_c": 25.0,
        "temp_probe_off_c": 0.0,
        "bath_off_c": 0.0,
        "jacket_loss_c": 0.5,
        "vessel_c": 22.0,
        "substrate_mm": 50.0,
        "stir_coupling": 1.0,
        "emulsion_start_ph": 6.8,
        "vessel_ph": 6.8,
        "vessel_buffer_umol_per_ph": 20.0,
        "co2_uptake_umol_min": 0.05,
        "spontaneous_acid_umol_min": 0.15,
        "tip_diffusion_umol_min": 0.01,
        "stock_mg_ml": 1.0,
        "spectro_gain": 1.0,
        "pipette_gain": 1.0,
        "stock_off_ice_h": 0.25,
        "enzyme_added_mg": 0.0,
        "timer_gain": 1.0,
        "enzyme_loss_per_min": 0.002,
        "electrode_film_mv": 0.0,
        "counter_residue_ml": 0.0,
        "entered_mass_error_mg": 0.0,
    }
    d = {
        "khp_display_g": 0.2,
        "naoh_found_molar": 0.05,
        "khp_titre_ml": 0.0,
        "buffer7_label": 7.00,
        "buffer10_label": 10.01,
        "cal_zero_mv": 0.0,
        "cal_slope_frac": 1.0,
        "bath_set_c": 37.5,
        "stir_set_rpm": 600.0,
        "vessel_ml": 20.0,
        "ph_set": 8.0,
        "blank_ml_min": 0.0,
        "stock_found_mg_ml": 1.0,
        "enzyme_set_ml": 0.1,
        "run_set_min": 10.0,
        "max_dose_ml_min": 1.0,
        "run_enzyme_umol": 0.0,
        "run_background_umol": 0.0,
        "run_ph_shift_umol": 0.0,
        "run_umol_per_count_ml": 50.0,
        "run_air_ml": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["naoh_molar", "air_in_line_ml", "fitting_leak_frac", "burette_gain"],
    "s2": ["balance_gain", "khp_spilled_g", "khp_purity"],
    "s3": ["electrode_zero_mv", "electrode_slope_frac", "buffer7_ph", "buffer10_ph", "buffer_c", "temp_probe_off_c"],
    "s4": ["bath_off_c", "jacket_loss_c", "vessel_c", "substrate_mm", "stir_coupling"],
    "s5": ["emulsion_start_ph", "vessel_ph", "vessel_buffer_umol_per_ph", "co2_uptake_umol_min", "spontaneous_acid_umol_min", "tip_diffusion_umol_min"],
    "s6": ["stock_mg_ml", "spectro_gain", "pipette_gain", "stock_off_ice_h", "enzyme_added_mg"],
    "s7": ["timer_gain", "enzyme_loss_per_min", "electrode_film_mv"],
    "s8": ["counter_residue_ml", "entered_mass_error_mg"],
}

TYPICAL = {
    "naoh_molar": 0.0005,
    "air_in_line_ml": 0.002,
    "fitting_leak_frac": 0.005,
    "burette_gain": 0.002,
    "balance_gain": 0.00005,
    "khp_spilled_g": 0.0005,
    "khp_purity": 0.001,
    "electrode_zero_mv": 2.0,
    "electrode_slope_frac": 0.005,
    "buffer7_ph": 0.02,
    "buffer10_ph": 0.03,
    "buffer_c": 1.0,
    "temp_probe_off_c": 0.2,
    "bath_off_c": 0.2,
    "jacket_loss_c": 0.2,
    "vessel_c": 0.3,
    "substrate_mm": 2.5,
    "stir_coupling": 0.03,
    "emulsion_start_ph": 0.2,
    "vessel_ph": 0.03,
    "vessel_buffer_umol_per_ph": 3.0,
    "co2_uptake_umol_min": 0.03,
    "spontaneous_acid_umol_min": 0.03,
    "tip_diffusion_umol_min": 0.01,
    "stock_mg_ml": 0.03,
    "spectro_gain": 0.02,
    "pipette_gain": 0.01,
    "stock_off_ice_h": 0.25,
    "enzyme_added_mg": 0.002,
    "timer_gain": 0.001,
    "enzyme_loss_per_min": 0.002,
    "electrode_film_mv": 1.0,
    "counter_residue_ml": 0.005,
    "entered_mass_error_mg": 0.001,
}

DRIFTS = [
    "naoh_molar",
    "air_in_line_ml",
    "fitting_leak_frac",
    "electrode_zero_mv",
    "electrode_slope_frac",
    "temp_probe_off_c",
    "vessel_c",
    "stir_coupling",
    "vessel_ph",
    "co2_uptake_umol_min",
    "spontaneous_acid_umol_min",
    "tip_diffusion_umol_min",
    "electrode_film_mv",
]


def _clip(x, low, high):
    return max(low, min(high, x))


def _away_from_zero(x, small):
    if abs(x) >= small:
        return x
    return small if x >= 0.0 else -small


def _nernst_mv(temp_c):
    return 0.19842 * (_clip(temp_c, -200.0, 1000.0) + 273.15)


def _electrode_mv(w, ph, temp_c):
    zero = w["electrode_zero_mv"] + w["electrode_film_mv"]
    return zero - w["electrode_slope_frac"] * _nernst_mv(temp_c) * (ph - 7.0)


def _displayed_ph(w, d, ph, temp_c):
    mv = _electrode_mv(w, ph, temp_c)
    seen_c = temp_c + w["temp_probe_off_c"]
    gain = _away_from_zero(d["cal_slope_frac"], 0.001) * _nernst_mv(seen_c)
    return _clip(7.0 - (mv - d["cal_zero_mv"]) / gain, -2.0, 16.0)


def _ph_where_display_meets_set(w, d):
    seen_c = w["vessel_c"] + w["temp_probe_off_c"]
    target_mv = d["cal_zero_mv"] - d["cal_slope_frac"] * _nernst_mv(seen_c) * (d["ph_set"] - 7.0)
    zero = w["electrode_zero_mv"] + w["electrode_film_mv"]
    gain = _away_from_zero(w["electrode_slope_frac"], 0.001) * _nernst_mv(w["vessel_c"])
    return _clip(7.0 - (target_mv - zero) / gain, 0.0, 14.0)


def _base_per_count_ml(w):
    molar = _clip(w["naoh_molar"], 0.000001, 20.0)
    gain = _clip(w["burette_gain"], 0.001, 1000.0)
    reaching = 1.0 - _clip(w["fitting_leak_frac"], 0.0, 0.999)
    return 1000.0 * molar * gain * reaching


def _background_umol_min(w):
    return w["co2_uptake_umol_min"] + w["spontaneous_acid_umol_min"] - w["tip_diffusion_umol_min"]


def act_s1(w, d):
    w["air_in_line_ml"] = max(0.0, w["air_in_line_ml"])


def check_s1(w, d, look):
    look("length of air seen in the dosing tube, mm", max(0.0, w["air_in_line_ml"]) * 1000.0 / 0.785, 0.0, 5.0)


def act_s2(w, d):
    true_g = d["khp_display_g"] / _clip(w["balance_gain"], 0.001, 1000.0) - w["khp_spilled_g"]
    umol = max(0.0, true_g * w["khp_purity"]) / 204.22 * 1000000.0
    titre = umol / _base_per_count_ml(w) + max(0.0, w["air_in_line_ml"])
    d["khp_titre_ml"] = _clip(titre, 0.001, 60.0)
    d["naoh_found_molar"] = d["khp_display_g"] / 204.22 * 1000.0 / d["khp_titre_ml"]
    w["air_in_line_ml"] = 0.0


def check_s2(w, d, look):
    look("balance display with 20 g check weight, g", 20.0 * w["balance_gain"], 19.995, 20.005)
    look("NaOH concentration found against KHP, M", d["naoh_found_molar"], 0.048, 0.052)


def act_s3(w, d):
    mv7 = _electrode_mv(w, w["buffer7_ph"], w["buffer_c"])
    mv10 = _electrode_mv(w, w["buffer10_ph"], w["buffer_c"])
    seen_k = _nernst_mv(w["buffer_c"] + w["temp_probe_off_c"])
    span = d["buffer10_label"] - d["buffer7_label"]
    d["cal_slope_frac"] = (mv7 - mv10) / (seen_k * span)
    d["cal_zero_mv"] = mv7 + d["cal_slope_frac"] * seen_k * (d["buffer7_label"] - 7.0)


def check_s3(w, d, look):
    look("electrode slope from calibration, percent of theory", 100.0 * d["cal_slope_frac"], 95.0, 102.0)
    look("electrode zero from calibration, mV", d["cal_zero_mv"], -30.0, 30.0)
    look("buffer temperature on the probe, C", w["buffer_c"] + w["temp_probe_off_c"], 20.0, 30.0)


def act_s4(w, d):
    w["vessel_c"] = d["bath_set_c"] + w["bath_off_c"] - w["jacket_loss_c"]


def check_s4(w, d, look):
    look("vessel temperature on the probe, C", w["vessel_c"] + w["temp_probe_off_c"], 36.5, 37.5)
    look("stirrer drive speed shown by the titrator, rpm", d["stir_set_rpm"], 550.0, 650.0, stops=False)


def act_s5(w, d):
    held = _ph_where_display_meets_set(w, d)
    w["vessel_ph"] = _clip(max(w["emulsion_start_ph"], held), 0.0, 14.0)
    w["air_in_line_ml"] = 0.0
    rate = max(0.0, _background_umol_min(w)) / _base_per_count_ml(w)
    d["blank_ml_min"] = min(rate, d["max_dose_ml_min"])


def check_s5(w, d, look):
    look("pH shown before enzyme", _displayed_ph(w, d, w["vessel_ph"], w["vessel_c"]), 7.95, 8.05)
    look("blank rate of base addition, ml/min", d["blank_ml_min"], 0.0, 0.015)


def act_s6(w, d):
    d["stock_found_mg_ml"] = w["stock_mg_ml"] * w["spectro_gain"]
    w["enzyme_added_mg"] = max(0.0, w["stock_mg_ml"]) * d["enzyme_set_ml"] * max(0.0, w["pipette_gain"])


def check_s6(w, d, look):
    look("enzyme stock by A280, mg/ml", d["stock_found_mg_ml"], 0.9, 1.1)


def act_s7(w, d):
    minutes = d["run_set_min"] * _clip(w["timer_gain"], 0.0, 1000.0)
    before = _clip(w["vessel_ph"], 0.0, 14.0)
    held = _ph_where_display_meets_set(w, d)
    run_ph = held if held >= before else 0.5 * (held + before)
    temp = _clip(w["vessel_c"], 0.0, 100.0)
    by_temp = 2.0 ** ((temp - 37.0) / 10.0) / (1.0 + math.exp((temp - 52.0) / 2.0))
    by_ph = math.exp(-((run_ph - 8.0) / 1.2) ** 2)
    substrate = max(0.0, w["substrate_mm"])
    by_substrate = substrate / (substrate + 5.0)
    stirring = _clip(w["stir_coupling"], 0.0, 10.0) * d["stir_set_rpm"] / 600.0
    by_stirring = 1.1 * stirring / (stirring + 0.1)
    surviving = math.exp(-0.05 * _clip(w["stock_off_ice_h"], 0.0, 1000.0))
    loss = _clip(w["enzyme_loss_per_min"], 0.0, 100.0) * minutes
    averaged = (1.0 - math.exp(-min(loss, 700.0))) / loss if loss > 0.000001 else 1.0
    units = 110.0 * max(0.0, w["enzyme_added_mg"]) * surviving * by_temp * by_ph * by_substrate * by_stirring
    released = min(units * minutes * averaged, substrate * d["vessel_ml"])
    ionised = 1.0 / (1.0 + 10.0 ** (4.82 - run_ph))
    d["run_enzyme_umol"] = released * ionised
    d["run_background_umol"] = _background_umol_min(w) * minutes
    d["run_ph_shift_umol"] = max(0.0, w["vessel_buffer_umol_per_ph"]) * (held - before)
    d["run_umol_per_count_ml"] = _base_per_count_ml(w)
    d["run_air_ml"] = max(0.0, w["air_in_line_ml"])
    w["vessel_ph"] = held
    w["air_in_line_ml"] = 0.0


def check_s7(w, d, look):
    look("pH shown during the hold", _displayed_ph(w, d, w["vessel_ph"], w["vessel_c"]), 7.95, 8.05)
    look("vessel temperature during the hold, C", w["vessel_c"] + w["temp_probe_off_c"], 36.5, 37.5)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    look("pH shown in pH 7.00 buffer after the run", _displayed_ph(w, d, w["buffer7_ph"], w["buffer_c"]), 6.9, 7.1, stops=False)


def result(w, d, effect):
    needed = max(0.0, effect * d["run_enzyme_umol"] + d["run_background_umol"] + d["run_ph_shift_umol"])
    dosed = needed / max(0.000001, d["run_umol_per_count_ml"])
    if needed > 0.0:
        dosed += d["run_air_ml"]
    counted = min(dosed, d["max_dose_ml_min"] * d["run_set_min"]) + w["counter_residue_ml"]
    net_ml_min = counted / d["run_set_min"] - d["blank_ml_min"]
    mass = d["stock_found_mg_ml"] * d["enzyme_set_ml"] + w["entered_mass_error_mg"]
    return net_ml_min * d["naoh_found_molar"] * 1000.0 / max(0.0001, mass)


FLAT = 50.0
