NAME = "LN2 dewar fill and cryovial transfer"
SUMMARY = "A storage dewar is filled with liquid nitrogen from a pressurised supply cylinder, and cryovials of cells frozen with or without a test cryoprotectant additive are carried from a controlled-rate freezer into it. After three days in storage the vials are thawed, diluted and counted with trypan blue. The result is the viable recovery, as a percentage of the cells nominally frozen."
STEPS = [
    {"id": "s1", "does": "Put the empty dewar on the floor scale, tare it, try a 20 kg check weight and read the room oxygen monitor"},
    {"id": "s2", "does": "Fill the dewar from the supply cylinder through the transfer hose until the scale shows the set mass"},
    {"id": "s3", "does": "Lower the vial rack into the dewar, let it cool, and check the level and the rack thermocouple"},
    {"id": "s4", "does": "Finish the controlled-rate freeze and carry the cryovials through room air into the cold rack"},
    {"id": "s5", "does": "Close the lid and store the vials for 72 hours with the thermocouple logged"},
    {"id": "s6", "does": "Retrieve the vials and thaw them in the 37 C water bath"},
    {"id": "s7", "does": "Dilute the thawed cells slowly into 9 ml of medium and read the tube volume"},
    {"id": "s8", "does": "Mix a sample with trypan blue, load the slide and read viable recovery on the cell counter"},
]

def start():
    w = {
        "dewar_empty_kg": 22.0,
        "scale_zero_kg": 0.0,
        "scale_gain": 1.0,
        "room_o2_pct": 20.9,
        "o2_cell_gain": 1.0,
        "ln2_kg": 0.0,
        "hose_pull_kg": 0.0,
        "hose_flash_frac": 0.12,
        "supply_bar": 1.5,
        "supply_gauge_off_bar": 0.0,
        "supply_kg": 90.0,
        "vent_m3_h": 360.0,
        "rack_kg": 3.0,
        "rack_start_c": 20.0,
        "rack_soak_min": 20.0,
        "rack_temp_c": 20.0,
        "tc_offset_c": 0.0,
        "tc_cold_junction_off_c": 0.0,
        "dipstick_off_cm": 0.0,
        "cells_m": 5.0,
        "cool_rate_off_c_min": 0.0,
        "freezer_offset_c": 0.0,
        "vial_temp_c": 20.0,
        "transfer_s": 20.0,
        "air_temp_c": 22.0,
        "cap_leak_frac": 0.0,
        "hold_h": 72.0,
        "boiloff_kg_h": 0.01,
        "lid_loss_mult": 1.0,
        "retrieve_s": 15.0,
        "bath_c": 20.0,
        "bath_offset_c": 0.0,
        "thermometer_off_c": 0.0,
        "thaw_s": 80.0,
        "vial_ml": 1.0,
        "medium_ml": 0.0,
        "medium_pipette_err_frac": 0.0,
        "tube_read_off_ml": 0.0,
        "dmso_contact_min": 3.0,
        "add_s": 60.0,
        "sample_ul": 0.0,
        "dye_ul": 0.0,
        "small_pipette_err_frac": 0.0,
        "chamber_depth_um": 100.0,
        "focus_off_um": 0.0,
        "stain_wait_min": 2.0,
        "settled_frac": 0.0,
    }
    d = {
        "tare_kg": 0.0,
        "check_weight_kg": 20.0,
        "set_fill_kg": 24.0,
        "max_fill_min": 40.0,
        "fill_min": 0.0,
        "o2_alarm_pct": 19.5,
        "room_m3": 60.0,
        "dewar_capacity_kg": 37.9,
        "supply_full_kg": 160.0,
        "cm_per_kg": 1.126,
        "rack_top_cm": 18.0,
        "rack_nominal_kg": 3.0,
        "set_cool_rate_c_min": 1.0,
        "set_freezer_end_c": -90.0,
        "freezer_display_c": 20.0,
        "freeze_surv": 1.0,
        "logged_peak_c": -196.0,
        "hold_surv": 1.0,
        "set_bath_c": 37.0,
        "thaw_surv": 1.0,
        "set_medium_ml": 9.0,
        "tube_read_ml": 0.0,
        "wash_surv": 1.0,
        "set_sample_ul": 10.0,
        "set_dye_ul": 10.0,
        "dilution_factor": 2.0,
        "nominal_depth_um": 100.0,
        "nominal_cells_m": 5.0,
    }
    return w, d

OWNS = {
    "s1": ["dewar_empty_kg", "scale_zero_kg", "scale_gain", "room_o2_pct", "o2_cell_gain"],
    "s2": ["ln2_kg", "hose_pull_kg", "hose_flash_frac", "supply_bar", "supply_gauge_off_bar", "supply_kg", "vent_m3_h"],
    "s3": ["rack_kg", "rack_start_c", "rack_soak_min", "rack_temp_c", "tc_offset_c", "tc_cold_junction_off_c", "dipstick_off_cm"],
    "s4": ["cells_m", "cool_rate_off_c_min", "freezer_offset_c", "vial_temp_c", "transfer_s", "air_temp_c", "cap_leak_frac"],
    "s5": ["hold_h", "boiloff_kg_h", "lid_loss_mult"],
    "s6": ["retrieve_s", "bath_c", "bath_offset_c", "thermometer_off_c", "thaw_s"],
    "s7": ["vial_ml", "medium_ml", "medium_pipette_err_frac", "tube_read_off_ml", "dmso_contact_min", "add_s"],
    "s8": ["sample_ul", "dye_ul", "small_pipette_err_frac", "chamber_depth_um", "focus_off_um", "stain_wait_min", "settled_frac"],
}

TYPICAL = {
    "dewar_empty_kg": 0.2,
    "scale_zero_kg": 0.05,
    "scale_gain": 0.002,
    "room_o2_pct": 0.1,
    "o2_cell_gain": 0.01,
    "ln2_kg": 0.5,
    "hose_pull_kg": 0.3,
    "hose_flash_frac": 0.03,
    "supply_bar": 0.1,
    "supply_gauge_off_bar": 0.05,
    "supply_kg": 8.0,
    "vent_m3_h": 40.0,
    "rack_kg": 0.1,
    "rack_start_c": 2.0,
    "rack_soak_min": 2.0,
    "rack_temp_c": 2.0,
    "tc_offset_c": 1.0,
    "tc_cold_junction_off_c": 0.5,
    "dipstick_off_cm": 0.7,
    "cells_m": 0.25,
    "cool_rate_off_c_min": 0.1,
    "freezer_offset_c": 1.0,
    "vial_temp_c": 2.0,
    "transfer_s": 5.0,
    "air_temp_c": 1.5,
    "cap_leak_frac": 0.01,
    "hold_h": 2.0,
    "boiloff_kg_h": 0.002,
    "lid_loss_mult": 0.1,
    "retrieve_s": 5.0,
    "bath_c": 0.3,
    "bath_offset_c": 0.3,
    "thermometer_off_c": 0.2,
    "thaw_s": 8.0,
    "vial_ml": 0.03,
    "medium_ml": 0.1,
    "medium_pipette_err_frac": 0.01,
    "tube_read_off_ml": 0.15,
    "dmso_contact_min": 1.0,
    "add_s": 10.0,
    "sample_ul": 0.2,
    "dye_ul": 0.2,
    "small_pipette_err_frac": 0.02,
    "chamber_depth_um": 2.0,
    "focus_off_um": 2.0,
    "stain_wait_min": 0.5,
    "settled_frac": 0.03,
}

DRIFTS = [
    "scale_zero_kg", "scale_gain", "room_o2_pct", "o2_cell_gain",
    "ln2_kg", "supply_bar", "supply_gauge_off_bar", "supply_kg", "vent_m3_h",
    "rack_temp_c", "tc_offset_c", "tc_cold_junction_off_c",
    "vial_temp_c", "air_temp_c", "boiloff_kg_h", "lid_loss_mult",
    "bath_c", "bath_offset_c", "thermometer_off_c",
]

def act_s1(w, d):
    d["tare_kg"] = w["scale_gain"] * w["dewar_empty_kg"] + w["scale_zero_kg"]

def check_s1(w, d, look):
    look("empty dewar on the floor scale before tare, kg", d["tare_kg"], 21.0, 23.5)
    loaded = w["scale_gain"] * (w["dewar_empty_kg"] + d["check_weight_kg"]) + w["scale_zero_kg"]
    look("20 kg check weight on the tared scale, kg", loaded - d["tare_kg"], 19.8, 20.2)
    look("room oxygen monitor, %", w["room_o2_pct"] * w["o2_cell_gain"], 19.5, 23.5)

def act_s2(w, d):
    gain = max(0.01, w["scale_gain"])
    target = (d["set_fill_kg"] + d["tare_kg"] - w["scale_zero_kg"] - w["hose_pull_kg"]) / gain - w["dewar_empty_kg"]
    target = min(d["dewar_capacity_kg"], max(0.0, target))
    flash = w["hose_flash_frac"] + 0.04 * max(0.0, w["supply_bar"] - 1.5)
    flash = min(0.99, max(0.0, flash))
    flow = 1.4 * math.sqrt(max(0.0, w["supply_bar"]) / 1.5) * (1.0 - flash)
    filled = min(target, flow * d["max_fill_min"], max(0.0, w["supply_kg"]) * (1.0 - flash))
    minutes = min(d["max_fill_min"], filled / max(1e-6, flow))
    gas_m3 = filled / (1.0 - flash) * flash / 1.165
    air_m3 = d["room_m3"] + max(0.0, w["vent_m3_h"]) * minutes / 60.0
    drop = max(0.0, w["room_o2_pct"]) * (1.0 - math.exp(-gas_m3 / air_m3))
    margin = w["room_o2_pct"] * w["o2_cell_gain"] - d["o2_alarm_pct"]
    done = min(1.0, max(0.0, margin / max(1e-6, drop * w["o2_cell_gain"])))
    w["ln2_kg"] = filled * done
    w["room_o2_pct"] = w["room_o2_pct"] - drop * done
    w["supply_kg"] = w["supply_kg"] - filled * done / (1.0 - flash)
    d["fill_min"] = minutes * done

def check_s2(w, d, look):
    look("supply cylinder pressure gauge, bar", w["supply_bar"] + w["supply_gauge_off_bar"], 1.0, 2.2)
    look("supply cylinder float gauge, % full", 100.0 * w["supply_kg"] / d["supply_full_kg"], 10.0, 100.0)
    look("fill time on the wall clock, min", d["fill_min"], 10.0, 35.0, stops=False)
    net = w["scale_gain"] * (w["dewar_empty_kg"] + w["ln2_kg"]) + w["scale_zero_kg"] - d["tare_kg"]
    look("net nitrogen on the scale with the hose off, kg", net, 22.0, 26.0)
    look("room oxygen monitor after the fill, %", w["room_o2_pct"] * w["o2_cell_gain"], 19.5, 23.5)

def act_s3(w, d):
    boiled = 0.85 * max(0.0, w["rack_kg"]) * max(0.0, w["rack_start_c"] + 196.0) / 216.0
    w["ln2_kg"] = max(0.0, w["ln2_kg"] - boiled)
    depth = w["ln2_kg"] * d["cm_per_kg"]
    settled = 20.0 if w["ln2_kg"] <= 0.0 else min(20.0, -196.0 + 3.0 * max(0.0, d["rack_top_cm"] - depth))
    w["rack_temp_c"] = settled + (w["rack_start_c"] - settled) * math.exp(-max(0.0, w["rack_soak_min"]) / 3.0)

def check_s3(w, d, look):
    look("frost line on the dipstick, cm", w["ln2_kg"] * d["cm_per_kg"] + w["dipstick_off_cm"], 20.0, 30.0)
    look("rack type T thermocouple, C", w["rack_temp_c"] + w["tc_offset_c"] + 2.5 * w["tc_cold_junction_off_c"], -205.0, -180.0)
    look("room oxygen monitor by the dewar, %", w["room_o2_pct"] * w["o2_cell_gain"], 19.5, 23.5)

def act_s4(w, d):
    rate = max(0.001, d["set_cool_rate_c_min"] + w["cool_rate_off_c_min"])
    miss = math.log(rate) / 1.2
    start_c = d["set_freezer_end_c"] + w["freezer_offset_c"]
    d["freezer_display_c"] = start_c - w["freezer_offset_c"]
    warmed = w["air_temp_c"] - (w["air_temp_c"] - start_c) * math.exp(-max(0.0, w["transfer_s"]) / 250.0)
    peak = max(start_c, warmed)
    harm = 0.5 * (1.0 + math.tanh((peak + 50.0) / 10.0))
    d["freeze_surv"] = math.exp(-miss * miss) * (1.0 - harm)
    w["vial_temp_c"] = w["rack_temp_c"]

def check_s4(w, d, look):
    look("controlled-rate freezer display at the end of the run, C", d["freezer_display_c"], -95.0, -85.0)
    look("transfer time on the bench timer, s", w["transfer_s"], 0.0, 40.0)
    look("rack thermocouple after loading, C", w["rack_temp_c"] + w["tc_offset_c"] + 2.5 * w["tc_cold_junction_off_c"], -205.0, -170.0)

def act_s5(w, d):
    hours = max(0.0, w["hold_h"])
    loss = max(1e-9, w["boiloff_kg_h"] * max(0.0, w["lid_loss_mult"]))
    before = max(0.0, w["ln2_kg"])
    dry_h = max(0.0, hours - before / loss)
    w["ln2_kg"] = max(0.0, before - loss * hours)
    depth = w["ln2_kg"] * d["cm_per_kg"]
    end_c = -196.0 + 3.0 * max(0.0, d["rack_top_cm"] - depth)
    end_c = end_c + (20.0 - end_c) * (1.0 - math.exp(-dry_h / 12.0))
    rack_peak = max(w["rack_temp_c"], end_c)
    vial_peak = max(w["vial_temp_c"], rack_peak)
    d["logged_peak_c"] = rack_peak + w["tc_offset_c"] + 2.5 * w["tc_cold_junction_off_c"]
    d["hold_surv"] = 1.0 - 0.5 * (1.0 + math.tanh((vial_peak + 85.0) / 16.0))
    w["rack_temp_c"] = end_c
    w["vial_temp_c"] = end_c

def check_s5(w, d, look):
    look("storage time from the log sheet, h", w["hold_h"], 66.0, 80.0, stops=False)
    look("warmest logged rack temperature, C", d["logged_peak_c"], -205.0, -150.0)
    gross = w["scale_gain"] * (w["dewar_empty_kg"] + w["ln2_kg"] + w["rack_kg"]) + w["scale_zero_kg"]
    look("nitrogen left by the scale, less the rack, kg", gross - d["tare_kg"] - d["rack_nominal_kg"], 16.0, 26.0)

def act_s6(w, d):
    w["bath_c"] = d["set_bath_c"] + w["bath_offset_c"]
    warmed = w["air_temp_c"] - (w["air_temp_c"] - w["vial_temp_c"]) * math.exp(-max(0.0, w["retrieve_s"]) / 250.0)
    peak = max(w["vial_temp_c"], warmed)
    carry_harm = 0.5 * (1.0 + math.tanh((peak + 50.0) / 10.0))
    need_s = 75.0 * 37.0 / max(1.0, w["bath_c"])
    slow_harm = 0.5 * (1.0 + math.tanh((need_s - 200.0) / 50.0))
    heat_harm = 0.5 * (1.0 + math.tanh((w["bath_c"] - 46.0) / 3.0))
    melted = min(1.0, max(0.0, w["thaw_s"]) / need_s)
    d["thaw_surv"] = (1.0 - carry_harm) * (1.0 - slow_harm) * (1.0 - heat_harm) * (0.5 + 0.5 * melted)

def check_s6(w, d, look):
    look("water bath display, C", w["bath_c"] - w["bath_offset_c"], 36.0, 38.0)
    look("glass thermometer in the bath, C", w["bath_c"] + w["thermometer_off_c"], 35.5, 38.5)
    look("thaw time on the bench timer, s", w["thaw_s"], 60.0, 120.0, stops=False)

def act_s7(w, d):
    w["medium_ml"] = max(0.0, d["set_medium_ml"] * (1.0 + w["medium_pipette_err_frac"]))
    d["tube_read_ml"] = max(0.0, w["vial_ml"] + w["medium_ml"] + w["tube_read_off_ml"])
    toxic = math.exp(-max(0.0, w["dmso_contact_min"]) / 120.0)
    shock = 0.5 * math.exp(-max(0.0, w["add_s"]) / 10.0)
    d["wash_surv"] = toxic * (1.0 - shock)

def check_s7(w, d, look):
    look("tube volume against the graduations, ml", d["tube_read_ml"], 9.0, 11.0)
    look("time from thaw to dilution, min", w["dmso_contact_min"], 0.0, 10.0, stops=False)

def act_s8(w, d):
    w["sample_ul"] = max(0.0, d["set_sample_ul"] * (1.0 + w["small_pipette_err_frac"]))
    w["dye_ul"] = max(0.0, d["set_dye_ul"] * (1.0 + w["small_pipette_err_frac"]))

def check_s8(w, d, look):
    volume = max(0.01, w["vial_ml"] + w["medium_ml"])
    intact = max(0.0, w["cells_m"]) * (1.0 - min(1.0, max(0.0, w["cap_leak_frac"])))
    suspended = intact / volume * (1.0 - min(1.0, max(0.0, w["settled_frac"])))
    sample = max(0.0, w["sample_ul"])
    share = sample / max(1e-6, sample + max(0.0, w["dye_ul"]))
    blur = w["focus_off_um"] / 15.0
    seen = suspended * share * max(0.0, w["chamber_depth_um"]) / d["nominal_depth_um"] * math.exp(-blur * blur)
    look("total cell count on the counter, million per ml", seen * d["dilution_factor"], 0.3, 0.7)
    look("time in trypan blue before reading, min", w["stain_wait_min"], 0.5, 5.0, stops=False)

def result(w, d, effect):
    volume = max(0.01, w["vial_ml"] + w["medium_ml"])
    intact = max(0.0, w["cells_m"]) * (1.0 - min(1.0, max(0.0, w["cap_leak_frac"])))
    survival = (0.35 + 0.47 * effect) * d["freeze_surv"] * d["hold_surv"] * d["thaw_surv"] * d["wash_surv"]
    live = intact * survival / volume * (1.0 - min(1.0, max(0.0, w["settled_frac"])))
    live = live * math.exp(-max(0.0, w["stain_wait_min"] - 5.0) / 30.0)
    sample = max(0.0, w["sample_ul"])
    share = sample / max(1e-6, sample + max(0.0, w["dye_ul"]))
    blur = w["focus_off_um"] / 15.0
    seen = live * share * max(0.0, w["chamber_depth_um"]) / d["nominal_depth_um"] * math.exp(-blur * blur)
    return 100.0 * seen * d["dilution_factor"] * d["tube_read_ml"] / d["nominal_cells_m"]

FLAT = 55.0
