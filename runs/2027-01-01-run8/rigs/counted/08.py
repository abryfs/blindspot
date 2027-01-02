NAME = "96-channel liquid handler compound plate replication"
SUMMARY = "A 96-channel liquid handler stamps a thawed compound source plate into four replicate assay plates, which then receive a phosphatase and its colour-forming substrate. After a timed incubation the reaction is stopped with sodium hydroxide and absorbance is read at 405 nm. The result is the mean fractional inhibition in the compound wells, scaled between the uninhibited and no-enzyme control wells."
STEPS = [
    {"id": "s1", "does": "Thaw the compound source plate on the bench, spin it, scan it and place it on the deck"},
    {"id": "s2", "does": "Fill four assay plates with buffer from the bulk dispenser and weigh one"},
    {"id": "s3", "does": "Home the 96-channel head and pick up a fresh rack of tips"},
    {"id": "s4", "does": "Aspirate compound from the source plate, enough for four replicates plus excess"},
    {"id": "s5", "does": "Dispense compound below the buffer surface in each of the four replicate plates"},
    {"id": "s6", "does": "Add chilled enzyme and then substrate with the bulk dispenser to start the reaction"},
    {"id": "s7", "does": "Seal the plates and move them into the incubator at 30 C"},
    {"id": "s8", "does": "Take the plates out after 30 minutes and add sodium hydroxide to stop the reaction"},
    {"id": "s9", "does": "Read absorbance at 405 nm and calculate inhibition against the control wells"},
]


def start():
    w = {
        "source_mM": 0.5,
        "source_vol_ul": 60.0,
        "source_undissolved_frac": 0.0,
        "source_turned": 0.0,
        "source_swapped": 0.0,
        "bench_c": 22.0,
        "source_c": -20.0,
        "buffer_ul": 0.0,
        "buffer_cassette_gain": 1.0,
        "nozzle_blocked_frac": 0.0,
        "balance_zero_g": 0.0,
        "tips_missing_frac": 0.0,
        "tip_leak_frac": 0.0,
        "head_x_off_mm": 0.0,
        "head_z_lost_mm": 0.0,
        "source_nest_z_mm": 0.0,
        "plunger_gain": 1.0,
        "plunger_stall_ul": 0.0,
        "tip_clog_frac": 0.0,
        "bubble_ul": 0.0,
        "aspirated_ul": 0.0,
        "dest_nest_z_mm": 0.0,
        "dest_turned_plates": 0.0,
        "droplet_hang_frac": 0.0,
        "transferred_ul": 0.0,
        "enzyme_activity": 1.0,
        "enzyme_hold_c": 4.0,
        "reagent_cassette_gain": 1.0,
        "substrate_stock_mM": 4.0,
        "enzyme_well_rel": 0.0,
        "substrate_well_mM": 0.0,
        "well_ul": 0.0,
        "incub_c": 22.0,
        "incub_offset_c": 0.0,
        "seal_gap_frac": 0.0,
        "pickup_late_min": 0.0,
        "incub_min": 0.0,
        "stop_pump_gain": 1.0,
        "stop_ul": 0.0,
        "lamp_rel": 1.0,
        "stray_light_frac": 0.0005,
        "reader_zero_od": 0.0,
        "wavelength_off_nm": 0.0,
    }
    d = {
        "thaw_min": 60.0,
        "buffer_set_ul": 48.0,
        "head_channels": 96.0,
        "tip_racks_used": 0.0,
        "source_tip_height_mm": 1.0,
        "dest_tip_height_mm": 0.8,
        "aspirate_set_ul": 10.0,
        "dispense_set_ul": 2.0,
        "replicates": 4.0,
        "dispenses_logged": 0.0,
        "enzyme_set_ul": 25.0,
        "substrate_set_ul": 25.0,
        "incub_set_c": 30.0,
        "incub_set_min": 30.0,
        "stop_set_ul": 50.0,
        "drawn_mM": 0.0,
        "dosed_share": 0.0,
        "exposure_uM": 0.0,
        "turnover": 0.0,
        "substrate_nmol": 0.0,
        "high_od": 0.0,
        "low_od": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["source_mM", "source_vol_ul", "source_undissolved_frac", "source_turned", "source_swapped", "bench_c", "source_c"],
    "s2": ["buffer_ul", "buffer_cassette_gain", "nozzle_blocked_frac", "balance_zero_g"],
    "s3": ["tips_missing_frac", "tip_leak_frac", "head_x_off_mm", "head_z_lost_mm"],
    "s4": ["source_nest_z_mm", "plunger_gain", "plunger_stall_ul", "tip_clog_frac", "bubble_ul", "aspirated_ul"],
    "s5": ["dest_nest_z_mm", "dest_turned_plates", "droplet_hang_frac", "transferred_ul"],
    "s6": ["enzyme_activity", "enzyme_hold_c", "reagent_cassette_gain", "substrate_stock_mM", "enzyme_well_rel", "substrate_well_mM", "well_ul"],
    "s7": ["incub_c", "incub_offset_c", "seal_gap_frac"],
    "s8": ["pickup_late_min", "incub_min", "stop_pump_gain", "stop_ul"],
    "s9": ["lamp_rel", "stray_light_frac", "reader_zero_od", "wavelength_off_nm"],
}

TYPICAL = {
    "source_mM": 0.025,
    "source_vol_ul": 3.0,
    "source_undissolved_frac": 0.03,
    "source_turned": 1.0,
    "source_swapped": 1.0,
    "bench_c": 1.0,
    "source_c": 1.0,
    "buffer_ul": 1.0,
    "buffer_cassette_gain": 0.02,
    "nozzle_blocked_frac": 0.02,
    "balance_zero_g": 0.02,
    "tips_missing_frac": 0.0104,
    "tip_leak_frac": 0.02,
    "head_x_off_mm": 0.2,
    "head_z_lost_mm": 0.05,
    "source_nest_z_mm": 0.15,
    "plunger_gain": 0.02,
    "plunger_stall_ul": 0.05,
    "tip_clog_frac": 0.03,
    "bubble_ul": 0.3,
    "aspirated_ul": 0.3,
    "dest_nest_z_mm": 0.15,
    "dest_turned_plates": 1.0,
    "droplet_hang_frac": 0.04,
    "transferred_ul": 0.1,
    "enzyme_activity": 0.05,
    "enzyme_hold_c": 1.0,
    "reagent_cassette_gain": 0.02,
    "substrate_stock_mM": 0.1,
    "enzyme_well_rel": 0.05,
    "substrate_well_mM": 0.03,
    "well_ul": 2.0,
    "incub_c": 0.3,
    "incub_offset_c": 0.3,
    "seal_gap_frac": 0.05,
    "pickup_late_min": 0.5,
    "incub_min": 0.5,
    "stop_pump_gain": 0.03,
    "stop_ul": 1.5,
    "lamp_rel": 0.05,
    "stray_light_frac": 0.0005,
    "reader_zero_od": 0.005,
    "wavelength_off_nm": 1.0,
}

DRIFTS = [
    "source_mM",
    "source_vol_ul",
    "source_undissolved_frac",
    "bench_c",
    "source_c",
    "buffer_ul",
    "balance_zero_g",
    "tip_leak_frac",
    "head_x_off_mm",
    "head_z_lost_mm",
    "plunger_gain",
    "tip_clog_frac",
    "enzyme_activity",
    "enzyme_hold_c",
    "enzyme_well_rel",
    "well_ul",
    "incub_c",
    "incub_offset_c",
    "seal_gap_frac",
    "lamp_rel",
    "stray_light_frac",
    "reader_zero_od",
]


def act_s1(w, d):
    w["source_c"] = w["bench_c"] - (w["bench_c"] + 20.0) * math.exp(-d["thaw_min"] / 12.0)


def check_s1(w, d, look):
    readable = 1.0 if w["source_turned"] < 0.5 and w["source_swapped"] < 0.5 else 0.0
    look("source barcode read and matched to worklist, 1 is yes", readable, 1.0, 1.0)
    cloudy = 1.0 if w["source_undissolved_frac"] > 0.2 else 0.0
    look("precipitate seen by eye, 0 is none", cloudy, 0.0, 0.0)
    look("source well level judged by eye, ul", w["source_vol_ul"], 30.0, 90.0)
    look("room thermometer, C", w["bench_c"], 19.0, 25.0, stops=False)


def act_s2(w, d):
    open_share = max(0.0, min(1.0, 1.0 - w["nozzle_blocked_frac"]))
    w["buffer_ul"] = d["buffer_set_ul"] * max(0.0, w["buffer_cassette_gain"]) * open_share


def check_s2(w, d, look):
    grams = 96.0 * w["buffer_ul"] * 0.001 + w["balance_zero_g"]
    look("buffer mass in one tared plate, g", grams, 4.3, 4.9)


def act_s3(w, d):
    d["tip_racks_used"] = d["tip_racks_used"] + 1.0


def check_s3(w, d, look):
    present = d["head_channels"] * max(0.0, min(1.0, 1.0 - w["tips_missing_frac"]))
    look("tip presence sensor count", present, 95.5, 96.5)
    look("Z encoder minus commanded position, mm", w["head_z_lost_mm"], -0.2, 0.2)
    look("tip centring over wells judged by eye, mm off", abs(w["head_x_off_mm"]), 0.0, 1.5)


def act_s4(w, d):
    volume = max(0.0, w["source_vol_ul"])
    level = volume / 20.0
    tip = d["source_tip_height_mm"] + w["head_z_lost_mm"] - w["source_nest_z_mm"]
    wet = max(0.0, min(1.0, (level - tip) / 0.5))
    clear = max(0.0, min(1.0, (tip + 0.3) / 0.4))
    melted = max(0.0, min(1.0, (w["source_c"] - 16.0) / 2.5))
    sealed = max(0.0, min(1.0, 1.0 - w["tip_leak_frac"]))
    unclogged = max(0.0, min(1.0, 1.0 - w["tip_clog_frac"]))
    moved = max(0.0, d["aspirate_set_ul"] - w["plunger_stall_ul"]) * max(0.0, w["plunger_gain"])
    drawn = moved * sealed * unclogged * wet * clear * melted - max(0.0, w["bubble_ul"])
    w["aspirated_ul"] = max(0.0, min(volume, drawn))
    w["source_vol_ul"] = volume - w["aspirated_ul"]
    dissolved = max(0.0, min(1.0, 1.0 - w["source_undissolved_frac"]))
    d["drawn_mM"] = max(0.0, w["source_mM"]) * dissolved


def check_s4(w, d, look):
    look("plunger encoder volume, ul", d["aspirate_set_ul"] - w["plunger_stall_ul"], 9.8, 10.2)
    look("fill height in tips judged by eye, ul", w["aspirated_ul"] + max(0.0, w["bubble_ul"]), 7.0, 13.0)


def act_s5(w, d):
    level = max(0.0, w["buffer_ul"]) / 33.0
    tip = d["dest_tip_height_mm"] + w["head_z_lost_mm"] - w["dest_nest_z_mm"]
    wet = max(0.0, min(1.0, (level - tip) / 0.3))
    clear = max(0.0, min(1.0, (tip + 0.3) / 0.4))
    sealed = max(0.0, min(1.0, 1.0 - w["tip_leak_frac"]))
    released = max(0.0, min(1.0, 1.0 - w["droplet_hang_frac"]))
    pushed = d["dispense_set_ul"] * max(0.0, w["plunger_gain"]) * sealed * released
    pushed = pushed * (0.4 + 0.6 * wet) * clear
    w["transferred_ul"] = max(0.0, min(w["aspirated_ul"] / d["replicates"], pushed))
    fitted = max(0.0, min(1.0, 1.0 - w["tips_missing_frac"]))
    centred = max(0.0, min(1.0, 3.5 - abs(w["head_x_off_mm"])))
    right_source = 1.0 if w["source_turned"] < 0.5 and w["source_swapped"] < 0.5 else 0.0
    right_dest = max(0.0, min(1.0, 1.0 - w["dest_turned_plates"] / d["replicates"]))
    d["dosed_share"] = fitted * centred * right_source * right_dest
    d["dispenses_logged"] = d["replicates"]


def check_s5(w, d, look):
    look("dispenses completed in the run log", d["dispenses_logged"], 4.0, 4.0)
    look("assay plate barcodes read", d["replicates"] - w["dest_turned_plates"], 3.5, 4.5)


def act_s6(w, d):
    gain = max(0.0, w["reagent_cassette_gain"])
    warm = max(0.0, min(100.0, w["enzyme_hold_c"] - 10.0))
    w["enzyme_well_rel"] = max(0.0, w["enzyme_activity"]) * gain * math.exp(-0.03 * warm)
    added = (d["enzyme_set_ul"] + d["substrate_set_ul"]) * gain
    w["well_ul"] = max(0.0, w["buffer_ul"]) + max(0.0, w["transferred_ul"]) + added
    nmol = max(0.0, w["substrate_stock_mM"]) * d["substrate_set_ul"] * gain
    w["substrate_well_mM"] = nmol / max(1.0, w["well_ul"])


def check_s6(w, d, look):
    look("enzyme reservoir chiller probe, C", w["enzyme_hold_c"], 1.0, 8.0)
    added = (d["enzyme_set_ul"] + d["substrate_set_ul"]) * max(0.0, w["reagent_cassette_gain"])
    look("reagent mass added to one plate, g", 96.0 * added * 0.001 + w["balance_zero_g"], 4.5, 5.1, stops=False)


def act_s7(w, d):
    w["incub_c"] = d["incub_set_c"] + w["incub_offset_c"]


def check_s7(w, d, look):
    look("incubator display, C", w["incub_c"] - w["incub_offset_c"], 29.0, 31.0)


def act_s8(w, d):
    w["incub_min"] = max(0.0, d["incub_set_min"] + w["pickup_late_min"])
    before = max(0.0, w["well_ul"])
    d["substrate_nmol"] = max(0.0, w["substrate_well_mM"]) * before
    gap = max(0.0, min(1.0, w["seal_gap_frac"]))
    lost = min(0.9, 0.4 * gap * w["incub_min"] / 30.0)
    w["well_ul"] = before * (1.0 - lost)
    mean_ul = max(1.0, 0.5 * (before + w["well_ul"]))
    d["exposure_uM"] = 1000.0 * d["drawn_mM"] * max(0.0, w["transferred_ul"]) / mean_ul
    w["stop_ul"] = d["stop_set_ul"] * max(0.0, w["stop_pump_gain"])
    stopped = max(0.0, min(1.0, w["stop_ul"] / 25.0))
    speed = 2.0 ** max(-10.0, min(5.0, (w["incub_c"] - 30.0) / 10.0))
    intact = max(0.0, min(1.0, 1.0 - (w["incub_c"] - 45.0) / 10.0))
    rate = 0.223 * max(0.0, w["enzyme_well_rel"]) * (100.0 / mean_ul) * speed * intact
    d["turnover"] = max(0.0, min(50.0, rate * w["incub_min"] / 30.0 * (2.0 - stopped)))


def check_s8(w, d, look):
    look("scheduler log of time in incubator, min", w["incub_min"], 28.0, 32.0)
    look("stop dispenser volume from pump step count, ul", d["stop_set_ul"], 49.0, 51.0, stops=False)


def act_s9(w, d):
    off = max(-200.0, min(200.0, w["wavelength_off_nm"])) / 40.0
    band = math.exp(-off * off)
    colour = max(0.0, min(1.0, w["stop_ul"] / 30.0))
    full = 18.0 * d["substrate_nmol"] / 330.0 * band * colour
    lamp = max(0.0, w["lamp_rel"])
    stray = max(0.0, w["stray_light_frac"])
    readings = []
    for converted in (1.0 - math.exp(-d["turnover"]), 0.0):
        true_od = max(0.0, min(20.0, 0.05 + full * converted))
        light = (lamp * 10.0 ** (-true_od) + stray) / max(1e-9, lamp + stray)
        readings.append(min(4.0, -math.log10(max(1e-6, light))) + w["reader_zero_od"])
    d["high_od"] = readings[0]
    d["low_od"] = readings[1]


def check_s9(w, d, look):
    look("reader lamp self-test, percent of reference", 100.0 * w["lamp_rel"], 60.0, 140.0)
    look("uninhibited control wells, OD at 405 nm", d["high_od"], 0.8, 1.5)
    look("no-enzyme control wells, OD at 405 nm", d["low_od"], 0.02, 0.12)
    look("well volume from near-infrared water pathlength, ul", w["well_ul"] + w["stop_ul"], 130.0, 170.0, stops=False)


def result(w, d, effect):
    window = d["high_od"] - d["low_od"]
    if not window > 0.05:
        return 0.0
    exposure = max(0.0, min(1e9, d["exposure_uM"]))
    blocked = effect * exposure / (exposure + 1.0)
    off = max(-200.0, min(200.0, w["wavelength_off_nm"])) / 40.0
    band = math.exp(-off * off)
    colour = max(0.0, min(1.0, w["stop_ul"] / 30.0))
    full = 18.0 * d["substrate_nmol"] / 330.0 * band * colour
    lamp = max(0.0, w["lamp_rel"])
    stray = max(0.0, w["stray_light_frac"])
    readings = []
    for inhibition in (blocked, 0.0):
        converted = 1.0 - math.exp(-d["turnover"] * (1.0 - inhibition))
        true_od = max(0.0, min(20.0, 0.05 + full * converted))
        light = (lamp * 10.0 ** (-true_od) + stray) / max(1e-9, lamp + stray)
        readings.append(min(4.0, -math.log10(max(1e-6, light))) + w["reader_zero_od"])
    share = d["dosed_share"]
    compound_od = share * readings[0] + (1.0 - share) * readings[1]
    return max(0.0, min(1.0, (d["high_od"] - compound_od) / window))


FLAT = 0.5
