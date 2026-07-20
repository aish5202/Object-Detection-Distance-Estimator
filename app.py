# ============================================================
# Object Detection & Distance Estimation Using YOLOv8
# Webcam Application
# ============================================================

import cv2
import time
import os
from ultralytics import YOLO

from utils import (
    calculate_distance,
    draw_box,
    save_report,
    save_image
)

# ------------------------------------------------------------
# Create Output Folder
# ------------------------------------------------------------

os.makedirs("output", exist_ok=True)

# ------------------------------------------------------------
# Load YOLOv8 Pretrained Model
# ------------------------------------------------------------

model = YOLO("yolov8s.pt")

# ------------------------------------------------------------
# Approximate Real Object Widths (cm)
# ------------------------------------------------------------

KNOWN_WIDTHS = {
    "person": 45,
    "bottle": 7,
    "cup": 8,
    "cell phone": 7,
    "book": 15,
    "laptop": 35,
    "chair": 45,
    "tv": 80,
    "keyboard": 45,
    "mouse": 6,
    "dining table": 120,
    "remote": 5,
    "backpack": 30,
    "handbag": 25,
    "clock": 30
}

# ------------------------------------------------------------
# Camera Parameters
# ------------------------------------------------------------

FOCAL_LENGTH = 700

# ------------------------------------------------------------
# Open Webcam
# ------------------------------------------------------------

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Unable to open webcam.")
    exit()

print("====================================================")
print("📷 Object Detection & Distance Estimation Using YOLOv8")
print("====================================================")
print("✅ Webcam Started")
print("Press S → Save Image")
print("Press R → Save CSV Report")
print("Press Q → Quit")
print("====================================================")

previous_time = 0
report_data = []

# ------------------------------------------------------------
# Main Loop
# ------------------------------------------------------------

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    results = model(frame, verbose=False)

    object_count = 0
    report_data.clear()

    # FPS
    current_time = time.time()

    fps = 1 / (current_time - previous_time) if previous_time else 0

    previous_time = current_time

    # --------------------------------------------------------
    # Process Detections
    # --------------------------------------------------------

    for result in results:

        for box in result.boxes:

            confidence = float(box.conf[0]) * 100

            # Ignore weak detections
            if confidence < 50:
                continue

            object_count += 1

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            class_id = int(box.cls[0])

            label = model.names[class_id]

            pixel_width = x2 - x1

            real_width = KNOWN_WIDTHS.get(label.lower(), 20)

            distance = calculate_distance(
                real_width,
                FOCAL_LENGTH,
                pixel_width
            )

            # Draw Detection
            draw_box(
                frame,
                x1,
                y1,
                x2,
                y2,
                label,
                confidence,
                distance
            )

            report_data.append({

                "Object": label,

                "Confidence (%)": round(confidence, 2),

                "Distance (cm)": round(distance, 2)

            })

    # --------------------------------------------------------
    # Information Panel
    # --------------------------------------------------------

    cv2.putText(
        frame,
        f"FPS : {int(fps)}",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Objects : {object_count}",
        (20, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        frame,
        "Model : YOLOv8s",
        (20, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    current_clock = time.strftime("%H:%M:%S")

    cv2.putText(
        frame,
        current_clock,
        (20, 135),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # --------------------------------------------------------
    # Show Window
    # --------------------------------------------------------

    cv2.imshow(
        "Object Detection & Distance Estimation",
        frame
    )

    # --------------------------------------------------------
    # Keyboard Controls
    # --------------------------------------------------------

    key = cv2.waitKey(1) & 0xFF

    # Save Image
    if key == ord("s"):

        save_image(
            frame,
            "output/detected_image.jpg"
        )

        print("✅ Image Saved")

    # Save CSV
    elif key == ord("r"):

        save_report(
            report_data,
            "output/detection_report.csv"
        )

        print("✅ CSV Report Saved")

    # Quit
    elif key == ord("q"):

        print("👋 Closing Application...")
        break

# ------------------------------------------------------------
# Release Resources
# ------------------------------------------------------------

cap.release()

cv2.destroyAllWindows()

print("✅ Webcam Released")
print("✅ Program Closed")