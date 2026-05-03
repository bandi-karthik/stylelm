import cv2 
from ultralytics import YOLO
from torchvision.ops import box_iou
import time

detect = YOLO("E:/Projects/shop/FineTune/runs/detect/train17/weights/best.pt", task='track')


class_dict = detect.names

class_dict = {v:k for k,v in class_dict.items()}


hand_id   = class_dict["hand"]
shelf_id  = class_dict["shelf"]
person_id = class_dict["person"]

object_ids    = {
    class_dict["Vaseline"],
    class_dict["glow and lovely"],
    class_dict["haircream"],
    class_dict["hygienix sanitizer"],
    class_dict["nyka bb cream"],
    class_dict["parachute coconut oil"],
    class_dict["perfume"],
    class_dict["plum"],
}

object_ids

detect = YOLO("E:/Projects/shop/FineTune/runs/detect/train17/weights/best.pt", task='track')

cap = cv2.VideoCapture(0)


cv2.namedWindow('Live', cv2.WINDOW_NORMAL)

while True:

    a, frames = cap.read()

    if not a:
        break

    result = detect.predict(source=frames, show=False, conf=0.4,  max_det=25, nms=True,iou=0.4, agnostic_nms=False, imgsz=1408, augment=True, tracker="botsort.yaml")
                            
    annoted = result[0].plot()

    cv2.imshow('Live', annoted)

    if cv2.waitKey(1) & cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
