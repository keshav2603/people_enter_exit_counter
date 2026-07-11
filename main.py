import cv2

from src.video import Video
from src.detector import Detector
from src.line_selector import LineSelector
from src.crossing_counter import CrossingCounter
from src.drawer import Drawer
from src.utils import calculate_center


video = Video("sample1.mp4")
detector=Detector("model/yolo11n.pt")
selector=LineSelector()
drawer=Drawer()

success, frame = video.read()

if not success:
    print("error reading video")
    exit()

points = selector.select(frame)
counter=CrossingCounter(points[0],points[1])

while True:

    success,frame=video.read()

    if not success:
        print("error accessing vidoe")
        break

    results=detector.detect(frame)

    result=results[0]

    annotated_frame = frame.copy()
    drawer.draw_line(
        annotated_frame,
        points[0],
        points[1]
    )

    if result.boxes.id is not None:
        for box in result.boxes:
            track_id=int(box.id)
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            center = calculate_center(x1, y1, x2, y2)
            crossed = counter.update(track_id, center)

            if crossed:
                print(f"Track {track_id} crossed!")
            drawer.draw_box(annotated_frame,box)

    # Display total count
    drawer.draw_count(
        annotated_frame,
        counter.get_count()
    )
    # Display the frame
    cv2.imshow("People Counter", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
video.release()
cv2.destroyAllWindows()