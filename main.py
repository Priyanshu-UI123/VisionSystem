import tkinter as tk
from modules.camera import CameraStream
from modules.face_detection import FaceRecognizer
from modules.object_detection import ObjectDetector
from modules.gui import VisionApp

def main():
    print("--------------------------------------------------")
    print("Initializing AI Vision System with GUI...")
    print("--------------------------------------------------")

    # 1. Initialize Hardware & AI
    # We do this BEFORE the window opens so it's ready.
    try:
        cam = CameraStream(source=0)
        face_ai = FaceRecognizer()
        obj_ai = ObjectDetector()
    except Exception as e:
        print(f"CRITICAL ERROR during startup: {e}")
        return

    # 2. Setup the GUI Window
    root = tk.Tk()
    
    # 3. Create the App
    # We pass the root window, a title, and our AI modules to the GUI
    app = VisionApp(root, "Unified Vision System v1.0", cam, face_ai, obj_ai)

    # 4. Run the GUI Main Loop
    # The code effectively pauses here until the window is closed
    root.mainloop()

if __name__ == "__main__":
    main()