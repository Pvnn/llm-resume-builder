import json
import re

def parse_chat_response(text: str) -> dict :
  try:
    # Remove triple backtick fencing if present
    cleaned = re.sub(r"^```json\n|```$", "", text.strip(), flags=re.IGNORECASE)
    
    # Now parse
    parsed = json.loads(cleaned)
    
    # Basic validation
    if "follow_up" not in parsed or "modify_resume" not in parsed:
      raise ValueError("Missing keys in JSON")

    return parsed
  except Exception as e:
    print("Error parsing response:", e)
    print(text)
    return {"follow_up": {"message" : "Sorry, we couldn't process your request."}, "modify_resume": "false"}

def parse_enhance_response(text: str) -> dict :
  try:
    # Remove triple backtick fencing if present
    cleaned = re.sub(r"^```json\n|```$", "", text.strip(), flags=re.IGNORECASE)
    # Now parse
    parsed = json.loads(cleaned)
    if "template_id" not in parsed or "data" not in parsed:
      raise ValueError("Missing keys in JSON")
    return parsed
  except Exception as e:
    print("Error parsing response:", e)