# """
# Single Image Anonymization Script
# Supports: Face + Vehicle + Number Plate anonymization
# Modes: blur, pixel, black box
# """

# import cv2
# import numpy as np
# from ultralytics import YOLO
# import os

# # --------------------------
# # Paths & Models
# # --------------------------
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# face_xml = os.path.join(BASE_DIR, "models", "haarcascade_frontalface_default.xml")
# plate_xml = os.path.join(BASE_DIR, "models", "haarcascade_russian_plate_number.xml")

# face_cascade = cv2.CascadeClassifier(face_xml)
# plate_cascade = cv2.CascadeClassifier(plate_xml)

# model = YOLO(os.path.join(BASE_DIR, "yolov8n.pt"))

# # --------------------------
# # Anonymization functions
# # --------------------------
# def anonymize_blur(image, x, y, w, h):
#     if w <= 0 or h <= 0:
#         return image
#     roi = image[y:y+h, x:x+w]
#     roi = cv2.GaussianBlur(roi, (51,51), 30)
#     image[y:y+h, x:x+w] = roi
#     return image

# def anonymize_pixelate(image, x, y, w, h, blocks=10):
#     if w <= 0 or h <= 0:
#         return image
#     roi = image[y:y+h, x:x+w]
#     h_roi, w_roi = roi.shape[:2]
#     x_steps = np.linspace(0, w_roi, blocks+1, dtype=int)
#     y_steps = np.linspace(0, h_roi, blocks+1, dtype=int)
#     for i in range(1, len(y_steps)):
#         for j in range(1, len(x_steps)):
#             startX, startY = x_steps[j-1], y_steps[i-1]
#             endX, endY = x_steps[j], y_steps[i]
#             roi[startY:endY, startX:endX] = np.mean(roi[startY:endY, startX:endX], axis=(0,1), dtype=int)
#     image[y:y+h, x:x+w] = roi
#     return image

# def anonymize_blackbox(image, x, y, w, h):
#     if w <= 0 or h <= 0:
#         return image
#     cv2.rectangle(image, (x,y), (x+w, y+h), (0,0,0), -1)
#     return image

# # --------------------------
# # Image processing function
# # --------------------------
# def process_image(img_path, mode="blur", save_path=None, pixel_blocks=10):
#     """
#     Processes a single image and returns status + message.
#     """
#     try:
#         img = cv2.imread(img_path)
#         if img is None:
#             return False, f"Failed to read {img_path}"

#         img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#         output = img.copy()

#         # Detect vehicles with YOLO
#         results = model(img)
#         for r in results:
#             for box in r.boxes:
#                 cls = int(box.cls[0])
#                 label = model.names[cls]
#                 if label in ["car","truck","bus","motorbike"]:
#                     x1, y1, x2, y2 = map(int, box.xyxy[0])
#                     w, h = x2-x1, y2-y1
#                     if mode=="blur": output = anonymize_blur(output, x1, y1, w, h)
#                     elif mode=="pixel": output = anonymize_pixelate(output, x1, y1, w, h, blocks=pixel_blocks)
#                     elif mode=="black": output = anonymize_blackbox(output, x1, y1, w, h)

#         # Detect faces
#         if face_cascade.empty():
#             return False, "Face cascade failed to load!"
#         gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
#         faces = face_cascade.detectMultiScale(gray,1.1,4)
#         for (x,y,w,h) in faces:
#             if mode=="blur": output = anonymize_blur(output,x,y,w,h)
#             elif mode=="pixel": output = anonymize_pixelate(output,x,y,w,h, blocks=pixel_blocks)
#             elif mode=="black": output = anonymize_blackbox(output,x,y,w,h)

#         # Detect number plates
#         if plate_cascade.empty():
#             return False, "License plate cascade failed to load!"
#         plates = plate_cascade.detectMultiScale(gray,1.1,4)
#         for (x,y,w,h) in plates:
#             if mode=="blur": output = anonymize_blur(output,x,y,w,h)
#             elif mode=="pixel": output = anonymize_pixelate(output,x,y,w,h, blocks=pixel_blocks)
#             elif mode=="black": output = anonymize_blackbox(output,x,y,w,h)

#         # Save if path provided
#         if save_path:
#             os.makedirs(os.path.dirname(save_path), exist_ok=True)
#             cv2.imwrite(save_path, cv2.cvtColor(output, cv2.COLOR_RGB2BGR))

#         return True, "Image processed successfully!"

#     except Exception as e:
#         return False, f"Error processing image: {str(e)}"


# # --------------------------
# # Example usage
# # --------------------------
# if __name__ == "__main__":
#     success, msg = process_image(os.path.join(BASE_DIR,"../images/sample_car.png"),
#                                  mode="blur",
#                                  save_path=os.path.join(BASE_DIR,"../images/anonymized_car.png"))
#     print(success, msg)

import cv2, os, numpy as np
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
face_cascade = cv2.CascadeClassifier(os.path.join(BASE_DIR,"models","haarcascade_frontalface_default.xml"))
plate_cascade = cv2.CascadeClassifier(os.path.join(BASE_DIR,"models","haarcascade_russian_plate_number.xml"))
model = YOLO(os.path.join(BASE_DIR,"models","yolov8n.pt"))

def anonymize_blur(img,x,y,w,h):
    if w<=0 or h<=0: return img
    roi=img[y:y+h,x:x+w]; roi=cv2.GaussianBlur(roi,(51,51),30); img[y:y+h,x:x+w]=roi
    return img

def anonymize_pixelate(img,x,y,w,h,blocks=10):
    if w<=0 or h<=0: return img
    roi=img[y:y+h,x:x+w]; h_roi,w_roi=roi.shape[:2]
    x_steps=np.linspace(0,w_roi,blocks+1,dtype=int)
    y_steps=np.linspace(0,h_roi,blocks+1,dtype=int)
    for i in range(1,len(y_steps)):
        for j in range(1,len(x_steps)):
            sx,sy=x_steps[j-1],y_steps[i-1]; ex,ey=x_steps[j],y_steps[i]
            roi[sy:ey,sx:ex]=np.mean(roi[sy:ey,sx:ex],axis=(0,1),dtype=int)
    img[y:y+h,x:x+w]=roi; return img

def anonymize_blackbox(img,x,y,w,h):
    if w<=0 or h<=0: return img
    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,0),-1); return img

def process_image(img_path, mode="blur", save_path=None, pixel_blocks=10):
    try:
        img=cv2.imread(img_path)
        if img is None: return False,f"Failed to read {img_path}"
        img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        output=img.copy()
        # Vehicles
        results=model(img)
        for r in results:
            for box in r.boxes:
                cls=int(box.cls[0]); label=model.names[cls]
                if label in ["car","truck","bus","motorbike"]:
                    x1,y1,x2,y2=map(int,box.xyxy[0]); w,h=x2-x1,y2-y1
                    if mode=="blur": output=anonymize_blur(output,x1,y1,w,h)
                    elif mode=="pixel": output=anonymize_pixelate(output,x1,y1,w,h,blocks=pixel_blocks)
                    elif mode=="black": output=anonymize_blackbox(output,x1,y1,w,h)
        # Faces
        gray=cv2.cvtColor(img,cv2.COLOR_RGB2GRAY)
        if face_cascade.empty(): return False,"Face cascade failed to load!"
        faces=face_cascade.detectMultiScale(gray,1.1,4)
        for x,y,w,h in faces:
            if mode=="blur": output=anonymize_blur(output,x,y,w,h)
            elif mode=="pixel": output=anonymize_pixelate(output,x,y,w,h,blocks=pixel_blocks)
            elif mode=="black": output=anonymize_blackbox(output,x,y,w,h)
        # Plates
        if plate_cascade.empty(): return False,"Plate cascade failed to load!"
        plates=plate_cascade.detectMultiScale(gray,1.1,4)
        for x,y,w,h in plates:
            if mode=="blur": output=anonymize_blur(output,x,y,w,h)
            elif mode=="pixel": output=anonymize_pixelate(output,x,y,w,h,blocks=pixel_blocks)
            elif mode=="black": output=anonymize_blackbox(output,x,y,w,h)
        if save_path:
            os.makedirs(os.path.dirname(save_path),exist_ok=True)
            cv2.imwrite(save_path,cv2.cvtColor(output,cv2.COLOR_RGB2BGR))
        return True,"Image processed successfully!"
    except Exception as e:
        return False,f"Error: {str(e)}"
