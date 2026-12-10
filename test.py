from detector import ImgDetector
from ultralytics import YOLO

detector = ImgDetector()
print(detector.detect_objects("photo_2026-12-10_17-59-06.jpg"))