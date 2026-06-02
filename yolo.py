# import cv2

# # Video file load karo
# cap = cv2.VideoCapture("traffic.mp4")

# # Check video open hui ya nahi
# if not cap.isOpened():
#     print("Video nahi mili!")
#     exit()

# while True:
#     ret, frame = cap.read()

#     # Video khatam
#     if not ret:
#         print("Video khatam!")
#         break

#     # Frame show karo
#     cv2.imshow("Traffic Video", frame)

#     # 'q' dabane par band
#     if cv2.waitKey(25) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()



from ultralytics import YOLO
import cv2

# YOLO model load karo
model = YOLO("yolov8n.pt")

# Video load karo
cap = cv2.VideoCapture("traffic.mp4")

if not cap.isOpened():
    print("Video open nahi hui!")
    exit()

# Vehicle classes (COCO dataset)
vehicle_classes = ["car", "motorcycle", "bus", "truck"]

while True:
    ret, frame = cap.read()

    if not ret:
        print("Video khatam!")
        break

    # Detection
    results = model(frame)

    for result in results:
        boxes = result.boxes

        for box in boxes:
            cls_id = int(box.cls[0])
            class_name = model.names[cls_id]

            # Sirf vehicles detect karo
            if class_name in vehicle_classes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                confidence = float(box.conf[0])

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

                label = f"{class_name} {confidence:.2f}"

                cv2.putText(
                    frame,
                    label,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )

    cv2.imshow("Vehicle Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()