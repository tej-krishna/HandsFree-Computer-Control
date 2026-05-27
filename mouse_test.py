import pyautogui

prev = None

while True:
    pos = pyautogui.position()
    if pos != prev:
        print(pos)
        prev = pos