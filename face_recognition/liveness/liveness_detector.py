
"""
SmartAttend - Liveness Detection
"""

import cv2
import numpy as np


class LivenessDetector:

    def __init__(self):

        self.minimum_brightness = 30
        self.maximum_brightness = 240

    def check_image_quality(self, frame):

        if frame is None or frame.size == 0:

            return {
                "quality_ok": False,
                "reason": "Invalid frame"
            }

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        brightness = float(np.mean(gray))

        if brightness < self.minimum_brightness:

            return {
                "quality_ok": False,
                "reason": "Image too dark"
            }

        if brightness > self.maximum_brightness:

            return {
                "quality_ok": False,
                "reason": "Image too bright"
            }

        sharpness = float(
            cv2.Laplacian(
                gray,
                cv2.CV_64F
            ).var()
        )

        if sharpness < 20:

            return {
                "quality_ok": False,
                "reason": "Image is blurry"
            }

        return {
            "quality_ok": True,
            "reason": "Image quality acceptable"
        }

    def verify(self, frame):

        quality = self.check_image_quality(frame)

        if not quality["quality_ok"]:

            return {
                "status": "rejected",
                "is_live": False,
                "reason": quality["reason"]
            }

        # Actual anti-spoofing model or
        # multi-frame liveness challenge
        # will be integrated in a later phase.

        return {
            "status": "inconclusive",
            "is_live": None,
            "reason": "Liveness verification not implemented"
        }
