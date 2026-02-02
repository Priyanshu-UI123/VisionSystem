# Unified Real-Time AI Vision System

A real-time computer vision application that combines **Biometric Identification (Face Recognition)** and **General Object Detection (YOLOv8)** into a single, optimized pipeline. 

Built with Python, OpenCV, and Tkinter.

## 🚀 Features
* **Dual-Core AI Engine:** Runs Face Recognition and YOLOv8 simultaneously.
* **Smart Attendance:** Automatically logs identified persons to CSV/Excel with timestamps.
* **Performance Optimized:** Uses frame-skipping algorithms to achieve real-time FPS on standard CPUs.
* **GUI Control Panel:** Interactive Tkinter interface to toggle detection modes instantly.
* **Privacy-First:** Processes all video feeds locally (Offline).

## 🛠️ Tech Stack
* **Language:** Python 3.11
* **Computer Vision:** OpenCV, Ultralytics YOLOv8, Face_Recognition (dlib)
* **GUI:** Tkinter, Pillow
* **Data Handling:** NumPy, CSV

## ⚙️ Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
3. Run the application
   ```bash
   python main.py
