"""
utils/detector.py
------------------
YOLOv8-based object detection with pinhole-camera distance estimation.

Public API (unchanged names, kept stable for the rest of the app):
    load_model(model_path)      -> YOLO model instance (or None)
    detect_objects(model, image, confidence) -> (annotated_image, detections)
"""

import cv2
import numpy as np
import streamlit as st

try:
    from ultralytics import YOLO
except ImportError:  # pragma: no cover
    YOLO = None

# ----------------------------------------------------------------------
# Distance estimation constants (pinhole camera model)
# distance = (KNOWN_WIDTH_M * FOCAL_LENGTH_PX) / object_width_pixels
# ----------------------------------------------------------------------
KNOWN_WIDTH_M = 0.5       # Assumed average real-world width of an object (m)
FOCAL_LENGTH_PX = 700     # Approximate camera focal length (pixels)

# Bounding box / label colors (BGR for OpenCV)
BOX_COLOR = (16, 185, 129)      # green
LABEL_TEXT_COLOR = (255, 255, 255)


# ----------------------------------------------------------------------
# Model loading
# ----------------------------------------------------------------------
@st.cache_resource(show_spinner="Loading YOLOv8 model...")
def load_model(model_path: str):
    """
    Safely load a YOLOv8 model from disk. Cached across reruns so the
    weights are only loaded once per session per model_path.

    Args:
        model_path (str): Path to the .pt weights file (e.g. models/yolov8n.pt).

    Returns:
        YOLO | None: Loaded model instance, or None if loading failed.
    """
    if YOLO is None:
        st.error("⚠️ The 'ultralytics' package is not installed. Run `pip install ultralytics`.")
        return None

    try:
        model = YOLO(model_path)
        return model
    except FileNotFoundError:
        st.error(f"⚠️ Model file not found at '{model_path}'.")
        return None
    except Exception as e:
        st.error(f"⚠️ Failed to load model from '{model_path}': {e}")
        return None


# ----------------------------------------------------------------------
# Distance estimation
# ----------------------------------------------------------------------
def _estimate_distance(box_width_px: float) -> float:
    """
    Estimate distance to an object using the pinhole camera model:
        distance = (KNOWN_WIDTH_M * FOCAL_LENGTH_PX) / box_width_px

    Args:
        box_width_px (float): Width of the bounding box in pixels.

    Returns:
        float: Estimated distance in meters (rounded to 2dp), or -1.0
               if it can't be computed (e.g. zero-width box).
    """
    if not box_width_px or box_width_px <= 0:
        return -1.0
    try:
        distance = (KNOWN_WIDTH_M * FOCAL_LENGTH_PX) / float(box_width_px)
        return round(distance, 2)
    except (ZeroDivisionError, ValueError, TypeError):
        return -1.0


# ----------------------------------------------------------------------
# Drawing helpers
# ----------------------------------------------------------------------
def _draw_detection(frame: np.ndarray, x1: int, y1: int, x2: int, y2: int, label_text: str):
    """Draw a green bounding box and a filled label above it."""
    cv2.rectangle(frame, (x1, y1), (x2, y2), BOX_COLOR, 2)

    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.55
    thickness = 2

    (text_w, text_h), baseline = cv2.getTextSize(label_text, font, font_scale, thickness)
    label_y2 = max(text_h + baseline + 6, y1)
    label_y1 = max(0, label_y2 - text_h - baseline - 8)

    cv2.rectangle(frame, (x1, label_y1), (x1 + text_w + 10, label_y2), BOX_COLOR, -1)
    cv2.putText(
        frame,
        label_text,
        (x1 + 5, label_y2 - 6),
        font,
        font_scale,
        LABEL_TEXT_COLOR,
        thickness,
        cv2.LINE_AA,
    )


# ----------------------------------------------------------------------
# Main detection routine
# ----------------------------------------------------------------------
def detect_objects(model, image: np.ndarray, confidence: float = 0.5):
    """
    Run YOLOv8 inference on a BGR image, draw annotated boxes/labels,
    and estimate a distance for every detected object.

    Args:
        model: A loaded YOLO model instance (see load_model()).
        image (np.ndarray): Input image in BGR format (as read by OpenCV).
        confidence (float): Minimum confidence threshold, 0.1 - 1.0.

    Returns:
        tuple:
            annotated_image (np.ndarray): Image with boxes/labels drawn on it.
            detections (list[dict]): Each dict has:
                class_name (str), confidence (float, %), distance (float, m),
                box_width (int, px), bbox (tuple x1,y1,x2,y2)
    """
    detections = []

    if model is None:
        st.error("⚠️ Detection model is not available.")
        return image, detections

    if image is None or not isinstance(image, np.ndarray) or image.size == 0:
        st.error("⚠️ Invalid image provided for detection.")
        return image, detections

    # Work on a single copy — avoid extra allocations for webcam performance.
    annotated_image = image.copy()

    try:
        results = model.predict(source=image, conf=confidence, verbose=False)
    except Exception as e:
        st.error(f"⚠️ Inference failed: {e}")
        return annotated_image, detections

    if not results:
        return annotated_image, detections

    result = results[0]
    if result.boxes is None or len(result.boxes) == 0:
        return annotated_image, detections

    class_names = result.names
    boxes_xyxy = result.boxes.xyxy.cpu().numpy()
    confs = result.boxes.conf.cpu().numpy()
    cls_ids = result.boxes.cls.cpu().numpy().astype(int)

    for (x1, y1, x2, y2), conf_score, cls_id in zip(boxes_xyxy, confs, cls_ids):
        try:
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            class_name = (
                class_names.get(cls_id, "object")
                if isinstance(class_names, dict)
                else str(class_names[cls_id])
            )

            box_width = max(0, x2 - x1)
            distance = _estimate_distance(box_width)
            confidence_pct = round(float(conf_score) * 100, 1)
            distance_label = f"{distance}m" if distance > 0 else "N/A"

            label_text = f"{class_name} | {confidence_pct}% | {distance_label}"
            _draw_detection(annotated_image, x1, y1, x2, y2, label_text)

            detections.append({
                "class_name": class_name,
                "confidence": confidence_pct,
                "distance": distance,
                "box_width": box_width,
                "bbox": (x1, y1, x2, y2),
            })
        except Exception:
            # Skip a malformed detection but keep processing the rest.
            continue

    return annotated_image, detections