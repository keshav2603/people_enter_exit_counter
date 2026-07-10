from src.video import Video
from src.detector import Detector
from src.line_selector import LineSelector
import cv2

video = Video("video123.mp4")
detector=Detector("model/yolo11n.pt")
selector=LineSelector()

success, frame = video.read()

points = selector.select(frame)

print(points)

while True:
    success,frame=video.read()
    if not success:
        print("error accessing vidoe")
        break
    results=detector.detect(frame)
    annotated_frame = results[0].plot()
    # Display the frame
    cv2.imshow("YOLO Detection", annotated_frame)
    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
video.release()
cv2.destroyAllWindows()