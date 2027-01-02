NAME = "Slide scanner fluorescence run"
SUMMARY = "An automated slide scanner images eight stained tissue sections, treated and control, in a DAPI channel and a far-red antibody channel at 20x with one fixed exposure. Nuclei are outlined from DAPI, and the background-subtracted antibody signal in them is averaged over the outlined tissue. The result is the treated mean minus the control mean, in camera counts."
STEPS = [
    {"id": "s1", "does": "Switch on the scanner, warm up the LED source and select the far-red filter set"},
    {"id": "s2", "does": "Wipe the stained, labelled slides and load them into the rack"},
    {"id": "s3", "does": "Take preview images, read the barcodes and outline the tissue"},
    {"id": "s4", "does": "Build the focus map in the DAPI channel and apply the stored far-red focus offset"},
    {"id": "s5", "does": "Take a dark frame, set the fixed exposure and check it on the positive control slide"},
    {"id": "s6", "does": "Scan all slides in both channels"},
    {"id": "s7", "does": "Apply flat-field correction, stitch the tiles, align the channels and measure background on blank glass"},
    {"id": "s8", "does": "Segment the nuclei, group the slides and read treated minus control antibody signal"},
]

def start():
    w = {
        "led_output_err": 0.0,
        "led_power_mw": 0.0,
        "photodiode_err": 0.0,
        "filter_shift_nm": 0.0,
        "label_swap_frac": 0.0,
        "slide_tilt_um": 10.0,
        "coverslip_dev_um": 0.0,
        "coverslip_dirt_frac": 0.02,
        "bubble_frac": 0.01,
        "stain_left_frac": 1.0,
        "preview_lamp_rel": 1.0,
        "preview_off_mm": 0.0,
        "on_tissue_frac": 0.0,
        "tissue_area_mm2": 120.0,
        "autofocus_bias_um": 0.0,
        "focus_err_um": 0.0,
        "chroma_um": 1.2,
        "objective_dirt_frac": 0.02,
        "stage_z_drift_um": 0.0,
        "exposure_err": 0.0,
        "exposure_ms": 0.0,
        "camera_gain_rel": 1.0,
        "camera_offset_cts": 100.0,
        "room_leak_cts": 0.0,
        "chip_temp_c": -10.0,
        "pos_ctrl_rel": 1.0,
        "bleach_frac": 0.03,
        "tiles_dropped_frac": 0.0,
        "stage_step_err_frac": 0.0,
        "vignette_frac": 0.15,
        "channel_shift_px": 0.0,
        "stitch_err_px": 0.0,
        "bg_debris_cts": 0.0,
        "seg_miss_frac": 0.03,
        "group_mix_frac": 0.0,
        "mask_grow_px": 0.0,
    }
    d = {
        "led_set_mw": 40.0,
        "slides_listed": 8.0,
        "chroma_set_um": 1.2,
        "exposure_set_ms": 50.0,
        "dark_cts": 0.0,
        "overlap_set_frac": 0.1,
        "tiles_planned": 1500.0,
        "vignette_stored_frac": 0.15,
        "img_gain": 0.0,
        "img_base": 0.0,
        "img_tissue_seen": 0.0,
        "img_outline_filled": 0.0,
        "img_dapi_sharp": 0.0,
        "bg_treated_cts": 0.0,
        "bg_control_cts": 0.0,
        "align_factor": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["led_output_err", "led_power_mw", "photodiode_err", "filter_shift_nm"],
    "s2": ["label_swap_frac", "slide_tilt_um", "coverslip_dev_um", "coverslip_dirt_frac", "bubble_frac", "stain_left_frac"],
    "s3": ["preview_lamp_rel", "preview_off_mm", "on_tissue_frac", "tissue_area_mm2"],
    "s4": ["autofocus_bias_um", "focus_err_um", "chroma_um", "objective_dirt_frac", "stage_z_drift_um"],
    "s5": ["exposure_err", "exposure_ms", "camera_gain_rel", "camera_offset_cts", "room_leak_cts", "chip_temp_c", "pos_ctrl_rel"],
    "s6": ["bleach_frac", "tiles_dropped_frac", "stage_step_err_frac", "vignette_frac"],
    "s7": ["channel_shift_px", "stitch_err_px", "bg_debris_cts"],
    "s8": ["seg_miss_frac", "group_mix_frac", "mask_grow_px"],
}

TYPICAL = {
    "led_output_err": 0.02,
    "led_power_mw": 0.8,
    "photodiode_err": 0.02,
    "filter_shift_nm": 2.0,
    "label_swap_frac": 0.02,
    "slide_tilt_um": 10.0,
    "coverslip_dev_um": 5.0,
    "coverslip_dirt_frac": 0.02,
    "bubble_frac": 0.01,
    "stain_left_frac": 0.05,
    "preview_lamp_rel": 0.05,
    "preview_off_mm": 0.1,
    "on_tissue_frac": 0.02,
    "tissue_area_mm2": 8.0,
    "autofocus_bias_um": 0.3,
    "focus_err_um": 0.3,
    "chroma_um": 0.3,
    "objective_dirt_frac": 0.02,
    "stage_z_drift_um": 0.3,
    "exposure_err": 0.01,
    "exposure_ms": 0.5,
    "camera_gain_rel": 0.02,
    "camera_offset_cts": 3.0,
    "room_leak_cts": 3.0,
    "chip_temp_c": 0.5,
    "pos_ctrl_rel": 0.05,
    "bleach_frac": 0.02,
    "tiles_dropped_frac": 0.002,
    "stage_step_err_frac": 0.01,
    "vignette_frac": 0.02,
    "channel_shift_px": 0.5,
    "stitch_err_px": 0.5,
    "bg_debris_cts": 20.0,
    "seg_miss_frac": 0.02,
    "group_mix_frac": 0.02,
    "mask_grow_px": 0.5,
}

DRIFTS = ["led_power_mw", "stage_z_drift_um", "camera_offset_cts", "room_leak_cts", "chip_temp_c"]

def act_s1(w, d):
    w["led_power_mw"] = max(0.0, d["led_set_mw"] * (1.0 + w["led_output_err"]))

def check_s1(w, d, look):
    look("LED power from the built-in photodiode, mW", w["led_power_mw"] * (1.0 + w["photodiode_err"]), 36.0, 44.0)

def act_s2(w, d):
    pass

def check_s2(w, d, look):
    seated = d["slides_listed"] if abs(w["slide_tilt_um"]) < 300.0 else d["slides_listed"] - 1.0
    look("slides seated by the rack slot sensors", seated, d["slides_listed"], d["slides_listed"])

def act_s3(w, d):
    contrast = min(1.0, max(0.0, w["preview_lamp_rel"] / 0.6))
    w["on_tissue_frac"] = max(0.02, 0.96 * contrast)

def check_s3(w, d, look):
    read = d["slides_listed"] if w["preview_lamp_rel"] > 0.3 else 0.0
    look("barcodes read and matched to the slide list", read, d["slides_listed"], d["slides_listed"])
    outlined = w["tissue_area_mm2"] / max(0.02, w["on_tissue_frac"])
    look("outlined area per slide in the preview image, mm2", outlined, 80.0, 170.0)

def act_s4(w, d):
    w["focus_err_um"] = w["autofocus_bias_um"] + 0.03 * w["slide_tilt_um"]

def check_s4(w, d, look):
    z = (w["focus_err_um"] + w["stage_z_drift_um"]) / 2.0
    look("DAPI sharpness score at the focus points", 1.0 / (1.0 + z * z), 0.7, 1.01)
    look("focus map fit residual, um", 0.2 + 0.01 * abs(w["slide_tilt_um"]), 0.0, 1.0, stops=False)

def act_s5(w, d):
    w["exposure_ms"] = max(0.0, d["exposure_set_ms"] * (1.0 + w["exposure_err"]))
    warm = 2.0 ** min(20.0, max(-20.0, (w["chip_temp_c"] + 10.0) / 7.0))
    level = w["camera_offset_cts"] + w["room_leak_cts"] + warm * w["exposure_ms"] / 50.0
    d["dark_cts"] = min(65535.0, max(0.0, level))

def check_s5(w, d, look):
    look("dark frame mean, counts", d["dark_cts"], 80.0, 130.0)
    shift = w["filter_shift_nm"] / 25.0
    light = max(0.0, w["led_power_mw"]) / 40.0 * max(0.0, w["exposure_ms"]) / 50.0
    light = light * math.exp(-min(700.0, shift * shift))
    light = light * min(1.0, max(0.0, 1.0 - w["objective_dirt_frac"]))
    peak = d["dark_cts"] + 24000.0 * light * max(0.0, w["camera_gain_rel"]) * max(0.0, w["pos_ctrl_rel"])
    look("positive control slide histogram peak, counts", min(65535.0, peak), 16000.0, 40000.0)

def act_s6(w, d):
    shift = w["filter_shift_nm"] / 25.0
    z_dapi = w["focus_err_um"] + w["stage_z_drift_um"]
    z_red = (z_dapi + w["chroma_um"] - d["chroma_set_um"]) / 4.0
    glass = w["coverslip_dev_um"] / 40.0
    gain = 3000.0 * max(0.0, w["led_power_mw"]) / 40.0 * max(0.0, w["exposure_ms"]) / 50.0
    gain = gain * max(0.0, w["camera_gain_rel"]) * max(0.0, w["stain_left_frac"])
    gain = gain * math.exp(-min(700.0, shift * shift))
    gain = gain / (1.0 + z_red * z_red) / (1.0 + glass * glass)
    for key in ("coverslip_dirt_frac", "objective_dirt_frac", "bleach_frac"):
        gain = gain * min(1.0, max(0.0, 1.0 - w[key]))
    gain = gain * min(1.0, max(0.0, 1.0 - w["vignette_frac"] / 3.0))
    d["img_gain"] = min(1.0e9, gain)
    warm = 2.0 ** min(20.0, max(-20.0, (w["chip_temp_c"] + 10.0) / 7.0))
    base = w["camera_offset_cts"] + w["room_leak_cts"] + warm * max(0.0, w["exposure_ms"]) / 50.0
    d["img_base"] = min(65535.0, max(0.0, base))
    gap = min(1.0, max(0.0, w["stage_step_err_frac"] - d["overlap_set_frac"]))
    seen = max(0.0, 1.0 - abs(w["preview_off_mm"]) / 11.0) * (1.0 - gap)
    seen = seen * min(1.0, max(0.0, 1.0 - w["tiles_dropped_frac"]))
    seen = seen * min(1.0, max(0.0, 1.0 - w["bubble_frac"]))
    d["img_tissue_seen"] = seen
    d["img_outline_filled"] = seen * min(1.0, max(0.0, w["on_tissue_frac"]))
    z = z_dapi / 2.0
    d["img_dapi_sharp"] = 1.0 / (1.0 + z * z)

def check_s6(w, d, look):
    written = d["tiles_planned"] * min(1.0, max(0.0, 1.0 - w["tiles_dropped_frac"]))
    look("tiles written per slide in the scan log", written, 1485.0, 1500.0)
    look("camera chip temperature, C", w["chip_temp_c"], -12.0, -8.0)
    look("LED power from the photodiode at end of scan, mW", w["led_power_mw"] * (1.0 + w["photodiode_err"]), 36.0, 44.0, stops=False)

def act_s7(w, d):
    flat = max(0.1, 1.0 - d["vignette_stored_frac"] / 3.0)
    patch = (min(65535.0, d["img_base"] + 0.05 * d["img_gain"]) - d["dark_cts"]) / flat
    d["bg_control_cts"] = patch
    d["bg_treated_cts"] = patch + max(0.0, w["bg_debris_cts"])
    aligned = max(0.0, 1.0 - abs(w["channel_shift_px"]) / 25.0)
    joined = max(0.0, 1.0 - abs(w["stitch_err_px"]) / 50.0)
    d["align_factor"] = aligned * joined

def check_s7(w, d, look):
    look("stitching residual in the tile overlaps, px", 0.4 + abs(w["stitch_err_px"]), 0.0, 3.0)
    look("blank glass background on treated slides, counts", d["bg_treated_cts"], 0.0, 400.0, stops=False)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    found = min(1.0, max(0.0, 1.0 - w["seg_miss_frac"])) * d["img_dapi_sharp"]
    nuclei = 2500.0 * max(0.0, w["tissue_area_mm2"]) * d["img_tissue_seen"] * found
    look("nuclei counted per slide", nuclei, 150000.0, 400000.0, stops=False)

def result(w, d, effect):
    flat = max(0.1, 1.0 - d["vignette_stored_frac"] / 3.0)
    raw_control = min(65535.0, d["img_base"] + d["img_gain"] * 1.3)
    raw_treated = min(65535.0, d["img_base"] + d["img_gain"] * (1.3 + effect))
    control = (raw_control - d["dark_cts"]) / flat - d["bg_control_cts"]
    treated = (raw_treated - d["dark_cts"]) / flat - d["bg_treated_cts"]
    found = min(1.0, max(0.0, 1.0 - w["seg_miss_frac"])) * d["img_dapi_sharp"]
    grow = w["mask_grow_px"] / 10.0
    share = d["img_outline_filled"] * d["align_factor"] * found / (1.0 + grow * grow)
    labels = 1.0 - 2.0 * min(1.0, max(0.0, w["label_swap_frac"]))
    groups = 1.0 - 2.0 * min(1.0, max(0.0, w["group_mix_frac"]))
    return (treated - control) * share * labels * groups

FLAT = 1300.0
