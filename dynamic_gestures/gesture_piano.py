
import cv2
import serial
import pygame
import threading
import time

from pathlib import Path
from main_controller import MainController
from utils import targets


PORT = "/dev/cu.usbmodem1101"
BAUD_RATE = 9600
FADE_MS = 50

BASE = Path(__file__).resolve().parent
NOTES_FOLDER = Path.home() / "PianoPlayer" / "notes"




pygame.mixer.pre_init(44100, -16, 2, 256)
pygame.mixer.init()
pygame.mixer.set_num_channels(8)

note_names = [
    "B3", "C4", "Db4", "D4", "Eb4",
    "E4", "F4", "Gb4", "G4", "Ab4",
    "A4", "Bb4", "B4", "C5", "Db5"
]

sounds = {}

for name in note_names:
    filename = NOTES_FOLDER / f"trimmed_piano.mf.{name}.wav"
    sounds[name] = pygame.mixer.Sound(str(filename))

natural_notes = {
    "S1": 1,    # C4
    "S2": 3,    # D4
    "S3": 5,    # E4
    "S4": 6,    # F4
    "S5": 8,    # G4
    "S6": 10,   # A4
    "S7": 12,   # B4
    "S8": 13    # C5
}


gesture = "natural"
current_note = "---"
pressed_button = "S---"
gesture_lock = threading.Lock()
running = threading.Event()
running.set()


def piano_loop():
    global current_note, pressed_button
    previous_button = "S0"
    current_channel = None

    try:
        with serial.Serial(PORT, BAUD_RATE, timeout=0.02) as arduino:
            time.sleep(2)
            arduino.reset_input_buffer()

            print("Arduino connected. Piano ready!")

            while running.is_set():
                if arduino.in_waiting == 0:
                    time.sleep(0.001)
                    continue

                line = arduino.readline().decode(
                    errors="ignore"
                ).strip()

                if line not in natural_notes and line not in ("S0", "S9"):
                    continue

                button = line
                while arduino.in_waiting:
                    next_line = arduino.readline().decode(
                        errors="ignore"
                    ).strip()
                    if next_line in natural_notes or next_line in ("S0", "S9"):
                        button = next_line

                if button == previous_button:
                    continue

                if current_channel is not None:
                    current_channel.fadeout(FADE_MS)
                    current_channel = None

                if button in natural_notes:
                    with gesture_lock:
                        current_gesture = gesture

                    offset = {
                        "natural": 0,
                        "sharp": 1,
                        "flat": -1
                    }[current_gesture]

                    note_index = natural_notes[button] + offset
                    note = note_names[note_index]

                    with gesture_lock:
                        current_note = note
                        pressed_button = button

                    current_channel = sounds[note].play()

                    print(
                        f"{button} | {current_gesture} | {note}"
                    )


                if button in ("S0", "S9"):
                    with gesture_lock:
                        current_note = "---"
                        pressed_button = "S---"
                previous_button = button

    except serial.SerialException as error:
        print("Arduino connection error:", error)
        running.clear()



def camera_loop():
    global gesture

    controller = MainController(
        str(BASE / "models/hand_detector.onnx"),
        str(BASE / "models/crops_classifier.onnx")
    )

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Could not open camera.")
        running.clear()
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    try:
        while running.is_set():
            ret, frame = cap.read()

            if not ret:
                continue

            frame = cv2.flip(frame, 1)

            bboxes, ids, labels = controller(frame)

            detected_gesture = "natural"

            if labels is not None:
                for label in labels:
                    if label is None:
                        continue

                    name = targets[int(label)]

                    if name == "like":
                        detected_gesture = "sharp"
                        break

                    elif name == "dislike":
                        detected_gesture = "flat"
                        break

                    elif name == "fist":
                        detected_gesture = "natural"

            with gesture_lock:
                gesture = detected_gesture

            with gesture_lock:
                camera_note = current_note
                camera_button = pressed_button

            cv2.putText(
                frame,
                f"Mode: {detected_gesture.upper()}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )


            cv2.putText(
                frame,
                f"Button: {camera_button}",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Note: {camera_note}",
                (20, 110),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.imshow("Gesture Piano", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                running.clear()
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()









if __name__ == "__main__":
    piano_thread = threading.Thread(
        target=piano_loop,
        daemon=True
    )

    try:
        piano_thread.start()
        camera_loop()

    except KeyboardInterrupt:
        print("\nStopping piano...")

    finally:
        running.clear()
        piano_thread.join(timeout=3)
        pygame.mixer.quit()
