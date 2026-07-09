from ultralytics import YOLO

class Detector:
    def __init__(self,model_name):
        self.model=YOLO(model_name)
    
    def detect(self,frame):
        result=self.model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=[0],
            conf=0.10,
            imgsz=960
        )

        return result