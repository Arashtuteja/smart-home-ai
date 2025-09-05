#llm_interface.py

import subprocess
import json
import re

def normalize_command(cmd):
    if isinstance(cmd, dict):
        device = cmd.get("device", "").lower().replace(" ", "_")
        location = cmd.get("location", "").lower().replace(" ", "_")

        # Normalize device
        if device in ["all_lights", "lights", "lightbulbs", "lamps"]:
            cmd["device"] = "light"
        else:
            cmd["device"] = device.replace("_", " ")

        # Normalize location
        if location in ["all_rooms", "entire_house", "whole_home", "all"]:
            cmd["location"] = "all"
        else:
            cmd["location"] = location.replace("_", " ")

        # ✅ Default location fallback
        if not cmd.get("location") or cmd["location"].strip() == "" or cmd["location"].lower() == "unknown":
            cmd["location"] = "all"

    return cmd

def safe_parse_multiple_json(raw_output):
    """Try parsing multiple JSON objects from LLM output."""
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_output.strip(), flags=re.MULTILINE)

    try:
        parsed = json.loads(cleaned)
        if isinstance(parsed, dict):
            return [normalize_command(parsed)]
        elif isinstance(parsed, list):
            return [normalize_command(p) for p in parsed]
    except json.JSONDecodeError:
        pass

    objects = []
    for match in re.finditer(r"{.*?}", cleaned, flags=re.DOTALL):
        try:
            obj = json.loads(match.group())
            objects.append(normalize_command(obj))
        except json.JSONDecodeError:
            continue

    return objects if objects else None

def query_llm(user_input):
    system_prompt = """
You are a smart home assistant. Your job is to understand the user's natural language commands and convert them into a structured JSON format.

If the user's input is a conversational greeting, a general question, or a thank you, you MUST respond with the exact string "CONVERSATIONAL_RESPONSE".

Otherwise, you must return a single JSON array of objects.

You MUST only use the following devices and locations in your output. Do not make up any others.
- Devices: light, security light, smart thermostat, ceiling fan, window blinds, smart tv, air conditioning, smart doorbell, security camera, smart lock, garage door opener, sound system
- Locations: bedroom, kitchen, livingroom, kids room, garage, all, front door

Output format must always be a valid JSON array. Do not include any extra text.

Example 1:
User: lock the front door
Output:
[{"device": "smart lock", "location": "front door", "action": "lock"}]

Example 2:
User: open the front door
Output:
[{"device": "smart lock", "location": "front door", "action": "open"}]

Example 3:
User: check if any door is open or closed
Output:
[{"device": "smart lock", "location": "all", "action": "get_status"}]
...
Now, parse the following user input and respond ONLY with valid JSON or the string "CONVERSATIONAL_RESPONSE".
"""

    full_prompt = system_prompt.strip() + "\nUser command: " + user_input.strip()

    try:
        print(f"[LLM] Prompting Ollama with: {user_input}")
        result = subprocess.run(
            ["ollama", "run", "mistral"],
            input=full_prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=60
        )

        if result.returncode != 0:
            print(f"[ERROR] Ollama stderr: {result.stderr.decode()}")
            return None

        raw_output = result.stdout.decode().strip()
        commands = safe_parse_multiple_json(raw_output)
        
        # The change in the prompt will cause safe_parse_multiple_json to return an empty list `[]` for non-commands
        # instead of `None`. The main script's logic will then handle this gracefully.
        return commands

    except subprocess.TimeoutExpired:
        print("[ERROR] Ollama call timed out.")
        return None
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return None