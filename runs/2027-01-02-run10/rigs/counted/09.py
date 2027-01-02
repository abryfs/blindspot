NAME = "Bead mill tissue homogeniser before enzyme extraction"
SUMMARY = "Frozen liver from a treated animal is weighed, shaken with beads in cold lysis buffer in a bead mill, and clarified in a refrigerated centrifuge. Protein in the extract is measured by BCA and equal protein is loaded into an NADH-linked enzyme assay. The result is the specific activity of the enzyme in nmol per minute per mg protein, read at 340 nm."
STEPS = [
    {"id": "s1", "does": "Cut and weigh 50 mg of frozen tissue on the balance, keeping it on dry ice"},
    {"id": "s2", "does": "Add 500 ul of cold lysis buffer with protease inhibitors, its pH set on the meter"},
    {"id": "s3", "does": "Add a scoop of beads and clamp the tubes in the ice-chilled adapter of the bead mill"},
    {"id": "s4", "does": "Close the lid and start the bead mill at 6.0 m/s"},
    {"id": "s5", "does": "Let the mill stop after 60 s of shaking, take the tubes out and check their temperature with the infrared thermometer"},
    {"id": "s6", "does": "Spin the lysate at 14000 g for 10 min at 4 C and take off the supernatant"},
    {"id": "s7", "does": "Measure protein in the diluted extract by BCA against BSA standards while the extract waits on ice"},
    {"id": "s8", "does": "Dilute the extract to 1 mg/ml from the BCA value and load 20 ul per well with substrate and NADH"},
    {"id": "s9", "does": "Read the fall in absorbance at 340 nm at 30 C and report the specific activity"},
]

def start():
    w = {
        "tissue_mg": 0.0,
        "frost_mg": 0.0,
        "balance_off_mg": 0.0,
        "tissue_c": -78.0,
        "buffer_ul": 0.0,
        "pipette_err": 0.0,
        "inhibitor_frac": 0.0,
        "buffer_ph": 7.5,
        "phmeter_off": 0.0,
        "buffer_c": 4.0,
        "bead_mg": 0.0,
        "adapter_c": 22.0,
        "clamp_loose_mm": 5.0,
        "lid_gap_mm": 0.0,
        "tacho_err": 0.0,
        "speed_mps": 0.0,
        "run_off_s": 0.0,
        "chamber_c": 22.0,
        "cap_leak_frac": 0.0,
        "ir_off_c": 0.0,
        "lysate_c": 4.0,
        "lysate_ul": 0.0,
        "wait_extra_min": 0.0,
        "spin_rpm_err": 0.0,
        "rotor_radius_err": 0.0,
        "spin_off_min": 0.0,
        "rotor_c": 4.0,
        "pellet_carry_frac": 0.0,
        "supernatant_ul": 0.0,
        "bca_pipette_err": 0.0,
        "standard_err": 0.0,
        "bca_incubator_c": 37.0,
        "bubble_a562": 0.0,
        "extract_c": 4.0,
        "dilution_err": 0.0,
        "well_ul": 0.0,
        "substrate_frac": 0.0,
        "nadh_mm": 0.0,
        "path_cm": 0.56,
        "gain340_err": 0.0,
        "block_off_c": 0.0,
        "block_c": 22.0,
        "baseline_drift_a_min": 0.0,
    }
    d = {
        "set_tissue_mg": 50.0,
        "dry_ice_c": -70.0,
        "handling_min": 10.0,
        "set_buffer_ul": 500.0,
        "set_ph": 7.5,
        "fridge_c": 4.0,
        "inhibitor_dose": 1.0,
        "set_bead_mg": 100.0,
        "ice_c": 0.0,
        "set_speed_mps": 6.0,
        "set_run_s": 60.0,
        "wait_min": 5.0,
        "set_spin_g": 14000.0,
        "set_spin_min": 10.0,
        "bca_dilution": 20.0,
        "standard_top_mg_ml": 2.0,
        "extract_ice_c": 1.0,
        "bca_wait_min": 45.0,
        "target_mg_ml": 1.0,
        "set_well_ul": 20.0,
        "set_nadh_mm": 0.2,
        "substrate_dose": 1.0,
        "set_block_c": 30.0,
        "entered_path_cm": 0.56,
        "assay_ul": 200.0,
        "read_min": 5.0,
        "thaw_kept": 1.0,
        "protein_mg_ml": 0.0,
        "enzyme_eq_mg_ml": 0.0,
        "debris": 0.0,
        "standard_top_a": 0.0,
        "bca_mg_ml": 0.0,
        "dilution_factor": 1.0,
        "assumed_mg_ml": 1.0,
        "bench_kept": 1.0,
    }
    return w, d

OWNS = {
    "s1": ["tissue_mg", "frost_mg", "balance_off_mg", "tissue_c"],
    "s2": ["buffer_ul", "pipette_err", "inhibitor_frac", "buffer_ph", "phmeter_off", "buffer_c"],
    "s3": ["bead_mg", "adapter_c", "clamp_loose_mm"],
    "s4": ["lid_gap_mm", "tacho_err", "speed_mps"],
    "s5": ["run_off_s", "chamber_c", "cap_leak_frac", "ir_off_c", "lysate_c", "lysate_ul"],
    "s6": ["wait_extra_min", "spin_rpm_err", "rotor_radius_err", "spin_off_min", "rotor_c", "pellet_carry_frac", "supernatant_ul"],
    "s7": ["bca_pipette_err", "standard_err", "bca_incubator_c", "bubble_a562", "extract_c"],
    "s8": ["dilution_err", "well_ul", "substrate_frac", "nadh_mm"],
    "s9": ["path_cm", "gain340_err", "block_off_c", "block_c", "baseline_drift_a_min"],
}

TYPICAL = {
    "tissue_mg": 2.0,
    "frost_mg": 1.0,
    "balance_off_mg": 0.3,
    "tissue_c": 5.0,
    "buffer_ul": 5.0,
    "pipette_err": 0.01,
    "inhibitor_frac": 0.05,
    "buffer_ph": 0.05,
    "phmeter_off": 0.03,
    "buffer_c": 1.0,
    "bead_mg": 8.0,
    "adapter_c": 2.0,
    "clamp_loose_mm": 0.05,
    "lid_gap_mm": 0.2,
    "tacho_err": 0.01,
    "speed_mps": 0.05,
    "run_off_s": 1.0,
    "chamber_c": 2.0,
    "cap_leak_frac": 0.01,
    "ir_off_c": 1.0,
    "lysate_c": 2.0,
    "lysate_ul": 10.0,
    "wait_extra_min": 2.0,
    "spin_rpm_err": 0.005,
    "rotor_radius_err": 0.02,
    "spin_off_min": 0.2,
    "rotor_c": 1.0,
    "pellet_carry_frac": 0.01,
    "supernatant_ul": 15.0,
    "bca_pipette_err": 0.02,
    "standard_err": 0.02,
    "bca_incubator_c": 0.5,
    "bubble_a562": 0.01,
    "extract_c": 1.0,
    "dilution_err": 0.02,
    "well_ul": 0.4,
    "substrate_frac": 0.03,
    "nadh_mm": 0.01,
    "path_cm": 0.01,
    "gain340_err": 0.01,
    "block_off_c": 0.2,
    "block_c": 0.3,
    "baseline_drift_a_min": 0.0005,
}

DRIFTS = ["tissue_c", "buffer_c", "adapter_c", "clamp_loose_mm", "speed_mps", "chamber_c", "lysate_c", "rotor_c", "bca_incubator_c", "extract_c", "block_c", "baseline_drift_a_min"]

LIMITS = {
    "tissue_mg": [0.0, 500.0],
    "frost_mg": [0.0, 200.0],
    "balance_off_mg": [-50.0, 50.0],
    "tissue_c": [-80.0, 30.0],
    "buffer_ul": [0.0, 2000.0],
    "pipette_err": [-1.0, 1.0],
    "inhibitor_frac": [0.0, 1.0],
    "buffer_ph": [0.0, 14.0],
    "phmeter_off": [-3.0, 3.0],
    "buffer_c": [0.0, 30.0],
    "bead_mg": [0.0, 1000.0],
    "adapter_c": [-78.0, 40.0],
    "clamp_loose_mm": [0.0, 20.0],
    "lid_gap_mm": [0.0, 300.0],
    "tacho_err": [-0.5, 0.5],
    "speed_mps": [0.0, 10.0],
    "run_off_s": [-60.0, 240.0],
    "chamber_c": [4.0, 60.0],
    "cap_leak_frac": [0.0, 1.0],
    "ir_off_c": [-20.0, 20.0],
    "lysate_c": [-5.0, 95.0],
    "lysate_ul": [0.0, 2000.0],
    "wait_extra_min": [0.0, 1440.0],
    "spin_rpm_err": [-1.0, 0.2],
    "rotor_radius_err": [-0.5, 0.5],
    "spin_off_min": [-10.0, 90.0],
    "rotor_c": [-10.0, 40.0],
    "pellet_carry_frac": [0.0, 1.0],
    "supernatant_ul": [0.0, 2000.0],
    "bca_pipette_err": [-1.0, 1.0],
    "standard_err": [-0.9, 1.0],
    "bca_incubator_c": [15.0, 80.0],
    "bubble_a562": [0.0, 2.0],
    "extract_c": [-2.0, 30.0],
    "dilution_err": [-1.0, 1.0],
    "well_ul": [0.0, 200.0],
    "substrate_frac": [0.0, 3.0],
    "nadh_mm": [0.0, 2.0],
    "path_cm": [0.0, 1.1],
    "gain340_err": [-0.5, 0.5],
    "block_off_c": [-10.0, 10.0],
    "block_c": [15.0, 50.0],
    "baseline_drift_a_min": [-0.1, 0.1],
}

def act_s1(w, d):
    w["tissue_mg"] = min(500.0, max(0.0, d["set_tissue_mg"] - w["balance_off_mg"] - w["frost_mg"]))
    w["tissue_c"] = d["dry_ice_c"]

def check_s1(w, d, look):
    look("balance display with tissue in tared tube, mg", w["tissue_mg"] + w["frost_mg"] + w["balance_off_mg"], 45.0, 55.0)

def act_s2(w, d):
    t = min(100.0, max(-80.0, w["tissue_c"]))
    k = 0.0105 * 2.0 ** ((t - 4.0) / 10.0) + 0.1 * 2.0 ** ((t - 45.0) / 3.0)
    d["thaw_kept"] = math.exp(-k * d["handling_min"])
    w["buffer_ul"] = min(2000.0, max(0.0, d["set_buffer_ul"] * (1.0 + w["pipette_err"])))
    w["buffer_ph"] = min(14.0, max(0.0, d["set_ph"] - w["phmeter_off"]))
    w["inhibitor_frac"] = d["inhibitor_dose"]
    w["buffer_c"] = d["fridge_c"]

def check_s2(w, d, look):
    look("pH meter reading of lysis buffer", w["buffer_ph"] + w["phmeter_off"], 7.4, 7.6)

def act_s3(w, d):
    w["bead_mg"] = d["set_bead_mg"]
    w["adapter_c"] = d["ice_c"]
    w["clamp_loose_mm"] = 0.0

def act_s4(w, d):
    if w["lid_gap_mm"] < 2.0:
        w["speed_mps"] = min(10.0, max(0.0, d["set_speed_mps"] / max(0.1, 1.0 + w["tacho_err"])))
    else:
        w["speed_mps"] = 0.0

def check_s4(w, d, look):
    look("lid interlock switch, 1 is closed", 1.0 if w["lid_gap_mm"] < 2.0 else 0.0, 1.0, 1.0)
    look("mill speed display at start, m/s", w["speed_mps"] * (1.0 + w["tacho_err"]), 5.8, 6.2)

def act_s5(w, d):
    run_s = max(0.0, d["set_run_s"] + w["run_off_s"])
    v = max(0.0, w["speed_mps"]) / 6.0
    shake = v * v * run_s / 60.0
    liquid = max(1.0, w["buffer_ul"]) + max(0.0, w["frost_mg"])
    load = max(0.0, w["tissue_mg"]) / liquid / 0.1
    grip = 1.0 / (1.0 + max(0.0, w["clamp_loose_mm"]))
    dose = shake * grip * max(0.0, w["bead_mg"]) / 100.0 / max(0.5, load)
    peak = w["buffer_c"] + 10.0 * shake + 0.3 * (w["adapter_c"] - w["buffer_c"]) + 0.1 * (w["chamber_c"] - 22.0)
    w["lysate_c"] = min(95.0, max(-5.0, peak))
    w["lysate_ul"] = min(2000.0, max(0.0, liquid * (1.0 - w["cap_leak_frac"])))
    t = w["lysate_c"]
    inh = min(1.0, max(0.0, w["inhibitor_frac"]))
    k = 0.0005 * (21.0 - 20.0 * inh) * 2.0 ** ((t - 4.0) / 10.0) + 0.1 * 2.0 ** ((t - 45.0) / 3.0)
    kept = math.exp(-k * run_s / 60.0)
    p = min(10.0, max(-10.0, (w["buffer_ph"] - 7.5) / 1.2))
    total = 0.15 * max(0.0, w["tissue_mg"]) / liquid * 1000.0
    d["protein_mg_ml"] = total * (1.0 - math.exp(-3.0 * dose))
    d["enzyme_eq_mg_ml"] = total * (1.0 - math.exp(-2.0 * dose)) * kept * d["thaw_kept"] * math.exp(-p * p)

def check_s5(w, d, look):
    look("mean mill speed logged over the run, m/s", w["speed_mps"] * (1.0 + w["tacho_err"]), 5.8, 6.2)
    look("infrared thermometer on tube wall, C", w["lysate_c"] + 0.1 * (22.0 - w["lysate_c"]) + w["ir_off_c"], 2.0, 22.0)

def act_s6(w, d):
    inh = min(1.0, max(0.0, w["inhibitor_frac"]))
    t = min(100.0, max(-80.0, w["lysate_c"]))
    k_wait = 0.0005 * (21.0 - 20.0 * inh) * 2.0 ** ((t - 4.0) / 10.0) + 0.1 * 2.0 ** ((t - 45.0) / 3.0)
    wait = max(0.0, d["wait_min"] + w["wait_extra_min"])
    r = min(100.0, max(-80.0, w["rotor_c"]))
    k_spin = 0.0005 * (21.0 - 20.0 * inh) * 2.0 ** ((r - 4.0) / 10.0) + 0.1 * 2.0 ** ((r - 45.0) / 3.0)
    spin = max(0.0, d["set_spin_min"] + w["spin_off_min"])
    d["enzyme_eq_mg_ml"] = d["enzyme_eq_mg_ml"] * math.exp(-k_wait * wait) * math.exp(-k_spin * spin)
    turn = max(0.0, 1.0 + w["spin_rpm_err"])
    true_g = d["set_spin_g"] * turn * turn * max(0.0, 1.0 + w["rotor_radius_err"])
    left = math.exp(-true_g * spin / 30000.0)
    d["debris"] = min(1.0, max(0.0, left + w["pellet_carry_frac"]))
    w["supernatant_ul"] = min(2000.0, max(0.0, 0.8 * w["lysate_ul"]))

def check_s6(w, d, look):
    turn = max(0.0, 1.0 + w["spin_rpm_err"])
    look("centrifuge display from rotor speed and stored radius, g", d["set_spin_g"] * turn * turn, 13500.0, 14500.0)
    look("centrifuge temperature display, C", w["rotor_c"], 1.0, 8.0)

def act_s7(w, d):
    w["extract_c"] = d["extract_ice_c"]
    slope = max(0.05, 0.6 * (1.0 + 0.03 * (w["bca_incubator_c"] - 37.0)))
    blank = 0.1
    top = d["standard_top_mg_ml"]
    d["standard_top_a"] = min(3.5, max(0.0, blank + slope * top * max(0.0, 1.0 + w["standard_err"])))
    fitted = max(0.01, (d["standard_top_a"] - blank) / top)
    present = d["protein_mg_ml"] / d["bca_dilution"] * max(0.0, 1.0 + w["bca_pipette_err"])
    if w["supernatant_ul"] < 5.0:
        present = present * max(0.0, w["supernatant_ul"]) / 5.0
    seen = min(3.5, max(0.0, blank + slope * present + 0.5 * d["debris"] + w["bubble_a562"]))
    d["bca_mg_ml"] = max(0.0, (seen - blank) / fitted * d["bca_dilution"])

def check_s7(w, d, look):
    look("BCA incubator display, C", w["bca_incubator_c"], 36.0, 38.0)
    look("absorbance of top BSA standard at 562 nm", d["standard_top_a"], 1.0, 1.6)
    look("extract protein by BCA, mg/ml", d["bca_mg_ml"], 8.0, 20.0)

def act_s8(w, d):
    inh = min(1.0, max(0.0, w["inhibitor_frac"]))
    t = min(100.0, max(-80.0, w["extract_c"]))
    k = 0.0005 * (21.0 - 20.0 * inh) * 2.0 ** ((t - 4.0) / 10.0) + 0.1 * 2.0 ** ((t - 45.0) / 3.0)
    d["bench_kept"] = math.exp(-k * d["bca_wait_min"])
    d["dilution_factor"] = max(1.0, d["bca_mg_ml"] / d["target_mg_ml"])
    d["assumed_mg_ml"] = max(0.05, min(d["target_mg_ml"], d["bca_mg_ml"]))
    enough = min(1.0, max(0.0, w["supernatant_ul"]) / 15.0)
    w["well_ul"] = d["set_well_ul"] * enough
    w["substrate_frac"] = d["substrate_dose"]
    w["nadh_mm"] = d["set_nadh_mm"]

def act_s9(w, d):
    w["block_c"] = min(50.0, max(15.0, d["set_block_c"] - w["block_off_c"]))

def check_s9(w, d, look):
    look("plate reader chamber display, C", w["block_c"] + w["block_off_c"], 29.5, 30.5)
    start_a = 6.22 * max(0.0, w["nadh_mm"]) * max(0.0, w["path_cm"]) + 0.05 + 0.5 * d["debris"]
    look("starting absorbance at 340 nm", min(3.5, max(0.0, start_a * (1.0 + w["gain340_err"]))), 0.6, 0.95)

def result(w, d, effect):
    made = 30.0 + 90.0 * effect
    strength = d["enzyme_eq_mg_ml"] * d["bench_kept"] / d["dilution_factor"] * max(0.0, 1.0 + w["dilution_err"])
    t = min(100.0, max(-80.0, w["block_c"]))
    k = 0.1 * 2.0 ** ((t - 55.0) / 3.0)
    warmth = 2.0 ** ((t - 30.0) / 10.0) * math.exp(-k * d["read_min"])
    s = max(0.0, w["substrate_frac"])
    n = max(0.0, w["nadh_mm"])
    fed = 1.1 * s / (s + 0.1) * 1.05 * n / (n + 0.01)
    nmol_min = made * strength * max(0.0, w["well_ul"]) / 1000.0 * warmth * fed
    um_min = nmol_min / d["assay_ul"] * 1000.0
    um_min = min(um_min, n * 1000.0 / d["read_min"])
    fall = um_min * 0.00622 * max(0.0, w["path_cm"])
    seen = (fall + 0.02 * d["debris"]) * (1.0 + w["gain340_err"]) + w["baseline_drift_a_min"]
    reported_nmol_min = seen / (0.00622 * d["entered_path_cm"]) * d["assay_ul"] / 1000.0
    return reported_nmol_min / (d["assumed_mg_ml"] * d["set_well_ul"] / 1000.0)

FLAT = 60.0
