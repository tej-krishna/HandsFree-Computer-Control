import subprocess
import json
import shutil
import os


# -------------------------------
# GET INSTALLED APPS (NAMES ONLY)
# -------------------------------
def get_installed_apps():
    result = subprocess.run(
        ["powershell", "-Command", "Get-StartApps | ConvertTo-Json"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return []

    try:
        data = json.loads(result.stdout)
        data = data if isinstance(data, list) else [data]

        # return only app names in lowercase
        return [app["Name"].lower() for app in data if "Name" in app]

    except Exception as e:
        print(f"[ERROR] Failed to parse installed apps: {e}")
        return []


# -------------------------------
# GET FULL APP DATA (Name + AppID)
# -------------------------------
def get_apps_full_data():
    result = subprocess.run(
        ["powershell", "-Command", "Get-StartApps | ConvertTo-Json"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return []

    try:
        data = json.loads(result.stdout)
        return data if isinstance(data, list) else [data]
    except Exception as e:
        print(f"[ERROR] Failed to parse full app data: {e}")
        return []


# -------------------------------
# CHECK APPLICATION EXISTS
# -------------------------------
def check_application(app_name):
    app_name = app_name.lower()

    apps = get_installed_apps()

    for app in apps:
        if app_name in app:
            return f"Found (Store App): {app}"

    # Check PATH apps
    if shutil.which(app_name + ".exe"):
        return f"Found (Desktop App): {app_name}"

    return "Application not found"


# -------------------------------
# OPEN APPLICATION (REAL)
# -------------------------------
def open_application(app_name):
    app_name = app_name.lower()

    # 1. Try Store Apps (via AppID)
    apps = get_apps_full_data()

    for app in apps:
        name = app.get("Name", "").lower()

        if app_name in name:
            try:
                app_id = app.get("AppID")
                print(f"[APP] Opening {name}...")
                os.system(f'explorer shell:AppsFolder\\{app_id}')
                return True
            except Exception as e:
                print(f"[ERROR] Failed to open Store App {name}: {e}")
                continue

    # 2. Try Desktop Apps (PATH)
    exe_path = shutil.which(app_name + ".exe")

    if exe_path:
        print(f"[APP] Opening {app_name}...")
        os.startfile(exe_path)
        return True

    print("[APP] Application not found")
    return False