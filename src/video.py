import cv2

class Video:
    def __init__(self, cam_index=0):
        self.cap=cv2.VideoCapture(cam_index)
    
    def read(self):
        return self.cap.read()
    
    def release(self):
        self.cap.release()
    
    
        