import cv2
import pyautogui
import math
import time
from hand_tracker import HandTracker
from gesture_logic import GestureLogic
from actions import Actions
from main_assistant import run_assistant


def get_distance(p1, p2):
    return math.hypot(p2[1] - p1[1], p2[2] - p1[2])


def run_gesture_mode():
    cap = cv2.VideoCapture(0)

    tracker = HandTracker()
    gesture = GestureLogic()
    action = Actions()

    screen_w, screen_h = pyautogui.size()

    margin = 100
    offset = 60

    prev_index = 0
    prev_middle = 0

    stop_start_time = None   # ⏱️ for stable stop gesture

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        # Drawing control box
        x1, y1 = margin, margin
        x2, y2 = w - margin, h - margin
        cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 255), 2)

        # Effective area
        x1_eff = x1 + offset
        y1_eff = y1 + offset
        x2_eff = x2 - offset
        y2_eff = y2 - offset

        frame, hands = tracker.find_hands(frame)

        # SAFE INITIALIZATION
        left_fingers = None
        left_landmarks = None
        right_hand = None
        right_fingers = None

        # ================= HAND DETECTION =================
        for hand in hands:

            if hand["type"] == "Left":
                left_landmarks = hand["landmarks"]
                left_fingers = gesture.fingers_status(left_landmarks, "Left")

            elif hand["type"] == "Right":
                right_hand = hand

        # Get right fingers if hand exists
        if right_hand is not None:
            right_fingers = gesture.fingers_status(right_hand["landmarks"], "Right")

        # ================= ✊ STOP GESTURE =================
        if left_fingers == [0,0,0,0,0] and right_fingers == [0,0,0,0,0]:

            cv2.putText(frame, "STOPPING GESTURE MODE", (10, 350),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

            if stop_start_time is None:
                stop_start_time = time.time()

            elif time.time() - stop_start_time > 1:  # hold for 1 sec
                cap.release()
                cv2.destroyAllWindows()
                return "exit"
        else:
            stop_start_time = None

        # ================= LEFT HAND =================
        if left_fingers is not None:

            # 🤖 ASSISTANT MODE
            if left_fingers == [0,1,1,0,0]:
                cv2.putText(frame, "SWITCHING TO ASSISTANT", (10, 300),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,0), 2)

                cv2.imshow("Gesture Control", frame)
                cv2.waitKey(500)

                cap.release()
                cv2.destroyAllWindows()

                return "assistant"

            # 💡 BRIGHTNESS CONTROL
            elif left_fingers == [1,1,0,0,0]:

                length = get_distance(left_landmarks[4], left_landmarks[8])

                if length > 120:
                    if time.time() - action.last_brightness_time > 0.2:
                        action.brightness_up()
                        action.last_brightness_time = time.time()

                elif length < 60:
                    if time.time() - action.last_brightness_time > 0.2:
                        action.brightness_down()
                        action.last_brightness_time = time.time()

                # UI
                cv2.putText(frame, "BRIGHTNESS", (10, 250),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,0), 2)

                x1b, y1b = left_landmarks[4][1], left_landmarks[4][2]
                x2b, y2b = left_landmarks[8][1], left_landmarks[8][2]
                cv2.line(frame, (x1b, y1b), (x2b, y2b), (0,255,255), 2)

        # ================= RIGHT HAND =================
        if right_hand is not None and right_fingers is not None:

            landmarks = right_hand["landmarks"]
            fingers = right_fingers

            if len(fingers) == 5:

                index = fingers[1]
                middle = fingers[2]

                # 🔊 VOLUME CONTROL
                if fingers == [1,1,0,0,0]:

                    length = get_distance(landmarks[4], landmarks[8])

                    if length > 120:
                        if time.time() - action.last_volume_time > 0.2:
                            action.volume_up()
                            action.last_volume_time = time.time()

                    elif length < 60:
                        if time.time() - action.last_volume_time > 0.2:
                            action.volume_down()
                            action.last_volume_time = time.time()

                    # UI
                    cv2.putText(frame, "VOLUME", (10, 200),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 2)

                    x1v, y1v = landmarks[4][1], landmarks[4][2]
                    x2v, y2v = landmarks[8][1], landmarks[8][2]
                    cv2.line(frame, (x1v, y1v), (x2v, y2v), (255,0,0), 2)

                # 🖱️ CURSOR MOVE
                elif fingers == [0,1,1,0,0]:

                    x, y = landmarks[8][1], landmarks[8][2]

                    x = max(x1_eff, min(x, x2_eff))
                    y = max(y1_eff, min(y, y2_eff))

                    action.move_cursor_box(
                        x, y,
                        (x1_eff, y1_eff, x2_eff, y2_eff),
                        (screen_w, screen_h)
                    )

                # 🖱️ CLICK
                if prev_index == 1 and index == 0:
                    action.left_click()

                if prev_middle == 1 and middle == 0:
                    action.right_click()

                prev_index = index
                prev_middle = middle

        cv2.imshow("Gesture Control", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
    return "exit"


def main():
    print("🚀 System Started (Gesture Mode)")

    while True:
        mode = run_gesture_mode()

        if mode == "assistant":
            print("🤖 Assistant Mode")
            run_assistant()
            print("🔄 Back to Gesture Mode")

        elif mode == "exit":
            print("👋 System Shutdown")
            break


if __name__ == "__main__":
    main()