NAME = "Nanoparticle sizing by dynamic light scattering"
SUMMARY = "Gold nanoparticles are coated with a thiol polymer, washed, diluted in filtered buffer and sized at 90 degrees by dynamic light scattering, next to an uncoated control. The instrument turns the decay rate of the scattered light fluctuations into a hydrodynamic diameter using the temperature, viscosity and angle it holds. The result is the growth in mean diameter, in nm, of the coated particles over the bare ones."
STEPS = [
    {"id": "s1", "does": "Warm up the laser and bring the cell block to 25 C"},
    {"id": "s2", "does": "Measure a 100 nm latex size standard to verify the instrument"},
    {"id": "s3", "does": "Filter the dilution buffer and measure it as a blank"},
    {"id": "s4", "does": "Add polymer to one tube of gold stock and plain buffer to the control, then shake for two hours"},
    {"id": "s5", "does": "Spin both tubes, remove the supernatant, resuspend and read the absorbance"},
    {"id": "s6", "does": "Dilute both samples in filtered buffer and fill the cuvettes"},
    {"id": "s7", "does": "Load the bare control, let it equilibrate and measure its diameter"},
    {"id": "s8", "does": "Load the coated sample, let it equilibrate, measure its diameter and subtract that of the control"},
]


def start():
    w = {
        "cell_c": 22.0,
        "cell_sensor_off_c": 0.0,
        "laser_output_rel": 1.0,
        "laser_mw": 0.0,
        "standard_nm": 100.0,
        "angle_off_deg": 0.0,
        "vibration_per_s": 0.0,
        "raw_dust_kcps": 60.0,
        "filter_pass_rel": 0.01,
        "buffer_dust_kcps": 60.0,
        "buffer_visc_rel": 1.0,
        "buffer_salt_mm": 2.0,
        "core_nm": 60.0,
        "stock_rel": 1.0,
        "pipette_err_rel": 0.0,
        "polymer_ul": 0.0,
        "polymer_active_rel": 1.0,
        "react_h": 0.0,
        "spin_err_rel": 0.0,
        "spin_rcf": 0.0,
        "kept_rel": 1.0,
        "clump_bare_rel": 0.0,
        "clump_coated_rel": 0.0,
        "bare_conc_rel": 0.0,
        "coated_conc_rel": 0.0,
        "fill_mm": 0.0,
        "cuvette_dust_kcps": 0.5,
        "bare_in_coated_rel": 0.0,
        "bare_start_c": 22.0,
        "bare_bubble_kcps": 0.0,
        "coated_start_c": 22.0,
        "coated_bubble_kcps": 0.0,
    }
    d = {
        "set_c": 25.0,
        "laser_set_mw": 4.0,
        "wavelength_nm": 633.0,
        "angle_deg": 90.0,
        "index": 1.331,
        "visc_rel": 1.0,
        "polymer_set_ul": 100.0,
        "react_set_h": 2.0,
        "set_rcf": 1500.0,
        "sample_set_ul": 50.0,
        "cuvette_set_ul": 1200.0,
        "wait_s": 180.0,
        "bare_nm": 0.0,
    }
    return w, d


OWNS = {
    "s1": ["cell_c", "cell_sensor_off_c", "laser_output_rel", "laser_mw"],
    "s2": ["standard_nm", "angle_off_deg", "vibration_per_s"],
    "s3": ["raw_dust_kcps", "filter_pass_rel", "buffer_dust_kcps", "buffer_visc_rel", "buffer_salt_mm"],
    "s4": ["core_nm", "stock_rel", "pipette_err_rel", "polymer_ul", "polymer_active_rel", "react_h"],
    "s5": ["spin_err_rel", "spin_rcf", "kept_rel", "clump_bare_rel", "clump_coated_rel"],
    "s6": ["bare_conc_rel", "coated_conc_rel", "fill_mm", "cuvette_dust_kcps", "bare_in_coated_rel"],
    "s7": ["bare_start_c", "bare_bubble_kcps"],
    "s8": ["coated_start_c", "coated_bubble_kcps"],
}

TYPICAL = {
    "cell_c": 0.1,
    "cell_sensor_off_c": 0.1,
    "laser_output_rel": 0.03,
    "laser_mw": 0.1,
    "standard_nm": 1.5,
    "angle_off_deg": 0.2,
    "vibration_per_s": 15.0,
    "raw_dust_kcps": 15.0,
    "filter_pass_rel": 0.01,
    "buffer_dust_kcps": 0.5,
    "buffer_visc_rel": 0.01,
    "buffer_salt_mm": 0.5,
    "core_nm": 1.5,
    "stock_rel": 0.05,
    "pipette_err_rel": 0.02,
    "polymer_ul": 2.0,
    "polymer_active_rel": 0.05,
    "react_h": 0.1,
    "spin_err_rel": 0.03,
    "spin_rcf": 50.0,
    "kept_rel": 0.03,
    "clump_bare_rel": 0.005,
    "clump_coated_rel": 0.005,
    "bare_conc_rel": 0.05,
    "coated_conc_rel": 0.05,
    "fill_mm": 0.5,
    "cuvette_dust_kcps": 0.5,
    "bare_in_coated_rel": 0.01,
    "bare_start_c": 1.0,
    "bare_bubble_kcps": 1.0,
    "coated_start_c": 1.0,
    "coated_bubble_kcps": 1.0,
}

DRIFTS = [
    "cell_c",
    "cell_sensor_off_c",
    "laser_mw",
    "angle_off_deg",
    "vibration_per_s",
    "buffer_dust_kcps",
    "polymer_active_rel",
    "clump_bare_rel",
    "clump_coated_rel",
    "cuvette_dust_kcps",
]


def _clamp(x, low, high):
    return max(low, min(high, x))


def _water_visc(temp_c):
    kelvin = _clamp(temp_c, 0.5, 95.0) + 273.15
    return 2.414e-5 * 10.0 ** (247.8 / (kelvin - 140.0))


def _rate_nm(d, temp_c, visc_rel, angle_deg):
    kelvin = _clamp(temp_c, 0.5, 95.0) + 273.15
    visc = _water_visc(temp_c) * _clamp(visc_rel, 0.05, 100.0)
    half = math.radians(_clamp(angle_deg, 5.0, 175.0)) / 2.0
    q = 4.0 * math.pi * d["index"] / (d["wavelength_nm"] * 1e-9) * math.sin(half)
    return 1.380649e-23 * kelvin * q * q / (3.0 * math.pi * visc) * 1e9


def _measure(w, d, size_nm, conc, clump, dust, static, wet, temp_c, visc_rel, visc_held, spread):
    power = _clamp(w["laser_mw"] / 4.0, 0.0, 10.0)
    conc = _clamp(conc, 0.0, 50.0)
    clump = _clamp(clump, 0.0, 1.0)
    size = _clamp(size_nm, 1.0, 5000.0)
    seen = power * _clamp(wet, 0.0, 1.0)
    particles = 250.0 * conc * seen
    parts = [
        (particles * (1.0 - clump), size),
        (particles * clump, size * 5.0),
        (_clamp(dust, 0.0, 100000.0) * seen, 1500.0),
    ]
    steady = _clamp(static, 0.0, 100000.0) * seen
    live = sum(p[0] for p in parts)
    total = live + steady + 5.0 * seen + 0.1
    if live < 5.0:
        return 0.0, 1.0, total, 0.0
    true_rate = _rate_nm(d, temp_c, visc_rel, d["angle_deg"] + w["angle_off_deg"])
    mean = sum(p[0] * true_rate / p[1] for p in parts) / live
    var = sum(p[0] * (true_rate / p[1] - mean) ** 2 for p in parts) / live
    pdi = spread + var / max(mean * mean, 1e-12)
    seen_rate = mean * (1.0 + 0.03 * max(0.0, conc - 1.0))
    seen_rate = seen_rate * (1.0 - 0.5 * steady / total)
    seen_rate = seen_rate + _clamp(w["vibration_per_s"], 0.0, 1e6)
    held_rate = _rate_nm(d, d["set_c"], visc_held, d["angle_deg"])
    z_nm = held_rate / max(seen_rate, 1e-6)
    intercept = 0.95 * (live / total) ** 2
    return z_nm, pdi, total, intercept


def _standard(w, d):
    return _measure(w, d, w["standard_nm"], 1.0, 0.0, 0.5, 0.0, 1.0, w["cell_c"], 1.0, 1.0, 0.02)


def _cover(w):
    stock = _clamp(w["stock_rel"], 0.05, 20.0)
    dose = _clamp(w["polymer_ul"], 0.0, 10000.0) / 100.0
    dose = dose * _clamp(w["polymer_active_rel"], 0.0, 10.0) / stock
    hours = _clamp(w["react_h"], 0.0, 1000.0)
    return (1.0 - math.exp(-4.0 * dose)) * (1.0 - math.exp(-hours / 0.4))


def _salt_clump(w):
    return _clamp((w["buffer_salt_mm"] - 15.0) / 50.0, 0.0, 0.9)


def _wet(w):
    return _clamp(w["fill_mm"] - 8.0, 0.0, 1.0)


def _sample_c(w, d, start_c):
    block = _clamp(w["cell_c"], 0.5, 95.0)
    begin = _clamp(start_c, 0.5, 95.0)
    return block + (begin - block) * math.exp(-max(0.0, d["wait_s"]) / 40.0)


def _sample_dust(w):
    return _clamp(w["buffer_dust_kcps"], 0.0, 50000.0) + _clamp(w["cuvette_dust_kcps"], 0.0, 50000.0)


def _bare(w, d):
    clump = _clamp(w["clump_bare_rel"], 0.0, 1.0) + _salt_clump(w)
    return _measure(w, d, w["core_nm"], w["bare_conc_rel"], clump, _sample_dust(w),
                    w["bare_bubble_kcps"], _wet(w), _sample_c(w, d, w["bare_start_c"]),
                    w["buffer_visc_rel"], d["visc_rel"], 0.06)


def _coated(w, d, effect):
    core = _clamp(w["core_nm"], 1.0, 5000.0)
    grown = core + 12.0 * effect * _cover(w)
    mixed = _clamp(w["bare_in_coated_rel"], 0.0, 1.0)
    size = 1.0 / ((1.0 - mixed) / grown + mixed / core)
    clump = _clamp(w["clump_coated_rel"], 0.0, 1.0) + _salt_clump(w) * (1.0 - _cover(w))
    return _measure(w, d, size, w["coated_conc_rel"], clump, _sample_dust(w),
                    w["coated_bubble_kcps"], _wet(w), _sample_c(w, d, w["coated_start_c"]),
                    w["buffer_visc_rel"], d["visc_rel"], 0.06)


def act_s1(w, d):
    w["cell_c"] = d["set_c"] - w["cell_sensor_off_c"]
    w["laser_mw"] = d["laser_set_mw"] * w["laser_output_rel"]


def check_s1(w, d, look):
    look("cell block temperature display, C", w["cell_c"] + w["cell_sensor_off_c"], 24.8, 25.2)
    look("laser monitor photodiode, mW", w["laser_mw"], 3.0, 5.0, stops=False)


def act_s2(w, d):
    pass


def check_s2(w, d, look):
    z_nm, pdi, total, intercept = _standard(w, d)
    look("latex standard mean diameter, nm", z_nm, 95.0, 105.0)
    look("latex standard polydispersity index", pdi, 0.0, 0.1)
    look("latex standard count rate, kcps", total, 100.0, 500.0, stops=False)


def act_s3(w, d):
    w["buffer_dust_kcps"] = _clamp(w["raw_dust_kcps"], 0.0, 50000.0) * _clamp(w["filter_pass_rel"], 0.0, 1.0)


def check_s3(w, d, look):
    power = _clamp(w["laser_mw"] / 4.0, 0.0, 10.0)
    blank = (5.0 + _clamp(w["buffer_dust_kcps"], 0.0, 50000.0)) * power + 0.1
    look("filtered buffer count rate, kcps", blank, 0.0, 15.0)


def act_s4(w, d):
    w["polymer_ul"] = d["polymer_set_ul"] * max(0.0, 1.0 + w["pipette_err_rel"])
    w["react_h"] = d["react_set_h"]


def check_s4(w, d, look):
    look("shaking time from the bench timer, h", w["react_h"], 1.5, 3.0, stops=False)


def act_s5(w, d):
    w["spin_rcf"] = d["set_rcf"] * max(0.0, 1.0 + w["spin_err_rel"])
    rcf = _clamp(w["spin_rcf"], 0.0, 100000.0)
    w["kept_rel"] = 1.0 - math.exp(-rcf / 500.0)
    packed = max(0.0, rcf - 3000.0)
    w["clump_coated_rel"] = _clamp(0.005 + packed / 40000.0, 0.0, 1.0)
    w["clump_bare_rel"] = _clamp(0.005 + packed / 10000.0, 0.0, 1.0)


def check_s5(w, d, look):
    shown = w["spin_rcf"] / max(0.05, 1.0 + w["spin_err_rel"])
    look("centrifuge display, x g", shown, 1400.0, 1600.0, stops=False)
    absorbance = _clamp(w["stock_rel"], 0.0, 3.0) * _clamp(w["kept_rel"], 0.0, 1.0)
    look("absorbance of resuspended gold at 535 nm", absorbance, 0.7, 1.2)


def act_s6(w, d):
    taken = d["sample_set_ul"] * _clamp(1.0 + w["pipette_err_rel"], 0.0, 20.0)
    gold = _clamp(w["stock_rel"], 0.0, 20.0) * _clamp(w["kept_rel"], 0.0, 1.0)
    w["bare_conc_rel"] = gold * taken / 50.0
    w["coated_conc_rel"] = gold * taken / 50.0
    w["fill_mm"] = d["cuvette_set_ul"] / 100.0


def check_s6(w, d, look):
    look("liquid height in the cuvettes by eye, mm", w["fill_mm"], 10.0, 15.0)


def act_s7(w, d):
    d["bare_nm"] = _bare(w, d)[0]


def check_s7(w, d, look):
    z_nm, pdi, total, intercept = _bare(w, d)
    look("cell temperature display with bare sample, C", w["cell_c"] + w["cell_sensor_off_c"], 24.8, 25.2)
    look("bare sample count rate, kcps", total, 100.0, 500.0)
    look("bare sample polydispersity index", pdi, 0.0, 0.2)
    look("bare sample correlation intercept", intercept, 0.7, 1.0, stops=False)
    look("bare sample mean diameter, nm", d["bare_nm"], 54.0, 68.0, stops=False)


def act_s8(w, d):
    pass


def check_s8(w, d, look):
    z_nm, pdi, total, intercept = _coated(w, d, 0.0)
    look("cell temperature display with coated sample, C", w["cell_c"] + w["cell_sensor_off_c"], 24.8, 25.2)
    look("coated sample count rate, kcps", total, 100.0, 500.0)
    look("coated sample polydispersity index", pdi, 0.0, 0.2)
    look("coated sample correlation intercept", intercept, 0.7, 1.0, stops=False)


def result(w, d, effect):
    coated_nm = _coated(w, d, effect)[0]
    if coated_nm <= 0.0 or d["bare_nm"] <= 0.0:
        return 0.0
    return coated_nm - d["bare_nm"]


FLAT = 5.0
