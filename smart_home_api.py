from typing import List, Dict, Any

# ✅ Full device registry with initial states
device_states = {
    "bedroom_light": {"status": "off", "brightness": 100, "aliases": ["bedroom light"]},
    "kitchen_light": {"status": "off", "brightness": 100, "aliases": ["kitchen light"]},
    "livingroom_light": {"status": "off", "brightness": 100, "aliases": ["living room light"]},
    "kids_room_light": {"status": "off", "brightness": 100, "aliases": ["kids room light"]},
    "front_door": {"status": "closed", "aliases": ["front door", "main door"]},
    "smart_alarm_clock": {"status": "off", "aliases": ["alarm clock"]},
    "ceiling_fan": {"status": "off", "speed": 0, "aliases": ["fan"]},
    "window_blinds": {"status": "closed", "aliases": ["blinds"]},
    "smart_mirror": {"status": "off", "aliases": ["mirror"]},
    "electric_toothbrush": {"status": "off", "aliases": ["toothbrush"]},
    "hair_dryer": {"status": "off", "aliases": ["hair dryer"]},
    "smart_thermostat": {"status": "off", "temperature": 22, "aliases": ["thermostat", "ac", "air conditioner"]},
    "smart_kettle": {"status": "off", "aliases": ["kettle"]},
    "air_purifier": {"status": "off", "aliases": ["purifier"]},
    "smart_oven": {"status": "off", "aliases": ["oven"]},
    "garbage_disposal": {"status": "off", "aliases": ["disposal"]},
    "smart_speaker": {"status": "off", "volume": 50, "aliases": ["speaker"]},
    "robot_vacuum": {"status": "docked", "aliases": ["vacuum", "robot vacuum"]},
    "smart_tv": {"status": "off", "aliases": ["tv"]},
    "sound_system": {"status": "off", "aliases": ["stereo", "sound system"]},
    "smart_curtains": {"status": "closed", "aliases": ["curtains"]},
    "air_conditioning": {"status": "off", "aliases": ["ac"]},
    "smart_doorbell": {"status": "idle", "aliases": ["doorbell"]},
    "security_camera": {"status": "on", "recording": False, "aliases": ["camera", "cameras", "security cameras"]},
    "garage_door_opener": {"status": "closed", "aliases": ["garage door"]},
    "car_charger": {"status": "disconnected", "aliases": ["charger"]},
    "sprinkler_system": {"status": "off", "aliases": ["sprinklers"]},
    "security_lights": {"status": "off", "aliases": ["security lights"]},
    "water_filter": {"status": "on", "aliases": ["filter"]},
    "smart_fridge_display": {"status": "on", "aliases": ["fridge display"]},
    "wine_cooler": {"status": "off", "aliases": ["wine cooler"]},
    "fireplace": {"status": "off", "aliases": ["fireplace"]},
    "smart_desk_lamp": {"status": "off", "aliases": ["desk lamp"]},
    "printer": {"status": "idle", "aliases": ["printer"]},
    "shredder": {"status": "off", "aliases": ["shredder"]},
    "humidifier": {"status": "off", "aliases": ["humidifier"]},
    "white_noise_machine": {"status": "off", "aliases": ["white noise machine"]},
    "heated_towel_rack": {"status": "off", "aliases": ["towel rack"]},
    "smart_scale": {"status": "off", "aliases": ["scale"]},
    "medicine_cabinet": {"status": "closed", "aliases": ["medicine cabinet"]},
    "ice_maker": {"status": "off", "aliases": ["ice maker"]},
    "spice_rack": {"status": "closed", "aliases": ["spice rack"]},
    "cutting_board": {"status": "clean", "aliases": ["cutting board"]},
    "blender": {"status": "off", "aliases": ["blender"]},
    "food_processor": {"status": "off", "aliases": ["food processor"]},
    "pressure_cooker": {"status": "off", "aliases": ["pressure cooker"]},
    "washing_machine": {"status": "off", "aliases": ["washing machine"]},
    "dryer": {"status": "off", "aliases": ["dryer"]},
    "iron": {"status": "off", "aliases": ["iron"]},
    "dehumidifier": {"status": "off", "aliases": ["dehumidifier"]},
    "sump_pump": {"status": "idle", "aliases": ["sump pump"]},
    "tool_cabinet": {"status": "closed", "aliases": ["tool cabinet"]},
    "workbench": {"status": "unused", "aliases": ["workbench"]},
    "pool_heater": {"status": "off", "aliases": ["pool heater"]},
    "pool_pump": {"status": "off", "aliases": ["pool pump"]},
    "hot_tub": {"status": "off", "aliases": ["hot tub"]},
    "garden_hose": {"status": "off", "aliases": ["garden hose"]},
    "outdoor_speakers": {"status": "off", "aliases": ["outdoor speakers"]},
    "patio_heater": {"status": "off", "aliases": ["patio heater"]},
    "outdoor_grill": {"status": "off", "aliases": ["grill"]},
    "package_box": {"status": "locked", "aliases": ["package box"]},
    "mailbox": {"status": "empty", "aliases": ["mailbox"]},
    "motion_sensors": {"status": "active", "aliases": ["motion sensors"]},
    "smart_lock": {"status": "locked", "aliases": ["lock"]},
    "intercom": {"status": "idle", "aliases": ["intercom"]},
    "smart_chandelier": {"status": "off", "aliases": ["chandelier"]},
    # Safety & monitoring
    "smoke_detector": {"status": "on", "aliases": ["smoke detector"]},
    "co_detector": {"status": "on", "aliases": ["co detector"]},
    "baby_monitor": {"status": "on", "aliases": ["baby monitor"]},
    "water_heater": {"status": "off", "temperature": 45, "aliases": ["water heater"]},
    "garage_light": {"status": "off", "brightness": 100, "aliases": ["garage light"]},
    "doorbell_camera": {"status": "on", "recording": False, "aliases": ["doorbell camera"]},
}

# Aliases for easier LLM matching
DEVICE_ALIASES = {
    "security camera": "security_camera",
    "front door": "front_door",
    "main door": "front_door",
    "garage door": "garage_door_opener",
    "living room light": "livingroom_light",
    "kitchen light": "kitchen_light",
    "bedroom light": "bedroom_light",
    "kids room light": "kids_room_light",
    "water heater": "water_heater",
    "doorbell camera": "doorbell_camera",
    "smoke detector": "smoke_detector",
    "co detector": "co_detector",
    "fan": "ceiling_fan",
    "ac": "air_conditioning",
    "thermostat": "smart_thermostat",
    "light": "light",
    "lights": "light",
}

def get_device_status_all() -> str:
    """Returns the status of all known devices in a formatted string."""
    responses = []
    for dev_name, dev_info in device_states.items():
        state_str = ", ".join(f"{k}={v}" for k, v in dev_info.items() if k != "aliases")
        responses.append(f"{dev_name.replace('_', ' ')}: {state_str}")
    return "\n".join(responses)

def control_device(device: str, location: str, action: str, value: Any = None) -> str:
    responses = []

    # Normalize the input device and location from the LLM
    norm_device = DEVICE_ALIASES.get(device.lower(), device.lower()).replace(" ", "_")
    norm_location = location.lower().replace(" ", "_")
    
    matched_devices = []

    # --- New and improved matching logic ---
    if norm_device == "light" and norm_location == "all":
        # Handle the special "all lights" case specifically
        for dev_name in device_states:
            if "_light" in dev_name:
                matched_devices.append(dev_name)
    elif norm_location == "all":
        # Handle "all" for a specific device type (e.g., "all fans")
        for dev_name in device_states:
            if norm_device in dev_name:
                matched_devices.append(dev_name)
    else:
        # Handle all other specific device and location matches
        for dev_name, dev_info in device_states.items():
            # Check for exact matches on both device and location
            is_device_match = (norm_device.replace("_", " ") in dev_name.replace("_", " ") or
                                norm_device.replace("_", " ") in [a.lower() for a in dev_info.get("aliases", [])])
            is_location_match = (norm_location.replace("_", " ") in dev_name.replace("_", " ") or
                                norm_location.replace("_", " ") in [a.lower() for a in dev_info.get("aliases", [])])
            
            # Combine logic for specific cases (e.g., front_door is both a device and location)
            if is_device_match and is_location_match:
                matched_devices.append(dev_name)

    if not matched_devices:
        return f"No such device found: {device} ({location})"

    for dev_name in matched_devices:
        dev = device_states[dev_name]

        # Map common brightness fields
        if isinstance(value, dict):
            value = value.get("brightness") or value.get("level") or value.get("percentage")

        # --- Lights ---
        if "light" in dev_name:
            if action in ["turn_on", "on"]:
                dev["status"] = "on"
                responses.append(f"Turned on the {dev_name.replace('_',' ')}.")
            elif action in ["turn_off", "off"]:
                dev["status"] = "off"
                responses.append(f"Turned off the {dev_name.replace('_',' ')}.")
            elif action in ["dim", "set_brightness"] and value is not None:
                try:
                    val = int(value)
                    val = max(0, min(100, val))
                    dev["brightness"] = val
                    dev["status"] = "on" if val > 0 else "off"
                    responses.append(f"Set brightness of {dev_name.replace('_',' ')} to {val}%.")
                except (ValueError, TypeError):
                    responses.append(f"Invalid brightness value '{value}' for {dev_name.replace('_',' ')}.")
            elif action in ["get_status", "status", "check_status"]:
                state_str = ", ".join(f"{k}={v}" for k, v in dev.items() if k != "aliases")
                responses.append(f"{dev_name.replace('_',' ')}: {state_str}")
            else:
                responses.append(f"Unknown action '{action}' for {dev_name.replace('_',' ')}.")
        
        # --- Fans ---
        elif "fan" in dev_name:
            if action in ["turn_on", "on"]:
                dev["status"] = "on"
                responses.append(f"Turned on the {dev_name.replace('_',' ')}.")
            elif action in ["turn_off", "off"]:
                dev["status"] = "off"
                responses.append(f"Turned off the {dev_name.replace('_',' ')}.")
            elif action in ["set_speed"] and value is not None:
                try:
                    spd = int(value)
                    dev["speed"] = max(0, min(5, spd))
                    dev["status"] = "on" if spd > 0 else "off"
                    responses.append(f"Set speed of {dev_name.replace('_',' ')} to {dev['speed']}.")
                except (ValueError, TypeError):
                    responses.append(f"Invalid speed '{value}' for {dev_name.replace('_',' ')}.")
            elif action in ["get_status", "status"]:
                state_str = ", ".join(f"{k}={v}" for k, v in dev.items() if k != "aliases")
                responses.append(f"{dev_name.replace('_',' ')}: {state_str}")
            else:
                responses.append(f"Unknown action '{action}' for {dev_name.replace('_',' ')}.")
        
        # --- Doors / Locks ---
        elif "door" in dev_name or "lock" in dev_name:
            if action in ["open", "unlock"]:
                dev["status"] = "open" if "door" in dev_name else "unlocked"
                responses.append(f"Opened/unlocked {dev_name.replace('_',' ')}.")
            elif action in ["close", "lock"]:
                dev["status"] = "closed" if "door" in dev_name else "locked"
                responses.append(f"Closed/locked {dev_name.replace('_',' ')}.")
            elif action in ["get_status", "status"]:
                state_str = ", ".join(f"{k}={v}" for k, v in dev.items() if k != "aliases")
                responses.append(f"{dev_name.replace('_',' ')}: {state_str}")
            else:
                responses.append(f"Unknown action '{action}' for {dev_name.replace('_',' ')}.")
        
        # --- Thermostats / Water Heater ---
        elif "thermostat" in dev_name or "water_heater" in dev_name:
            if action in ["set_temperature", "set_temp"] and value is not None:
                try:
                    temp = int(value)
                    dev["temperature"] = temp
                    dev["status"] = "on"
                    responses.append(f"Set temperature of {dev_name.replace('_',' ')} to {temp}°C.")
                except (ValueError, TypeError):
                    responses.append(f"Invalid temperature '{value}' for {dev_name.replace('_',' ')}.")
            elif action in ["turn_on", "on"]:
                dev["status"] = "on"
                responses.append(f"Turned on {dev_name.replace('_',' ')}.")
            elif action in ["turn_off", "off"]:
                dev["status"] = "off"
                responses.append(f"Turned off {dev_name.replace('_',' ')}.")
            elif action in ["get_status", "status"]:
                state_str = ", ".join(f"{k}={v}" for k, v in dev.items() if k != "aliases")
                responses.append(f"{dev_name.replace('_',' ')}: {state_str}")
            else:
                responses.append(f"Unknown action '{action}' for {dev_name.replace('_',' ')}.")

        # --- Speakers / Volume ---
        elif "speaker" in dev_name or "sound_system" in dev_name:
            if action in ["turn_on", "on"]:
                dev["status"] = "on"
                responses.append(f"Turned on {dev_name.replace('_',' ')}.")
            elif action in ["turn_off", "off"]:
                dev["status"] = "off"
                responses.append(f"Turned off {dev_name.replace('_',' ')}.")
            elif action in ["set_volume", "volume"] and value is not None:
                try:
                    vol = int(value)
                    dev["volume"] = max(0, min(100, vol))
                    responses.append(f"Set volume of {dev_name.replace('_',' ')} to {vol}%.")
                except (ValueError, TypeError):
                    responses.append(f"Invalid volume '{value}' for {dev_name.replace('_',' ')}.")
            elif action in ["get_status", "status"]:
                state_str = ", ".join(f"{k}={v}" for k, v in dev.items() if k != "aliases")
                responses.append(f"{dev_name.replace('_',' ')}: {state_str}")
            else:
                responses.append(f"Unknown action '{action}' for {dev_name.replace('_',' ')}.")

        # --- Generic / fallback ---
        else:
            if action in ["get_status", "status"]:
                state_str = ", ".join(f"{k}={v}" for k, v in dev.items() if k != "aliases")
                responses.append(f"{dev_name.replace('_',' ')}: {state_str}")
            else:
                responses.append(f"Action '{action}' not implemented for {dev_name.replace('_',' ')}.")
    
    return "\n".join(responses)