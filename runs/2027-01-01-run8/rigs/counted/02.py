NAME = "Vibratome acute hippocampal slice run"
SUMMARY = "A chilled mouse brain block is cut into 300 um hippocampal slices on a vibratome, and the slices are recovered in warm oxygenated solution. One slice is moved to a recording chamber, where a potentiating drug is washed in after a baseline. The result is the percent change in field EPSP slope from baseline."
STEPS = [
    {"id": "s1", "does": "Weigh and dissolve the sucrose cutting solution, bubble it with carbogen, and measure osmolality and pH"},
    {"id": "s2", "does": "Pack the ice tray, fill the slicing chamber with cutting solution and let it chill"},
    {"id": "s3", "does": "Mount a new blade, set the amplitude and trim the vertical deflection with the optical blade checker"},
    {"id": "s4", "does": "Remove the brain into cold solution, trim the block and glue it to the specimen plate"},
    {"id": "s5", "does": "Cut 300 um slices at slow advance and collect six of them"},
    {"id": "s6", "does": "Recover the slices at 34 C for 30 minutes in the bubbled holding chamber"},
    {"id": "s7", "does": "Place a slice in the recording chamber, position the electrodes and record a 20 minute baseline"},
    {"id": "s8", "does": "Add the drug to the perfusion reservoir, wash it in for 30 minutes and read the change in field EPSP slope"},
]

def start():
    w = {
        "balance_off_g": 0.0,
        "water_off_ml": 0.0,
        "cut_osm": 0.0,
        "osmometer_off": 0.0,
        "gas_co2_pct": 5.0,
        "ph_meter_off": 0.0,
        "rotameter_off_l_min": 0.0,
        "carbogen_l_min": 0.0,
        "chamber_c": 20.0,
        "ice_fill": 1.0,
        "probe_off_c": 0.0,
        "blade_dull": 0.0,
        "z_deflect_um": 3.0,
        "vibrocheck_off_um": 0.0,
        "amp_off_mm": 0.0,
        "dissect_s": 60.0,
        "block_tilt_deg": 0.0,
        "glue_hold": 1.0,
        "stage_gain": 1.0,
        "advance_gain": 1.0,
        "slice_um": 0.0,
        "dead_um": 0.0,
        "recover_bath_off_c": 0.0,
        "recover_cool_c": 0.0,
        "recover_min_err": 0.0,
        "recover_frit_open": 1.0,
        "pump_gain": 1.0,
        "perf_ml_min": 0.0,
        "rec_c": 22.0,
        "rec_probe_off_c": 0.0,
        "elec_off_um": 0.0,
        "stim_gain": 1.0,
        "amp_gain": 1.0,
        "creep_pct": 0.0,
        "stock_mm": 50.0,
        "pipette_off_ul": 0.0,
        "reservoir_off_ml": 0.0,
        "wash_min_err": 0.0,
    }
    d = {
        "sucrose_g": 75.2,
        "water_ml": 1000.0,
        "flow_set_l_min": 0.5,
        "z_target_um": 0.3,
        "amp_set_mm": 1.0,
        "advance_set_mm_s": 0.1,
        "step_um": 300.0,
        "recover_set_c": 34.0,
        "recover_set_min": 30.0,
        "recovered": 0.0,
        "pump_set_ml_min": 2.0,
        "rec_set_c": 32.0,
        "stim_set_ua": 50.0,
        "base_slope": 0.0,
        "drug_set_ul": 100.0,
        "reservoir_ml": 100.0,
        "wash_set_min": 30.0,
        "drug_reached": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["balance_off_g", "water_off_ml", "cut_osm", "osmometer_off", "gas_co2_pct", "ph_meter_off", "rotameter_off_l_min", "carbogen_l_min"],
    "s2": ["chamber_c", "ice_fill", "probe_off_c"],
    "s3": ["blade_dull", "z_deflect_um", "vibrocheck_off_um", "amp_off_mm"],
    "s4": ["dissect_s", "block_tilt_deg", "glue_hold"],
    "s5": ["stage_gain", "advance_gain", "slice_um", "dead_um"],
    "s6": ["recover_bath_off_c", "recover_cool_c", "recover_min_err", "recover_frit_open"],
    "s7": ["pump_gain", "perf_ml_min", "rec_c", "rec_probe_off_c", "elec_off_um", "stim_gain", "amp_gain", "creep_pct"],
    "s8": ["stock_mm", "pipette_off_ul", "reservoir_off_ml", "wash_min_err"],
}

TYPICAL = {
    "balance_off_g": 0.05,
    "water_off_ml": 5.0,
    "cut_osm": 3.0,
    "osmometer_off": 2.0,
    "gas_co2_pct": 0.1,
    "ph_meter_off": 0.02,
    "rotameter_off_l_min": 0.03,
    "carbogen_l_min": 0.05,
    "chamber_c": 0.5,
    "ice_fill": 0.05,
    "probe_off_c": 0.3,
    "blade_dull": 0.05,
    "z_deflect_um": 0.2,
    "vibrocheck_off_um": 0.1,
    "amp_off_mm": 0.03,
    "dissect_s": 10.0,
    "block_tilt_deg": 2.0,
    "glue_hold": 0.03,
    "stage_gain": 0.01,
    "advance_gain": 0.03,
    "slice_um": 5.0,
    "dead_um": 4.0,
    "recover_bath_off_c": 0.4,
    "recover_cool_c": 0.3,
    "recover_min_err": 1.0,
    "recover_frit_open": 0.05,
    "pump_gain": 0.04,
    "perf_ml_min": 0.1,
    "rec_c": 0.3,
    "rec_probe_off_c": 0.3,
    "elec_off_um": 15.0,
    "stim_gain": 0.03,
    "amp_gain": 0.01,
    "creep_pct": 1.5,
    "stock_mm": 1.5,
    "pipette_off_ul": 1.5,
    "reservoir_off_ml": 2.0,
    "wash_min_err": 1.0,
}

DRIFTS = ["cut_osm", "osmometer_off", "gas_co2_pct", "ph_meter_off", "rotameter_off_l_min", "carbogen_l_min", "chamber_c", "ice_fill", "probe_off_c", "blade_dull", "z_deflect_um", "amp_off_mm", "glue_hold", "perf_ml_min", "rec_c", "rec_probe_off_c", "elec_off_um", "stim_gain", "amp_gain", "creep_pct"]

def act_s1(w, d):
    grams = max(0.0, d["sucrose_g"] - w["balance_off_g"])
    litres = max(1.0, d["water_ml"] + w["water_off_ml"]) / 1000.0
    w["cut_osm"] = (90.0 + 220.0 * grams / 75.2) / litres
    w["carbogen_l_min"] = max(0.0, d["flow_set_l_min"] - w["rotameter_off_l_min"])

def check_s1(w, d, look):
    co2 = min(100.0, max(0.05, w["gas_co2_pct"]))
    look("freezing point osmometer, mOsm/kg", w["cut_osm"] + w["osmometer_off"], 300.0, 320.0)
    look("pH meter in bubbled solution", 7.35 + math.log10(5.0 / co2) + w["ph_meter_off"], 7.25, 7.45)
    look("carbogen rotameter, L/min", w["carbogen_l_min"] + w["rotameter_off_l_min"], 0.3, 0.8)

def act_s2(w, d):
    fill = min(1.0, max(0.0, w["ice_fill"]))
    w["chamber_c"] = 1.5 + 18.5 * (1.0 - fill)

def check_s2(w, d, look):
    look("thermocouple in slicing chamber, C", w["chamber_c"] + w["probe_off_c"], 0.0, 4.0)

def act_s3(w, d):
    w["z_deflect_um"] = d["z_target_um"] - w["vibrocheck_off_um"]

def check_s3(w, d, look):
    look("optical blade checker vertical deflection, um", abs(w["z_deflect_um"] + w["vibrocheck_off_um"]), 0.0, 1.0)
    look("amplitude shown on controller, mm", d["amp_set_mm"], 0.8, 1.2, stops=False)

def act_s4(w, d):
    w["glue_hold"] = min(1.0, max(0.0, w["glue_hold"]))

def check_s4(w, d, look):
    hold = min(1.0, max(0.0, w["glue_hold"]))
    look("stopwatch from decapitation to cold solution, s", w["dissect_s"], 20.0, 120.0, stops=False)
    look("block movement when nudged with a brush, mm", 2.0 * (1.0 - hold), 0.0, 0.5)
    look("block tilt judged by eye, degrees", w["block_tilt_deg"], -10.0, 10.0)

def act_s5(w, d):
    co2 = min(100.0, max(0.05, w["gas_co2_pct"]))
    osm_e = (w["cut_osm"] - 310.0) / 40.0
    ph_e = math.log10(5.0 / co2) / 0.3
    oxy = min(1.0, max(0.0, w["carbogen_l_min"]) / 0.3)
    speed = abs(d["advance_set_mm_s"] * w["advance_gain"])
    amp = max(0.0, d["amp_set_mm"] + w["amp_off_mm"])
    hold = min(1.0, max(0.0, w["glue_hold"]))
    dead = 40.0
    dead += 15.0 * osm_e * osm_e + 15.0 * ph_e * ph_e
    dead += 3.0 * max(0.0, w["chamber_c"] - 4.0) + 40.0 * max(0.0, -0.5 - w["chamber_c"])
    dead += 8.0 * max(0.0, abs(w["z_deflect_um"]) - 0.5)
    dead += 60.0 * max(0.0, w["blade_dull"])
    dead += 400.0 * max(0.0, speed - 0.15)
    dead += 60.0 * max(0.0, 0.8 - amp)
    dead += 0.4 * max(0.0, w["dissect_s"] - 75.0)
    dead += 50.0 * (1.0 - oxy)
    w["dead_um"] = dead
    w["slice_um"] = max(0.0, d["step_um"] * w["stage_gain"] * (1.0 - 0.8 * (1.0 - hold)))

def check_s5(w, d, look):
    hold = min(1.0, max(0.0, w["glue_hold"]))
    look("section thickness shown on controller, um", d["step_um"], 290.0, 310.0, stops=False)
    look("thermocouple in slicing chamber during cutting, C", w["chamber_c"] + w["probe_off_c"], 0.0, 4.0)
    look("whole slices collected, of six", 6.0 * hold, 4.0, 6.5)

def act_s6(w, d):
    temp = d["recover_set_c"] + w["recover_bath_off_c"] - w["recover_cool_c"]
    temp_e = (temp - 34.0) / 6.0
    minutes = max(0.0, d["recover_set_min"] + w["recover_min_err"])
    frit = min(1.0, max(0.0, w["recover_frit_open"]))
    oxy = min(1.0, max(0.0, w["carbogen_l_min"]) * frit / 0.3)
    d["recovered"] = min(1.0, minutes / 30.0) * oxy / (1.0 + temp_e * temp_e)

def check_s6(w, d, look):
    look("water bath display, C", d["recover_set_c"] - w["recover_cool_c"], 33.0, 35.0)
    look("carbogen rotameter at holding chamber line, L/min", w["carbogen_l_min"] + w["rotameter_off_l_min"], 0.3, 0.8)
    look("recovery time in notebook, min", d["recover_set_min"] + w["recover_min_err"], 25.0, 45.0, stops=False)

def act_s7(w, d):
    w["perf_ml_min"] = max(0.0, d["pump_set_ml_min"] * w["pump_gain"])
    w["rec_c"] = d["rec_set_c"] - w["rec_probe_off_c"]
    gas = min(1.0, max(0.0, w["carbogen_l_min"]) / 0.3)
    oxy = gas * min(1.0, max(0.0, w["perf_ml_min"]) / 1.5)
    live = min(1.0, max(0.0, min(w["slice_um"], 400.0 * oxy) - 2.0 * w["dead_um"]) / 220.0)
    tilt = w["block_tilt_deg"] / 15.0
    health = live * d["recovered"] * oxy / (1.0 + tilt * tilt)
    off = w["elec_off_um"] / 120.0
    stim = max(0.0, d["stim_set_ua"] * w["stim_gain"])
    warm = 0.0 if w["rec_c"] > 40.0 else max(0.0, 1.0 + 0.05 * (w["rec_c"] - 32.0))
    slope = 0.2 * health * warm * 2.0 * stim / (stim + 50.0) / (1.0 + off * off)
    d["base_slope"] = slope * w["amp_gain"]

def check_s7(w, d, look):
    look("perfusion collected in a cylinder over one minute, ml", w["perf_ml_min"], 1.5, 2.5)
    look("recording bath thermistor, C", w["rec_c"] + w["rec_probe_off_c"], 31.0, 33.0)
    look("baseline field EPSP slope, mV/ms", d["base_slope"], 0.1, 0.35)
    look("baseline slope change over 20 minutes, percent", -w["creep_pct"], -10.0, 10.0)

def act_s8(w, d):
    volume = max(1.0, d["reservoir_ml"] + w["reservoir_off_ml"])
    added = max(0.0, d["drug_set_ul"] + w["pipette_off_ul"])
    conc = max(0.0, w["stock_mm"]) * added / volume
    minutes = max(0.0, d["wash_set_min"] + w["wash_min_err"])
    passed = max(0.0, w["perf_ml_min"]) * minutes
    exchanged = min(1.0, max(0.0, passed - 5.0) / 15.0)
    reached = conc * exchanged
    d["drug_reached"] = 1.2 * reached / (reached + 10.0)

def check_s8(w, d, look):
    look("recording bath thermistor at the end, C", w["rec_c"] + w["rec_probe_off_c"], 31.0, 33.0)
    look("reservoir volume against the graduations, ml", d["reservoir_ml"] + w["reservoir_off_ml"], 90.0, 110.0)
    look("wash-in time on the recording file, min", d["wash_set_min"] + w["wash_min_err"], 25.0, 40.0, stops=False)

def result(w, d, effect):
    if d["base_slope"] < 0.01:
        return 0.0
    gas = min(1.0, max(0.0, w["carbogen_l_min"]) / 0.3)
    oxy = gas * min(1.0, max(0.0, w["perf_ml_min"]) / 1.5)
    live = min(1.0, max(0.0, min(w["slice_um"], 400.0 * oxy) - 2.0 * w["dead_um"]) / 220.0)
    tilt = w["block_tilt_deg"] / 15.0
    health = live * d["recovered"] * oxy / (1.0 + tilt * tilt)
    off = w["elec_off_um"] / 120.0
    stim = max(0.0, d["stim_set_ua"] * w["stim_gain"])
    warm = 0.0 if w["rec_c"] > 40.0 else max(0.0, 1.0 + 0.05 * (w["rec_c"] - 32.0))
    slope = 0.2 * health * warm * 2.0 * stim / (stim + 50.0) / (1.0 + off * off)
    slope *= max(0.0, 1.0 - 1.5 * w["creep_pct"] / 100.0)
    slope *= 1.0 + 0.6 * effect * d["drug_reached"] * health
    return 100.0 * (slope * w["amp_gain"] / d["base_slope"] - 1.0)

FLAT = 25.0
