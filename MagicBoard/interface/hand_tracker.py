
import cv2
import mediapipe as mp
import math


class HandTracker:

    def __init__(self):

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.mp_draw = mp.solutions.drawing_utils

        self.pointer_position = None
        self.is_pinching = False

    def detect(self, frame):

        self.pointer_position = None
        self.is_pinching = False

        # Mirror camera image
        frame = cv2.flip(frame, 1)

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.hands.process(rgb_frame)

        if results.multi_hand_landmarks:

            hand = results.multi_hand_landmarks[0]

            self.mp_draw.draw_landmarks(
                frame,
                hand,
                self.mp_hands.HAND_CONNECTIONS
            )

            index = hand.landmark[8]
            thumb = hand.landmark[4]

            height, width, _ = frame.shape

            x = int(index.x * width)
            y = int(index.y * height)

            # Position of index finger
            self.pointer_position = (
                index.x,
                index.y
            )

            # Distance between thumb and index
            distance = math.hypot(
                thumb.x - index.x,
                thumb.y - index.y
            )

            # Detect pinch
            self.is_pinching = distance < 0.05

            cv2.circle(
                frame,
                (x, y),
                10,
                (0, 255, 0),
                -1
            )

        return frame

    def close(self):

        self.hands.close()
