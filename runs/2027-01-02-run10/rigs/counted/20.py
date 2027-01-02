NAME = "Mouse rotarod session"
SUMMARY = "Mice are trained on a slowly turning rod, injected with a test drug or vehicle, and placed on the rod while it speeds up from 4 to 40 rpm. Trip plates under the lanes stop a timer when each mouse falls. The result is the mean latency to fall of the drug group minus that of the vehicle group, in seconds."
STEPS = [
    {"id": "s1", "does": "Bring the cages into the test room, weigh the mice and leave them to settle for 60 minutes"},
    {"id": "s2", "does": "Wipe the rod and lanes with ethanol and let them dry"},
    {"id": "s3", "does": "Switch on the rotarod, enter the 4 to 40 rpm program and run the empty rod up to top speed"},
    {"id": "s4", "does": "Train the mice at a constant 4 rpm in three trials with rests between them"},
    {"id": "s5", "does": "Make up the drug solution and inject each mouse with drug or vehicle by body weight"},
    {"id": "s6", "does": "Wait 30 minutes after injection, then place the mice on the rod turning at 4 rpm"},
    {"id": "s7", "does": "Start the 300 second ramp and the lane timers, with trip plates armed to catch the falls"},
    {"id": "s8", "does": "End the ramp, export the lane latencies and read the drug minus vehicle difference in the sheet"},
]

def start():
    w = {
        "room_c": 22.0,
        "room_probe_off_c": 0.0,
        "noise_db": 50.0,
        "acclim_min": 0.0,
        "balance_off_g": 0.0,
        "rod_moist_frac": 0.0,
        "odour_frac": 0.0,
        "rod_wear_frac": 0.0,
        "tilt_deg": 0.0,
        "encoder_gain": 1.0,
        "belt_slip_frac": 0.0,
        "motor_max_rpm": 80.0,
        "timer_gain": 1.0,
        "train_s": 0.0,
        "train_shaft_rpm": 0.0,
        "train_rest_min": 0.0,
        "stock_mg_ml": 0.0,
        "syringe_gain": 1.0,
        "injected_ml": 0.0,
        "leak_frac": 0.0,
        "syringe_swap_frac": 0.0,
        "wait_min": 0.0,
        "hold_s": 0.0,
        "wrong_facing_frac": 0.0,
        "shaft_start_rpm": 0.0,
        "shaft_end_rpm": 0.0,
        "ramp_s": 0.0,
        "trip_delay_s": 0.0,
        "missed_fall_frac": 0.0,
        "false_trip_frac": 0.0,
        "cling_frac": 0.0,
        "lane_mix_frac": 0.0,
        "blank_as_zero_frac": 0.0,
        "entry_off_s": 0.0,
    }
    d = {
        "room_set_c": 22.0,
        "set_acclim_min": 60.0,
        "mass_read_g": 0.0,
        "dry_min": 10.0,
        "set_start_rpm": 4.0,
        "set_end_rpm": 40.0,
        "set_ramp_s": 300.0,
        "cutoff_s": 300.0,
        "set_train_rpm": 4.0,
        "set_train_s": 360.0,
        "set_rest_min": 10.0,
        "train_quality": 0.0,
        "drug_weighed_mg": 10.0,
        "vehicle_added_ml": 10.0,
        "label_mg_ml": 1.0,
        "dose_mg_kg": 10.0,
        "set_wait_min": 30.0,
        "set_hold_s": 10.0,
        "lat_vehicle_s": 0.0,
        "lat_inert_s": 0.0,
        "lat_active_s": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["room_c", "room_probe_off_c", "noise_db", "acclim_min", "balance_off_g"],
    "s2": ["rod_moist_frac", "odour_frac", "rod_wear_frac", "tilt_deg"],
    "s3": ["encoder_gain", "belt_slip_frac", "motor_max_rpm", "timer_gain"],
    "s4": ["train_s", "train_shaft_rpm", "train_rest_min"],
    "s5": ["stock_mg_ml", "syringe_gain", "injected_ml", "leak_frac", "syringe_swap_frac"],
    "s6": ["wait_min", "hold_s", "wrong_facing_frac"],
    "s7": ["shaft_start_rpm", "shaft_end_rpm", "ramp_s", "trip_delay_s", "missed_fall_frac", "false_trip_frac", "cling_frac"],
    "s8": ["lane_mix_frac", "blank_as_zero_frac", "entry_off_s"],
}

TYPICAL = {
    "room_c": 0.7,
    "room_probe_off_c": 0.4,
    "noise_db": 4.0,
    "acclim_min": 5.0,
    "balance_off_g": 0.1,
    "rod_moist_frac": 0.03,
    "odour_frac": 0.05,
    "rod_wear_frac": 0.04,
    "tilt_deg": 0.4,
    "encoder_gain": 0.01,
    "belt_slip_frac": 0.01,
    "motor_max_rpm": 4.0,
    "timer_gain": 0.002,
    "train_s": 15.0,
    "train_shaft_rpm": 0.1,
    "train_rest_min": 1.0,
    "stock_mg_ml": 0.03,
    "syringe_gain": 0.02,
    "injected_ml": 0.01,
    "leak_frac": 0.03,
    "syringe_swap_frac": 0.01,
    "wait_min": 2.0,
    "hold_s": 4.0,
    "wrong_facing_frac": 0.02,
    "shaft_start_rpm": 0.1,
    "shaft_end_rpm": 0.5,
    "ramp_s": 1.0,
    "trip_delay_s": 0.2,
    "missed_fall_frac": 0.01,
    "false_trip_frac": 0.01,
    "cling_frac": 0.03,
    "lane_mix_frac": 0.01,
    "blank_as_zero_frac": 0.01,
    "entry_off_s": 1.0,
}

DRIFTS = ["room_c", "room_probe_off_c", "noise_db", "rod_moist_frac", "odour_frac", "tilt_deg", "belt_slip_frac", "motor_max_rpm", "shaft_end_rpm"]

LIMITS = {
    "room_c": [10.0, 40.0],
    "room_probe_off_c": [-12.0, 12.0],
    "noise_db": [25.0, 120.0],
    "acclim_min": [0.0, 600.0],
    "balance_off_g": [-25.0, 25.0],
    "rod_moist_frac": [0.0, 1.0],
    "odour_frac": [0.0, 1.0],
    "rod_wear_frac": [0.0, 1.0],
    "tilt_deg": [-20.0, 20.0],
    "encoder_gain": [0.5, 2.0],
    "belt_slip_frac": [0.0, 1.0],
    "motor_max_rpm": [0.0, 100.0],
    "timer_gain": [0.5, 2.0],
    "train_s": [0.0, 3600.0],
    "train_shaft_rpm": [0.0, 100.0],
    "train_rest_min": [0.0, 240.0],
    "stock_mg_ml": [0.0, 50.0],
    "syringe_gain": [0.0, 2.0],
    "injected_ml": [0.0, 1.0],
    "leak_frac": [0.0, 1.0],
    "syringe_swap_frac": [0.0, 1.0],
    "wait_min": [0.0, 600.0],
    "hold_s": [0.0, 600.0],
    "wrong_facing_frac": [0.0, 1.0],
    "shaft_start_rpm": [0.0, 100.0],
    "shaft_end_rpm": [0.0, 100.0],
    "ramp_s": [0.0, 3600.0],
    "trip_delay_s": [0.0, 300.0],
    "missed_fall_frac": [0.0, 1.0],
    "false_trip_frac": [0.0, 1.0],
    "cling_frac": [0.0, 1.0],
    "lane_mix_frac": [0.0, 1.0],
    "blank_as_zero_frac": [0.0, 1.0],
    "entry_off_s": [-300.0, 300.0],
}

def act_s1(w, d):
    w["room_c"] = min(40.0, max(10.0, d["room_set_c"] - w["room_probe_off_c"]))
    w["acclim_min"] = d["set_acclim_min"]
    d["mass_read_g"] = max(0.0, 25.0 + w["balance_off_g"])

def check_s1(w, d, look):
    look("room wall display, C", w["room_c"] + w["room_probe_off_c"], 19.0, 25.0)
    look("mean mouse weight on the balance, g", d["mass_read_g"], 20.0, 30.0)
    look("settling time in the session log, min", w["acclim_min"], 30.0, 120.0, stops=False)

def act_s2(w, d):
    w["rod_moist_frac"] = math.exp(-min(600.0, max(0.0, d["dry_min"])) / 3.0)
    w["odour_frac"] = math.exp(-min(600.0, max(0.0, d["dry_min"])) / 4.0)

def check_s2(w, d, look):
    look("dampness of the rod to a gloved finger, 0 dry to 1 wet", w["rod_moist_frac"], 0.0, 0.25)

def act_s3(w, d):
    d["set_start_rpm"] = 4.0
    d["set_end_rpm"] = 40.0
    d["set_ramp_s"] = 300.0

def check_s3(w, d, look):
    gain = min(10.0, max(0.05, w["encoder_gain"]))
    shaft = min(d["set_end_rpm"] / gain, max(0.0, w["motor_max_rpm"]))
    look("speed display with the empty rod at top speed, rpm", shaft * gain, 38.0, 42.0)

def act_s4(w, d):
    gain = min(10.0, max(0.05, w["encoder_gain"]))
    clock = min(10.0, max(0.05, w["timer_gain"]))
    w["train_shaft_rpm"] = min(d["set_train_rpm"] / gain, max(0.0, w["motor_max_rpm"]))
    w["train_s"] = d["set_train_s"] / clock
    w["train_rest_min"] = d["set_rest_min"]

def check_s4(w, d, look):
    look("speed display during training, rpm", w["train_shaft_rpm"] * w["encoder_gain"], 3.5, 4.5)
    look("mean training time on the lane timers, s", w["train_s"] * w["timer_gain"], 270.0, 450.0)
    look("rest between training trials in the log, min", w["train_rest_min"], 5.0, 30.0, stops=False)

def act_s5(w, d):
    slip = min(1.0, max(0.0, w["belt_slip_frac"]))
    rpm = min(1000.0, max(0.0, w["train_shaft_rpm"])) * (1.0 - slip)
    useful = min(1.0, rpm / 3.0) * min(1.0, 8.0 / max(8.0, rpm))
    seconds = min(100000.0, max(0.0, w["train_s"])) * useful
    rest = min(1000.0, max(0.0, w["train_rest_min"]))
    rested = 0.7 + 0.3 * (1.0 - math.exp(-rest / 3.0))
    d["train_quality"] = (1.0 - math.exp(-seconds / 150.0)) * rested
    w["stock_mg_ml"] = d["drug_weighed_mg"] / max(0.001, d["vehicle_added_ml"])
    wanted_ml = d["dose_mg_kg"] * d["mass_read_g"] / 1000.0 / max(0.001, d["label_mg_ml"])
    w["injected_ml"] = min(1.0, max(0.0, wanted_ml * w["syringe_gain"]))

def check_s5(w, d, look):
    gain = min(10.0, max(0.05, w["syringe_gain"]))
    look("mean volume read on the syringe scale, ml", w["injected_ml"] / gain, 0.18, 0.32)

def act_s6(w, d):
    w["wait_min"] = d["set_wait_min"]
    w["hold_s"] = d["set_hold_s"]

def check_s6(w, d, look):
    look("time since injection on the bench timer, min", w["wait_min"], 25.0, 40.0)
    look("share of mice seen facing the wrong way on the rod", w["wrong_facing_frac"], 0.0, 0.1)
    look("dampness of the rod by eye, 0 dry to 1 wet", w["rod_moist_frac"], 0.0, 0.3)

def act_s7(w, d):
    gain = min(10.0, max(0.05, w["encoder_gain"]))
    clock = min(10.0, max(0.05, w["timer_gain"]))
    top = max(0.0, w["motor_max_rpm"])
    w["shaft_start_rpm"] = min(d["set_start_rpm"] / gain, top)
    w["shaft_end_rpm"] = min(d["set_end_rpm"] / gain, top)
    w["ramp_s"] = d["set_ramp_s"] / clock

def check_s7(w, d, look):
    look("speed display at the start of the ramp, rpm", w["shaft_start_rpm"] * w["encoder_gain"], 3.5, 4.5)
    look("share of fallen mice whose lane timer was seen still running", w["missed_fall_frac"], 0.0, 0.1)
    look("share of mice noted as clinging and riding round", w["cling_frac"], 0.0, 0.15, stops=False)

def act_s8(w, d):
    clock = min(10.0, max(0.05, w["timer_gain"]))
    slip = min(1.0, max(0.0, w["belt_slip_frac"]))
    rod_start = min(1000.0, max(0.0, w["shaft_start_rpm"])) * (1.0 - slip)
    rod_end = min(1000.0, max(0.0, w["shaft_end_rpm"])) * (1.0 - slip)
    ramp = min(100000.0, max(0.0, w["ramp_s"]))
    stop_s = d["cutoff_s"] / clock

    room = min(60.0, max(-10.0, w["room_c"]))
    noise = min(150.0, max(0.0, w["noise_db"]))
    settled = min(10000.0, max(0.0, w["acclim_min"]))
    moist = min(1.0, max(0.0, w["rod_moist_frac"]))
    odour = min(1.0, max(0.0, w["odour_frac"]))
    wear = min(1.0, max(0.0, w["rod_wear_frac"]))
    tilt = min(45.0, abs(w["tilt_deg"]))
    hold = min(100000.0, max(0.0, w["hold_s"]))

    shared = 1.0
    shared *= max(0.3, 1.0 - 0.03 * max(0.0, abs(room - 22.0) - 2.0))
    shared *= max(0.4, 1.0 - 0.012 * max(0.0, noise - 65.0))
    shared *= 0.8 + 0.2 * (1.0 - math.exp(-settled / 20.0))
    shared *= 1.0 - 0.6 * moist
    shared *= 1.0 - 0.2 * odour
    shared *= 1.0 - 0.5 * wear
    shared *= max(0.3, 1.0 - 0.03 * max(0.0, tilt - 1.0))
    shared *= max(0.3, 1.0 - 0.002 * max(0.0, hold - 30.0))
    shared *= 0.6 + 0.4 * d["train_quality"]

    stock = min(1000.0, max(0.0, w["stock_mg_ml"]))
    volume = min(100.0, max(0.0, w["injected_ml"]))
    leak = min(1.0, max(0.0, w["leak_frac"]))
    dose = stock * volume * (1.0 - leak) / 0.025
    phase = min(50.0, max(0.0, w["wait_min"]) / 30.0)
    active = dose * phase * math.exp(1.0 - phase)
    benefit = 1.0 + 0.7 * active * active / (active * active + 25.0)
    sedation = max(0.1, 1.0 - 0.02 * max(0.0, active - 20.0))

    wrong = min(1.0, max(0.0, w["wrong_facing_frac"]))
    cling = min(1.0, max(0.0, w["cling_frac"]))
    missed = min(1.0, max(0.0, w["missed_fall_frac"]))
    early = min(1.0, max(0.0, w["false_trip_frac"]))
    delay = min(100000.0, max(0.0, w["trip_delay_s"]))

    for name, factor in (("lat_vehicle_s", 1.0), ("lat_inert_s", sedation), ("lat_active_s", sedation * benefit)):
        total = 0.0
        for spread in (0.8, 0.9, 1.0, 1.1, 1.2):
            can_hold = 18.0 * shared * factor * spread
            if can_hold <= rod_start:
                on_rod = 3.0
            elif can_hold >= rod_end:
                on_rod = stop_s
            else:
                on_rod = 3.0 + (can_hold - rod_start) * ramp / (rod_end - rod_start)
            total += min(stop_s, on_rod)
        mean_s = total / 5.0
        mean_s = (1.0 - wrong) * mean_s + wrong * min(stop_s, 3.0)
        mean_s = (1.0 - cling) * mean_s + cling * stop_s
        shown = min(d["cutoff_s"], (mean_s + delay) * clock)
        shown = (1.0 - missed) * shown + missed * d["cutoff_s"]
        d[name] = (1.0 - early) * shown + early * 0.5 * shown

def check_s8(w, d, look):
    look("top speed in the exported speed trace, rpm", w["shaft_end_rpm"] * w["encoder_gain"], 38.0, 42.0, stops=False)
    look("ramp duration in the exported file, s", w["ramp_s"] * w["timer_gain"], 295.0, 305.0, stops=False)
    look("room wall display at the end of the session, C", w["room_c"] + w["room_probe_off_c"], 19.0, 25.0, stops=False)
    look("share of expected latency cells filled in the sheet", 1.0 - w["blank_as_zero_frac"], 0.95, 1.0)

def result(w, d, effect):
    drug = (1.0 - effect) * d["lat_inert_s"] + effect * d["lat_active_s"]
    vehicle = d["lat_vehicle_s"]
    swap = min(1.0, max(0.0, w["syringe_swap_frac"]))
    mix = min(1.0, max(0.0, w["lane_mix_frac"]))
    crossed = swap * (1.0 - mix) + mix * (1.0 - swap)
    filled = 1.0 - min(1.0, max(0.0, w["blank_as_zero_frac"]))
    drug_group = ((1.0 - crossed) * drug + crossed * vehicle) * filled + w["entry_off_s"]
    vehicle_group = ((1.0 - crossed) * vehicle + crossed * drug) * filled
    return drug_group - vehicle_group

FLAT = 30.0
