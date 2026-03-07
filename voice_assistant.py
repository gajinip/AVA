import speech_recognition as sr  # type: ignore
import pyttsx3  # type: ignore
import webbrowser
import subprocess
import time


class AVA:

    mouse_mode = False
    mode = "idle"
    logs = []

    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 160)
        self.recognizer = sr.Recognizer()
        

    # ================= LOG FUNCTION =================
    def add_log(self, text):
        print(text)
        self.logs.append(text)

        if len(self.logs) > 20:
            self.logs.pop(0)

    # ================= SPEAK =================
    def speak(self, text):

        self.mode = "speaking"

        self.add_log(f"AVA: {text}")

        self.engine.say(text)
        self.engine.runAndWait()

        self.mode = "idle"

    # ================= LISTEN =================
    def listen(self):

        self.mode = "listening"

        with sr.Microphone() as source:

            self.add_log("Listening...")

            self.recognizer.adjust_for_ambient_noise(source)
            audio = self.recognizer.listen(source)

        try:

            text = self.recognizer.recognize_google(audio).lower()

            self.add_log(f"User: {text}")

            self.mode = "idle"

            return text

        except:

            self.add_log("Could not understand")

            self.mode = "idle"

            return ""

    # ================= MAIN LOOP =================
    def run(self):
        self.running = True # Reset every time the gesture starts it
        self.speak("System active. How can I help?")

        while self.running:
            try:
                text = self.listen() #
                if not text:
                   continue

                if "power on mouse" in text:
                    self.mouse_mode = True # Now shared with main.py
                    self.speak("Mouse control activated")

                elif "power off mouse" in text:
                    self.mouse_mode = False
                    self.speak("Mouse control deactivated")

                # ===== GOOGLE SEARCH =====
                elif "search for" in text:

                    query = text.replace("search for", "").strip()

                    self.speak(f"Searching for {query}")

                    webbrowser.open(
                        f"https://www.google.com/search?q={query}"
                    )

                # ===== YOUTUBE =====
                elif "open youtube" in text:

                    self.speak("Opening YouTube")
                    webbrowser.open("https://youtube.com")

                # ===== OPEN APP =====
                elif "open app" in text:

                    query = text.replace("open app", "").strip()

                    self.speak(f"Opening {query}")

                    subprocess.Popen(query)

                # ===== OPEN BROWSER =====
                elif "open browser" in text:

                    self.speak("Opening browser")

                    subprocess.Popen("chrome")

                # ===== EXIT =====
                elif "stop listening" in text or "sleep" in text:
                    self.speak("Going to sleep")
                    self.running = False # This exits the loop safely

            except Exception as e:
                self.add_log(f"Voice Error: {e}")
                self.running = False
                self.mode = "idle"
