NAME = "Zebrafish automated feeder"
SUMMARY = "An auger feeder gives a tank of juvenile zebrafish its daily ration as four small meals for 28 days, while a control tank on the same water system gets the same ration by hand once a day. Fish are photographed at the start and the end and their standard length is measured from the images. The result is the extra mean growth of the scheduled tank over the control tank, in mm."
STEPS = [
    {"id": "s1", "does": "Grade juvenile fish by size and stock the scheduled tank and the control tank with 12 each"},
    {"id": "s2", "does": "Photograph both groups beside a ruler and measure the starting standard lengths"},
    {"id": "s3", "does": "Set the temperature, pH and flow of the shared recirculating water"},
    {"id": "s4", "does": "Calibrate the feeder by weighing the feed from 20 auger turns"},
    {"id": "s5", "does": "Load the hopper, mount the feeder over the tank and program four daytime meals"},
    {"id": "s6", "does": "Start the 28 day schedule, with the control tank fed by hand once a day"},
    {"id": "s7", "does": "End the schedule, weigh the feed left, net the fish and anaesthetise them"},
    {"id": "s8", "does": "Photograph both groups beside the ruler, measure final lengths and report the extra growth"}
]

def start():
    w = {
        "fish_t": 0.0,
        "fish_c": 0.0,
        "start_t_mm": 0.0,
        "start_c_mm": 0.0,
        "start_cam_mm": 300.0,
        "start_gap_mm": 0.0,
        "start_tilt_t_deg": 0.0,
        "start_click_t_mm": 0.0,
        "water_c": 24.0,
        "probe_off_c": 0.0,
        "ph": 7.0,
        "ph_probe_off": 0.0,
        "flow_lph": 0.0,
        "mg_per_turn": 2.0,
        "cal_balance_off_mg": 0.0,
        "cal_catch_frac": 1.0,
        "hopper_g": 0.0,
        "feed_quality": 1.0,
        "feed_moisture_pct": 6.0,
        "nozzle_off_mm": 0.0,
        "clock_off_h": 0.0,
        "light_off_h": 0.0,
        "slip_frac": 0.0,
        "chute_stuck_frac": 0.0,
        "control_mg_day": 0.0,
        "dead_t": 0.0,
        "ammonia_mg_l": 0.0,
        "anaes_mg_l": 0.0,
        "mixed_frac": 0.0,
        "end_cam_mm": 300.0,
        "end_gap_mm": 0.0,
        "end_tilt_t_deg": 0.0,
        "end_click_t_mm": 0.0
    }
    d = {
        "plan_fish": 12.0,
        "grade_mm": 12.0,
        "start_px_mm": 40.0,
        "start_meas_t_mm": 0.0,
        "start_meas_c_mm": 0.0,
        "set_c": 28.5,
        "set_ph": 7.4,
        "set_flow_lph": 120.0,
        "cal_turns": 20.0,
        "cal_weighed_mg": 0.0,
        "mg_turn_cal": 2.0,
        "load_g": 5.0,
        "feed_age_days": 30.0,
        "ration_mg_fish": 8.0,
        "meals_day": 4.0,
        "first_meal_h": 9.0,
        "meal_gap_h": 3.0,
        "hand_meal_h": 10.0,
        "lights_on_h": 8.0,
        "light_hours": 14.0,
        "turns_meal": 0.0,
        "days": 28.0,
        "meals_logged": 0.0,
        "hopper_left_g": 0.0,
        "gain_base_t_mm": 0.0,
        "gain_extra_t_mm": 0.0,
        "gain_c_mm": 0.0,
        "set_anaes_mg_l": 160.0,
        "end_px_mm": 40.0
    }
    return w, d

OWNS = {
    "s1": ["fish_t", "fish_c", "start_t_mm", "start_c_mm"],
    "s2": ["start_cam_mm", "start_gap_mm", "start_tilt_t_deg", "start_click_t_mm"],
    "s3": ["water_c", "probe_off_c", "ph", "ph_probe_off", "flow_lph"],
    "s4": ["mg_per_turn", "cal_balance_off_mg", "cal_catch_frac"],
    "s5": ["hopper_g", "feed_quality", "feed_moisture_pct", "nozzle_off_mm", "clock_off_h", "light_off_h"],
    "s6": ["slip_frac", "chute_stuck_frac", "control_mg_day", "dead_t", "ammonia_mg_l"],
    "s7": ["anaes_mg_l", "mixed_frac"],
    "s8": ["end_cam_mm", "end_gap_mm", "end_tilt_t_deg", "end_click_t_mm"]
}

TYPICAL = {
    "fish_t": 1.0,
    "fish_c": 1.0,
    "start_t_mm": 0.3,
    "start_c_mm": 0.3,
    "start_cam_mm": 5.0,
    "start_gap_mm": 2.0,
    "start_tilt_t_deg": 5.0,
    "start_click_t_mm": 0.1,
    "water_c": 0.5,
    "probe_off_c": 0.3,
    "ph": 0.2,
    "ph_probe_off": 0.1,
    "flow_lph": 10.0,
    "mg_per_turn": 0.1,
    "cal_balance_off_mg": 0.5,
    "cal_catch_frac": 0.03,
    "hopper_g": 0.2,
    "feed_quality": 0.05,
    "feed_moisture_pct": 1.0,
    "nozzle_off_mm": 3.0,
    "clock_off_h": 0.1,
    "light_off_h": 0.25,
    "slip_frac": 0.03,
    "chute_stuck_frac": 0.04,
    "control_mg_day": 6.0,
    "dead_t": 1.0,
    "ammonia_mg_l": 0.05,
    "anaes_mg_l": 10.0,
    "mixed_frac": 0.04,
    "end_cam_mm": 5.0,
    "end_gap_mm": 2.0,
    "end_tilt_t_deg": 5.0,
    "end_click_t_mm": 0.1
}

DRIFTS = ["water_c", "ph", "flow_lph", "mg_per_turn", "feed_quality", "feed_moisture_pct", "nozzle_off_mm", "clock_off_h", "light_off_h", "slip_frac", "chute_stuck_frac", "ammonia_mg_l"]

def act_s1(w, d):
    w["fish_t"] = d["plan_fish"]
    w["fish_c"] = d["plan_fish"]
    w["start_t_mm"] = d["grade_mm"]
    w["start_c_mm"] = d["grade_mm"]

def check_s1(w, d, look):
    look("fish counted by eye in the scheduled tank", round(min(1000.0, max(0.0, w["fish_t"]))), 12, 12)
    look("fish counted by eye in the control tank", round(min(1000.0, max(0.0, w["fish_c"]))), 12, 12)

def act_s2(w, d):
    cam = min(5000.0, max(50.0, w["start_cam_mm"]))
    dist = min(6000.0, max(20.0, cam - w["start_gap_mm"]))
    tilt = math.radians(min(90.0, max(-90.0, w["start_tilt_t_deg"])))
    d["start_px_mm"] = 12000.0 / cam
    scale = (12000.0 / dist) / d["start_px_mm"]
    d["start_meas_t_mm"] = w["start_t_mm"] * math.cos(tilt) * scale + w["start_click_t_mm"]
    d["start_meas_c_mm"] = w["start_c_mm"] * scale

def check_s2(w, d, look):
    look("image scale from the ruler, pixels per mm", d["start_px_mm"], 37.0, 43.0)
    look("measured start length, scheduled minus control, mm", d["start_meas_t_mm"] - d["start_meas_c_mm"], -0.8, 0.8)

def act_s3(w, d):
    w["water_c"] = d["set_c"] - w["probe_off_c"]
    w["ph"] = d["set_ph"] - w["ph_probe_off"]
    w["flow_lph"] = d["set_flow_lph"]

def check_s3(w, d, look):
    look("controller temperature display, C", w["water_c"] + w["probe_off_c"], 27.5, 29.5)
    look("glass thermometer in the sump, C", w["water_c"], 27.0, 30.0, stops=False)
    look("controller pH display", w["ph"] + w["ph_probe_off"], 7.0, 7.8)
    look("pH test strip, nearest half unit", round(min(14.0, max(0.0, w["ph"])) * 2.0) / 2.0, 7.0, 8.0)
    look("tank inlet rotameter, l/h", w["flow_lph"], 90.0, 150.0)

def act_s4(w, d):
    caught = d["cal_turns"] * max(0.0, w["mg_per_turn"]) * min(1.0, max(0.0, w["cal_catch_frac"]))
    d["cal_weighed_mg"] = caught + w["cal_balance_off_mg"]
    d["mg_turn_cal"] = d["cal_weighed_mg"] / d["cal_turns"]

def check_s4(w, d, look):
    look("balance reading of a 50 mg check weight, mg", 50.0 + w["cal_balance_off_mg"], 49.0, 51.0)
    look("feed weighed from 20 turns, mg", d["cal_weighed_mg"], 32.0, 48.0)

def act_s5(w, d):
    w["hopper_g"] = d["load_g"]
    meal_mg = d["ration_mg_fish"] * d["plan_fish"] / d["meals_day"]
    d["turns_meal"] = float(round(min(200.0, meal_mg / max(0.05, d["mg_turn_cal"]))))

def check_s5(w, d, look):
    look("feed loaded, bench balance, g", w["hopper_g"], 4.5, 5.5)
    look("days since the feed tin was opened, from its label", d["feed_age_days"], 0.0, 90.0)
    look("turns per meal on the controller screen", d["turns_meal"], 9.0, 16.0)
    look("controller clock minus wall clock, h", w["clock_off_h"], -0.25, 0.25)

def act_s6(w, d):
    w["control_mg_day"] = d["ration_mg_fish"] * d["plan_fish"]
    w["ammonia_mg_l"] = 0.02 * d["set_flow_lph"] / max(5.0, w["flow_lph"])
    d["meals_logged"] = d["meals_day"] * d["days"]

def check_s6(w, d, look):
    look("meals in the controller log, counted from motor commands", d["meals_logged"], 110.0, 112.0)
    look("controller temperature display during the run, C", w["water_c"] + w["probe_off_c"], 27.5, 29.5)
    look("ammonia test kit against the colour card, mg/l", round(min(8.0, max(0.0, w["ammonia_mg_l"])) * 4.0) / 4.0, 0.0, 0.25)
    look("dead fish removed from the scheduled tank", round(min(1000.0, max(0.0, w["dead_t"]))), 0, 1)
    look("weekly weighing of the control hand scoop, mg", w["control_mg_day"], 80.0, 112.0, stops=False)

def act_s7(w, d):
    slip = min(1.0, max(0.0, w["slip_frac"]))
    asked_mg = d["turns_meal"] * d["meals_day"] * d["days"] * (1.0 - slip) * max(0.0, w["mg_per_turn"])
    held_mg = max(0.0, w["hopper_g"]) * 1000.0
    out_mg = min(asked_mg, held_mg)
    d["hopper_left_g"] = (held_mg - out_mg) / 1000.0
    moist = min(100.0, max(0.0, w["feed_moisture_pct"]))
    stuck = min(1.0, max(0.0, w["chute_stuck_frac"]) + 0.03 * max(0.0, moist - 8.0))
    landed = 1.0 - min(1.0, max(0.0, abs(w["nozzle_off_mm"]) - 5.0) / 15.0)
    food_value = min(2.0, max(0.0, w["feed_quality"])) * (100.0 - moist) / 94.0
    clock = min(48.0, max(-48.0, w["clock_off_h"]))
    light = min(48.0, max(-48.0, w["light_off_h"]))
    lights_on = d["lights_on_h"] + light
    lit = 0.0
    for k in range(int(d["meals_day"])):
        hour = d["first_meal_h"] + k * d["meal_gap_h"] - clock
        if (hour - lights_on) % 24.0 < d["light_hours"]:
            lit += 1.0
    lit = lit / d["meals_day"]
    hand_lit = 1.0 if (d["hand_meal_h"] - lights_on) % 24.0 < d["light_hours"] else 0.0
    live_t = max(1.0, w["fish_t"] - max(0.0, w["dead_t"]))
    live_c = max(1.0, w["fish_c"])
    eaten_t = out_mg * (1.0 - stuck) * landed * (0.3 + 0.7 * lit) * food_value
    ratio_t = min(100.0, eaten_t / d["days"] / live_t / d["ration_mg_fish"])
    eaten_c = max(0.0, w["control_mg_day"]) * (0.3 + 0.7 * hand_lit) * food_value
    ratio_c = min(100.0, eaten_c / live_c / d["ration_mg_fish"])
    food_t = min(1.25, 1.5 * ratio_t / (0.5 + ratio_t))
    food_c = min(1.25, 1.5 * ratio_c / (0.5 + ratio_c))
    temp = (min(60.0, max(0.0, w["water_c"])) - 28.5) / 4.0
    acid = (min(14.0, max(0.0, w["ph"])) - 7.4) / 1.2
    amm = min(100.0, max(0.0, w["ammonia_mg_l"]))
    oxygen = min(1.0, max(0.0, w["flow_lph"]) / 60.0)
    env = math.exp(-temp * temp) * math.exp(-acid * acid) * oxygen / (1.0 + amm * amm)
    d["gain_base_t_mm"] = 5.0 * food_t * env
    d["gain_extra_t_mm"] = 3.0 * lit * food_t * env
    d["gain_c_mm"] = 5.0 * food_c * env
    w["anaes_mg_l"] = d["set_anaes_mg_l"]

def check_s7(w, d, look):
    look("feed left in the hopper, bench balance, g", d["hopper_left_g"], 1.8, 2.8, stops=False)
    look("fish netted from the scheduled tank", round(min(1000.0, max(0.0, w["fish_t"] - w["dead_t"]))), 11, 12)
    look("stopwatch time until fish lose balance, s", 120.0 * 160.0 / max(1.0, w["anaes_mg_l"]), 60.0, 240.0)

def act_s8(w, d):
    d["end_px_mm"] = 12000.0 / min(5000.0, max(50.0, w["end_cam_mm"]))

def check_s8(w, d, look):
    look("image scale from the ruler, pixels per mm", d["end_px_mm"], 37.0, 43.0)

def result(w, d, effect):
    true_t = w["start_t_mm"] + d["gain_base_t_mm"] + effect * d["gain_extra_t_mm"]
    true_c = w["start_c_mm"] + d["gain_c_mm"]
    mixed = min(1.0, max(0.0, w["mixed_frac"]))
    group_t = (1.0 - mixed) * true_t + mixed * true_c
    group_c = (1.0 - mixed) * true_c + mixed * true_t
    cam = min(5000.0, max(50.0, w["end_cam_mm"]))
    dist = min(6000.0, max(20.0, cam - w["end_gap_mm"]))
    scale = (12000.0 / dist) / max(0.1, d["end_px_mm"])
    tilt = math.radians(min(90.0, max(-90.0, w["end_tilt_t_deg"])))
    still = 1.0 - 0.1 * min(1.0, max(0.0, 1.0 - w["anaes_mg_l"] / 120.0))
    end_t = group_t * math.cos(tilt) * still * scale + w["end_click_t_mm"]
    end_c = group_c * still * scale
    return (end_t - d["start_meas_t_mm"]) - (end_c - d["start_meas_c_mm"])

FLAT = 1.5
