# ava2
AVA2: Voice & Gesture Assistant
AVA2 is a Python-based desktop assistant designed for hands-free system control, featuring voice recognition and automated command execution.

✨ Features
Voice Commands: Execute searches, open websites, and launch local applications.

System Control: Integrated subprocess management to open browsers and system apps.

Gesture Integration: Support for hand/mouse gesture control.

Mode Management: Includes "Active," "Idle," and "Sleep" states for efficient listening.

🚀 Getting Started
Installation
Clone the repository:

Bash
git clone https://github.com/YOUR_USERNAME/AVA2.git
cd AVA2
Set up virtual environment:

Bash
python -m venv .venv
.\.venv\Scripts\activate
Install dependencies:

Bash
pip install -r requirements.txt
🛠️ Usage
Run the assistant via the main entry point:

Bash
python main.py
Supported Voice Commands
"Search for [query]": Opens Google with your search term.

"Open YouTube": Launches YouTube in the default browser.

"Open App [name]": Launches a specific local application.

"Stop listening" / "Sleep": Puts the assistant into idle mode.

📁 Project Structure
main.py: Main application entry point.

voice_assistant.py: Core logic for voice command processing.

gesture_controller.py: Logic for gesture-based interactions.

app.py: Flask/Web interface controller.

static/ & templates/: Frontend assets for the UI.
