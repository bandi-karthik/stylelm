import cv2
import ultralytics
from ultralytics import YOLO
import numpy as np
from collections import defaultdict
import time

# class ids

detect = YOLO("E:/Projects/shop/FineTune/runs/detect/train17/weights/best.pt", task='track')

classes = detect.names

class_dict = {v:k for k,v in classes.items()}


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


def iou(boxA, boxB):

    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])

    inter = max(0, xB - xA) * max(0, yB - yA)
    if inter == 0:
        return 0.0

    boxAArea = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
    boxBArea = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])

    return inter / float(boxAArea + boxBArea - inter)

classes

detect = YOLO("E:/Projects/shop/FineTune/runs/detect/train17/weights/best.pt")

#cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture("E:/Projects/shop/live_check/vid_1.mp4")
cv2.namedWindow('AutoCart', cv2.WINDOW_NORMAL)

picked        = defaultdict(int)
putback       = defaultdict(int)
pending       = defaultdict(int) 
Final_Cart    = {}
object_state  = {}

last_shelf = []                                      

def center_true(px, py, box):
    return box[0] <= px <= box[2] and box[1] <= py <= box[3]
