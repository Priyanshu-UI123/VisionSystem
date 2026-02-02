import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
# NEW IMPORT
from modules.attendance import AttendanceLogger

class VisionApp:
    def __init__(self, window, window_title, camera, face_ai, obj_ai):
        self.window = window
        self.window.title(window_title)
        
        # Connect AI Modules
        self.camera = camera
        self.face_ai = face_ai
        self.obj_ai = obj_ai
        
        # NEW: Initialize Attendance Logger
        self.attendance = AttendanceLogger()

        # State Variables
        self.show_faces = True
        self.show_objects = True
        self.running = True

        # AI Memory
        self.face_results = []
        self.obj_results = []
        self.frame_count = 0
        self.SKIP_FRAMES = 10

        # ---------------------------------------------------------
        # GUI LAYOUT
        # ---------------------------------------------------------
        self.canvas = tk.Canvas(window, width=640, height=480, bg="black")
        self.canvas.pack(pady=10)

        self.btn_frame = tk.Frame(window)
        self.btn_frame.pack(fill=tk.X, padx=10, pady=5)

        self.btn_toggle_face = tk.Button(self.btn_frame, text="Toggle Face ID", 
                                         width=20, command=self.toggle_face, bg="#4CAF50", fg="white")
        self.btn_toggle_face.pack(side=tk.LEFT, padx=10)

        self.btn_toggle_obj = tk.Button(self.btn_frame, text="Toggle YOLO", 
                                        width=20, command=self.toggle_obj, bg="#2196F3", fg="white")
        self.btn_toggle_obj.pack(side=tk.LEFT, padx=10)

        self.btn_quit = tk.Button(self.btn_frame, text="Exit", 
                                  width=10, command=self.close_app, bg="#F44336", fg="white")
        self.btn_quit.pack(side=tk.RIGHT, padx=10)

        self.status_label = tk.Label(window, text="System: RUNNING", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)

        self.update()
        self.window.protocol("WM_DELETE_WINDOW", self.close_app)

    # ---------------------------------------------------------
    # BUTTON FUNCTIONS
    # ---------------------------------------------------------
    def toggle_face(self):
        self.show_faces = not self.show_faces
        color = "#4CAF50" if self.show_faces else "#9E9E9E"
        self.btn_toggle_face.configure(bg=color)

    def toggle_obj(self):
        self.show_objects = not self.show_objects
        color = "#2196F3" if self.show_objects else "#9E9E9E"
        self.btn_toggle_obj.configure(bg=color)

    def close_app(self):
        print("Closing App...")
        self.running = False
        self.camera.release()
        self.window.destroy()

    # ---------------------------------------------------------
    # MAIN LOOP
    # ---------------------------------------------------------
    def update(self):
        if not self.running:
            return

        frame, fps = self.camera.get_frame()
        
        if frame is not None:
            self.frame_count += 1
            
            # RUN AI
            if self.frame_count % self.SKIP_FRAMES == 0:
                if self.show_faces:
                    self.face_results = self.face_ai.detect_faces(frame)
                    
                    # --- NEW: LOG ATTENDANCE ---
                    for name, location in self.face_results:
                        self.attendance.mark_attendance(name)
                    # ---------------------------
                else:
                    self.face_results = []

                if self.show_objects:
                    self.obj_results = self.obj_ai.detect_objects(frame)
                else:
                    self.obj_results = []

            # DRAW RESULTS
            if self.show_objects:
                frame = self.obj_ai.draw_results(frame, self.obj_results)
            
            if self.show_faces:
                frame = self.face_ai.draw_results(frame, self.face_results)

            cv2.putText(frame, f"FPS: {fps}", (10, 30), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            rgb_image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(rgb_image)
            tk_image = ImageTk.PhotoImage(image=pil_image)

            self.canvas.create_image(0, 0, image=tk_image, anchor=tk.NW)
            self.canvas.tk_image = tk_image

        self.window.after(10, self.update)