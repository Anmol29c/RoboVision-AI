# RoboVision AI

> YOLO-based computer vision with a local webcam app and a browser image-detection demo.

RoboVision AI is a student computer-vision prototype built with Python, OpenCV, and Ultralytics YOLO.

## Browser demo

A Streamlit demo is included for image uploads. It runs YOLOv8 Nano inference on the server CPU, displays annotated detections, and reports class confidence. Uploaded images are processed in memory and are not intentionally persisted.

- **Hosted demo:** deployment in progress
- **Local browser demo:** `streamlit run web_demo.py`

The hosted service uses a free CPU instance and may sleep when idle. First request can be slow. Do not upload private, sensitive, or identifying images.

## Desktop webcam app

The desktop application opens a local webcam, runs YOLO inference frame by frame, and displays annotated detections.

```text
Webcam → OpenCV capture → YOLO inference → Confidence filter → Annotated preview
```

Features:
- Configurable camera index and capture resolution.
- YOLO model loading from the repository root or a supplied model path.
- Configurable confidence threshold.
- Safe camera/window cleanup on exit or errors.
- Clear error when the selected camera cannot be opened.

## Technology

- Python 3.10 or 3.11
- OpenCV / OpenCV Headless
- Ultralytics YOLOv8 Nano
- Streamlit
- NumPy and Pillow

## Repository layout

```text
web_demo.py
src/
├── main.py
├── config.py
├── camera/camera.py
├── detection/detector.py
└── utils/logger.py
yolov8n.pt
requirements.txt
```

## Run locally

```bash
git clone https://github.com/Anmol29c/RoboVision-AI.git
cd RoboVision-AI
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
# Windows PowerShell
.venv\\Scripts\\Activate.ps1

# macOS / Linux
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start the browser demo:

```bash
streamlit run web_demo.py
```

Start the desktop webcam app:

```bash
python src/main.py
```

Press `q` in the desktop preview window to exit.

## Configuration

Edit `src/config.py`:

| Setting | Purpose |
|---|---|
| `CAMERA_INDEX` | Webcam device index |
| `FRAME_WIDTH`, `FRAME_HEIGHT` | Requested capture resolution |
| `YOLO_MODEL` | Model filename/path |
| `CONFIDENCE_THRESHOLD` | Minimum detection confidence |
| `WINDOW_NAME` | Preview window title |

## Limitations

- The committed model pipeline is YOLO object detection. A complete gesture classifier or pose-action classifier is not included yet.
- The hosted demo is image-upload based; it cannot access a visitor's local webcam directly.
- The hosted CPU service may have cold starts and limited inference speed.
- Detection quality depends on image quality, lighting, camera, and model choice.
- No accuracy or FPS benchmark is claimed without a repeatable evaluation dataset.

## Roadmap

- [ ] Add a repeatable benchmark and evaluation dataset.
- [ ] Add gesture and pose recognition modules with documented training/evaluation.
- [ ] Add configurable class filters and detection logging.
- [ ] Add a lightweight desktop control panel.

## Author

**Anmol Chaturvedi** · [GitHub](https://github.com/Anmol29c) · [LinkedIn](https://www.linkedin.com/in/anmol-chaturvedi-a911b5413/)
