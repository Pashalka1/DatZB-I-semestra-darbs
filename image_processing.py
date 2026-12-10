import numpy as np
from PIL import Image, ImageDraw


class Foto():
    def __init__(self, number):
        self.number = number
        self.path = f"Jaunpils/DJI_{number:04d}.JPG"
        self.boxes = np.array()

    def prepare(self, nx, ny, sx = 320, sy = 320, overlap = 0.4):
        with Image.open(self.path) as img:
            img.convert("RGB")
            print(img.size)
            x1 = sx * nx * (1 - overlap)
            x2 = x1 + sx
            y1 = sy * ny * (1 - overlap)
            y2 = y1 + sy
            crop = img.crop((x1, y1, x2, y2))
            return crop, [x1, y1]
        
    def process(self, nx, ny):
        crop, [x1, y1] = self.prepare(nx, ny)
        1=1
        #zhenia funkcija


        box = []
        self.confidence = 0
        box = box + np.tile([x1, y1], (len(box), 2))
        np.vstack(self.boxes, box)
    #def 

img1 = Foto(190)
print(img1.path)