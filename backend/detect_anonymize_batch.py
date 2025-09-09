import os, cv2
from glob import glob
from detect_anonymize_image import process_image

def process_batch(input_folder, output_folder, mode="blur"):
    """
    Processes all images in a folder and saves anonymized versions.
    Returns: success (bool), message (str)
    """
    try:
        os.makedirs(output_folder, exist_ok=True)
        img_files = glob(os.path.join(input_folder, "*.*"))
        if not img_files:
            return False, "No images found in folder."
        for img_path in img_files:
            base_name = os.path.basename(img_path)
            out_path = os.path.join(output_folder, base_name)
            success, msg = process_image(img_path, mode=mode, save_path=out_path)
            if not success:
                print(f"Failed: {img_path} -> {msg}")
        return True, f"Processed {len(img_files)} images."
    except Exception as e:
        return False, f"Error in batch processing: {str(e)}"
