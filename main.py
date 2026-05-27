import cv2
from PIL import Image
from util import get_limits

blue = [255, 0, 0]  #Blue color in BGR format
red= [0, 0, 255]   #Red color in BGR format

# Start webcam (0 means default webcam)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    #Convert the BGR frame to HSV color space
    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Taking Color limits from util.py
    lowerLimit, upperLimit = get_limits(color=blue)
    lowerLimit2, upperLimit2 = get_limits(color=red)

    # Creating Mask
    mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)
    mask2 = cv2.inRange(hsvImage, lowerLimit2, upperLimit2)

    # Get Bounding box
    mask_ = Image.fromarray(mask)
    bbox = mask_.getbbox()

    mask2_ = Image.fromarray(mask2)
    bbox2 = mask2_.getbbox()

    # Draw bounding box on the original frame (if color detected)
    if bbox is not None:
        x1, y1, x2, y2 = bbox
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 5)

    if bbox2 is not None:
        x1, y1, x2, y2 = bbox2
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 5)

    # Display the result
    cv2.imshow('frame', frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()