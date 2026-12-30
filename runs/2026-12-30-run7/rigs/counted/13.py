NAME = "Slide tile scanner"
SUMMARY = "A motorised fluorescence microscope images a stained tissue section as a 10 by 10 grid of overlapping tiles and software stitches them into one mosaic. Marker-positive cells are counted inside a fixed-size region of the mosaic. The result is the number of labelled cells per square millimetre, which rises if the treatment works."
STEPS = [
    {"id": "s1", "does": "Warm up the lamp, record a dark frame and a flat-field image, and image the fluorescent reference slide"},
    {"id": "s2", "does": "Clip the stained slide into the stage insert"},
    {"id": "s3", "does": "Move the stage a known distance and compare the image shift with the stored pixel size and camera angle"},
    {"id": "s4", "does": "Home the stage and drive to the corner mark on the slide to confirm the scan origin"},
    {"id": "s5", "does": "Autofocus on the nuclear stain at three points, fit the focus plane and apply the stored marker channel offset"},
    {"id": "s6", "does": "Scan the grid of tiles and save the images"},
    {"id": "s7", "does": "Stitch the tiles by matching the image content of their overlaps"},
    {"id": "s8", "does": "Segment the mosaic and read the labelled cells per square millimetre in the counting region"}
]

def start():
    w = {
        "lamp_rel": 1.0,
        "cam_dark_counts": 100.0,
        "edge_falloff": 0.25,
        "stain_rel": 1.0,
        "glass_haze": 0.0,
        "slide_shift_um": 0.0,
        "slide_tilt_um": 0.0,
        "pixel_um": 0.65,
        "cam_angle_deg": 0.0,
        "stage_scale": 1.0,
        "home_off_um": 0.0,
        "chan_offset_um": 1.2,
        "focus_err_um": 0.0,
        "step_um": 0.0,
        "z_drift_um": 0.0,
        "tiles_saved": 0.0,
        "seam_err_px": 0.0,
        "detect_rel": 0.95,
        "debris_per_mm2": 3.0
    }
    d = {
        "dark_counts": 0.0,
        "flat_edge": 0.0,
        "pixel_um": 0.65,
        "cal_move_um": 200.0,
        "map_tilt_um": 0.0,
        "chan_offset_um": 1.2,
        "tile_px": 2048.0,
        "step_um": 1198.0,
        "tiles": 100.0,
        "max_shift_px": 60.0,
        "found_shift_px": 0.0,
        "threshold_counts": 600.0,
        "region_um": 8000.0
    }
    return w, d

OWNS = {
    "s1": ["lamp_rel", "cam_dark_counts", "edge_falloff"],
    "s2": ["stain_rel", "glass_haze", "slide_shift_um", "slide_tilt_um"],
    "s3": ["pixel_um", "cam_angle_deg", "stage_scale"],
    "s4": ["home_off_um"],
    "s5": ["chan_offset_um", "focus_err_um"],
    "s6": ["step_um", "z_drift_um", "tiles_saved"],
    "s7": ["seam_err_px"],
    "s8": ["detect_rel", "debris_per_mm2"]
}

TYPICAL = {
    "lamp_rel": 0.05,
    "cam_dark_counts": 3.0,
    "edge_falloff": 0.02,
    "stain_rel": 0.1,
    "glass_haze": 0.03,
    "slide_shift_um": 50.0,
    "slide_tilt_um": 5.0,
    "pixel_um": 0.003,
    "cam_angle_deg": 0.2,
    "stage_scale": 0.002,
    "home_off_um": 20.0,
    "chan_offset_um": 0.3,
    "focus_err_um": 0.5,
    "step_um": 2.0,
    "z_drift_um": 1.0,
    "tiles_saved": 1.0,
    "seam_err_px": 1.0,
    "detect_rel": 0.03,
    "debris_per_mm2": 1.0
}

DRIFTS = ["lamp_rel", "cam_dark_counts", "stain_rel", "slide_shift_um", "z_drift_um"]

def act_s1(w, d):
    d["dark_counts"] = w["cam_dark_counts"]
    d["flat_edge"] = w["edge_falloff"]

def check_s1(w, d, look):
    look("dark frame mean, counts", w["cam_dark_counts"], 85.0, 115.0)
    look("reference slide centre brightness, counts", min(65535.0, w["cam_dark_counts"] + 20000.0 * w["lamp_rel"]), 17000.0, 23000.0)
    look("flat-field edge falloff, fraction", w["edge_falloff"], 0.1, 0.4, stops=False)

def act_s2(w, d):
    pass

def act_s3(w, d):
    pass

def check_s3(w, d, look):
    pixel = max(0.01, w["pixel_um"])
    shift_px = d["cal_move_um"] * w["stage_scale"] / pixel
    look("pixel size from image shift over a commanded move, um", d["cal_move_um"] / max(0.001, abs(shift_px)), 0.63, 0.67)
    look("camera angle from direction of image shift, degrees", w["cam_angle_deg"], -1.0, 1.0)

def act_s4(w, d):
    pass

def check_s4(w, d, look):
    seen_px = (w["home_off_um"] + w["slide_shift_um"]) / max(0.01, w["pixel_um"])
    look("corner mark distance from crosshair, um", seen_px * d["pixel_um"], -300.0, 300.0)

def act_s5(w, d):
    d["map_tilt_um"] = w["slide_tilt_um"]
    w["focus_err_um"] = w["chan_offset_um"] - d["chan_offset_um"]

def check_s5(w, d, look):
    nuclear_err = w["focus_err_um"] - (w["chan_offset_um"] - d["chan_offset_um"])
    nuclear_err = max(-10000.0, min(10000.0, nuclear_err))
    haze = max(0.0, min(1.0, w["glass_haze"]))
    look("focus plane tilt from centre to edge, um", d["map_tilt_um"], -40.0, 40.0)
    look("autofocus contrast score on nuclear stain", 0.8 * (1.0 - haze) / (1.0 + (nuclear_err / 4.0) ** 2), 0.5, 1.0)

def act_s6(w, d):
    w["step_um"] = d["step_um"] * w["stage_scale"]
    w["tiles_saved"] = d["tiles"]

def check_s6(w, d, look):
    scale = w["stage_scale"]
    if abs(scale) < 0.001:
        scale = 0.001
    look("tile step from stage position readback, um", w["step_um"] / scale, 1188.0, 1208.0)
    look("tile files in the scan folder", w["tiles_saved"], 99.5, 100.5)
    lamp = max(0.0, min(100.0, w["lamp_rel"]))
    stain = max(0.0, min(100.0, w["stain_rel"]))
    haze = max(0.0, min(1.0, w["glass_haze"]))
    defocus = max(-10000.0, min(10000.0, w["focus_err_um"] + w["z_drift_um"]))
    bright = 2000.0 * lamp * stain * (1.0 - haze) / (1.0 + (defocus / 4.0) ** 2)
    look("marker channel bright-cell level in centre tile, counts", min(65535.0, w["cam_dark_counts"] + bright), 1000.0, 6000.0, stops=False)

def act_s7(w, d):
    pixel = max(0.01, w["pixel_um"])
    shift = max(-1000000.0, min(1000000.0, w["step_um"] / pixel))
    angle = math.radians(max(-180.0, min(180.0, w["cam_angle_deg"])))
    expected = d["step_um"] / d["pixel_um"]
    along = shift * math.cos(angle)
    across = shift * math.sin(angle)
    miss = math.hypot(along - expected, across)
    overlap = d["tile_px"] - abs(along)
    d["found_shift_px"] = miss
    if miss <= d["max_shift_px"] and overlap > 40.0 and w["glass_haze"] < 0.8:
        w["seam_err_px"] = 0.5
    else:
        w["seam_err_px"] = max(0.5, miss)

def check_s7(w, d, look):
    seam = max(-1000000.0, min(1000000.0, w["seam_err_px"]))
    haze = max(0.0, min(1.0, w["glass_haze"]))
    look("mean overlap correlation reported by stitcher", 0.9 * (1.0 - haze) / (1.0 + (seam / 10.0) ** 2), 0.6, 1.0)
    look("mean tile displacement from expected grid, px", d["found_shift_px"], 0.0, 60.0, stops=False)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    ratio = max(0.01, min(100.0, w["pixel_um"] / d["pixel_um"]))
    tiles = max(0.0, min(1.0, w["tiles_saved"] / d["tiles"]))
    off = abs(w["home_off_um"] + w["slide_shift_um"])
    tissue = max(0.0, min(1.0, 1.0 - max(0.0, off - 1000.0) / d["region_um"]))
    haze = max(0.0, min(1.0, w["glass_haze"]))
    look("all nuclei per square mm in counting region", 1500.0 * ratio ** 2 * tiles * tissue * (1.0 - haze), 1100.0, 1900.0, stops=False)

def result(w, d, effect):
    lamp = max(0.0, min(100.0, w["lamp_rel"]))
    stain = max(0.0, min(100.0, w["stain_rel"]))
    haze = max(0.0, min(1.0, w["glass_haze"]))
    falloff = max(0.0, min(1.0, w["edge_falloff"]))
    edge = (1.0 - falloff) / max(0.05, 1.0 - d["flat_edge"])
    found = 0.0
    for pos in (-1.0, -0.5, 0.0, 0.5, 1.0):
        defocus = w["focus_err_um"] + w["z_drift_um"] + (w["slide_tilt_um"] - d["map_tilt_um"]) * pos
        defocus = max(-10000.0, min(10000.0, defocus))
        sharp = 1.0 / (1.0 + (defocus / 4.0) ** 2)
        for field in (1.0, edge):
            light = 2000.0 * lamp * stain * (1.0 - haze) * sharp * field
            level = min(65535.0, light + w["cam_dark_counts"]) - d["dark_counts"]
            if level > 1.0:
                found += 0.1 / (1.0 + (d["threshold_counts"] / level) ** 4)
    ratio = max(0.01, min(100.0, w["pixel_um"] / d["pixel_um"]))
    tiles = max(0.0, min(1.0, w["tiles_saved"] / d["tiles"]))
    off = abs(w["home_off_um"] + w["slide_shift_um"])
    tissue = max(0.0, min(1.0, 1.0 - max(0.0, off - 1000.0) / d["region_um"]))
    joined = 1.0 - 0.19 * min(1.0, abs(w["seam_err_px"]) / 15.0)
    detect = max(0.0, w["detect_rel"])
    cells = (40.0 + 60.0 * effect) * ratio ** 2 * tissue * joined * found * detect
    return tiles * (cells + max(0.0, w["debris_per_mm2"]))

FLAT = 65.0
