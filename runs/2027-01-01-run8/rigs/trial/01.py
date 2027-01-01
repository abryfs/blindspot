NAME = "Plate-handling arm between incubator and absorbance reader"
SUMMARY = "A robotic arm loads a 96-well plate of bacteria, with and without a growth-inhibiting compound, into a shaking incubator and later carries it to an absorbance reader. The reader measures optical density at 600 nm. The result is the OD600 of the untreated wells minus the OD600 of the treated wells, so a compound that stops growth gives a large difference."
STEPS = [
    {"id": "s1", "does": "Home the arm against its home switch and set its position counters to zero"},
    {"id": "s2", "does": "Set the incubator to 37 C and let it settle"},
    {"id": "s3", "does": "Dilute the culture and pipette culture and compound into the plate, leaving blank wells with medium only"},
    {"id": "s4", "does": "Arm grips the plate and places it on the incubator shelf"},
    {"id": "s5", "does": "Incubate with shaking for 4 hours until the scheduler calls the plate"},
    {"id": "s6", "does": "Reader runs its self-check and stores dark and air reference counts with the carriage empty"},
    {"id": "s7", "does": "Arm takes the plate from the incubator and sets it in the reader nest"},
    {"id": "s8", "does": "Reader draws the plate in and reads OD600 of treated, untreated and blank wells"},
]

def start():
    w = {
        "home_switch_shift_mm": 0.0,
        "arm_frame_off_mm": 0.0,
        "incubator_c": 22.0,
        "probe_off_c": 0.0,
        "culture_start_od": 0.05,
        "stock_mm": 1.0,
        "culture_pipette_gain": 1.0,
        "compound_pipette_gain": 1.0,
        "well_ul": 0.0,
        "dose_um": 0.0,
        "shelf_shift_mm": 0.0,
        "gripper_n_per_a": 10.0,
        "pad_friction": 0.4,
        "plate_held": 0.0,
        "liquid_left": 1.0,
        "retrieval_delay_h": 0.0,
        "incubated_h": 0.0,
        "shaker_motor_rpm": 0.0,
        "shaker_coupling": 1.0,
        "doublings": 0.0,
        "lamp_counts": 40000.0,
        "dark_counts": 200.0,
        "stray_fraction": 0.0005,
        "nest_shift_mm": 0.0,
        "seat_off_mm": 0.0,
        "carriage_off_mm": 0.0,
        "beam_clipped": 0.0,
    }
    d = {
        "switch_to_index_mm": 4.0,
        "set_c": 37.0,
        "culture_ul": 198.0,
        "compound_ul": 2.0,
        "grip_current_a": 0.8,
        "jaw_width_plate_mm": 85.5,
        "jaw_width_empty_mm": 78.0,
        "set_h": 4.0,
        "set_rpm": 300.0,
        "stored_dark": 0.0,
        "stored_ref": 0.0,
        "blank_od": 0.0,
        "control_od": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["home_switch_shift_mm", "arm_frame_off_mm"],
    "s2": ["incubator_c", "probe_off_c"],
    "s3": ["culture_start_od", "stock_mm", "culture_pipette_gain", "compound_pipette_gain", "well_ul", "dose_um"],
    "s4": ["shelf_shift_mm", "gripper_n_per_a", "pad_friction", "plate_held", "liquid_left"],
    "s5": ["retrieval_delay_h", "incubated_h", "shaker_motor_rpm", "shaker_coupling", "doublings"],
    "s6": ["lamp_counts", "dark_counts", "stray_fraction"],
    "s7": ["nest_shift_mm", "seat_off_mm"],
    "s8": ["carriage_off_mm", "beam_clipped"],
}

TYPICAL = {
    "home_switch_shift_mm": 0.2,
    "arm_frame_off_mm": 0.3,
    "incubator_c": 0.3,
    "probe_off_c": 0.3,
    "culture_start_od": 0.004,
    "stock_mm": 0.05,
    "culture_pipette_gain": 0.02,
    "compound_pipette_gain": 0.05,
    "well_ul": 4.0,
    "dose_um": 0.5,
    "shelf_shift_mm": 0.3,
    "gripper_n_per_a": 0.5,
    "pad_friction": 0.04,
    "plate_held": 0.05,
    "liquid_left": 0.02,
    "retrieval_delay_h": 0.1,
    "incubated_h": 0.1,
    "shaker_motor_rpm": 5.0,
    "shaker_coupling": 0.02,
    "doublings": 0.2,
    "lamp_counts": 800.0,
    "dark_counts": 20.0,
    "stray_fraction": 0.0003,
    "nest_shift_mm": 0.3,
    "seat_off_mm": 0.2,
    "carriage_off_mm": 0.2,
    "beam_clipped": 0.01,
}

DRIFTS = [
    "arm_frame_off_mm",
    "incubator_c",
    "well_ul",
    "shelf_shift_mm",
    "gripper_n_per_a",
    "pad_friction",
    "liquid_left",
    "lamp_counts",
    "dark_counts",
    "seat_off_mm",
]

def act_s1(w, d):
    w["arm_frame_off_mm"] = w["home_switch_shift_mm"]

def check_s1(w, d, look):
    look("motor encoder travel from home switch to index pulse, mm", d["switch_to_index_mm"] + w["home_switch_shift_mm"], 3.5, 4.5)

def act_s2(w, d):
    w["incubator_c"] = d["set_c"] - w["probe_off_c"]

def check_s2(w, d, look):
    look("incubator display from its control probe, C", w["incubator_c"] + w["probe_off_c"], 36.5, 37.5)

def act_s3(w, d):
    culture = max(0.0, d["culture_ul"] * w["culture_pipette_gain"])
    compound = max(0.0, d["compound_ul"] * w["compound_pipette_gain"])
    total = culture + compound
    w["well_ul"] = min(360.0, total)
    w["dose_um"] = max(0.0, w["stock_mm"]) * 1000.0 * compound / max(total, 0.001)

def check_s3(w, d, look):
    look("diluted culture in the cuvette photometer, OD600", w["culture_start_od"], 0.04, 0.06)

def act_s4(w, d):
    force = max(0.0, d["grip_current_a"] * w["gripper_n_per_a"])
    holding = 2.0 * max(0.0, w["pad_friction"]) * force
    w["plate_held"] = 1.0 if holding >= 1.5 else 0.0
    miss = abs(w["arm_frame_off_mm"] - w["shelf_shift_mm"])
    if w["plate_held"] < 0.5:
        w["liquid_left"] = 0.0
    else:
        w["liquid_left"] = w["liquid_left"] * max(0.0, 1.0 - max(0.0, miss - 3.0) / 5.0)

def check_s4(w, d, look):
    width = d["jaw_width_plate_mm"] if w["plate_held"] >= 0.5 else d["jaw_width_empty_mm"]
    look("gripper jaw width from its encoder, mm", width, 84.5, 86.5)
    miss = abs(w["arm_frame_off_mm"] - w["shelf_shift_mm"])
    look("arm servo following error while entering the shelf, mm", 0.1 + 0.5 * max(0.0, miss - 3.0), 0.0, 1.0)

def act_s5(w, d):
    w["incubated_h"] = max(0.0, d["set_h"] + w["retrieval_delay_h"])
    w["shaker_motor_rpm"] = d["set_rpm"]
    plate_rpm = max(0.0, w["shaker_motor_rpm"] * w["shaker_coupling"])
    aeration = 0.5 + 0.5 * min(1.0, plate_rpm / 300.0)
    temp = max(0.0, min(100.0, w["incubator_c"]))
    width = 8.0 if temp < 37.0 else 4.0
    warmth = math.exp(-((temp - 37.0) / width) ** 2)
    w["doublings"] = min(60.0, 1.25 * w["incubated_h"] * aeration * warmth)

def check_s5(w, d, look):
    look("incubator display at the end of incubation, C", w["incubator_c"] + w["probe_off_c"], 36.5, 37.5)
    look("shaker speed from the motor tachometer, rpm", w["shaker_motor_rpm"], 285.0, 315.0)
    look("time in incubator from scheduler timestamps, h", w["incubated_h"], 3.9, 4.5, stops=False)

def act_s6(w, d):
    lamp = max(0.0, w["lamp_counts"])
    stray = max(0.0, w["stray_fraction"])
    d["stored_dark"] = max(0.0, min(65535.0, w["dark_counts"]))
    d["stored_ref"] = max(0.0, min(65535.0, lamp * (1.0 + stray) + w["dark_counts"]))

def check_s6(w, d, look):
    look("detector counts with the lamp shuttered", d["stored_dark"], 50.0, 500.0)
    look("detector counts through the empty carriage", d["stored_ref"], 25000.0, 60000.0)

def act_s7(w, d):
    force = max(0.0, d["grip_current_a"] * w["gripper_n_per_a"])
    holding = 2.0 * max(0.0, w["pad_friction"]) * force
    pick_miss = abs(w["arm_frame_off_mm"] - w["shelf_shift_mm"])
    w["plate_held"] = 1.0 if holding >= 1.5 and pick_miss <= 6.0 else 0.0
    place = w["arm_frame_off_mm"] - w["nest_shift_mm"]
    if w["plate_held"] < 0.5:
        w["liquid_left"] = 0.0
        w["seat_off_mm"] = 0.0
    elif abs(place) <= 2.0:
        w["seat_off_mm"] = 0.0
    else:
        w["seat_off_mm"] = place
        w["liquid_left"] = w["liquid_left"] * max(0.0, 1.0 - (abs(place) - 2.0) / 10.0)

def check_s7(w, d, look):
    width = d["jaw_width_plate_mm"] if w["plate_held"] >= 0.5 else d["jaw_width_empty_mm"]
    look("gripper jaw width from its encoder, mm", width, 84.5, 86.5)
    place = abs(w["arm_frame_off_mm"] - w["nest_shift_mm"])
    look("arm servo following error while lowering into the nest, mm", 0.1 + 0.3 * max(0.0, place - 2.0), 0.0, 1.0)

def act_s8(w, d):
    miss = abs(w["seat_off_mm"] + w["carriage_off_mm"])
    w["beam_clipped"] = max(0.0, min(1.0, (miss - 2.2) / 2.0))
    lamp = max(0.0, w["lamp_counts"])
    stray = max(0.0, w["stray_fraction"])
    clip = w["beam_clipped"]
    path_cm = max(0.0, min(360.0, w["well_ul"] * w["liquid_left"])) / 333.0
    seed = max(0.0, min(3.0, w["culture_start_od"]))
    growth = 2.0 ** max(0.0, min(60.0, w["doublings"]))
    grown = 3.0 * seed * growth / (3.0 + seed * (growth - 1.0))
    plastic = 0.04 if w["plate_held"] >= 0.5 else 0.0
    ref = max(1.0, d["stored_ref"] - d["stored_dark"])
    for key, od in (("blank_od", 0.0), ("control_od", grown)):
        passed = 10.0 ** (-(plastic + od * path_cm))
        light = lamp * (passed * (1.0 - clip) + clip * 10.0 ** (-plastic) + stray)
        counts = max(0.0, min(65535.0, light + w["dark_counts"]))
        d[key] = math.log10(ref / max(1.0, counts - d["stored_dark"]))

def check_s8(w, d, look):
    look("blank wells, OD600", d["blank_od"], 0.02, 0.10, stops=False)
    look("untreated control wells, OD600", d["control_od"], 0.4, 1.0)

def result(w, d, effect):
    lamp = max(0.0, w["lamp_counts"])
    stray = max(0.0, w["stray_fraction"])
    clip = max(0.0, min(1.0, w["beam_clipped"]))
    path_cm = max(0.0, min(360.0, w["well_ul"] * w["liquid_left"])) / 333.0
    seed = max(0.0, min(3.0, w["culture_start_od"]))
    doublings = max(0.0, min(60.0, w["doublings"]))
    dose = max(0.0, min(1000000.0, w["dose_um"]))
    inhibition = effect * dose * dose / (dose * dose + 16.0)
    plastic = 0.04 if w["plate_held"] >= 0.5 else 0.0
    ref = max(1.0, d["stored_ref"] - d["stored_dark"])
    readings = []
    for slowed in (0.0, inhibition):
        growth = 2.0 ** (doublings * (1.0 - slowed))
        od = 3.0 * seed * growth / (3.0 + seed * (growth - 1.0))
        passed = 10.0 ** (-(plastic + od * path_cm))
        light = lamp * (passed * (1.0 - clip) + clip * 10.0 ** (-plastic) + stray)
        counts = max(0.0, min(65535.0, light + w["dark_counts"]))
        readings.append(math.log10(ref / max(1.0, counts - d["stored_dark"])))
    return readings[0] - readings[1]

FLAT = 0.3
