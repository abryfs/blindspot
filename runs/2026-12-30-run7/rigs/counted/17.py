NAME = "Cryostat sectioning and slide mounting"
SUMMARY = "Snap-frozen tissue blocks from treated and control animals are cut at 10 um in a cryostat, thaw-mounted on charged slides, fixed and stained for a marker by immunofluorescence. The slides are imaged on a widefield microscope. The result is the background-subtracted marker intensity of the treated sections divided by that of the control sections."

STEPS = [
    {"id": "s1", "does": "Embed the tissue in OCT and snap-freeze it in isopentane chilled to -60 C, then store at -80 C"},
    {"id": "s2", "does": "Set the cryostat chamber to -20 C and the specimen head to -18 C, mount the block and let it equilibrate for an hour"},
    {"id": "s3", "does": "Fit a disposable blade, align the anti-roll plate and trim the block to the target region"},
    {"id": "s4", "does": "Cut 10 um sections from the treated and control blocks"},
    {"id": "s5", "does": "Thaw-mount the sections on labelled, charged slides held at room temperature"},
    {"id": "s6", "does": "Air-dry the slides for 30 minutes and fix them for 10 minutes in cold acetone"},
    {"id": "s7", "does": "Dilute the primary antibody, incubate overnight, wash, and apply the fluorescent secondary"},
    {"id": "s8", "does": "Image the slides at fixed exposure and read the treated to control intensity ratio"},
]


def start():
    w = {
        "freeze_bath_c": 20.0,
        "bath_probe_off_c": 0.0,
        "chamber_c": 20.0,
        "chamber_sensor_off_c": 0.0,
        "head_c": 20.0,
        "head_sensor_off_c": 0.0,
        "block_c": -80.0,
        "blade_edge": 1.0,
        "antiroll_off_um": 0.0,
        "face_off_um": 0.0,
        "feed_err_um": 0.0,
        "section_um": 0.0,
        "section_intact": 0.0,
        "slide_c": 22.0,
        "slide_adhesion": 1.0,
        "fold_frac": 0.0,
        "swapped_frac": 0.0,
        "dry_min": 0.0,
        "fix_min": 0.0,
        "acetone_water_frac": 0.0,
        "pipette_gain": 1.0,
        "antibody_ug_ml": 0.0,
        "antibody_active": 1.0,
        "incubate_h": 0.0,
        "section_retained": 0.0,
        "lamp_rel": 1.0,
        "camera_offset_counts": 0.0,
        "focus_off_um": 0.0,
    }
    d = {
        "bath_target_c": -60.0,
        "store_c": -80.0,
        "chamber_set_c": -20.0,
        "head_set_c": -18.0,
        "equilibrate_min": 60.0,
        "set_um": 10.0,
        "slides_planned": 12.0,
        "slides_labelled": 0.0,
        "dry_set_min": 30.0,
        "fix_set_min": 10.0,
        "antibody_stock_ug_ml": 1000.0,
        "antibody_vol_ul": 4.0,
        "diluent_total_ul": 1000.0,
        "incubate_set_h": 16.0,
        "dark_counts": 100.0,
    }
    return w, d


OWNS = {
    "s1": ["freeze_bath_c", "bath_probe_off_c"],
    "s2": ["chamber_c", "chamber_sensor_off_c", "head_c", "head_sensor_off_c", "block_c"],
    "s3": ["blade_edge", "antiroll_off_um", "face_off_um"],
    "s4": ["feed_err_um", "section_um", "section_intact"],
    "s5": ["slide_c", "slide_adhesion", "fold_frac", "swapped_frac"],
    "s6": ["dry_min", "fix_min", "acetone_water_frac"],
    "s7": ["pipette_gain", "antibody_ug_ml", "antibody_active", "incubate_h", "section_retained"],
    "s8": ["lamp_rel", "camera_offset_counts", "focus_off_um"],
}

TYPICAL = {
    "freeze_bath_c": 3.0,
    "bath_probe_off_c": 1.5,
    "chamber_c": 1.0,
    "chamber_sensor_off_c": 1.0,
    "head_c": 1.0,
    "head_sensor_off_c": 1.0,
    "block_c": 1.0,
    "blade_edge": 0.05,
    "antiroll_off_um": 10.0,
    "face_off_um": 30.0,
    "feed_err_um": 0.5,
    "section_um": 0.7,
    "section_intact": 0.05,
    "slide_c": 2.0,
    "slide_adhesion": 0.05,
    "fold_frac": 0.03,
    "swapped_frac": 0.02,
    "dry_min": 3.0,
    "fix_min": 1.0,
    "acetone_water_frac": 0.01,
    "pipette_gain": 0.03,
    "antibody_ug_ml": 0.2,
    "antibody_active": 0.05,
    "incubate_h": 1.0,
    "section_retained": 0.04,
    "lamp_rel": 0.04,
    "camera_offset_counts": 4.0,
    "focus_off_um": 0.7,
}

DRIFTS = [
    "chamber_c",
    "head_c",
    "block_c",
    "blade_edge",
    "antiroll_off_um",
    "lamp_rel",
    "camera_offset_counts",
    "focus_off_um",
]


def act_s1(w, d):
    w["freeze_bath_c"] = d["bath_target_c"] - w["bath_probe_off_c"]


def check_s1(w, d, look):
    look("thermocouple in the isopentane, C", w["freeze_bath_c"] + w["bath_probe_off_c"], -75.0, -50.0)


def act_s2(w, d):
    w["chamber_c"] = d["chamber_set_c"] - w["chamber_sensor_off_c"]
    w["head_c"] = d["head_set_c"] - w["head_sensor_off_c"]
    left = math.exp(-d["equilibrate_min"] / 12.0)
    w["block_c"] = w["head_c"] + (d["store_c"] - w["head_c"]) * left


def check_s2(w, d, look):
    look("cryostat chamber display, C", w["chamber_c"] + w["chamber_sensor_off_c"], -22.0, -18.0)
    look("specimen head display, C", w["head_c"] + w["head_sensor_off_c"], -20.0, -16.0)


def act_s3(w, d):
    w["block_c"] = w["block_c"] + 0.5 * (w["head_c"] - w["block_c"])


def check_s3(w, d, look):
    region = max(0.0, 1.0 - abs(w["face_off_um"]) / 300.0)
    look("target region seen in a quick-stained trim section, fraction", region, 0.6, 1.0)


def act_s4(w, d):
    w["block_c"] = w["block_c"] + 0.5 * (w["head_c"] - w["block_c"])
    w["section_um"] = max(0.0, d["set_um"] + w["feed_err_um"])
    frozen_well = min(1.0, max(0.0, (-10.0 - w["freeze_bath_c"]) / 30.0))
    block_ok = min(1.0, max(0.0, 1.0 - (abs(w["block_c"] + 20.0) - 4.0) / 8.0))
    chamber_ok = min(1.0, max(0.0, 1.0 - (abs(w["chamber_c"] + 20.0) - 4.0) / 8.0))
    plate_ok = min(1.0, max(0.0, 1.0 - (abs(w["antiroll_off_um"]) - 20.0) / 80.0))
    edge = min(1.0, max(0.0, w["blade_edge"]))
    w["section_intact"] = frozen_well * block_ok * chamber_ok * plate_ok * edge


def check_s4(w, d, look):
    look("section thickness on the cryostat display, um", d["set_um"], 10.0, 10.0)
    look("cryostat chamber display while cutting, C", w["chamber_c"] + w["chamber_sensor_off_c"], -23.0, -17.0)
    look("specimen head display while cutting, C", w["head_c"] + w["head_sensor_off_c"], -21.0, -15.0, stops=False)
    look("section whole and flat on the plate by eye, fraction", w["section_intact"], 0.7, 1.0)


def act_s5(w, d):
    d["slides_labelled"] = d["slides_planned"]


def check_s5(w, d, look):
    look("labelled slides counted against the section log", d["slides_labelled"], 12.0, 12.0)
    look("folded area of mounted sections by eye, fraction", w["fold_frac"], 0.0, 0.2)


def act_s6(w, d):
    w["dry_min"] = d["dry_set_min"]
    w["fix_min"] = d["fix_set_min"]


def check_s6(w, d, look):
    look("drying time by the bench clock, min", w["dry_min"], 20.0, 60.0)
    look("fixing time by the bench clock, min", w["fix_min"], 8.0, 15.0)


def act_s7(w, d):
    w["antibody_ug_ml"] = d["antibody_stock_ug_ml"] * d["antibody_vol_ul"] * w["pipette_gain"] / d["diluent_total_ul"]
    w["incubate_h"] = d["incubate_set_h"]
    melted = min(1.0, max(0.0, w["slide_c"] / 10.0))
    not_cooked = min(1.0, max(0.0, 1.0 - (w["slide_c"] - 40.0) / 30.0))
    grip = min(1.0, max(0.0, w["slide_adhesion"]))
    dried = min(1.0, max(0.0, w["dry_min"] / 20.0))
    fixed = min(1.0, max(0.0, w["fix_min"] / 5.0))
    acetone_ok = min(1.0, max(0.0, 1.0 - (w["acetone_water_frac"] - 0.05) / 0.3))
    w["section_retained"] = melted * not_cooked * grip * dried * fixed * acetone_ok


def check_s7(w, d, look):
    look("incubation time from the notebook, h", w["incubate_h"], 12.0, 20.0, stops=False)
    look("tissue still on the slides after washing by eye, fraction", w["section_retained"], 0.7, 1.0)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    lamp = max(0.0, w["lamp_rel"])
    base = d["dark_counts"] + w["camera_offset_counts"]
    ref = min(4095.0, max(0.0, base + 2000.0 * lamp))
    blank = min(4095.0, max(0.0, base + 20.0 + 200.0 * lamp))
    look("fluorescent reference slide, camera counts", ref, 1700.0, 2500.0)
    look("no-primary control slide, camera counts", blank, 200.0, 450.0, stops=False)


def result(w, d, effect):
    region = max(0.0, 1.0 - abs(w["face_off_um"]) / 300.0)
    marker_treated = 1.0 + 1.5 * effect * region
    marker_control = 1.0
    x = min(1.0, max(0.0, w["swapped_frac"]))
    in_treated = marker_treated * (1.0 - x) + marker_control * x
    in_control = marker_control * (1.0 - x) + marker_treated * x

    thickness = min(3.0, max(0.0, w["section_um"] / 10.0))
    intact = min(1.0, max(0.0, w["section_intact"]))
    unfolded = min(1.0, max(0.0, 1.0 - w["fold_frac"]))
    retained = min(1.0, max(0.0, w["section_retained"]))
    conc = min(1.0e6, max(0.0, w["antibody_ug_ml"]))
    active = min(1.0, max(0.0, w["antibody_active"]))
    bound = (conc * active / (conc * active + 2.0)) / (4.0 / 6.0)
    hours = min(1000.0, max(0.0, w["incubate_h"]))
    reached = (1.0 - math.exp(-hours / 4.0)) / (1.0 - math.exp(-4.0))
    sharp = min(1.0, max(0.0, 1.0 - (abs(w["focus_off_um"]) - 2.0) / 15.0))
    stain = thickness * intact * unfolded * retained * bound * reached * sharp

    lamp = min(1.0e6, max(0.0, w["lamp_rel"]))
    glow = 200.0 + 10.0 * max(0.0, conc - 4.0)
    base = d["dark_counts"] + w["camera_offset_counts"] + 20.0
    treated = min(4095.0, max(0.0, base + lamp * (glow + 400.0 * stain * in_treated)))
    control = min(4095.0, max(0.0, base + lamp * (glow + 400.0 * stain * in_control)))
    top = max(0.0, treated - d["dark_counts"])
    bottom = max(1.0, control - d["dark_counts"])
    return top / bottom


FLAT = 1.5
