from app_detector import open_application
import os
import subprocess
import time 
import pyautogui

def handle(task):
    action = task.get("action")
    query = task.get("search_query")
    raw = (task.get("raw") or "").lower()

    # ------------------------
    # 📂 COMMON PATHS
    # ------------------------
    USER_HOME = os.path.expanduser("~")

    PATHS = {
        "desktop": os.path.join(USER_HOME, "Desktop"),
        "downloads": os.path.join(USER_HOME, "Downloads"),
        "documents": os.path.join(USER_HOME, "Documents"),
        "pictures": os.path.join(USER_HOME, "Pictures"),
        "music": os.path.join(USER_HOME, "Music"),
        "videos": os.path.join(USER_HOME, "Videos"),
    }

    # ------------------------
    # OPEN FILE EXPLORER
    # ------------------------
    if action == "open":
        print("[EXPLORER] Opening File Explorer...")

        # open specific folder if mentioned
        for name, path in PATHS.items():
            if name in raw:
                print(f"[EXPLORER] Opening {name} folder...")
                
                subprocess.Popen(f'explorer "{path}"')  # ✅ FIX
                
                return

        open_application("explorer")
        return

    # ------------------------
    # OPEN FILE 📄
    # ------------------------
    if action == "open_file":
        print(f"[EXPLORER] Opening file '{query}'...")

        if not query:
            print("[EXPLORER] No file specified")
            return

        # Restrict search to common directories instead of the whole USER_HOME
        search_paths = [PATHS["desktop"], PATHS["downloads"], PATHS["documents"], PATHS["pictures"]]
        
        for base_path in search_paths:
            if not os.path.exists(base_path):
                continue
            for root, dirs, files in os.walk(base_path):
                for file in files:
                    if query.lower() in file.lower():
                        file_path = os.path.join(root, file)
                        os.startfile(file_path)
                        print(f"[EXPLORER] File opened from {file_path}")
                        return

        print("[EXPLORER] File not found in common directories")
        return


    # ------------------------
    # 🔍 SEARCH IN FILE EXPLORER (UI BASED)
    # ------------------------
    if action == "search":
        print(f"[EXPLORER] Searching for '{query}'...")

        # Step 1: Open File Explorer
        subprocess.Popen("explorer")
        time.sleep(2)

        # Step 2: Focus search bar (CTRL + F or CTRL + E)
        pyautogui.hotkey("ctrl", "e")
        time.sleep(0.5)

        # Step 3: Clear existing text
        pyautogui.hotkey("ctrl", "a")
        pyautogui.press("backspace")

        # Step 4: Type search query
        pyautogui.write(query, interval=0.05)
        time.sleep(0.5)

        # Step 5: Press Enter
        pyautogui.press("enter")

        print("[EXPLORER] Search started in File Explorer")
        return
    
    # ------------------------
    # 🖼️ IMAGE FOLDER (SPECIAL CASE)
    # ------------------------
    if action == "search_images":
        print("[EXPLORER] Opening Pictures folder...")

        pictures_path = os.path.join(os.path.expanduser("~"), "Pictures")

        subprocess.Popen(f'explorer "{pictures_path}"')

        return
    
    # ------------------------
    # 📤 SHARE FILE
    # ------------------------
    if action == "share_file":
        print("[EXPLORER] Share command detected")

        file_name = task.get("file_name")
        location = task.get("location", "downloads")
        contact = task.get("contact")

        if not file_name or not contact:
            print("[EXPLORER] Missing file name or contact")
            return

        base_path = PATHS.get(location, USER_HOME)

        print(f"[EXPLORER] Searching for '{file_name}' in {location}...")

        found_path = None
        for root, dirs, files in os.walk(base_path):
            for file in files:
                if file_name.lower() in file.lower():
                    found_path = os.path.join(root, file)
                    break

        if not found_path:
            print("[EXPLORER] File not found")
            return

        print(f"[EXPLORER] Found file: {found_path}")

        # ------------------------
        # OPEN FILE IN EXPLORER (SELECT IT)
        # ------------------------
        subprocess.Popen(f'explorer /select,"{found_path}"')
        time.sleep(3)

        # ------------------------
        # COPY REAL FILE
        # ------------------------
        pyautogui.hotkey("ctrl", "c")
        time.sleep(1)

        # ------------------------
        # OPEN WHATSAPP CHAT
        # ------------------------
        from app_handlers.whatsapp import open_chat

        open_chat(contact)
        time.sleep(3)

        # ------------------------
        # PASTE & SEND
        # ------------------------
        pyautogui.hotkey("ctrl", "v")
        time.sleep(2)

        pyautogui.press("enter")

        print("[EXPLORER] File sent successfully 🚀")

    # ------------------------
    # UNKNOWN
    # ------------------------
    print("[EXPLORER] Unknown action:", action)