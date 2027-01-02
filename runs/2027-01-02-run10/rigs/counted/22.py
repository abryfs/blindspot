NAME = "Paraffin embedding and microtome run"
SUMMARY = "A treated and a control piece of tissue are fixed, processed into paraffin, embedded side by side in one block, cut on a rotary microtome, mounted and stained with picrosirius red. A slide scanner measures the mean optical density of each piece. The result is the density of the treated piece minus that of the control piece."
STEPS = [
    {"id": "s1", "does": "Trim the treated and control tissue to 3 mm and put both into neutral buffered formalin for 24 h"},
    {"id": "s2", "does": "Lift the cassette out of formalin and run it through graded ethanol and xylene in the tissue processor"},
    {"id": "s3", "does": "Infiltrate with molten paraffin under vacuum in the processor retort"},
    {"id": "s4", "does": "Embed both pieces side by side in a mould at the embedding centre and set the block on the cold plate"},
    {"id": "s5", "does": "Clamp the chilled block in the microtome, face it and cut a ribbon at 4 um"},
    {"id": "s6", "does": "Float the ribbon on the warm water bath, pick it up on a coated slide and dry it in the oven"},
    {"id": "s7", "does": "Take the slide from the oven, dewax it, stain with picrosirius red, rinse and coverslip"},
    {"id": "s8", "does": "Take the white reference, scan the slide and read the optical density of treated minus control tissue"},
]


def start():
    w = {
        "formaldehyde_pct": 4.0,
        "formalin_ph": 7.0,
        "slice_mm": 3.0,
        "fix_h": 0.0,
        "last_ethanol_pct": 99.5,
        "dehydrate_min": 0.0,
        "xylene_ethanol_pct": 2.0,
        "clear_min": 0.0,
        "wax_c": 60.0,
        "wax_sensor_off_c": 0.0,
        "wax_melt_c": 56.0,
        "infiltrate_min": 0.0,
        "wax_solvent_pct": 1.0,
        "retort_kpa": 101.3,
        "embed_wax_c": 62.0,
        "tilt_deg": 0.0,
        "depth_diff_mm": 0.0,
        "cold_plate_c": -5.0,
        "block_c": 22.0,
        "feed_off_um": 0.0,
        "section_um": 0.0,
        "trimmed_mm": 0.0,
        "blade_edge_um": 0.3,
        "clearance_deg": 5.0,
        "bath_c": 42.0,
        "bath_sensor_off_c": 0.0,
        "oven_c": 60.0,
        "oven_sensor_off_c": 0.0,
        "dry_min": 0.0,
        "slide_adhesion": 0.95,
        "dewax_min": 0.0,
        "stain_pct": 0.1,
        "stain_ph": 2.0,
        "ph_meter_off": 0.0,
        "stain_min": 0.0,
        "wash_min": 0.0,
        "lamp_rel": 1.0,
        "white_dirt_frac": 0.0,
        "stray_frac": 0.01,
        "focus_off_um": 0.0,
        "region_on_glass_frac": 0.05,
    }
    d = {
        "fix_set_h": 24.0,
        "dehydrate_set_min": 60.0,
        "clear_set_min": 60.0,
        "cassettes_since_change": 120.0,
        "wax_set_c": 60.0,
        "infiltrate_set_min": 120.0,
        "vacuum_set_kpa": 70.0,
        "embed_set_c": 62.0,
        "cold_plate_set_c": -5.0,
        "section_set_um": 4.0,
        "trim_set_mm": 0.5,
        "blocks_on_blade": 3.0,
        "bath_set_c": 42.0,
        "oven_set_c": 60.0,
        "dry_set_min": 45.0,
        "dewax_set_min": 10.0,
        "stain_set_min": 60.0,
        "wash_set_min": 2.0,
        "fixed_frac": 0.0,
        "cleared_frac": 0.0,
        "infiltrated_frac": 0.0,
        "brittle_frac": 0.0,
        "fused_frac": 0.0,
        "intact_frac": 0.0,
        "treated_cut": 0.0,
        "control_cut": 0.0,
        "kept_frac": 0.0,
        "flat_frac": 0.0,
        "stain_yield": 0.0,
        "background_od": 0.0,
        "white_counts": 230.0,
    }
    return w, d


OWNS = {
    "s1": ["formaldehyde_pct", "formalin_ph", "slice_mm", "fix_h"],
    "s2": ["last_ethanol_pct", "dehydrate_min", "xylene_ethanol_pct", "clear_min"],
    "s3": ["wax_c", "wax_sensor_off_c", "wax_melt_c", "infiltrate_min", "wax_solvent_pct", "retort_kpa"],
    "s4": ["embed_wax_c", "tilt_deg", "depth_diff_mm", "cold_plate_c"],
    "s5": ["block_c", "feed_off_um", "section_um", "trimmed_mm", "blade_edge_um", "clearance_deg"],
    "s6": ["bath_c", "bath_sensor_off_c", "oven_c", "oven_sensor_off_c", "dry_min", "slide_adhesion"],
    "s7": ["dewax_min", "stain_pct", "stain_ph", "ph_meter_off", "stain_min", "wash_min"],
    "s8": ["lamp_rel", "white_dirt_frac", "stray_frac", "focus_off_um", "region_on_glass_frac"],
}

TYPICAL = {
    "formaldehyde_pct": 0.1,
    "formalin_ph": 0.1,
    "slice_mm": 0.3,
    "fix_h": 1.0,
    "last_ethanol_pct": 0.5,
    "dehydrate_min": 1.0,
    "xylene_ethanol_pct": 1.0,
    "clear_min": 1.0,
    "wax_c": 0.5,
    "wax_sensor_off_c": 0.5,
    "wax_melt_c": 0.5,
    "infiltrate_min": 2.0,
    "wax_solvent_pct": 0.5,
    "retort_kpa": 2.0,
    "embed_wax_c": 1.0,
    "tilt_deg": 3.0,
    "depth_diff_mm": 0.1,
    "cold_plate_c": 1.0,
    "block_c": 1.5,
    "feed_off_um": 0.2,
    "section_um": 0.3,
    "trimmed_mm": 0.05,
    "blade_edge_um": 0.1,
    "clearance_deg": 0.5,
    "bath_c": 1.0,
    "bath_sensor_off_c": 0.5,
    "oven_c": 1.0,
    "oven_sensor_off_c": 1.0,
    "dry_min": 2.0,
    "slide_adhesion": 0.03,
    "dewax_min": 0.5,
    "stain_pct": 0.005,
    "stain_ph": 0.1,
    "ph_meter_off": 0.05,
    "stain_min": 1.0,
    "wash_min": 0.2,
    "lamp_rel": 0.01,
    "white_dirt_frac": 0.01,
    "stray_frac": 0.005,
    "focus_off_um": 0.5,
    "region_on_glass_frac": 0.02,
}

DRIFTS = ["wax_c", "retort_kpa", "cold_plate_c", "block_c", "bath_c", "oven_c", "lamp_rel", "focus_off_um"]

LIMITS = {
    "formaldehyde_pct": [0.0, 40.0],
    "formalin_ph": [0.0, 14.0],
    "slice_mm": [0.0, 20.0],
    "fix_h": [0.0, 1000.0],
    "last_ethanol_pct": [0.0, 100.0],
    "dehydrate_min": [0.0, 1000.0],
    "xylene_ethanol_pct": [0.0, 100.0],
    "clear_min": [0.0, 1000.0],
    "wax_c": [15.0, 80.0],
    "wax_sensor_off_c": [-20.0, 20.0],
    "wax_melt_c": [40.0, 70.0],
    "infiltrate_min": [0.0, 2000.0],
    "wax_solvent_pct": [0.0, 100.0],
    "retort_kpa": [0.0, 106.0],
    "embed_wax_c": [15.0, 80.0],
    "tilt_deg": [-90.0, 90.0],
    "depth_diff_mm": [-10.0, 10.0],
    "cold_plate_c": [-20.0, 30.0],
    "block_c": [-20.0, 40.0],
    "feed_off_um": [-20.0, 20.0],
    "section_um": [0.0, 60.0],
    "trimmed_mm": [0.0, 15.0],
    "blade_edge_um": [0.0, 50.0],
    "clearance_deg": [-10.0, 30.0],
    "bath_c": [10.0, 80.0],
    "bath_sensor_off_c": [-20.0, 20.0],
    "oven_c": [15.0, 100.0],
    "oven_sensor_off_c": [-30.0, 30.0],
    "dry_min": [0.0, 2000.0],
    "slide_adhesion": [0.0, 1.0],
    "dewax_min": [0.0, 500.0],
    "stain_pct": [0.0, 5.0],
    "stain_ph": [0.0, 14.0],
    "ph_meter_off": [-7.0, 7.0],
    "stain_min": [0.0, 1000.0],
    "wash_min": [0.0, 500.0],
    "lamp_rel": [0.0, 2.0],
    "white_dirt_frac": [0.0, 1.0],
    "stray_frac": [0.0, 1.0],
    "focus_off_um": [-500.0, 500.0],
    "region_on_glass_frac": [0.0, 1.0],
}


def act_s1(w, d):
    w["fix_h"] = d["fix_set_h"]


def check_s1(w, d, look):
    look("tissue thickness against a ruler, mm", round(w["slice_mm"] * 2.0) / 2.0, 2.0, 4.0)
    look("formalin pH by indicator strip", round(w["formalin_ph"] * 2.0) / 2.0, 6.5, 7.5)


def act_s2(w, d):
    hours = max(0.0, w["fix_h"])
    half = 0.5 * min(100.0, max(0.1, w["slice_mm"]))
    reach = min(1.0, 0.78 * math.sqrt(hours) / half)
    ph_gap = (w["formalin_ph"] - 7.0) / 3.0
    speed = max(0.0, w["formaldehyde_pct"]) / 4.0 * math.exp(-ph_gap * ph_gap)
    bound = 1.0 - math.exp(-hours * speed / 6.0)
    masked = 1.0 / (1.0 + max(0.0, hours - 72.0) / 300.0)
    d["fixed_frac"] = reach * bound * masked
    w["dehydrate_min"] = d["dehydrate_set_min"]
    w["clear_min"] = d["clear_set_min"]


def check_s2(w, d, look):
    look("time in formalin from the times written on the pot, h", w["fix_h"], 18.0, 48.0)
    look("cassettes since reagent change, processor counter", d["cassettes_since_change"], 0.0, 300.0)
    look("ethanol station time in the processor log, min", w["dehydrate_min"], 50.0, 75.0, stops=False)
    look("xylene station time in the processor log, min", w["clear_min"], 50.0, 75.0, stops=False)


def act_s3(w, d):
    size = min(100.0, max(0.1, w["slice_mm"])) / 3.0
    tau = 12.0 * size * size
    ethanol = min(100.0, max(0.0, w["last_ethanol_pct"]))
    carried = min(100.0, max(0.0, w["xylene_ethanol_pct"]))
    water = (1.0 - ethanol / 100.0) + math.exp(-max(0.0, w["dehydrate_min"]) / tau)
    alcohol = carried / 100.0 + math.exp(-max(0.0, w["clear_min"]) / tau)
    d["cleared_frac"] = max(0.0, 1.0 - 3.0 * water) * max(0.0, 1.0 - 1.5 * alcohol)
    w["wax_c"] = min(80.0, max(15.0, d["wax_set_c"] - w["wax_sensor_off_c"]))
    w["retort_kpa"] = max(0.0, 101.3 - d["vacuum_set_kpa"])
    w["infiltrate_min"] = d["infiltrate_set_min"]


def check_s3(w, d, look):
    look("wax bath display, C", w["wax_c"] + w["wax_sensor_off_c"], 58.0, 62.0)
    look("retort vacuum gauge, kPa below room pressure", 101.3 - w["retort_kpa"], 60.0, 80.0)


def act_s4(w, d):
    size = min(100.0, max(0.1, w["slice_mm"])) / 3.0
    minutes = max(0.0, w["infiltrate_min"])
    above = w["wax_c"] - w["wax_melt_c"]
    molten = 1.0 / (1.0 + math.exp(max(-50.0, min(50.0, (1.5 - above) / 0.5))))
    tau = 25.0 * size * size * (0.5 + max(0.0, w["retort_kpa"]) / 60.0)
    soaked = 1.0 - math.exp(-minutes / tau)
    soft = 1.0 - min(1.0, max(0.0, w["wax_solvent_pct"]) / 50.0)
    d["infiltrated_frac"] = d["cleared_frac"] * molten * soaked * soft
    d["brittle_frac"] = min(1.0, max(0.0, w["wax_c"] - 64.0) / 12.0 * minutes / 120.0)
    w["embed_wax_c"] = d["embed_set_c"]
    w["cold_plate_c"] = d["cold_plate_set_c"]


def check_s4(w, d, look):
    look("wax bath temperature in the processor log at the end of infiltration, C", w["wax_c"] + w["wax_sensor_off_c"], 58.0, 62.0)
    look("retort vacuum in the processor log at the end of infiltration, kPa below room pressure", 101.3 - w["retort_kpa"], 60.0, 80.0, stops=False)
    look("infiltration time in the processor log, min", w["infiltrate_min"], 100.0, 150.0, stops=False)
    look("embedding centre wax display, C", w["embed_wax_c"], 58.0, 65.0)
    look("cold plate display, C", w["cold_plate_c"], -8.0, -2.0)


def act_s5(w, d):
    above = w["embed_wax_c"] - w["wax_melt_c"]
    d["fused_frac"] = 1.0 / (1.0 + math.exp(max(-50.0, min(50.0, (1.0 - above) / 0.8))))
    w["block_c"] = min(40.0, max(-20.0, w["cold_plate_c"] + 8.0))
    w["section_um"] = min(60.0, max(0.0, d["section_set_um"] + w["feed_off_um"]))
    w["trimmed_mm"] = d["trim_set_mm"]


def check_s5(w, d, look):
    treated = w["trimmed_mm"] - max(0.0, w["depth_diff_mm"])
    control = w["trimmed_mm"] - max(0.0, -w["depth_diff_mm"])
    shown = 0.0
    if 0.0 < treated < w["slice_mm"]:
        shown += 1.0
    if 0.0 < control < w["slice_mm"]:
        shown += 1.0
    look("tissue pieces seen in the faced block", shown, 2.0, 2.0)
    look("section thickness shown on the microtome, um", d["section_set_um"], 3.0, 5.0)
    look("clearance angle on the blade holder scale, degrees", round(w["clearance_deg"]), 3.0, 7.0)
    look("blocks cut on this part of the blade, by count", d["blocks_on_blade"], 0.0, 10.0, stops=False)


def act_s6(w, d):
    treated = w["trimmed_mm"] - max(0.0, w["depth_diff_mm"])
    control = w["trimmed_mm"] - max(0.0, -w["depth_diff_mm"])
    d["treated_cut"] = 1.0 if 0.0 < treated < w["slice_mm"] else 0.0
    d["control_cut"] = 1.0 if 0.0 < control < w["slice_mm"] else 0.0
    warm = max(0.0, w["block_c"] - 8.0) / 12.0
    firm = math.exp(-warm * warm)
    edge = max(0.0, w["blade_edge_um"]) / 2.0
    sharp = 1.0 / (1.0 + edge * edge)
    angle = (w["clearance_deg"] - 5.0) / 5.0
    clean = math.exp(-angle * angle)
    support = min(1.0, d["infiltrated_frac"] / 0.85)
    tissue = 0.4 + 0.6 * d["fixed_frac"]
    d["intact_frac"] = support * tissue * (1.0 - d["brittle_frac"]) * d["fused_frac"] * firm * sharp * clean
    w["bath_c"] = min(80.0, max(10.0, d["bath_set_c"] - w["bath_sensor_off_c"]))
    w["oven_c"] = min(100.0, max(15.0, d["oven_set_c"] - w["oven_sensor_off_c"]))
    w["dry_min"] = d["dry_set_min"]


def check_s6(w, d, look):
    look("water bath display, C", w["bath_c"] + w["bath_sensor_off_c"], 39.0, 45.0)
    look("slide oven display, C", w["oven_c"] + w["oven_sensor_off_c"], 56.0, 64.0)


def act_s7(w, d):
    gap = w["wax_melt_c"] - w["bath_c"]
    d["flat_frac"] = 1.0 / (1.0 + math.exp(max(-50.0, min(50.0, (gap - 22.0) / 2.0))))
    unmelted = 1.0 / (1.0 + math.exp(max(-50.0, min(50.0, 4.0 - gap))))
    heat = math.exp(max(-20.0, min(20.0, (w["oven_c"] - 60.0) / 14.4)))
    dried = 1.0 - math.exp(-max(0.0, w["dry_min"]) * heat / 12.0)
    held = min(1.0, max(0.0, w["slide_adhesion"])) * dried
    d["kept_frac"] = d["intact_frac"] * unmelted * held
    w["dewax_min"] = d["dewax_set_min"]
    w["stain_min"] = d["stain_set_min"]
    w["wash_min"] = d["wash_set_min"]


def check_s7(w, d, look):
    look("slide oven display when the slide is taken out, C", w["oven_c"] + w["oven_sensor_off_c"], 56.0, 64.0, stops=False)
    look("drying time by bench timer, min", w["dry_min"], 30.0, 90.0)
    look("picrosirius red pH on the pH meter", w["stain_ph"] + w["ph_meter_off"], 1.5, 2.5)
    look("staining time by bench timer, min", w["stain_min"], 55.0, 70.0)
    look("share of the section left on the slide, judged by eye", round(d["kept_frac"] * 10.0) / 10.0, 0.6, 1.0)


def act_s8(w, d):
    dewaxed = 1.0 - math.exp(-max(0.0, w["dewax_min"]) / 3.0)
    strength = max(0.0, w["stain_pct"]) / 0.1
    taken = 1.0 - math.exp(-max(0.0, w["stain_min"]) * strength / 15.0)
    acid = 1.0 / (1.0 + math.exp(max(-50.0, min(50.0, (w["stain_ph"] - 4.0) / 0.5))))
    d["stain_yield"] = dewaxed * taken * acid * (0.5 + 0.5 * d["fixed_frac"])
    d["background_od"] = min(3.0, 0.15 * strength * math.exp(-max(0.0, w["wash_min"]) / 0.5))
    white = 230.0 * max(0.0, w["lamp_rel"]) * (1.0 - min(1.0, max(0.0, w["white_dirt_frac"])))
    d["white_counts"] = min(255.0, max(1.0, white))


def check_s8(w, d, look):
    look("white reference level, camera counts", d["white_counts"], 200.0, 250.0)
    defocus = w["focus_off_um"] / 5.0
    look("scanner focus score, 0 to 1", math.exp(-defocus * defocus), 0.7, 1.0)
    look("tissue area found by the scanner, share of expected", d["kept_frac"], 0.5, 1.1, stops=False)


def result(w, d, effect):
    defocus = w["focus_off_um"] / 5.0
    blur = 0.5 * (1.0 - math.exp(-defocus * defocus))
    lamp = max(0.0, w["lamp_rel"])
    stray = min(1.0, max(0.0, w["stray_frac"]))
    plane = math.cos(math.radians(min(90.0, max(-90.0, w["tilt_deg"]))))
    thickness = max(0.0, w["section_um"]) / 4.0 * (1.0 + 0.5 * (1.0 - d["flat_frac"]))
    inside = 1.0 - min(1.0, max(0.0, w["region_on_glass_frac"]))
    covered = min(1.0, max(0.0, d["kept_frac"] * inside))
    glass_light = 10.0 ** (-min(6.0, max(0.0, d["background_od"])))
    densities = []
    for collagen, cut in ((0.30 + 0.25 * effect, d["treated_cut"]), (0.30, d["control_cut"])):
        true_od = collagen * thickness * d["stain_yield"] * plane * plane + d["background_od"]
        tissue_light = 10.0 ** (-min(6.0, max(0.0, true_od)))
        seen = tissue_light * (1.0 - blur) + glass_light * blur
        tissue_counts = min(255.0, max(1.0, 230.0 * lamp * (seen * (1.0 - stray) + stray)))
        glass_counts = min(255.0, max(1.0, 230.0 * lamp * (glass_light * (1.0 - stray) + stray)))
        tissue_od = math.log10(d["white_counts"] / tissue_counts)
        glass_od = math.log10(d["white_counts"] / glass_counts)
        share = covered * cut
        densities.append(share * tissue_od + (1.0 - share) * glass_od)
    return densities[0] - densities[1]


FLAT = 0.1
