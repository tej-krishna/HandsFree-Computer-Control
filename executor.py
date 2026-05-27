import importlib
import os
import subprocess


# ------------------------
# Convert app name → module name
# ------------------------

def get_module_name(app_name):
    app_name = app_name.lower()

    if "chrome" in app_name:
        return "chrome"

    if "whatsapp" in app_name:
        return "whatsapp"
    
    if "file explorer" in app_name:
        return "file_explorer"   # fixed (no spaces)

    return None


# ------------------------
# Open App Fallback (SMART)
# ------------------------

def open_app(app_name):
    try:
        print(f"[INFO] Opening {app_name} (fallback mode)")

        app_name = app_name.lower().strip()

        # 🔥 Smart mapping for real apps
        app_map = {
            "microsoft edge": "msedge",
            "edge": "msedge",
            "ms edge": "msedge",

            "google chrome": "chrome",
            "chrome": "chrome",

            "whatsapp": "whatsapp",

            "notepad": "notepad",
            "calculator": "calc",
            "calc": "calc",

            "file explorer": "explorer",
            "explorer": "explorer",

            "cmd": "cmd",
            "command prompt": "cmd",

            "powershell": "powershell"
        }

        command = app_map.get(app_name, app_name)

        # ✅ Windows launch
        if os.name == "nt":
            os.system(f"start {command}")

        # ✅ Linux/Mac
        else:
            subprocess.Popen([command])

    except Exception as e:
        print(f"[ERROR] Could not open {app_name}: {e}")


# ------------------------
# Dynamic Handler Loader
# ------------------------

def route_to_handler(task):
    app = task.get("app")

    if not app:
        print("[ERROR] No app specified")
        return

    module_name = get_module_name(app)

    # If app not mapped → still try opening
    if not module_name:
        print(f"[WARNING] No handler mapping for {app}, trying to open directly...")
        open_app(app)
        return

    try:
        module = importlib.import_module(f"app_handlers.{module_name}")
        module.handle(task)

    except ModuleNotFoundError:
        # ✅ NEW FEATURE: handler missing → fallback open
        print(f"[WARNING] Handler not found for {app}, opening app instead...")
        open_app(app)

    except Exception as e:
        print(f"[ERROR] Failed to execute handler for {app}: {e}")


# ------------------------
# Execute Tasks Sequentially
# ------------------------

def execute_tasks(tasks):
    for i, task in enumerate(tasks, 1):
        print(f"\n⚙ Executing Task {i}:")
        route_to_handler(task)