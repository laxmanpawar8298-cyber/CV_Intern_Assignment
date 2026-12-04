# Vehicle Detection and Real-Time Analytics System

**Elansol Technologies – Computer Vision Internship Assignment**

## 1. Project Overview

This project focuses on developing a computer vision-based vehicle detection, classification, tracking, and analytics system using video input.

The system is designed to identify different vehicle types, track detected vehicles across video frames, calculate vehicle statistics, and display analytics through a dashboard.

The project includes a Python-based computer vision pipeline and an NVIDIA DeepStream integration designed for compatible NVIDIA GPU environments.

## 2. Project Objectives

- Detect vehicles from video input.
- Classify vehicles into different categories.
- Track vehicles across consecutive frames.
- Calculate unique vehicle counts.
- Generate vehicle analytics in JSON format.
- Display statistics using a Streamlit dashboard.
- Provide an NVIDIA DeepStream pipeline configuration.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| OpenCV | Video processing |
| YOLO / Ultralytics | Vehicle detection |
| NumPy | Numerical operations |
| Streamlit | Analytics dashboard |
| NVIDIA DeepStream | GPU-based video analytics integration |
| GStreamer | Multimedia pipeline |
| GitHub | Version control and project hosting |

## 4. System Architecture

```text
          Video Input
               |
               v
       Video Processing
               |
               v
       Vehicle Detection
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

The system is designed to detect and classify:

- Car
- Bus
- Truck
- Motorcycle

The Python detector uses COCO class IDs from a compatible YOLO model.

## 6. Project Structure

```text
CV_Intern_Assignment/
|
|-- config/
|   |-- deepstream_config.txt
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
|   |-- tracker.py
|   |-- analytics.py
|   |-- dashboard.py
|   |-- deepstream_pipeline.py
|   |-- run_deepstream.py
|   |-- utils.py
|
|-- models/
|-- data/
|-- tests/
|-- notebooks/
|-- requirements.txt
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

## 8. Model Setup

The Python detection module expects a compatible YOLO model at:

```text
models/yolov8n.pt
```

Place the model file in the `models` directory before running the Python detection pipeline.

For NVIDIA DeepStream, the inference configuration also requires compatible ONNX and TensorRT model files, labels, and an appropriate YOLO parser.

These model assets and parser must be prepared for the target DeepStream version.

## 9. Running the Application

### Python Vehicle Analytics Pipeline

```bash
python -m src.main
```

### Streamlit Dashboard

Open another terminal in the project directory and run:

```bash
streamlit run src/dashboard.py
```

The dashboard reads vehicle statistics from the generated JSON analytics file.

### NVIDIA DeepStream Application

On a compatible NVIDIA DeepStream environment:

```bash
python -m src.run_deepstream
```

DeepStream requires compatible NVIDIA hardware, drivers, SDK, GStreamer plugins, and model configuration.

## 10. Analytics Output

The system is designed to generate vehicle statistics in JSON format.

Example:

```json
{
    "total_vehicles": 25,
    "vehicle_counts": {
        "Car": 15,
        "Bus": 3,
        "Truck": 4,
        "Motorcycle": 3
    }
}
```

The values above are illustrative examples, not measured results.

## 11. Hardware Compatibility

The development environment used for this project includes Windows 11 and AMD Radeon integrated graphics.

The NVIDIA DeepStream implementation is provided as a target-environment integration. Actual DeepStream execution requires a compatible NVIDIA GPU environment.

DeepStream execution has not been verified on the AMD Radeon development laptop.

## 12. Development and Testing Status

| Component | Status |
|---|---|
| Project structure | Created |
| Python modules | Implemented |
| Vehicle detection module | Implemented; model setup pending |
| Vehicle tracking | Basic IoU tracker implemented |
| Analytics module | Implemented |
| Streamlit dashboard | Implemented; runtime validation pending |
| DeepStream pipeline | Initial implementation |
| DeepStream model integration | Pending compatible model/parser setup |
| End-to-end testing | Pending |
| Video demonstration | Pending |

**Note:** Components are documented according to their current implementation status. Successful end-to-end execution and performance results will only be reported after testing.

## 13. Future Enhancements

- Real-time camera stream support.
- Improved multi-object tracking.
- Vehicle counting by region and direction.
- Advanced traffic analytics.
- Optimized GPU inference.
- Dashboard charts and historical reports.
- Performance evaluation using FPS and detection accuracy.

## 14. Author

**Laxman Pawar**

B.Tech – Artificial Intelligence and Data Science

**Project:** Vehicle Detection and Real-Time Analytics System

**Organization:** Elansol Technologies

**Purpose:** Computer Vision Internship Assignment
