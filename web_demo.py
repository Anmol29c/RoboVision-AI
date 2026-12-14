from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image, ImageOps
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "yolov8n.pt"

st.set_page_config(page_title="RoboVision AI", page_icon="👁️", layout="wide")

st.markdown(
    """
    <style>
      .stApp { background: #080a0f; color: #f5f7fb; }
      section[data-testid="stSidebar"] { background: #10141d; }
      .hero { padding: 2rem 0 1rem; }
      .eyebrow { color: #8ea4c8; letter-spacing: .22em; font-size: .75rem; }
      .hero h1 { font-size: clamp(2.4rem, 6vw, 4.5rem); letter-spacing: -.06em; margin: .2rem 0; }
      .hero p { color: #aab5c7; max-width: 680px; }
      div[data-testid="stMetric"] { background: #111722; border: 1px solid #273246; padding: 1rem; border-radius: 14px; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hero"><div class="eyebrow">COMPUTER VISION / YOLO</div>'
    '<h1>RoboVision AI</h1><p>Upload an image to run YOLO object detection, inspect confidence scores, '
    'and view an annotated result. This hosted demo processes images in memory and does not save uploads.</p></div>',
    unsafe_allow_html=True,
)

@st.cache_resource(show_spinner="Loading YOLO model…")
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("The yolov8n.pt model file is missing from the repository.")
    return YOLO(str(MODEL_PATH))

with st.sidebar:
    st.subheader("Detection settings")
    confidence = st.slider("Confidence threshold", 0.10, 0.90, 0.35, 0.05)
    image_size = st.select_slider("Inference size", options=[320, 416, 512, 640], value=640)
    st.caption("Higher image sizes can improve small-object detection but take longer.")
    st.divider()
    st.caption("Model: YOLOv8 Nano · CPU inference")

uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png", "webp"], help="Maximum recommended size: 8 MB.")

if uploaded:
    if uploaded.size > 8 * 1024 * 1024:
        st.error("Please upload an image smaller than 8 MB.")
        st.stop()
    try:
        image = ImageOps.exif_transpose(Image.open(uploaded)).convert("RGB")
        image.thumbnail((1600, 1600))
        left, right = st.columns(2, gap="large")
        with left:
            st.subheader("Original")
            st.image(image, use_container_width=True)
        with st.spinner("Running object detection…"):
            model = load_model()
            result = model.predict(
                source=np.asarray(image),
                conf=confidence,
                imgsz=image_size,
                device="cpu",
                verbose=False,
            )[0]
            annotated_bgr = result.plot()
            annotated_rgb = annotated_bgr[:, :, ::-1]
        with right:
            st.subheader("Detection result")
            st.image(annotated_rgb, use_container_width=True)
        boxes = result.boxes
        count = len(boxes) if boxes is not None else 0
        st.metric("Objects detected", count)
        if count:
            rows = []
            for box in boxes:
                class_id = int(box.cls[0].item())
                score = float(box.conf[0].item())
                rows.append({"Object": result.names.get(class_id, str(class_id)), "Confidence": f"{score:.1%}"})
            st.dataframe(rows, use_container_width=True, hide_index=True)
        else:
            st.info("No objects crossed the selected confidence threshold.")
    except Exception as exc:
        st.error(f"Detection could not be completed: {exc}")
else:
    st.info("Upload a photo to start. The demo runs inference on the server CPU; first use may take longer while the model loads.")

st.divider()
st.caption("RoboVision AI is a student prototype. Avoid uploading private, sensitive, or identifying images. This demo is image-upload based; the desktop app remains the webcam implementation.")
