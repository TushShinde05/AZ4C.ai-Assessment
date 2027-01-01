"""YOLO11 detector for packs and empty facings in shelf photographs."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

CLASSES = ["Biscuits", "Cereal", "Juice", "Soap", "Noodles", "Tea", "gap"]
WEIGHTS = Path(__file__).resolve().parent / "weights" / "best.pt"


@lru_cache(maxsize=1)
def _model():
    """Load the trained model once; subsequent calls reuse it."""
    if not WEIGHTS.is_file():
        raise FileNotFoundError(
            f"Model weights not found: {WEIGHTS}. Put best.pt in shelf/weights/."
        )
    try:
        from ultralytics import YOLO
    except ImportError as exc:
        raise ImportError(
            "Ultralytics is required. Install project dependencies with: "
            "python -m pip install -r requirements.txt"
        ) from exc
    return YOLO(str(WEIGHTS))


def detect(image_path: str | Path) -> list[dict]:
    """Return detected packs and gaps as label, pixel box, and confidence."""
    path = Path(image_path)
    if not path.is_file():
        raise FileNotFoundError(f"Shelf image not found: {path}")

    model = _model()
    predictions = model.predict(
        source=str(path),
        imgsz=640,
        conf=0.407,
        iou=0.45,
        device="cpu",
        max_det=1000,
        verbose=False,
    )

    detections: list[dict] = []
    if not predictions:
        return detections

    result = predictions[0]
    if result.boxes is None:
        return detections

    for box in result.boxes:
        class_id = int(box.cls.item())
        if not 0 <= class_id < len(CLASSES):
            continue
        x1, y1, x2, y2 = (float(v) for v in box.xyxy[0].tolist())
        score = float(box.conf.item())
        detections.append({
            "label": CLASSES[class_id],
            "box": [round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2)],
            "score": max(0.0, min(1.0, score)),
        })
    return detections
