NAME = "Hypoxia gas mixing station"
SUMMARY = "Nitrogen, carbon dioxide and air are blended by three mass flow controllers to 1 % O2 and 5 % CO2, humidified, and passed through a warm chamber holding cultured cells for 24 hours. The result is the fold induction of a hypoxia luciferase reporter in the chamber plate over a control plate kept in an ordinary incubator, after blank subtraction."
STEPS = [
    {"id": "s1", "does": "Open the nitrogen and CO2 cylinders and the house air, and set each line regulator to 2 bar"},
    {"id": "s2", "does": "Close the shutoff valves and zero the three mass flow controllers"},
    {"id": "s3", "does": "Calibrate the O2 cell on nitrogen and room air, and the infrared CO2 analyser on span gas"},
    {"id": "s4", "does": "Set the three flows and check the dry blend on the analysers"},
    {"id": "s5", "does": "Pass the blend through the heated water bottle and on to the chamber"},
    {"id": "s6", "does": "Seed the plates, put the treated plate in the chamber, close it and purge"},
    {"id": "s7", "does": "Hold the plate under flowing gas for 24 hours"},
    {"id": "s8", "does": "Take out and lyse the plates, add substrate and read luminescence"},
]

ROOM_O2 = 20.9
ROOM_CO2 = 0.04
CHAMBER_ML = 10000.0
N2_CYL_L = 50.0


def start():
    w = {
        "n2_cyl_bar": 150.0,
        "co2_cyl_kg": 8.0,
        "n2_supply_bar": 0.0,
        "co2_supply_bar": 0.0,
        "air_supply_bar": 0.0,
        "n2_gauge_off_bar": 0.0,
        "co2_gauge_off_bar": 0.0,
        "air_gauge_off_bar": 0.0,
        "n2_mfc_zero_sccm": 0.0,
        "co2_mfc_zero_sccm": 0.0,
        "air_mfc_zero_sccm": 0.0,
        "n2_mfc_gain": 1.0,
        "co2_mfc_gain": 1.0,
        "air_mfc_gain": 1.0,
        "n2_shutoff_leak_sccm": 0.0,
        "n2_cyl_o2_pct": 0.001,
        "room_kpa": 101.3,
        "o2_cell_mv_per_kpa": 0.5,
        "o2_cell_zero_mv": 0.05,
        "co2_ir_gain": 1.0,
        "span_gas_co2_pct": 5.0,
        "co2_cyl_purity": 0.999,
        "air_line_o2_pct": 20.9,
        "sample_line_air_frac": 0.0,
        "bath_c": 22.0,
        "bath_probe_off_c": 0.0,
        "bottle_ml": 0.0,
        "gas_train_leak_frac": 0.0,
        "rotameter_gain": 1.0,
        "chamber_c": 22.0,
        "chamber_probe_off_c": 0.0,
        "seal_leak_sccm": 2.0,
        "purge_min": 0.0,
        "chamber_o2_pct": 20.9,
        "chamber_co2_pct": 0.04,
        "cell_counter_gain": 1.0,
        "cells_treated_k": 0.0,
        "cells_control_k": 0.0,
        "medium_ml": 0.0,
        "medium_bicarb_mm": 24.0,
        "hold_h": 0.0,
        "chamber_rh_pct": 50.0,
        "rh_sensor_off_pct": 0.0,
        "reox_min": 0.0,
        "read_gap_min": 0.0,
        "reagent_ul": 0.0,
        "dispenser_off_ul": 0.0,
        "lumi_gain": 1.0,
        "lumi_background_rlu": 150.0,
    }
    d = {
        "supply_set_bar": 2.0,
        "n2_set_sccm": 902.2,
        "co2_set_sccm": 50.0,
        "air_set_sccm": 47.8,
        "n2_zero_sccm": 0.0,
        "co2_zero_sccm": 0.0,
        "air_zero_sccm": 0.0,
        "o2_mv_n2": 0.0,
        "o2_mv_air": 10.0,
        "span_label_pct": 5.0,
        "co2_factor": 1.0,
        "bath_set_c": 37.0,
        "bottle_fill_ml": 300.0,
        "chamber_set_c": 37.0,
        "purge_set_min": 60.0,
        "cells_set_k": 50.0,
        "medium_set_ml": 2.0,
        "hold_set_h": 24.0,
        "hypoxic_drive": 0.0,
        "viability": 0.0,
        "medium_ph": 7.4,
        "reox_plan_min": 3.0,
        "read_gap_plan_min": 5.0,
        "reagent_set_ul": 100.0,
        "blank_rlu": 0.0,
        "control_rlu": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["n2_cyl_bar", "co2_cyl_kg", "n2_supply_bar", "co2_supply_bar", "air_supply_bar",
           "n2_gauge_off_bar", "co2_gauge_off_bar", "air_gauge_off_bar"],
    "s2": ["n2_mfc_zero_sccm", "co2_mfc_zero_sccm", "air_mfc_zero_sccm",
           "n2_mfc_gain", "co2_mfc_gain", "air_mfc_gain", "n2_shutoff_leak_sccm"],
    "s3": ["n2_cyl_o2_pct", "room_kpa", "o2_cell_mv_per_kpa", "o2_cell_zero_mv",
           "co2_ir_gain", "span_gas_co2_pct"],
    "s4": ["co2_cyl_purity", "air_line_o2_pct", "sample_line_air_frac"],
    "s5": ["bath_c", "bath_probe_off_c", "bottle_ml", "gas_train_leak_frac", "rotameter_gain"],
    "s6": ["chamber_c", "chamber_probe_off_c", "seal_leak_sccm", "purge_min",
           "chamber_o2_pct", "chamber_co2_pct", "cell_counter_gain",
           "cells_treated_k", "cells_control_k", "medium_ml", "medium_bicarb_mm"],
    "s7": ["hold_h", "chamber_rh_pct", "rh_sensor_off_pct"],
    "s8": ["reox_min", "read_gap_min", "reagent_ul", "dispenser_off_ul",
           "lumi_gain", "lumi_background_rlu"],
}

TYPICAL = {
    "n2_cyl_bar": 5.0,
    "co2_cyl_kg": 0.5,
    "n2_supply_bar": 0.1,
    "co2_supply_bar": 0.1,
    "air_supply_bar": 0.1,
    "n2_gauge_off_bar": 0.05,
    "co2_gauge_off_bar": 0.05,
    "air_gauge_off_bar": 0.05,
    "n2_mfc_zero_sccm": 2.0,
    "co2_mfc_zero_sccm": 0.2,
    "air_mfc_zero_sccm": 0.2,
    "n2_mfc_gain": 0.01,
    "co2_mfc_gain": 0.01,
    "air_mfc_gain": 0.01,
    "n2_shutoff_leak_sccm": 1.0,
    "n2_cyl_o2_pct": 0.002,
    "room_kpa": 1.0,
    "o2_cell_mv_per_kpa": 0.01,
    "o2_cell_zero_mv": 0.01,
    "co2_ir_gain": 0.02,
    "span_gas_co2_pct": 0.05,
    "co2_cyl_purity": 0.001,
    "air_line_o2_pct": 0.1,
    "sample_line_air_frac": 0.002,
    "bath_c": 0.3,
    "bath_probe_off_c": 0.3,
    "bottle_ml": 15.0,
    "gas_train_leak_frac": 0.02,
    "rotameter_gain": 0.04,
    "chamber_c": 0.3,
    "chamber_probe_off_c": 0.2,
    "seal_leak_sccm": 2.0,
    "purge_min": 2.0,
    "chamber_o2_pct": 0.1,
    "chamber_co2_pct": 0.1,
    "cell_counter_gain": 0.08,
    "cells_treated_k": 3.0,
    "cells_control_k": 3.0,
    "medium_ml": 0.05,
    "medium_bicarb_mm": 1.0,
    "hold_h": 0.25,
    "chamber_rh_pct": 2.0,
    "rh_sensor_off_pct": 2.0,
    "reox_min": 1.0,
    "read_gap_min": 2.0,
    "reagent_ul": 2.0,
    "dispenser_off_ul": 2.0,
    "lumi_gain": 0.05,
    "lumi_background_rlu": 20.0,
}

DRIFTS = [
    "n2_cyl_bar", "co2_cyl_kg", "n2_supply_bar", "co2_supply_bar", "air_supply_bar",
    "n2_gauge_off_bar", "co2_gauge_off_bar", "air_gauge_off_bar",
    "n2_mfc_zero_sccm", "co2_mfc_zero_sccm", "air_mfc_zero_sccm",
    "n2_mfc_gain", "co2_mfc_gain", "air_mfc_gain", "n2_shutoff_leak_sccm",
    "room_kpa", "o2_cell_mv_per_kpa", "o2_cell_zero_mv", "co2_ir_gain",
    "air_line_o2_pct", "sample_line_air_frac",
    "bath_c", "bath_probe_off_c", "bottle_ml", "gas_train_leak_frac", "rotameter_gain",
    "chamber_c", "chamber_probe_off_c", "seal_leak_sccm",
    "chamber_o2_pct", "chamber_co2_pct", "medium_ml", "medium_bicarb_mm",
    "chamber_rh_pct", "rh_sensor_off_pct", "lumi_gain", "lumi_background_rlu",
]


def clip(x, lo, hi):
    return max(lo, min(hi, x))


def n2_line_bar(w):
    return max(0.0, min(w["n2_supply_bar"], w["n2_cyl_bar"]))


def co2_cyl_pressure(w):
    return 57.0 * clip(w["co2_cyl_kg"], 0.0, 1.0)


def co2_line_bar(w):
    return max(0.0, min(w["co2_supply_bar"], co2_cyl_pressure(w)))


def controlled_flow(set_sccm, stored_zero, zero, gain, bar, full_sccm):
    most = full_sccm * clip((bar - 0.2) / 0.8, 0.0, 1.0)
    if gain < 0.01:
        return most
    return clip((set_sccm + stored_zero - zero) / gain, 0.0, most)


def true_flows(w, d):
    n = controlled_flow(d["n2_set_sccm"], d["n2_zero_sccm"], w["n2_mfc_zero_sccm"],
                        w["n2_mfc_gain"], n2_line_bar(w), 2000.0)
    c = controlled_flow(d["co2_set_sccm"], d["co2_zero_sccm"], w["co2_mfc_zero_sccm"],
                        w["co2_mfc_gain"], co2_line_bar(w), 100.0)
    a = controlled_flow(d["air_set_sccm"], d["air_zero_sccm"], w["air_mfc_zero_sccm"],
                        w["air_mfc_gain"], max(0.0, w["air_supply_bar"]), 100.0)
    return n, c, a


def blend(w, n, c, a):
    total = n + c + a
    if total < 1e-6:
        return ROOM_O2, ROOM_CO2, 0.0
    o2 = (n * clip(w["n2_cyl_o2_pct"], 0.0, 100.0) + a * clip(w["air_line_o2_pct"], 0.0, 100.0)) / total
    co2 = 100.0 * c * clip(w["co2_cyl_purity"], 0.0, 1.0) / total
    return o2, co2, total


def flow_to_chamber(w, total):
    return total * (1.0 - clip(w["gas_train_leak_frac"], 0.0, 1.0))


def settled_chamber(w, n, c, a):
    o2, co2, total = blend(w, n, c, a)
    f = flow_to_chamber(w, total)
    leak = clip(w["seal_leak_sccm"], 0.0, 1e6)
    through = f + leak
    if through < 1e-6:
        return ROOM_O2, ROOM_CO2, 1e-6
    return (f * o2 + leak * ROOM_O2) / through, (f * co2 + leak * ROOM_CO2) / through, through


def o2_cell_mv(w, pct):
    return w["o2_cell_mv_per_kpa"] * pct / 100.0 * w["room_kpa"] + w["o2_cell_zero_mv"]


def co2_ir_signal(w, pct):
    return w["co2_ir_gain"] * pct / 100.0 * w["room_kpa"]


def o2_display(w, d, pct):
    s = clip(w["sample_line_air_frac"], 0.0, 1.0)
    mv = o2_cell_mv(w, (1.0 - s) * pct + s * ROOM_O2)
    span = d["o2_mv_air"] - d["o2_mv_n2"]
    if abs(span) < 1e-6:
        return 0.0
    return ROOM_O2 * (mv - d["o2_mv_n2"]) / span


def co2_display(w, d, pct):
    s = clip(w["sample_line_air_frac"], 0.0, 1.0)
    return co2_ir_signal(w, (1.0 - s) * pct + s * ROOM_CO2) * d["co2_factor"]


def vapour_kpa(temp_c):
    t = clip(temp_c, 0.0, 100.0)
    return 0.611 * math.exp(17.27 * t / (t + 237.3))


def bell(x, centre, width):
    z = clip((x - centre) / width, -20.0, 20.0)
    return math.exp(-z * z)


def act_s1(w, d):
    w["n2_supply_bar"] = d["supply_set_bar"] - w["n2_gauge_off_bar"]
    w["co2_supply_bar"] = d["supply_set_bar"] - w["co2_gauge_off_bar"]
    w["air_supply_bar"] = d["supply_set_bar"] - w["air_gauge_off_bar"]


def check_s1(w, d, look):
    look("nitrogen cylinder gauge, bar", max(0.0, w["n2_cyl_bar"]), 50.0, 210.0)
    look("CO2 cylinder gauge, bar", co2_cyl_pressure(w), 45.0, 70.0)
    look("nitrogen line gauge, bar", n2_line_bar(w) + w["n2_gauge_off_bar"], 1.7, 2.3)
    look("CO2 line gauge, bar", co2_line_bar(w) + w["co2_gauge_off_bar"], 1.7, 2.3)
    look("air line gauge, bar", max(0.0, w["air_supply_bar"]) + w["air_gauge_off_bar"], 1.7, 2.3)


def act_s2(w, d):
    d["n2_zero_sccm"] = w["n2_mfc_gain"] * w["n2_shutoff_leak_sccm"] + w["n2_mfc_zero_sccm"]
    d["co2_zero_sccm"] = w["co2_mfc_zero_sccm"]
    d["air_zero_sccm"] = w["air_mfc_zero_sccm"]


def check_s2(w, d, look):
    look("nitrogen controller display after zeroing, sccm",
         w["n2_mfc_gain"] * w["n2_shutoff_leak_sccm"] + w["n2_mfc_zero_sccm"] - d["n2_zero_sccm"], -2.0, 2.0)
    look("nitrogen zero correction stored, sccm", d["n2_zero_sccm"], -40.0, 40.0, stops=False)
    look("CO2 zero correction stored, sccm", d["co2_zero_sccm"], -2.0, 2.0, stops=False)
    look("air zero correction stored, sccm", d["air_zero_sccm"], -2.0, 2.0, stops=False)


def act_s3(w, d):
    d["o2_mv_n2"] = o2_cell_mv(w, w["n2_cyl_o2_pct"])
    d["o2_mv_air"] = o2_cell_mv(w, ROOM_O2)
    raw = co2_ir_signal(w, w["span_gas_co2_pct"])
    d["co2_factor"] = d["span_label_pct"] / raw if abs(raw) > 1e-6 else 0.0


def check_s3(w, d, look):
    look("O2 cell output in nitrogen, mV", d["o2_mv_n2"], -0.1, 0.3)
    look("O2 cell output in room air, mV", d["o2_mv_air"], 8.0, 13.0)
    look("CO2 analyser span factor", d["co2_factor"], 0.8, 1.2)


def act_s4(w, d):
    pass


def check_s4(w, d, look):
    n, c, a = true_flows(w, d)
    look("nitrogen controller display, sccm",
         n * w["n2_mfc_gain"] + w["n2_mfc_zero_sccm"] - d["n2_zero_sccm"], 893.0, 911.0)
    look("CO2 controller display, sccm",
         c * w["co2_mfc_gain"] + w["co2_mfc_zero_sccm"] - d["co2_zero_sccm"], 49.0, 51.0)
    look("air controller display, sccm",
         a * w["air_mfc_gain"] + w["air_mfc_zero_sccm"] - d["air_zero_sccm"], 46.8, 48.8)
    o2, co2, total = blend(w, n, c, a)
    look("O2 analyser on the dry blend, %", o2_display(w, d, o2), 0.8, 1.2)
    look("CO2 analyser on the dry blend, %", co2_display(w, d, co2), 4.7, 5.3)


def act_s5(w, d):
    w["bath_c"] = d["bath_set_c"] - w["bath_probe_off_c"]
    w["bottle_ml"] = d["bottle_fill_ml"]


def check_s5(w, d, look):
    n, c, a = true_flows(w, d)
    look("water bath display, C", w["bath_c"] + w["bath_probe_off_c"], 36.0, 38.0)
    look("water level on the bottle scale, ml", max(0.0, w["bottle_ml"]), 250.0, 350.0)
    look("rotameter at the chamber inlet, sccm",
         flow_to_chamber(w, n + c + a) * w["rotameter_gain"], 850.0, 1150.0)


def act_s6(w, d):
    cells = d["cells_set_k"] * w["cell_counter_gain"]
    w["cells_treated_k"] = cells
    w["cells_control_k"] = cells
    w["medium_ml"] = d["medium_set_ml"]
    w["chamber_c"] = d["chamber_set_c"] - w["chamber_probe_off_c"]
    w["purge_min"] = d["purge_set_min"]
    n, c, a = true_flows(w, d)
    o2, co2, through = settled_chamber(w, n, c, a)
    left = math.exp(-clip(through * max(0.0, w["purge_min"]) / CHAMBER_ML, 0.0, 500.0))
    w["chamber_o2_pct"] = o2 + (ROOM_O2 - o2) * left
    w["chamber_co2_pct"] = co2 + (ROOM_CO2 - co2) * left


def check_s6(w, d, look):
    look("purge timer, min", w["purge_min"], 55.0, 75.0)
    look("chamber temperature display, C", w["chamber_c"] + w["chamber_probe_off_c"], 36.5, 37.5)
    look("O2 analyser on the chamber outlet, %", o2_display(w, d, w["chamber_o2_pct"]), 0.7, 1.5)
    look("CO2 analyser on the chamber outlet, %", co2_display(w, d, w["chamber_co2_pct"]), 4.6, 5.4)
    look("cover of the treated plate judged by microscope, %",
         clip(w["cells_treated_k"], 0.0, 100.0), 30.0, 75.0, stops=False)


def act_s7(w, d):
    w["hold_h"] = d["hold_set_h"]
    hours = clip(w["hold_h"], 0.0, 10000.0)
    minutes = hours * 60.0
    n, c, a = true_flows(w, d)

    n2_need = n * minutes / 1000.0
    n2_have = max(0.0, w["n2_cyl_bar"]) * N2_CYL_L
    n2_part = min(1.0, n2_have / n2_need) if n2_need > 1e-9 else 1.0
    co2_need = c * minutes / 1e6 * 1.84
    co2_have = max(0.0, w["co2_cyl_kg"])
    co2_part = min(1.0, co2_have / co2_need) if co2_need > 1e-12 else 1.0

    o2_on, co2_on, through = settled_chamber(w, n, c, a)
    o2_no_n2 = settled_chamber(w, 0.0, c, a)[0]
    co2_no_co2 = settled_chamber(w, n, 0.0, a)[1]
    o2_mean = n2_part * o2_on + (1.0 - n2_part) * o2_no_n2
    co2_mean = co2_part * co2_on + (1.0 - co2_part) * co2_no_co2

    turns = clip(through * minutes / CHAMBER_ML, 1e-9, 1e9)
    left = math.exp(-min(turns, 500.0))
    early = (1.0 - left) / turns if turns > 1e-6 else 1.0
    o2_mean = clip(o2_mean + (w["chamber_o2_pct"] - o2_on) * early, 0.0, 100.0)
    co2_mean = clip(co2_mean + (w["chamber_co2_pct"] - co2_on) * early, 0.0, 100.0)
    o2_end = o2_on if n2_part >= 1.0 else o2_no_n2
    co2_end = co2_on if co2_part >= 1.0 else co2_no_co2
    w["chamber_o2_pct"] = o2_end + (w["chamber_o2_pct"] - o2_end) * left
    w["chamber_co2_pct"] = co2_end + (w["chamber_co2_pct"] - co2_end) * left

    w["n2_cyl_bar"] = max(0.0, n2_have - n2_need) / N2_CYL_L
    w["co2_cyl_kg"] = max(0.0, co2_have - co2_need)

    wet_flow = flow_to_chamber(w, n + c + a)
    water_need = wet_flow * minutes / 1000.0 * 0.044 * vapour_kpa(w["bath_c"]) / vapour_kpa(37.0)
    water_have = max(0.0, w["bottle_ml"])
    wet_part = min(1.0, water_have / water_need) if water_need > 1e-9 else 0.0
    w["bottle_ml"] = max(0.0, water_have - water_need)
    w["chamber_rh_pct"] = clip(95.0 * wet_part * vapour_kpa(w["bath_c"]) / vapour_kpa(w["chamber_c"]), 0.0, 100.0)

    pco2 = co2_mean / 100.0 * max(1.0, w["room_kpa"] * 7.5 - 47.0)
    ratio = clip(max(0.0, w["medium_bicarb_mm"]) / max(0.001, 0.0307 * pco2), 1e-4, 1e5)
    d["medium_ph"] = clip(6.1 + math.log10(ratio), 4.0, 10.0)

    medium = w["medium_ml"]
    remaining = medium - (1.0 - w["chamber_rh_pct"] / 100.0) * hours / 24.0
    if medium > 0.05 and remaining > 0.05:
        water_ok = bell(medium / remaining, 1.0, 0.3)
    else:
        water_ok = 0.0
    oxygen_ok = clip(0.3 + 7.0 * o2_mean, 0.0, 1.0)
    d["viability"] = bell(w["chamber_c"], 37.0, 3.0) * bell(d["medium_ph"], 7.4, 0.5) * water_ok * oxygen_ok
    d["hypoxic_drive"] = (1.0 - math.exp(-hours / 6.0)) / (1.0 + (o2_mean / 3.0) ** 3)


def check_s7(w, d, look):
    look("hold timer, h", w["hold_h"], 23.0, 25.0)
    look("O2 analyser on the chamber outlet at the end of the hold, %",
         o2_display(w, d, w["chamber_o2_pct"]), 0.7, 1.5)
    look("CO2 analyser on the chamber outlet at the end of the hold, %",
         co2_display(w, d, w["chamber_co2_pct"]), 4.6, 5.4)
    look("chamber temperature display, C", w["chamber_c"] + w["chamber_probe_off_c"], 36.5, 37.5)
    look("chamber humidity sensor, %RH",
         clip(w["chamber_rh_pct"] + w["rh_sensor_off_pct"], 0.0, 100.0), 85.0, 100.0, stops=False)
    look("medium pH judged from phenol red", clip(d["medium_ph"], 6.6, 8.2), 7.0, 7.8, stops=False)
    look("nitrogen cylinder gauge after the hold, bar", max(0.0, w["n2_cyl_bar"]), 10.0, 210.0, stops=False)


def act_s8(w, d):
    w["reox_min"] = d["reox_plan_min"]
    w["read_gap_min"] = d["read_gap_plan_min"]
    w["reagent_ul"] = d["reagent_set_ul"] + w["dispenser_off_ul"]
    light = max(0.0, w["lumi_gain"]) * clip(w["reagent_ul"] / 100.0, 0.0, 1.0)
    d["blank_rlu"] = w["lumi_background_rlu"]
    d["control_rlu"] = light * max(0.0, w["cells_control_k"]) * 1000.0 + w["lumi_background_rlu"]


def check_s8(w, d, look):
    look("blank wells, RLU", d["blank_rlu"], 0.0, 500.0)
    look("control plate wells, RLU", d["control_rlu"], 25000.0, 100000.0)
    look("bench timer from chamber to lysis, min", w["reox_min"], 0.0, 10.0, stops=False)


def result(w, d, effect):
    light = max(0.0, w["lumi_gain"]) * clip(w["reagent_ul"] / 100.0, 0.0, 1.0)
    glow_left = math.exp(-clip(w["read_gap_min"], 0.0, 10000.0) * 0.693 / 180.0)
    reporter_left = math.exp(-clip(w["reox_min"], 0.0, 10000.0) * 0.693 / 150.0)
    per_cell = 1.0 + 4.0 * effect * d["hypoxic_drive"] * reporter_left
    treated = light * max(0.0, w["cells_treated_k"]) * 1000.0 * d["viability"] * per_cell * glow_left
    treated_rlu = treated + w["lumi_background_rlu"]
    return (treated_rlu - d["blank_rlu"]) / max(1.0, d["control_rlu"] - d["blank_rlu"])


FLAT = 2.0
