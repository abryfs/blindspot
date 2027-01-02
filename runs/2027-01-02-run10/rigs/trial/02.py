NAME = "Microfluidic chip perfusion run"
SUMMARY = "Cultured reporter cells in one channel of a microfluidic chip are perfused for 24 hours with medium containing a test compound, while a second channel on the same syringe pump receives vehicle medium. The chip is then fixed and imaged by fluorescence microscopy. The result is the background-subtracted mean reporter brightness of the treated channel divided by that of the vehicle channel."
STEPS = [
    {"id": "s1", "does": "Dilute 30 ul of 10 mM compound stock into 30 ml of medium to make 10 uM, and prepare matching vehicle medium"},
    {"id": "s2", "does": "Coat the chip channels with fibronectin, connect and prime the tubing, and zero the inlet pressure sensor"},
    {"id": "s3", "does": "Set the incubator to 37 C and 5 percent CO2 and let the chip equilibrate"},
    {"id": "s4", "does": "Count the cells, seed both channels at 10 million per ml and leave them 4 hours to attach"},
    {"id": "s5", "does": "Load the compound and vehicle syringes, connect them to their channels and start the pump at 10 ul per min"},
    {"id": "s6", "does": "Perfuse both channels for 24 hours with the inlet pressure logged"},
    {"id": "s7", "does": "Stop the perfusion, weigh the collected effluent, then fix, stain and wash the cells"},
    {"id": "s8", "does": "Image both channels and read the treated to vehicle reporter brightness ratio"},
]

def start():
    w = {
        "stock_mM": 10.0,
        "stock_ul": 0.0,
        "medium_ml": 0.0,
        "coating_ug_ml": 50.0,
        "channel_height_um": 100.0,
        "bubble_ul": 0.0,
        "leak_frac": 0.0,
        "pressure_off_mbar": 0.0,
        "chip_temp_c": 22.0,
        "temp_sensor_off_c": 0.0,
        "co2_pct": 0.04,
        "co2_sensor_off_pct": 0.0,
        "cells_M_ml": 0.0,
        "viability_frac": 0.94,
        "counter_gain": 1.0,
        "attach_h": 0.0,
        "plunger_mm_min": 0.0,
        "syringe_diam_mm": 19.13,
        "syringe_fill_ml": 0.0,
        "clog_factor": 1.0,
        "lines_swapped_frac": 0.0,
        "perfusion_h": 0.0,
        "sorbed_frac": 0.10,
        "degraded_frac": 0.05,
        "effluent_evap_ml": 0.2,
        "balance_off_g": 0.0,
        "pfa_pct": 4.0,
        "wash_retained_frac": 0.97,
        "lamp_rel": 1.0,
        "exposure_ms": 0.0,
        "camera_dark_counts": 100.0,
        "stray_light_counts": 0.0,
        "defocus_um": 0.0,
    }
    d = {
        "set_stock_ul": 30.0,
        "set_medium_ml": 30.0,
        "pressure_zero_mbar": 0.0,
        "set_temp_c": 37.0,
        "set_co2_pct": 5.0,
        "set_cells_M_ml": 10.0,
        "set_attach_h": 4.0,
        "set_flow_ul_min": 10.0,
        "entered_diam_mm": 19.13,
        "set_fill_ml": 18.0,
        "set_perfusion_h": 24.0,
        "set_exposure_ms": 200.0,
        "blank_counts": 250.0,
        "cells_treated": 0.0,
        "cells_vehicle": 0.0,
        "conc_treated_uM": 0.0,
        "conc_vehicle_uM": 0.0,
        "exposed_h": 0.0,
        "effluent_ml": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["stock_mM", "stock_ul", "medium_ml"],
    "s2": ["coating_ug_ml", "channel_height_um", "bubble_ul", "leak_frac", "pressure_off_mbar"],
    "s3": ["chip_temp_c", "temp_sensor_off_c", "co2_pct", "co2_sensor_off_pct"],
    "s4": ["cells_M_ml", "viability_frac", "counter_gain", "attach_h"],
    "s5": ["plunger_mm_min", "syringe_diam_mm", "syringe_fill_ml", "clog_factor", "lines_swapped_frac"],
    "s6": ["perfusion_h", "sorbed_frac", "degraded_frac"],
    "s7": ["effluent_evap_ml", "balance_off_g", "pfa_pct", "wash_retained_frac"],
    "s8": ["lamp_rel", "exposure_ms", "camera_dark_counts", "stray_light_counts", "defocus_um"],
}

TYPICAL = {
    "stock_mM": 0.3,
    "stock_ul": 0.5,
    "medium_ml": 0.3,
    "coating_ug_ml": 3.0,
    "channel_height_um": 2.0,
    "bubble_ul": 0.02,
    "leak_frac": 0.01,
    "pressure_off_mbar": 0.2,
    "chip_temp_c": 0.2,
    "temp_sensor_off_c": 0.2,
    "co2_pct": 0.1,
    "co2_sensor_off_pct": 0.1,
    "cells_M_ml": 0.7,
    "viability_frac": 0.02,
    "counter_gain": 0.05,
    "attach_h": 0.2,
    "plunger_mm_min": 0.0004,
    "syringe_diam_mm": 0.05,
    "syringe_fill_ml": 0.2,
    "clog_factor": 0.05,
    "lines_swapped_frac": 0.005,
    "perfusion_h": 0.2,
    "sorbed_frac": 0.03,
    "degraded_frac": 0.02,
    "effluent_evap_ml": 0.1,
    "balance_off_g": 0.01,
    "pfa_pct": 0.1,
    "wash_retained_frac": 0.02,
    "lamp_rel": 0.03,
    "exposure_ms": 0.5,
    "camera_dark_counts": 2.0,
    "stray_light_counts": 5.0,
    "defocus_um": 1.5,
}

DRIFTS = [
    "bubble_ul",
    "leak_frac",
    "pressure_off_mbar",
    "chip_temp_c",
    "co2_pct",
    "plunger_mm_min",
    "clog_factor",
    "degraded_frac",
    "lamp_rel",
    "camera_dark_counts",
    "stray_light_counts",
    "defocus_um",
]

LIMITS = {
    "stock_mM": [0.0, 100.0],
    "stock_ul": [0.0, 1000.0],
    "medium_ml": [0.0, 50.0],
    "coating_ug_ml": [0.0, 1000.0],
    "channel_height_um": [5.0, 200.0],
    "bubble_ul": [0.0, 50.0],
    "leak_frac": [0.0, 1.0],
    "pressure_off_mbar": [-70.0, 70.0],
    "chip_temp_c": [15.0, 50.0],
    "temp_sensor_off_c": [-10.0, 10.0],
    "co2_pct": [0.0, 20.0],
    "co2_sensor_off_pct": [-5.0, 5.0],
    "cells_M_ml": [0.0, 100.0],
    "viability_frac": [0.0, 1.0],
    "counter_gain": [0.1, 5.0],
    "attach_h": [0.0, 48.0],
    "plunger_mm_min": [0.0, 5.0],
    "syringe_diam_mm": [4.0, 30.0],
    "syringe_fill_ml": [0.0, 25.0],
    "clog_factor": [1.0, 1000.0],
    "lines_swapped_frac": [0.0, 1.0],
    "perfusion_h": [0.0, 120.0],
    "sorbed_frac": [0.0, 1.0],
    "degraded_frac": [0.0, 1.0],
    "effluent_evap_ml": [0.0, 25.0],
    "balance_off_g": [-20.0, 20.0],
    "pfa_pct": [0.0, 37.0],
    "wash_retained_frac": [0.0, 1.0],
    "lamp_rel": [0.0, 3.0],
    "exposure_ms": [0.0, 10000.0],
    "camera_dark_counts": [0.0, 65535.0],
    "stray_light_counts": [0.0, 65535.0],
    "defocus_um": [-500.0, 500.0],
}

def act_s1(w, d):
    w["stock_ul"] = d["set_stock_ul"]
    w["medium_ml"] = d["set_medium_ml"]

def check_s1(w, d, look):
    look("medium level against the tube graduations, ml", w["medium_ml"] + w["stock_ul"] / 1000.0, 28.5, 31.5)

def act_s2(w, d):
    d["pressure_zero_mbar"] = w["pressure_off_mbar"]

def check_s2(w, d, look):
    look("gas seen in the channel under the microscope, ul", w["bubble_ul"], 0.0, 0.1)
    look("pressure sensor at no flow after zeroing, mbar", w["pressure_off_mbar"] - d["pressure_zero_mbar"], -0.6, 0.6)

def act_s3(w, d):
    w["chip_temp_c"] = max(15.0, min(50.0, d["set_temp_c"] - w["temp_sensor_off_c"]))
    w["co2_pct"] = max(0.0, min(20.0, d["set_co2_pct"] - w["co2_sensor_off_pct"]))

def check_s3(w, d, look):
    look("incubator temperature display, C", w["chip_temp_c"] + w["temp_sensor_off_c"], 36.5, 37.5)
    look("incubator CO2 display, percent", w["co2_pct"] + w["co2_sensor_off_pct"], 4.5, 5.5)

def act_s4(w, d):
    w["cells_M_ml"] = max(0.0, min(100.0, d["set_cells_M_ml"] / max(0.1, w["counter_gain"])))
    w["attach_h"] = d["set_attach_h"]

def check_s4(w, d, look):
    look("cell counter density of the seeding suspension, million per ml", w["cells_M_ml"] * w["counter_gain"], 8.0, 12.0)
    look("cell counter viability by trypan blue, percent", 100.0 * w["viability_frac"], 85.0, 100.0)
    look("attachment time from the bench notes, h", w["attach_h"], 3.0, 6.0, stops=False)

def act_s5(w, d):
    area = math.pi / 4.0 * max(1.0, d["entered_diam_mm"]) ** 2
    w["plunger_mm_min"] = d["set_flow_ul_min"] / area
    w["syringe_fill_ml"] = d["set_fill_ml"]

def check_s5(w, d, look):
    diam = max(0.0, min(100.0, w["syringe_diam_mm"]))
    speed = max(0.0, min(100.0, w["plunger_mm_min"]))
    flow = speed * math.pi / 4.0 * diam * diam
    leak = max(0.0, min(1.0, w["leak_frac"]))
    height = max(1.0, min(1000.0, w["channel_height_um"]))
    clog = max(1.0, min(1e6, w["clog_factor"]))
    pressure = flow * (1.0 - leak) * (0.626 + 0.029 * (100.0 / height) ** 3) * clog
    pressure = min(2000.0, pressure)
    shown = max(-70.0, min(70.0, pressure + w["pressure_off_mbar"] - d["pressure_zero_mbar"]))
    look("syringe volume read from the barrel, ml", w["syringe_fill_ml"], 17.0, 19.0)
    look("inlet pressure after flow has settled, mbar", shown, 4.5, 9.0)

def act_s6(w, d):
    w["perfusion_h"] = d["set_perfusion_h"]

def check_s6(w, d, look):
    diam = max(0.0, min(100.0, w["syringe_diam_mm"]))
    speed = max(0.0, min(100.0, w["plunger_mm_min"]))
    flow = speed * math.pi / 4.0 * diam * diam
    leak = max(0.0, min(1.0, w["leak_frac"]))
    height = max(1.0, min(1000.0, w["channel_height_um"]))
    clog = max(1.0, min(1e6, w["clog_factor"]))
    pressure = flow * (1.0 - leak) * (0.626 + 0.029 * (100.0 / height) ** 3) * clog
    pressure = min(2000.0, pressure)
    shown = max(-70.0, min(70.0, pressure + w["pressure_off_mbar"] - d["pressure_zero_mbar"]))
    look("inlet pressure during perfusion, mbar", shown, 4.0, 10.0)
    look("pump run timer, h", w["perfusion_h"], 23.0, 25.0)

def act_s7(w, d):
    diam = max(0.0, min(100.0, w["syringe_diam_mm"]))
    speed = max(0.0, min(100.0, w["plunger_mm_min"]))
    pumped = speed * math.pi / 4.0 * diam * diam
    leak = max(0.0, min(1.0, w["leak_frac"]))
    height = max(1.0, min(1000.0, w["channel_height_um"]))
    clog = max(1.0, min(1e6, w["clog_factor"]))
    pressure = pumped * (1.0 - leak) * (0.626 + 0.029 * (100.0 / height) ** 3) * clog
    stall = min(1.0, 2000.0 / max(1e-9, pressure))
    pumped = pumped * stall
    through = pumped * (1.0 - leak)
    hours = max(0.0, min(1000.0, w["perfusion_h"]))
    fill = max(0.0, min(1000.0, w["syringe_fill_ml"]))
    fed_h = min(hours, fill * 1000.0 / max(1e-9, pumped) / 60.0)
    starve = math.exp(-(hours - fed_h) / 12.0)

    temp = max(-50.0, min(150.0, w["chip_temp_c"]))
    co2 = max(0.0, min(100.0, w["co2_pct"]))
    climate = math.exp(-((temp - 37.0) / 4.0) ** 4) * math.exp(-((co2 - 5.0) / 5.0) ** 4)

    coating = max(0.0, min(1e6, w["coating_ug_ml"]))
    settle = max(0.0, min(1000.0, w["attach_h"]))
    viable = max(0.0, min(1.0, w["viability_frac"]))
    attached = viable * coating / (coating + 5.0) * (1.0 - math.exp(-settle / 0.8))
    density = max(0.0, min(1000.0, w["cells_M_ml"])) / 10.0
    seeded_t = min(1.5, density * height / 100.0 * attached)
    seeded_v = min(1.5, density * attached)

    shear_t = min(1e4, 0.072 * through * (100.0 / height) ** 2)
    shear_v = min(1e4, 0.072 * pumped)
    feed_t = through / (through + 0.5)
    feed_v = pumped / (pumped + 0.5)
    gas = max(0.0, min(1.0, w["bubble_ul"] / 2.0))

    stock_ul = max(0.0, min(1e6, w["stock_ul"]))
    total_ul = max(1e-6, max(0.0, min(1e6, w["medium_ml"])) * 1000.0 + stock_ul)
    solvent = 100.0 * stock_ul / total_ul
    made_uM = max(0.0, min(1e6, w["stock_mM"])) * 1000.0 * stock_ul / total_ul
    swap = max(0.0, min(1.0, w["lines_swapped_frac"]))
    solvent_t = (1.0 - swap) * solvent + swap * 0.1
    solvent_v = swap * solvent + (1.0 - swap) * 0.1
    left = (1.0 - max(0.0, min(1.0, w["sorbed_frac"]))) * (1.0 - max(0.0, min(1.0, w["degraded_frac"])))

    d["cells_treated"] = seeded_t * climate * starve * feed_t * (1.0 - gas) * math.exp(-(shear_t / 20.0) ** 2) * math.exp(-solvent_t ** 2)
    d["cells_vehicle"] = seeded_v * climate * starve * feed_v * math.exp(-(shear_v / 20.0) ** 2) * math.exp(-solvent_v ** 2)
    d["conc_treated_uM"] = made_uM * (1.0 - swap) * left * feed_t
    d["conc_vehicle_uM"] = made_uM * swap * left * feed_v
    d["exposed_h"] = fed_h
    d["effluent_ml"] = through * fed_h * 60.0 / 1000.0

def check_s7(w, d, look):
    diam = max(0.0, min(100.0, w["syringe_diam_mm"]))
    speed = max(0.0, min(100.0, w["plunger_mm_min"]))
    flow = speed * math.pi / 4.0 * diam * diam
    leak = max(0.0, min(1.0, w["leak_frac"]))
    height = max(1.0, min(1000.0, w["channel_height_um"]))
    clog = max(1.0, min(1e6, w["clog_factor"]))
    pressure = flow * (1.0 - leak) * (0.626 + 0.029 * (100.0 / height) ** 3) * clog
    pressure = min(2000.0, pressure)
    shown = max(-70.0, min(70.0, pressure + w["pressure_off_mbar"] - d["pressure_zero_mbar"]))
    look("inlet pressure log reviewed at the end of perfusion, mbar", shown, 4.0, 10.0)
    look("incubator temperature log over the run, C", w["chip_temp_c"] + w["temp_sensor_off_c"], 36.0, 38.0, stops=False)
    look("incubator CO2 log over the run, percent", w["co2_pct"] + w["co2_sensor_off_pct"], 4.3, 5.7, stops=False)
    look("treated channel effluent on the balance, g", max(0.0, d["effluent_ml"] - w["effluent_evap_ml"]) + w["balance_off_g"], 12.8, 15.6)

def act_s8(w, d):
    w["exposure_ms"] = d["set_exposure_ms"]

def check_s8(w, d, look):
    pfa = max(0.0, min(100.0, w["pfa_pct"]))
    fixed = pfa / (pfa + 0.2)
    retained = max(0.0, min(1.0, w["wash_retained_frac"]))
    light = max(0.0, min(100.0, w["lamp_rel"])) * max(0.0, min(1e6, w["exposure_ms"])) / 200.0
    offset = w["camera_dark_counts"] + w["stray_light_counts"]
    occupied = d["conc_vehicle_uM"] / (d["conc_vehicle_uM"] + 1.5)
    vehicle = d["cells_vehicle"] * fixed * 0.97
    grey = max(0.0, min(65535.0, offset + light * (150.0 + 2000.0 * vehicle)))
    defocus = max(-1e6, min(1e6, w["defocus_um"]))
    look("nuclei counted per field in the treated channel", 400.0 * d["cells_treated"] * fixed * retained, 200.0, 420.0)
    look("vehicle channel mean grey value, counts", grey, 900.0, 3000.0)
    look("sharpness score of the treated field, relative to best focus", 1.0 / (1.0 + (defocus / 15.0) ** 2), 0.8, 1.0)
    look("lamp power at the objective, relative to last service", w["lamp_rel"], 0.8, 1.2, stops=False)

def result(w, d, effect):
    pfa = max(0.0, min(100.0, w["pfa_pct"]))
    fixed = pfa / (pfa + 0.2)
    retained = max(0.0, min(1.0, w["wash_retained_frac"]))
    light = max(0.0, min(100.0, w["lamp_rel"])) * max(0.0, min(1e6, w["exposure_ms"])) / 200.0
    offset = w["camera_dark_counts"] + w["stray_light_counts"]
    defocus = max(-1e6, min(1e6, w["defocus_um"]))
    sharp = 1.0 / (1.0 + (defocus / 15.0) ** 2)
    rise = 1.0 - math.exp(-max(0.0, d["exposed_h"]) / 8.0)
    bound_t = d["conc_treated_uM"] / (d["conc_treated_uM"] + 1.5)
    bound_v = d["conc_vehicle_uM"] / (d["conc_vehicle_uM"] + 1.5)
    glow_t = 2000.0 * d["cells_treated"] * fixed * retained * (1.0 + 2.2 * effect * bound_t * rise) * sharp
    glow_v = 2000.0 * d["cells_vehicle"] * fixed * 0.97 * (1.0 + 2.2 * effect * bound_v * rise)
    grey_t = max(0.0, min(65535.0, offset + light * (150.0 + glow_t)))
    grey_v = max(0.0, min(65535.0, offset + light * (150.0 + glow_v)))
    return (grey_t - d["blank_counts"]) / max(1.0, grey_v - d["blank_counts"])

FLAT = 1.5
