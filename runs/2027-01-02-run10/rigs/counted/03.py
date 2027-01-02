NAME = "Plate reader growth curve"
SUMMARY = "An overnight bacterial culture is diluted into broth with a test compound or with vehicle alone, and a 96-well plate reader follows turbidity at 600 nm for ten hours at 37 C. The blank-subtracted curves are fitted in their exponential part. The result is the percent reduction in growth rate in the compound wells relative to the vehicle wells."
STEPS = [
    {"id": "s1", "does": "Pick a colony into broth and grow it overnight in the shaking incubator at 37 C"},
    {"id": "s2", "does": "Pipette compound stock into one tube of broth and the same volume of vehicle into another, at twice the final concentration"},
    {"id": "s3", "does": "Read a 1 in 10 dilution of the overnight culture in the cuvette spectrophotometer and dilute the culture to the working inoculum"},
    {"id": "s4", "does": "Fill the 96-well plate with compound broth, vehicle broth, inoculum and broth-only blanks"},
    {"id": "s5", "does": "Put on the lid, load the plate in the reader and set 37 C, orbital shaking and 600 nm"},
    {"id": "s6", "does": "Run the kinetic protocol for ten hours with a reading every 15 minutes"},
    {"id": "s7", "does": "Assign the wells in the analysis template, subtract the blanks and set the fit window"},
    {"id": "s8", "does": "Fit the growth rates and read the percent reduction in growth rate"},
]

def start():
    w = {
        "shaker_off_c": 0.0,
        "overnight_od": 0.0,
        "contaminant_frac": 0.0,
        "stock_mm": 10.0,
        "p20_gain": 1.0,
        "stock_ul": 0.0,
        "vehicle_ul": 0.0,
        "broth_ml": 0.0,
        "broth_strength": 1.0,
        "cuvette_culture_ul": 100.0,
        "spec_zero_off_od": 0.0,
        "inoculum_od": 0.0,
        "p200_gain": 1.0,
        "vehicle_mix_ul": 0.0,
        "compound_mix_ul": 0.0,
        "seed_vehicle_ul": 0.0,
        "seed_compound_ul": 0.0,
        "blank_ul": 0.0,
        "blank_cells_od": 0.0,
        "plate_swap_frac": 0.0,
        "chamber_off_c": 0.0,
        "chamber_c": 22.0,
        "shake_cpm": 0.0,
        "read_nm": 600.0,
        "lid_fog_od": 0.0,
        "lamp_rel": 1.0,
        "dark_counts": 200.0,
        "stray_frac": 0.0005,
        "evap_ul": 10.0,
        "run_hours": 10.0,
        "blank_map_frac": 0.0,
        "fit_low_od": 0.0,
        "fit_high_od": 0.0,
        "control_misref_frac": 0.0,
        "treated_misref_frac": 0.0,
    }
    d = {
        "shaker_set_c": 37.0,
        "stock_set_ul": 20.0,
        "broth_set_ml": 10.0,
        "spec_dilution": 10.0,
        "spec_od": 0.0,
        "inoculum_target_od": 0.02,
        "inoculum_set_ml": 10.0,
        "mix_set_ul": 100.0,
        "seed_set_ul": 100.0,
        "blank_set_ul": 200.0,
        "chamber_set_c": 37.0,
        "shake_set_cpm": 280.0,
        "dark_stored": 200.0,
        "chamber_log_c": 0.0,
        "lamp_ref_counts": 0.0,
        "points": 0.0,
        "fit_low_set_od": 0.03,
        "fit_high_set_od": 0.2,
    }
    for i in range(41):
        for p in ("vehicle_", "blank_", "active_", "inactive_"):
            d[p + str(i)] = 0.0
    return w, d

OWNS = {
    "s1": ["shaker_off_c", "overnight_od", "contaminant_frac"],
    "s2": ["stock_mm", "p20_gain", "stock_ul", "vehicle_ul", "broth_ml", "broth_strength"],
    "s3": ["cuvette_culture_ul", "spec_zero_off_od", "inoculum_od"],
    "s4": ["p200_gain", "vehicle_mix_ul", "compound_mix_ul", "seed_vehicle_ul", "seed_compound_ul", "blank_ul", "blank_cells_od", "plate_swap_frac"],
    "s5": ["chamber_off_c", "chamber_c", "shake_cpm", "read_nm", "lid_fog_od"],
    "s6": ["lamp_rel", "dark_counts", "stray_frac", "evap_ul", "run_hours"],
    "s7": ["blank_map_frac", "fit_low_od", "fit_high_od"],
    "s8": ["control_misref_frac", "treated_misref_frac"],
}

TYPICAL = {
    "shaker_off_c": 0.5,
    "overnight_od": 0.4,
    "contaminant_frac": 0.001,
    "stock_mm": 0.5,
    "p20_gain": 0.02,
    "stock_ul": 0.4,
    "vehicle_ul": 0.4,
    "broth_ml": 0.1,
    "broth_strength": 0.03,
    "cuvette_culture_ul": 2.0,
    "spec_zero_off_od": 0.005,
    "inoculum_od": 0.002,
    "p200_gain": 0.02,
    "vehicle_mix_ul": 2.0,
    "compound_mix_ul": 2.0,
    "seed_vehicle_ul": 2.0,
    "seed_compound_ul": 2.0,
    "blank_ul": 4.0,
    "blank_cells_od": 0.00001,
    "plate_swap_frac": 0.02,
    "chamber_off_c": 0.3,
    "chamber_c": 0.3,
    "shake_cpm": 10.0,
    "read_nm": 2.0,
    "lid_fog_od": 0.005,
    "lamp_rel": 0.05,
    "dark_counts": 10.0,
    "stray_frac": 0.0005,
    "evap_ul": 5.0,
    "run_hours": 0.25,
    "blank_map_frac": 0.01,
    "fit_low_od": 0.005,
    "fit_high_od": 0.02,
    "control_misref_frac": 0.02,
    "treated_misref_frac": 0.02,
}

DRIFTS = ["overnight_od", "inoculum_od", "chamber_c", "shake_cpm", "lid_fog_od"]

LIMITS = {
    "shaker_off_c": [-17.0, 23.0],
    "overnight_od": [0.0, 15.0],
    "contaminant_frac": [0.0, 1.0],
    "stock_mm": [0.0, 100.0],
    "p20_gain": [0.0, 1.25],
    "stock_ul": [0.0, 25.0],
    "vehicle_ul": [0.0, 25.0],
    "broth_ml": [0.0, 15.0],
    "broth_strength": [0.0, 5.0],
    "cuvette_culture_ul": [0.0, 1000.0],
    "spec_zero_off_od": [-1.0, 1.0],
    "inoculum_od": [0.0, 15.0],
    "p200_gain": [0.0, 2.0],
    "vehicle_mix_ul": [0.0, 200.0],
    "compound_mix_ul": [0.0, 200.0],
    "seed_vehicle_ul": [0.0, 200.0],
    "seed_compound_ul": [0.0, 200.0],
    "blank_ul": [0.0, 400.0],
    "blank_cells_od": [0.0, 15.0],
    "plate_swap_frac": [0.0, 1.0],
    "chamber_off_c": [-19.0, 8.0],
    "chamber_c": [18.0, 45.0],
    "shake_cpm": [0.0, 1000.0],
    "read_nm": [200.0, 1000.0],
    "lid_fog_od": [0.0, 2.0],
    "lamp_rel": [0.0, 1.3],
    "dark_counts": [0.0, 65535.0],
    "stray_frac": [0.0, 1.0],
    "evap_ul": [0.0, 400.0],
    "run_hours": [0.0, 10.0],
    "blank_map_frac": [0.0, 1.0],
    "fit_low_od": [0.0, 4.0],
    "fit_high_od": [0.0, 4.0],
    "control_misref_frac": [0.0, 1.0],
    "treated_misref_frac": [0.0, 1.0],
}

def act_s1(w, d):
    temp = max(0.0, min(60.0, d["shaker_set_c"] + w["shaker_off_c"]))
    heat = 0.0
    if 10.0 < temp < 46.5:
        heat = ((temp - 10.0) / 27.0) ** 2 * (1.0 - math.exp(0.35 * (temp - 46.5))) / 0.964
    w["overnight_od"] = 4.0 * min(1.0, heat * 1.5)

def check_s1(w, d, look):
    look("thermometer in the shaking incubator, C", d["shaker_set_c"] + w["shaker_off_c"], 35.5, 38.5, stops=False)

def act_s2(w, d):
    gain = max(0.0, min(1.25, w["p20_gain"]))
    w["stock_ul"] = d["stock_set_ul"] * gain
    w["vehicle_ul"] = d["stock_set_ul"] * gain
    w["broth_ml"] = d["broth_set_ml"]

def check_s2(w, d, look):
    look("broth level against the tube graduations, ml", w["broth_ml"], 9.5, 10.5)

def act_s3(w, d):
    dense = max(0.0, min(50.0, w["overnight_od"]))
    share = max(0.0, min(1.0, w["cuvette_culture_ul"] / 1000.0))
    turbid = dense * share
    d["spec_od"] = turbid / (1.0 + 0.05 * turbid) + w["spec_zero_off_od"]
    believed = max(0.01, d["spec_od"]) * d["spec_dilution"]
    take_ml = min(d["inoculum_set_ml"], d["inoculum_target_od"] * d["inoculum_set_ml"] / believed)
    w["inoculum_od"] = dense * take_ml / d["inoculum_set_ml"]

def check_s3(w, d, look):
    look("spectrophotometer OD600 of the 1 in 10 dilution", d["spec_od"], 0.15, 0.8)

def act_s4(w, d):
    gain = max(0.0, min(2.0, w["p200_gain"]))
    w["vehicle_mix_ul"] = d["mix_set_ul"] * gain
    w["compound_mix_ul"] = d["mix_set_ul"] * gain
    w["seed_vehicle_ul"] = d["seed_set_ul"] * gain
    w["seed_compound_ul"] = d["seed_set_ul"] * gain
    w["blank_ul"] = d["blank_set_ul"] * gain

def check_s4(w, d, look):
    fills = [w["vehicle_mix_ul"] + w["seed_vehicle_ul"], w["compound_mix_ul"] + w["seed_compound_ul"], w["blank_ul"]]
    look("lowest well level by eye, ul", min(fills), 150.0, 250.0)
    look("highest well level by eye, ul", max(fills), 150.0, 250.0)

def act_s5(w, d):
    w["chamber_c"] = max(18.0, min(45.0, d["chamber_set_c"] + w["chamber_off_c"]))
    w["shake_cpm"] = d["shake_set_cpm"]

def check_s5(w, d, look):
    look("reader chamber temperature display, C", w["chamber_c"] - w["chamber_off_c"], 36.5, 37.5)

def act_s6(w, d):
    def lim(x, lo, hi):
        return max(lo, min(hi, x))

    temp = lim(w["chamber_c"], 0.0, 60.0)
    heat = 0.0
    if 10.0 < temp < 46.5:
        heat = ((temp - 10.0) / 27.0) ** 2 * (1.0 - math.exp(0.35 * (temp - 46.5))) / 0.964
    cpm = lim(w["shake_cpm"], 0.0, 2000.0)
    air = (cpm / (cpm + 60.0)) / (280.0 / 340.0)
    strength = lim(w["broth_strength"], 0.0, 5.0)
    feed = 1.1 * strength / (strength + 0.1) / (1.0 + (max(0.0, strength - 1.0) / 1.5) ** 2)
    rate = 1.25 * heat * feed * (0.7 + 0.3 * air)
    capacity = max(0.000001, 3.0 * strength * (0.5 + 0.5 * air))
    colour = 600.0 / lim(w["read_nm"], 200.0, 1000.0)
    foreign = lim(w["contaminant_frac"], 0.0, 1.0)
    evap = lim(w["evap_ul"], 0.0, 1000.0)
    fog = lim(w["lid_fog_od"], 0.0, 5.0)
    lamp = lim(w["lamp_rel"], 0.0, 2.0)
    dark = lim(w["dark_counts"], 0.0, 65535.0)
    stray = lim(w["stray_frac"], 0.0, 1.0)
    tube_ul = lim(w["broth_ml"], 0.01, 100.0) * 1000.0
    stock_ul = lim(w["stock_ul"], 0.0, 1000.0)
    vehicle_ul = lim(w["vehicle_ul"], 0.0, 1000.0)
    stock_um = lim(w["stock_mm"], 0.0, 1000.0) * 1000.0
    tube_um = stock_um * stock_ul / (tube_ul + stock_ul)
    tube_solvent = 100.0 * stock_ul / (tube_ul + stock_ul)
    tube_vehicle = 100.0 * vehicle_ul / (tube_ul + vehicle_ul)
    seed_od = lim(w["inoculum_od"], 0.0, 50.0)
    reference = lim(50000.0 * lamp + dark, 0.0, 65535.0)

    def follow(prefix, volume, cells, drug_um, solvent_pct, effect, haze):
        volume = max(1.0, volume)
        depth = volume / 330.0
        own = cells * (1.0 - foreign)
        alien = cells * foreign
        solvent = 1.0 / (1.0 + (solvent_pct / 4.0) ** 2)
        for i in range(41):
            hour = i * 0.25
            amount = (own + alien) * depth * colour ** 2
            scatter = amount / (1.0 + 0.2 * amount)
            density = 0.05 + 0.04 * depth * colour ** 4 + scatter + haze * hour / 10.0
            passed = 10.0 ** (-min(300.0, density))
            light = passed * (1.0 - stray) + stray
            signal = lim(50000.0 * lamp * light + dark, 0.0, 65535.0)
            top = max(1.0, reference - d["dark_stored"])
            bottom = max(1.0, signal - d["dark_stored"])
            d[prefix + str(i)] = math.log10(top / bottom)
            for j in range(5):
                now = hour + 0.05 * (j + 0.5)
                left = max(0.05 * volume, volume - evap * now / 10.0)
                conc = volume / left
                drug = drug_um * conc
                block = effect * drug ** 2 / (drug ** 2 + 25.0)
                salt = 1.0 / (1.0 + ((conc - 1.0) / 1.5) ** 2)
                room = max(0.0, 1.0 - (own + alien) / capacity)
                pace = rate * solvent * salt * room * (1.0 - math.exp(-now / 0.7)) * 0.05
                own = own * math.exp(pace * (1.0 - block))
                alien = alien * math.exp(pace * 0.95)

    mix_v = lim(w["vehicle_mix_ul"], 0.0, 1000.0)
    seed_v = lim(w["seed_vehicle_ul"], 0.0, 1000.0)
    mix_c = lim(w["compound_mix_ul"], 0.0, 1000.0)
    seed_c = lim(w["seed_compound_ul"], 0.0, 1000.0)
    total_v = max(1.0, mix_v + seed_v)
    total_c = max(1.0, mix_c + seed_c)
    follow("vehicle_", total_v, seed_od * seed_v / total_v, 0.0, tube_vehicle * mix_v / total_v, 0.0, fog)
    follow("active_", total_c, seed_od * seed_c / total_c, tube_um * mix_c / total_c, tube_solvent * mix_c / total_c, 1.0, fog)
    follow("inactive_", total_c, seed_od * seed_c / total_c, tube_um * mix_c / total_c, tube_solvent * mix_c / total_c, 0.0, fog)
    follow("blank_", lim(w["blank_ul"], 0.0, 1000.0), lim(w["blank_cells_od"], 0.0, 50.0), 0.0, 0.0, 0.0, 0.0)
    d["points"] = float(int(lim(w["run_hours"], 0.0, 10.0) / 0.25 + 0.000001) + 1)
    d["chamber_log_c"] = w["chamber_c"] - w["chamber_off_c"]
    d["lamp_ref_counts"] = reference

def check_s6(w, d, look):
    last = str(int(d["points"]) - 1)
    swap = max(0.0, min(1.0, w["plate_swap_frac"]))
    look("reader temperature log over the run, C", d["chamber_log_c"], 36.5, 37.5)
    look("lamp reference channel, counts", d["lamp_ref_counts"], 20000.0, 64000.0)
    look("readings in the run file", d["points"], 41.0, 41.0)
    look("vehicle wells raw OD600 at the last reading", (1.0 - swap) * d["vehicle_" + last] + swap * d["active_" + last], 0.8, 1.8, stops=False)

def act_s7(w, d):
    w["fit_low_od"] = d["fit_low_set_od"]
    w["fit_high_od"] = d["fit_high_set_od"]

def check_s7(w, d, look):
    last = str(int(d["points"]) - 1)
    swap = max(0.0, min(1.0, w["plate_swap_frac"]))
    part = max(0.0, min(1.0, w["blank_map_frac"]))
    vehicle = (1.0 - swap) * d["vehicle_" + last] + swap * d["active_" + last]
    look("mean raw OD600 of the assigned blanks at the last reading", (1.0 - part) * d["blank_" + last] + part * vehicle, 0.05, 0.15)

def act_s8(w, d):
    pass

def check_s8(w, d, look):
    swap = max(0.0, min(1.0, w["plate_swap_frac"]))
    part = max(0.0, min(1.0, w["blank_map_frac"]))
    wrong = max(0.0, min(1.0, w["control_misref_frac"]))
    net = []
    for i in range(int(d["points"])):
        k = str(i)
        vehicle = (1.0 - swap) * d["vehicle_" + k] + swap * d["active_" + k]
        compound = (1.0 - swap) * d["active_" + k] + swap * d["vehicle_" + k]
        blank = (1.0 - part) * d["blank_" + k] + part * vehicle
        net.append((1.0 - wrong) * vehicle + wrong * compound - blank)
    steepest = 0.0
    for i in range(len(net) - 4):
        if net[i] >= 0.02 and net[i + 4] > 0.0:
            steepest = max(steepest, math.log(net[i + 4] / net[i]))
    look("steepest one-hour growth rate of the control curve, per h", steepest, 0.7, 1.6)

def result(w, d, effect):
    swap = max(0.0, min(1.0, w["plate_swap_frac"]))
    part = max(0.0, min(1.0, w["blank_map_frac"]))
    wrong_c = max(0.0, min(1.0, w["control_misref_frac"]))
    wrong_t = max(0.0, min(1.0, w["treated_misref_frac"]))
    low = max(0.0001, w["fit_low_od"])
    high = w["fit_high_od"]
    control = []
    treated = []
    for i in range(int(d["points"])):
        k = str(i)
        dosed = effect * d["active_" + k] + (1.0 - effect) * d["inactive_" + k]
        vehicle = (1.0 - swap) * d["vehicle_" + k] + swap * dosed
        compound = (1.0 - swap) * dosed + swap * d["vehicle_" + k]
        blank = (1.0 - part) * d["blank_" + k] + part * vehicle
        control.append((1.0 - wrong_c) * vehicle + wrong_c * compound - blank)
        treated.append((1.0 - wrong_t) * compound + wrong_t * vehicle - blank)

    def slope(curve):
        points = [(i * 0.25, math.log(v)) for i, v in enumerate(curve) if low <= v <= high]
        if len(points) < 3:
            return 0.0
        mean_t = sum(p[0] for p in points) / len(points)
        mean_y = sum(p[1] for p in points) / len(points)
        spread = sum((p[0] - mean_t) ** 2 for p in points)
        return sum((p[0] - mean_t) * (p[1] - mean_y) for p in points) / max(0.000001, spread)

    control_rate = slope(control)
    treated_rate = slope(treated)
    if control_rate < 0.02:
        return 0.0
    return 100.0 * (1.0 - treated_rate / control_rate)

FLAT = 30.0
