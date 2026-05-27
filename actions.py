import pyautogui
import time
import screen_brightness_control as sbc

pyautogui.FAILSAFE = False

class Actions:
    def __init__(self):
        self.prev_x, self.prev_y = 0, 0
        self.smooth_factor = 2

        # 🔊 Volume control cooldown
        self.last_volume_time = 0

        # 💡 Brightness control cooldown
        self.last_brightness_time = 0

    # ================= CURSOR =================
    def move_cursor_box(self, x, y, box, screen_size):
        x1, y1, x2, y2 = box
        screen_w, screen_h = screen_size

        norm_x = (x - x1) / (x2 - x1)
        norm_y = (y - y1) / (y2 - y1)

        norm_x = max(0, min(1, norm_x))
        norm_y = max(0, min(1, norm_y))

        target_x = int(norm_x * screen_w)
        target_y = int(norm_y * screen_h)

        curr_x = self.prev_x + (target_x - self.prev_x) / self.smooth_factor
        curr_y = self.prev_y + (target_y - self.prev_y) / self.smooth_factor

        pyautogui.moveTo(int(curr_x), int(curr_y))

        self.prev_x, self.prev_y = curr_x, curr_y

    # ================= CLICK =================
    def left_click(self):
        pyautogui.click()

    def right_click(self):
        pyautogui.rightClick()

    # ================= SCROLL =================
    def scroll(self, amount):
        pyautogui.scroll(amount)

    # ================= VOLUME =================
    def volume_up(self):
        if time.time() - self.last_volume_time > 0.2:
            pyautogui.press("volumeup")
            self.last_volume_time = time.time()

    def volume_down(self):
        if time.time() - self.last_volume_time > 0.2:
            pyautogui.press("volumedown")
            self.last_volume_time = time.time()

    # ================= BRIGHTNESS =================
    def brightness_up(self):
        if time.time() - self.last_brightness_time > 0.2:
            try:
                current = sbc.get_brightness(display=0)[0]
                sbc.set_brightness(min(100, current + 5))
                self.last_brightness_time = time.time()
            except Exception:
                pass

    def brightness_down(self):
        if time.time() - self.last_brightness_time > 0.2:
            try:
                current = sbc.get_brightness(display=0)[0]
                sbc.set_brightness(max(0, current - 5))
                self.last_brightness_time = time.time()
            except Exception:
                pass

    # ================= RESET =================
    def reset_assistant(self):
        pass