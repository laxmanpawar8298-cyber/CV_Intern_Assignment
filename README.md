# Vehicle Detection and Real-Time Analytics System

**Elansol Technologies – Computer Vision Internship Assignment**

## 1. Project Overview

This project implements a computer vision-based Vehicle Detection, Classification, Tracking, and Analytics System using Python, OpenCV, and YOLOv8.

The system detects vehicles through a live camera feed, assigns tracking IDs, maintains vehicle statistics, generates JSON analytics, and displays the results through a Streamlit dashboard.

The project also includes an initial NVIDIA DeepStream integration for compatible NVIDIA GPU environments.

## 2. Project Objectives

- Detect vehicles from a live camera feed or video input.
- Classify vehicles into different categories.
- Track detected vehicles across consecutive frames.
- Maintain vehicle counts using tracking IDs.
- Generate analytics in JSON format.
- Display vehicle statistics through a Streamlit dashboard.
- Provide an initial NVIDIA DeepStream integration.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| OpenCV | Camera access and image processing |
| YOLOv8 / Ultralytics | Vehicle detection |
| NumPy | Numerical operations |
| Pandas | Analytics data handling |
| Streamlit | Interactive analytics dashboard |
| NVIDIA DeepStream | GPU-based video analytics integration |
| GStreamer | Multimedia pipeline |
| Git and GitHub | Version control and project hosting |

## 4. System Architecture

### Python Vehicle Analytics Pipeline

```text
       Live Camera / Video
               |
               v
        Frame Processing
               |
               v
        YOLOv8 Detection
               |
               v
      Vehicle Classification
               |
               v
        Vehicle Tracking
               |
               v
       Analytics Processing
               |
               v
        JSON Statistics
               |
               v
       Streamlit Dashboard
```

### NVIDIA DeepStream Architecture

```text
Video Source
     |
     v
  GStreamer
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
 Video Output
```

## 5. Vehicle Categories

The YOLO-based detection system is configured for the following COCO vehicle classes:

- Car
- Motorcycle
- Bus
- Truck

## 6. Project Structure

```text
CV_Intern_Assignment/
|
|-- config/
|   |-- config_infer_primary.txt
|   |-- tracker_config.yml
|
|-- src/
|   |-- __init__.py
|   |-- main.py
|   |-- config.py
|   |-- pipeline.py
|   |-- video_processor.py
|   |-- vehicle_detection.py
|   |-- camera_vehicle_detection.py
|   |-- camera_test.py
|   |-- yolo_test.py
|   |-- tracker.py
|   |-- analytics.py
|   |-- dashboard.py
|   |-- deepstream_pipeline.py
|   |-- run_deepstream.py
|   |-- utils.py
|
|-- requirements.txt
|-- sample.ipynb
|-- .gitignore
|-- README.md
```

## 7. Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/laxmanpawar8298-cyber/CV_Intern_Assignment.git
cd CV_Intern_Assignment
```

### Step 2: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate Environment on Windows

```bash
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## 8. YOLO Model Setup

The live camera detection script uses the YOLOv8n model:

```text
yolov8n.pt
```

The model is not included in the GitHub repository because model weights are excluded through `.gitignore`.

The Ultralytics library can download the model when it is not available locally, provided an internet connection is available.

## 9. Running the Application

Run the commands from the project root directory.

### A. Live Camera Vehicle Detection

Open the first terminal and run:

```bash
python -m src.camera_vehicle_detection
```

The application performs:

- Live camera capture.
- YOLOv8 vehicle detection.
- Vehicle classification.
- Basic IoU-based tracking.
- Vehicle counting and analytics.
- Bounding box and tracking ID display.

Press **Q** to close the camera window.

### B. Streamlit Analytics Dashboard

Open a second terminal in the same project directory and run:

```bash
streamlit run src/dashboard.py
```

The dashboard displays:

- Total detected vehicles.
- Individual vehicle counts.
- Vehicle count bar chart.
- Vehicle statistics table.

The dashboard reads the generated JSON analytics file and refreshes statistics automatically every two seconds.

**Important:** Run the camera detection application and dashboard simultaneously to see live updates.

### C. Video Processing Pipeline

The project also includes a separate video processing pipeline:

```bash
python -m src.main
```

It uses the configured video input path. A suitable input video must be available at that location.

### D. NVIDIA DeepStream Integration

The project includes an initial DeepStream pipeline and configuration files.

Execution requires a compatible NVIDIA GPU, NVIDIA drivers, DeepStream SDK, GStreamer plugins, model files, and the appropriate YOLO parser.

**DeepStream execution has not been tested on the development laptop.**

## 10. Analytics Output

The application saves vehicle statistics in JSON format.

Example:

```json
{
    "total_vehicles": 24,
    "vehicle_counts": {
        "Car": 14,
        "Bus": 0,
        "Truck": 10,
        "Motorcycle": 0
    }
}
```

The above values are an example of a local test output, not a benchmark result.

## 11. Hardware Compatibility

Development Environment:

| Component | Configuration |
|---|---|
| Operating System | Windows 11 |
| Python | 3.11.9 |
| Processor | Local system CPU |
| Graphics | AMD Radeon Graphics |
| Detection Device | CPU |
| Detection Model | YOLOv8n |

The Python-based vehicle detection and dashboard were tested using CPU inference.

The NVIDIA DeepStream integration requires a compatible NVIDIA GPU environment and has not been verified on the AMD Radeon development laptop.

## 12. Development and Testing Status

| Component | Status |
|---|---|
| Project structure | Implemented |
| YOLOv8 model loading | Tested successfully |
| Camera access | Tested successfully |
| Live vehicle detection | Tested successfully |
| Vehicle classification | Implemented and tested |
| Basic IoU tracking | Tested |
| Vehicle analytics | Tested |
| JSON analytics output | Tested |
| Streamlit dashboard | Tested successfully |
| Dashboard auto-refresh | Tested successfully |
| Camera-to-dashboard integration | Tested successfully |
| DeepStream pipeline | Initial implementation |
| DeepStream execution | Not tested |
| DeepStream model/parser integration | Pending |

**Tracking Limitation:** The current tracker uses Intersection over Union (IoU) matching. If a vehicle disappears from the frame or its tracking ID changes, it may be counted again. Therefore, the current count is based on unique tracking IDs and is not guaranteed to represent perfectly unique physical vehicles.

## 13. Future Enhancements

- Improved multi-object tracking.
- More accurate unique vehicle counting.
- Vehicle counting by region and direction.
- Traffic flow analysis.
- Historical analytics and reporting.
- Detection performance optimization.
- NVIDIA DeepStream deployment on compatible hardware.
- Video demonstration and performance evaluation.

## 14. Author

**Laxman Pawar**

B.Tech – Artificial Intelligence and Data Science

**Project:** Vehicle Detection and Real-Time Analytics System

**Organization:** Elansol Technologies

**Purpose:** Computer Vision Internship Assignment
