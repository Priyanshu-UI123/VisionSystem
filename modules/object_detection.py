import cv2
from ultralytics import YOLO
import math

class ObjectDetector:
    def __init__(self):
        print("Loading YOLOv8 Medium model... (Downloading ~50MB on first run)")
        # SWITCHED TO MEDIUM MODEL
        self.model = YOLO("yolov8m.pt") 
        
        # Target classes (Keep this list or remove it if you want to detect everything)
        self.target_classes = ["person", "cell phone", "bottle", "cup", "laptop", "mouse", "keyboard"]

    def detect_objects(self, frame):
        """
        Only runs the AI. Returns list of (label, x1, y1, x2, y2).
        """
        results = self.model(frame, stream=True, verbose=False)
        detections = []

        for r in results:
            for box in r.boxes:
                # 1. Get the Class Name
                cls = int(box.cls[0])
                class_name = self.model.names[cls]
                
                # 2. Get Confidence
                confidence = math.ceil((box.conf[0] * 100)) / 100

                # 3. FILTER
                if class_name not in self.target_classes:
                    continue

                # With Medium model, we can trust even lower confidence (e.g. 0.45)
                # because it is smarter.
                if confidence > 0.45:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    label = f"{class_name} {confidence}"
                    detections.append((label, x1, y1, x2, y2))
        
        return detections

    def draw_results(self, frame, results):
        for label, x1, y1, x2, y2 in results:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
        return frame