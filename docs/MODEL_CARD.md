# Model Card — AZ4C Campus Shelf Detector

## Model summary

- **Model name:** AZ4C Campus Empty Shelf Detector
- **Architecture:** YOLO11n object detector
- **Framework:** Ultralytics
- **Checkpoint:** `shelf/weights/best.pt`
- **Input:** Shelf photograph
- **Output:** Class label, bounding box, and confidence score

## Intended use

The model is intended as a prototype for detecting six product categories and visible empty shelf spaces in shelf photographs. Its output can support experiments with shelf monitoring and restocking workflows.

## Out-of-scope use

Do not use the model as the sole basis for financial, safety-critical, or high-impact decisions. It is not a complete inventory system and does not establish exact SKU identity, product count, expiry status, or stock availability in a warehouse.

## Classes

`Biscuits`, `Cereal`, `Juice`, `Soap`, `Noodles`, `Tea`, `gap`.

## Training data

The recorded dataset contains 300 images: 250 training and 50 validation images. Training used an image size of 640 with YOLO11n. The dataset's representativeness across stores, camera types, lighting, and product variants has not been established.

## Validation results

| Metric | Result |
|---|---:|
| Precision | 98.90% |
| Recall | 99.46% |
| mAP@0.50 | 99.76% |
| mAP@0.50:0.95 | 97.63% |

These results are from the validation split, not an independent test set. They must not be interpreted as guaranteed real-world accuracy.

## Known limitations and risks

- Limited dataset size and category coverage.
- Possible sensitivity to lighting, occlusion, shelf geometry, camera angle, and packaging changes.
- `gap` detection is comparatively more challenging.
- Possible near-duplicate images across splits were flagged and need visual review.
- Predictions can be false positives or false negatives.

## Recommended human oversight

Review low-confidence detections and any proposed restocking action before operational use. Test on representative images from the intended deployment environment and monitor performance after changes in camera setup or product packaging.

## Versioning

The repository currently identifies the checkpoint by its file path. For future releases, record a model version, training date, dataset revision, dependency versions, and checkpoint checksum.
