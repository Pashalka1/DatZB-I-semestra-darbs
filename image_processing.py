import numpy as np
from PIL import Image, ImageDraw


class Foto():
    def __init__(self, number):
        self.number = number
        self.path = f"Jaunpils/DJI_{number:04d}.JPG"

    def prepare(path, nx, ny, sx = 320, sy = 320, overlap = 0.4):
        with Image.open(path) as img:
            img.convert("RGB")
            print(img.size)
            x1 = sx * nx * (1 - overlap)
            x2 = x1 + sx
            y1 = sy * ny * (1 - overlap)
            y2 = y1 + sy
            crop = img.crop((x1, y1, x2, y2))
            crop.save("crop.JPG")
            return crop
        
    def process(self):
        1=1
        #zhenia funkcija


        self.box = []
        self.confidence = 0

img1 = Foto(190)
print(img1.path)