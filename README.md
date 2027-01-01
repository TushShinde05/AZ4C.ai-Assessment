# AZ4C Campus — Empty Shelf Detection

A computer-vision project that detects retail products and empty shelf spaces from shelf photographs using a custom-trained **YOLO11n** object-detection model.

The project provides a Python inference module and a restocking utility. The trained model recognizes six product categories and one empty-space category, allowing shelf images to be analyzed for product presence and gaps.

> **Evaluation note:** The metrics below are from the project's 50-image validation split. They are validation results, not a guarantee of performance on every real-world store image. The dataset is relatively small, so further testing on independent photographs is recommended.

## Key features

- Detects seven classes: `Biscuits`, `Cereal`, `Juice`, `Soap`, `Noodles`, `Tea`, and `gap`.
- Returns detection labels, pixel bounding boxes, and confidence scores.
- Loads the trained weights from `shelf/weights/best.pt`.
- Reuses the loaded model within the Python process.
- Includes a restocking module and automated tests.

## Model performance

| Metric | Validation result |
|---|---:|
| Precision | 98.90% |
| Recall | 99.46% |
| mAP@0.50 | 99.76% |
| mAP@0.50:0.95 | 97.63% |

The validation split contains 50 images. The `gap` class was comparatively more challenging than the product classes. In a confidence-threshold check at 0.407, the gap-class confusion counts were 230 true positives, 15 false positives, and 9 false negatives (approximately 93.88% precision and 96.23% recall). These values should be interpreted in the context of this validation dataset.

## Supported classes

| Class ID | Class |
|---:|---|
| 0 | Biscuits |
| 1 | Cereal |
| 2 | Juice |
| 3 | Soap |
| 4 | Noodles |
| 5 | Tea |
| 6 | gap |

## Repository structure

```text
AZ4C-CAMPUS/
├── data/
│   └── generate.py          # Dataset/sample-data generation utility
├── shelf/
│   ├── __init__.py
│   ├── detector.py          # YOLO inference interface
│   ├── restock.py           # Restocking-related logic
│   └── weights/
│       └── best.pt          # Trained YOLO model weights
├── tests/
│   └── test_sample.py       # Automated tests
├── conftest.py
├── requirements.txt
├── README.md
├── RESEARCH.md
└── docs/
    ├── MODEL_CARD.md
    └── EVALUATION_REPORT.md
```

Generated datasets, local virtual environments, caches, and training output folders should not be committed unless specifically required.

## Tech stack

- Python
- Ultralytics YOLO11n
- PyTorch (used by Ultralytics)
- pytest

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/TushShinde05/AZ4C.ai-Assessment
cd AZ4C.ai-Assessment
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The project requires the trained weights file at:

```text
shelf/weights/best.pt
```

The repository includes this file. If it is absent in a separate copy, obtain the trained weights from the project owner and place them at that exact path.

## Run inference

From the repository root:

```python
from shelf.detector import detect

results = detect("path/to/shelf_image.jpg")
for item in results:
    print(item)
```

Each detection is returned as a dictionary in this format:

```python
{
    "label": "Biscuits",
    "box": [x1, y1, x2, y2],
    "score": 0.95
}
```

- `label`: predicted class name.
- `box`: bounding-box coordinates in pixels, formatted as `[x1, y1, x2, y2]`.
- `score`: model confidence, between 0 and 1.

Example using a project image, if available locally:

```powershell
python -c "from shelf.detector import detect; print(detect(r'data\shelves\images\shelf_0009.jpg'))"
```

The example image path depends on the local dataset being present. The generated dataset folder is intentionally excluded from Git to avoid committing bulk data.

## Run tests

```bash
python -m pytest -v
```

The project test suite currently contains three tests covering the agreed detection output format and restocking/gap-count behavior. Run the tests in your own environment after installation.

## Training and evaluation

Model training was performed in Google Colab using the supplied 300-image shelf dataset and Ultralytics YOLO11n:

- Training split: 250 images
- Validation split: 50 images
- Image size: 640
- Epochs: 80
- Batch size: 16
- Early-stopping patience: 15
- Model: YOLO11n

The trained `best.pt` file was copied into `shelf/weights/` for local inference. The training notebook is maintained separately from the runtime package. See [docs/EVALUATION_REPORT.md](docs/EVALUATION_REPORT.md) and [docs/MODEL_CARD.md](docs/MODEL_CARD.md).

## Limitations

- The reported metrics are based on a 50-image validation split and may not represent performance across different stores, cameras, lighting conditions, shelf layouts, occlusions, or packaging designs.
- The `gap` class is more difficult than the product classes in the reported evaluation.
- The model detects visual categories; it does not identify exact brands, SKUs, expiry dates, or product quantities unless those capabilities are separately implemented.
- Detection output alone does not guarantee a correct replenishment decision. Business rules and human review may be needed.
- Dataset near-duplicate review and evaluation on a fully independent real-world test set are recommended before deployment.

## Reproducibility

Record the Python, Ultralytics, PyTorch, and model versions used for each future training run. Keep the dataset split definition, training configuration, and evaluation outputs with the experiment. Do not describe validation metrics as test-set or production accuracy.

## License

Add a license before redistributing or reusing this repository. Until a license is added, the code is not automatically granted an open-source license.

## Acknowledgements

Built as an AZ4C Campus shelf computer-vision project using the Ultralytics YOLO framework.
