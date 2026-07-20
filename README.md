Your project structure is slightly different (`app.py`, `models/`, `output/`, notebook), so update your `README.md` like this:

```markdown
# 📷 Object Detection and Distance Estimation Using YOLOv8

## 📌 Project Overview

This project implements a real-time **Object Detection and Distance Estimation System** using **YOLOv8 and OpenCV**.

The application captures video from a webcam, detects multiple objects using a pretrained YOLOv8 deep learning model, draws bounding boxes around detected objects, and estimates the approximate distance of objects from the camera.

This project demonstrates the application of **Computer Vision, Deep Learning, and Image Processing** for real-world object detection tasks.

---

# 🎯 Objectives

- Detect objects from live webcam video.
- Perform real-time object recognition using YOLOv8.
- Estimate the approximate distance of detected objects.
- Display object labels and confidence scores.
- Save detected images.
- Generate detection reports.

---

# ✨ Features

✅ Real-time webcam object detection  
✅ YOLOv8 deep learning model integration  
✅ Multiple object recognition  
✅ Bounding box visualization  
✅ Confidence score calculation  
✅ Distance estimation using computer vision  
✅ Save detected output images  
✅ Generate CSV detection reports  

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| YOLOv8 | Object Detection Model |
| OpenCV | Image Processing and Webcam Handling |
| Ultralytics | YOLO Framework |
| NumPy | Numerical Computation |
| Pandas | Report Generation |

---

# 📂 Project Structure

```

Object-Detection-Distance-Estimator
│
├── app.py                         # Main application
├── utils.py                       # Utility functions
│
├── models/
│   └── yolov8n.pt                 # YOLOv8 pretrained model
│
├── output/
│   ├── images/                    # Saved detection images
│   └── reports/                   # Generated CSV reports
│
├── Object_Detection_Distance.ipynb # Jupyter Notebook implementation
│
├── requirements.txt               # Required Python packages
│
└── README.md                      # Project documentation

````

---

# ⚙️ Installation and Setup

## 1. Clone Repository

```bash
git clone <repository-url>
````

Navigate into the project directory:

```bash
cd Object-Detection-Distance-Estimator
```

---

## 2. Create Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

Install required libraries:

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Run the main application:

```bash
python app.py
```

After execution:

```
✅ Webcam Started

Press Q to Quit
Press S to Save Image
Press R to Export CSV Report
```

### Keyboard Controls

| Key | Action              |
| --- | ------------------- |
| Q   | Quit application    |
| S   | Save detected image |
| R   | Generate CSV report |

---

# 🧠 Working Process

The system works using the following pipeline:

```
Webcam Input
      |
      ↓
Capture Video Frame
      |
      ↓
YOLOv8 Object Detection
      |
      ↓
Bounding Box Extraction
      |
      ↓
Distance Calculation
      |
      ↓
Display Results
      |
      ↓
Save Images and Reports
```

---

# 🤖 YOLOv8 Object Detection

YOLO (You Only Look Once) is a real-time object detection algorithm.

The pretrained YOLOv8 model identifies objects from the COCO dataset, including:

* Person
* Car
* Bicycle
* Mobile Phone
* Laptop
* Bottle
* Chair
* Many other objects

---

# 📏 Distance Estimation

The approximate distance is calculated using the pinhole camera model:

```
Distance = (Known Width × Focal Length) / Object Width in Pixels
```

Where:

* Known Width → Real-world object width
* Focal Length → Camera calibration parameter
* Object Width → Width of bounding box detected by YOLO

---

# 📸 Output

The system displays:

```
Object: Person

Confidence: 95%

Distance: 2.3 meters
```

Detected images are stored in:

```
output/images/
```

Reports are stored in:

```
output/reports/
```

---

# 📓 Jupyter Notebook

The project also includes:

```
Object_Detection_Distance.ipynb
```

The notebook demonstrates:

* Loading YOLOv8 model
* Image processing
* Object detection
* Distance calculation
* Result visualization

Run notebook using:

```bash
jupyter notebook
```

---

# 📦 Requirements

The main dependencies are:

```
ultralytics
opencv-python
numpy
torch
torchvision
pandas
matplotlib
```

---

# 🚀 Future Enhancements

* Improve distance accuracy using camera calibration.
* Add object tracking using DeepSORT.
* Implement custom YOLO training.
* Add voice-based object alerts.
* Deploy as a mobile application.
* Integrate with autonomous systems.

---

# 🌍 Applications

This system can be used in:

* Autonomous vehicles
* Smart surveillance
* Robotics
* Industrial safety systems
* Assistive technology
* Traffic monitoring

---

# 👩‍💻 Author

**Aiswarya Valsalan**

MSc Computer Science (Data Analytics)

---

# 📄 License

This project is developed for educational and research purposes.

```

