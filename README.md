# Vehicle Detection and Real-Time Analytics System

**Elansol Technologies – Vision Engineering Internship Assignment**

## 1. Project Overview

This project demonstrates a computer-vision workflow to detect, classify, track, and count vehicles from a live camera feed or a video file. It uses Python, OpenCV, YOLOv8, a basic IoU tracker, JSON analytics, and a Streamlit dashboard.

An initial NVIDIA DeepStream/GStreamer pipeline and configuration templates are also included for future validation on a compatible NVIDIA system.

## 2. Vehicle Categories

The YOLOv8 COCO model is used to detect:
- Car
- Motorcycle
- Bus
- Truck

## 3. System Architecture

### Python camera/video workflow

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
 JSON Statistics <----> Streamlit Dashboard
```

### Initial DeepStream design

```text
Video Source -> uridecodebin -> nvstreammux -> nvinfer
             -> nvtracker -> nvvideoconvert -> nvdsosd
             -> Video Sink
```

## 4. Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic |
| OpenCV | Camera and video processing |
| YOLOv8 / Ultralytics | Vehicle detection |
| NumPy and Pandas | Data handling |
| Streamlit | Analytics dashboard |
| JSON | Analytics storage |
| GStreamer / NVIDIA DeepStream | Planned NVIDIA video pipeline |
| Git and GitHub | Version control |

## 5. Project Structure

```text
CV_Intern_Assignment/
├── config/
│   ├── config_infer_primary.txt
│   ├── deepstream_config.txt
│   └── tracker_config.yml
├── data/
│   ├── input/
│   └── output/
├── models/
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
├── sample.ipynb
├── requirements.txt
└── README.md
```

## 6. Setup

### Requirements

- Python 3.10 or later
- pip
- Webcam for live camera mode
- Internet connection on first YOLOv8n model download (if the model file is not already present)

Clone the repository and open its root folder:

```bash
git clone https://github.com/laxmanpawar8298-cyber/CV_Intern_Assignment.git
cd CV_Intern_Assignment
```

Create and activate a virtual environment on Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 7. YOLO Model

The live camera script loads `yolov8n.pt` from the project root. The video detection module uses the model path configured in `src/config.py`, which is also set to the project root.

The model weights are intentionally not stored in GitHub. Ultralytics can download the model when needed, if internet access is available. The `.gitignore` excludes `.pt`, `.onnx`, and `.engine` model files.

## 8. Run the Application

Run commands from the repository root.

### A. Live camera detection

```bash
python -m src.camera_vehicle_detection
```

The application displays vehicle labels, bounding boxes, tracking IDs, and counts. Press **Q** to close the camera window. The script writes the current analytics JSON while it runs and saves the final statistics when it exits.

### B. Streamlit dashboard

Open a second terminal in the same project folder, activate the same virtual environment, and run:

```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m streamlit run src/dashboard.py
```

The dashboard reads `data/output/vehicle_analytics.json` and refreshes periodically. Run the camera script and dashboard together to view live count updates.

### C. Camera test

```bash
python -m src.camera_test
```

### D. YOLO model loading test

```bash
python -m src.yolo_test
```

### E. Video-file pipeline

Place a compatible video at:

```text
data/input/sample.mp4
```

Then run:

```bash
python -m src.main
```

The video-file pipeline uses the configured model path and writes analytics to the output directory.

### F. NVIDIA DeepStream (initial implementation only)

```bash
python -m src.run_deepstream
```

This path requires a compatible Linux/NVIDIA environment with NVIDIA drivers, CUDA, TensorRT, DeepStream SDK, GStreamer plugins, PyDS, compatible model files, and the appropriate YOLO parser/configuration. The current DeepStream implementation and model configuration are **not validated end-to-end**. They were not run on the development laptop, which uses Windows 11 and AMD Radeon graphics.

## 9. Analytics Output

The application writes:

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

## 10. Development and Testing Status

| Component | Status |
|---|---|
| Python environment and dependencies | Set up on development laptop |
| YOLOv8n model loading | Tested locally |
| Webcam access | Tested locally |
| Live vehicle detection and classification | Tested locally |
| Basic IoU tracking | Tested locally |
| JSON analytics output | Tested locally |
| Streamlit dashboard | Tested locally |
| Camera-to-dashboard updates | Tested locally |
| Video-file pipeline | Code included; requires a sample video for a separate run |
| DeepStream pipeline | Initial code/configuration only; not executed or validated |

### Tracking limitation

The included tracker is a basic IoU-based tracker. Tracking IDs can change when an object leaves the frame, is occluded, or cannot be matched between frames. As a result, the analytics count unique tracking IDs observed during a run, not guaranteed unique physical vehicles.

## 11. Hardware and Compatibility

Development environment:
- Operating system: Windows 11
- Python: 3.11.9 (64-bit)
- Graphics: AMD Radeon
- Inference: CPU

The Python camera detection and dashboard workflow was tested locally using CPU inference. NVIDIA DeepStream requires separate compatible NVIDIA hardware and software and remains unverified.

## 12. Future Improvements

- Evaluate a stronger multi-object tracker.
- Add line-crossing and region-based vehicle counting.
- Add RTSP/video-stream input support.
- Add historical analytics and FPS/performance metrics.
- Validate and optimize the DeepStream pipeline on NVIDIA hardware.

## 13. Author

**Laxman Pawar**  
B.Tech – Artificial Intelligence and Data Science

**Assignment:** Vision Engineering Internship  
**Organization:** Elansol Technologies
