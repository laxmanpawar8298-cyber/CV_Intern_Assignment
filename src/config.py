
"""
Central configuration for Vehicle Analytics Project.
"""

from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Project information
PROJECT_NAME = "Vehicle Detection and Analytics System"
COMPANY_NAME = "Elansol Technologies"

# Input video configuration
VIDEO_SOURCE = PROJECT_ROOT / "data" / "input" / "sample.mp4"

# Output directory
OUTPUT_DIR = PROJECT_ROOT / "data" / "output"

# Model configuration
MODEL_DIR = PROJECT_ROOT / "models"
MODEL_PATH = PROJECT_ROOT / "yolov8n.pt"

# DeepStream configuration
DEEPSTREAM_CONFIG = (
    PROJECT_ROOT / "config" / "deepstream_config.txt"
)

# Vehicle classes
VEHICLE_CLASSES = [
    "Car",
    "Bus",
    "Truck",
    "Motorcycle"
]

# Detection settings
CONFIDENCE_THRESHOLD = 0.5
IOU_THRESHOLD = 0.4

# Dashboard settings
DASHBOARD_TITLE = "Real-Time Vehicle Analytics Dashboard"
ANALYTICS_FILE = OUTPUT_DIR / "vehicle_analytics.json"
# NVIDIA DeepStream configuration

DEEPSTREAM_INFER_CONFIG = (
    PROJECT_ROOT / "config" / "config_infer_primary.txt"
)

DEEPSTREAM_TRACKER_CONFIG = (
    PROJECT_ROOT / "config" / "tracker_config.yml"
)

# Default Linux NVIDIA DeepStream installation path.
# Change this if DeepStream is installed elsewhere.
DEEPSTREAM_TRACKER_LIB = Path(
    "/opt/nvidia/deepstream/deepstream/lib/"
    "libnvds_nvmultiobjecttracker.so"
)