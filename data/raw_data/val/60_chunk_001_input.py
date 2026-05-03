import time
from collections import defaultdict

import cv2
import numpy as np
from ultralytics import YOLO

MODEL_PATH = "E:/Projects/shop/FineTune/runs/detect/train17/weights/best.pt"
PRODUCT_NAMES = {
    "Vaseline",
    "glow and lovely",
    "haircream",
    "hygienix sanitizer",
    "nyka bb cream",
    "parachute coconut oil",
    "perfume",
    "plum",
}


def load_detector(model_path):
    model = YOLO(model_path, task="track")
    names = model.names
    name_to_id = {name: class_id for class_id, name in names.items()}
    return model, names, name_to_id


def get_required_class_ids(class_lookup):
    product_ids = {class_lookup[name] for name in PRODUCT_NAMES}
    return {
        "hand": class_lookup["hand"],
        "shelf": class_lookup["shelf"],
        "person": class_lookup["person"],
        "products": product_ids,
    }


def calculate_iou(first_box, second_box):
    left = max(first_box[0], second_box[0])
    top = max(first_box[1], second_box[1])
    right = min(first_box[2], second_box[2])
    bottom = min(first_box[3], second_box[3])

    intersection = max(0, right - left) * max(0, bottom - top)
    if intersection == 0:
        return 0.0

    first_area = (first_box[2] - first_box[0]) * (first_box[3] - first_box[1])
    second_area = (second_box[2] - second_box[0]) * (second_box[3] - second_box[1])
    return intersection / float(first_area + second_area - intersection)


def point_inside_box(x_pos, y_pos, box):
    return box[0] <= x_pos <= box[2] and box[1] <= y_pos <= box[3]
