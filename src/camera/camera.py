import cv2

from config import CAMERA_INDEX, FRAME_HEIGHT, FRAME_WIDTH, WINDOW_NAME
from detection.detector import YOLODetector


class Camera:
    """Owns the camera lifecycle and releases native resources on every exit path."""

    def __init__(self, camera_index=CAMERA_INDEX, detector=None):
        self.cap = cv2.VideoCapture(camera_index)
        self.detector = detector or YOLODetector()

        if not self.cap.isOpened():
            self.cap.release()
            raise RuntimeError(
                f"Could not open camera index {camera_index}. "
                "Check camera permissions or try another index."
            )

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    def run(self):
        try:
            while True:
                success, frame = self.cap.read()
                if not success:
                    raise RuntimeError("Camera stopped returning frames.")

                annotated_frame = self.detector.detect(frame)
                cv2.imshow(WINDOW_NAME, annotated_frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            self.close()

    def close(self):
        """Release the camera and OpenCV windows; safe to call more than once."""
        if self.cap is not None:
            self.cap.release()
            self.cap = None
        cv2.destroyAllWindows()
