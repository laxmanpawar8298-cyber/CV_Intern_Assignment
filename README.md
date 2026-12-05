# Vehicle Detection and Real-Time Analytics System

**Elansol Technologies – Vision Engineering Internship Assignment**

## 1. Project Overview

The Vehicle Detection and Real-Time Analytics System is a computer vision project designed to detect, classify, track, and analyze vehicles from video streams.

The system focuses on four vehicle categories:

- Cars
- Buses
- Trucks
- Motorcycles

The project includes an OpenCV and YOLO-based processing pipeline, a vehicle tracking module, an analytics module, a Streamlit dashboard, and a separate NVIDIA DeepStream pipeline implementation.

## 2. Project Objectives

- Detect vehicles from video input.
- Classify vehicles into different categories.
- Track vehicles across consecutive frames.
- Generate vehicle count statistics.
- Store analytics in JSON format.
- Display vehicle statistics through a dashboard.
- Provide an NVIDIA DeepStream pipeline for NVIDIA GPU environments.

## 3. System Architecture

```text
             VIDEO INPUT
                  |
                  v
           VIDEO PROCESSOR
                  |
                  v
          VEHICLE DETECTION
             (YOLO Model)
                  |
                  v
            VEHICLE TRACKER
                  |
                  v
          VEHICLE ANALYTICS
                  |
                  v
          JSON DATA STORAGE
                  |
                  v
          STREAMLIT DASHBOARD
```

### NVIDIA DeepStream Architecture

```text
          VIDEO SOURCE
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
           VIDEO OUTPUT
```

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| OpenCV | Video processing |
| YOLO / Ultralytics | Vehicle detection |
| NVIDIA DeepStream | GPU-accelerated video analytics |
| GStreamer | Multimedia pipeline |
| PyDS | DeepStream metadata handling |
| Streamlit | Analytics dashboard |
| JSON | Analytics data storage |

## 5. Project Structure

```text
CV_Intern_Assignment/
│
├── config/
│   ├── deepstream_config.txt
│   ├── config_infer_primary.txt
│   └── tracker_config.yml
│
├── data/
│   ├── input/
│   └── output/
│
├── models/
│   └── Model files
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── utils.py
│   ├── main.py
│   ├── pipeline.py
│   ├── video_processor.py
│   ├── vehicle_detection.py
│   ├── tracker.py
│   ├── analytics.py
│   ├── dashboard.py
│   ├── deepstream_pipeline.py
│   └── run_deepstream.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Installation

### Prerequisites

- Python 3.10 or later
- pip
- A compatible YOLO model for the OpenCV pipeline
- NVIDIA GPU and compatible NVIDIA DeepStream environment for DeepStream execution

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Model Setup

For the OpenCV pipeline, place the compatible YOLO model file here:

```text
models/yolov8n.pt
```

For the DeepStream pipeline, provide the compatible ONNX model, generated engine file, labels, and any required custom YOLO parser.

## 7. Execution

### OpenCV and YOLO Pipeline

Place the input video at:

```text
data/input/sample.mp4
```

Run:

```bash
python -m src.main
```

### Streamlit Dashboard

Run:

```bash
streamlit run src/dashboard.py
```

The dashboard reads vehicle statistics from:

```text
data/output/vehicle_analytics.json
```

### NVIDIA DeepStream Pipeline

Run in a compatible NVIDIA DeepStream environment:

```bash
python -m src.run_deepstream
```

Update the model, tracker library, and configuration paths according to the installed DeepStream version.

## 8. Analytics

The analytics module maintains:

- Total detected vehicle count
- Car count
- Bus count
- Truck count
- Motorcycle count

Analytics are stored in JSON format.

Example:

```json
{
    "total_vehicles": 10,
    "vehicle_counts": {
        "Car": 5,
        "Bus": 2,
        "Truck": 2,
        "Motorcycle": 1
    }
}
```

Counts are based on unique track IDs maintained by the tracker.

## 9. Dashboard Features

- Total vehicle count
- Category-wise vehicle statistics
- Bar chart visualization
- Automatic JSON data refresh
- Vehicle analytics display

## 10. Hardware and Compatibility

The OpenCV and YOLO pipeline is intended for compatible Python environments and can use CPU inference where supported.

The NVIDIA DeepStream pipeline requires a compatible NVIDIA GPU, NVIDIA drivers, CUDA, TensorRT, DeepStream SDK, GStreamer, and PyDS.

The DeepStream implementation has not been validated on the AMD Radeon development laptop. NVIDIA environment execution and model compatibility testing remain necessary.

## 11. Current Implementation Status

| Component | Status |
|---|---|
| Project configuration | Implemented |
| Video processing module | Implemented |
| YOLO detection module | Implemented; model setup pending |
| Vehicle tracking module | Basic IoU tracker implemented |
| Analytics module | Implemented |
| JSON analytics storage | Implemented |
| Streamlit dashboard | Implemented; integration testing pending |
| DeepStream pipeline | Initial implementation |
| DeepStream model configuration | Compatibility validation pending |
| End-to-end testing | Pending |

## 12. Future Improvements

- Integrate a production-ready multi-object tracking algorithm.
- Improve vehicle counting using line-crossing detection.
- Add live camera and RTSP stream support.
- Improve dashboard visualizations.
- Validate and optimize NVIDIA DeepStream inference.
- Add performance monitoring and FPS analytics.

## 13. Conclusion

This project demonstrates an end-to-end computer vision architecture for vehicle detection, classification, tracking, and analytics.

It combines Python, OpenCV, YOLO, tracking logic, JSON-based analytics, Streamlit visualization, and an NVIDIA DeepStream implementation path.

The architecture is designed to support future real-time video analytics deployment in compatible hardware environments.

---

**Developed for:** Elansol Technologies  
**Assignment:** Vision Engineering Internship  
**Project:** Vehicle Detection and Real-Time Analytics System