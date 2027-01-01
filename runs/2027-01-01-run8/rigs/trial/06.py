NAME = "Cell electroporator"
SUMMARY = "Cultured cells are resuspended in a conductive buffer, loaded into a gapped cuvette, and given a capacitive-discharge high-voltage pulse to permeabilize their membranes and load a plasmid. After recovery the transfected fraction is read on a flow cytometer as a percentage-positive signal."
STEPS = [
    {"id": "s1", "does": "Count cells and resuspend to the target concentration"},
    {"id": "s2", "does": "Prepare the electroporation buffer to the target conductivity"},
    {"id": "s3", "does": "Chill the sample on ice and load it into the cuvette"},
    {"id": "s4", "does": "Set the pulse generator voltage and capacitance"},
    {"id": "s5", "does": "Deliver the pulse and record peak voltage and time constant"},
    {"id": "s6", "does": "Transfer the pulsed cells into recovery medium"},
    {"id": "s7", "does": "Incubate the plate at 37 C"},
    {"id": "s8", "does": "Read the transfected fraction on the flow cytometer"},
]
def start():
    w = {
        "cell_conc": 0.0,
        "chamber_depth_um": 100.0,
        "buffer_cond_mS": 0.0,
        "sample_temp_c": 0.0,
        "cuvette_gap_cm": 0.2,
        "cap_offset_uF": 0.0,
        "set_voltage_off_v": 0.0,
        "delivered_v": 0.0,
        "tau_ms": 0.0,
        "recovery_frac": 0.0,
        "incubator_temp_c": 0.0,
        "cyto_gain": 1.0,
    }
    d = {
        "target_conc": 5.0,
        "set_depth_um": 100.0,
        "buffer_target_mS": 15.0,
        "ice_target_c": 4.0,
        "set_gap_cm": 0.2,
        "set_voltage_v": 300.0,
        "set_cap_uF": 950.0,
        "transfer_frac": 1.0,
        "set_incubator_c": 37.0,
        "cuvette_area_cm2": 1.0,
        "measured_tau_ms": 0.0,
    }
    return w, d
OWNS = {
    "s1": ["cell_conc", "chamber_depth_um"],
    "s2": ["buffer_cond_mS"],
    "s3": ["sample_temp_c", "cuvette_gap_cm"],
    "s4": ["cap_offset_uF", "set_voltage_off_v"],
    "s5": ["delivered_v", "tau_ms"],
    "s6": ["recovery_frac"],
    "s7": ["incubator_temp_c"],
    "s8": ["cyto_gain"],
}
TYPICAL = {
    "cell_conc": 0.2,
    "chamber_depth_um": 2.0,
    "buffer_cond_mS": 0.5,
    "sample_temp_c": 1.0,
    "cuvette_gap_cm": 0.002,
    "cap_offset_uF": 10.0,
    "set_voltage_off_v": 5.0,
    "delivered_v": 5.0,
    "tau_ms": 0.5,
    "recovery_frac": 0.02,
    "incubator_temp_c": 0.3,
    "cyto_gain": 0.03,
}
DRIFTS = ["sample_temp_c", "incubator_temp_c"]
def clamp(x, a, b):
    return a if x < a else (b if x > b else x)
def nz(b):
    if b > 1e-9:
        return b
    if b < -1e-9:
        return b
    return 1e-9
def act_s1(w, d):
    w["cell_conc"] = d["target_conc"]
def check_s1(w, d, look):
    reading = w["cell_conc"] * w["chamber_depth_um"] / nz(d["set_depth_um"])
    look("cell counter concentration, million/mL", reading, 3.0, 8.0)
def act_s2(w, d):
    w["buffer_cond_mS"] = d["buffer_target_mS"]
def check_s2(w, d, look):
    look("conductivity meter, mS/cm", w["buffer_cond_mS"], 12.0, 18.0)
def act_s3(w, d):
    w["sample_temp_c"] = d["ice_target_c"]
def check_s3(w, d, look):
    look("ice-bath thermometer, C", w["sample_temp_c"], 0.0, 10.0)
    look("caliper cuvette gap, cm", w["cuvette_gap_cm"], 0.18, 0.22, stops=False)
def act_s4(w, d):
    pass
def act_s5(w, d):
    w["delivered_v"] = d["set_voltage_v"] + w["set_voltage_off_v"]
    cap = d["set_cap_uF"] + w["cap_offset_uF"]
    r_ohm = w["cuvette_gap_cm"] * 1000.0 / (nz(w["buffer_cond_mS"]) * nz(d["cuvette_area_cm2"]))
    w["tau_ms"] = r_ohm * cap / 1000.0
    d["measured_tau_ms"] = w["tau_ms"]
def check_s5(w, d, look):
    look("pulse generator peak voltage, V", w["delivered_v"], 270.0, 330.0)
    look("pulse generator time constant, ms", w["tau_ms"], 5.0, 40.0)
def act_s6(w, d):
    w["recovery_frac"] = d["transfer_frac"]
def act_s7(w, d):
    w["incubator_temp_c"] = d["set_incubator_c"]
def check_s7(w, d, look):
    look("incubator display, C", w["incubator_temp_c"], 36.0, 38.0)
def act_s8(w, d):
    pass
def check_s8(w, d, look):
    e_field = w["delivered_v"] / nz(w["cuvette_gap_cm"])
    surv = clamp((3000.0 - e_field) / 1500.0, 0.0, 1.0)
    viable = w["cell_conc"] * w["recovery_frac"] * surv * w["cyto_gain"]
    look("flow cytometer viable events, million/mL", viable, 1.0, 20.0, stops=False)
def result(w, d, effect):
    e_field = w["delivered_v"] / nz(w["cuvette_gap_cm"])
    por = clamp((e_field - 800.0) / 700.0, 0.0, 1.0)
    surv = clamp((3000.0 - e_field) / 1500.0, 0.0, 1.0)
    membrane = por * surv
    tau_factor = clamp(w["tau_ms"] / 5.0, 0.0, 1.0)
    temp_factor = clamp((37.0 - w["sample_temp_c"]) / 22.0, 0.0, 1.0)
    incub_factor = clamp((5.0 - abs(w["incubator_temp_c"] - 37.0)) / 5.0, 0.0, 1.0)
    density_factor = clamp(w["cell_conc"] / 5.0, 0.0, 1.0)
    recovery = clamp(w["recovery_frac"], 0.0, 1.0)
    gain = clamp(w["cyto_gain"], 0.0, 2.0)
    return effect * membrane * tau_factor * temp_factor * incub_factor * density_factor * recovery * gain
FLAT = 0.4
