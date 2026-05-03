def train_final_model(best_params):
    model = YOLO("yolo11m.pt")
    model.train(
        data="E:/Projects/shop/data.yaml",
        optimizer="AdamW",
        epochs=50,
        imgsz=640,
        augment=True,
        batch=16,
        workers=4,
        device=0,
        amp=True,
        lr0=best_params["lr0"],
        lrf=best_params["lrf"],
        warmup_epochs=best_params["warmup_epochs"],
        mosaic=best_params["mosaic"],
        mixup=best_params["mixup"],
        momentum=best_params["momentum"],
    )
    return model


def run_live_detection(model_path, camera_index=0):
    detector = YOLO(model_path)
    capture = cv2.VideoCapture(camera_index)
    cv2.namedWindow("Live", cv2.WINDOW_NORMAL)

    while True:
        success, frame = capture.read()
        if not success:
            break
        predictions = detector.predict(source=frame, show=False, conf=0.4, max_det=300, nms=False, agnostic_nms=False)
        annotated_frame = predictions[0].plot()
        cv2.imshow("Live", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    capture.release()
    cv2.destroyAllWindows()
