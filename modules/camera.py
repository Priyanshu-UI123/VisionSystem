import cv2
import time

class CameraStream:
    def __init__(self, source=0):
        self.cap = cv2.VideoCapture(source)
        
        # OPTIMIZATION: Set resolution to 640x480
        # This makes processing much faster on CPU
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        if not self.cap.isOpened():
            raise ValueError("Error: Could not open video device.")
            
        self.prev_time = 0
        self.curr_time = 0
        self.fps = 0

    def get_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None, 0

        self.curr_time = time.time()
        time_diff = self.curr_time - self.prev_time
        if time_diff > 0:
            self.fps = 1 / time_diff
        self.prev_time = self.curr_time

        return frame, int(self.fps)

    def release(self):
        self.cap.release()