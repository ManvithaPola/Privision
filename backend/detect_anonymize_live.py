# detect_anonymize_live.py
import cv2
from detect_anonymize_image import (
    anonymize_blur,
    anonymize_pixelate,
    anonymize_blackbox,
    face_cascade,
    plate_cascade,
    model,
)

def gen_frames(mode="blur"):
    """
    Generator function for Flask live feed.
    Yields anonymized frames as JPEG bytes.
    """
    cap = cv2.VideoCapture(0)  # 0 = default webcam
    if not cap.isOpened():
        raise RuntimeError("Cannot open webcam")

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
                        w, h = x2 - x1, y2 - y1
                        if mode == "blur":
                            output = anonymize_blur(output, x1, y1, w, h)
                        elif mode == "pixel":
                            output = anonymize_pixelate(output, x1, y1, w, h)
                        elif mode == "black":
                            output = anonymize_blackbox(output, x1, y1, w, h)

            # --- Faces ---
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            for x, y, w, h in faces:
                if mode == "blur":
                    output = anonymize_blur(output, x, y, w, h)
                elif mode == "pixel":
                    output = anonymize_pixelate(output, x, y, w, h)
                elif mode == "black":
                    output = anonymize_blackbox(output, x, y, w, h)

            # --- Number plates ---
            plates = plate_cascade.detectMultiScale(gray, 1.1, 4)
            for x, y, w, h in plates:
                if mode == "blur":
                    output = anonymize_blur(output, x, y, w, h)
                elif mode == "pixel":
                    output = anonymize_pixelate(output, x, y, w, h)
                elif mode == "black":
                    output = anonymize_blackbox(output, x, y, w, h)

            # Convert back to BGR for OpenCV
            output_bgr = cv2.cvtColor(output, cv2.COLOR_RGB2BGR)

            # Encode frame as JPEG
            ret, buffer = cv2.imencode(".jpg", output_bgr)
            if not ret:
                continue
            frame_bytes = buffer.tobytes()

            # Yield frame for Flask streaming
            yield (b"--frame\r\n"
                   b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n")

    except Exception as e:
        print("Error in live feed:", str(e))

    finally:
        cap.release()
