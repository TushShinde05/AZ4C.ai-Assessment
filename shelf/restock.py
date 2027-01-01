"""Convert detected shelf gaps into a planogram-based restock list."""
from __future__ import annotations


def restock(detections_by_image: dict, planogram: dict) -> list[str]:
    lines: list[str] = []

    for image_name, image_plan in planogram.items():
        detections = detections_by_image.get(image_name, [])
        location = image_plan["location"]

        for shelf in sorted(image_plan["shelves"], key=lambda item: item["shelf"]):
            sections = sorted(shelf["sections"], key=lambda item: item["x1"])
            counts = [0] * len(sections)

            for detection in detections:
                if detection.get("label") != "gap":
                    continue
                if float(detection.get("score", 1.0)) < 0.5:
                    continue

                x1, y1, x2, y2 = detection["box"]
                cx = (x1 + x2) / 2
                cy = (y1 + y2) / 2
                if not (shelf["y1"] <= cy < shelf["y2"]):
                    continue

                for index, section in enumerate(sections):
                    if section["x1"] <= cx < section["x2"]:
                        counts[index] += 1
                        break

            for section, count in zip(sections, counts):
                if count:
                    noun = "gap" if count == 1 else "gaps"
                    lines.append(
                        f"{location}, shelf {shelf['shelf']}: "
                        f"{count} {noun}, restock {section['product']}"
                    )
    return lines
