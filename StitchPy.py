from pathlib import Path
import numpy as np
import cv2
from stitching import Stitcher

slozka = Path(".")
obrazky = list(slozka.glob("*.jpg"))
paths_str = [str(p) for p in obrazky]
print(paths_str)


stitcher = Stitcher()
settings = {"detector": "sift", "confidence_threshold": 0.2}
stitcher = Stitcher(**settings)



panorama = stitcher.stitch(paths_str)
cv2.imwrite("panorama.jpg", panorama)
print("hotovo")
