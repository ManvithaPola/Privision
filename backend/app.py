
# from flask import Flask, render_template, request, redirect, url_for, Response
# import os
# from werkzeug.utils import secure_filename
# from detect_anonymize_image import process_image
# from detect_anonymize_video import process_video, process_frame
# import cv2

# app = Flask(__name__, static_folder='../static', template_folder='templates')
# UPLOAD_FOLDER = os.path.join(os.getcwd(), "static/uploads")
# OUTPUT_FOLDER = os.path.join(os.getcwd(), "static/output")

# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ALLOWED_IMAGE = {'png','jpg','jpeg'}
# ALLOWED_VIDEO = {'mp4','avi','mov'}

# camera = None

# # -----------------------
# # Home route
# # -----------------------
# @app.route("/", methods=["GET","POST"])
# def index():
#     if request.method == "POST":
#         file = request.files.get("file")
#         mode = request.form.get("mode", "blur")
#         if not file:
#             return render_template("index.html", message="No file selected")
#         filename = secure_filename(file.filename)
#         ext = filename.split('.')[-1].lower()
#         input_path = os.path.join(UPLOAD_FOLDER, filename)
#         file.save(input_path)

#         # Image
#         if ext in ALLOWED_IMAGE:
#             output_path = os.path.join(OUTPUT_FOLDER, filename)
#             success, msg = process_image(input_path, mode=mode, save_path=output_path)
#             return render_template("result.html",
#                                    success=success,
#                                    message=msg,
#                                    original_filename=filename,
#                                    anonymized_filename=filename)

#         # Video
#         elif ext in ALLOWED_VIDEO:
#             output_path = os.path.join(OUTPUT_FOLDER, filename)
#             success, msg = process_video(video_path=input_path, mode=mode, save_path=output_path)
#             return render_template("result.html",
#                                    success=success,
#                                    message=msg,
#                                    original_filename=filename,
#                                    anonymized_filename=filename)
#         else:
#             return render_template("index.html", message="Unsupported file type")

#     return render_template("index.html")

# # -----------------------
# # Live webcam anonymization stream
# # -----------------------
# def gen_frames(mode="blur"):
#     global camera
#     if camera is None:
#         camera = cv2.VideoCapture(0)
#     while True:
#         success, frame = camera.read()
#         if not success:
#             break
#         else:
#             frame = process_frame(frame, mode=mode)
#             ret, buffer = cv2.imencode('.jpg', frame)
#             frame_bytes = buffer.tobytes()
#             yield (b'--frame\r\n'
#                    b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

# @app.route("/live")
# def live_feed():
#     mode = "blur"
#     return Response(gen_frames(mode=mode),
#                     mimetype='multipart/x-mixed-replace; boundary=frame')

# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, render_template, request, redirect, url_for
# from flask import Response
# import os
# from detect_anonymize_image import process_image
# from detect_anonymize_video import process_video

# app = Flask(__name__, static_folder='../static', template_folder='templates')

# # Ensure directories exist
# UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "uploads")
# OUTPUT_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "output")
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# # ---------------- Live webcam ----------------
# import cv2
# camera = cv2.VideoCapture(0)
# camera_active = False

# def gen_frames():
#     global camera_active
#     while camera_active:
#         success, frame = camera.read()
#         if not success:
#             break
#         else:
#             ret, buffer = cv2.imencode('.jpg', frame)
#             frame_bytes = buffer.tobytes()
#             yield (b'--frame\r\n'
#                    b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
#     camera.release()

# @app.route('/live')
# def live_feed():
#     global camera_active
#     camera_active = True
#     return Response(gen_frames(),
#                     mimetype='multipart/x-mixed-replace; boundary=frame')

# @app.route('/stop_live')
# def stop_live():
#     global camera_active
#     camera_active = False
#     return 'Live feed stopped!'

# # ---------------- Main upload ----------------
# @app.route('/', methods=['GET','POST'])
# def index():
#     if request.method == 'POST':
#         if 'file' not in request.files:
#             return render_template('index.html', message="No file selected")
#         file = request.files['file']
#         if file.filename == '':
#             return render_template('index.html', message="No file selected")
        
#         # Save uploaded file
#         input_path = os.path.join(UPLOAD_FOLDER, file.filename)
#         try:
#             file.save(input_path)
#         except Exception as e:
#             return render_template('index.html', message=f"Failed to save file: {str(e)}")
        
#         ext = file.filename.split('.')[-1].lower()
#         output_filename = f"anon_{file.filename}"
#         output_path = os.path.join(OUTPUT_FOLDER, output_filename)

#         # Process based on type
#         if ext in ['jpg','jpeg','png']:
#             success, msg = process_image(input_path, mode="blur", save_path=output_path)
#         elif ext in ['mp4','avi','mov']:
#             success, msg = process_video(input_path, mode="blur", save_path=output_path)
#         else:
#             return render_template('index.html', message="Unsupported file type")

#         return render_template('result.html',
#                                success=success,
#                                message=msg,
#                                original_filename=file.filename,
#                                anonymized_filename=output_filename)

#     return render_template('index.html')

# if __name__ == "__main__":
#     app.run(debug=True)


from flask import Flask, render_template, request, redirect, url_for, Response
import os
from detect_anonymize_image import process_image
from detect_anonymize_video import process_video
from detect_anonymize_live import gen_frames

app = Flask(__name__, static_folder='../static', template_folder='templates')
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'static', 'uploads')
OUTPUT_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'static', 'output')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        mode = request.form.get("mode", "blur")
        file = request.files.get("file")
        if not file:
            return render_template("index.html", message="No file selected!")

        filename = file.filename
        input_path = os.path.join(UPLOAD_FOLDER, filename)
        output_path = os.path.join(OUTPUT_FOLDER, filename)

        # Save uploaded file
        file.save(input_path)

        ext = filename.split('.')[-1].lower()
        if ext in ["jpg", "jpeg", "png"]:
            success, message = process_image(input_path, mode=mode, save_path=output_path)
        elif ext in ["mp4", "avi", "mov"]:
            success, message = process_video(video_path=input_path, mode=mode, save_path=output_path)
        else:
            return render_template("index.html", message="Unsupported file format!")

        return render_template("result.html",
                               success=success,
                               message=message,
                               original_filename=filename,
                               anonymized_filename=filename)
    return render_template("index.html")

@app.route("/live")
def live_feed():
    global camera_active
    camera_active = True
    mode = request.args.get("mode", "blur")  # default = blur
    return Response(gen_frames(mode=mode),
                    mimetype="multipart/x-mixed-replace; boundary=frame")
if __name__ == "__main__":
    app.run(debug=True)
