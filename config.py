from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

CONFIGURATION = {
    # Model
    "MODEL_PATH": BASE_DIR / "models" / "yolov8n.pt",

    # Directories
    "SAMPLES_DIR": BASE_DIR / "samples",
    "OUTPUT_DIR": BASE_DIR / "output",
    "IMAGE_OUTPUT_DIR": BASE_DIR / "output" / "images",
    "VIDEO_OUTPUT_DIR": BASE_DIR / "output" / "videos",

    # YOLO settings
    "CONFIDENCE_THRESHOLD": 0.40,
    "IMAGE_SIZE": 640,

    # Display settings
    "WINDOW_NAME": "YOLOv8 Object Detection",
    "BOX_COLOR": (0, 255, 0),
    "TEXT_COLOR": (255, 255, 255),
}
 
