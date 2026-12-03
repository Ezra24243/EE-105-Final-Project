import serial
import base64
import cv2
import numpy as np

# FROM SOMEWHERE ONLINE THAT I FORGOT (I just looked up the camera model)

# Replace this with your Arduino's actual serial port
PORT = "/dev/cu.usbmodem1101"
BAUD_RATE = 230400

ser = serial.Serial(PORT, BAUD_RATE, timeout=5)

while True:
    line = ser.readline().strip()

    try:
        data = base64.b64decode(line, validate=True)

        # Check start-of-frame marker
        if data[:3] != bytes([0xFF, 0xA0, 0xFF]):
            continue

        # Read image dimensions
        width = int.from_bytes(data[4:8], "little")
        height = int.from_bytes(data[8:12], "little")

        # Extract image pixels
        pixels = np.frombuffer(data[12:], dtype=np.uint8)

        if len(pixels) != width * height:
            continue

        frame = pixels.reshape((height, width))
        print("Camera resolution:", frame.shape)
        cv2.imshow("Arduino OV7675 Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    except (ValueError, base64.binascii.Error):
        continue

ser.close()
cv2.destroyAllWindows()
