NAME = "Spectrophotometer enzyme assay"
SUMMARY = "Extract from treated cells turns a colourless substrate into yellow p-nitrophenol, and a spectrophotometer reads the colour at 405 nm against a stored blank. The result is the blanked absorbance, which is high if the treatment raised the enzyme and near zero if it did not. Every true quantity has its own independent reference reading, and those that can drift are read again after the measurement."
STEPS = [
    {"id": "s1", "does": "Warm up the lamp and set the monochromator to 405 nm"},
    {"id": "s2", "does": "Bring the thermostatted block to 37 C"},
    {"id": "s3", "does": "Read the buffer blank and store its counts"},
    {"id": "s4", "does": "Pipette 50 ul of cell extract into the sample cuvette"},
    {"id": "s5", "does": "Add 950 ul of substrate solution and mix"},
    {"id": "s6", "does": "Incubate for 10 minutes in the block, then stop the reaction with a drop of alkali"},
    {"id": "s7", "does": "Wipe the sample cuvette and seat it in the beam"},
    {"id": "s8", "does": "Close the lid, open the shutter and read the absorbance against the stored blank"},
]

def start():
    w = {
        "lamp_rel": 0.0,
        "lamp_supply_off": 0.0,
        "wavelength_nm": 550.0,
        "wavelength_off_nm": 0.0,
        "block_c": 21.0,
        "thermostat_off_c": 0.0,
        "blank_haze_abs": 0.0,
        "blank_open_s": 0.0,
        "detector_gain": 1.0,
        "detector_dark": 50.0,
        "extract_ul": 0.0,
        "small_pipette_off_ul": 0.0,
        "extract_mg_ml": 2.0,
        "substrate_ul": 0.0,
        "large_pipette_off_ul": 0.0,
        "stock_mm": 5.0,
        "free_dye_um": 0.0,
        "incubation_min": 0.0,
        "timer_off_min": 0.0,
        "incubation_c": 21.0,
        "cuvette_off_mm": 20.0,
        "holder_off_mm": 0.0,
        "path_mm": 10.0,
        "smudge_abs": 0.0,
        "read_open_s": 0.0,
        "stray_counts": 0.0,
    }
    d = {
        "set_lamp_rel": 1.0,
        "set_nm": 405.0,
        "set_c": 37.0,
        "set_open_s": 1.0,
        "set_extract_ul": 50.0,
        "set_substrate_ul": 950.0,
        "set_min": 10.0,
        "blank_counts": 1.0,
    }
    return w, d

OWNS = {
    "s1": ["lamp_rel", "lamp_supply_off", "wavelength_nm", "wavelength_off_nm"],
    "s2": ["block_c", "thermostat_off_c"],
    "s3": ["blank_haze_abs", "blank_open_s", "detector_gain", "detector_dark"],
    "s4": ["extract_ul", "small_pipette_off_ul", "extract_mg_ml"],
    "s5": ["substrate_ul", "large_pipette_off_ul", "stock_mm", "free_dye_um"],
    "s6": ["incubation_min", "timer_off_min", "incubation_c"],
    "s7": ["cuvette_off_mm", "holder_off_mm", "path_mm", "smudge_abs"],
    "s8": ["read_open_s", "stray_counts"],
}

TYPICAL = {
    "lamp_rel": 0.01,
    "lamp_supply_off": 0.01,
    "wavelength_nm": 0.5,
    "wavelength_off_nm": 0.5,
    "block_c": 0.3,
    "thermostat_off_c": 0.3,
    "blank_haze_abs": 0.004,
    "blank_open_s": 0.01,
    "detector_gain": 0.01,
    "detector_dark": 10.0,
    "extract_ul": 0.5,
    "small_pipette_off_ul": 0.5,
    "extract_mg_ml": 0.04,
    "substrate_ul": 5.0,
    "large_pipette_off_ul": 5.0,
    "stock_mm": 0.1,
    "free_dye_um": 0.2,
    "incubation_min": 0.1,
    "timer_off_min": 0.1,
    "incubation_c": 0.3,
    "cuvette_off_mm": 0.05,
    "holder_off_mm": 0.05,
    "path_mm": 0.05,
    "smudge_abs": 0.004,
    "read_open_s": 0.01,
    "stray_counts": 50.0,
}

DRIFTS = ["lamp_rel", "wavelength_nm", "block_c", "detector_gain", "detector_dark", "cuvette_off_mm", "smudge_abs"]

def act_s1(w, d):
    w["lamp_rel"] = d["set_lamp_rel"] + w["lamp_supply_off"]
    w["wavelength_nm"] = d["set_nm"] + w["wavelength_off_nm"]

def check_s1(w, d, look):
    look("independent power meter at the lamp, relative to nominal", w["lamp_rel"], 0.97, 1.03)
    look("separate wavemeter on the beam, nm", w["wavelength_nm"], 403.5, 406.5)

def act_s2(w, d):
    w["block_c"] = d["set_c"] + w["thermostat_off_c"]

def check_s2(w, d, look):
    look("certified reference thermometer in the block, C", w["block_c"], 36.0, 38.0)

def act_s3(w, d):
    w["blank_open_s"] = d["set_open_s"]
    lamp = min(1e6, max(0.0, w["lamp_rel"]))
    seconds = min(1e6, max(0.0, w["blank_open_s"]))
    gain = min(1e6, max(0.0, w["detector_gain"]))
    haze = min(50.0, max(-6.0, w["blank_haze_abs"]))
    light = 100000.0 * lamp * seconds * 10.0 ** (-haze)
    d["blank_counts"] = max(1.0, gain * light + w["detector_dark"])

def check_s3(w, d, look):
    look("blank cuvette in a separate bench photometer, absorbance", w["blank_haze_abs"], -0.012, 0.012)
    look("fast photodiode and lab clock on the shutter during the blank, s", w["blank_open_s"], 0.97, 1.03)
    look("detector response to a calibrated standard light pulse, relative", w["detector_gain"], 0.97, 1.03)
    look("electrometer on the detector lead with the shutter closed, counts", w["detector_dark"], 20.0, 80.0)

def act_s4(w, d):
    w["extract_ul"] = d["set_extract_ul"] + w["small_pipette_off_ul"]

def check_s4(w, d, look):
    look("extract added, by weight on a calibrated balance, ul", w["extract_ul"], 48.5, 51.5)
    look("extract protein by amino acid analysis of an aliquot, mg/ml", w["extract_mg_ml"], 1.88, 2.12)

def act_s5(w, d):
    w["substrate_ul"] = d["set_substrate_ul"] + w["large_pipette_off_ul"]

def check_s5(w, d, look):
    look("substrate added, by weight on a calibrated balance, ul", w["substrate_ul"], 935.0, 965.0)
    look("substrate concentration by HPLC of an aliquot, mM", w["stock_mm"], 4.7, 5.3)
    look("free p-nitrophenol in the substrate by HPLC, uM", w["free_dye_um"], -0.6, 0.6)

def act_s6(w, d):
    w["incubation_min"] = d["set_min"] + w["timer_off_min"]
    w["incubation_c"] = w["block_c"]

def check_s6(w, d, look):
    look("incubation length by the radio-controlled lab clock, min", w["incubation_min"], 9.7, 10.3)
    look("mean of the thermistor probe inside the cuvette, C", w["incubation_c"], 36.0, 38.0)
    look("certified reference thermometer in the block after incubation, C", w["block_c"], 36.0, 38.0)

def act_s7(w, d):
    w["cuvette_off_mm"] = w["holder_off_mm"]

def check_s7(w, d, look):
    look("camera view of the cuvette centre against the beam, mm", w["cuvette_off_mm"], -0.15, 0.15)
    look("inside width of the cuvette by optical gauge, mm", w["path_mm"], 9.85, 10.15)
    look("window film by a separate surface scatter meter, absorbance", w["smudge_abs"], -0.012, 0.012)

def act_s8(w, d):
    w["read_open_s"] = d["set_open_s"]

def check_s8(w, d, look):
    look("fast photodiode and lab clock on the shutter during the reading, s", w["read_open_s"], 0.97, 1.03)
    look("separate light sensor in the closed chamber, stray light as counts", w["stray_counts"], -150.0, 150.0)
    look("independent power meter at the lamp after the reading, relative to nominal", w["lamp_rel"], 0.97, 1.03)
    look("separate wavemeter on the beam after the reading, nm", w["wavelength_nm"], 403.5, 406.5)
    look("certified reference thermometer in the block after the reading, C", w["block_c"], 36.0, 38.0)
    look("detector response to the standard light pulse after the reading, relative", w["detector_gain"], 0.97, 1.03)
    look("electrometer on the detector lead after the reading, counts", w["detector_dark"], 20.0, 80.0)
    look("camera view of the cuvette centre after the reading, mm", w["cuvette_off_mm"], -0.15, 0.15)
    look("window film by the surface scatter meter after the reading, absorbance", w["smudge_abs"], -0.012, 0.012)

def result(w, d, effect):
    extract = min(1e6, max(0.0, w["extract_ul"]))
    substrate = min(1e6, max(0.0, w["substrate_ul"]))
    total = max(1e-9, extract + substrate)
    protein = min(1e6, max(0.0, w["extract_mg_ml"]))
    stock = min(1e6, max(0.0, w["stock_mm"]))
    minutes = min(1e6, max(0.0, w["incubation_min"]))
    conc_mm = stock * substrate / total
    warm = min(1e3, max(-1e3, (w["incubation_c"] - 37.0) / 12.0))
    speed = 110.0 * (protein / 2.0) * (extract / total) * conc_mm / (0.5 + conc_mm) * math.exp(-warm * warm)
    made_um = min(effect * speed * minutes, conc_mm * 1000.0)
    carried_um = min(1e6, max(0.0, w["free_dye_um"])) * substrate / total
    shift = min(1e3, max(-1e3, (w["wavelength_nm"] - 405.0) / 25.0))
    per_um_cm = 0.018 * math.exp(-shift * shift)
    path_cm = min(1e6, max(0.0, w["path_mm"])) / 10.0
    absorbance = (made_um + carried_um) * per_um_cm * path_cm + w["smudge_abs"]
    absorbance = min(50.0, max(-6.0, absorbance))
    through = max(0.0, 1.0 - abs(w["cuvette_off_mm"]) / 4.0)
    passed = through * 10.0 ** (-absorbance) + (1.0 - through)
    lamp = min(1e6, max(0.0, w["lamp_rel"]))
    seconds = min(1e6, max(0.0, w["read_open_s"]))
    gain = min(1e6, max(0.0, w["detector_gain"]))
    light = 100000.0 * lamp * seconds * passed + w["stray_counts"]
    counts = max(1.0, gain * light + w["detector_dark"])
    return math.log10(max(1.0, d["blank_counts"]) / counts)

FLAT = 0.4
