"""YOLO object-detection adapter used by the live camera pipeline."""

from pathlib import Path

from ultralytics import YOLO

from config import CONFIDENCE_THRESHOLD, YOLO_MODEL


class YOLODetector:
    def __init__(self, model_path=None, confidence_threshold=CONFIDENCE_THRESHOLD):
        self.confidence_threshold = max(0.0, min(1.0, float(confidence_threshold)))
        configured_path = Path(model_path or YOLO_MODEL)
        if not configured_path.is_absolute():
            configured_path = Path(__file__).resolve().parents[2] / configured_path

        self.model = YOLO(str(configured_path))

    def detect(self, frame):
        """Return a copy of the frame annotated with detections above the threshold."""
        results = self.model.predict(
            source=frame,
            conf=self.confidence_threshold,
            verbose=False,
        )
        if not results:
            return frame
        return results[0].plot()
