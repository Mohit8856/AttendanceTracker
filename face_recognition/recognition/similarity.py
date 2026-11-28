
"""
SmartAttend - Face Similarity
"""

import numpy as np


def normalize_embedding(embedding):

    embedding = np.asarray(
        embedding,
        dtype=np.float32
    )

    norm = np.linalg.norm(embedding)

    if norm == 0:
        raise ValueError("Invalid embedding")

    return embedding / norm


def cosine_similarity(embedding1, embedding2):

    embedding1 = normalize_embedding(embedding1)
    embedding2 = normalize_embedding(embedding2)

    if embedding1.shape != embedding2.shape:
        raise ValueError(
            "Embedding dimensions do not match"
        )

    score = np.dot(embedding1, embedding2)

    return float(
        np.clip(score, -1.0, 1.0)
    )


def euclidean_distance(embedding1, embedding2):

    embedding1 = normalize_embedding(embedding1)
    embedding2 = normalize_embedding(embedding2)

    if embedding1.shape != embedding2.shape:
        raise ValueError(
            "Embedding dimensions do not match"
        )

    return float(
        np.linalg.norm(embedding1 - embedding2)
    )
