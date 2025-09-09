
import cv2
import numpy as np
from detect_anonymize_image import anonymize_blur, anonymize_pixelate, anonymize_blackbox, face_cascade, plate_cascade, model

def process_video(video_path, mode="blur", save_path=None):
    """
    Processes uploaded video with a popup preview. 
    Saves anonymized video to save_path if provided.
    
    Returns: (success, message)
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return False, "Cannot open video file"

    # Video writer if save_path is provided
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = None
    if save_path:
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = int(cap.get(cv2.CAP_PROP_FPS)) or 30
        out = cv2.VideoWriter(save_path, fourcc, fps, (w, h))

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            output = img.copy()

            # --- Vehicles ---
            results = model(img)
            for r in results:
                for box in r.boxes:
                    cls = int(box.cls[0])
                    label = model.names[cls]
                    if label in ["car", "truck", "bus", "motorbike"]:
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        w_box, h_box = x2 - x1, y2 - y1
                        if mode == "blur":
                            output = anonymize_blur(output, x1, y1, w_box, h_box)
                        elif mode == "pixel":
                            output = anonymize_pixelate(output, x1, y1, w_box, h_box)
                        elif mode == "black":
                            output = anonymize_blackbox(output, x1, y1, w_box, h_box)

            # --- Faces ---
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            for x, y, w_box, h_box in faces:
                if mode == "blur":
                    output = anonymize_blur(output, x, y, w_box, h_box)
                elif mode == "pixel":
                    output = anonymize_pixelate(output, x, y, w_box, h_box)
                elif mode == "black":
                    output = anonymize_blackbox(output, x, y, w_box, h_box)

            # --- License Plates ---
            plates = plate_cascade.detectMultiScale(gray, 1.1, 4)
            for x, y, w_box, h_box in plates:
                if mode == "blur":
                    output = anonymize_blur(output, x, y, w_box, h_box)
                elif mode == "pixel":
                    output = anonymize_pixelate(output, x, y, w_box, h_box)
                elif mode == "black":
                    output = anonymize_blackbox(output, x, y, w_box, h_box)

            # Convert back to BGR for writing/display
            output_bgr = cv2.cvtColor(output, cv2.COLOR_RGB2BGR)

            # --- Popup Preview ---
            cv2.imshow("Preview - Press Q to stop", output_bgr)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

            # Write frame if saving
            if out:
                out.write(output_bgr)

        cap.release()
        if out:
            out.release()
        cv2.destroyAllWindows()
        return True, "Video processed successfully!"

    except Exception as e:
        cap.release()
        if out:
            out.release()
        cv2.destroyAllWindows()
        return False, f"Error: {str(e)}"



