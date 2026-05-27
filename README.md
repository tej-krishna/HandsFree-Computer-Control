# 🖐️ HANDSFREE - Smart Dual-Mode Assistant

**HANDSFREE** is an advanced, dual-mode automation assistant that lets you control your computer using **Hand Gestures** (via Webcam) and **Voice Commands**. Switch seamlessly from visual cursor control to complex natural language task execution.

---

## ✨ Features

### ✋ Gesture Mode (Default)
Control your system effortlessly with hand tracking powered by **MediaPipe** and **OpenCV**:
- **Right Hand:** Act as a virtual mouse. Move your index finger to move the cursor. Pinch to Left/Right Click. Adjust System Volume by changing the distance between your thumb and index finger.
- **Left Hand:** Adjust Screen Brightness.
- **Switch Modes:** Perform a specific gesture `[0,1,1,0,0]` with your left hand to activate Voice Assistant Mode.
- **Stop Gesture:** Close both fists to safely exit the application.

### 🎙️ Voice Assistant Mode
Triggered dynamically, this mode uses **SpeechRecognition** and advanced **NLP (spaCy & RapidFuzz)** to understand natural language and execute commands:
- **Smart App Routing:** Open specific websites (YouTube, ChatGPT, IEEE) or local apps (File Explorer, WhatsApp, Chrome).
- **Deep Integrations:** 
  - *WhatsApp:* Automatically open chats, send messages, block contacts, or initiate voice/video calls.
  - *File Explorer:* Safely search for files in your personal directories and share them directly to WhatsApp contacts.
- **Complex Task Segmentation:** Can parse and execute multiple tasks mentioned in a single breath (e.g., *"Open WhatsApp and message John"*).

---

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/HANDSFREE.git
   cd HANDSFREE
   ```

2. **Create a virtual environment (Recommended):**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install the spaCy NLP Model:**
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Setup WhatsApp Automation Icons (Optional but Recommended):**
   Take small screenshots of the following WhatsApp icons and save them in the root directory. (If not provided, the script falls back to hardcoded coordinates):
   - `voice_call_icon.png`
   - `video_call_icon.png`
   - `menu_dots_icon.png`

---

## 🚀 Usage

Run the main script to start the application in Gesture Mode:
```bash
python main.py
```

### 🗣️ Voice Commands Examples
Once you switch to Voice Assistant Mode, you can say things like:
- *"Open Google Chrome and search for machine learning."*
- *"Send hello how are you to Alex on WhatsApp."*
- *"Find files named presentation in documents."*
- *"Video call Sarah."*
- *"Exit"* (Returns you to Gesture Mode)

---

## 📂 Project Architecture
- `main.py`: Entry point handling the Gesture Mode loop.
- `main_assistant.py`: Entry point for the Voice Assistant Mode.
- `assistant_brain.py`: The NLP engine for parsing intent, extracting apps, actions, and messages.
- `executor.py`: Dispatcher that maps the parsed JSON to the correct app handler.
- `app_handlers/`: Contains modular automation scripts (`chrome.py`, `whatsapp.py`, `file explorer.py`).

### 📊 Workflow Diagram
```mermaid
graph TD
    %% Input Layer
    subgraph Input Layer
        W[📷 Webcam]
        M[🎤 Microphone]
    end

    %% Perception Layer
    subgraph Perception Layer
        HT[✋ hand_tracker.py <br/> OpenCV & MediaPipe]
        STT[🗣️ SpeechRecognition <br/> Google API]
    end

    %% Logic Layer
    subgraph Logic & Understanding Layer
        GL[🧠 gesture_logic.py <br/> Finger State Detection]
        NLP[🧠 assistant_brain.py <br/> spaCy & RapidFuzz]
    end

    %% Routing Layer
    subgraph Routing Layer
        MAIN[⚙️ main.py <br/> System Controller]
        EXEC[⚙️ executor.py <br/> Task Dispatcher]
    end

    %% Execution Layer
    subgraph Execution Layer
        ACT[💻 actions.py <br/> OS Level Control]
        AH[📦 app_handlers/ <br/> Specific App Scripts]
        
        subgraph Handlers
            CH[🌐 chrome.py]
            WA[💬 whatsapp.py]
            FE[📁 file explorer.py]
        end
    end

    %% Connections - Gesture Flow
    W --> HT
    HT --> GL
    GL --> MAIN
    MAIN -- "Right Hand / Left Hand" --> ACT
    ACT -- "Mouse / Volume / Brightness" --> OS((🖥️ Windows OS))

    %% Connection - Mode Switch
    MAIN -- "Gesture [0,1,1,0,0] triggers" --> STT

    %% Connections - Voice Flow
    M --> STT
    STT -- "Raw Text" --> NLP
    NLP -- "Structured JSON Tasks" --> EXEC
    EXEC --> AH
    AH --> CH
    AH --> WA
    AH --> FE

    %% Execution outputs
    CH --> OS
    WA --> OS
    FE --> OS
```

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/yourusername/HANDSFREE/issues).
