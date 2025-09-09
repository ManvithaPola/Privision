# Privision – AI-Powered Privacy Protection System

## 📌 Introduction
In today’s world of rapid digital sharing, personal data and identities are at greater risk than ever before. With millions of photos and videos being uploaded to social platforms daily, ensuring privacy while maintaining usability has become crucial.  
**Privision** is an AI-powered web application that detects and anonymizes sensitive elements like **faces, license plates, and vehicles** in images and videos. It also supports **live webcam anonymization**, making it suitable for real-time use cases like surveillance, public monitoring, and research datasets.

---

## ❓ Problem Statement
With the rise of **AI, surveillance systems, and social media**, private data leakage has become a growing concern. Images and videos shared online may contain personally identifiable information (PII) that can compromise safety and privacy.  
There is a pressing need for an **automated, reliable, and customizable tool** that anonymizes sensitive data without manual editing.

---

## 📝 Abstract
Privision is built to **strike a balance between privacy and usability**.  
By leveraging **YOLO object detection and Haar cascades**, Privision identifies sensitive regions such as faces, number plates, and vehicles. These regions can then be anonymized using three modes:
- **Blur**
- **Pixelation**
- **Blackbox**

The system supports:
- Uploading **images and videos** for offline processing.
- A **real-time live webcam feed** with anonymization applied instantly.
- A **modern web interface** built with Flask and styled using TailwindCSS.

---

## 🚀 Features
- ✅ **Image Upload Anonymization** – Detect and anonymize sensitive regions in images.  
- ✅ **Video Upload Anonymization** – Process videos frame-by-frame with chosen anonymization mode.  
- ✅ **Live Webcam Anonymization** – Stream and anonymize data in real-time directly from the webcam.  
- ✅ **Multiple Modes** – Choose between Blur, Pixelation, or Blackbox for anonymization.  
- ✅ **Futuristic UI** – Sleek, professional interface with white backgrounds and a purple primary theme.  
- ✅ **Fast Processing** – Optimized with OpenCV and YOLOv8 for high-speed detection.  
- ✅ **Cross-Platform** – Runs on any system with Python and Flask.  

---

## 📸 Screenshots

![Home Page](s1.png)
![Image Result](s2.png)
![Video Result](s3.png)
![Live Feed](s4.png)
![Live Feed](s5.png)
![Live Feed](s6.png)

---

## 🛠 Approach
1. **Detection**
   - YOLOv8 is used to detect vehicles.
   - Haar cascades are used for face and number plate detection.
2. **Anonymization**
   - Depending on the chosen mode:
     - Blur → Gaussian blur applied on detected regions.
     - Pixelate → Downsampling and upscaling to pixelize regions.
     - Blackbox → Replace with a solid black rectangle.
3. **Integration**
   - Flask backend handles uploads, live feed streaming, and processing.
   - Frontend (HTML + TailwindCSS + JS) provides a professional and interactive interface.
4. **Streaming**
   - For live webcam anonymization, frames are processed on-the-fly and streamed using Flask’s `Response` generator.

---

## 🖥 Tech Stack
- **Frontend**
  - HTML5, CSS3 (TailwindCSS), JavaScript
- **Backend**
  - Python, Flask
- **Computer Vision**
  - OpenCV
  - Haar Cascade Classifiers
  - YOLOv8 (Ultralytics)
- **Other Tools**
  - NumPy
  - Jinja2 Templates

---

## 📂 Cloning and Running the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/privision.git
cd privision
```
### 2️⃣ Create and activate a virtual environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate
```
### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```
### 4️⃣ Run the application
```bash
python app.py
```
### 5️⃣ Open in browser
Visit: http://127.0.0.1:5000/

---


### 🔮 Future Enhancements
- 🌐 Cloud Deployment – Host on Render/Heroku/AWS for public access.
- 🤖 More Detection Categories – Extend to detect pets, humans, and sensitive documents.
- 🎨 Custom Anonymization Styles – Mosaic, cartoonify, gradient overlays.
- 📊 Analytics Dashboard – Show processing statistics (time, detections, FPS).
- 🔒 User Authentication – Role-based access for admins, researchers, and general users.
- 📱 Mobile-Friendly Version – Responsive UI and possible PWA support.
- 🧠 Edge AI Support – Run models directly on low-power devices (Jetson Nano, Raspberry Pi).