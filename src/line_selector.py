import cv2
class LineSelector:
    def __init__(self):
        self.points=[]
        self.frame=None

    def mouse_callback(self,event,x,y,flags,param):
        if event == cv2.EVENT_LBUTTONDOWN and len(self.points) < 2:
            self.points.append((x, y))

            # Draw only the clicked point
            cv2.circle(self.frame, (x, y), 5, (0, 0, 255), -1)
            cv2.imshow("Frame", self.frame)
            if len(self.points) == 2:
                cv2.waitKey(500)

    def select(self,frame):
        self.points=[]
        self.frame=frame.copy()

        cv2.namedWindow("Frame")
        cv2.setMouseCallback("Frame", self.mouse_callback)
        while len(self.points) < 2:
            cv2.imshow("Frame", self.frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break

            elif key == ord("r"):
                self.points = []
                self.frame = frame.copy()

        cv2.destroyWindow("Frame")

        return self.points






