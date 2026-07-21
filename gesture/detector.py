import cv2
import mediapipe as mp
import time

from gesture.classifier import GestureClassifier
from gesture import state


class HandDetector:

    def __init__(self):

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.drawer = mp.solutions.drawing_utils

        self.classifier = GestureClassifier()

        # Screenshot timer
        self.capture_start = None

    def detect(self, frame):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = self.hands.process(rgb)

        landmarks = None

        # Reset when no hand is visible
        if not results.multi_hand_landmarks:
            self.capture_start = None
            state.current_gesture = "No Hand"
            return frame, landmarks

        hand = results.multi_hand_landmarks[0]

        self.drawer.draw_landmarks(
            frame,
            hand,
            self.mpHands.HAND_CONNECTIONS
        )

        h, w, _ = frame.shape

        landmarks = []

        for idx, lm in enumerate(hand.landmark):

            x = int(lm.x * w)
            y = int(lm.y * h)

            landmarks.append((idx, x, y))

            cv2.circle(frame, (x, y), 4, (0, 255, 255), -1)

        # -------------------------
        # Gesture Detection
        # -------------------------

        gesture = self.classifier.classify(landmarks)

        state.current_gesture = gesture
        state.confidence = 98

        cv2.putText(
            frame,
            f"Gesture : {gesture}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        # -------------------------
        # Screenshot Gesture
        # Hold Open Palm for 2 sec
        # -------------------------

        if gesture == "Open Palm":

            if self.capture_start is None:
                self.capture_start = time.time()

            elapsed = time.time() - self.capture_start

            remaining = max(0, 2 - elapsed)

            cv2.putText(
                frame,
                f"📸 Hold... {remaining:.1f}s",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            if elapsed >= 2:

                state.take_screenshot = True
                state.last_action = "Screenshot"

                self.capture_start = None

        else:

            self.capture_start = None

        return frame, landmarks