NAME = "Peristaltic pump media exchange on perfused cell chambers"
SUMMARY = "A two-channel peristaltic pump replaces the plain medium over reporter cells with treatment medium in one chamber and vehicle medium in the other, then feeds both slowly for 24 hours in an incubator. The cells are lysed and a fluorescent reporter assay is read on a plate reader. The result is the blank-subtracted signal of the treated chamber divided by that of the vehicle chamber."
STEPS = [
    {"id": "s1", "does": "Make up 100 ml of treatment medium from the compound stock, with matching vehicle medium, and check the pH"},
    {"id": "s2", "does": "Clamp the tubing in the pump head and calibrate ml per revolution by weighing a timed collection of water"},
    {"id": "s3", "does": "Assemble the flow chambers, prime the lines with plain medium and clear bubbles"},
    {"id": "s4", "does": "Seed the cells in both chambers and let them attach in the incubator at 37 C and 5 percent CO2"},
    {"id": "s5", "does": "Turn the selector valve to the treatment bottle and pump 10 ml through the chamber to exchange the medium"},
    {"id": "s6", "does": "Drop the pump to the 2 ml per hour maintenance flow and start the 24 hour hold"},
    {"id": "s7", "does": "Stop the pump at the end of the hold, weigh the waste and inspect the cells"},
    {"id": "s8", "does": "Lyse the cells, transfer lysate to a plate and add the reporter substrate"},
    {"id": "s9", "does": "Read fluorescence on the plate reader and calculate treated over vehicle signal"},
]


def start():
    w = {
        "stock_mM": 10.0,
        "pipette_off_frac": 0.0,
        "cylinder_off_ml": 0.0,
        "medium_ml": 0.0,
        "bottle_uM": 0.0,
        "medium_ph": 7.4,
        "ph_meter_off": 0.0,
        "tube_ml_per_rev": 0.1,
        "occlusion_frac": 0.97,
        "pump_speed_gain": 1.0,
        "balance_gain": 1.0,
        "line_air_ml": 0.5,
        "line_dead_ml": 0.0,
        "chamber_ml": 0.0,
        "leak_frac": 0.0,
        "cells_treated_k": 0.0,
        "cells_control_k": 0.0,
        "viability_frac": 0.95,
        "incubator_c": 22.0,
        "temp_sensor_off_c": 0.0,
        "co2_pct": 0.04,
        "co2_sensor_off_pct": 0.0,
        "valve_to_treatment_frac": 0.0,
        "sorption_frac": 0.05,
        "mixing_frac": 0.9,
        "exchanged_ml": 0.0,
        "chamber_uM": 0.0,
        "low_speed_slip_frac": 0.02,
        "kink_frac": 0.0,
        "hold_flow_ml_h": 0.0,
        "hold_h": 24.0,
        "pump_stopped_h": 0.0,
        "compound_loss_per_h": 0.02,
        "cells_lost_treated_frac": 0.03,
        "lysate_treated_ul": 0.0,
        "lysate_control_ul": 0.0,
        "substrate_activity": 1.0,
        "reaction_min": 0.0,
        "reader_gain": 1.0,
        "background_rfu": 60.0,
        "crosstalk_frac": 0.005,
    }
    d = {
        "stock_ul": 100.0,
        "medium_set_ml": 100.0,
        "cal_rpm": 20.0,
        "cal_min": 5.0,
        "cal_g": 0.0,
        "ml_per_rev": 0.1,
        "gasket_chamber_ml": 2.0,
        "line_cm": 100.0,
        "line_ml_per_cm": 0.015,
        "seed_k": 200.0,
        "set_c": 37.0,
        "set_co2_pct": 5.0,
        "valve_set": 1.0,
        "exchange_ml_min": 1.0,
        "exchange_min": 10.0,
        "exchange_rpm": 0.0,
        "hold_set_ml_h": 2.0,
        "hold_rpm": 0.0,
        "hold_delivered_ml": 0.0,
        "hold_response": 0.0,
        "live_treated_k": 0.0,
        "live_control_k": 0.0,
        "lysate_set_ul": 100.0,
        "reaction_set_min": 10.0,
    }
    return w, d


OWNS = {
    "s1": ["stock_mM", "pipette_off_frac", "cylinder_off_ml", "medium_ml", "bottle_uM", "medium_ph", "ph_meter_off"],
    "s2": ["tube_ml_per_rev", "occlusion_frac", "pump_speed_gain", "balance_gain"],
    "s3": ["line_air_ml", "line_dead_ml", "chamber_ml", "leak_frac"],
    "s4": ["cells_treated_k", "cells_control_k", "viability_frac", "incubator_c", "temp_sensor_off_c", "co2_pct", "co2_sensor_off_pct"],
    "s5": ["valve_to_treatment_frac", "sorption_frac", "mixing_frac", "exchanged_ml", "chamber_uM"],
    "s6": ["low_speed_slip_frac", "kink_frac", "hold_flow_ml_h"],
    "s7": ["hold_h", "pump_stopped_h", "compound_loss_per_h", "cells_lost_treated_frac"],
    "s8": ["lysate_treated_ul", "lysate_control_ul", "substrate_activity", "reaction_min"],
    "s9": ["reader_gain", "background_rfu", "crosstalk_frac"],
}

TYPICAL = {
    "stock_mM": 0.3,
    "pipette_off_frac": 0.02,
    "cylinder_off_ml": 1.0,
    "medium_ml": 1.0,
    "bottle_uM": 0.3,
    "medium_ph": 0.04,
    "ph_meter_off": 0.03,
    "tube_ml_per_rev": 0.003,
    "occlusion_frac": 0.02,
    "pump_speed_gain": 0.005,
    "balance_gain": 0.0005,
    "line_air_ml": 0.01,
    "line_dead_ml": 0.1,
    "chamber_ml": 0.05,
    "leak_frac": 0.005,
    "cells_treated_k": 8.0,
    "cells_control_k": 8.0,
    "viability_frac": 0.02,
    "incubator_c": 0.2,
    "temp_sensor_off_c": 0.2,
    "co2_pct": 0.1,
    "co2_sensor_off_pct": 0.15,
    "valve_to_treatment_frac": 0.01,
    "sorption_frac": 0.02,
    "mixing_frac": 0.04,
    "exchanged_ml": 0.3,
    "chamber_uM": 0.3,
    "low_speed_slip_frac": 0.01,
    "kink_frac": 0.01,
    "hold_flow_ml_h": 0.06,
    "hold_h": 0.25,
    "pump_stopped_h": 0.1,
    "compound_loss_per_h": 0.005,
    "cells_lost_treated_frac": 0.02,
    "lysate_treated_ul": 2.0,
    "lysate_control_ul": 2.0,
    "substrate_activity": 0.04,
    "reaction_min": 0.3,
    "reader_gain": 0.03,
    "background_rfu": 8.0,
    "crosstalk_frac": 0.002,
}

DRIFTS = [
    "bottle_uM",
    "medium_ph",
    "ph_meter_off",
    "tube_ml_per_rev",
    "occlusion_frac",
    "pump_speed_gain",
    "balance_gain",
    "line_air_ml",
    "leak_frac",
    "viability_frac",
    "incubator_c",
    "temp_sensor_off_c",
    "co2_pct",
    "co2_sensor_off_pct",
    "valve_to_treatment_frac",
    "chamber_uM",
    "hold_flow_ml_h",
    "substrate_activity",
    "reader_gain",
    "background_rfu",
]


def act_s1(w, d):
    w["medium_ml"] = max(0.0, d["medium_set_ml"] + w["cylinder_off_ml"])
    added_ul = max(0.0, d["stock_ul"] * (1.0 + w["pipette_off_frac"]))
    w["bottle_uM"] = max(0.0, w["stock_mM"]) * added_ul / max(1.0, w["medium_ml"])


def check_s1(w, d, look):
    look("pH meter reading of the treatment medium", w["medium_ph"] + w["ph_meter_off"], 7.2, 7.6)
    look("treatment medium level against the bottle graduations, ml", w["medium_ml"], 90.0, 110.0)


def act_s2(w, d):
    turns = d["cal_rpm"] * d["cal_min"] * max(0.0, w["pump_speed_gain"])
    water_g = turns * max(0.0, w["tube_ml_per_rev"]) * min(1.0, max(0.0, w["occlusion_frac"]))
    d["cal_g"] = water_g * w["balance_gain"]
    d["ml_per_rev"] = max(0.001, d["cal_g"] / (d["cal_rpm"] * d["cal_min"]))


def check_s2(w, d, look):
    look("balance reading of the 50 g check weight, g", 50.0 * w["balance_gain"], 49.9, 50.1)
    look("balance reading of water collected in the timed calibration, g", d["cal_g"], 8.0, 12.0)


def act_s3(w, d):
    w["chamber_ml"] = d["gasket_chamber_ml"]
    w["line_dead_ml"] = d["line_cm"] * d["line_ml_per_cm"]
    w["line_air_ml"] = 0.02


def check_s3(w, d, look):
    look("length of air seen in the treatment line, cm", max(0.0, w["line_air_ml"]) / d["line_ml_per_cm"], 0.0, 5.0)
    leak_ml_min = d["exchange_ml_min"] * min(1.0, max(0.0, w["leak_frac"]))
    look("drops seen at the fittings in one minute", leak_ml_min / 0.05, 0.0, 1.0)


def act_s4(w, d):
    w["cells_treated_k"] = d["seed_k"]
    w["cells_control_k"] = d["seed_k"]
    w["incubator_c"] = d["set_c"] + w["temp_sensor_off_c"]
    w["co2_pct"] = max(0.0, d["set_co2_pct"] + w["co2_sensor_off_pct"])


def check_s4(w, d, look):
    look("trypan blue viability from the cell counter, percent", 100.0 * min(1.0, max(0.0, w["viability_frac"])), 85.0, 100.0)
    look("confluence judged by microscope, treated chamber, percent", min(100.0, max(0.0, w["cells_treated_k"]) / 2.5), 60.0, 95.0)
    look("confluence judged by microscope, vehicle chamber, percent", min(100.0, max(0.0, w["cells_control_k"]) / 2.5), 60.0, 95.0)
    look("incubator temperature display, C", w["incubator_c"] - w["temp_sensor_off_c"], 36.5, 37.5)
    look("incubator CO2 display, percent", w["co2_pct"] - w["co2_sensor_off_pct"], 4.5, 5.5)


def act_s5(w, d):
    d["exchange_rpm"] = d["exchange_ml_min"] / max(0.001, d["ml_per_rev"])
    w["valve_to_treatment_frac"] = d["valve_set"]
    ml_per_turn = max(0.0, w["tube_ml_per_rev"]) * min(1.0, max(0.0, w["occlusion_frac"]))
    turns = d["exchange_rpm"] * d["exchange_min"] * max(0.0, w["pump_speed_gain"])
    intact = 1.0 - min(1.0, max(0.0, w["leak_frac"]))
    w["exchanged_ml"] = turns * ml_per_turn * intact
    valve = min(1.0, max(0.0, w["valve_to_treatment_frac"]))
    unsorbed = 1.0 - min(1.0, max(0.0, w["sorption_frac"]))
    feed_uM = max(0.0, w["bottle_uM"]) * valve * unsorbed
    through_ml = max(0.0, w["exchanged_ml"] - max(0.0, w["line_dead_ml"]))
    volumes = through_ml * min(1.0, max(0.0, w["mixing_frac"])) / max(0.05, w["chamber_ml"])
    w["chamber_uM"] = feed_uM * (1.0 - math.exp(-min(500.0, volumes)))


def check_s5(w, d, look):
    look("volume dispensed on the pump display, ml", d["exchange_rpm"] * d["exchange_min"] * d["ml_per_rev"], 9.5, 10.5)
    look("waste collected against the tube graduations, ml", max(0.0, w["exchanged_ml"]), 8.0, 12.0)


def act_s6(w, d):
    d["hold_rpm"] = d["hold_set_ml_h"] / 60.0 / max(0.001, d["ml_per_rev"])
    ml_per_turn = max(0.0, w["tube_ml_per_rev"]) * min(1.0, max(0.0, w["occlusion_frac"]))
    gripped = 1.0 - min(1.0, max(0.0, w["low_speed_slip_frac"]))
    unkinked = 1.0 - min(1.0, max(0.0, w["kink_frac"]))
    intact = 1.0 - min(1.0, max(0.0, w["leak_frac"]))
    turns_h = d["hold_rpm"] * 60.0 * max(0.0, w["pump_speed_gain"])
    w["hold_flow_ml_h"] = turns_h * ml_per_turn * gripped * unkinked * intact


def check_s6(w, d, look):
    look("flow rate on the pump display, ml/h", d["hold_rpm"] * 60.0 * d["ml_per_rev"], 1.9, 2.1)
    look("drops counted at the outlet in five minutes", max(0.0, w["hold_flow_ml_h"]) / 12.0 / 0.05, 2.0, 5.0)
    look("incubator temperature display at start of hold, C", w["incubator_c"] - w["temp_sensor_off_c"], 36.5, 37.5)
    look("incubator CO2 display at start of hold, percent", w["co2_pct"] - w["co2_sensor_off_pct"], 4.5, 5.5)


def act_s7(w, d):
    hours = max(0.0, w["hold_h"])
    running_h = max(0.0, hours - max(0.0, w["pump_stopped_h"]))
    flow = max(0.0, w["hold_flow_ml_h"])
    intact = max(0.01, 1.0 - min(1.0, max(0.0, w["leak_frac"])))
    available_ml = max(0.0, w["medium_ml"] * intact - max(0.0, w["exchanged_ml"]))
    d["hold_delivered_ml"] = min(flow * running_h, available_ml)
    mean_flow = d["hold_delivered_ml"] / max(0.01, hours)
    chamber = max(0.05, w["chamber_ml"])
    renewal = mean_flow / chamber
    loss = max(0.0, w["compound_loss_per_h"])
    rate = max(0.000001, renewal + loss)
    valve = min(1.0, max(0.0, w["valve_to_treatment_frac"]))
    unsorbed = 1.0 - min(1.0, max(0.0, w["sorption_frac"]))
    feed_uM = max(0.0, w["bottle_uM"]) * valve * unsorbed
    steady_uM = feed_uM * renewal / rate
    span = max(0.000001, rate * hours)
    early = (1.0 - math.exp(-min(500.0, span))) / span
    mean_uM = max(0.0, steady_uM + (max(0.0, w["chamber_uM"]) - steady_uM) * early)
    occupancy = mean_uM / (mean_uM + 2.0)
    tolerated = 1.0 / (1.0 + (mean_uM / 60.0) * (mean_uM / 60.0))
    temp_dev = min(50.0, max(-50.0, (w["incubator_c"] - 37.0) / 3.0))
    true_ph = w["medium_ph"] - math.log10(max(0.01, w["co2_pct"]) / 5.0)
    ph_dev = min(50.0, max(-50.0, (true_ph - 7.4) / 0.4))
    fed = min(1.0, d["hold_delivered_ml"] / chamber / 8.0)
    health = math.exp(-temp_dev * temp_dev) * math.exp(-ph_dev * ph_dev) * (0.2 + 0.8 * fed)
    covered = min(1.0, max(0.0, 1.0 - max(0.0, w["line_air_ml"]) / (0.25 * chamber)))
    developed = 1.0 - math.exp(-min(500.0, hours / 8.0))
    viable = min(1.0, max(0.0, w["viability_frac"]))
    survived = 0.1 + 0.9 * health
    kept = 1.0 - min(1.0, max(0.0, w["cells_lost_treated_frac"]))
    d["hold_response"] = occupancy * health * developed
    d["live_treated_k"] = max(0.0, w["cells_treated_k"]) * viable * survived * kept * covered * tolerated
    d["live_control_k"] = max(0.0, w["cells_control_k"]) * viable * survived


def check_s7(w, d, look):
    look("hold time by the lab clock, h", w["hold_h"], 23.0, 25.0)
    waste_ml = max(0.0, w["exchanged_ml"]) + d["hold_delivered_ml"]
    look("balance reading of total waste collected, g", waste_ml * w["balance_gain"], 47.0, 67.0)
    intact = max(0.01, 1.0 - min(1.0, max(0.0, w["leak_frac"])))
    drawn_ml = min(1.0, max(0.0, w["valve_to_treatment_frac"])) * waste_ml / intact
    look("treatment medium left against the bottle graduations, ml", max(0.0, w["medium_ml"] - drawn_ml), 30.0, 55.0, stops=False)
    attached_k = max(0.0, w["cells_treated_k"]) * (1.0 - min(1.0, max(0.0, w["cells_lost_treated_frac"])))
    look("confluence in the saved micrograph of the treated chamber, percent", min(100.0, attached_k / 2.5), 50.0, 100.0, stops=False)


def act_s8(w, d):
    w["lysate_treated_ul"] = d["lysate_set_ul"]
    w["lysate_control_ul"] = d["lysate_set_ul"]
    w["reaction_min"] = d["reaction_set_min"]


def check_s8(w, d, look):
    look("treated lysate level in the tip judged by eye, ul", w["lysate_treated_ul"], 80.0, 120.0)
    look("vehicle lysate level in the tip judged by eye, ul", w["lysate_control_ul"], 80.0, 120.0)
    look("substrate reaction time on the bench timer, min", w["reaction_min"], 8.0, 12.0)


def act_s9(w, d):
    pass


def check_s9(w, d, look):
    gain = max(0.0, w["reader_gain"])
    background = max(0.0, w["background_rfu"])
    look("fluorescence of the reference dye well, RFU", min(65000.0, gain * (10000.0 + background)), 8000.0, 12500.0)
    look("fluorescence of the blank well, RFU", min(65000.0, gain * background), 0.0, 200.0)
    converted = max(0.0, w["substrate_activity"]) * (1.0 - math.exp(-min(500.0, max(0.0, w["reaction_min"]) / 10.0)))
    control = d["live_control_k"] * 20.0 * max(0.0, w["lysate_control_ul"]) / 100.0 * converted
    look("fluorescence of the vehicle well, RFU", min(65000.0, gain * (control + background)), 1000.0, 5000.0)


def result(w, d, effect):
    gain = max(0.0, w["reader_gain"])
    background = max(0.0, w["background_rfu"])
    converted = max(0.0, w["substrate_activity"]) * (1.0 - math.exp(-min(500.0, max(0.0, w["reaction_min"]) / 10.0)))
    induction = 1.0 + 3.0 * effect * d["hold_response"]
    treated = d["live_treated_k"] * 20.0 * induction * max(0.0, w["lysate_treated_ul"]) / 100.0 * converted
    control = d["live_control_k"] * 20.0 * max(0.0, w["lysate_control_ul"]) / 100.0 * converted
    spill = min(1.0, max(0.0, w["crosstalk_frac"]))
    treated_rfu = min(65000.0, gain * (treated + spill * control + background))
    control_rfu = min(65000.0, gain * (control + spill * treated + background))
    blank_rfu = min(65000.0, gain * background)
    return max(0.0, treated_rfu - blank_rfu) / max(50.0, control_rfu - blank_rfu)


FLAT = 1.5
