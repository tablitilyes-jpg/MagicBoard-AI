
import cv2
import base64


class Camera:

    def __init__(self):
        self.cap = None

    # Start camera
    def start(self):

        self.cap = cv2.VideoCapture(0)

        if self.cap.isOpened():
            return True

        self.stop()
        return False

    # Read camera frame
    def read_frame(self):

        if self.cap is None:
            return None

        ret, frame = self.cap.read()

        if not ret:
            return None

        return frame

    # Convert frame to Base64
    def frame_to_base64(self, frame):

        success, buffer = cv2.imencode(".jpg", frame)

        if not success:
            return None

        return base64.b64encode(
            buffer
        ).decode("utf-8")

    # Stop camera
    def stop(self):

        if self.cap is not None:

            self.cap.release()
            self.cap = None
