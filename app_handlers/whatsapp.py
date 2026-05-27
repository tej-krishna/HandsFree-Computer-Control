from app_detector import open_application
import pyautogui
import time


def open_chat(contact):
    print(f"[WHATSAPP] Opening chat with {contact}...")

    # Open WhatsApp
    open_application("whatsapp")
    time.sleep(3)

    # Search contact
    pyautogui.hotkey("ctrl", "f")
    time.sleep(1)

    pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("backspace")

    pyautogui.write(contact, interval=0.05)
    time.sleep(2)

    pyautogui.press("enter")
    time.sleep(2)

    print("[WHATSAPP] Chat opened")

def handle(task):
    action = task.get("action")
    contact = task.get("contact")
    message = task.get("message")

    # ------------------------
    # OPEN WHATSAPP
    # ------------------------
    if action == "open":
        print("[WHATSAPP] Opening WhatsApp...")
        open_application("whatsapp")
        return

    if action == "status":
        open_application("whatsapp")
        time.sleep(3)
        
        pyautogui.click(28,160)
        time.sleep(.5)
        pyautogui.click(107,287)

    # ------------------------
    # OPEN CHAT
    # ------------------------
    if action == "open_chat":
        print(f"[WHATSAPP] Opening chat with {contact}...")

        open_application("whatsapp")
        time.sleep(3)

        pyautogui.hotkey("ctrl", "f")
        time.sleep(0.5)

        pyautogui.hotkey("ctrl", "a")
        pyautogui.press("backspace")

        pyautogui.write(contact, interval=0.03)
        time.sleep(1.5)

        pyautogui.press("down")
        pyautogui.press("enter")

        return

    # ------------------------
    # SEND MESSAGE
    # ------------------------
    if action == "send_message":
        print(f"[WHATSAPP] Sending '{message}' to {contact}...")

        handle({
            "action": "open_chat",
            "contact": contact
        })

        time.sleep(1)

        pyautogui.write(message, interval=0.02)
        pyautogui.press("enter")

        return

    # ------------------------
    # VOICE CALL 📞
    # ------------------------
    if action == "voice_call":
        print(f"[WHATSAPP] Calling {contact}...")

        handle({
            "action": "open_chat",
            "contact": contact
        })

        time.sleep(2)

        try:
            # Try to find the icon dynamically, fallback to coordinates
            try:
                voice_icon = pyautogui.locateCenterOnScreen("voice_call_icon.png", confidence=0.8)
                if voice_icon:
                    pyautogui.click(voice_icon)
                else:
                    raise Exception("Icon not found")
            except Exception:
                print("[WHATSAPP] Voice call icon not found visually, using fallback coordinates.")
                pyautogui.click(1186, 72)
                time.sleep(.5)
                pyautogui.click(955, 188)
                
            print("[WHATSAPP] Voice call started")

        except Exception as e:
            print("[WHATSAPP ERROR]", e)

        return

    # ------------------------
    # VIDEO CALL 🎥
    # ------------------------
    if action == "video_call":
        print(f"[WHATSAPP] Video calling {contact}...")

        handle({
            "action": "open_chat",
            "contact": contact
        })

        time.sleep(2)

        try:
            # Try to find the icon dynamically, fallback to coordinates
            try:
                video_icon = pyautogui.locateCenterOnScreen("video_call_icon.png", confidence=0.8)
                if video_icon:
                    pyautogui.click(video_icon)
                else:
                    raise Exception("Icon not found")
            except Exception:
                print("[WHATSAPP] Video call icon not found visually, using fallback coordinates.")
                pyautogui.click(1186, 72)
                time.sleep(.5)
                pyautogui.click(1144, 185)
                
            print("[WHATSAPP] Video call started")

        except Exception as e:
            print("[WHATSAPP ERROR]", e)

        return

    # ------------------------
    # BLOCK CONTACT 🚫
    # ------------------------
    if action == "block":
        print(f"[WHATSAPP] Blocking {contact}...")

        handle({
            "action": "open_chat",
            "contact": contact
        })

        time.sleep(2)

        try:
            try:
                menu_icon = pyautogui.locateCenterOnScreen("menu_dots_icon.png", confidence=0.8)
                if menu_icon:
                    pyautogui.click(menu_icon)
                else:
                    raise Exception("Menu icon not found")
            except Exception:
                print("[WHATSAPP] Menu icon not found visually, using fallback coordinates.")
                pyautogui.click(1328, 69)
            
            time.sleep(1)

            # Step 2: Click "Block"
            pyautogui.click(1217, 448)
            time.sleep(1)

            # Step 3: Confirm block
            pyautogui.click(860, 471)

            print("[WHATSAPP] Contact blocked")

        except Exception as e:
            print("[WHATSAPP ERROR]", e)

        return

    # ------------------------
    # CLEAR CHAT
    # ------------------------
    if action == "clear_chat":
        print(f"[WHATSAPP] Clearing chat with {contact}...")

        handle({
            "action": "open_chat",
            "contact": contact
        })

        time.sleep(2)

        try:
            try:
                menu_icon = pyautogui.locateCenterOnScreen("menu_dots_icon.png", confidence=0.8)
                if menu_icon:
                    pyautogui.click(menu_icon)
                else:
                    raise Exception("Menu icon not found")
            except Exception:
                print("[WHATSAPP] Menu icon not found visually, using fallback coordinates.")
                pyautogui.click(1328, 69)
            
            time.sleep(1)

            # Step 2: Click "Clear chat"
            pyautogui.click(1244, 485)
            time.sleep(1)

            # Step 3: Confirm
            pyautogui.click(845, 440)

        except Exception as e:
            print("[WHATSAPP ERROR]", e)

        return

    # ------------------------
    # UNKNOWN
    # ------------------------
    print("[WHATSAPP] Unknown action:", action)