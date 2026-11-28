
"""
SmartAttend - Face Processing
"""

import cv2
import numpy as np

from face_recognition.config.model_config import (
    MIN_FACE_SIZE,
    IMAGE_SIZE
)


def crop_face(frame, bbox):

    height, width = frame.shape[:2]

    x1, y1, x2, y2 = bbox

    x1 = max(0, x1)
    y1 = max(0, y1)
    x2 = min(width, x2)
    y2 = min(height, y2)

    if x2 <= x1 or y2 <= y1:
        raise ValueError("Invalid face coordinates")

    face = frame[y1:y2, x1:x2]

    if face.size == 0:
        raise ValueError("Face cropping failed")

    return face


def resize_face(face):

    return cv2.resize(
        face,
        IMAGE_SIZE,
        interpolation=cv2.INTER_AREA
    )


def check_image_quality(face):

    if face is None or face.size == 0:
        return False

    height, width = face.shape[:2]

    if min(height, width) < MIN_FACE_SIZE:
        return False

    gray = cv2.cvtColor(
        face,
        cv2.COLOR_BGR2GRAY
    )

    brightness = np.mean(gray)

    if brightness < 30 or brightness > 240:
        return False

    sharpness = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    if sharpness < 20:
        return False

    return True


def preprocess_face(face):

    if not check_image_quality(face):
        raise ValueError(
            "Face image quality is insufficient"
        )

    return resize_face(face)
