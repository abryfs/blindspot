NAME = "Operant conditioning chamber session"
SUMMARY = "A food-deprived rat is weighed, placed in a lever-box running a fixed-ratio schedule, and works for food pellets for a set time while a microswitch and a magazine beam count responses and reinforcers. The outcome is the reinforcement rate in reinforcers per minute, read from the session data after the run."
STEPS = [
    {"id": "s1", "does": "Power and tare the balance and check it against a 200 g calibration weight"},
    {"id": "s2", "does": "Weigh the rat to confirm it sits in the deprivation window"},
    {"id": "s3", "does": "Load the pellet hopper and weigh a sample of dispensed pellets"},
    {"id": "s4", "does": "Place the rat, set the house light and check the lever actuation force"},
    {"id": "s5", "does": "Run the fixed-ratio session for the set duration while responses earn pellets"},
    {"id": "s6", "does": "Calibrate the magazine beam counter against its dark and test-pellet readings"},
    {"id": "s7", "does": "Read the reinforcement rate from the logged counts and session clock"},
]
def start():
    w = {
        "balance_zero_g": 0.0,
        "balance_gain": 1.0,
        "cal_mass_true_g": 200.0,
        "animal_mass_g": 340.0,
        "pan_residue_g": 0.0,
        "weigh_drift_g": 0.0,
        "pellet_mass_mg": 45.0,
        "dispense_reliability": 1.0,
        "hopper_fill": 900.0,
        "lever_spring_n": 0.15,
        "switch_offset_n": 0.02,
        "house_lux": 50.0,
        "clock_rate": 1.0,
        "timer_drift_s": 0.0,
        "applied_force_n": 0.50,
        "chamber_temp_c": 22.0,
        "beam_gain": 1.0,
        "count_offset": 0.0,
        "beam_baseline": 0.0,
        "analyzer_gain": 1.0,
        "analyzer_offset": 0.0,
        "recorder_slope": 1.0,
    }
    d = {
        "free_feed_ref_g": 400.0,
        "target_ratio": 0.85,
        "cal_mass_nominal_g": 200.0,
        "set_pellet_mg": 45.0,
        "set_hopper": 900.0,
        "set_lux": 50.0,
        "set_session_s": 1800.0,
        "r_max": 20.0,
        "spontaneous": 0.5,
        "report_min": 0.0,
        "session_env": 0.0,
        "true_min": 0.0,
        "deliver_frac": 0.0,
        "hopper_cap": 0.0,
    }
    return w, d
OWNS = {
    "s1": ["balance_zero_g", "balance_gain", "cal_mass_true_g"],
    "s2": ["animal_mass_g", "pan_residue_g", "weigh_drift_g"],
    "s3": ["pellet_mass_mg", "dispense_reliability", "hopper_fill"],
    "s4": ["lever_spring_n", "switch_offset_n", "house_lux"],
    "s5": ["clock_rate", "timer_drift_s", "applied_force_n", "chamber_temp_c"],
    "s6": ["beam_gain", "count_offset", "beam_baseline"],
    "s7": ["analyzer_gain", "analyzer_offset", "recorder_slope"],
}
TYPICAL = {
    "balance_zero_g": 0.05,
    "balance_gain": 0.001,
    "cal_mass_true_g": 0.02,
    "animal_mass_g": 1.0,
    "pan_residue_g": 0.2,
    "weigh_drift_g": 0.1,
    "pellet_mass_mg": 0.5,
    "dispense_reliability": 0.01,
    "hopper_fill": 2.0,
    "lever_spring_n": 0.005,
    "switch_offset_n": 0.003,
    "house_lux": 2.0,
    "clock_rate": 0.002,
    "timer_drift_s": 1.0,
    "applied_force_n": 0.02,
    "chamber_temp_c": 0.3,
    "beam_gain": 0.005,
    "count_offset": 0.5,
    "beam_baseline": 0.2,
    "analyzer_gain": 0.005,
    "analyzer_offset": 0.1,
    "recorder_slope": 0.005,
}
DRIFTS = ["chamber_temp_c"]
def clamp01(x):
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x
def act_s1(w, d):
    pass
def check_s1(w, d, look):
    look("balance tare zero, g", w["balance_zero_g"], -0.5, 0.5)
    look("balance reading of standard, g", w["balance_gain"] * w["cal_mass_true_g"] + w["balance_zero_g"], 199.0, 201.0)
def act_s2(w, d):
    pass
def check_s2(w, d, look):
    bw = w["balance_gain"] * (w["animal_mass_g"] + w["pan_residue_g"]) + w["balance_zero_g"] + w["weigh_drift_g"]
    look("animal body weight, g", bw, 320.0, 360.0)
def act_s3(w, d):
    pass
def check_s3(w, d, look):
    look("mean test pellet mass, mg", w["pellet_mass_mg"], 40.0, 50.0)
    look("hopper pellet count", w["hopper_fill"], 100.0, 2000.0, stops=False)
def act_s4(w, d):
    pass
def check_s4(w, d, look):
    look("house light, lux", w["house_lux"], 30.0, 80.0)
    look("lever actuation force, N", w["lever_spring_n"] + w["switch_offset_n"], 0.10, 0.30)
def act_s5(w, d):
    ratio = w["animal_mass_g"] / max(d["free_feed_ref_g"], 1e-9)
    motivation = clamp01((1.0 - ratio) / max(1.0 - d["target_ratio"], 1e-9))
    press_ok = clamp01((w["applied_force_n"] - w["lever_spring_n"] - w["switch_offset_n"]) / 0.05)
    light_ok = clamp01((w["house_lux"] - 2.0) / 8.0) * clamp01((300.0 - w["house_lux"]) / 100.0)
    temp_ok = clamp01((w["chamber_temp_c"] - 14.0) / 4.0) * clamp01((32.0 - w["chamber_temp_c"]) / 6.0)
    reward = clamp01(w["pellet_mass_mg"] / max(d["set_pellet_mg"], 1e-9))
    d["session_env"] = motivation * press_ok * light_ok * temp_ok * reward * d["r_max"]
    true_elapsed = d["set_session_s"] / max(w["clock_rate"], 1e-9) + w["timer_drift_s"]
    d["true_min"] = max(true_elapsed, 0.0) / 60.0
    d["report_min"] = d["set_session_s"] / 60.0
    d["deliver_frac"] = clamp01(w["dispense_reliability"])
    d["hopper_cap"] = max(w["hopper_fill"], 0.0)
def check_s5(w, d, look):
    look("chamber temperature, C", w["chamber_temp_c"], 18.0, 26.0)
def act_s6(w, d):
    pass
def check_s6(w, d, look):
    look("feeder beam dark reading", w["beam_baseline"], -5.0, 5.0, stops=False)
    look("feeder beam gain, test pellets", w["beam_gain"], 0.9, 1.1)
def act_s7(w, d):
    pass
def result(w, d, effect):
    rate = effect * d["session_env"] + d["spontaneous"]
    if rate < 0.0:
        rate = 0.0
    presses = rate * d["true_min"]
    delivered = presses * d["deliver_frac"]
    if delivered < 0.0:
        delivered = 0.0
    if delivered > d["hopper_cap"]:
        delivered = d["hopper_cap"]
    meas = delivered * w["beam_gain"] + w["count_offset"] - w["beam_baseline"]
    reported = meas / max(d["report_min"], 1e-9)
    return w["analyzer_gain"] * reported + w["analyzer_offset"]
def check_s7(w, d, look):
    look("analyzer gain check", w["analyzer_gain"], 0.95, 1.05)
    look("cumulative recorder slope, cal pulse", w["recorder_slope"], 0.9, 1.1, stops=False)
FLAT = 5.0
