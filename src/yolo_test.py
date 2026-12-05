"""Check that the Ultralytics YOLOv8n model loads correctly."""

from ultralytics import YOLO


def main():
    print("Loading YOLOv8 model...")
    model = YOLO("yolov8n.pt")
    print("YOLOv8 model loaded successfully.")
    print("COCO vehicle classes: car, motorcycle, bus, truck")


if __name__ == "__main__":
    main()
