def run_cart_tracking(video_path, detector, class_ids):
    capture = cv2.VideoCapture(video_path)
    cv2.namedWindow("AutoCart", cv2.WINDOW_NORMAL)

    picked_counts = defaultdict(int)
    returned_counts = defaultdict(int)
    pending_counts = defaultdict(int)
    tracked_objects = {}
    last_seen_shelf_boxes = []

    while True:
        success, frame = capture.read()
        if not success:
            break

        frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
        predictions = detector.track(
            source=frame,
            show=False,
            conf=0.35,
            max_det=25,
            nms=True,
            iou=0.4,
            agnostic_nms=False,
            imgsz=640,
            augment=False,
            persist=True,
            verbose=False,
            tracker="botsort.yaml",
        )

        current_time = time.time()
        boxes = predictions[0].boxes
        shelf_boxes = [box.xyxy[0].cpu().numpy().tolist() for box in boxes if int(box.cls[0]) == class_ids["shelf"]]
        hand_boxes = [box.xyxy[0].cpu().numpy().tolist() for box in boxes if int(box.cls[0]) == class_ids["hand"]]
        if shelf_boxes:
            last_seen_shelf_boxes = shelf_boxes
        else:
            shelf_boxes = last_seen_shelf_boxes

        for detected_box in boxes:
            class_id = int(detected_box.cls[0])
            if class_id not in class_ids["products"]:
                continue

            xmin, ymin, xmax, ymax = detected_box.xyxy[0].cpu().numpy().tolist()
            center_x = (xmin + xmax) / 2
            center_y = (ymin + ymax) / 2
            is_on_shelf = any(point_inside_box(center_x, center_y, shelf_box) for shelf_box in shelf_boxes)
            is_touching_hand = any(calculate_iou([xmin, ymin, xmax, ymax], hand_box) > 0.01 for hand_box in hand_boxes)

            previous_state = tracked_objects.get(class_id, {"in_shelf": is_on_shelf, "last_touch": None})
            if is_touching_hand:
                previous_state["last_touch"] = current_time

            touched_recently = previous_state["last_touch"] is not None and current_time - previous_state["last_touch"] <= 1.0
            was_removed = previous_state["in_shelf"] and not is_on_shelf and touched_recently and pending_counts[class_id] == 0
            was_returned = is_on_shelf and touched_recently and pending_counts[class_id] > 0

            if was_removed:
                picked_counts[class_id] += 1
                pending_counts[class_id] += 1
                previous_state["picked_time"] = current_time
                previous_state["last_touch"] = None
            elif was_returned:
                returned_counts[class_id] += 1
                pending_counts[class_id] -= 1
                previous_state["putback_time"] = current_time
                previous_state["last_touch"] = None

            previous_state["in_shelf"] = is_on_shelf
            tracked_objects[class_id] = previous_state

        annotated_frame = predictions[0].plot()
        cv2.imshow("AutoCart", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    capture.release()
    cv2.destroyAllWindows()
    return picked_counts, returned_counts, pending_counts
