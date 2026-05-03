while True:
    a, frames = cap.read()
    if not a:
        break

    frames = cv2.rotate(frames, cv2.ROTATE_90_CLOCKWISE)

    result = detect.track(source=frames, show=False,conf=0.35, max_det=25,nms=True, iou=0.4, agnostic_nms=False,imgsz=640, augment=False,persist=True, 
                          verbose=False,tracker="botsort.yaml")
                        
                            

    current_time = time.time()

    # getting the boxes min and max lenghts from the screen.

    total_detected = result[0].boxes           
    shelf = [i.xyxy[0].cpu().numpy().tolist() for i in total_detected if int(i.cls[0]) == shelf_id]
    hand  = [i.xyxy[0].cpu().numpy().tolist() for i in total_detected if int(i.cls[0]) == hand_id]


    # making sure that shelf doesn't go away 
    if shelf:
        last_shelf = shelf
    else:
        shelf = last_shelf

    for obj in total_detected:
        cls_id = int(obj.cls[0])
        if cls_id not in object_ids:
            continue  # skipping the unwanted objects


        # current box edges
        xmin, ymin, xmax, ymax = obj.xyxy[0].cpu().numpy().tolist()
        cx, cy = (xmin + xmax) / 2, (ymin + ymax) / 2 # center of the object

        within_shelf = any(center_true(cx, cy, s) for s in shelf) # if the object is within the shelf or no
        touch = any(iou([xmin, ymin, xmax, ymax], h) > 0.01 for h in hand) # intersection for hand and object

        # dummy track
        prev = object_state.get(cls_id, {'in_shelf': within_shelf,
                                          'picked_time': None,
                                          'putback_time' : None,
                                          'last_touch': None})

        if touch:
            prev['last_touch'] = current_time


        recent_touch = prev['last_touch'] and (current_time - prev['last_touch'] <= 1.0)

        # was in shelf before but not now
        try:
            if prev['in_shelf'] and not within_shelf and recent_touch and pending[cls_id]==0:
                picked[cls_id] += 1
                pending[cls_id] += 1          
                prev['picked_time'] = time.time()
                prev['last_touch']  = None
        except:
            if prev['in_shelf'] and not within_shelf and recent_touch:
                picked[cls_id] += 1
                pending[cls_id] += 1          
                prev['picked_time'] = time.time()
                prev['last_touch']  = None

        # was not in shelf before but present now  
        if within_shelf and recent_touch and pending[cls_id] > 0:
            putback[cls_id] += 1
            pending[cls_id] -= 1          
            prev['putback_time'] = time.time()
            prev['last_touch']  = None

        prev['in_shelf'] = within_shelf
        object_state[cls_id] = prev
