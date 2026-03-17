import cv2
import mediapipe as mp
import numpy as np

class BlinkDetector:
    # Eye landmark indices for MediaPipe Face Mesh
    # Indices for the outer contour of the eyes
    LEFT_EYE = [33, 160, 158, 133, 153, 144]
    RIGHT_EYE = [362, 385, 387, 263, 373, 380]

    def __init__(self, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        self.baseline_ear = None
        self.calibration_data = []
        self.is_calibrated = False

    def calculate_ear(self, landmarks, eye_indices):
        """Calculates the Eye Aspect Ratio (EAR)."""
        # Points: p1, p2, p3, p4, p5, p6
        # EAR = (|p2-p6| + |p3-p5|) / (2 * |p1-p4|)
        coords = []
        for idx in eye_indices:
            landmark = landmarks[idx]
            coords.append(np.array([landmark.x, landmark.y]))
        
        p1, p2, p3, p4, p5, p6 = coords
        
        vertical_1 = np.linalg.norm(p2 - p6)
        vertical_2 = np.linalg.norm(p3 - p5)
        horizontal = np.linalg.norm(p1 - p4)
        
        ear = (vertical_1 + vertical_2) / (2.0 * horizontal)
        return ear

    def process_frame(self, frame):
        """Processes a single frame and returns EAR and landmark status."""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        
        if not results.multi_face_landmarks:
            return None, None
        
        landmarks = results.multi_face_landmarks[0].landmark
        left_ear = self.calculate_ear(landmarks, self.LEFT_EYE)
        right_ear = self.calculate_ear(landmarks, self.RIGHT_EYE)
        
        avg_ear = (left_ear + right_ear) / 2.0
        return avg_ear, landmarks

    def calibrate(self, ear_value):
        """Collects EAR values to establish a baseline."""
        self.calibration_data.append(ear_value)
        if len(self.calibration_data) >= 50:  # Use ~50 frames for calibration
            self.baseline_ear = np.mean(self.calibration_data)
            self.is_calibrated = True
            return True
        return False
