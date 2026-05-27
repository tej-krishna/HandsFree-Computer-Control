import speech_recognition as sr
from assistant_brain import process_command
from executor import execute_tasks

recognizer = sr.Recognizer()


# ------------------------
# 🎤 Get Voice Command
# ------------------------

def get_voice_command():
    try:
        with sr.Microphone() as source:
            print("\n🎤 Listening...")

            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source)

            print("⏳ Recognizing...")

            command = recognizer.recognize_google(audio)
            print("📝 You said:", command)

            return command.lower()

    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return None

    except sr.RequestError:
        print("❌ Network error (check internet)")
        return None


# ------------------------
# 🤖 Assistant Loop
# ------------------------

def run_assistant():
    print("🤖 Assistant Mode (say 'exit' to go back)")

    while True:
        command = get_voice_command()

        if not command:
            continue

        # 🔁 RETURN TO GESTURE MODE
        if command in ["quit", "exit", "stop", "close"]:
            print("🔄 Returning to Gesture Mode...")
            return

        tasks = process_command(command)

        print("\n🧠 Understood Tasks:")
        for t in tasks:
            display_task = {k: v for k, v in t.items() if k != "raw"}
            print(display_task)

        execute_tasks(tasks)


# ------------------------
# ▶ Run
# ------------------------

if __name__ == "__main__":
    run_assistant()