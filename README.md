# Vehicle Detection and Real-Time Analytics System

**Elansol Technologies – Vision Engineering Internship Assignment**

## 1. Project Overview

This project demonstrates a computer-vision workflow to detect, classify, track, and count vehicles using a live camera feed or a video file.

It uses Python, OpenCV, YOLOv8, a basic IoU tracker, JSON analytics, and an interactive Streamlit dashboard.

An initial NVIDIA DeepStream/GStreamer pipeline and configuration templates are also included for future validation on a compatible NVIDIA system.

## 2. Vehicle Categories

The YOLOv8 COCO model is used to detect four vehicle categories:

- Car
- Motorcycle
- Bus
- Truck

## 3. Key Features

### Vehicle Detection
- Real-time vehicle detection using YOLOv8.
- Live webcam-based detection.
- Vehicle classification.
- Bounding boxes and detection labels.

### Vehicle Tracking
- Basic IoU-based vehicle tracking.
- Tracking IDs for detected vehicles.
- Tracking-based vehicle counting.

### Interactive Streamlit Dashboard
- Live webcam feed displayed inside the dashboard.
- Start Camera control.
- Stop Camera control.
- Reset Counts functionality.
- Live total vehicle count.
- Individual counts for Car, Bus, Truck and Motorcycle.
- Live analytics chart.
- Automatic statistics updates.
- Dark-themed dashboard interface.

### Analytics
- Vehicle statistics stored in JSON format.
- Live count updates.
- Reset functionality for a new counting session.

## 4. System Architecture

### A. Live Camera Dashboard Workflow

```text
Live Webcam
    |
    v
OpenCV Frame Capture
    |
    v
YOLOv8 Vehicle Detection
    |
    v
Vehicle Classification
    |
    v
IoU-Based Tracking
    |
    v
Vehicle Analytics
    |
    v
JSON Statistics
    |
    v
Streamlit Dashboard
    |
    v
Live Video + Vehicle Counts + Analytics Chart
```

### B. Standalone Camera / Video Workflow

```text
Live Camera / Video File
    |
    v
OpenCV Frame Capture
    |
    v
YOLOv8 Detection
    |
    v
Vehicle Classification
    |
    v
Basic IoU Tracking
    |
    v
Vehicle Analytics
    |
    v
JSON Statistics
```

### C. Initial DeepStream Design

```text
Video Source
    |
    v
uridecodebin
    |
    v
nvstreammux
    |
    v
nvinfer
    |
    v
nvtracker
    |
    v
nvvideoconvert
    |
    v
nvdsosd
    |
    v
Video Sink
```

## 5. Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic |
| OpenCV | Camera and video processing |
| YOLOv8 / Ultralytics | Vehicle detection |
| NumPy | Numerical operations |
| Pandas | Data handling |
| Streamlit | Interactive analytics dashboard |
| JSON | Analytics storage |
| GStreamer / NVIDIA DeepStream | Planned NVIDIA video pipeline |
| Git and GitHub | Version control |

## 6. Project Structure

```text
CV_Intern_Assignment/
|
├── config/
│   ├── config_infer_primary.txt
│   ├── deepstream_config.txt
│   └── tracker_config.yml
│
├── data/
│   ├── input/
│   └── output/
│
├── models/
│
├── src/
│   ├── __init__.py
│   ├── analytics.py
│   ├── camera_test.py
│   ├── camera_vehicle_detection.py
│   ├── config.py
│   ├── dashboard.py
│   ├── deepstream_pipeline.py
│   ├── main.py
│   ├── pipeline.py
│   ├── run_deepstream.py
│   ├── tracker.py
│   ├── utils.py
│   ├── vehicle_detection.py
│   ├── video_processor.py
│   └── yolo_test.py
│
├── sample.ipynb
├── requirements.txt
└── README.md
```

## 7. Setup

### Requirements

- Python 3.10 or later
- pip
- Webcam for live camera mode
- Internet connection for the first YOLOv8n model download, if the model is not already available

### Clone the Repository

```bash
git clone https://github.com/laxmanpawar8298-cyber/CV_Intern_Assignment.git
cd CV_Intern_Assignment
```

### Create a Virtual Environment

```powershell
python -m venv .venv
```

### Activate the Environment on Windows

```powershell
.venv\Scripts\activate
```

### Install Dependencies

```powershell
pip install -r requirements.txt
```

## 8. YOLO Model

The application uses the YOLOv8n model for vehicle detection.

The live camera script loads `yolov8n.pt` from the project root. The video detection module uses the model path configured in `src/config.py`.

The model weights are intentionally not stored in GitHub. Ultralytics can download the model automatically when required, if internet access is available.

The `.gitignore` file excludes `.pt`, `.onnx`, and `.engine` model files.

## 9. Run the Application

Run commands from the repository root directory.

### A. Streamlit Live Vehicle Detection Dashboard

Set the Python module path in PowerShell:

```powershell
$env:PYTHONPATH = (Get-Location).Path
```

Start the dashboard:

```powershell
python -m streamlit run src/dashboard.py
```

The dashboard opens in the browser.

#### Dashboard Controls

- **Start Camera:** Starts live webcam-based vehicle detection.
- **Stop Camera:** Stops the live camera feed.
- **Reset Counts:** Resets vehicle counts and tracking data.

#### Dashboard Displays

- Live webcam feed.
- Vehicle detection labels and bounding boxes.
- Total vehicle count.
- Individual vehicle counts.
- Live analytics chart.
- Camera status.

The dashboard performs vehicle detection and updates the analytics directly through its integrated camera workflow. A separate camera detection window is not required when using this dashboard.

### B. Standalone Live Camera Detection

```powershell
python -m src.camera_vehicle_detection
```

The application displays vehicle labels, bounding boxes, tracking IDs and counts.

Press **Q** to close the camera window.

### C. Camera Test

```powershell
python -m src.camera_test
```

This checks whether the webcam is accessible.

### D. YOLO Model Loading Test

```powershell
python -m src.yolo_test
```

### E. Video File Pipeline

Place a compatible video file at:

```text
data/input/sample.mp4
```

Run:

```powershell
python -m src.main
```

The video-file pipeline uses the configured model path and writes analytics to the output directory.

### F. NVIDIA DeepStream

```powershell
python -m src.run_deepstream
```

This is an initial implementation and requires a compatible Linux/NVIDIA environment with NVIDIA drivers, CUDA, TensorRT, DeepStream SDK, GStreamer plugins, PyDS, compatible model files and the appropriate YOLO parser/configuration.

The current DeepStream implementation and model configuration are **not validated end-to-end**.

They were not executed on the development laptop, which uses Windows 11 and AMD Radeon graphics.

## 10. Analytics Output

The application writes vehicle statistics to:

```text
data/output/vehicle_analytics.json
```

Example structure (illustrative values):

```json
{
  "total_vehicles": 4,
  "vehicle_counts": {
    "Car": 2,
    "Bus": 0,
    "Truck": 1,
    "Motorcycle": 1
  }
}
```

The dashboard displays total vehicles and individual vehicle counts.

## 11. Development and Testing Status

| Component | Status |
|---|---|
| Python environment and dependencies | Set up locally |
| YOLOv8n model loading | Tested locally |
| Webcam access | Tested locally |
| Live vehicle detection | Tested locally |
| Vehicle classification | Tested locally |
| Basic IoU tracking | Tested locally |
| JSON analytics output | Tested locally |
| Streamlit dashboard | Tested locally |
| Integrated dashboard camera feed | Tested locally |
| Start / Stop Camera controls | Tested locally |
| Reset Counts functionality | Tested locally |
| Live analytics display | Tested locally |
| Video-file pipeline | Code included; separate execution requires a sample video |
| DeepStream pipeline | Initial code/configuration only; not executed or validated |

### Tracking Limitation

The included tracker is a basic IoU-based tracker.

Tracking IDs can change when an object leaves the frame, is occluded, or cannot be matched between frames. As a result, analytics count unique tracking IDs observed during a run, not guaranteed unique physical vehicles.

## 12. Hardware and Compatibility

Development environment:

- Operating System: Windows 11
- Python: 3.11.9 (64-bit)
- Graphics: AMD Radeon
- Inference: CPU-based YOLOv8
- Camera: Webcam

The Python camera detection and integrated dashboard workflow was tested locally using CPU inference.

NVIDIA DeepStream requires separate compatible NVIDIA hardware and software and remains unverified.

## 13. Future Improvements

- Validate and optimize the DeepStream pipeline on NVIDIA hardware.
- Evaluate a stronger multi-object tracking algorithm.
- Add line-crossing and region-based vehicle counting.
- Add RTSP and additional video-stream input support.
- Add vehicle speed estimation.
- Add vehicle direction detection.
- Add historical analytics and performance metrics.
- Improve traffic density monitoring.

## 14. Author

**Laxman Pawar**

B.Tech – Artificial Intelligence and Data Science

**Assignment:** Vision Engineering / Computer Vision Internship

**Organization:** Elansol Technologies
