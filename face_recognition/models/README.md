
# SmartAttend - Face Recognition Models

## 1. Model Details

SmartAttend uses the InsightFace buffalo_l model pack.

Model Name: buffalo_l

Framework: InsightFace

Main Functions:
- Face Detection
- Facial Landmark Detection
- Facial Embedding Generation
- Face Recognition

## 2. Required Libraries

Install the required libraries:

```bash
pip install insightface onnxruntime opencv-python numpy
```

## 3. Model Initialization

The model can be initialized using:

```python
from insightface.app import FaceAnalysis

model = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"]
)

model.prepare(
    ctx_id=-1,
    det_size=(640, 640)
)
```

## 4. Model Storage

InsightFace automatically downloads the model pack
when it is initialized for the first time.

Default model directory:

```text
~/.insightface/models/buffalo_l/
```

On Windows, this is generally located inside
the current user's home directory.

## 5. Important Notes

- Do not upload large model files to GitHub.
- Check the model and pretrained-weight licenses.
- Keep model versions consistent.
- Protect registered student embeddings.
- Avoid storing unnecessary raw facial photographs.

## 6. Future Improvements

- GPU acceleration.
- Better recognition in crowded classrooms.
- Anti-spoofing model integration.
- Recognition performance testing.
- Recognition threshold calibration.
