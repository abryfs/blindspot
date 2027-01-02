NAME = "Cryostat sectioning run"
SUMMARY = "Snap-frozen tissue blocks from a treated and a vehicle animal are cut in a cryostat, thaw-mounted on slides, stained with a fluorescent antibody and imaged. The result is the percent difference in mean marker fluorescence of the treated sections over the vehicle sections, after subtraction of a stored camera dark level."
STEPS = [
    {"id": "s1", "does": "Cool isopentane on dry ice to -45 C and lower the two OCT-embedded tissue blocks into it for one minute"},
    {"id": "s2", "does": "Lift out the frozen blocks, freeze them onto chucks and leave them to equilibrate in the cryostat chamber at -20 C"},
    {"id": "s3", "does": "Clamp the chucks, fit a blade, set the clearance angle and trim each block to the target level"},
    {"id": "s4", "does": "Cut 14 um sections from the treated block and then from the vehicle block"},
    {"id": "s5", "does": "Thaw-mount the sections on labelled coated slides and leave them to air dry"},
    {"id": "s6", "does": "Dilute the fluorescent antibody, cover the sections with it and leave the slides in the cold room overnight"},
    {"id": "s7", "does": "Take the slides out, wash off unbound antibody and coverslip them"},
    {"id": "s8", "does": "Take a dark frame, image the treated and vehicle slides at one exposure and read the percent difference in fluorescence"},
]


def start():
    w = {
        "isopentane_c": 22.0,
        "bath_probe_off_c": 0.0,
        "dip_s": 0.0,
        "delay_t_min": 5.0,
        "delay_v_min": 5.0,
        "chamber_c": -20.0,
        "chamber_sensor_off_c": 0.0,
        "object_c": -18.0,
        "object_sensor_off_c": 0.0,
        "equil_min": 0.0,
        "block_c": 22.0,
        "blade_sharp_frac": 1.0,
        "clearance_deg": 5.0,
        "clamp_play_um": 0.0,
        "feed_gain": 1.0,
        "trim_t_um": 0.0,
        "trim_v_um": 0.0,
        "section_t_um": 0.0,
        "section_v_um": 0.0,
        "whole_t_frac": 0.0,
        "whole_v_frac": 0.0,
        "slide_c": 22.0,
        "dry_min": 0.0,
        "coating_frac": 1.0,
        "swapped_frac": 0.0,
        "stock_ug_ml": 500.0,
        "small_pipette_gain": 1.0,
        "antibody_ug_ml": 0.0,
        "cover_t_ul": 0.0,
        "cover_v_ul": 0.0,
        "incubation_c": 4.0,
        "coldroom_sensor_off_c": 0.0,
        "incubation_h": 0.0,
        "wash_min": 0.0,
        "retained_t_frac": 0.0,
        "retained_v_frac": 0.0,
        "mountant_glow_counts": 40.0,
        "lamp_t_frac": 1.0,
        "lamp_v_frac": 1.0,
        "exposure_ms": 0.0,
        "focus_off_um": 0.0,
        "camera_dark_counts": 100.0,
        "stray_light_counts": 0.0,
    }
    d = {
        "bath_target_c": -45.0,
        "dip_set_s": 60.0,
        "chamber_set_c": -20.0,
        "object_set_c": -18.0,
        "equil_set_min": 45.0,
        "clearance_set_deg": 5.0,
        "trim_set_um": 1200.0,
        "section_set_um": 14.0,
        "dry_set_min": 45.0,
        "stock_label_ug_ml": 500.0,
        "antibody_ul": 4.0,
        "final_ul": 1000.0,
        "cover_set_ul": 200.0,
        "coldroom_set_c": 4.0,
        "incubation_set_h": 16.0,
        "wash_set_min": 30.0,
        "exposure_set_ms": 100.0,
        "freeze_kept": 0.0,
        "antigen_t": 0.0,
        "antigen_v": 0.0,
        "dry_grip": 0.0,
        "bound_t": 0.0,
        "bound_v": 0.0,
        "unwashed": 0.0,
        "dark_stored_counts": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["isopentane_c", "bath_probe_off_c", "dip_s", "delay_t_min", "delay_v_min"],
    "s2": ["chamber_c", "chamber_sensor_off_c", "object_c", "object_sensor_off_c", "equil_min"],
    "s3": ["block_c", "blade_sharp_frac", "clearance_deg", "clamp_play_um", "feed_gain", "trim_t_um", "trim_v_um"],
    "s4": ["section_t_um", "section_v_um", "whole_t_frac", "whole_v_frac"],
    "s5": ["slide_c", "dry_min", "coating_frac", "swapped_frac"],
    "s6": ["stock_ug_ml", "small_pipette_gain", "antibody_ug_ml", "cover_t_ul", "cover_v_ul", "incubation_c", "coldroom_sensor_off_c", "incubation_h"],
    "s7": ["wash_min", "retained_t_frac", "retained_v_frac", "mountant_glow_counts"],
    "s8": ["lamp_t_frac", "lamp_v_frac", "exposure_ms", "focus_off_um", "camera_dark_counts", "stray_light_counts"],
}

TYPICAL = {
    "isopentane_c": 3.0,
    "bath_probe_off_c": 1.5,
    "dip_s": 5.0,
    "delay_t_min": 2.0,
    "delay_v_min": 2.0,
    "chamber_c": 1.0,
    "chamber_sensor_off_c": 1.0,
    "object_c": 1.0,
    "object_sensor_off_c": 1.0,
    "equil_min": 5.0,
    "block_c": 1.0,
    "blade_sharp_frac": 0.05,
    "clearance_deg": 0.5,
    "clamp_play_um": 0.5,
    "feed_gain": 0.02,
    "trim_t_um": 50.0,
    "trim_v_um": 50.0,
    "section_t_um": 0.5,
    "section_v_um": 0.5,
    "whole_t_frac": 0.03,
    "whole_v_frac": 0.03,
    "slide_c": 1.5,
    "dry_min": 5.0,
    "coating_frac": 0.03,
    "swapped_frac": 0.02,
    "stock_ug_ml": 25.0,
    "small_pipette_gain": 0.03,
    "antibody_ug_ml": 0.1,
    "cover_t_ul": 5.0,
    "cover_v_ul": 5.0,
    "incubation_c": 1.0,
    "coldroom_sensor_off_c": 0.5,
    "incubation_h": 0.5,
    "wash_min": 2.0,
    "retained_t_frac": 0.03,
    "retained_v_frac": 0.03,
    "mountant_glow_counts": 5.0,
    "lamp_t_frac": 0.02,
    "lamp_v_frac": 0.02,
    "exposure_ms": 0.5,
    "focus_off_um": 1.0,
    "camera_dark_counts": 2.0,
    "stray_light_counts": 3.0,
}

DRIFTS = [
    "isopentane_c",
    "chamber_c",
    "object_c",
    "block_c",
    "slide_c",
    "incubation_c",
    "lamp_t_frac",
    "lamp_v_frac",
    "focus_off_um",
    "camera_dark_counts",
    "stray_light_counts",
]

LIMITS = {
    "isopentane_c": [-79.0, 27.0],
    "bath_probe_off_c": [-30.0, 30.0],
    "dip_s": [0.0, 3600.0],
    "delay_t_min": [0.0, 1440.0],
    "delay_v_min": [0.0, 1440.0],
    "chamber_c": [-35.0, 30.0],
    "chamber_sensor_off_c": [-20.0, 20.0],
    "object_c": [-50.0, 30.0],
    "object_sensor_off_c": [-20.0, 20.0],
    "equil_min": [0.0, 1440.0],
    "block_c": [-79.0, 30.0],
    "blade_sharp_frac": [0.0, 1.0],
    "clearance_deg": [0.0, 20.0],
    "clamp_play_um": [0.0, 500.0],
    "feed_gain": [0.0, 2.0],
    "trim_t_um": [0.0, 5000.0],
    "trim_v_um": [0.0, 5000.0],
    "section_t_um": [0.0, 100.0],
    "section_v_um": [0.0, 100.0],
    "whole_t_frac": [0.0, 1.0],
    "whole_v_frac": [0.0, 1.0],
    "slide_c": [-20.0, 60.0],
    "dry_min": [0.0, 1440.0],
    "coating_frac": [0.0, 1.0],
    "swapped_frac": [0.0, 1.0],
    "stock_ug_ml": [0.0, 2000.0],
    "small_pipette_gain": [0.0, 2.5],
    "antibody_ug_ml": [0.0, 2000.0],
    "cover_t_ul": [0.0, 1000.0],
    "cover_v_ul": [0.0, 1000.0],
    "incubation_c": [-5.0, 30.0],
    "coldroom_sensor_off_c": [-10.0, 10.0],
    "incubation_h": [0.0, 96.0],
    "wash_min": [0.0, 600.0],
    "retained_t_frac": [0.0, 1.0],
    "retained_v_frac": [0.0, 1.0],
    "mountant_glow_counts": [0.0, 4095.0],
    "lamp_t_frac": [0.0, 2.0],
    "lamp_v_frac": [0.0, 2.0],
    "exposure_ms": [0.0, 10000.0],
    "focus_off_um": [-500.0, 500.0],
    "camera_dark_counts": [0.0, 4095.0],
    "stray_light_counts": [0.0, 4095.0],
}


def act_s1(w, d):
    w["isopentane_c"] = max(-79.0, min(27.0, d["bath_target_c"] - w["bath_probe_off_c"]))
    w["dip_s"] = d["dip_set_s"]


def check_s1(w, d, look):
    look("thermocouple in the isopentane, C", w["isopentane_c"] + w["bath_probe_off_c"], -55.0, -38.0)
    look("bench timer for the dip, s", w["dip_s"], 45.0, 90.0)
    look("noted time from dissection to freezing, treated, min", w["delay_t_min"], 0.0, 15.0, stops=False)
    look("noted time from dissection to freezing, vehicle, min", w["delay_v_min"], 0.0, 15.0, stops=False)


def act_s2(w, d):
    cold = math.exp(-min(50.0, max(0.0, abs(w["isopentane_c"] + 47.0) - 13.0) / 15.0))
    through = 1.0 - math.exp(-min(50.0, max(0.0, w["dip_s"]) / 12.0))
    d["freeze_kept"] = 0.15 + 0.85 * cold * through
    d["antigen_t"] = math.exp(-min(50.0, max(0.0, w["delay_t_min"] - 10.0) / 60.0))
    d["antigen_v"] = math.exp(-min(50.0, max(0.0, w["delay_v_min"] - 10.0) / 60.0))
    w["chamber_c"] = max(-35.0, min(30.0, d["chamber_set_c"] - w["chamber_sensor_off_c"]))
    w["object_c"] = max(-50.0, min(30.0, d["object_set_c"] - w["object_sensor_off_c"]))
    w["equil_min"] = d["equil_set_min"]


def check_s2(w, d, look):
    look("cryostat chamber display, C", w["chamber_c"] + w["chamber_sensor_off_c"], -23.0, -17.0)
    look("cryostat object head display, C", w["object_c"] + w["object_sensor_off_c"], -21.0, -15.0)
    look("timer for block equilibration, min", w["equil_min"], 30.0, 120.0)


def act_s3(w, d):
    surround = 0.5 * (w["chamber_c"] + w["object_c"])
    left = math.exp(-min(50.0, max(0.0, w["equil_min"]) / 12.0))
    w["block_c"] = max(-79.0, min(30.0, surround + (-45.0 - surround) * left))
    w["clearance_deg"] = d["clearance_set_deg"]
    w["trim_t_um"] = max(0.0, min(5000.0, d["trim_set_um"] * w["feed_gain"]))
    w["trim_v_um"] = max(0.0, min(5000.0, d["trim_set_um"] * w["feed_gain"]))


def check_s3(w, d, look):
    look("clearance angle on the knife holder scale, deg", w["clearance_deg"], 3.0, 7.0)
    look("level of a trial section against the atlas, treated, um from target", 100.0 * round((w["trim_t_um"] - d["trim_set_um"]) / 100.0), -200.0, 200.0)
    look("level of a trial section against the atlas, vehicle, um from target", 100.0 * round((w["trim_v_um"] - d["trim_set_um"]) / 100.0), -200.0, 200.0)


def act_s4(w, d):
    w["section_t_um"] = max(0.0, min(100.0, d["section_set_um"] * w["feed_gain"]))
    w["section_v_um"] = max(0.0, min(100.0, d["section_set_um"] * w["feed_gain"]))
    firm = math.exp(-min(50.0, max(0.0, abs(w["block_c"] + 18.0) - 5.0) / 4.0))
    angle = math.exp(-min(50.0, max(0.0, abs(w["clearance_deg"] - 5.0) - 2.0) / 2.0))
    steady = math.exp(-min(50.0, max(0.0, w["clamp_play_um"]) / 10.0))
    sharp = max(0.0, min(1.0, w["blade_sharp_frac"]))
    w["whole_t_frac"] = firm * angle * steady * sharp
    w["whole_v_frac"] = firm * angle * steady * sharp


def check_s4(w, d, look):
    look("cryostat chamber display while cutting, C", w["chamber_c"] + w["chamber_sensor_off_c"], -23.0, -17.0)
    look("cryostat object head display while cutting, C", w["object_c"] + w["object_sensor_off_c"], -21.0, -15.0, stops=False)
    look("section thickness shown by the cryostat from its feed setting, um", d["section_set_um"], 13.0, 15.0, stops=False)
    look("treated sections judged whole by eye, of 10", round(10.0 * w["whole_t_frac"]), 7.0, 10.0)
    look("vehicle sections judged whole by eye, of 10", round(10.0 * w["whole_v_frac"]), 7.0, 10.0)


def act_s5(w, d):
    w["dry_min"] = d["dry_set_min"]


def check_s5(w, d, look):
    look("timer for air drying, min", w["dry_min"], 30.0, 120.0)


def act_s6(w, d):
    melt = math.exp(-min(50.0, max(0.0, abs(w["slide_c"] - 24.0) - 10.0) / 8.0))
    d["dry_grip"] = melt * (1.0 - math.exp(-min(50.0, max(0.0, w["dry_min"]) / 10.0)))
    w["antibody_ug_ml"] = max(0.0, min(2000.0, w["stock_ug_ml"] * d["antibody_ul"] * w["small_pipette_gain"] / max(1.0, d["final_ul"])))
    w["cover_t_ul"] = d["cover_set_ul"]
    w["cover_v_ul"] = d["cover_set_ul"]
    w["incubation_c"] = max(-5.0, min(30.0, d["coldroom_set_c"] - w["coldroom_sensor_off_c"]))
    w["incubation_h"] = d["incubation_set_h"]


def check_s6(w, d, look):
    look("antibody concentration worked out from the tube label, ug/ml", d["stock_label_ug_ml"] * d["antibody_ul"] / max(1.0, d["final_ul"]), 1.5, 2.5, stops=False)
    look("cold room display at the start of incubation, C", w["incubation_c"] + w["coldroom_sensor_off_c"], 2.0, 8.0)


def act_s7(w, d):
    conc = max(0.0, w["antibody_ug_ml"])
    occupied = conc / (conc + 0.5)
    reached = 1.0 - math.exp(-min(50.0, max(0.0, w["incubation_h"]) / 4.0))
    mild = math.exp(-min(50.0, max(0.0, abs(w["incubation_c"] - 12.0) - 11.0) / 6.0))
    d["bound_t"] = occupied * reached * mild * max(0.0, min(1.0, w["cover_t_ul"] / 150.0))
    d["bound_v"] = occupied * reached * mild * max(0.0, min(1.0, w["cover_v_ul"] / 150.0))
    w["wash_min"] = d["wash_set_min"]
    grip = max(0.0, min(1.0, w["coating_frac"] * d["dry_grip"]))
    w["retained_t_frac"] = grip
    w["retained_v_frac"] = grip


def check_s7(w, d, look):
    look("cold room chart over the incubation, C", w["incubation_c"] + w["coldroom_sensor_off_c"], 2.0, 8.0, stops=False)
    look("incubation time by the clock, h", w["incubation_h"], 12.0, 20.0)
    look("timer for the washes, min", w["wash_min"], 20.0, 60.0)
    look("treated tissue still on the slides by eye, percent", 10.0 * round(10.0 * w["retained_t_frac"]), 70.0, 100.0)
    look("vehicle tissue still on the slides by eye, percent", 10.0 * round(10.0 * w["retained_v_frac"]), 70.0, 100.0)


def act_s8(w, d):
    d["unwashed"] = math.exp(-min(50.0, max(0.0, w["wash_min"]) / 5.0)) * max(0.0, w["antibody_ug_ml"]) / 2.0
    w["exposure_ms"] = d["exposure_set_ms"]
    d["dark_stored_counts"] = max(0.0, min(4095.0, w["camera_dark_counts"]))


def check_s8(w, d, look):
    look("mean of the dark frame, counts", d["dark_stored_counts"], 80.0, 130.0)
    reference = w["camera_dark_counts"] + w["stray_light_counts"] + 2000.0 * w["lamp_v_frac"] * w["exposure_ms"] / 100.0
    look("fluorescent reference slide after the run, counts", max(0.0, min(4095.0, reference)), 1700.0, 2500.0, stops=False)


def result(w, d, effect):
    level_t = math.exp(-min(50.0, max(0.0, abs(w["trim_t_um"] - 1200.0) - 150.0) / 250.0))
    level_v = math.exp(-min(50.0, max(0.0, abs(w["trim_v_um"] - 1200.0) - 150.0) / 250.0))
    marker_t = 75.0 * (1.0 + 0.7 * effect) * level_t * d["antigen_t"] * d["freeze_kept"] * d["bound_t"]
    marker_v = 75.0 * level_v * d["antigen_v"] * d["freeze_kept"] * d["bound_v"]
    tissue_t = max(0.0, w["section_t_um"]) * max(0.0, min(1.0, w["whole_t_frac"])) * max(0.0, min(1.0, w["retained_t_frac"]))
    tissue_v = max(0.0, w["section_v_um"]) * max(0.0, min(1.0, w["whole_v_frac"])) * max(0.0, min(1.0, w["retained_v_frac"]))
    sharpness = math.exp(-min(50.0, abs(w["focus_off_um"]) / 20.0))
    haze = max(0.0, w["mountant_glow_counts"]) + 600.0 * d["unwashed"]
    glow_t = tissue_t * (marker_t * sharpness + 6.0) + haze
    glow_v = tissue_v * (marker_v * sharpness + 6.0) + haze
    swapped = max(0.0, min(1.0, w["swapped_frac"]))
    shutter = max(0.0, w["exposure_ms"]) / 100.0
    base = w["camera_dark_counts"] + w["stray_light_counts"]
    lamp_t = max(0.0, w["lamp_t_frac"]) * shutter
    lamp_v = max(0.0, w["lamp_v_frac"]) * shutter
    image_t = max(0.0, min(4095.0, base + lamp_t * ((1.0 - swapped) * glow_t + swapped * glow_v)))
    image_v = max(0.0, min(4095.0, base + lamp_v * ((1.0 - swapped) * glow_v + swapped * glow_t)))
    net_t = max(1.0, image_t - d["dark_stored_counts"])
    net_v = max(1.0, image_v - d["dark_stored_counts"])
    return 100.0 * (net_t - net_v) / net_v


FLAT = 25.0
