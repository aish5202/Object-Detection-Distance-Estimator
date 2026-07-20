"""
streamlit_app.py
-----------------
AI Object Detection & Distance Intelligence
YOLOv8 • OpenCV • Deep Learning • Real-Time Distance Estimation

Run with:
    streamlit run streamlit_app.py
"""

import io
import time
from datetime import datetime

import cv2
import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image

from utils.style import load_css
from utils.detector import load_model, detect_objects

# ----------------------------------------------------------------------
# Page configuration
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="AI Object Detection & Distance Estimation",
    page_icon="📷",
    layout="wide",
)

load_css()

MODEL_PATHS = {
    "YOLOv8n": "models/yolov8n.pt",
    "YOLOv8s": "models/yolov8s.pt",
}

# ----------------------------------------------------------------------
# Session state
# ----------------------------------------------------------------------
if "detections" not in st.session_state:
    st.session_state.detections = []
if "annotated_image" not in st.session_state:
    st.session_state.annotated_image = None
if "original_image" not in st.session_state:
    st.session_state.original_image = None


# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------
def render_hero():
    st.markdown(
        """
        <div class="header-card">
            <h1>📷 AI Object Detection & Distance Intelligence</h1>
            <p>YOLOv8 • OpenCV • Deep Learning • Real-Time Distance Estimation</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar():
    st.sidebar.markdown(
        """
        <div class="sidebar-card">
            <h4>⚙️ Model Configuration</h4>
        </div>
        """,
        unsafe_allow_html=True,
    )
    model_choice = st.sidebar.selectbox("Select YOLOv8 Model", list(MODEL_PATHS.keys()))
    confidence = st.sidebar.slider("Confidence Threshold", min_value=0.1, max_value=1.0, value=0.5, step=0.05)

    st.sidebar.markdown(
        """
        <div class="sidebar-card">
            <h4>📥 Input Source</h4>
        </div>
        """,
        unsafe_allow_html=True,
    )
    input_source = st.sidebar.radio("Choose input", ["Upload Image", "Live Webcam"], label_visibility="collapsed")

    st.sidebar.markdown(
        """
        <div class="sidebar-card">
            <h4>🖥️ System Information</h4>
            <p>🤖 YOLOv8</p>
            <p>📷 OpenCV</p>
            <p>🐍 Python</p>
            <p>⚡ Streamlit</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.sidebar.markdown(
        """
        <div class="sidebar-card">
            <h4>👩‍💻 Developer</h4>
            <p class="sidebar-dev">Aiswarya Valsalan</p>
            <p>MSc Computer Science</p>
            <p>Data Analytics</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    return model_choice, confidence, input_source


def metric_card(icon, value, label):
    return f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
    """


def render_analytics(detections):
    total_objects = len(detections)
    categories = len(set(d["class_name"] for d in detections)) if detections else 0
    valid_distances = [d["distance"] for d in detections if d["distance"] and d["distance"] > 0]
    avg_distance = f"{(sum(valid_distances) / len(valid_distances)):.2f} m" if valid_distances else "N/A"

    st.markdown("#### ")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(metric_card("🎯", total_objects, "Total Objects"), unsafe_allow_html=True)
    with c2:
        st.markdown(metric_card("📂", categories, "Categories"), unsafe_allow_html=True)
    with c3:
        st.markdown(metric_card("📏", avg_distance, "Average Distance"), unsafe_allow_html=True)


def render_detection_table(detections):
    st.markdown('<div class="analytics-card">', unsafe_allow_html=True)
    st.markdown("<h3>📊 Detection Analytics</h3>", unsafe_allow_html=True)

    if not detections:
        st.info("No objects detected yet. Upload an image or start the webcam to see results here.")
    else:
        df = pd.DataFrame([
            {
                "Object": d["class_name"],
                "Confidence": f"{d['confidence']}%",
                "Distance": f"{d['distance']} m" if d["distance"] and d["distance"] > 0 else "N/A",
                "Bounding Box": str(d["bbox"]),
            }
            for d in detections
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("</div>", unsafe_allow_html=True)
    return


def image_to_csv_bytes(detections):
    if not detections:
        df = pd.DataFrame(columns=["Object", "Confidence (%)", "Distance (m)", "Bounding Box"])
    else:
        df = pd.DataFrame([
            {
                "Object": d["class_name"],
                "Confidence (%)": d["confidence"],
                "Distance (m)": d["distance"],
                "Bounding Box": str(d["bbox"]),
            }
            for d in detections
        ])
    return df.to_csv(index=False).encode("utf-8")


def image_to_png_bytes(annotated_bgr_image):
    rgb = cv2.cvtColor(annotated_bgr_image, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(rgb)
    buf = io.BytesIO()
    pil_img.save(buf, format="PNG")
    return buf.getvalue()


def render_export_section(detections, annotated_image):
    st.markdown('<div class="analytics-card">', unsafe_allow_html=True)
    st.markdown("<h3>⬇️ Export Results</h3>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "📄 Download CSV Report",
            data=image_to_csv_bytes(detections),
            file_name=f"detection_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True,
            disabled=not detections,
        )
    with col2:
        if annotated_image is not None:
            png_bytes = image_to_png_bytes(annotated_image)
        else:
            png_bytes = b""
        st.download_button(
            "🖼 Download Detection Image",
            data=png_bytes,
            file_name=f"detection_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
            mime="image/png",
            use_container_width=True,
            disabled=annotated_image is None,
        )

    st.markdown("</div>", unsafe_allow_html=True)


def render_footer():
    st.markdown(
        """
        <div class="footer">
            <div class="footer-title">AI Object Detection & Distance Estimation System</div>
            <div class="footer-stack">Built using: YOLOv8 | OpenCV | Python | Streamlit</div>
            <div class="footer-dev">Developed by Aiswarya Valsalan</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def pil_to_bgr(pil_image: Image.Image) -> np.ndarray:
    rgb = np.array(pil_image.convert("RGB"))
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)


# ----------------------------------------------------------------------
# Upload Image mode
# ----------------------------------------------------------------------
def run_upload_mode(model, confidence):
    st.markdown('<div class="analytics-card">', unsafe_allow_html=True)
    st.markdown("<h3>📤 Upload an Image</h3>", unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Drag and drop an image here, or click to browse",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed",
    )
    st.markdown("</div>", unsafe_allow_html=True)

    if uploaded_file is not None:
        pil_image = Image.open(uploaded_file)
        bgr_image = pil_to_bgr(pil_image)

        with st.spinner("Running YOLOv8 detection..."):
            annotated_bgr, detections = detect_objects(model, bgr_image, confidence)

        st.session_state.original_image = pil_image
        st.session_state.annotated_image = annotated_bgr
        st.session_state.detections = detections

        annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="image-card">', unsafe_allow_html=True)
            st.image(pil_image, use_container_width=True)
            st.markdown('<div class="image-caption">Original Image</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
        with col2:
            st.markdown('<div class="image-card">', unsafe_allow_html=True)
            st.image(annotated_rgb, use_container_width=True)
            st.markdown('<div class="image-caption">AI Detection Result</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        render_analytics(detections)
        render_detection_table(detections)
        render_export_section(detections, annotated_bgr)
    else:
        render_analytics(st.session_state.detections)
        render_detection_table(st.session_state.detections)


# ----------------------------------------------------------------------
# Webcam mode (snapshot-based live capture via st.camera_input)
# ----------------------------------------------------------------------
def run_webcam_mode(model, confidence):
    st.markdown('<div class="analytics-card">', unsafe_allow_html=True)
    st.markdown("<h3>🎥 Live AI Monitoring</h3>", unsafe_allow_html=True)
    st.caption("Capture a frame from your webcam to run real-time object detection and distance estimation.")
    camera_image = st.camera_input("Camera Feed", label_visibility="collapsed")
    st.markdown("</div>", unsafe_allow_html=True)

    detections = st.session_state.detections
    annotated_bgr = st.session_state.annotated_image
    status = "Idle"

    if camera_image is not None:
        pil_image = Image.open(camera_image)
        bgr_image = pil_to_bgr(pil_image)

        with st.spinner("Analyzing frame..."):
            annotated_bgr, detections = detect_objects(model, bgr_image, confidence)

        st.session_state.original_image = pil_image
        st.session_state.annotated_image = annotated_bgr
        st.session_state.detections = detections
        status = "Active"

        annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)
        st.markdown('<div class="image-card">', unsafe_allow_html=True)
        st.image(annotated_rgb, use_container_width=True)
        st.markdown('<div class="image-caption">Live Detection Result</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    valid_distances = [d["distance"] for d in detections if d["distance"] and d["distance"] > 0]
    avg_distance = f"{(sum(valid_distances) / len(valid_distances)):.2f} m" if valid_distances else "N/A"
    status_class = "status-active" if status == "Active" else "status-idle"

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(metric_card("🧍", len(detections), "Objects Detected"), unsafe_allow_html=True)
    with c2:
        st.markdown(metric_card("📏", avg_distance, "Average Distance"), unsafe_allow_html=True)
    with c3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-icon">📡</div>
                <div class="metric-value"><span class="status-badge {status_class}">{status}</span></div>
                <div class="metric-label">Detection Status</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    render_analytics(detections)
    render_detection_table(detections)
    render_export_section(detections, annotated_bgr)


# ----------------------------------------------------------------------
# Main app
# ----------------------------------------------------------------------
def main():
    render_hero()
    model_choice, confidence, input_source = render_sidebar()

    model_path = MODEL_PATHS[model_choice]
    model = load_model(model_path)

    if input_source == "Upload Image":
        run_upload_mode(model, confidence)
    else:
        run_webcam_mode(model, confidence)

    render_footer()


if __name__ == "__main__":
    main()