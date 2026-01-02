import os
import shutil

def move_and_rename_images(input_folder, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp')
    img_count = 1

    for root, _, files in os.walk(input_folder):
        for file in files:
            if file.lower().endswith(image_extensions):
                src_path = os.path.join(root, file)
                folder_name = f"img{img_count}"
                folder_path = os.path.join(output_folder, folder_name)
                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)
                new_name = f"img{img_count}{os.path.splitext(file)[1]}"
                dst_path = os.path.join(folder_path, new_name)
                shutil.copy2(src_path, dst_path)
                img_count += 1

if __name__ == "__main__":
    input_folder = "./1913"
    output_folder = "./images2"
    move_and_rename_images(input_folder, output_folder)
    print("Images have been copied and renamed.")
