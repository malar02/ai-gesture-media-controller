class GestureClassifier:

    def classify(self, landmarks):

        if landmarks is None:
            return "No Hand"

        # Finger tip IDs
        tip_ids = [4, 8, 12, 16, 20]

        fingers = []

        # ----- Thumb -----
        if landmarks[4][1] > landmarks[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # ----- Other fingers -----
        for tip in tip_ids[1:]:

            if landmarks[tip][2] < landmarks[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        # ----------------------------
        # Gestures
        # ----------------------------

        # ✊
        if fingers == [0, 0, 0, 0, 0]:
            return "Fist"

        # ✋
        if fingers == [1, 1, 1, 1, 1]:
            return "Open Palm"

        # 👍
        if fingers == [1, 0, 0, 0, 0]:
            return "Thumbs Up"

        # ✌
        if fingers == [0, 1, 1, 0, 0]:
            return "Peace"

        # ☝
        if fingers == [0, 1, 0, 0, 0]:
            return "Point Up"

        # 👇
        if fingers == [0, 0, 1, 0, 0]:
            return "Point Down"

        return "Unknown"