import cv2

class Drawer:

    def draw_box(self,frame,box):
        x1,y1,x2,y2=map(int,box.xyxy[0])

        cv2.rectangle(
            frame,
            (x1,y1),
            (x2,y2),
            (0,255,0),
            2
        )
    def draw_center(self, frame, center):
        cv2.circle(
            frame,
            center,
            4,
            (0, 0, 255),
            -1
        )

    def draw_line(self, frame, p1, p2):
        cv2.line(
            frame,
            p1,
            p2,
            (255, 0, 0),
            2
        )

    def draw_count(self, frame, count):
        cv2.putText(
            frame,
            f"Count: {count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )