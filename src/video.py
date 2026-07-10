import cv2
class Video:
    def __init__(self, source=0):
        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            raise IOError(f"Could not open video source: {source}")

    def read(self):
        return self.cap.read()

    def release(self):
        self.cap.release()