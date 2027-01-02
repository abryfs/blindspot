NAME = "Microplate shaker bead assay"
SUMMARY = "Candidate catalytic beads and blank beads are incubated with p-nitrophenyl phosphate in a sealed 96-well plate on a heated orbital shaker. Aliquots are taken at 5, 15 and 30 minutes into sodium hydroxide, cleared by centrifugation and read at 405 nm against a p-nitrophenol standard. The result is the product release rate in the candidate wells minus that in the blank wells, in micromolar per minute."
STEPS = [
    {"id": "s1", "does": "Set the heated shaker to 37 C, let the block warm and check it with a handheld probe"},
    {"id": "s2", "does": "Weigh the substrate, dissolve it in buffer and adjust the pH to 9.0"},
    {"id": "s3", "does": "Dispense 100 ul of candidate or blank bead suspension into the wells"},
    {"id": "s4", "does": "Add 100 ul of substrate to each well, start the timer and seal the plate"},
    {"id": "s5", "does": "Clamp the plate on the block and start shaking at 700 rpm"},
    {"id": "s6", "does": "Take 20 ul aliquots at 5, 15 and 30 minutes into 180 ul of sodium hydroxide, ending the incubation"},
    {"id": "s7", "does": "Spin the stop plate to pellet the beads and transfer 150 ul of supernatant to a clear plate"},
    {"id": "s8", "does": "Add the p-nitrophenol standard, read the plate at 405 nm and calculate the rate difference"},
]


def start():
    w = {
        "block_c": 22.0,
        "block_sensor_off_c": 0.0,
        "probe_off_c": 0.0,
        "pnpp_mg": 0.0,
        "balance_off_mg": 0.0,
        "flask_ml": 0.0,
        "buffer_ph": 7.5,
        "ph_meter_off": 0.0,
        "free_pnp_frac": 0.002,
        "bead_ul": 0.0,
        "bead_mg_ml": 1.0,
        "bead_settled_frac": 0.03,
        "carryover_frac": 0.0,
        "substrate_ul": 0.0,
        "start_lag_s": 5.0,
        "seal_open_frac": 0.02,
        "shake_rpm": 0.0,
        "tach_gain": 1.0,
        "clamp_grip": 1.0,
        "well_contact": 0.95,
        "room_c": 22.0,
        "t1_slip_s": 0.0,
        "t2_slip_s": 0.0,
        "t3_slip_s": 0.0,
        "aliquot_ul": 0.0,
        "stop_ul": 0.0,
        "stop_m": 0.2,
        "spin_rcf": 0.0,
        "spin_min": 0.0,
        "pellet_disturbed_frac": 0.01,
        "transfer_ul": 0.0,
        "std_um": 0.0,
        "std_ul": 0.0,
        "reader_gain": 1.0,
        "reader_off_a": 0.0,
        "wavelength_off_nm": 0.0,
        "stray_frac": 0.0005,
    }
    d = {
        "set_c": 37.0,
        "set_pnpp_mg": 74.2,
        "set_flask_ml": 50.0,
        "set_ph": 9.0,
        "set_bead_ul": 100.0,
        "set_substrate_ul": 100.0,
        "set_rpm": 700.0,
        "t1_min": 5.0,
        "t2_min": 15.0,
        "t3_min": 30.0,
        "set_aliquot_ul": 20.0,
        "set_stop_ul": 180.0,
        "set_rcf": 500.0,
        "set_spin_min": 3.0,
        "stop_wait_min": 10.0,
        "set_transfer_ul": 150.0,
        "set_std_um": 30.0,
        "well_ul": 0.0,
        "well_bead_mg_ml": 0.0,
        "well_substrate_um": 0.0,
        "well_free_um": 0.0,
        "active_um_min": 0.0,
        "background_um_min": 0.0,
        "cross_frac": 0.0,
        "evap_ul_min": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["block_c", "block_sensor_off_c", "probe_off_c"],
    "s2": ["pnpp_mg", "balance_off_mg", "flask_ml", "buffer_ph", "ph_meter_off", "free_pnp_frac"],
    "s3": ["bead_ul", "bead_mg_ml", "bead_settled_frac", "carryover_frac"],
    "s4": ["substrate_ul", "start_lag_s", "seal_open_frac"],
    "s5": ["shake_rpm", "tach_gain", "clamp_grip", "well_contact", "room_c"],
    "s6": ["t1_slip_s", "t2_slip_s", "t3_slip_s", "aliquot_ul", "stop_ul", "stop_m"],
    "s7": ["spin_rcf", "spin_min", "pellet_disturbed_frac", "transfer_ul"],
    "s8": ["std_um", "std_ul", "reader_gain", "reader_off_a", "wavelength_off_nm", "stray_frac"],
}

TYPICAL = {
    "block_c": 0.3,
    "block_sensor_off_c": 0.3,
    "probe_off_c": 0.3,
    "pnpp_mg": 0.5,
    "balance_off_mg": 0.2,
    "flask_ml": 0.2,
    "buffer_ph": 0.05,
    "ph_meter_off": 0.05,
    "free_pnp_frac": 0.001,
    "bead_ul": 2.0,
    "bead_mg_ml": 0.05,
    "bead_settled_frac": 0.03,
    "carryover_frac": 0.005,
    "substrate_ul": 2.0,
    "start_lag_s": 5.0,
    "seal_open_frac": 0.02,
    "shake_rpm": 10.0,
    "tach_gain": 0.02,
    "clamp_grip": 0.03,
    "well_contact": 0.03,
    "room_c": 1.0,
    "t1_slip_s": 5.0,
    "t2_slip_s": 5.0,
    "t3_slip_s": 5.0,
    "aliquot_ul": 0.5,
    "stop_ul": 3.0,
    "stop_m": 0.01,
    "spin_rcf": 10.0,
    "spin_min": 0.1,
    "pellet_disturbed_frac": 0.02,
    "transfer_ul": 2.0,
    "std_um": 0.6,
    "std_ul": 2.0,
    "reader_gain": 0.01,
    "reader_off_a": 0.003,
    "wavelength_off_nm": 1.0,
    "stray_frac": 0.0003,
}

DRIFTS = [
    "block_c",
    "free_pnp_frac",
    "seal_open_frac",
    "shake_rpm",
    "clamp_grip",
    "well_contact",
    "room_c",
    "pellet_disturbed_frac",
]

LIMITS = {
    "block_c": [10.0, 70.0],
    "block_sensor_off_c": [-20.0, 20.0],
    "probe_off_c": [-10.0, 10.0],
    "pnpp_mg": [0.0, 1000.0],
    "balance_off_mg": [-50.0, 50.0],
    "flask_ml": [0.0, 100.0],
    "buffer_ph": [0.0, 14.0],
    "ph_meter_off": [-3.0, 3.0],
    "free_pnp_frac": [0.0, 1.0],
    "bead_ul": [0.0, 200.0],
    "bead_mg_ml": [0.0, 20.0],
    "bead_settled_frac": [0.0, 1.0],
    "carryover_frac": [0.0, 1.0],
    "substrate_ul": [0.0, 200.0],
    "start_lag_s": [0.0, 1800.0],
    "seal_open_frac": [0.0, 1.0],
    "shake_rpm": [0.0, 1500.0],
    "tach_gain": [0.0, 3.0],
    "clamp_grip": [0.0, 1.0],
    "well_contact": [0.0, 1.0],
    "room_c": [10.0, 40.0],
    "t1_slip_s": [-300.0, 1800.0],
    "t2_slip_s": [-600.0, 1800.0],
    "t3_slip_s": [-900.0, 3600.0],
    "aliquot_ul": [0.0, 100.0],
    "stop_ul": [0.0, 300.0],
    "stop_m": [0.0, 5.0],
    "spin_rcf": [0.0, 3000.0],
    "spin_min": [0.0, 60.0],
    "pellet_disturbed_frac": [0.0, 1.0],
    "transfer_ul": [0.0, 300.0],
    "std_um": [0.0, 1000.0],
    "std_ul": [0.0, 300.0],
    "reader_gain": [0.0, 3.0],
    "reader_off_a": [-1.0, 1.0],
    "wavelength_off_nm": [-100.0, 100.0],
    "stray_frac": [0.0, 1.0],
}


def act_s1(w, d):
    w["block_c"] = min(70.0, max(10.0, d["set_c"] + w["block_sensor_off_c"]))


def check_s1(w, d, look):
    look("shaker block temperature display, C", w["block_c"] - w["block_sensor_off_c"], 36.5, 37.5)
    look("handheld probe in the block, C", w["block_c"] + w["probe_off_c"], 36.0, 38.0)


def act_s2(w, d):
    w["pnpp_mg"] = min(1000.0, max(0.0, d["set_pnpp_mg"] - w["balance_off_mg"]))
    w["flask_ml"] = d["set_flask_ml"]
    w["buffer_ph"] = min(14.0, max(0.0, d["set_ph"] - w["ph_meter_off"]))


def check_s2(w, d, look):
    look("balance display, mg", w["pnpp_mg"] + w["balance_off_mg"], 72.7, 75.7)
    look("pH meter display", w["buffer_ph"] + w["ph_meter_off"], 8.9, 9.1)


def act_s3(w, d):
    w["bead_ul"] = d["set_bead_ul"]


def check_s3(w, d, look):
    look("bead suspension level in the wells by eye, ul", w["bead_ul"], 75.0, 125.0)


def act_s4(w, d):
    w["substrate_ul"] = d["set_substrate_ul"]


def check_s4(w, d, look):
    look("filled well level by eye, ul", w["bead_ul"] + w["substrate_ul"], 160.0, 240.0)


def act_s5(w, d):
    w["shake_rpm"] = min(1500.0, max(0.0, d["set_rpm"] / max(0.05, w["tach_gain"])))


def check_s5(w, d, look):
    look("shaker speed display, rpm", w["shake_rpm"] * w["tach_gain"], 680.0, 720.0)


def act_s6(w, d):
    w["aliquot_ul"] = d["set_aliquot_ul"]
    w["stop_ul"] = d["set_stop_ul"]
    bead_ul = max(0.0, w["bead_ul"])
    sub_ul = max(0.0, w["substrate_ul"])
    total = max(1e-6, bead_ul + sub_ul)
    stock_um = max(0.0, w["pnpp_mg"]) / 371.1 / max(0.1, w["flask_ml"]) * 1.0e6
    added_um = stock_um * sub_ul / total
    free = min(1.0, max(0.0, w["free_pnp_frac"]))
    settled = min(1.0, max(0.0, w["bead_settled_frac"]))
    beads = max(0.0, w["bead_mg_ml"]) * (1.0 - settled) * bead_ul / total
    s_um = added_um * (1.0 - free)
    contact = min(1.0, max(0.0, w["well_contact"]))
    well_c = w["room_c"] + contact * (w["block_c"] - w["room_c"])
    well_c = min(120.0, max(-10.0, well_c))
    heat = 2.0 ** ((well_c - 37.0) / 10.0) / (1.0 + math.exp((well_c - 52.0) / 2.0))
    ph_gap = min(14.0, abs(w["buffer_ph"] - 9.0))
    acid = math.exp(-0.5 * ph_gap * ph_gap)
    orbit = max(0.0, w["shake_rpm"]) * min(1.0, max(0.0, w["clamp_grip"]))
    orbit = min(3000.0, orbit)
    suspended = 0.1 + 0.9 / (1.0 + math.exp(-(orbit - 350.0) / 50.0))
    splash = 1.0 / (1.0 + math.exp(-(orbit - 1150.0) / 50.0))
    d["well_ul"] = bead_ul + sub_ul
    d["well_bead_mg_ml"] = beads
    d["well_substrate_um"] = s_um
    d["well_free_um"] = added_um * free
    d["active_um_min"] = 31.0 * beads * s_um / (500.0 + s_um) * heat * acid * suspended
    d["background_um_min"] = 0.00005 * s_um * 2.0 ** ((well_c - 37.0) / 10.0)
    d["cross_frac"] = min(1.0, max(0.0, w["carryover_frac"]) + 0.3 * splash)
    d["evap_ul_min"] = 0.7 * min(1.0, max(0.0, w["seal_open_frac"])) * 2.0 ** ((well_c - 37.0) / 12.0)


def check_s6(w, d, look):
    look("shaker block temperature display at the end, C", w["block_c"] - w["block_sensor_off_c"], 36.5, 37.5)
    look("shaker speed display at the end, rpm", w["shake_rpm"] * w["tach_gain"], 680.0, 720.0)
    look("timer at first sample, min", d["t1_min"] + w["t1_slip_s"] / 60.0, 4.5, 5.5)
    look("timer at second sample, min", d["t2_min"] + w["t2_slip_s"] / 60.0, 14.5, 15.5)
    look("timer at third sample, min", d["t3_min"] + w["t3_slip_s"] / 60.0, 29.5, 30.5)
    look("stop plate level by eye, ul", w["aliquot_ul"] + w["stop_ul"], 160.0, 240.0)


def act_s7(w, d):
    w["spin_rcf"] = d["set_rcf"]
    w["spin_min"] = d["set_spin_min"]
    w["transfer_ul"] = d["set_transfer_ul"]


def check_s7(w, d, look):
    look("centrifuge display from rotor speed, g", w["spin_rcf"], 450.0, 550.0)
    look("centrifuge run time, min", w["spin_min"], 2.5, 3.5)
    look("read plate level by eye, ul", w["transfer_ul"], 115.0, 185.0)


def act_s8(w, d):
    w["std_um"] = d["set_std_um"]
    w["std_ul"] = d["set_transfer_ul"]


def check_s8(w, d, look):
    stray = min(1.0, max(0.0, w["stray_frac"]))
    shift = min(500.0, abs(w["wavelength_off_nm"])) / 25.0
    eps = 0.018 * math.exp(-shift * shift)
    path = max(0.0, w["std_ul"]) / 320.0
    blank_true = 0.04
    std_true = min(50.0, 0.04 + eps * max(0.0, w["std_um"]) * path)
    blank_a = -math.log10((10.0 ** (-blank_true) + stray) / (1.0 + stray)) * w["reader_gain"] + w["reader_off_a"]
    std_a = -math.log10(max(1e-12, (10.0 ** (-std_true) + stray) / (1.0 + stray))) * w["reader_gain"] + w["reader_off_a"]
    look("absorbance of the stop solution blank at 405 nm", blank_a, 0.01, 0.08)
    look("absorbance of the standard less blank at 405 nm", std_a - blank_a, 0.215, 0.29)


def result(w, d, effect):
    stray = min(1.0, max(0.0, w["stray_frac"]))
    shift = min(500.0, abs(w["wavelength_off_nm"])) / 25.0
    eps = 0.018 * math.exp(-shift * shift)
    gain = w["reader_gain"]
    off = w["reader_off_a"]

    def read(a_true):
        a = min(50.0, max(0.0, a_true))
        light = (10.0 ** (-a) + stray) / (1.0 + stray)
        return -math.log10(max(1e-12, light)) * gain + off

    blank_a = read(0.04)
    std_a = read(0.04 + eps * max(0.0, w["std_um"]) * max(0.0, w["std_ul"]) / 320.0)
    std_net = max(0.02, std_a - blank_a)
    dilution = (d["set_aliquot_ul"] + d["set_stop_ul"]) / d["set_aliquot_ul"]

    planned = [d["t1_min"], d["t2_min"], d["t3_min"]]
    slips = [w["t1_slip_s"], w["t2_slip_s"], w["t3_slip_s"]]
    mean_t = sum(planned) / 3.0
    spread = sum((t - mean_t) ** 2 for t in planned)
    spun = max(0.0, w["spin_rcf"]) * max(0.0, w["spin_min"])
    floating = math.exp(-spun / 300.0)
    disturbed = min(1.0, max(0.0, w["pellet_disturbed_frac"]))
    unpelleted = floating + (1.0 - floating) * disturbed
    s_um = max(1e-9, d["well_substrate_um"])

    def slope(active):
        rate = active + d["background_um_min"]
        removed = 0.0
        found = []
        for planned_t, slip in zip(planned, slips):
            t = max(0.0, planned_t + (slip + w["start_lag_s"]) / 60.0)
            lost = d["evap_ul_min"] * t
            full = max(1e-6, d["well_ul"])
            thickened = full / max(0.1 * full, full - lost)
            left = max(0.0, d["well_ul"] - lost - removed)
            take = min(left, max(0.0, w["aliquot_ul"]))
            removed += take
            stop = max(0.0, w["stop_ul"])
            mixed = take + stop
            share = take / max(1e-6, mixed)
            hydroxide = min(20.0, max(0.0, w["stop_m"])) * stop / max(1e-6, mixed)
            unstopped = 1.0 / (1.0 + (hydroxide / 0.02) ** 3)
            made = s_um * (1.0 - math.exp(-rate * t / s_um))
            wait = max(0.0, planned[2] - planned_t - slip / 60.0) + d["stop_wait_min"]
            made = min(s_um, made + 0.25 * rate * unstopped * wait)
            product = (made + d["well_free_um"]) * thickened * share
            if hydroxide > 0.001:
                final_ph = 14.0 + math.log10(hydroxide)
            else:
                final_ph = min(14.0, max(0.0, w["buffer_ph"]))
            yellow = 1.0 / (1.0 + 10.0 ** (7.15 - final_ph))
            path = min(mixed, max(0.0, w["transfer_ul"])) / 320.0
            haze = 10.0 * d["well_bead_mg_ml"] * thickened * share * unpelleted * path
            a = read(0.04 + eps * product * yellow * path + haze)
            found.append((a - blank_a) / std_net * d["set_std_um"] * dilution)
        mean_c = sum(found) / 3.0
        return sum((t - mean_t) * (c - mean_c) for t, c in zip(planned, found)) / spread

    active = d["active_um_min"] * effect
    return slope(active) - slope(active * d["cross_frac"])


FLAT = 5.0
