import cv2 as cv
from pathlib import Path
from utils import (
    FPSCounter,
    draw_detections,
    draw_statistics
)
 

def process_video(detector, source, output_path=None):

    cap = cv.VideoCapture(source)

    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video source: {source}")

    fps_counter = FPSCounter()
    writer = None

    if output_path:

        width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))

        video_fps = cap.get(cv.CAP_PROP_FPS)

        if video_fps <= 0:
            video_fps = 30.0

        Path(output_path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        fourcc = cv.VideoWriter_fourcc(*"mp4v")

        writer = cv.VideoWriter(
            str(output_path),
            fourcc,
            video_fps,
            (width, height)
        )

        if not writer.isOpened():
            cap.release()
            raise RuntimeError("Could not create output video.")

    try:

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            # YOLO inference
            result = detector.detect(frame)

            detections = detector.get_statistics(result)

            # FPS calculation
            fps = fps_counter.update()

            # Draw results
            frame = draw_detections(frame, detections)

            frame = draw_statistics(
                frame,
                detections,
                fps
            )

            # Save frame
            if writer is not None:
                writer.write(frame)

            # Display frame
            cv.imshow("YOLO Video Detection", frame)

            # Press Q to quit
            if cv.waitKey(1) & 0xFF == ord("q"):
                break

    finally:

        cap.release()

        if writer is not None:
            writer.release()

        cv.destroyAllWindows()

        if output_path:
            print(f"Video saved to: {output_path}")
