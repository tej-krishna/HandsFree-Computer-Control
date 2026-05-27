# HANDSFREE: Project Documentation

## Overview
HANDSFREE is a dual-mode smart assistant application that allows users to interact with their computer using both **Hand Gestures** and **Voice Commands**. The system seamlessly transitions between controlling the system visually and taking complex verbal requests to automate computer tasks.

## System Workflow

The project operates in two primary modes:

### 1. Gesture Mode (Default)
When the application starts, it enters Gesture Mode using the webcam.
- **Tracking:** `hand_tracker.py` uses MediaPipe to detect and map landmarks for up to two hands.
- **Logic:** `gesture_logic.py` interprets the finger states (open/closed).
- **Actions (`actions.py`):** 
  - **Left Hand:**
    - Controls screen brightness (distance between thumb and index finger).
    - **Mode Switch:** A specific gesture `[0,1,1,0,0]` switches the system to **Assistant Mode**.
  - **Right Hand:**
    - Controls system volume (distance between thumb and index finger).
    - Acts as a virtual mouse. The index finger moves the cursor (`actions.move_cursor_box`).
    - Pinching/closing index and middle fingers trigger left/right mouse clicks.
- **Stop Gesture:** Closing both fists `[0,0,0,0,0]` stops the gesture mode and exits the application.

### 2. Voice Assistant Mode
Triggered from Gesture Mode, the application switches to `main_assistant.py` where it listens for voice commands via `speech_recognition` (`speech_to_text.py`).

- **Command Capture:** The microphone captures user speech.
- **Brain/Understanding:** `assistant_brain.py` processes the text.
  - It segments the command into multiple tasks (e.g., if the user uses "and", "then").
  - It uses NLP (`spacy`) and fuzzy matching (`rapidfuzz`) to extract the target **app**, **action**, **contact**, **message**, and **search query**.
  - It routes specific commands to specific known apps (like WhatsApp, Chrome, File Explorer).
- **Execution:** `executor.py` takes the parsed tasks and runs them.
  - It dynamically loads the appropriate handler from the `app_handlers/` directory (e.g., `chrome.py`, `whatsapp.py`, `file_explorer.py`).
  - If a specific handler is not found, it uses a smart fallback to open the app using the operating system's native commands (`start` or `subprocess`).
- **Return:** Saying "exit", "quit", "stop", or "close" returns the user to Gesture Mode.

## Core Modules

* **`main.py`**: The entry point. Manages the main application loop, webcam feed, and drawing the gesture UI.
* **`main_assistant.py`**: The voice assistant loop. Handles speech-to-text and delegates tasks to the brain.
* **`hand_tracker.py`**: A wrapper around `mediapipe.solutions.hands` to extract hand coordinates and types (Left/Right).
* **`actions.py`**: Contains OS-level commands (via `pyautogui` and `screen_brightness_control`) to adjust brightness, volume, and control the mouse.
* **`assistant_brain.py` / `task_understanding.py`**: The NLP engine that parses natural language into structured task dictionaries (action, app, target).
* **`executor.py`**: The dispatcher that routes structured tasks to their respective app handlers.
* **`app_handlers/`**: A directory containing specific automation scripts for different applications (e.g., web scraping Chrome, navigating File Explorer, automating WhatsApp).
