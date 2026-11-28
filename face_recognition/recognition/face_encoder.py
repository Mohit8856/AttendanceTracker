
"""
SmartAttend - Face Encoder
"""

import numpy as np

from face_recognition.recognition.similarity import (
    normalize_embedding
)


class FaceEncoder:

    def encode(self, detection):

        if detection is None:
            raise ValueError("Face detection is empty")

        face = detection.raw_face

        embedding = getattr(
            face,
            "normed_embedding",
            None
        )

        if embedding is None:

            embedding = getattr(
                face,
                "embedding",
                None
            )

        if embedding is None:
            raise ValueError(
                "Unable to generate face embedding"
            )

        embedding = normalize_embedding(embedding)

        return embedding.astype(np.float32)

    def encode_multiple(self, detections):

        results = []

        for detection in detections:

            try:

                embedding = self.encode(detection)

                results.append({
                    "bbox": detection.bbox,
                    "embedding": embedding
                })

            except ValueError:
                continue

        return results
