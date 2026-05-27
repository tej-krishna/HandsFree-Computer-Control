from app_detector import open_application
import webbrowser
import urllib.parse


def handle(task):
    action = task.get("action")
    query = task.get("search_query")
    raw_text = (task.get("raw") or "").lower()

    # ------------------------
    # 🌐 WEBSITE MAP
    # ------------------------
    WEBSITE_MAP = {
        "youtube": "https://www.youtube.com/",
        "facebook": "https://www.facebook.com/",
        "linkedin": "https://www.linkedin.com/",
        "ieee": "https://ieeexplore.ieee.org/",
        "ieee xplore": "https://ieeexplore.ieee.org/",
        "chatgpt": "https://chat.openai.com/",
        "github": "https://github.com/",
        "gmail": "https://mail.google.com/"
    }

    # ------------------------
    # OPEN CHROME
    # ------------------------
    if action == "open":
        for site, url in WEBSITE_MAP.items():
            if site in raw_text:
                print(f"[CHROME] Opening {site}...")
                webbrowser.open(url)
                return

        print("[CHROME] Opening Chrome...")
        open_application("chrome")
        return

    # ------------------------
    # 🌍 OPEN WEBSITE DIRECTLY
    # ------------------------
    if action == "open":
        for site, url in WEBSITE_MAP.items():
            if site in raw_text:
                print(f"[CHROME] Opening {site}...")
                webbrowser.open(url)
                return

    # ------------------------
    # 🔍 ENGINE DETECTION
    # ------------------------
    def detect_engine():
        if "youtube" in raw_text:
            return "youtube"

        if "ieee" in raw_text:
            return "ieee"

        if "chatgpt" in raw_text or "gpt" in raw_text:
            return "chatgpt"

        if "images" in raw_text or action == "search_images":
            return "images"

        return "google"

    # ------------------------
    # 🔍 SEARCH HANDLER
    # ------------------------
    if action in ["search", "search_images"]:
        if not query:
            print("[CHROME] No search query found")
            return

        engine = detect_engine()
        encoded_query = urllib.parse.quote(query)

        # 🎥 YOUTUBE
        if engine == "youtube":
            url = f"https://www.youtube.com/results?search_query={encoded_query}"
            print(f"[CHROME] Searching YouTube: {query}")

        # 🖼️ GOOGLE IMAGES
        elif engine == "images":
            url = f"https://www.google.com/search?tbm=isch&q={encoded_query}"
            print(f"[CHROME] Searching Images: {query}")

        # 📚 IEEE XPLORE
        elif engine == "ieee":
            url = f"https://ieeexplore.ieee.org/search/searchresult.jsp?queryText={encoded_query}"
            print(f"[CHROME] Searching IEEE Xplore: {query}")

        # 🤖 CHATGPT
        elif engine == "chatgpt":
            url = "https://chat.openai.com/"
            print("[CHROME] Opening ChatGPT...")

        # 🔍 GOOGLE
        else:
            url = f"https://www.google.com/search?q={encoded_query}"
            print(f"[CHROME] Searching Google: {query}")

        webbrowser.open(url)
        return

    # ------------------------
    # UNKNOWN
    # ------------------------
    print("[CHROME] Unknown action:", action)