NAME = "Automated colony counter run"
SUMMARY = "Heat-injured bacteria are given a rescue supplement or left without it, then diluted, spread on agar, incubated and counted by a camera-based colony counter. The result is the extra number of colony-forming units recovered with the supplement, in units of ten million per ml of the starting suspension."
STEPS = [
    {"id": "s1", "does": "Adjust the bacterial suspension to 0.5 McFarland on the densitometer"},
    {"id": "s2", "does": "Heat-injure the cells in the heat block at 52 C, then add rescue supplement to one half and plain buffer to the other"},
    {"id": "s3", "does": "Make five serial tenfold dilutions of both halves"},
    {"id": "s4", "does": "Spread 100 ul of the last dilution of each half on agar plates, and set aside an uninoculated plate"},
    {"id": "s5", "does": "Set the incubator to 37 C and put the plates in"},
    {"id": "s6", "does": "Incubate for 24 hours and take the plates out"},
    {"id": "s7", "does": "Warm up the colony counter, store the white reference and count the printed reference plate"},
    {"id": "s8", "does": "Place each plate on the stage, image it, count the colonies and read the recovered difference"},
]

def start():
    w = {
        "turbidity_mcf": 0.0,
        "densitometer_off_mcf": 0.0,
        "viable_frac": 1.0,
        "block_c": 22.0,
        "block_sensor_off_c": 0.0,
        "supplement_strength": 1.0,
        "supplement_ul": 0.0,
        "transfer_ul": 0.0,
        "pipette_off_ul": 0.0,
        "diluent_ul": 0.0,
        "plated_ul": 0.0,
        "stray_cfu": 0.0,
        "colony_contrast": 0.6,
        "chamber_c": 22.0,
        "chamber_sensor_off_c": 0.0,
        "removal_late_h": 0.0,
        "colony_mm": 0.0,
        "lamp_level": 1.0,
        "mm_per_px": 0.05,
        "lens_blur_mm": 0.1,
        "debris_specks": 0.0,
        "plate_off_mm": 0.0,
        "lid_fog": 0.0,
    }
    d = {
        "target_mcf": 0.5,
        "block_set_c": 52.0,
        "supplement_set_ul": 100.0,
        "transfer_set_ul": 100.0,
        "diluent_set_ul": 900.0,
        "dilution_steps": 5.0,
        "entered_dilution": 0.00001,
        "plated_set_ul": 100.0,
        "chamber_set_c": 37.0,
        "incubation_h": 24.0,
        "white_grey": 200.0,
        "stored_mm_per_px": 0.05,
        "grey_threshold": 0.3,
        "min_size_mm": 0.4,
        "mask_radius_mm": 40.0,
        "plate_radius_mm": 43.0,
    }
    return w, d

OWNS = {
    "s1": ["turbidity_mcf", "densitometer_off_mcf", "viable_frac"],
    "s2": ["block_c", "block_sensor_off_c", "supplement_strength", "supplement_ul"],
    "s3": ["transfer_ul", "pipette_off_ul", "diluent_ul"],
    "s4": ["plated_ul", "stray_cfu", "colony_contrast"],
    "s5": ["chamber_c", "chamber_sensor_off_c"],
    "s6": ["removal_late_h", "colony_mm"],
    "s7": ["lamp_level", "mm_per_px", "lens_blur_mm", "debris_specks"],
    "s8": ["plate_off_mm", "lid_fog"],
}

TYPICAL = {
    "turbidity_mcf": 0.02,
    "densitometer_off_mcf": 0.02,
    "viable_frac": 0.05,
    "block_c": 0.3,
    "block_sensor_off_c": 0.3,
    "supplement_strength": 0.05,
    "supplement_ul": 2.0,
    "transfer_ul": 1.0,
    "pipette_off_ul": 1.0,
    "diluent_ul": 9.0,
    "plated_ul": 2.0,
    "stray_cfu": 0.5,
    "colony_contrast": 0.03,
    "chamber_c": 0.4,
    "chamber_sensor_off_c": 0.3,
    "removal_late_h": 0.5,
    "colony_mm": 0.15,
    "lamp_level": 0.03,
    "mm_per_px": 0.0005,
    "lens_blur_mm": 0.05,
    "debris_specks": 1.0,
    "plate_off_mm": 0.5,
    "lid_fog": 0.03,
}

DRIFTS = ["chamber_c", "colony_mm", "lamp_level", "lens_blur_mm", "debris_specks", "plate_off_mm", "lid_fog"]

def act_s1(w, d):
    w["turbidity_mcf"] = max(0.0, d["target_mcf"] - w["densitometer_off_mcf"])

def check_s1(w, d, look):
    look("densitometer, McFarland", w["turbidity_mcf"] + w["densitometer_off_mcf"], 0.45, 0.55)

def act_s2(w, d):
    w["block_c"] = d["block_set_c"] + w["block_sensor_off_c"]
    w["supplement_ul"] = d["supplement_set_ul"]

def check_s2(w, d, look):
    look("heat block display, C", w["block_c"] - w["block_sensor_off_c"], 51.5, 52.5)

def act_s3(w, d):
    w["transfer_ul"] = max(0.0, d["transfer_set_ul"] + w["pipette_off_ul"])
    w["diluent_ul"] = d["diluent_set_ul"]

def check_s3(w, d, look):
    look("pipette volume setting, ul", d["transfer_set_ul"], 99.0, 101.0, stops=False)

def act_s4(w, d):
    w["plated_ul"] = d["plated_set_ul"]

def act_s5(w, d):
    w["chamber_c"] = d["chamber_set_c"] + w["chamber_sensor_off_c"]

def check_s5(w, d, look):
    look("incubator display at loading, C", w["chamber_c"] - w["chamber_sensor_off_c"], 36.0, 38.0)
    look("separate temperature logger in the chamber, C", w["chamber_c"], 35.5, 38.5, stops=False)

def act_s6(w, d):
    hours = d["incubation_h"] + w["removal_late_h"]
    warmth = math.exp(-((w["chamber_c"] - 37.0) / 5.0) ** 2)
    w["colony_mm"] = 2.0 * warmth * max(0.0, (hours - 10.0) / 14.0)

def check_s6(w, d, look):
    look("incubator display at removal, C", w["chamber_c"] - w["chamber_sensor_off_c"], 36.0, 38.0)

def act_s7(w, d):
    d["white_grey"] = max(1.0, 200.0 * w["lamp_level"])

def check_s7(w, d, look):
    gate = lambda x: 0.5 * (1.0 + math.tanh(x / 2.0))
    look("white reference, grey levels", 200.0 * w["lamp_level"], 160.0, 240.0)
    dot_mm = 1.0
    sharp = dot_mm ** 2 / (dot_mm ** 2 + w["lens_blur_mm"] ** 2)
    contrast = 200.0 * max(0.0, w["lamp_level"]) * 0.9 * sharp / d["white_grey"]
    size = dot_mm / max(0.0001, w["mm_per_px"]) * d["stored_mm_per_px"]
    found = gate((contrast - d["grey_threshold"]) / 0.05) * gate((size - d["min_size_mm"]) / 0.05)
    look("count on the printed 100-dot reference plate", 100.0 * found + max(0.0, w["debris_specks"]), 97.0, 103.0)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    gate = lambda x: 0.5 * (1.0 + math.tanh(x / 2.0))
    colony = max(0.01, w["colony_mm"])
    sharp = colony ** 2 / (colony ** 2 + w["lens_blur_mm"] ** 2)
    clear = max(0.0, 1.0 - max(0.0, w["lid_fog"]))
    contrast = 200.0 * max(0.0, w["lamp_level"]) * w["colony_contrast"] * clear * sharp / d["white_grey"]
    size = colony / max(0.0001, w["mm_per_px"]) * d["stored_mm_per_px"]
    found = gate((contrast - d["grey_threshold"]) / 0.05) * gate((size - d["min_size_mm"]) / 0.05)
    look("count on the uninoculated plate", max(0.0, w["stray_cfu"]) * found + max(0.0, w["debris_specks"]), 0.0, 3.0)
    background = 200.0 * w["lamp_level"] * (0.2 + 0.5 * max(0.0, w["lid_fog"]))
    look("agar background in the saved image, grey levels", background, 25.0, 60.0, stops=False)

def result(w, d, effect):
    gate = lambda x: 0.5 * (1.0 + math.tanh(x / 2.0))
    living = 2.0e8 * max(0.0, w["turbidity_mcf"]) * max(0.0, w["viable_frac"])
    living = living * gate((56.0 - w["block_c"]) / 0.8)
    unaided = 0.2 + 0.8 * gate((49.0 - w["block_c"]) / 0.6)
    dose = max(0.0, w["supplement_strength"]) * max(0.0, w["supplement_ul"]) / 100.0
    rescue = 0.9 * effect * min(1.0, 1.15 * dose / (dose + 0.15))
    aided = unaided + (1.0 - unaided) * rescue
    moved = max(0.0, w["transfer_ul"])
    tenfold = moved / max(1.0, moved + max(0.0, w["diluent_ul"]))
    spread = living * tenfold ** d["dilution_steps"] * max(0.0, w["plated_ul"]) / 1000.0

    colony = max(0.01, w["colony_mm"])
    sharp = colony ** 2 / (colony ** 2 + w["lens_blur_mm"] ** 2)
    clear = max(0.0, 1.0 - max(0.0, w["lid_fog"]))
    contrast = 200.0 * max(0.0, w["lamp_level"]) * w["colony_contrast"] * clear * sharp / d["white_grey"]
    scale = max(0.0001, w["mm_per_px"])
    size = colony / scale * d["stored_mm_per_px"]
    found = gate((contrast - d["grey_threshold"]) / 0.05) * gate((size - d["min_size_mm"]) / 0.05)

    plate = d["plate_radius_mm"]
    mask = min(plate, d["mask_radius_mm"] * scale / d["stored_mm_per_px"])
    outside = max(0.0, abs(w["plate_off_mm"]) - (plate - mask))
    covered = (mask / plate) ** 2 * max(0.0, 1.0 - 1.27 * outside / (2.0 * mask))
    area = math.pi * plate ** 2
    merge = 0.5 * math.pi * (0.5 * colony) ** 2 / area

    def count(share):
        on_plate = spread * share + max(0.0, w["stray_cfu"])
        separate = (1.0 - math.exp(-on_plate * merge)) / merge
        seen = separate * found * covered + max(0.0, w["debris_specks"])
        return seen * (plate / d["mask_radius_mm"]) ** 2

    extra = count(aided) - count(unaided)
    per_ml = extra / (d["plated_set_ul"] / 1000.0 * d["entered_dilution"])
    return per_ml / 1.0e7

FLAT = 3.5
