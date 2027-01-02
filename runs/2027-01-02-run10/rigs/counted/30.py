NAME = "Gel documentation and band quantification"
SUMMARY = "An ethidium bromide stained DNA gel is imaged on a UV transilluminator with a cooled camera, and the bands are boxed and integrated in software. The target band in the treated and control lanes is divided by the reference band in the same lane. The result is the treated over control fold change."
STEPS = [
    {"id": "s1", "does": "Stain the gel in ethidium bromide for 30 minutes and destain in water for 20 minutes"},
    {"id": "s2", "does": "Switch on the camera, cool the sensor to -30 C and take a bias frame"},
    {"id": "s3", "does": "Lay the gel on the transilluminator, centre and focus it under white light, and close the door"},
    {"id": "s4", "does": "Put the emission filter in place, switch on the UV lamp and let it warm up for 5 minutes"},
    {"id": "s5", "does": "Take a UV preview and let the software choose the exposure from the brightest pixel"},
    {"id": "s6", "does": "Acquire and save the image"},
    {"id": "s7", "does": "Apply the stored flat field, draw the band boxes and set the local background"},
    {"id": "s8", "does": "Assign the lanes, normalise to the reference band and read the fold change"},
]
FLAT = 1.6

def start():
    w = {
        "stain_stock_mg_ml": 10.0,
        "stain_pipette_off_ul": 0.0,
        "stain_time_off_min": 0.0,
        "destain_time_off_min": 0.0,
        "band_dye_rel": 0.0,
        "gel_bg_dye_rel": 0.0,
        "sensor_c": 22.0,
        "sensor_therm_off_c": 0.0,
        "bias_counts": 100.0,
        "camera_gain_rel": 1.0,
        "camera_nonlin": 0.0,
        "gel_x_off_mm": 0.0,
        "gel_y_off_mm": 0.0,
        "focus_off_mm": 0.0,
        "aperture_rel": 1.0,
        "bubble_frac": 0.0,
        "lint_ng": 0.0,
        "door_gap_mm": 0.0,
        "lamp_tube_rel": 1.0,
        "warmup_off_min": 0.0,
        "lamp_rel": 0.0,
        "lamp_tilt_rel": 0.0,
        "filter_leak_rel": 0.002,
        "ladder_ng": 80.0,
        "glare_cps": 0.0,
        "preview_uv_s": 20.0,
        "shutter_lag_s": 0.0,
        "vibration_mm": 0.0,
        "residual_image_counts": 0.0,
        "lens_vignette_rel": 0.2,
        "box_y_off_mm": 0.0,
        "box_half_off_mm": 0.0,
        "flat_dust_rel": 0.0,
        "ring_smear_counts": 0.0,
        "load_treated_ul": 10.0,
        "load_control_ul": 10.0,
        "ref_comigrant_ng": 0.0,
        "lane_label_swap": 0.0,
    }
    d = {
        "stain_set_ul": 5.0,
        "bath_ml": 100.0,
        "stain_set_min": 30.0,
        "destain_set_min": 20.0,
        "sensor_set_c": -30.0,
        "warmup_set_min": 5.0,
        "target_counts": 45900.0,
        "preview_peak_cps": 0.0,
        "exposure_s": 0.0,
        "flat_vignette": 0.2,
        "box_half_set_mm": 4.0,
        "per_ng_tt": 0.0,
        "per_ng_tc": 0.0,
        "per_ng_rt": 0.0,
        "per_ng_rc": 0.0,
        "im_base": 0.0,
        "im_residual": 0.0,
        "im_nonlin": 0.0,
        "im_sigma_mm": 1.5,
        "im_x_mm": 0.0,
        "im_y_mm": 0.0,
        "im_lint_ng": 0.0,
        "im_peak": 0.0,
        "header_c": 0.0,
        "scale_tt": 0.0,
        "scale_tc": 0.0,
        "scale_rt": 0.0,
        "scale_rc": 0.0,
        "ring_extra": 0.0,
        "ref_treated": 0.0,
        "ref_control": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["stain_stock_mg_ml", "stain_pipette_off_ul", "stain_time_off_min", "destain_time_off_min", "band_dye_rel", "gel_bg_dye_rel"],
    "s2": ["sensor_c", "sensor_therm_off_c", "bias_counts", "camera_gain_rel", "camera_nonlin"],
    "s3": ["gel_x_off_mm", "gel_y_off_mm", "focus_off_mm", "aperture_rel", "bubble_frac", "lint_ng", "door_gap_mm"],
    "s4": ["lamp_tube_rel", "warmup_off_min", "lamp_rel", "lamp_tilt_rel", "filter_leak_rel"],
    "s5": ["ladder_ng", "glare_cps", "preview_uv_s", "lens_vignette_rel"],
    "s6": ["shutter_lag_s", "vibration_mm", "residual_image_counts"],
    "s7": ["box_y_off_mm", "box_half_off_mm", "flat_dust_rel", "ring_smear_counts"],
    "s8": ["load_treated_ul", "load_control_ul", "ref_comigrant_ng", "lane_label_swap"],
}

TYPICAL = {
    "stain_stock_mg_ml": 0.5,
    "stain_pipette_off_ul": 0.1,
    "stain_time_off_min": 2.0,
    "destain_time_off_min": 2.0,
    "band_dye_rel": 0.05,
    "gel_bg_dye_rel": 0.1,
    "sensor_c": 0.5,
    "sensor_therm_off_c": 0.5,
    "bias_counts": 3.0,
    "camera_gain_rel": 0.02,
    "camera_nonlin": 0.01,
    "gel_x_off_mm": 2.0,
    "gel_y_off_mm": 2.0,
    "focus_off_mm": 1.0,
    "aperture_rel": 0.05,
    "bubble_frac": 0.03,
    "lint_ng": 0.5,
    "door_gap_mm": 0.3,
    "lamp_tube_rel": 0.05,
    "warmup_off_min": 0.5,
    "lamp_rel": 0.03,
    "lamp_tilt_rel": 0.03,
    "filter_leak_rel": 0.001,
    "ladder_ng": 4.0,
    "glare_cps": 200.0,
    "preview_uv_s": 5.0,
    "lens_vignette_rel": 0.02,
    "shutter_lag_s": 0.02,
    "vibration_mm": 0.1,
    "residual_image_counts": 50.0,
    "box_y_off_mm": 0.3,
    "box_half_off_mm": 0.3,
    "flat_dust_rel": 0.02,
    "ring_smear_counts": 100.0,
    "load_treated_ul": 0.3,
    "load_control_ul": 0.3,
    "ref_comigrant_ng": 0.5,
    "lane_label_swap": 0.02,
}

DRIFTS = ["band_dye_rel", "gel_bg_dye_rel", "sensor_c", "bias_counts", "gel_x_off_mm", "gel_y_off_mm", "bubble_frac", "door_gap_mm", "lamp_rel"]

LIMITS = {
    "stain_stock_mg_ml": [0.0, 20.0],
    "stain_pipette_off_ul": [-5.0, 15.0],
    "stain_time_off_min": [-30.0, 1000.0],
    "destain_time_off_min": [-20.0, 1000.0],
    "band_dye_rel": [0.0, 1.6],
    "gel_bg_dye_rel": [0.0, 40.0],
    "sensor_c": [-45.0, 45.0],
    "sensor_therm_off_c": [-15.0, 60.0],
    "bias_counts": [0.0, 65535.0],
    "camera_gain_rel": [0.0, 3.0],
    "camera_nonlin": [-0.5, 0.5],
    "gel_x_off_mm": [-120.0, 120.0],
    "gel_y_off_mm": [-120.0, 120.0],
    "focus_off_mm": [-100.0, 100.0],
    "aperture_rel": [0.0, 4.0],
    "bubble_frac": [0.0, 1.0],
    "lint_ng": [0.0, 200.0],
    "door_gap_mm": [0.0, 300.0],
    "lamp_tube_rel": [0.0, 1.5],
    "warmup_off_min": [-5.0, 120.0],
    "lamp_rel": [0.0, 1.5],
    "lamp_tilt_rel": [-1.0, 1.0],
    "filter_leak_rel": [0.0, 1.0],
    "ladder_ng": [0.0, 1000.0],
    "glare_cps": [0.0, 1000000.0],
    "preview_uv_s": [0.0, 3600.0],
    "lens_vignette_rel": [0.0, 1.0],
    "shutter_lag_s": [-60.0, 60.0],
    "vibration_mm": [0.0, 20.0],
    "residual_image_counts": [0.0, 65535.0],
    "box_y_off_mm": [-60.0, 60.0],
    "box_half_off_mm": [-4.0, 30.0],
    "flat_dust_rel": [0.0, 0.95],
    "ring_smear_counts": [0.0, 65535.0],
    "load_treated_ul": [0.0, 25.0],
    "load_control_ul": [0.0, 25.0],
    "ref_comigrant_ng": [0.0, 200.0],
    "lane_label_swap": [0.0, 1.0],
}

def act_s1(w, d):
    ul = max(0.0, d["stain_set_ul"] + w["stain_pipette_off_ul"])
    conc = max(0.0, w["stain_stock_mg_ml"]) * ul / max(1.0, d["bath_ml"])
    minutes = max(0.0, d["stain_set_min"] + w["stain_time_off_min"])
    wash = max(0.0, d["destain_set_min"] + w["destain_time_off_min"])
    soak = (1.0 - math.exp(-minutes / 10.0)) / (1.0 - math.exp(-3.0))
    bound = (conc / (conc + 0.25)) / (0.5 / 0.75)
    w["band_dye_rel"] = min(1.6, bound * soak * math.exp(-wash / 400.0))
    w["gel_bg_dye_rel"] = min(40.0, (conc / 0.5) * soak * math.exp(-wash / 15.0) / math.exp(-20.0 / 15.0))

def check_s1(w, d, look):
    look("bench timer at the end of staining, min", d["stain_set_min"] + w["stain_time_off_min"], 20.0, 45.0)
    look("bench timer at the end of destaining, min", d["destain_set_min"] + w["destain_time_off_min"], 10.0, 40.0)

def act_s2(w, d):
    w["sensor_c"] = max(-45.0, min(45.0, d["sensor_set_c"] + w["sensor_therm_off_c"]))

def check_s2(w, d, look):
    look("sensor temperature in the camera software, C", w["sensor_c"] - w["sensor_therm_off_c"], -32.0, -28.0)
    look("mean of the bias frame, counts", max(0.0, min(65535.0, w["bias_counts"])), 80.0, 130.0, stops=False)

def act_s3(w, d):
    pass

def check_s3(w, d, look):
    look("gel centre against the screen grid, left to right, mm", w["gel_x_off_mm"], -10.0, 10.0)
    look("gel centre against the screen grid, top to bottom, mm", w["gel_y_off_mm"], -10.0, 10.0)
    look("width of the well edge in the white light preview, mm", 0.2 + 0.1 * abs(w["focus_off_mm"]), 0.0, 0.7)
    look("door interlock switch, 1 is closed", 1.0 if w["door_gap_mm"] < 3.0 else 0.0, 1.0, 1.0)

def act_s4(w, d):
    minutes = max(0.0, d["warmup_set_min"] + w["warmup_off_min"])
    w["lamp_rel"] = max(0.0, min(1.5, w["lamp_tube_rel"] * (1.0 - 0.4 * math.exp(-minutes / 1.5))))

def check_s4(w, d, look):
    look("UV lamp indicator, 1 is lit", 1.0 if w["lamp_rel"] > 0.05 else 0.0, 1.0, 1.0)
    look("warm-up time on the bench timer, min", d["warmup_set_min"] + w["warmup_off_min"], 3.0, 30.0, stops=False)

def act_s5(w, d):
    px = -50.0 + w["gel_x_off_mm"]
    py = 10.0 + w["gel_y_off_mm"]
    lamp = max(0.0, w["lamp_rel"])
    optics = max(0.0, w["aperture_rel"]) * max(0.0, w["camera_gain_rel"])
    local = max(0.0, 1.0 + w["lamp_tilt_rel"] * px / 60.0) * max(0.0, 1.0 - w["lens_vignette_rel"] * (px * px + py * py) / 3600.0)
    if abs(px) > 65.0 or abs(py) > 50.0:
        local = 0.0
    blur = 0.1 * w["focus_off_mm"]
    spread = 2.25 / (2.25 + blur * blur)
    ladder = 150.0 * max(0.0, w["ladder_ng"]) * max(0.0, w["band_dye_rel"]) * lamp * optics * local * spread
    haze = optics * (lamp * (150.0 * max(0.0, w["gel_bg_dye_rel"]) + 20000.0 * max(0.0, w["filter_leak_rel"])) + 500.0 * max(0.0, w["door_gap_mm"]))
    dark = 5.0 * 2.0 ** (max(-60.0, min(60.0, w["sensor_c"] + 30.0)) / 7.0)
    d["preview_peak_cps"] = max(ladder, max(0.0, w["glare_cps"]) * optics * lamp) + haze + dark
    d["exposure_s"] = max(0.01, min(60.0, d["target_counts"] / max(1.0, d["preview_peak_cps"])))
    w["band_dye_rel"] = w["band_dye_rel"] * math.exp(-max(0.0, w["preview_uv_s"]) * lamp / 900.0)

def check_s5(w, d, look):
    look("exposure chosen by the software, s", d["exposure_s"], 0.5, 20.0)

def act_s6(w, d):
    seconds = max(0.0, d["exposure_s"] + w["shutter_lag_s"])
    lamp = max(0.0, w["lamp_rel"])
    optics = max(0.0, w["aperture_rel"]) * max(0.0, w["camera_gain_rel"])
    gx = w["gel_x_off_mm"]
    gy = w["gel_y_off_mm"]
    blur = 0.1 * w["focus_off_mm"]
    shake = w["vibration_mm"]
    variance = 2.25 + blur * blur + shake * shake
    spread = 2.25 / variance
    common = 150.0 * max(0.0, w["band_dye_rel"]) * lamp * optics * spread * seconds

    def per_ng(x, y):
        px = x + gx
        py = y + gy
        if abs(px) > 65.0 or abs(py) > 50.0:
            return 0.0
        tilt = max(0.0, 1.0 + w["lamp_tilt_rel"] * px / 60.0)
        lens = max(0.0, 1.0 - w["lens_vignette_rel"] * (px * px + py * py) / 3600.0)
        return common * tilt * lens

    bubble = max(0.0, min(1.0, w["bubble_frac"]))
    d["per_ng_tt"] = per_ng(20.0, 10.0) * (1.0 - 0.6 * bubble)
    d["per_ng_tc"] = per_ng(-20.0, 10.0)
    d["per_ng_rt"] = per_ng(20.0, -25.0)
    d["per_ng_rc"] = per_ng(-20.0, -25.0)
    haze = optics * (lamp * (150.0 * max(0.0, w["gel_bg_dye_rel"]) + 20000.0 * max(0.0, w["filter_leak_rel"])) + 500.0 * max(0.0, w["door_gap_mm"]))
    dark = 5.0 * 2.0 ** (max(-60.0, min(60.0, w["sensor_c"] + 30.0)) / 7.0)
    d["im_base"] = max(0.0, w["bias_counts"]) + (haze + dark) * seconds
    d["im_residual"] = max(0.0, w["residual_image_counts"])
    d["im_nonlin"] = max(-0.5, min(0.5, w["camera_nonlin"]))
    d["im_sigma_mm"] = math.sqrt(variance)
    d["im_x_mm"] = gx
    d["im_y_mm"] = gy
    d["im_lint_ng"] = max(0.0, w["lint_ng"])
    ladder = per_ng(-50.0, 10.0) * max(0.0, w["ladder_ng"])
    glare = max(0.0, w["glare_cps"]) * optics * lamp * seconds
    top = min(131070.0, d["im_base"] + max(ladder, glare))
    d["im_peak"] = max(0.0, min(65535.0, top * (1.0 - d["im_nonlin"] * min(1.0, top / 65535.0))))
    d["header_c"] = w["sensor_c"] - w["sensor_therm_off_c"]
    w["band_dye_rel"] = w["band_dye_rel"] * math.exp(-seconds * lamp / 900.0)

def check_s6(w, d, look):
    look("brightest pixel in the saved image, counts", d["im_peak"], 20000.0, 64000.0)
    look("background level between the lanes, counts", max(0.0, min(65535.0, d["im_base"])), 100.0, 8000.0, stops=False)
    look("sensor temperature in the image header, C", d["header_c"], -32.0, -28.0, stops=False)
    look("door interlock switch during the exposure, 1 is closed", 1.0 if w["door_gap_mm"] < 3.0 else 0.0, 1.0, 1.0)

def act_s7(w, d):
    half = max(0.0, d["box_half_set_mm"] + w["box_half_off_mm"])
    sigma = max(0.1, d["im_sigma_mm"])
    root = sigma * math.sqrt(2.0)
    widen = sigma * sigma / 2.25

    def caught(off):
        return max(0.0, 0.5 * (math.erf((half - off) / root) + math.erf((half + off) / root)))

    def flat(x, y):
        px = x + d["im_x_mm"]
        py = y + d["im_y_mm"]
        return 1.0 / max(0.05, 1.0 - d["flat_vignette"] * (px * px + py * py) / 3600.0)

    dust = 1.0 / max(0.05, 1.0 - max(0.0, w["flat_dust_rel"]))
    d["scale_tt"] = flat(20.0, 10.0) * dust * widen * caught(w["box_y_off_mm"])
    d["scale_tc"] = flat(-20.0, 10.0) * widen * caught(0.0)
    d["scale_rt"] = flat(20.0, -25.0) * widen * caught(0.0)
    d["scale_rc"] = flat(-20.0, -25.0) * widen * caught(0.0)
    d["ring_extra"] = max(0.0, w["ring_smear_counts"])

def check_s7(w, d, look):
    look("band peak to box centre in the lane profile, mm", w["box_y_off_mm"], -1.5, 1.5)
    look("box half height in the software table, mm", d["box_half_set_mm"] + w["box_half_off_mm"], 2.5, 6.0, stops=False)

def act_s8(w, d):
    def pixel(v):
        v = max(0.0, min(131070.0, v))
        return max(0.0, min(65535.0, v * (1.0 - d["im_nonlin"] * min(1.0, v / 65535.0))))

    ng_t = 3.0 * max(0.0, w["load_treated_ul"]) + max(0.0, w["ref_comigrant_ng"])
    ng_c = 3.0 * max(0.0, w["load_control_ul"])
    floor = pixel(d["im_base"])
    d["ref_treated"] = max(0.0, pixel(d["im_base"] + ng_t * d["per_ng_rt"]) - floor) * d["scale_rt"]
    d["ref_control"] = max(0.0, pixel(d["im_base"] + ng_c * d["per_ng_rc"]) - floor) * d["scale_rc"]

def check_s8(w, d, look):
    look("reference band, treated over control", d["ref_treated"] / max(20.0, d["ref_control"]), 0.7, 1.4)
    look("reference band volume in the control lane, counts", d["ref_control"], 2000.0, 60000.0, stops=False)

def result(w, d, effect):
    def pixel(v):
        v = max(0.0, min(131070.0, v))
        return max(0.0, min(65535.0, v * (1.0 - d["im_nonlin"] * min(1.0, v / 65535.0))))

    ng_t = 1.5 * (1.0 + 1.5 * effect) * max(0.0, w["load_treated_ul"]) + d["im_lint_ng"]
    ng_c = 1.5 * max(0.0, w["load_control_ul"])
    floor = pixel(d["im_base"])
    vol_t = max(0.0, pixel(d["im_base"] + ng_t * d["per_ng_tt"]) - floor - d["ring_extra"]) * d["scale_tt"]
    vol_c = max(0.0, pixel(d["im_base"] + ng_c * d["per_ng_tc"] + d["im_residual"]) - floor) * d["scale_tc"]
    norm_t = vol_t / max(20.0, d["ref_treated"])
    norm_c = vol_c / max(20.0, d["ref_control"])
    least = 20.0 / max(20.0, d["ref_control"])
    swap = max(0.0, min(1.0, w["lane_label_swap"]))
    row_t = (1.0 - swap) * norm_t + swap * norm_c
    row_c = (1.0 - swap) * norm_c + swap * norm_t
    return row_t / max(1e-9, least, row_c)
