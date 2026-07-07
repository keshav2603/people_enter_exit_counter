from ultralytics import YOLO

class Detector:
    def __init__(self,model_name):
        self.model=YOLO(model_name)
    
    def detect(self,frame):
        result=self.model(frame,classes=[0])
        return result