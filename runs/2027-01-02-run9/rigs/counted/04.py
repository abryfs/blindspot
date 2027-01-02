NAME = "Isotonic muscle bath contraction recording"
SUMMARY = "A strip of smooth muscle hangs in a warmed, gassed organ bath and pulls on a lightly loaded isotonic lever whose transducer records shortening. A KCl contraction is recorded first as the reference, then washed out, and a test compound is added. The result is the peak shortening caused by the compound, as a percentage of the KCl shortening of the same strip."
STEPS = [
    {"id": "s1", "does": "Fill the jacketed bath to the mark with Krebs solution, warm it from the circulator and bubble it with carbogen"},
    {"id": "s2", "does": "Zero the isotonic transducer and calibrate it by moving the lever with a 5 mm gauge block"},
    {"id": "s3", "does": "Cut the muscle strip, tie it to the tissue hook and tie its thread to the lever"},
    {"id": "s4", "does": "Set the 1 g load on the lever and start the 60 minute equilibration"},
    {"id": "s5", "does": "End the equilibration, mark the baseline and pipette KCl into the bath"},
    {"id": "s6", "does": "Read the KCl plateau from the trace, then wash the bath out and let the strip rest"},
    {"id": "s7", "does": "Mark the new baseline and pipette the test compound into the bath"},
    {"id": "s8", "does": "Read the peak shortening after the compound and express it as a percentage of the KCl plateau"}
]

def start():
    w = {
        "circ_off_c": 0.0,
        "bath_c": 22.0,
        "probe_off_c": 0.0,
        "fill_mark_ml": 20.0,
        "bath_ml": 0.0,
        "gas_ml_min": 0.0,
        "gas_co2_pct": 5.0,
        "bicarb_mM": 25.0,
        "calcium_mM": 2.5,
        "ph_meter_off": 0.0,
        "sens_mv_mm": 100.0,
        "offset_mv": 0.0,
        "block_mm": 5.0,
        "strip_mm": 0.0,
        "viable_frac": 0.95,
        "cold_h": 1.0,
        "thread_arm_mm": 50.0,
        "knot_slip_mm": 0.0,
        "load_g": 0.0,
        "beam_off_g": 0.0,
        "friction_g": 0.05,
        "equil_min": 0.0,
        "kcl_pip_gain": 1.0,
        "kcl_ul": 0.0,
        "kcl_stock_mM": 3000.0,
        "kcl_wait_min": 0.0,
        "wash_left_frac": 0.002,
        "rest_min": 0.0,
        "cpd_pip_gain": 1.0,
        "cpd_ul": 0.0,
        "cpd_stock_mM": 1.0,
        "cpd_active_frac": 0.95,
        "cpd_wait_min": 0.0,
        "hum_mv": 2.0,
        "cursor_off_mm": 0.0
    }
    d = {
        "circ_set_c": 37.5,
        "gas_set_ml_min": 100.0,
        "block_entered_mm": 5.0,
        "zero_mv": 0.0,
        "mv_per_mm": 100.0,
        "strip_set_mm": 20.0,
        "load_set_g": 1.0,
        "equil_set_min": 60.0,
        "mount_mv": 0.0,
        "equil_state": 0.0,
        "cap_mm": 0.0,
        "base_kcl_mv": 0.0,
        "kcl_set_ul": 400.0,
        "kcl_wait_set_min": 5.0,
        "kcl_bath_ml": 20.0,
        "ref_mm": 0.0,
        "k_added_mM": 0.0,
        "rest_set_min": 30.0,
        "recovery": 0.0,
        "k_left_mM": 0.0,
        "base_cpd_mv": 0.0,
        "cpd_set_ul": 20.0,
        "cpd_bath_ml": 20.0,
        "cpd_wait_set_min": 5.0
    }
    return w, d

OWNS = {
    "s1": ["circ_off_c", "bath_c", "probe_off_c", "fill_mark_ml", "bath_ml", "gas_ml_min", "gas_co2_pct", "bicarb_mM", "calcium_mM", "ph_meter_off"],
    "s2": ["sens_mv_mm", "offset_mv", "block_mm"],
    "s3": ["strip_mm", "viable_frac", "cold_h", "thread_arm_mm", "knot_slip_mm"],
    "s4": ["load_g", "beam_off_g", "friction_g", "equil_min"],
    "s5": ["kcl_pip_gain", "kcl_ul", "kcl_stock_mM", "kcl_wait_min"],
    "s6": ["wash_left_frac", "rest_min"],
    "s7": ["cpd_pip_gain", "cpd_ul", "cpd_stock_mM", "cpd_active_frac"],
    "s8": ["cpd_wait_min", "hum_mv", "cursor_off_mm"]
}

TYPICAL = {
    "circ_off_c": 0.2,
    "bath_c": 0.3,
    "probe_off_c": 0.2,
    "fill_mark_ml": 0.3,
    "bath_ml": 0.5,
    "gas_ml_min": 15.0,
    "gas_co2_pct": 0.2,
    "bicarb_mM": 0.5,
    "calcium_mM": 0.1,
    "ph_meter_off": 0.03,
    "sens_mv_mm": 1.5,
    "offset_mv": 3.0,
    "block_mm": 0.02,
    "strip_mm": 1.0,
    "viable_frac": 0.05,
    "cold_h": 0.5,
    "thread_arm_mm": 1.0,
    "knot_slip_mm": 0.05,
    "load_g": 0.03,
    "beam_off_g": 0.05,
    "friction_g": 0.03,
    "equil_min": 5.0,
    "kcl_pip_gain": 0.01,
    "kcl_ul": 5.0,
    "kcl_stock_mM": 50.0,
    "kcl_wait_min": 0.5,
    "wash_left_frac": 0.005,
    "rest_min": 3.0,
    "cpd_pip_gain": 0.015,
    "cpd_ul": 0.4,
    "cpd_stock_mM": 0.04,
    "cpd_active_frac": 0.04,
    "cpd_wait_min": 0.5,
    "hum_mv": 1.5,
    "cursor_off_mm": 0.03
}

DRIFTS = ["bath_c", "probe_off_c", "bath_ml", "gas_ml_min", "gas_co2_pct", "sens_mv_mm", "offset_mv", "thread_arm_mm", "knot_slip_mm", "beam_off_g", "friction_g"]

LIMITS = {
    "circ_off_c": [-20.0, 20.0],
    "bath_c": [10.0, 80.0],
    "probe_off_c": [-20.0, 20.0],
    "fill_mark_ml": [5.0, 30.0],
    "bath_ml": [0.0, 30.0],
    "gas_ml_min": [0.0, 1000.0],
    "gas_co2_pct": [0.0, 100.0],
    "bicarb_mM": [0.0, 200.0],
    "calcium_mM": [0.0, 50.0],
    "ph_meter_off": [-3.0, 3.0],
    "sens_mv_mm": [0.0, 500.0],
    "offset_mv": [-5000.0, 5000.0],
    "block_mm": [0.0, 15.0],
    "strip_mm": [0.0, 60.0],
    "viable_frac": [0.0, 1.0],
    "cold_h": [0.0, 72.0],
    "thread_arm_mm": [10.0, 100.0],
    "knot_slip_mm": [0.0, 30.0],
    "load_g": [0.0, 20.0],
    "beam_off_g": [-5.0, 5.0],
    "friction_g": [0.0, 20.0],
    "equil_min": [0.0, 600.0],
    "kcl_pip_gain": [0.0, 2.0],
    "kcl_ul": [0.0, 1000.0],
    "kcl_stock_mM": [0.0, 4500.0],
    "kcl_wait_min": [0.0, 120.0],
    "wash_left_frac": [0.0, 1.0],
    "rest_min": [0.0, 600.0],
    "cpd_pip_gain": [0.0, 2.0],
    "cpd_ul": [0.0, 200.0],
    "cpd_stock_mM": [0.0, 100.0],
    "cpd_active_frac": [0.0, 1.0],
    "cpd_wait_min": [0.0, 120.0],
    "hum_mv": [0.0, 2000.0],
    "cursor_off_mm": [-15.0, 15.0]
}

def act_s1(w, d):
    w["bath_ml"] = w["fill_mark_ml"]
    w["bath_c"] = d["circ_set_c"] + w["circ_off_c"] - 0.5
    w["gas_ml_min"] = d["gas_set_ml_min"]

def check_s1(w, d, look):
    dissolved = max(1e-6, 0.0307 * 7.13 * w["gas_co2_pct"])
    ratio = min(1e6, max(1e-6, w["bicarb_mM"] / dissolved))
    look("bath thermometer, C", w["bath_c"] + w["probe_off_c"], 36.0, 38.0)
    look("pH meter on the gassed Krebs", 6.1 + math.log10(ratio) + w["ph_meter_off"], 7.25, 7.6)
    look("carbogen flow gauge, ml/min", w["gas_ml_min"], 50.0, 200.0)
    look("bath level as a fraction of the fill mark", w["bath_ml"] / max(1.0, w["fill_mark_ml"]), 0.9, 1.1)

def act_s2(w, d):
    low = min(5000.0, max(-5000.0, w["offset_mv"]))
    high = min(5000.0, max(-5000.0, w["offset_mv"] + w["sens_mv_mm"] * w["block_mm"]))
    d["zero_mv"] = low
    d["mv_per_mm"] = (high - low) / max(0.1, d["block_entered_mm"])

def check_s2(w, d, look):
    look("transducer output at lever rest, mV", d["zero_mv"], -50.0, 50.0)
    look("calibration factor, mV per mm", d["mv_per_mm"], 85.0, 115.0)

def act_s3(w, d):
    w["strip_mm"] = d["strip_set_mm"]

def check_s3(w, d, look):
    look("strip length against the ruler, mm", w["strip_mm"], 16.0, 24.0)
    look("time since dissection from the notebook, h", w["cold_h"], 0.0, 4.0, stops=False)

def act_s4(w, d):
    w["load_g"] = d["load_set_g"]
    w["equil_min"] = d["equil_set_min"]
    tip = -w["knot_slip_mm"] * 50.0 / max(1.0, w["thread_arm_mm"])
    d["mount_mv"] = min(5000.0, max(-5000.0, w["offset_mv"] + w["sens_mv_mm"] * tip))

def check_s4(w, d, look):
    look("load read from the weight scale on the lever, g", w["load_g"], 0.9, 1.1)

def act_s5(w, d):
    dissolved = max(1e-6, 0.0307 * 7.13 * w["gas_co2_pct"])
    ratio = min(1e6, max(1e-6, w["bicarb_mM"] / dissolved))
    ph_dev = (6.1 + math.log10(ratio) - 7.4) / 0.4
    temp_dev = (w["bath_c"] - 37.0) / 6.0
    gas = max(0.0, w["gas_ml_min"])
    settled = 1.0 - math.exp(-max(0.0, w["equil_min"]) / 15.0)
    wet = min(1.0, max(0.0, w["bath_ml"]) / 15.0)
    d["equil_state"] = math.exp(-ph_dev * ph_dev) * math.exp(-temp_dev * temp_dev) * gas / (gas + 5.0) * settled * wet
    ca = max(0.0, w["calcium_mM"])
    alive = min(1.0, max(0.0, w["viable_frac"])) * math.exp(-max(0.0, w["cold_h"]) / 40.0)
    d["cap_mm"] = 0.25 * max(0.0, w["strip_mm"]) * alive * d["equil_state"] * ca / (ca + 0.5)
    tip = -w["knot_slip_mm"] * 50.0 / max(1.0, w["thread_arm_mm"])
    d["base_kcl_mv"] = min(5000.0, max(-5000.0, w["offset_mv"] + w["sens_mv_mm"] * tip))
    d["kcl_bath_ml"] = max(0.0, w["bath_ml"])
    w["kcl_ul"] = d["kcl_set_ul"] * w["kcl_pip_gain"]
    w["kcl_wait_min"] = d["kcl_wait_set_min"]

def check_s5(w, d, look):
    scale = max(1.0, d["mv_per_mm"])
    look("bath thermometer, C", w["bath_c"] + w["probe_off_c"], 36.0, 38.0)
    look("equilibration time on the bench timer, min", w["equil_min"], 45.0, 120.0)
    look("baseline shift on the trace over equilibration, mm", (d["base_kcl_mv"] - d["mount_mv"]) / scale, -0.5, 0.5)
    look("carbogen flow gauge, ml/min", w["gas_ml_min"], 50.0, 200.0)

def act_s6(w, d):
    dose_ml = max(0.0, w["kcl_ul"]) / 1000.0
    k = dose_ml * max(0.0, w["kcl_stock_mM"]) / max(0.5, d["kcl_bath_ml"] + dose_ml)
    k = min(10000.0, max(0.0, k))
    d["k_added_mM"] = k
    drive = k ** 4 / (k ** 4 + 25.0 ** 4)
    drive = drive * (1.0 - math.exp(-max(0.0, w["kcl_wait_min"]) / 0.8))
    temp_dev = (w["bath_c"] - 37.0) / 6.0
    gas = max(0.0, w["gas_ml_min"])
    wet = min(1.0, max(0.0, w["bath_ml"]) / 15.0)
    now = math.exp(-temp_dev * temp_dev) * gas / (gas + 5.0) * wet
    pull = max(0.0, w["load_g"] + w["beam_off_g"])
    moves = max(0.0, 1.0 - (pull + max(0.0, w["friction_g"])) / 10.0) * pull / (pull + 0.1)
    short_mm = d["cap_mm"] * drive * now * moves
    tip = (short_mm - w["knot_slip_mm"]) * 50.0 / max(1.0, w["thread_arm_mm"])
    mv = min(5000.0, max(-5000.0, w["offset_mv"] + w["sens_mv_mm"] * tip))
    d["ref_mm"] = (mv - d["base_kcl_mv"]) / max(1.0, d["mv_per_mm"])
    w["bath_ml"] = w["fill_mark_ml"]
    w["rest_min"] = d["rest_set_min"]

def check_s6(w, d, look):
    look("KCl plateau shortening on the trace, mm", d["ref_mm"], 1.5, 6.0)
    look("bath thermometer after the washes, C", w["bath_c"] + w["probe_off_c"], 36.0, 38.0)

def act_s7(w, d):
    d["recovery"] = 1.0 - math.exp(-max(0.0, w["rest_min"]) / 8.0)
    k = min(10000.0, max(0.0, d["k_added_mM"] * w["wash_left_frac"]))
    d["k_left_mM"] = k
    tone = k ** 4 / (k ** 4 + 25.0 ** 4)
    temp_dev = (w["bath_c"] - 37.0) / 6.0
    gas = max(0.0, w["gas_ml_min"])
    wet = min(1.0, max(0.0, w["bath_ml"]) / 15.0)
    now = math.exp(-temp_dev * temp_dev) * gas / (gas + 5.0) * wet
    pull = max(0.0, w["load_g"] + w["beam_off_g"])
    moves = max(0.0, 1.0 - (pull + max(0.0, w["friction_g"])) / 10.0) * pull / (pull + 0.1)
    short_mm = d["cap_mm"] * tone * now * moves
    tip = (short_mm - w["knot_slip_mm"]) * 50.0 / max(1.0, w["thread_arm_mm"])
    d["base_cpd_mv"] = min(5000.0, max(-5000.0, w["offset_mv"] + w["sens_mv_mm"] * tip))
    d["cpd_bath_ml"] = max(0.0, w["bath_ml"])
    w["cpd_ul"] = d["cpd_set_ul"] * w["cpd_pip_gain"]

def check_s7(w, d, look):
    scale = max(1.0, d["mv_per_mm"])
    look("baseline after washout against the first baseline, mm", (d["base_cpd_mv"] - d["base_kcl_mv"]) / scale, -0.4, 0.4)
    look("bath thermometer, C", w["bath_c"] + w["probe_off_c"], 36.0, 38.0)
    look("rest time on the bench timer, min", w["rest_min"], 20.0, 60.0, stops=False)

def act_s8(w, d):
    w["cpd_wait_min"] = d["cpd_wait_set_min"]

def check_s8(w, d, look):
    look("bath thermometer, C", w["bath_c"] + w["probe_off_c"], 36.0, 38.0)
    look("carbogen flow gauge, ml/min", w["gas_ml_min"], 50.0, 200.0)
    look("bath level as a fraction of the fill mark", w["bath_ml"] / max(1.0, w["fill_mark_ml"]), 0.85, 1.15)
    look("noise band on the trace, mV peak to peak", w["hum_mv"], 0.0, 20.0, stops=False)

def result(w, d, effect):
    if d["ref_mm"] < 0.1:
        return 0.0
    dose_ml = max(0.0, w["cpd_ul"]) / 1000.0
    um = 1000.0 * dose_ml * max(0.0, w["cpd_stock_mM"]) / max(0.5, d["cpd_bath_ml"] + dose_ml)
    um = min(1e9, max(0.0, um * w["cpd_active_frac"]))
    drive = effect * 0.95 * um / (um + 0.2)
    drive = drive * (1.0 - math.exp(-max(0.0, w["cpd_wait_min"])))
    drive = drive * d["recovery"] * d["equil_state"]
    k = min(10000.0, max(0.0, d["k_left_mM"]))
    tone = k ** 4 / (k ** 4 + 25.0 ** 4)
    total = 1.0 - (1.0 - drive) * (1.0 - tone)
    temp_dev = (w["bath_c"] - 37.0) / 6.0
    gas = max(0.0, w["gas_ml_min"])
    wet = min(1.0, max(0.0, w["bath_ml"]) / 15.0)
    now = math.exp(-temp_dev * temp_dev) * gas / (gas + 5.0) * wet
    pull = max(0.0, w["load_g"] + w["beam_off_g"])
    moves = max(0.0, 1.0 - (pull + max(0.0, w["friction_g"])) / 10.0) * pull / (pull + 0.1)
    short_mm = d["cap_mm"] * total * now * moves
    tip = (short_mm - w["knot_slip_mm"]) * 50.0 / max(1.0, w["thread_arm_mm"])
    mv = w["offset_mv"] + w["sens_mv_mm"] * tip + 0.5 * max(0.0, w["hum_mv"])
    mv = min(5000.0, max(-5000.0, mv))
    peak_mm = (mv - d["base_cpd_mv"]) / max(1.0, d["mv_per_mm"]) + w["cursor_off_mm"]
    return 100.0 * peak_mm / d["ref_mm"]

FLAT = 30.0
