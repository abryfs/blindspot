NAME = "Patch pipette puller and resistance check"
SUMMARY = "Borosilicate capillaries are pulled on a heated-filament puller, one set with the standard program and one with a test program that uses a higher final pull velocity. Both sets are filled with internal solution and their resistance is read in the bath from the current during a 5 mV test pulse. The result is how much higher the resistance of the test set is than that of the standard set, in megaohms."
STEPS = [
    {"id": "s1", "does": "Measure the capillary glass, load it in the puller and centre it in the filament"},
    {"id": "s2", "does": "Run a ramp test to find the softening heat and set the program heat from it"},
    {"id": "s3", "does": "Pull set A with the standard program"},
    {"id": "s4", "does": "Pull set B with the test program, which has a higher final pull velocity"},
    {"id": "s5", "does": "Inspect the tips under the microscope and store them in a covered box"},
    {"id": "s6", "does": "Check the internal solution on the osmometer, then filter it and backfill the pipettes"},
    {"id": "s7", "does": "Mount set A in the holder, enter the bath, null the offset and measure resistance with the test pulse"},
    {"id": "s8", "does": "Mount set B, enter the bath, measure resistance the same way and read the difference from set A"},
]

def start():
    w = {
        "glass_od_mm": 1.5,
        "glass_id_mm": 0.86,
        "filament_offcentre_mm": 0.0,
        "filament_gain": 1.0,
        "ramp_trip_off_units": 0.0,
        "heat_shift_a_units": 0.0,
        "velocity_off_units": 0.0,
        "tip_a_um": 0.0,
        "cone_a_deg": 0.0,
        "heat_shift_b_units": 0.0,
        "velocity_shift_b_units": 0.0,
        "tip_b_um": 0.0,
        "cone_b_deg": 0.0,
        "scope_scale": 1.0,
        "tip_chip_a_um": 0.0,
        "tip_chip_b_um": 0.0,
        "dust_a_frac": 0.0,
        "dust_b_frac": 0.0,
        "internal_mM": 145.0,
        "osmometer_off_mosm": 0.0,
        "fill_height_mm": 0.0,
        "bubble_a_frac": 0.0,
        "bubble_b_frac": 0.0,
        "bath_temp_c": 23.0,
        "wire_kohm": 10.0,
        "ground_kohm": 5.0,
        "holder_leak_ns": 0.0,
        "pulse_gain": 1.0,
        "current_gain": 1.0,
        "electrode_offset_mv": 5.0,
        "clog_a_frac": 0.0,
        "clog_b_frac": 0.0,
        "tip_depth_b_mm": 0.0,
    }
    d = {
        "ramp_units": 0.0,
        "heat_above_ramp_units": 5.0,
        "heat_set_units": 0.0,
        "fill_set_mm": 20.0,
        "depth_set_mm": 1.0,
        "pulse_cmd_mv": 5.0,
        "null_mv": 0.0,
        "r_a_mohm": 0.0,
    }
    return w, d

OWNS = {
    "s1": ["glass_od_mm", "glass_id_mm", "filament_offcentre_mm"],
    "s2": ["filament_gain", "ramp_trip_off_units"],
    "s3": ["heat_shift_a_units", "velocity_off_units", "tip_a_um", "cone_a_deg"],
    "s4": ["heat_shift_b_units", "velocity_shift_b_units", "tip_b_um", "cone_b_deg"],
    "s5": ["scope_scale", "tip_chip_a_um", "tip_chip_b_um", "dust_a_frac", "dust_b_frac"],
    "s6": ["internal_mM", "osmometer_off_mosm", "fill_height_mm", "bubble_a_frac", "bubble_b_frac"],
    "s7": ["bath_temp_c", "wire_kohm", "ground_kohm", "holder_leak_ns", "pulse_gain", "current_gain", "electrode_offset_mv", "clog_a_frac"],
    "s8": ["clog_b_frac", "tip_depth_b_mm"],
}

TYPICAL = {
    "glass_od_mm": 0.02,
    "glass_id_mm": 0.02,
    "filament_offcentre_mm": 0.1,
    "filament_gain": 0.02,
    "ramp_trip_off_units": 2.0,
    "heat_shift_a_units": 2.0,
    "velocity_off_units": 1.0,
    "tip_a_um": 0.08,
    "cone_a_deg": 0.2,
    "heat_shift_b_units": 2.0,
    "velocity_shift_b_units": 1.0,
    "tip_b_um": 0.08,
    "cone_b_deg": 0.2,
    "scope_scale": 0.03,
    "tip_chip_a_um": 0.1,
    "tip_chip_b_um": 0.1,
    "dust_a_frac": 0.03,
    "dust_b_frac": 0.03,
    "internal_mM": 3.0,
    "osmometer_off_mosm": 3.0,
    "fill_height_mm": 2.0,
    "bubble_a_frac": 0.03,
    "bubble_b_frac": 0.03,
    "bath_temp_c": 1.0,
    "wire_kohm": 5.0,
    "ground_kohm": 3.0,
    "holder_leak_ns": 2.0,
    "pulse_gain": 0.01,
    "current_gain": 0.01,
    "electrode_offset_mv": 1.0,
    "clog_a_frac": 0.03,
    "clog_b_frac": 0.03,
    "tip_depth_b_mm": 0.2,
}

DRIFTS = ["filament_gain", "dust_a_frac", "dust_b_frac", "tip_chip_a_um", "tip_chip_b_um", "bubble_a_frac", "bubble_b_frac", "bath_temp_c", "wire_kohm", "ground_kohm", "holder_leak_ns", "current_gain", "electrode_offset_mv", "tip_depth_b_mm"]

LIMITS = {
    "glass_od_mm": [0.5, 3.0],
    "glass_id_mm": [0.0, 2.9],
    "filament_offcentre_mm": [0.0, 1.5],
    "filament_gain": [0.0, 2.0],
    "ramp_trip_off_units": [-200.0, 200.0],
    "heat_shift_a_units": [-500.0, 300.0],
    "velocity_off_units": [-60.0, 60.0],
    "tip_a_um": [0.0, 100.0],
    "cone_a_deg": [0.0, 45.0],
    "heat_shift_b_units": [-500.0, 300.0],
    "velocity_shift_b_units": [-60.0, 60.0],
    "tip_b_um": [0.0, 100.0],
    "cone_b_deg": [0.0, 45.0],
    "scope_scale": [0.2, 5.0],
    "tip_chip_a_um": [0.0, 500.0],
    "tip_chip_b_um": [0.0, 500.0],
    "dust_a_frac": [0.0, 1.0],
    "dust_b_frac": [0.0, 1.0],
    "internal_mM": [0.0, 3000.0],
    "osmometer_off_mosm": [-200.0, 200.0],
    "fill_height_mm": [0.0, 60.0],
    "bubble_a_frac": [0.0, 1.0],
    "bubble_b_frac": [0.0, 1.0],
    "bath_temp_c": [5.0, 45.0],
    "wire_kohm": [0.0, 1000000.0],
    "ground_kohm": [0.0, 1000000.0],
    "holder_leak_ns": [0.0, 100000.0],
    "pulse_gain": [0.0, 3.0],
    "current_gain": [0.0, 3.0],
    "electrode_offset_mv": [-250.0, 250.0],
    "clog_a_frac": [0.0, 1.0],
    "clog_b_frac": [0.0, 1.0],
    "tip_depth_b_mm": [0.0, 5.0],
}

def _clamp(x, lo, hi):
    return max(lo, min(hi, x))

def _softening_heat(w):
    od = _clamp(w["glass_od_mm"], 0.1, 10.0)
    bore = _clamp(w["glass_id_mm"], 0.0, 10.0)
    wall = _clamp((od - bore) / 2.0, 0.01, 5.0)
    off = _clamp(abs(w["filament_offcentre_mm"]), 0.0, 5.0)
    return 520.0 + 300.0 * (wall - 0.32) + 40.0 * off

def _heat_excess(w, d, shift):
    gain = _clamp(w["filament_gain"], 0.0, 5.0)
    heat = d["heat_set_units"] * gain + _clamp(shift, -2000.0, 2000.0)
    return heat - _softening_heat(w) - 5.0

def _pulled_tip(excess, velocity_error):
    v = _clamp(velocity_error, -200.0, 200.0)
    return _clamp(1.5 * (1.0 - 0.012 * excess - 0.015 * v), 0.1, 50.0)

def _pulled_cone(excess, velocity_error):
    v = _clamp(velocity_error, -200.0, 200.0)
    return _clamp(5.0 - 0.04 * excess - 0.03 * v, 1.0, 30.0)

def _heat_on_time(excess, velocity_error):
    v = _clamp(velocity_error, -200.0, 200.0)
    return _clamp(6.0 - 0.08 * excess + 0.06 * v, 0.0, 60.0)

def _reported_mohm(w, tip_um, cone_deg, chip_um, dust, clog, bubble, depth_mm):
    opening = _clamp(tip_um, 0.0, 1000.0) + _clamp(chip_um, 0.0, 1000.0)
    free = (1.0 - _clamp(dust, 0.0, 1.0)) * (1.0 - _clamp(clog, 0.0, 1.0))
    radius_um = max(0.005, 0.5 * opening * math.sqrt(free))
    slope = math.tan(math.radians(_clamp(cone_deg, 0.2, 60.0)))
    salt = _clamp(w["internal_mM"], 0.01, 10000.0)
    temp = _clamp(w["bath_temp_c"], 0.0, 100.0)
    rho = 0.7 * (145.0 / salt) / (1.0 + 0.02 * (temp - 23.0))
    lumen = rho / (math.pi * radius_um * slope) + rho / (4.0 * radius_um)
    lumen = lumen / max(0.0001, 1.0 - _clamp(bubble, 0.0, 1.0))
    series = (_clamp(w["wire_kohm"], 0.0, 1e7) + _clamp(w["ground_kohm"], 0.0, 1e7)) / 1000.0
    total = lumen + series
    if w["fill_height_mm"] < 12.0 or depth_mm <= 0.0:
        total = total + 100000.0
    conductance = 1.0 / max(total, 0.001) + _clamp(w["holder_leak_ns"], 0.0, 1e6) / 1000.0
    gain = _clamp(w["pulse_gain"], 0.0, 10.0) * _clamp(w["current_gain"], 0.0, 10.0)
    return 1.0 / max(conductance * gain, 0.0005)

def act_s1(w, d):
    pass

def check_s1(w, d, look):
    look("caliper outer diameter of the glass, mm", w["glass_od_mm"], 1.45, 1.55)
    look("glass off centre in the filament by eye, mm", w["filament_offcentre_mm"], -0.3, 0.3)

def act_s2(w, d):
    gain = _clamp(w["filament_gain"], 0.05, 5.0)
    trip = _clamp(w["ramp_trip_off_units"], -1000.0, 1000.0)
    d["ramp_units"] = _clamp(_softening_heat(w) / gain + trip, 0.0, 999.0)
    d["heat_set_units"] = _clamp(d["ramp_units"] + d["heat_above_ramp_units"], 0.0, 999.0)

def check_s2(w, d, look):
    look("ramp value on the puller display, units", d["ramp_units"], 480.0, 560.0)

def act_s3(w, d):
    excess = _heat_excess(w, d, w["heat_shift_a_units"])
    w["tip_a_um"] = _pulled_tip(excess, w["velocity_off_units"])
    w["cone_a_deg"] = _pulled_cone(excess, w["velocity_off_units"])

def check_s3(w, d, look):
    excess = _heat_excess(w, d, w["heat_shift_a_units"])
    look("heat-on time on the puller display, set A, s", _heat_on_time(excess, w["velocity_off_units"]), 5.0, 7.0)

def act_s4(w, d):
    excess = _heat_excess(w, d, w["heat_shift_b_units"])
    v = w["velocity_off_units"] + w["velocity_shift_b_units"]
    w["tip_b_um"] = _pulled_tip(excess, v)
    w["cone_b_deg"] = _pulled_cone(excess, v)

def check_s4(w, d, look):
    excess = _heat_excess(w, d, w["heat_shift_b_units"])
    v = w["velocity_off_units"] + w["velocity_shift_b_units"]
    look("heat-on time on the puller display, set B, s", _heat_on_time(excess, v), 5.0, 7.0, stops=False)

def act_s5(w, d):
    pass

def check_s5(w, d, look):
    scale = _clamp(w["scope_scale"], 0.0, 100.0)
    opening = _clamp(w["tip_a_um"], 0.0, 1000.0) + _clamp(w["tip_chip_a_um"], 0.0, 1000.0)
    seen = math.sqrt(opening * opening + 0.09) * scale
    look("tip width of set A on the eyepiece graticule, um", seen, 1.0, 2.2)
    look("taper half angle of set B in the saved image, deg", w["cone_b_deg"], 3.5, 6.5, stops=False)

def act_s6(w, d):
    w["fill_height_mm"] = d["fill_set_mm"]

def check_s6(w, d, look):
    look("osmometer reading of the internal solution, mOsm", 2.0 * w["internal_mM"] + w["osmometer_off_mosm"], 280.0, 300.0)
    look("height of solution in the pipette by eye, mm", w["fill_height_mm"], 14.0, 30.0)

def act_s7(w, d):
    d["null_mv"] = _clamp(w["electrode_offset_mv"], -200.0, 200.0)
    d["r_a_mohm"] = _reported_mohm(w, w["tip_a_um"], w["cone_a_deg"], w["tip_chip_a_um"], w["dust_a_frac"], w["clog_a_frac"], w["bubble_a_frac"], d["depth_set_mm"])

def check_s7(w, d, look):
    look("bath thermometer, C", w["bath_temp_c"], 20.0, 26.0, stops=False)
    look("offset dialled in to null the electrode, mV", d["null_mv"], -40.0, 40.0)
    look("seal test resistance of set A, Mohm", d["r_a_mohm"], 2.5, 5.5)

def act_s8(w, d):
    w["tip_depth_b_mm"] = d["depth_set_mm"]

def check_s8(w, d, look):
    look("bath thermometer, C", w["bath_temp_c"], 20.0, 26.0, stops=False)
    look("offset left since the null, mV", w["electrode_offset_mv"] - d["null_mv"], -3.0, 3.0, stops=False)
    look("depth of the tip in the bath on the manipulator, mm", w["tip_depth_b_mm"], 0.3, 2.5)

def result(w, d, effect):
    tip = _clamp(w["tip_b_um"], 0.0, 1000.0) * (1.0 - 0.3 * effect)
    r_b = _reported_mohm(w, tip, w["cone_b_deg"], w["tip_chip_b_um"], w["dust_b_frac"], w["clog_b_frac"], w["bubble_b_frac"], w["tip_depth_b_mm"])
    return r_b - d["r_a_mohm"]

FLAT = 0.8
