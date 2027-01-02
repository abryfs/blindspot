NAME = "Agarose gel with ladder"
SUMMARY = "A PCR sample and a 100 bp ladder are run side by side on a stained 1.5 percent agarose gel, and the gel is photographed. The band level with the 500 bp ladder rung is boxed, and its brightness is compared with that rung. The result is the estimated amount of 500 bp product in the sample lane, in ng."
STEPS = [
    {"id": "s1", "does": "Weigh the agarose, add running buffer and melt it in the microwave"},
    {"id": "s2", "does": "Cool the agarose, add the stain, pour it round the comb and let it set"},
    {"id": "s3", "does": "Pull the comb, seat the gel in the tank and flood it with buffer"},
    {"id": "s4", "does": "Mix the sample with loading dye and load the sample and the ladder"},
    {"id": "s5", "does": "Connect the leads, set the power supply to 100 V and start the run"},
    {"id": "s6", "does": "Let the gel run for 60 minutes, look at the dye front and stop"},
    {"id": "s7", "does": "Move the gel to the imager and photograph it"},
    {"id": "s8", "does": "Call the ladder rungs, box the bands and read the amount of product"},
]


def start():
    w = {
        "agarose_g": 0.0,
        "balance_off_g": 0.0,
        "gel_buffer_ml": 0.0,
        "gel_tae_x": 1.0,
        "boiled_off_ml": 0.0,
        "unmelted_frac": 0.0,
        "pour_c": 22.0,
        "stain_ul": 0.0,
        "gel_thick_mm": 0.0,
        "comb_gap_mm": 1.0,
        "set_min": 0.0,
        "tank_tae_x": 1.0,
        "buffer_over_mm": 0.0,
        "gel_turn_deg": 0.0,
        "torn_well_frac": 0.0,
        "buffer_start_c": 22.0,
        "pipette_off_ul": 0.0,
        "sample_ul": 0.0,
        "dye_ul": 0.0,
        "ladder_ul": 0.0,
        "ladder_ng_per_ul": 100.0,
        "well_spill_frac": 0.0,
        "psu_off_v": 0.0,
        "lead_ohm": 2.0,
        "tank_c": 22.0,
        "timer_rate": 1.0,
        "power_gap_min": 0.0,
        "ruler_off_mm": 0.0,
        "lamp_frac": 1.0,
        "camera_gain": 1.0,
        "focus_blur_mm": 0.1,
        "gel_wait_min": 5.0,
        "box_off_mm": 0.0,
        "box_half_mm": 1.5,
        "rung_slip": 0.0,
        "bg_resid_counts": 0.0,
    }
    d = {
        "set_agarose_g": 0.9,
        "set_gel_ml": 60.0,
        "set_tae_x": 1.0,
        "usual_boil_off_ml": 1.0,
        "set_pour_c": 60.0,
        "set_stain_ul": 6.0,
        "set_setting_min": 30.0,
        "set_over_mm": 4.0,
        "set_sample_ul": 10.0,
        "set_dye_ul": 2.0,
        "set_ladder_ul": 5.0,
        "set_v": 100.0,
        "limit_a": 0.4,
        "set_run_min": 60.0,
        "exposure_s": 1.0,
        "set_box_half_mm": 1.5,
        "stated_rung_ng": 97.0,
        "sample_in_ul": 0.0,
        "ladder_in_ul": 0.0,
        "drive_along_mm": 0.0,
        "drive_side_mm": 0.0,
        "run_gel_pct": 1.5,
        "run_sigma_mm": 0.6,
        "dye_front_mm": 0.0,
        "img_sigma_mm": 0.6,
        "img_counts_per_ng": 0.0,
        "img_bg_counts": 0.0,
        "img_ladder_max": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["agarose_g", "balance_off_g", "gel_buffer_ml", "gel_tae_x", "boiled_off_ml", "unmelted_frac"],
    "s2": ["pour_c", "stain_ul", "gel_thick_mm", "comb_gap_mm", "set_min"],
    "s3": ["tank_tae_x", "buffer_over_mm", "gel_turn_deg", "torn_well_frac", "buffer_start_c"],
    "s4": ["pipette_off_ul", "sample_ul", "dye_ul", "ladder_ul", "ladder_ng_per_ul", "well_spill_frac"],
    "s5": ["psu_off_v", "lead_ohm", "tank_c"],
    "s6": ["timer_rate", "power_gap_min", "ruler_off_mm"],
    "s7": ["lamp_frac", "camera_gain", "focus_blur_mm", "gel_wait_min"],
    "s8": ["box_off_mm", "box_half_mm", "rung_slip", "bg_resid_counts"],
}

TYPICAL = {
    "agarose_g": 0.01,
    "balance_off_g": 0.01,
    "gel_buffer_ml": 1.0,
    "gel_tae_x": 0.05,
    "boiled_off_ml": 1.0,
    "unmelted_frac": 0.01,
    "pour_c": 4.0,
    "stain_ul": 0.2,
    "gel_thick_mm": 0.3,
    "comb_gap_mm": 0.2,
    "set_min": 5.0,
    "tank_tae_x": 0.05,
    "buffer_over_mm": 1.0,
    "gel_turn_deg": 1.0,
    "torn_well_frac": 0.03,
    "buffer_start_c": 2.0,
    "pipette_off_ul": 0.2,
    "sample_ul": 0.3,
    "dye_ul": 0.1,
    "ladder_ul": 0.2,
    "ladder_ng_per_ul": 5.0,
    "well_spill_frac": 0.05,
    "psu_off_v": 1.0,
    "lead_ohm": 2.0,
    "tank_c": 2.0,
    "timer_rate": 0.01,
    "power_gap_min": 1.0,
    "ruler_off_mm": 1.0,
    "lamp_frac": 0.05,
    "camera_gain": 0.03,
    "focus_blur_mm": 0.1,
    "gel_wait_min": 5.0,
    "box_off_mm": 0.3,
    "box_half_mm": 0.2,
    "rung_slip": 0.05,
    "bg_resid_counts": 50.0,
}

DRIFTS = ["tank_tae_x", "buffer_over_mm", "gel_turn_deg", "well_spill_frac", "psu_off_v", "lead_ohm", "tank_c", "lamp_frac", "camera_gain"]

LIMITS = {
    "agarose_g": [0.0, 10.0],
    "balance_off_g": [-5.0, 5.0],
    "gel_buffer_ml": [0.0, 250.0],
    "gel_tae_x": [0.0, 50.0],
    "boiled_off_ml": [0.0, 250.0],
    "unmelted_frac": [0.0, 1.0],
    "pour_c": [4.0, 100.0],
    "stain_ul": [0.0, 20.0],
    "gel_thick_mm": [0.0, 20.0],
    "comb_gap_mm": [0.0, 20.0],
    "set_min": [0.0, 1440.0],
    "tank_tae_x": [0.0, 50.0],
    "buffer_over_mm": [0.0, 30.0],
    "gel_turn_deg": [-180.0, 180.0],
    "torn_well_frac": [0.0, 1.0],
    "buffer_start_c": [2.0, 60.0],
    "pipette_off_ul": [-10.0, 10.0],
    "sample_ul": [0.0, 20.0],
    "dye_ul": [0.0, 20.0],
    "ladder_ul": [0.0, 20.0],
    "ladder_ng_per_ul": [0.0, 1000.0],
    "well_spill_frac": [0.0, 1.0],
    "psu_off_v": [-100.0, 200.0],
    "lead_ohm": [0.0, 1000000000.0],
    "tank_c": [2.0, 100.0],
    "timer_rate": [0.0, 5.0],
    "power_gap_min": [0.0, 300.0],
    "ruler_off_mm": [-20.0, 20.0],
    "lamp_frac": [0.0, 2.0],
    "camera_gain": [0.0, 5.0],
    "focus_blur_mm": [0.0, 20.0],
    "gel_wait_min": [0.0, 2880.0],
    "box_off_mm": [-80.0, 80.0],
    "box_half_mm": [0.0, 40.0],
    "rung_slip": [-4.0, 5.0],
    "bg_resid_counts": [-5000.0, 20000.0],
}


def clip(x, lo, hi):
    return max(lo, min(hi, x))


def gel_percent(w):
    ml = max(5.0, clip(w["gel_buffer_ml"], 0.0, 250.0) - clip(w["boiled_off_ml"], 0.0, 250.0))
    melted = clip(w["agarose_g"], 0.0, 10.0) * (1.0 - clip(w["unmelted_frac"], 0.0, 1.0))
    return 100.0 * melted / ml


def conductance(w):
    gel = clip(w["gel_thick_mm"], 0.0, 20.0) * clip(w["gel_tae_x"], 0.0, 50.0)
    over = clip(w["buffer_over_mm"], 0.0, 30.0) * clip(w["tank_tae_x"], 0.0, 50.0)
    warm = max(0.1, 1.0 + 0.02 * (clip(w["tank_c"], 0.0, 100.0) - 25.0))
    return 0.0011 * (gel + over) / 20.0 * warm


def supply(w, d):
    terminal_v = clip(d["set_v"] + w["psu_off_v"], 0.0, 300.0)
    g = conductance(w)
    path_g = g / (1.0 + clip(w["lead_ohm"], 0.0, 1e9) * g)
    amps = terminal_v * path_g
    if amps > d["limit_a"]:
        terminal_v = terminal_v * d["limit_a"] / amps
        amps = d["limit_a"]
    tank_v = terminal_v / (1.0 + clip(w["lead_ohm"], 0.0, 1e9) * g)
    return terminal_v, tank_v, amps


def relative_travel(bp, pct):
    drag = 0.5 * pct * (max(20.0, bp) / 500.0) ** 0.7
    return math.exp(-clip(drag, 0.0, 50.0))


def share_between(pos, sigma, lo, hi):
    s = 1.41421356 * max(0.05, sigma)
    return clip(0.5 * (math.erf((hi - pos) / s) - math.erf((lo - pos) / s)), 0.0, 1.0)


def boxed_counts(d, bp, ng, lo, hi):
    travel = relative_travel(bp, d["run_gel_pct"])
    pos = d["drive_along_mm"] * travel
    side = abs(d["drive_side_mm"] * travel)
    sigma = max(0.05, d["img_sigma_mm"])
    lo = clip(lo, -10.0, 80.0)
    hi = clip(hi, -10.0, 80.0)
    if hi <= lo:
        return 0.0
    in_lane = clip(1.0 - max(0.0, side - 1.0) / 5.0, 0.0, 1.0)
    peak = ng * d["img_counts_per_ng"] / (5.0 * 2.5066 * sigma)
    room = max(0.0, 65535.0 - d["img_bg_counts"])
    kept = 1.0 if peak <= room else room / peak
    return ng * d["img_counts_per_ng"] * kept * in_lane * share_between(pos, sigma, lo, hi)


def rung_share(bp):
    if bp == 500:
        return 0.194
    if bp == 1000:
        return 0.09
    return 0.08


def called_rung_mm(w, d):
    bp = 500.0 + 100.0 * clip(w["rung_slip"], -4.0, 5.0)
    return d["drive_along_mm"] * relative_travel(bp, d["run_gel_pct"])


def ladder_counts(w, d):
    mid = called_rung_mm(w, d)
    half = clip(w["box_half_mm"], 0.0, 40.0)
    total_ng = d["ladder_in_ul"] * clip(w["ladder_ng_per_ul"], 0.0, 1000.0)
    total = 0.0
    for bp in range(100, 1001, 100):
        total += boxed_counts(d, float(bp), total_ng * rung_share(bp), mid - half, mid + half)
    return total


def act_s1(w, d):
    w["agarose_g"] = max(0.0, d["set_agarose_g"] - w["balance_off_g"])
    w["gel_buffer_ml"] = d["set_gel_ml"]
    w["gel_tae_x"] = d["set_tae_x"]
    w["boiled_off_ml"] = d["usual_boil_off_ml"]


def check_s1(w, d, look):
    look("balance display, g", w["agarose_g"] + w["balance_off_g"], 0.88, 0.92)
    look("buffer in the measuring cylinder, ml", w["gel_buffer_ml"], 57.0, 63.0)
    look("unmelted flecks seen on swirling, fraction", w["unmelted_frac"], 0.0, 0.05)


def act_s2(w, d):
    w["pour_c"] = d["set_pour_c"]
    w["stain_ul"] = d["set_stain_ul"]
    left_ml = max(0.0, w["gel_buffer_ml"] - w["boiled_off_ml"])
    w["gel_thick_mm"] = clip(left_ml / 10.0, 0.0, 20.0)
    w["set_min"] = d["set_setting_min"]


def check_s2(w, d, look):
    look("thermometer in the flask before pouring, C", w["pour_c"], 50.0, 70.0)
    look("gel thickness by ruler, mm", w["gel_thick_mm"], 4.0, 8.0, stops=False)
    look("setting time by the wall clock, min", w["set_min"], 20.0, 120.0)


def act_s3(w, d):
    w["tank_tae_x"] = d["set_tae_x"]
    w["buffer_over_mm"] = d["set_over_mm"]
    w["torn_well_frac"] = clip((20.0 - w["set_min"]) / 20.0, 0.0, 1.0)


def check_s3(w, d, look):
    look("buffer depth over the gel against the fill line, mm", w["buffer_over_mm"], 2.0, 8.0)
    look("torn part of the wells seen by eye, fraction", w["torn_well_frac"], 0.0, 0.2)


def act_s4(w, d):
    w["sample_ul"] = clip(d["set_sample_ul"] + w["pipette_off_ul"], 0.0, 20.0)
    w["dye_ul"] = d["set_dye_ul"]
    w["ladder_ul"] = clip(d["set_ladder_ul"] + w["pipette_off_ul"], 0.0, 20.0)


def check_s4(w, d, look):
    dyed = 1.0 if w["dye_ul"] > 0.2 else 0.0
    held = (w["sample_ul"] + w["dye_ul"]) * (1.0 - clip(w["well_spill_frac"], 0.0, 1.0))
    look("depth of coloured sample in its well by eye, mm", dyed * held / 7.5, 0.8, 3.5)


def act_s5(w, d):
    cap_ul = 7.5 * max(0.0, w["gel_thick_mm"] - w["comb_gap_mm"])
    sample = clip(w["sample_ul"], 0.0, 20.0)
    dye = clip(w["dye_ul"], 0.0, 20.0)
    ladder = clip(w["ladder_ul"], 0.0, 20.0)
    total = max(0.001, sample + dye)
    sinks = clip(dye / total / 0.1, 0.0, 1.0)
    sound = (1.0 - clip(w["torn_well_frac"], 0.0, 1.0)) * (1.0 - clip((0.3 - w["comb_gap_mm"]) / 0.3, 0.0, 1.0))
    stays = (1.0 - clip(w["well_spill_frac"], 0.0, 1.0)) * sound
    d["sample_in_ul"] = sample * min(1.0, cap_ul / total) * sinks * stays
    d["ladder_in_ul"] = min(ladder, cap_ul) * sound
    w["tank_c"] = clip(w["buffer_start_c"], 2.0, 60.0)
    terminal_v, tank_v, amps = supply(w, d)
    w["tank_c"] = clip(w["tank_c"] + 1.0 * tank_v * amps, 2.0, 100.0)


def check_s5(w, d, look):
    terminal_v, tank_v, amps = supply(w, d)
    look("power supply voltage display, V", terminal_v - w["psu_off_v"], 95.0, 105.0)
    look("power supply current display, mA", 1000.0 * amps, 35.0, 90.0)


def act_s6(w, d):
    terminal_v, tank_v, amps = supply(w, d)
    ran_min = max(0.0, d["set_run_min"] * clip(w["timer_rate"], 0.0, 5.0) - clip(w["power_gap_min"], 0.0, 300.0))
    temp = clip(w["tank_c"], 0.0, 100.0)
    warm = max(0.1, 1.0 + 0.02 * (temp - 25.0))
    salt = 0.5 * (clip(w["gel_tae_x"], 0.0, 50.0) + clip(w["tank_tae_x"], 0.0, 50.0))
    buffer_factor = 1.02 * salt / (salt + 0.02) / (1.0 + 0.1 * (salt - 1.0))
    drive = 0.0043 * (tank_v / 20.0) * ran_min * 60.0 * warm * buffer_factor
    turn = math.radians(clip(w["gel_turn_deg"], -180.0, 180.0))
    pct = gel_percent(w)
    d["drive_along_mm"] = drive * math.cos(turn)
    d["drive_side_mm"] = drive * math.sin(turn)
    d["run_gel_pct"] = pct
    smear = 3.0 * clip(w["unmelted_frac"], 0.0, 1.0)
    smear += 0.05 * max(0.0, 45.0 - clip(w["pour_c"], 0.0, 100.0))
    smear += 0.03 * max(0.0, clip(w["pour_c"], 0.0, 100.0) - 75.0)
    smear += 0.1 * max(0.0, temp - 60.0)
    smear += 5.0 * max(0.0, 0.4 - pct)
    d["run_sigma_mm"] = math.sqrt(0.25 + 0.0012 * ran_min * warm + smear * smear)
    d["dye_front_mm"] = clip(d["drive_along_mm"] * relative_travel(150.0, pct), -10.0, 80.0)


def check_s6(w, d, look):
    terminal_v, tank_v, amps = supply(w, d)
    look("power supply current display at the end of the run, mA", 1000.0 * amps, 30.0, 100.0, stops=False)
    look("dye front from the wells by ruler, mm", d["dye_front_mm"] + w["ruler_off_mm"], 45.0, 70.0)


def act_s7(w, d):
    blur = clip(w["focus_blur_mm"], 0.0, 20.0)
    wait = clip(w["gel_wait_min"], 0.0, 2880.0)
    d["img_sigma_mm"] = math.sqrt(d["run_sigma_mm"] * d["run_sigma_mm"] + 0.0012 * wait + blur * blur)
    ml = max(5.0, clip(w["gel_buffer_ml"], 0.0, 250.0) - clip(w["boiled_off_ml"], 0.0, 250.0))
    stain = clip(w["stain_ul"], 0.0, 20.0) / (0.1 * ml)
    light = clip(w["lamp_frac"], 0.0, 2.0) * clip(w["camera_gain"], 0.0, 5.0) * d["exposure_s"]
    d["img_counts_per_ng"] = 1500.0 * light * 1.3 * stain / (stain + 0.3)
    d["img_bg_counts"] = min(65535.0, 100.0 + 2000.0 * light * stain * clip(w["gel_thick_mm"], 0.0, 20.0) / 6.0)
    brightest = 0.0
    total_ng = d["ladder_in_ul"] * clip(w["ladder_ng_per_ul"], 0.0, 1000.0)
    for bp in range(100, 1001, 100):
        pos = d["drive_along_mm"] * relative_travel(float(bp), d["run_gel_pct"])
        on_gel = share_between(pos, d["img_sigma_mm"], -10.0, 80.0)
        peak = total_ng * rung_share(bp) * on_gel * d["img_counts_per_ng"] / (5.0 * 2.5066 * d["img_sigma_mm"])
        brightest = max(brightest, peak)
    d["img_ladder_max"] = min(65535.0, d["img_bg_counts"] + brightest)


def check_s7(w, d, look):
    look("brightest pixel in the ladder lane, counts", d["img_ladder_max"], 6000.0, 60000.0)
    look("empty gel background in the image, counts", d["img_bg_counts"], 500.0, 8000.0, stops=False)


def act_s8(w, d):
    w["box_half_mm"] = d["set_box_half_mm"]


def check_s8(w, d, look):
    look("distance of the rung called 500 bp in the image, mm", called_rung_mm(w, d), 28.0, 48.0, stops=False)
    look("volume of the rung called 500 bp, thousand counts", ladder_counts(w, d) / 1000.0, 50.0, 400.0, stops=False)


def result(w, d, effect):
    reference = ladder_counts(w, d)
    if reference < 3000.0:
        return 0.0
    half = clip(w["box_half_mm"], 0.0, 40.0)
    mid = called_rung_mm(w, d) + clip(w["box_off_mm"], -80.0, 80.0)
    product_ng = 8.0 * effect * d["sample_in_ul"]
    primer_ng = 4.0 * d["sample_in_ul"]
    counts = boxed_counts(d, 500.0, product_ng, mid - half, mid + half)
    counts += boxed_counts(d, 40.0, primer_ng, mid - half, mid + half)
    counts += clip(w["bg_resid_counts"], -5000.0, 20000.0) * 2.0 * half * 7.0
    return d["stated_rung_ng"] * counts / reference


FLAT = 40.0
