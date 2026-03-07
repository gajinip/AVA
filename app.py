from flask import Flask, render_template, jsonify
import threading
from voice_assistant import AVA

app = Flask(__name__)
# Create the SINGLE shared instance here
ava = AVA()

# IMPORTANT: Import main AFTER defining ava to avoid circular imports
import main 

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start")
def start():
    # Start the vision system in a background thread
    threading.Thread(target=main.run_gesture, daemon=True).start()
    return jsonify({"status": "AVA Gesture System Started"})

@app.route("/logs")
def logs():
    # This pulls logs that main.py or voice_assistant.py wrote to the shared instance
    return jsonify({
        "logs": ava.logs,
        "mode": ava.mode
    })

@app.route("/status")
def status():
    return jsonify({"mode": ava.mode})

if __name__ == "__main__":
    # use_reloader=False is critical to prevent the script from starting twice
    app.run(debug=True, port=5000, use_reloader=False)