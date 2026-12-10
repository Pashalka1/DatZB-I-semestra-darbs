from ultralytics import YOLO

class ImgDetector: 
    """A class for detecting objects in images using YOLO model."""
    def __init__(self, model_path = "yolo11m.pt" , imgsz = 640):
        self.model = YOLO(model_path)
        self.imgsz = imgsz

    def detect_objects(self, image_path, **kwargs):
        params = {
            "save_txt": False,
            "save": False,
            "classes": [0],
            **kwargs, 
        }
        results = self.model.predict(source=image_path, **params, verbose=False)
        return results[0].boxes.xyxy, results[0].boxes.conf 

    


