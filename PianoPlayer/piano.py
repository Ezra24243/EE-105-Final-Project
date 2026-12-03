
import serial
import pygame
import time
from pathlib import Path

notes_folder = Path(__file__).parent / "notes"

pygame.mixer.init()

notes = {
    "S1": pygame.mixer.Sound(str(notes_folder / "trimmed_piano.mf.C4.wav")),
    "S2": pygame.mixer.Sound(str(notes_folder / "trimmed_piano.mf.D4.wav")),
    "S3": pygame.mixer.Sound(str(notes_folder / "trimmed_piano.mf.E4.wav")),
    "S4": pygame.mixer.Sound(str(notes_folder / "trimmed_piano.mf.F4.wav")),
    "S5": pygame.mixer.Sound(str(notes_folder / "trimmed_piano.mf.G4.wav")),
    "S6": pygame.mixer.Sound(str(notes_folder / "trimmed_piano.mf.A4.wav")),
    "S7": pygame.mixer.Sound(str(notes_folder / "trimmed_piano.mf.B4.wav")),
    "S8": pygame.mixer.Sound(str(notes_folder / "trimmed_piano.mf.C5.wav"))
}

arduino = serial.Serial("/dev/cu.usbmodem1101", 9600)
time.sleep(2)

previous_button = "S0"

print("Press S1-S8 to play notes.")

while True:
    button = arduino.readline().decode().strip()

    if button != previous_button:
        if button in notes:
            notes[button].play()
            print("Playing:", button)

        previous_button = button
