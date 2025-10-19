import cv2
from PIL import Image
from util import get_limits

yellow = [0, 255, 255]  # BGR format for yellow color
cap=cv2.VideoCapture(0)

while True:
    ret, frame=cap.read()
    if not ret:
        break

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lowerLimit, upperLimit = get_limits(color=yellow)
    mask = cv2.inRange(hsvImage,lowerLimit, upperLimit)

    mask_ = Image.fromarray(mask)
    box=mask_.getbbox()

    if box:
        x1, y1, x2, y2 = box
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()

cv2.destroyAllWindows()

