# Extraction of Ancient Texts

This project provides an automated pipeline for extracting, transcribing, and analyzing text from old, barely legible French documents. It combines image processing techniques with state-of-the-art LLMs (Google Gemini and local models via LM Studio) to convert scanned images into structured textual summaries. Dataset is available in the file images.rar .

## Features

*   **Image Organization**: Automatically sorts and renames raw image files into dedicated subfolders.
*   **Preprocessing**:
    *   **Cropping**: Splits double-page scans into separate left and right page images.
    *   **Binarization**: Enhances contrast and readability of old documents using adaptive thresholding.
*   **Transcription**: Uses Google's Gemini Pro Vision model to accurately transcribe text from the processed images.
*   **Text Fusion**: Merges transcribed segments from multiple crops into a single coherent text file.
*   **Content Analysis**: Utilizes a local LLM (via LM Studio) to extract key information:
    *   Subject of the document
    *   People concerned
    *   Details

## Project Structure

*   `binarize.py`: Script to enhance image quality (grayscale, contrast, adaptive thresholding).
*   `crop_images.py`: Script to split images into left and right crops.
*   `different_folders.py`: Utility to move and rename images into `imgX` folders.
*   `fuse_txt.py`: Combines `.txt` files within image folders into a single file.
*   `gemini_api.ipynb`: Jupyter Notebook for running the transcription process using Google Gemini.
*   `lmstudio/`:
    *   `process_txt_folders.py`: Script to analyze fused text using a local LLM.
    *   `load_lmstudio.py`: Chat interface to test the local model.

## Usage

### 1. Setup and Organization
Ensure your raw images are ready. You can use `different_folders.py` to organize them into a structure like `images/img1/`, `images/img2/`, etc.
*Note: Check the `input_folder` and `output_folder` variables in the script before running.*

### 2. Image Preprocessing
*   **Cropping**: Run `crop_images.py` to generate `crop_left` and `crop_right` versions of your images.
*   **Binarization**: Use `binarize.py` if your documents need contrast enhancement before transcription.

### 3. Transcription (Google Gemini)
1.  Open `gemini_api.ipynb`.
2.  Insert your Google API Key in the `GOOGLE_API_KEY` variable.
3.  Run the notebook cells. The script iterates through your image folders, sends images to the Gemini model, and saves the transcribed text as `.txt` files alongside the images.

### 4. Text Fusion
Run `fuse_txt.py` to combine the transcribed text files (e.g., left and right pages) into a single text file for each document folder.

### 5. Analysis (Local LLM)
1.  Start **LM Studio** and load your preferred model (e.g., `gemma-3-12b-it`).
2.  Start the Local Inference Server in LM Studio.
3.  Run the analysis script:
    ```bash
    python lmstudio/process_txt_folders.py
    ```
    This will generate a summary for each document in the `output/` folder, formatted with Subject, People, and Details.

## Configuration
Most scripts have configuration variables (like folder paths or model names) at the bottom in the `if __name__ == "__main__":` block or at the top of the file. Adjust these paths to match your local directory structure.
