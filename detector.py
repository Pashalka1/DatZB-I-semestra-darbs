from ultralytics import YOLO

model = YOLO("yolo11n.pt")
def detect_objects(image_path):
    results = model.predict(source=image_path, classes=[0], save=True)
    return results

