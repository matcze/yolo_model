import cv2 as cv
import time
from collections import Counter
from config import CONFIGURATION


class FPSCounter:

    def __init__(self):
        self.previous_time = time.perf_counter()
        self.fps = 0

    def update(self):

        current_time = time.perf_counter()
        elapsed = current_time - self.previous_time

        if elapsed > 0:
            self.fps = 1 / elapsed

        self.previous_time = current_time

        return self.fps


def draw_detections(image, detections):

    for detection in detections:

        x1, y1, x2, y2 = map(int, detection["box"])

        class_name = detection["class_name"]
        confidence = detection["confidence"]

        label = f"{class_name} {confidence:.2f}"

        cv.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            CONFIGURATION["BOX_COLOR"],
            2
        )

        cv.putText(
            image,
            label,
            (x1, max(y1 - 10, 20)),
            cv.FONT_HERSHEY_SIMPLEX,
            0.6,
            CONFIGURATION["BOX_COLOR"],
            2
        )

    return image


def draw_statistics(image, detections, fps):

    counts = Counter(
        detection["class_name"]
        for detection in detections
    )

    total_objects = len(detections)

    cv.rectangle(
        image,
        (10, 10),
        (260, 110),
        (30, 30, 30),
        -1
    )

    cv.putText(
        image,
        f"FPS: {fps:.1f}",
        (20, 35),
        cv.FONT_HERSHEY_SIMPLEX,
        0.6,
        CONFIGURATION["TEXT_COLOR"],
        2
    )

    cv.putText(
        image,
        f"Objects: {total_objects}",
        (20, 65),
        cv.FONT_HERSHEY_SIMPLEX,
        0.6,
        CONFIGURATION["TEXT_COLOR"],
        2
    )

    cv.putText(
        image,
        f"Classes: {len(counts)}",
        (20, 95),
        cv.FONT_HERSHEY_SIMPLEX,
        0.6,
        CONFIGURATION["TEXT_COLOR"],
        2
    )

    return image


def print_statistics(detections):

    counts = Counter(
        detection["class_name"]
        for detection in detections
    )

    print("\nDetection statistics")
    print("--------------------")

    for name, count in counts.items():
        print(f"{name}: {count}")

    print(f"Total objects: {len(detections)}")
