# RoboVision AI

> Real-time camera-based object detection using OpenCV and Ultralytics YOLO.

RoboVision AI is a local computer-vision prototype. It opens a webcam, runs a YOLO model on each frame, and displays annotated detections. The current committed implementation is object detection; gesture and body-pose recognition should only be described as supported once those model pipelines are included in the repository.

## Current pipeline

```text
Webcam
  ↓
OpenCV frame capture
  ↓
Ultralytics YOLO inference
  ↓
Confidence threshold
  ↓
Annotated live preview
```

## Features

- Live webcam capture with configurable resolution and camera index.
- YOLO model loading from the repository root or a supplied model path.
- Configurable confidence threshold.
- Safe camera/window cleanup when the loop exits or raises an error.
- Clear error when the selected camera cannot be opened.

## Technology

- Python
- OpenCV
- Ultralytics YOLO
- NumPy (dependency of the vision stack)

## Repository layout

```text
src/
├── main.py
├── config.py
├── camera/
│   └── camera.py
├── detection/
│   └── detector.py
└── utils/
    └── logger.py
yolov8n.pt
requirements.txt
```

## Run locally

Python 3.10 or 3.11 is recommended.

```bash
git clone https://github.com/Anmol29c/RoboVision-AI.git
cd RoboVision-AI
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install dependencies and start the camera:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python src/main.py
```

Press `q` in the preview window to exit. If the default camera is unavailable, change `CAMERA_INDEX` in `src/config.py`.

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

- This repository currently commits a YOLO object-detection pipeline. It does not yet contain a complete gesture classifier or pose-action classifier.
- A camera and a working desktop display are required.
- Detection speed and quality depend on hardware, lighting, camera quality, and model choice.
- No accuracy or FPS benchmark is claimed until a repeatable evaluation script and test dataset are published.

## Roadmap

- [ ] Add a repeatable benchmark and evaluation dataset.
- [ ] Add gesture and pose recognition modules with documented training/evaluation.
- [ ] Add configurable class filters and detection logging.
- [ ] Add a lightweight desktop control panel.

## Author

**Anmol Chaturvedi** · [GitHub](https://github.com/Anmol29c) · [LinkedIn](https://www.linkedin.com/in/anmol-chaturvedi-a911b5413/)
