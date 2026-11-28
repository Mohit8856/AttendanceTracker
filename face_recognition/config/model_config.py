
"""
SmartAttend - Model Configuration
"""

MODEL_NAME = "buffalo_l"

# CPU execution (-1)
# GPU execution (0)
DEVICE_ID = -1

# Face detection configuration
DETECTION_SIZE = (640, 640)
DETECTION_THRESHOLD = 0.60

# Initial recognition threshold.
# Must be calibrated using real test data.
RECOGNITION_THRESHOLD = 0.45

# Minimum face dimensions
MIN_FACE_SIZE = 40

# Maximum faces processed per frame
MAX_FACES = 100

# Image dimensions
IMAGE_SIZE = (224, 224)
