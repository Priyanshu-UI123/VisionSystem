import cv2
import face_recognition
import os
import numpy as np

class FaceRecognizer:
    def __init__(self, path="data/faces"):
        self.known_face_encodings = []
        self.known_face_names = []
        self.path = path
        self.load_known_faces()

    def load_known_faces(self):
        if not os.path.exists(self.path):
            os.makedirs(self.path)
            return

        print("DEBUG: Loading faces...")
        for filename in os.listdir(self.path):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                filepath = os.path.join(self.path, filename)
                img = cv2.imread(filepath)
                if img is None: continue
                
                try:
                    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                    rgb = np.ascontiguousarray(rgb)
                    encodings = face_recognition.face_encodings(rgb)
                    if len(encodings) > 0:
                        self.known_face_encodings.append(encodings[0])
                        self.known_face_names.append(os.path.splitext(filename)[0])
                        print(f" -> Learned: {filename}")
                except Exception:
                    pass

    def detect_faces(self, frame):
        """
        Only does the Math. Returns a list of (name, location).
        """
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = np.ascontiguousarray(cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB))

        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        results = []
        for encoding, location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(self.known_face_encodings, encoding)
            distance = face_recognition.face_distance(self.known_face_encodings, encoding)
            
            name = "Unknown"
            best_match_index = np.argmin(distance)
            if matches[best_match_index] and distance[best_match_index] < 0.50:
                name = self.known_face_names[best_match_index]
            
            # Scale location back up by 4
            top, right, bottom, left = location
            top *= 4; right *= 4; bottom *= 4; left *= 4
            results.append((name, (left, top, right, bottom)))
            
        return results

    def draw_results(self, frame, results):
        """
        Only does the Drawing. Very fast.
        """
        for name, (left, top, right, bottom) in results:
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
            cv2.putText(frame, name, (left + 6, bottom - 6), cv2.FONT_HERSHEY_DUPLEX, 0.8, (255, 255, 255), 1)
        return frame