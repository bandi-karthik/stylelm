import cv2
from ultralytics import YOLO

MODEL_PATH = "E:/Projects/shop/FineTune/runs/detect/train17/weights/best.pt"
PRODUCT_NAMES = [
    "Vaseline",
    "glow and lovely",
    "haircream",
    "hygienix sanitizer",
    "nyka bb cream",
    "parachute coconut oil",
    "perfume",
    "plum",
]


def load_tracking_model(model_path):
    model = YOLO(model_path, task="track")
    class_lookup = {name: idx for idx, name in model.names.items()}
    product_ids = {class_lookup[name] for name in PRODUCT_NAMES}
    return model, class_lookup, product_ids


def stream_predictions(model, source=0):
    capture = cv2.VideoCapture(source)
    cv2.namedWindow("Live", cv2.WINDOW_NORMAL)

    while True:
        success, frame = capture.read()
        if not success:
            break

        predictions = model.predict(
            source=frame,
            show=False,
            conf=0.4,
            max_det=25,
            nms=True,
            iou=0.4,
            agnostic_nms=False,
            imgsz=1408,
            augment=True,
            tracker="botsort.yaml",
        )
        annotated_frame = predictions[0].plot()
        cv2.imshow("Live", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    detector, classes, product_ids = load_tracking_model(MODEL_PATH)
    stream_predictions(detector, source=0)
