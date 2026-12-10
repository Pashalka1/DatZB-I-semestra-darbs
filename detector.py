from ultralytics import YOLO

class ImgDetector: 
    """A class for detecting objects in images using YOLO model."""
    def __init__(self, model_path = "yolo11x.pt", imgsz = 640):
        global model
        model = YOLO(model_path)
        self.imgsz = imgsz

    def detect_objects(self, image_path, **kwargs):
        params = {
            "save_txt": False,
            "save": True,
            "classes": [0],
            **kwargs, 
        }
        results = model.predict(source=image_path, **params, verbose=False)
        return results[0].boxes.xyxy, results[0].boxes.conf 

    


