import os

def fuse_txt_in_subfolders(input_folder):
    # List all items in the input folder
    for subfolder in os.listdir(input_folder):
        subfolder_path = os.path.join(input_folder, subfolder)
        if os.path.isdir(subfolder_path):
            fused_filename = f"{subfolder}.txt"
            fused_filepath = os.path.join(subfolder_path, fused_filename)
            txt_contents = []
            # List all .txt files in the subfolder, except the fused file
            for file in os.listdir(subfolder_path):
                file_path = os.path.join(subfolder_path, file)
                if (
                    file.endswith('.txt') and
                    file != fused_filename and
                    os.path.isfile(file_path)
                ):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        txt_contents.append(f.read())
            # Write the fused content if there is any .txt file
            if txt_contents:
                with open(fused_filepath, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(txt_contents))

if __name__ == "__main__":
    fuse_txt_in_subfolders("./images")