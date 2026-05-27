import spacy
import re
from rapidfuzz import process

# Load NLP model
nlp = spacy.load("en_core_web_sm")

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
    
    # -------------------------
    # 🔥 STEP 1: PRIORITY KEYWORDS (FAST + ACCURATE)
    # -------------------------
    priority_apps = ["whatsapp", "chrome", "youtube", "spotify"]

    for app in priority_apps:
        if app in task:
            return app

    # -------------------------
    # 🧠 STEP 2: EXTRACT RELEVANT PHRASE
    # -------------------------
    match = re.search(r"(on|in|open|launch)\s+([a-zA-Z0-9 ]+)", task)

    candidate = None
    if match:
        candidate = match.group(2).strip()
    else:
        # fallback: last 2 words (prevents long garbage match)
        words = task.split()
        candidate = " ".join(words[-2:])

    # -------------------------
    # 🎯 STEP 3: CONTROLLED FUZZY MATCH
    # -------------------------
    match = process.extractOne(candidate, app_names)

    if match and match[1] > 75:
        # 🚫 Reject overly long weird matches
        if len(match[0].split()) > 4:
            return None
        return match[0]

    return None


def extract_action(task):
    task = task.lower()

    # -------------------------
    # 🖼️ IMAGE SEARCH (SMART DETECTION)
    # -------------------------
    if any(word in task for word in ["image", "images", "photos", "pictures", "pics"]):
        if any(word in task for word in ["show", "give", "get", "search", "find", "look"]):
            return "search_images"

    # -------------------------
    # 🎥 VIDEO CALL
    # -------------------------
    if "video call" in task:
        return "video_call"

    # -------------------------
    # 📞 VOICE CALL
    # -------------------------
    if "voice call" in task or "audio call" in task or "call" in task:
        return "voice_call"

    # -------------------------
    # 🚫 BLOCK
    # -------------------------
    if "block" in task:
        return "block"

    # -------------------------
    # 🧹 CLEAR CHAT
    # -------------------------
    if "clear chat" in task:
        return "clear_chat"

    # -------------------------
    # 💬 CHAT
    # -------------------------
    if "chat" in task:
        return "open_chat"

    # -------------------------
    # ✉️ MESSAGE
    # -------------------------
    if "send" in task or "message" in task:
        return "send_message"

    # -------------------------
    # 🔍 NORMAL SEARCH
    # -------------------------
    if "search" in task or "find" in task or "look up" in task:
        return "search"

    # -------------------------
    # 🚀 OPEN
    # -------------------------
    if "open" in task or "launch" in task or "start" in task or "show me" in task:
        return "open"
    return "unknown"

def extract_contact(task):
    patterns = [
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
        # ✅ give/show/get images of X on chrome
        r"(?:show|give|get|look for|search|find)\s+(?:me\s+)?(?:the\s+)?(?:images|photos|pictures|pics)\s+(?:of|for)\s+(.+?)(?:\s+(?:on|in)\s+\w+)?$",

        # ✅ images of X
        r"(?:images|photos|pictures|pics)\s+(?:of|for)\s+(.+?)(?:\s+(?:on|in)\s+\w+)?$",

        # ✅ fallback normal search
        r"search (.+)",
        r"find (.+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, task)
        if match:
            query = match.group(1).strip()

            # 🔥 remove trailing junk like "on chrome"
            query = re.sub(r"^for\s+", "", query)   # remove starting "for"
            query = re.sub(r"\s+(on|in)\s+\w+$", "", query)  # remove "on chrome"

            return query

    return None

# ------------------------
# MAIN UNDERSTANDING
# ------------------------

def understand_task(task):
    task = task.lower()
    doc = nlp(task)  # reserved for future NLP upgrades

    result = {
        "app": extract_app(task),
        "action": extract_action(task),
        "contact": extract_contact(task),
        "message": extract_message(task),
        "search_query": extract_search_query(task),
        "raw": task
    }

    return result


# ------------------------
# TESTING
# ------------------------

if __name__ == "__main__":
    while True:
        task = input("\nEnter task: ")
        result = understand_task(task)

        # 🔥 Remove 'raw' only for display
        display_result = {k: v for k, v in result.items() if k != "raw"}

        print(display_result)