# YOLOv8 Object Detection Application

A simple computer vision project built with Python, YOLOv8, and OpenCV. This application uses a pretrained YOLOv8 model to detect objects in images, video files, and real-time webcam streams.

The project uses Ultralytics to load the pretrained YOLOv8 model and perform object detection, while OpenCV handles image processing, video capture, visualization, and displaying detection results.

## Features
Image Detection: Detect and identify objects in static images.<br>
Video Detection: Process video files frame by frame and visualize detected objects.<br>
Real-Time Webcam Detection: Perform object detection using a live webcam stream.<br>
Confidence Threshold: Adjust the minimum confidence score required for a detection.<br>
Bounding Boxes: Display detected objects with bounding boxes, class labels, and confidence scores.<br>
Detection Statistics: Display object counts and FPS during video processing.<br>
 

## Technologies Used
   Python – Main programming language.<br>
   YOLOv8 – Pretrained object detection model.<br>
   Ultralytics – YOLO model loading and inference.<br>
   OpenCV – Image and video processing and visualization.<br>
```
| -------------- | ------------------------------------------------| 
| Python         | Main programming language.                      | 
| YOLOv8         | Pretrained object detection model.              | 
| Ultralytics    | YOLO model loading and inference.               | 
| OpenCV         | Image and video processing and visualization.   | 
```
## Project Structure
```
yolo-model/
│
├── main.py                 # Application entry point
├── detector.py             # YOLOv8 object detection logic
├── image_processor.py      # Image processing
├── video_processor.py      # Video processing
├── utils.py                # Helper functions
├── config.py               # Configuration settings
│
├── models/
│   └── yolov8n.pt          # Pretrained YOLOv8 model
│
├── samples/
│   ├── test.jpg            # Sample input image
│   └── test.mp4            # Sample input video
│
├── output/
│   ├── images/             # Processed images
│   └── videos/             # Processed videos
│
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── .gitignore              # Files excluded from Git
```

## Installation
1. Clone the repository
   ```
   git clone YOUR_REPOSITORY_URL
   cd yolo-object-detection
   ```

2. Create and activate a virtual environment (recommended)

   Windows:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
   Linux / macOS:
   ```
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies
   ```
   pip install -r requirements.txt
   ```
4. Download the pretrained YOLOv8 model

   Download the yolov8n.pt pretrained weights and place the file inside the models/ directory.
   ```
   https://docs.ultralytics.com/models/yolov8
   ```

   The application uses the YOLOv8 Nano model, which provides a lightweight starting point for object detection.

## How to Use

Run the application from the project root directory.

1. Image Detection

   Detect objects in an image:
```
   python main.py --mode image --source samples/test.jpg
```
   The processed image will be saved in:
```
   output/images/result.jpg
```
2. Video Detection

   Process a video file:
```
   python main.py --mode video --source samples/test.mp4
```
   The processed video will be saved in:
```
   output/videos/result.mp4
```
3. Real-Time Webcam Detection

   Start object detection using your webcam:
```
   python main.py --mode webcam
```
   Note: Press Q to stop webcam detection and close the application.

4. Change the Confidence Threshold

   You can adjust the minimum confidence score required for an object to be detected.

   For example, to set the threshold to 0.65:

```
   python main.py --mode webcam --conf 0.65
```
   A higher threshold makes detection more selective, while a lower threshold allows more predictions to be displayed.

## Project Architecture

   The application is divided into separate modules, each responsible for a specific task.
```

                  main.py
                     |
                     v
         +-----------------------+
         |                       |
         v                       v
   image_processor.py   video_processor.py
         |                       |
         +-----------+-----------+
                     |
                     v
                detector.py
                     |
                     v
                  utils.py
                     |
                     v
               OpenCV Output
```
## Module Responsibilities
   File	Description: 
   - main.py	Application entry point. Handles command-line arguments and selects the detection mode.
   - detector.py	Loads the pretrained YOLOv8 model and performs object detection.
   - image_processor.py	Handles image loading, detection, visualization, and saving results.
   - video_processor.py	Handles video files and webcam streams, processing frames in real time.
   - utils.py	Contains helper functions for drawing bounding boxes, calculating FPS, and displaying detection statistics.
   - config.py	Stores model paths, confidence thresholds, and application settings.

## How It Works
   > The application loads the pretrained YOLOv8 model.<br>
   > An image or video frame is passed to the model.<br>
   > YOLOv8 performs object detection and returns predictions.<br>
   > Predictions are extracted, including class labels, confidence scores, and bounding box coordinates.<br>
   > OpenCV draws bounding boxes and labels around detected objects.<br>
   > Detection results are displayed or saved to the output directory.<br>

## Future improvments

Possible extensions for this project include:
   - Object tracking.
   - Custom-trained YOLO models.
   - Filtering detections by object class.
   - Exporting detection statistics to CSV.
   - Performance optimization for real-time detection.

## License
   This project is intended for educational and portfolio purposes. Check the applicable Ultralytics licensing terms before distributing or using the pretrained model commercially.