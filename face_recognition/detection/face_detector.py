
"""
SmartAttend - Face Detection
"""

from dataclasses import dataclass
from typing import Any

from insightface.app import FaceAnalysis

from face_recognition.config.model_config import (
    MODEL_NAME,
    DEVICE_ID,
    DETECTION_SIZE,
    DETECTION_THRESHOLD,
    MAX_FACES
)


@dataclass
class FaceDetection:
    bbox: tuple
    detection_score: float
    landmarks: Any
    raw_face: Any


class FaceDetector:

    def __init__(self):

        self.model = FaceAnalysis(
            name=MODEL_NAME,
            providers=["CPUExecutionProvider"]
        )

        self.model.prepare(
            ctx_id=DEVICE_ID,
            det_size=DETECTION_SIZE
        )

    def detect_faces(self, frame):

        if frame is None or frame.size == 0:
            raise ValueError("Invalid camera frame")

        faces = self.model.get(frame)

        results = []

        for face in faces[:MAX_FACES]:

            score = float(face.det_score)

            if score < DETECTION_THRESHOLD:
                continue

            bbox = tuple(
                int(value) for value in face.bbox
            )

            results.append(
                FaceDetection(
                    bbox=bbox,
                    detection_score=score,
                    landmarks=getattr(face, "kps", None),
                    raw_face=face
                )
            )

        return results

    def draw_faces(self, frame, detections):

        output = frame.copy()

        for detection in detections:

            x1, y1, x2, y2 = detection.bbox

            import cv2

            cv2.rectangle(
                output,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                output,
                f"Face {detection.detection_score:.2f}",
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        return output
