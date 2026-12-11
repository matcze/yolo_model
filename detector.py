from ultralytics import YOLO
from config import CONFIGURATION


class ObjectDetector:

    def __init__(
        self,
        model_path=CONFIGURATION["MODEL_PATH"],
        confidence=CONFIGURATION["CONFIDENCE_THRESHOLD"]
    ):
        self.model = YOLO(str(model_path))
        self.confidence = confidence

    def detect(self, image):

        results = self.model.predict(
            source=image,
            conf=self.confidence,
            imgsz=CONFIGURATION["IMAGE_SIZE"],
            verbose=False
        )

        return results[0]

    def get_statistics(self, result):

        detections = []

        for box in result.boxes:

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            detections.append({
                "class_id": class_id,
                "class_name": self.model.names[class_id],
                "confidence": confidence,
                "box": box.xyxy[0].tolist()
            })

        return detections
