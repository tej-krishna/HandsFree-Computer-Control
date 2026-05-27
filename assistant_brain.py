import re
import spacy
from rapidfuzz import process, fuzz

# Load NLP model
nlp = spacy.load("en_core_web_sm")

# ------------------------
# CONFIG
# ------------------------

from app_detector import get_installed_apps

APPS = get_installed_apps()

ACTION_MAP = {
    "open": "open",
    "start": "open",
    "launch": "open",

    "search": "search",
    "find": "search",
    "look up": "search",

    "send": "send_message",
    "message": "send_message",

    "play": "play",
}

# ------------------------
# TASK SEGMENTATION
# ------------------------

def segment_tasks(command):
    command = command.lower()

    connectors = r',|\band\b|\bthen\b|\bafter that\b|\balso\b|\bnext\b|\bfinally\b'

    tasks = re.split(connectors, command)

    return [task.strip() for task in tasks if task.strip()]


# ------------------------
# EXTRACTION FUNCTIONS
# ------------------------

def extract_app(task):
    task = task.lower()

    app_names = [
        app["Name"].lower() if isinstance(app, dict) else app.lower()
        for app in APPS
    ]

    # -------------------------
    # 🔥 SMART SEARCH ROUTING
    # -------------------------
    file_keywords = ["file explorer", "folder", "downloads", "documents", "desktop"]

    if any(word in task for word in ["search", "find", "look"]):
        if any(word in task for word in file_keywords):
            return "file explorer"
        return "chrome"

    # 🔥 SHARE SHOULD USE FILE EXPLORER
    if "share" in task:
        return "file explorer"
    
    # 🔥 PRIORITY APPS
    priority_apps = ["whatsapp", "chrome","file explorer"]

    for app in priority_apps:
        if app in task:
            return app

    # 🧠 EXTRACT RELEVANT PHRASE
    match = re.search(r"(on|in|open|launch)\s+([a-zA-Z0-9 ]+)", task)

    if match:
        candidate = match.group(2).strip()
    else:
        words = task.split()
        candidate = " ".join(words[-2:])

    # 🎯 CONTROLLED FUZZY MATCH
    match = process.extractOne(candidate, app_names)

    if match and match[1] > 75:
        if len(match[0].split()) > 4:
            return None
        return match[0]
        
    return None

 
def extract_action(task):
    task = task.lower()
    
    if "status" in task:
        return "status"

    # 🖼️ IMAGE SEARCH
    if any(word in task for word in ["image", "images", "photos", "pictures", "pics"]):
        if any(word in task for word in ["show", "give", "get", "search", "find", "look"]):
            return "search_images"

    # 🎥 VIDEO CALL
    if "video call" in task:
        return "video_call"

    # 📞 VOICE CALL
    if "voice call" in task or "audio call" in task or "call" in task:
        return "voice_call"

    # 🚫 BLOCK
    if "block" in task:
        return "block"

    # 🧹 CLEAR CHAT
    if "clear chat" in task:
        return "clear_chat"

    # 💬 CHAT
    if "chat" in task:
        return "open_chat"
    
    # 📤 SHARE FILE
    if "share" in task and "to" in task:
        return "share_file"

    # ✉️ MESSAGE
    if "send" in task or "message" in task:
        return "send_message"

    # -------------------------
    # 📂 FILE SEARCH (NATURAL LANGUAGE)
    # -------------------------
    if any(phrase in task for phrase in [
        "files named","file named","files called","file called","find","look up","search"
    ]):
        return "search"

    # 🚀 OPEN
    if "open" in task or "launch" in task or "start" in task or "show me" in task:
        return "open"

    return "unknown"


def extract_contact(task):
    patterns = [
         # 🔥 SHARE SUPPORT
        r"share\s+.+?\s+to\s+([a-zA-Z0-9 ]+?)(?:\s+(?:on|in|via)\b)",
        
        # 🔥 send/message: "send hi to johnny on whatsapp"
        r"(?:send|message)\s+.+?\s+to\s+([a-zA-Z0-9 ]+?)(?:\s+(?:on|in|via)\b)",

        # 🔥 send/message: "send hi to johnny"
        r"(?:send|message)\s+.+?\s+to\s+([a-zA-Z0-9 ]+)$",

        # 🔥 call/chat/block: "call rahul on whatsapp"
        r"(?:call|video call|voice call|chat|block)\s+(?:to\s+|with\s+)?([a-zA-Z0-9 ]+?)(?:\s+(?:on|in|via)\b)",

        # 🔥 call/chat/block: "call rahul"
        r"(?:call|video call|voice call|chat|block)\s+(?:to\s+|with\s+)?([a-zA-Z0-9 ]+)$",
    ]

    for pattern in patterns:
        match = re.search(pattern, task)
        if match:
            name = match.group(1).strip()

            # 🔥 Clean unwanted trailing words
            name = re.sub(r"\b(on|in|via|to|with)\b.*", "", name).strip()

            return name

    return None


def extract_message(task):
    patterns = [
        r"send (.+?) to",
        r"message (.+?) to"
    ]

    for pattern in patterns:
        match = re.search(pattern, task)
        if match:
            return match.group(1).strip()

    return None


def extract_search_query(task):
    task = task.lower()

    patterns = [
        r"(?:files?|documents?)\s+(?:named|called)\s+(.+?)(?:\s+(?:in|on)\s+\w+)?$",
        r"(?:show|give|get|look for|search|find)\s+(?:me\s+)?(?:the\s+)?(?:images|photos|pictures|pics)\s+(?:of|for)\s+(.+?)(?:\s+(?:on|in)\s+\w+)?$",
        r"(?:images|photos|pictures|pics)\s+(?:of|for)\s+(.+?)(?:\s+(?:on|in)\s+\w+)?$",
        r"search (.+)",
        r"find (.+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, task)
        if match:
            query = match.group(1).strip()

            # 🔥 CLEAN FIXES
            query = re.sub(r"^for\s+", "", query)

            query = re.sub(
                r"\s+(on|in)\s+(youtube|ieee|ieee xplore|chatgpt|google|chrome|file explorer)\b.*",
                "",
                query
            )

            return query

    return None

def extract_share_details(task):
    task = task.lower()

    file_match = re.search(r"share (.*?) in", task)
    file_name = file_match.group(1).strip() if file_match else None

    location_match = re.search(r"in (\w+)", task)
    location = location_match.group(1) if location_match else None

    return file_name, location

# ------------------------
# TASK UNDERSTANDING
# ------------------------

def understand_task(task):
    task = task.lower()
    doc = nlp(task)
    file_name, location = extract_share_details(task)
    
    return {
        "app": extract_app(task),
        "action": extract_action(task),
        "contact": extract_contact(task),
        "message": extract_message(task),
        "search_query": extract_search_query(task),
        "file_name": file_name,        # ✅ NEW
        "location": location,
        "raw": task
    }


# ------------------------
# PIPELINE
# ------------------------

def process_command(command):
    tasks = segment_tasks(command)

    results = []
    for task in tasks:
        results.append(understand_task(task))

    return results