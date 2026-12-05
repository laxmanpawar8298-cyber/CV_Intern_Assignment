
from ultralytics import YOLO

print("Loading YOLOv8 model...")

model = YOLO("yolov8n.pt")

print("YOLOv8 model loaded successfully!")
print("Vehicle classes:")
print("Car, Motorcycle, Bus, Truck")
