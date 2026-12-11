import cv2 as cv
from pathlib import Path
from utils import draw_detections, print_statistics


def process_image(detector, image_path, output_path):
    
    image = cv.imread(str(image_path))
 
    if image is None:
        raise ValueError(f"Could not read image: {image_path}")

    # Run YOLO detection
    result = detector.detect(image)

    # Extract detections
    detections = detector.get_statistics(result)

    # Draw bounding boxes
    output = draw_detections(image.copy(), detections)

    # Print object statistics
    print_statistics(detections)

    # Create output directory
    Path(output_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save image
    if not cv.imwrite(str(output_path), output):
        raise RuntimeError("Could not save processed image.")

    print(f"\nSaved image: {output_path}")

    # Display result
    cv.imshow("YOLO Image Detection", output)
    cv.waitKey(0)
    cv.destroyAllWindows()
