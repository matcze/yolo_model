import argparse
from detector import ObjectDetector
from image_processor import process_image
from video_processor import process_video
from config import CONFIGURATION

 
def main():

    parser = argparse.ArgumentParser(
        description="YOLOv8 Object Detection Application"
    )

    parser.add_argument(
        "--mode",
        choices=["image", "video", "webcam"],
        required=True
    )

    parser.add_argument(
        "--source",
        type=str,
        help="Path to image/video or webcam index"
    )

    parser.add_argument(
        "--output",
        type=str,
        help="Output file path"
    )

    parser.add_argument(
        "--conf",
        type=float,
        default=0.40,
        help="Confidence threshold"
    )

    args = parser.parse_args()

    if not 0 <= args.conf <= 1:
        parser.error("--conf must be between 0 and 1")

    # Load YOLO model
    print("Loading YOLOv8 model...")

    detector = ObjectDetector(
        confidence=args.conf
    )

    print("Model loaded successfully!")

    if args.mode == "image":

        if not args.source:
            parser.error("--source is required for image mode")

        output = args.output or str(
            CONFIGURATION["IMAGE_OUTPUT_DIR"] / "result.jpg"
        )

        process_image(
            detector,
            args.source,
            output
        )

    elif args.mode == "video":

        if not args.source:
            parser.error("--source is required for video mode")

        output = args.output or str(
            CONFIGURATION["VIDEO_OUTPUT_DIR"] / "result.mp4"
        )

        process_video(
            detector,
            args.source,
            output
        )

    elif args.mode == "webcam":

        source = int(args.source) if args.source else 0

        process_video(
            detector,
            source
        )


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\nApplication stopped.")

    except Exception as error:
        print(f"\nError: {error}")
