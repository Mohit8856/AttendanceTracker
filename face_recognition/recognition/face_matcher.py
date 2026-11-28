
"""
SmartAttend - Face Matcher
"""

import numpy as np

from face_recognition.config.model_config import (
    RECOGNITION_THRESHOLD
)

from face_recognition.recognition.similarity import (
    cosine_similarity,
    normalize_embedding
)


class FaceMatcher:

    def __init__(self, threshold=None):

        self.threshold = (
            threshold
            if threshold is not None
            else RECOGNITION_THRESHOLD
        )

        self.known_students = {}

    def register_student(
        self,
        student_id,
        name,
        embedding
    ):

        embedding = normalize_embedding(embedding)

        self.known_students[str(student_id)] = {
            "student_id": str(student_id),
            "name": name,
            "embedding": embedding
        }

    def remove_student(self, student_id):

        self.known_students.pop(
            str(student_id),
            None
        )

    def match_face(self, query_embedding):

        if not self.known_students:

            return {
                "matched": False,
                "student_id": None,
                "name": None,
                "similarity": None
            }

        best_match = None
        best_score = -1.0

        for student in self.known_students.values():

            score = cosine_similarity(
                query_embedding,
                student["embedding"]
            )

            if score > best_score:

                best_score = score
                best_match = student

        if best_score < self.threshold:

            return {
                "matched": False,
                "student_id": None,
                "name": None,
                "similarity": float(best_score)
            }

        return {
            "matched": True,
            "student_id": best_match["student_id"],
            "name": best_match["name"],
            "similarity": float(best_score)
        }

    def load_students(self, students):

        self.known_students.clear()

        for student in students:

            self.register_student(
                student_id=student["student_id"],
                name=student["name"],
                embedding=student["embedding"]
            )
