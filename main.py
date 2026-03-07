import cv2 # type: ignore
import pyautogui  # type: ignore
import threading
import time
from gesture_controller import vision
from app import ava

# ================== CONSTANTS ==================
COOLDOWN = 1.5
SCREEN_W, SCREEN_H = pyautogui.size()

# ================== OBJECTS ==================
v = vision()

last_action_time = 0
voice_thread = None


# ================== VOICE THREAD ==================
def run_voice():
    while True:
       ava.run()

def start(self):

    while True:
        try:
            ava.run()
        except Exception as e:
            self.add_log(f"Error: {e}")
        
        time.sleep(0.5)

def start_listening(self, log_callback=None):

        while True:

            try:
                command = ava.listen()

                if command:

                    if log_callback:
                        log_callback(f"You: {command}")

                    self.speak("Processing command")

            except Exception as e:
                print("Voice Error:", e)
# ================== GESTURE THREAD ==================
def run_gesture():
    global last_action_time, voice_thread

    cap = cv2.VideoCapture(0)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            continue

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = v.hands.process(rgb)

        if results.multi_hand_landmarks:
            hand = results.multi_hand_landmarks[0]
            v.mp_draw.draw_landmarks(frame, hand, v.mp_hands.HAND_CONNECTIONS)

            fingers = v.fingers(hand)
            now = time.time()

            # ========== MOUSE MODE ==========
            if ava.mouse_mode:


                if fingers == [1, 0, 0, 0]:
                    x = int(hand.landmark[8].x * SCREEN_W)
                    y = int(hand.landmark[8].y * SCREEN_H)
                    pyautogui.moveTo(x, y, duration=0.1)

                elif fingers == [0, 0, 0, 0]:
                    pyautogui.click()
                    time.sleep(0.3)

            # ========== GESTURE MODE ==========
            else:
                if now - last_action_time > COOLDOWN:

                    # ✊ SCROLL DOWN
                    if fingers == [0, 0, 0, 0] :
                        pyautogui.scroll(-300)
                        last_action_time = now

                    # ✋ SCROLL UP
                    elif fingers == [1, 1, 1, 1]:
                        pyautogui.scroll(300)
                        last_action_time = now

                    #☝VOICE
                    elif fingers == [1,0,0,0] :
                        if voice_thread is None or not voice_thread.is_alive():
                            
                            voice_thread = threading.Thread(
                                target=run_voice,
                                daemon=True
                            )
                            voice_thread.start()

                            last_action_time = now

                    # ✌ MINIMIZE
                    elif fingers == [1, 1, 0, 0] and ava.mouse_mode == False:
                        pyautogui.hotkey("win", "down")
                        last_action_time = now

                    # 🤟 MAXIMIZE
                    elif fingers == [1, 1, 1, 0] and ava.mouse_mode == False:
                        pyautogui.hotkey("win", "up")
                        last_action_time = now

        
        cv2.imshow("AVA – Gesture Control", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
       
       run_gesture()
