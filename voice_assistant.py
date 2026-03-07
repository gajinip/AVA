import speech_recognition as sr  # type: ignore
import pyttsx3  # type: ignore
import webbrowser
import subprocess
import time


class AVA:
    mouse_mode = False
    mode = "idle"
    logs = []
    running = False # Added to track state

    def __init__(self):
        # Initial config for main thread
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
        temp_engine = pyttsx3.init()
        temp_engine.setProperty("rate", 160)
        temp_engine.say(text)
        temp_engine.runAndWait()
        self.mode = "listening"

    # ================= LISTEN =================
    def listen(self):
        self.mode = "listening"
        self.add_log("System: Adjusting for noise...") 

        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            self.add_log("Listening...")
            try:
                # Timeout prevents the thread from hanging
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
            except sr.WaitTimeoutError:
                self.mode = "idle"
                return ""

        try:
            self.add_log("Recognizing...") # Visual feedback for logs
            text = self.recognizer.recognize_google(audio).lower()
            self.add_log(f"User: {text}") 
            return text
        except sr.UnknownValueError:
            self.add_log("AVA: I didn't catch that.")
            self.mode = "idle"
            return ""
        except sr.RequestError:
            self.add_log("AVA: API Error. Check connection.")
            self.mode = "idle"
            return ""

    # ================= MAIN LOOP =================
    def run(self):
        # Re-initialize engine INSIDE the running thread
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty("rate", 160)
        except Exception as e:
            self.add_log(f"Engine Error: {e}")

        self.speak("System active. How can I help?")

        while self.running:
            try:
                text = self.listen()
                if not text:
                   continue

                if "power on mouse" in text:
                    self.mouse_mode = True
                    self.speak("Mouse control activated")
                elif "power off mouse" in text:
                    self.mouse_mode = False
                    self.speak("Mouse control deactivated")
                elif "search for" in text:
                    query = text.replace("search for", "").strip()
                    self.speak(f"Searching for {query}")
                    webbrowser.open(f"https://www.google.com/search?q={query}")
                elif "open youtube" in text:
                    self.speak("Opening YouTube")
                    webbrowser.open("https://youtube.com")
                elif "open app" in text:
                    query = text.replace("open app", "").strip()
                    self.speak(f"Opening {query}")
                    subprocess.Popen(query)
                elif "open browser" in text:
                    self.speak("Opening browser")
                    subprocess.Popen("chrome")

                elif "stop listening" in text or "sleep" in text:
                    self.speak("Going to sleep")
                    self.running = False 
                    self.mode = "idle"
                    break

            except Exception as e:
                self.add_log(f"Voice Error: {e}")
                self.running = False
                self.mode = "idle"
                break