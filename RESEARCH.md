# Research Notes — AZ4C Campus Empty Shelf Detection

## 1. Problem statement

Retail shelves need to be monitored so that missing products and empty shelf-facing spaces can be identified. Manual inspection is repetitive and can be delayed between store checks. This project explores object detection as a way to locate selected product categories and visible empty shelf spaces in shelf photographs.

## 2. Objective

Develop a computer-vision pipeline that:

1. Accepts a shelf photograph.
2. Detects the defined product categories and empty-space regions.
3. Returns class labels, bounding-box coordinates, and confidence scores.
4. Makes the detections available to downstream restocking logic.

The current implementation is a prototype and should not be treated as a complete production inventory-management system.

## 3. Detection classes

The model was trained to detect seven classes:

- Biscuits
- Cereal
- Juice
- Soap
- Noodles
- Tea
- gap

The `gap` class represents a labelled empty shelf-facing/space region in the dataset. Its exact visual interpretation depends on the annotation guidelines used to create the dataset.

## 4. Dataset and split

The training workflow used a 300-image dataset:

| Split | Number of images |
|---|---:|
| Training | 250 |
| Validation | 50 |
| Total | 300 |

Images were prepared with a YOLO-compatible dataset configuration. The configured image size for training and validation was 640 pixels.

The split used the provided train and validation lists. Since the file names are sequential, a future dataset audit should verify that images from the same original scene, capture session, or near-duplicate shelf arrangement do not appear across both splits. Exact duplicate checking alone is not sufficient to rule out data leakage.

## 5. Model and training configuration

| Item | Configuration |
|---|---|
| Model | YOLO11n |
| Framework | Ultralytics |
| Training environment | Google Colab |
| Image size | 640 |
| Epochs | 80 |
| Batch size | 16 |
| Early-stopping patience | 15 |
| Training images | 250 |
| Validation images | 50 |

The best checkpoint was exported as `best.pt` and integrated into the local Python package at `shelf/weights/best.pt`.

## 6. Evaluation metrics

The recorded validation results were:

| Metric | Value |
|---|---:|
| Precision | 0.989046 |
| Recall | 0.994620 |
| mAP@0.50 | 0.997627 |
| mAP@0.50:0.95 | 0.976319 |

Precision measures the proportion of predicted detections that are correct. Recall measures the proportion of labelled objects that the model detects. mAP@0.50 evaluates average precision at an intersection-over-union threshold of 0.50, while mAP@0.50:0.95 averages across stricter IoU thresholds.

These are validation metrics from the current split. They should not be presented as independent test performance or real-world accuracy.

## 7. Confidence-threshold observation

A confidence-threshold check at 0.407 produced the following confusion counts for the `gap` class:

| Measure | Count |
|---|---:|
| True positives | 230 |
| False positives | 15 |
| False negatives | 9 |

This corresponds to approximately 93.88% precision and 96.23% recall for the `gap` class at that threshold. The threshold is an experiment-specific operating point, not a universally optimal setting. It should be re-evaluated against the intended cost of missed gaps versus false gap alerts.

## 8. Data-quality and leakage checks

The available audit recorded:

- 300 images in total.
- 250 training images and 50 validation images.
- No exact duplicate image files found across the two splits.
- Four possible near-duplicate pairs flagged by perceptual hashing for visual review.

Near-duplicate flags are not proof of leakage. They require visual inspection and, ideally, knowledge of the source capture sessions. A stronger split would group images by source scene/session before assigning them to training, validation, and test sets.

## 9. Discussion

The overall validation scores are high. However, aggregate metrics can hide class-specific weaknesses. The `gap` class showed lower performance than the product categories in the recorded class-level evaluation. Empty shelf spaces may be harder to distinguish because their appearance can vary with shelf material, shadows, product spacing, camera angle, and partial occlusion.

A confidence threshold should therefore be selected using class-specific precision-recall behavior and the operational impact of each error type, rather than choosing a threshold solely from an aggregate score.

## 10. Limitations

- The dataset is small (300 images).
- Only six product categories and one gap category are represented.
- The validation split has 50 images.
- Independent test-set evaluation has not been documented.
- Potential near-duplicate pairs require visual review.
- Real store conditions may differ from the dataset.
- No claim is made that the current model generalizes to unseen stores or product packaging.

## 11. Future work

1. Visually inspect flagged near-duplicate pairs and document the outcome.
2. Create a group-aware train/validation/test split based on original scenes or capture sessions.
3. Collect more images across stores, shelf types, lighting conditions, camera angles, and product arrangements.
4. Evaluate per-class precision, recall, AP, confusion matrices, and confidence curves on an independent test set.
5. Tune the confidence threshold for the `gap` class according to operational requirements.
6. Add image-level visual prediction examples to the repository.
7. Evaluate inference speed and memory use on the target deployment hardware.
8. Add monitoring and human review for uncertain detections.

## 12. Conclusion

This project demonstrates a YOLO11n-based approach to detecting selected products and empty shelf spaces. The current validation results are promising, but the limited dataset and pending near-duplicate review mean that further data auditing and independent testing are necessary before making production-level claims.
