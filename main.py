"""Write the 3 December 2026 world-news summary image to /output/entry.png.

Deterministic, no network: copies the bundled image (image.png) verbatim.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(HERE, "image.png"), "/output/entry.png")
