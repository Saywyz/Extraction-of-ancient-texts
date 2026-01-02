import os
from PIL import Image

def crop_and_save(image_path):
    try:
        img = Image.open(image_path)
        width, height = img.size
        mid = width // 2

        # Make left crop 5% wider
        left_crop_width = min(int(mid * 1.05), width)
        left_crop = img.crop((0, 0, left_crop_width, height))
        right_crop = img.crop((mid, 0, width, height))

        dir_name, file_name = os.path.split(image_path)
        name, ext = os.path.splitext(file_name)

        left_path = os.path.join(dir_name, f"crop_left_{name}{ext}")
        right_path = os.path.join(dir_name, f"crop_right_{name}{ext}")

        left_crop.save(left_path)
        right_crop.save(right_path)
    except Exception as e:
        print(f"Error processing {image_path}: {e}")

def process_images(root_path):
    image_exts = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif')
    for dirpath, _, filenames in os.walk(root_path):
        for filename in filenames:
            if filename.lower().endswith(image_exts):
                image_path = os.path.join(dirpath, filename)
                crop_and_save(image_path)

if __name__ == "__main__":
    folder_path = "./images2"
    process_images(folder_path)