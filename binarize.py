import os
from PIL import Image, ImageEnhance
import cv2
import numpy as np

input_folder = "./input"
output_folder = "./output"
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff')):
        image_path = os.path.join(input_folder, filename)
        img = Image.open(image_path).convert("L")  # Grayscale

        # Enhance contrast (try 2.0 or 2.5)
        enhancer = ImageEnhance.Contrast(img)
        img_enhanced = enhancer.enhance(2.5)

        # Convert to numpy array for OpenCV
        img_np = np.array(img_enhanced)

        # Denoise (median blur)
        img_np = cv2.medianBlur(img_np, 3)

        # Adaptive thresholding (try blockSize=21, C=10)
        binarized_np = cv2.adaptiveThreshold(
            img_np, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY, 21, 10
        )

        # Convert back to PIL Image and save
        binarized = Image.fromarray(binarized_np)
        output_path = os.path.join(output_folder, filename)
        binarized.save(output_path)