
import logging
import numpy as np

from sqlalchemy.orm import Session

from fastapi import HTTPException

from app.database.db_operations import get_face_embeddings
from app.database.models import Student

logger = logging.getLogger(__name__)


class RecognitionService:

    def __init__(self):
        self.model_name = "insightface"
        self.threshold = 0.45

    def extract_faces(self, image_bytes: bytes):
        """
        Convert uploaded image bytes into detected face embeddings.

        The actual implementation will use the existing
        face_recognition modules.
        """

        try:
            import cv2

            from face_recognition.config.model_config import (
                get_face_app,
            )

            image_array = np.frombuffer(
                image_bytes,
                dtype=np.uint8,
            )

            image = cv2.imdecode(
                image_array,
                cv2.IMREAD_COLOR,
            )

            if image is None:
                raise ValueError("Invalid image file")

            face_app = get_face_app()

            faces = face_app.get(image)

            embeddings = []

            for face in faces:
                embedding = face.normed_embedding

                if embedding is None:
                    continue

                embeddings.append({
                    "embedding": np.asarray(
                        embedding,
                        dtype=np.float32,
                    ),
                    "box": face.bbox.tolist(),
                    "score": float(face.det_score),
                })

            return embeddings

        except ImportError as exc:
            logger.exception("Face recognition engine unavailable")

            raise HTTPException(
                status_code=503,
                detail=(
                    "Face recognition engine is not configured. "
                    "Check the model configuration."
                ),
            ) from exc

        except Exception as exc:
            logger.exception("Face extraction failed")

            raise HTTPException(
                status_code=400,
                detail="Unable to process the uploaded image",
            ) from exc

    def identify_faces(
        self,
        db: Session,
        image_bytes: bytes,
        class_id: int,
    ):

        detected_faces = self.extract_faces(image_bytes)

        stored_embeddings = get_face_embeddings(db)

        student_ids = {
            item.student_id for item in stored_embeddings
        }

        students = db.query(Student).filter(
            Student.student_id.in_(student_ids)
        ).all()

        student_map = {
            student.student_id: student
            for student in students
        }

        matches = []

        for detected in detected_faces:

            best_match = None
            best_score = -1.0

            detected_embedding = detected["embedding"]

            for stored in stored_embeddings:

                if stored.model_name != self.model_name:
                    continue

                student = student_map.get(stored.student_id)

                if student is None:
                    continue

                if len(detected_embedding) != stored.embedding_dimension:
                    continue

                reference = np.frombuffer(
                    stored.embedding_data,
                    dtype=np.float32,
                )

                if len(reference) != len(detected_embedding):
                    continue

                denominator = (
                    np.linalg.norm(reference) *
                    np.linalg.norm(detected_embedding)
                )

                if denominator == 0:
                    continue

                score = float(
                    np.dot(reference, detected_embedding) /
                    denominator
                )

                if score > best_score:
                    best_score = score
                    best_match = student

            if (
                best_match is not None
                and best_score >= self.threshold
            ):
                matches.append({
                    "student_id": best_match.student_id,
                    "name": best_match.name,
                    "enrollment_number": best_match.enrollment_number,
                    "similarity": best_score,
                    "face_box": detected["box"],
                })

        return matches


recognition_service = RecognitionService()
