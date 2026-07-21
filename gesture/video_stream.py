import cv2
import os
from datetime import datetime

from gesture.detector import HandDetector
from gesture import state

# Create screenshots folder automatically
os.makedirs("static/screenshots", exist_ok=True)

camera = cv2.VideoCapture(0)

detector = HandDetector()


def generate_frames():

    while True:

        success, frame = camera.read()

        if not success:
            break

        # Mirror camera
        frame = cv2.flip(frame, 1)

        # Detect hand
        frame, landmarks = detector.detect(frame)

        # -----------------------------
        # Screenshot Capture
        # -----------------------------
        if state.take_screenshot:

            filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".jpg"

            filepath = os.path.join(
                "static",
                "screenshots",
                filename
            )

            cv2.imwrite(filepath, frame)

            print(f"📸 Screenshot Saved: {filename}")

            state.last_action = "Screenshot"

            state.take_screenshot = False

        # Convert frame to JPEG
        ret, buffer = cv2.imencode(".jpg", frame)

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )