NAME = "Automated immunostaining slide stainer"
SUMMARY = "Tissue sections from treated samples are baked, dewaxed, heat retrieved and stained for a marker with a primary antibody, an HRP polymer and DAB on an automated stainer. The coverslipped slide is scanned, and the result is the mean DAB optical density over the sample tissue. Marker raised by the treatment shows as a higher optical density."
STEPS = [
    {"id": "s1", "does": "Cut 4 um sections of sample and control tissue, mount them on a slide and put it in the 60 C oven"},
    {"id": "s2", "does": "Take the slide out after an hour, make up the wash buffer, and load slide, buffer and reagent vials on the stainer"},
    {"id": "s3", "does": "Dewax the slide, cover it with retrieval buffer and heat the slide pad to 97 C"},
    {"id": "s4", "does": "Hold for 20 minutes of antigen retrieval, then cool the pad to 37 C and rinse"},
    {"id": "s5", "does": "Dispense 100 ul of primary antibody on the slide and start the incubation"},
    {"id": "s6", "does": "End the incubation after 32 minutes, wash, block peroxidase and dispense the HRP polymer"},
    {"id": "s7", "does": "Wash off the polymer, develop with DAB for 8 minutes and rinse"},
    {"id": "s8", "does": "Counterstain with hematoxylin, dehydrate and coverslip"},
    {"id": "s9", "does": "Take the scanner white reference, scan the slide and read the mean DAB optical density of the sample tissue"}
]

def start():
    w = {
        "microtome_off_um": 0.0,
        "section_um": 0.0,
        "oven_c": 22.0,
        "oven_sensor_off_c": 0.0,
        "tissue_held": 1.0,
        "buffer_ph": 7.6,
        "ph_meter_off": 0.0,
        "ab_stock_ug_ml": 4.0,
        "ab_activity": 1.0,
        "vial_ab_ul": 2000.0,
        "vial_foam_ul": 0.0,
        "dewax_strength": 1.0,
        "wax_left": 1.0,
        "pad_c": 22.0,
        "pad_sensor_off_c": 0.0,
        "hold_clock_error_min": 0.0,
        "retrieval_ph": 9.0,
        "retrieval_evaporated": 0.05,
        "probe_delivery": 1.0,
        "ab_on_slide_ul": 0.0,
        "residual_buffer_ul": 300.0,
        "ab_spread": 0.98,
        "inc_clock_error_min": 0.0,
        "wash_line_kpa": 70.0,
        "wash_residual": 0.0,
        "polymer_activity": 1.0,
        "polymer_ul": 0.0,
        "peroxide_pct": 3.0,
        "dab_strength": 1.0,
        "dab_clock_error_min": 0.0,
        "background_od": 0.0,
        "hema_rate_od_min": 0.1,
        "hematoxylin_od": 0.0,
        "bubble_frac": 0.0,
        "lamp_level": 1.0,
        "white_patch_dirt": 0.0,
        "dark_counts": 5.0,
        "focus_error_um": 0.0,
        "unmix_leak": 0.05
    }
    d = {
        "section_set_um": 4.0,
        "oven_set_c": 60.0,
        "ph_target": 7.6,
        "ab_label_days_left": 120.0,
        "retrieval_set_c": 97.0,
        "retrieval_set_min": 20.0,
        "incubate_set_c": 37.0,
        "dispense_set_ul": 100.0,
        "incubate_set_min": 32.0,
        "dab_set_min": 8.0,
        "dab_mixed_min_ago": 10.0,
        "hema_set_min": 3.0,
        "dark_stored": 5.0,
        "antigen_left": 1.0,
        "hold_log_c": 0.0,
        "retrieved": 0.0,
        "dry_background": 0.0,
        "level_before_ul": 0.0,
        "primary_log_c": 0.0,
        "primary_bound": 0.0,
        "covered": 0.0,
        "stain_gain": 0.0,
        "white_counts": 0.0
    }
    return w, d

OWNS = {
    "s1": ["microtome_off_um", "section_um", "oven_c", "oven_sensor_off_c"],
    "s2": ["tissue_held", "buffer_ph", "ph_meter_off", "ab_stock_ug_ml", "ab_activity", "vial_ab_ul", "vial_foam_ul"],
    "s3": ["dewax_strength", "wax_left", "pad_c", "pad_sensor_off_c"],
    "s4": ["hold_clock_error_min", "retrieval_ph", "retrieval_evaporated"],
    "s5": ["probe_delivery", "ab_on_slide_ul", "residual_buffer_ul", "ab_spread"],
    "s6": ["inc_clock_error_min", "wash_line_kpa", "wash_residual", "polymer_activity", "polymer_ul", "peroxide_pct"],
    "s7": ["dab_strength", "dab_clock_error_min", "background_od"],
    "s8": ["hema_rate_od_min", "hematoxylin_od", "bubble_frac"],
    "s9": ["lamp_level", "white_patch_dirt", "dark_counts", "focus_error_um", "unmix_leak"]
}

TYPICAL = {
    "microtome_off_um": 0.3,
    "section_um": 0.3,
    "oven_c": 1.5,
    "oven_sensor_off_c": 1.0,
    "tissue_held": 0.03,
    "buffer_ph": 0.05,
    "ph_meter_off": 0.05,
    "ab_stock_ug_ml": 0.3,
    "ab_activity": 0.05,
    "vial_ab_ul": 50.0,
    "vial_foam_ul": 20.0,
    "dewax_strength": 0.03,
    "wax_left": 0.02,
    "pad_c": 0.7,
    "pad_sensor_off_c": 0.7,
    "hold_clock_error_min": 0.2,
    "retrieval_ph": 0.1,
    "retrieval_evaporated": 0.05,
    "probe_delivery": 0.03,
    "ab_on_slide_ul": 4.0,
    "residual_buffer_ul": 25.0,
    "ab_spread": 0.03,
    "inc_clock_error_min": 0.2,
    "wash_line_kpa": 4.0,
    "wash_residual": 0.01,
    "polymer_activity": 0.05,
    "polymer_ul": 4.0,
    "peroxide_pct": 0.2,
    "dab_strength": 0.05,
    "dab_clock_error_min": 0.1,
    "background_od": 0.01,
    "hema_rate_od_min": 0.01,
    "hematoxylin_od": 0.03,
    "bubble_frac": 0.01,
    "lamp_level": 0.02,
    "white_patch_dirt": 0.01,
    "dark_counts": 0.5,
    "focus_error_um": 0.5,
    "unmix_leak": 0.02
}

DRIFTS = ["oven_c", "tissue_held", "buffer_ph", "ab_activity", "vial_ab_ul", "vial_foam_ul", "pad_c", "pad_sensor_off_c", "ab_on_slide_ul", "residual_buffer_ul", "ab_spread", "wash_line_kpa", "polymer_activity", "dab_strength", "bubble_frac", "lamp_level", "dark_counts", "focus_error_um"]

LIMITS = {
    "microtome_off_um": [-4.0, 20.0],
    "section_um": [0.0, 30.0],
    "oven_c": [15.0, 100.0],
    "oven_sensor_off_c": [-40.0, 40.0],
    "tissue_held": [0.0, 1.0],
    "buffer_ph": [0.0, 14.0],
    "ph_meter_off": [-3.0, 3.0],
    "ab_stock_ug_ml": [0.0, 1000.0],
    "ab_activity": [0.0, 1.0],
    "vial_ab_ul": [0.0, 5000.0],
    "vial_foam_ul": [0.0, 3000.0],
    "dewax_strength": [0.0, 1.0],
    "wax_left": [0.0, 1.0],
    "pad_c": [15.0, 105.0],
    "pad_sensor_off_c": [-30.0, 30.0],
    "hold_clock_error_min": [-20.0, 120.0],
    "retrieval_ph": [0.0, 14.0],
    "retrieval_evaporated": [0.0, 1.0],
    "probe_delivery": [0.0, 2.0],
    "ab_on_slide_ul": [0.0, 300.0],
    "residual_buffer_ul": [0.0, 1500.0],
    "ab_spread": [0.0, 1.0],
    "inc_clock_error_min": [-32.0, 240.0],
    "wash_line_kpa": [0.0, 200.0],
    "wash_residual": [0.0, 1.0],
    "polymer_activity": [0.0, 1.0],
    "polymer_ul": [0.0, 300.0],
    "peroxide_pct": [0.0, 30.0],
    "dab_strength": [0.0, 3.0],
    "dab_clock_error_min": [-8.0, 60.0],
    "background_od": [0.0, 3.0],
    "hema_rate_od_min": [0.0, 1.0],
    "hematoxylin_od": [0.0, 3.0],
    "bubble_frac": [0.0, 1.0],
    "lamp_level": [0.0, 2.0],
    "white_patch_dirt": [0.0, 1.0],
    "dark_counts": [0.0, 255.0],
    "focus_error_um": [-100.0, 100.0],
    "unmix_leak": [-1.0, 1.0]
}

def act_s1(w, d):
    w["section_um"] = max(0.0, min(30.0, d["section_set_um"] + w["microtome_off_um"]))
    w["oven_c"] = max(15.0, min(100.0, d["oven_set_c"] - w["oven_sensor_off_c"]))

def check_s1(w, d, look):
    look("oven display after loading, C", w["oven_c"] + w["oven_sensor_off_c"], 57.0, 63.0)

def act_s2(w, d):
    t = max(15.0, min(100.0, w["oven_c"]))
    loosened = 0.02 * max(0.0, 52.0 - t)
    w["tissue_held"] = max(0.0, min(1.0, w["tissue_held"] * (0.98 - loosened)))
    d["antigen_left"] = max(0.0, min(1.0, 1.0 - 0.02 * max(0.0, t - 70.0)))
    w["buffer_ph"] = max(0.0, min(14.0, d["ph_target"] - w["ph_meter_off"]))

def check_s2(w, d, look):
    look("oven display at the end of the bake, C", w["oven_c"] + w["oven_sensor_off_c"], 57.0, 63.0)
    look("tissue present on the baked slide, judged by eye, fraction", w["tissue_held"], 0.8, 1.0)
    look("wash buffer on the bench pH meter, pH", w["buffer_ph"] + w["ph_meter_off"], 7.4, 7.8)
    look("antibody vial volume from the probe level sense, ul", w["vial_ab_ul"] + w["vial_foam_ul"], 300.0, 5500.0)
    look("days to expiry from the antibody barcode", d["ab_label_days_left"], 0.0, 1000.0)

def act_s3(w, d):
    strength = max(0.0, min(1.0, w["dewax_strength"]))
    w["wax_left"] = max(0.0, min(1.0, 1.0 - 0.98 * strength))
    w["pad_c"] = max(15.0, min(105.0, d["retrieval_set_c"] - w["pad_sensor_off_c"]))

def check_s3(w, d, look):
    look("slide pad thermistor at retrieval temperature, C", w["pad_c"] + w["pad_sensor_off_c"], 95.0, 99.0)

def act_s4(w, d):
    t = max(15.0, min(105.0, w["pad_c"]))
    minutes = max(0.0, min(1000.0, d["retrieval_set_min"] + w["hold_clock_error_min"]))
    rate = math.exp(0.0866 * (t - 97.0)) / 6.0
    ph_gap = (max(0.0, min(14.0, w["retrieval_ph"])) - 9.0) / 1.5
    dry = max(0.0, min(1.0, 2.0 * (w["retrieval_evaporated"] - 0.5)))
    d["hold_log_c"] = w["pad_c"] + w["pad_sensor_off_c"]
    d["retrieved"] = (1.0 - math.exp(-minutes * rate)) * math.exp(-ph_gap * ph_gap) * (1.0 - dry)
    d["dry_background"] = 0.3 * dry
    lifted = 0.03 * max(0.0, t - 99.0) + 0.005 * max(0.0, minutes - 40.0)
    w["tissue_held"] = max(0.0, min(1.0, w["tissue_held"] * max(0.0, 1.0 - lifted)))
    w["pad_c"] = max(15.0, min(105.0, d["incubate_set_c"] - w["pad_sensor_off_c"]))

def check_s4(w, d, look):
    look("pad temperature log over the retrieval hold, C", d["hold_log_c"], 95.0, 99.0)
    look("slide pad thermistor after cooling, C", w["pad_c"] + w["pad_sensor_off_c"], 35.0, 39.0)

def act_s5(w, d):
    d["level_before_ul"] = w["vial_ab_ul"] + w["vial_foam_ul"]
    held = max(0.0, min(5000.0, w["vial_ab_ul"]))
    wanted = max(0.0, min(300.0, d["dispense_set_ul"] * w["probe_delivery"]))
    taken = min(wanted, held)
    w["vial_ab_ul"] = held - taken
    w["ab_on_slide_ul"] = taken

def check_s5(w, d, look):
    look("fall in antibody vial level across the dispense, ul", d["level_before_ul"] - (w["vial_ab_ul"] + w["vial_foam_ul"]), 80.0, 120.0)
    look("slide pad thermistor at the start of incubation, C", w["pad_c"] + w["pad_sensor_off_c"], 35.0, 39.0)

def act_s6(w, d):
    t = max(15.0, min(105.0, w["pad_c"]))
    minutes = max(0.0, min(1000.0, d["incubate_set_min"] + w["inc_clock_error_min"]))
    volume = max(0.0, min(300.0, w["ab_on_slide_ul"]))
    pool = max(0.0, min(1500.0, w["residual_buffer_ul"]))
    stock = max(0.0, min(1000.0, w["ab_stock_ug_ml"])) * max(0.0, min(1.0, w["ab_activity"]))
    strength = stock * volume / max(1.0, volume + pool)
    rate = math.exp(0.0693 * (t - 37.0)) / 12.0
    intact = 1.0 / (1.0 + math.exp((t - 52.0) / 2.0))
    ph_gap = (max(0.0, min(14.0, w["buffer_ph"])) - 7.6) / 1.2
    d["primary_log_c"] = w["pad_c"] + w["pad_sensor_off_c"]
    d["primary_bound"] = strength / (strength + 0.4) * (1.0 - math.exp(-minutes * rate)) * intact * math.exp(-ph_gap * ph_gap)
    d["covered"] = max(0.0, min(1.0, w["ab_spread"]))
    pressure = max(1.0, min(200.0, w["wash_line_kpa"]))
    w["wash_residual"] = max(0.0, min(1.0, 0.02 * 70.0 / pressure))
    w["polymer_ul"] = max(0.0, min(300.0, d["dispense_set_ul"] * w["probe_delivery"]))

def check_s6(w, d, look):
    look("pad temperature log over the primary incubation, C", d["primary_log_c"], 35.0, 39.0)
    look("wash line pressure transducer, kPa", w["wash_line_kpa"], 50.0, 90.0)

def act_s7(w, d):
    t = max(15.0, min(105.0, w["pad_c"]))
    volume = max(0.0, min(300.0, w["polymer_ul"]))
    pool = max(0.0, min(1500.0, w["residual_buffer_ul"]))
    active = max(0.0, min(1.0, w["polymer_activity"])) / (1.0 + math.exp((t - 58.0) / 2.0))
    polymer = 4.0 * active * volume / max(1.0, volume + pool)
    labelled = polymer / (polymer + 0.3)
    minutes = max(0.0, min(1000.0, d["dab_set_min"] + w["dab_clock_error_min"]))
    dab = max(0.0, min(3.0, w["dab_strength"]))
    speed = math.exp(0.04 * (t - 37.0)) / 4.0
    developed = 1.0 - math.exp(-minutes * dab * speed)
    reachable = d["retrieved"] * d["antigen_left"] * (1.0 - max(0.0, min(1.0, w["wax_left"])))
    d["stain_gain"] = 1.5 * reachable * d["primary_bound"] * labelled * developed
    own_peroxidase = math.exp(-1.5 * max(0.0, min(30.0, w["peroxide_pct"])))
    unwashed = max(0.0, min(1.0, w["wash_residual"])) * min(1.0, polymer)
    w["background_od"] = max(0.0, min(3.0, developed * (0.02 + unwashed + 0.4 * own_peroxidase + d["dry_background"])))

def check_s7(w, d, look):
    look("slide pad thermistor during DAB, C", w["pad_c"] + w["pad_sensor_off_c"], 35.0, 39.0)
    look("age of the DAB mix from the stainer log, min", d["dab_mixed_min_ago"], 0.0, 240.0)

def act_s8(w, d):
    thickness = max(0.0, min(30.0, w["section_um"])) / 4.0
    rate = max(0.0, min(1.0, w["hema_rate_od_min"]))
    w["hematoxylin_od"] = max(0.0, min(3.0, rate * d["hema_set_min"] * thickness))

def check_s8(w, d, look):
    look("area under bubbles, judged by eye, fraction", w["bubble_frac"], 0.0, 0.1)
    look("blue counterstain depth, judged under the microscope, OD", w["hematoxylin_od"], 0.1, 0.6, stops=False)

def act_s9(w, d):
    light = 220.0 * max(0.0, min(2.0, w["lamp_level"]))
    clear = 1.0 - max(0.0, min(1.0, w["white_patch_dirt"]))
    dark = max(0.0, min(255.0, w["dark_counts"]))
    d["white_counts"] = min(255.0, light * clear + dark)

def check_s9(w, d, look):
    look("white reference on blank glass, counts", d["white_counts"], 180.0, 250.0)
    defocus = max(-100.0, min(100.0, w["focus_error_um"]))
    look("scanner focus score", 100.0 / (1.0 + (defocus / 2.0) * (defocus / 2.0)), 60.0, 100.0)
    light = 220.0 * max(0.0, min(2.0, w["lamp_level"]))
    dark = max(0.0, min(255.0, w["dark_counts"]))
    sharp = 1.0 / (1.0 + (defocus / 6.0) * (defocus / 6.0))
    thickness = max(0.0, min(30.0, w["section_um"])) / 4.0
    plain = w["background_od"] + w["unmix_leak"] * w["hematoxylin_od"]
    stained = d["stain_gain"] * thickness * sharp + plain
    white = max(1.0, d["white_counts"] - d["dark_stored"])
    seen = []
    for od in (stained, plain):
        counts = min(255.0, light * math.pow(10.0, -max(-1.0, min(4.0, od))) + dark)
        seen.append(-math.log10(max(0.001, (counts - d["dark_stored"]) / white)))
    look("DAB OD of the positive control tissue on the slide", seen[0], 0.35, 1.0)
    look("DAB OD of the no-primary control slide", seen[1], -0.05, 0.15, stops=False)

def result(w, d, effect):
    defocus = max(-100.0, min(100.0, w["focus_error_um"]))
    sharp = 1.0 / (1.0 + (defocus / 6.0) * (defocus / 6.0))
    thickness = max(0.0, min(30.0, w["section_um"])) / 4.0
    bubble = max(0.0, min(1.0, w["bubble_frac"]))
    area = max(0.0, min(1.0, w["tissue_held"])) * (1.0 - bubble)
    specific = effect * d["stain_gain"] * thickness * sharp * d["covered"]
    plain = w["background_od"] + w["unmix_leak"] * w["hematoxylin_od"]
    od = area * (specific + plain) + 0.1 * bubble
    light = 220.0 * max(0.0, min(2.0, w["lamp_level"]))
    dark = max(0.0, min(255.0, w["dark_counts"]))
    counts = min(255.0, light * math.pow(10.0, -max(-1.0, min(4.0, od))) + dark)
    white = max(1.0, d["white_counts"] - d["dark_stored"])
    return -math.log10(max(0.001, (counts - d["dark_stored"]) / white))

FLAT = 0.25
