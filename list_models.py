import os
import json
import google.generativeai as genai

# load config
working_directory = os.path.dirname(os.path.abspath(__file__))
config_file_path = os.path.join(working_directory, "config.json")
with open(config_file_path, "r", encoding="utf-8") as f:
    config = json.load(f)

api_key = config.get("GOOGLE_API_KEY")
if not api_key:
    raise SystemExit("GOOGLE_API_KEY not found in config.json")

# configure
genai.configure(api_key=api_key)

# list models
try:
    models = genai.list_models()
    print("Available models:")
    for m in models:
        # model may be an object or dict
        try:
            name = m.name
        except Exception:
            name = m.get("name") if isinstance(m, dict) else str(m)
        print(" -", name)
except Exception as e:
    print("Error listing models:", e)
    raise
