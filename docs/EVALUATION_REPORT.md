# Evaluation Report — AZ4C Campus Empty Shelf Detection

## 1. Evaluation setup

The trained YOLO11n checkpoint was evaluated using the validation split configured in the dataset YAML file.

| Setting | Value |
|---|---|
| Model | YOLO11n |
| Image size | 640 |
| Training images | 250 |
| Validation images | 50 |
| Total dataset images | 300 |

## 2. Overall validation metrics

| Metric | Raw value | Percentage |
|---|---:|---:|
| Precision | 0.989046 | 98.90% |
| Recall | 0.994620 | 99.46% |
| mAP@0.50 | 0.997627 | 99.76% |
| mAP@0.50:0.95 | 0.976319 | 97.63% |

## 3. Gap-class threshold check

At a confidence threshold of 0.407, the recorded `gap` class counts were:

- True positives: 230
- False positives: 15
- False negatives: 9

Derived values:

- Precision = 230 / (230 + 15) ≈ 93.88%
- Recall = 230 / (230 + 9) ≈ 96.23%

This threshold-specific result should not be mixed with the aggregate validation metrics above, which were recorded separately.

## 4. Interpretation

The aggregate validation metrics are high. The `gap` class is comparatively more difficult, and threshold selection affects the balance between missed empty spaces and false alerts. A threshold selected from this validation data may not remain optimal on new stores or camera conditions.

## 5. Data split audit

The recorded dataset audit found no exact duplicate files across the training and validation split. Perceptual hashing flagged four possible near-duplicate pairs for visual inspection. These candidates have not been confirmed as leakage. Review the original images and source capture information before drawing a conclusion.

## 6. What is still needed for a stronger evaluation

- Visual inspection of all flagged near-duplicate pairs.
- An independent test set that was not used for model selection or threshold tuning.
- Representative images from different stores and capture conditions.
- Per-class precision, recall, and AP on the independent test set.
- Saved prediction examples and confusion-matrix/PR-curve figures in the repository.
- Inference latency and resource measurements on the intended deployment device.

## 7. Reporting statement

Use this wording when describing the result:

> “The YOLO11n model achieved 98.90% precision, 99.46% recall, 99.76% mAP@0.50, and 97.63% mAP@0.50:0.95 on the 50-image validation split.”

Do not shorten this to “99.76% real-world accuracy” or “99.76% test accuracy.”
