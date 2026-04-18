import cv2
import numpy as np

# Global camera instance for singleton pattern
_camera_instance = None

def get_camera():
    """Get or create singleton camera instance"""
    global _camera_instance
    if _camera_instance is None:
        _camera_instance = VideoCamera()
    return _camera_instance

class VideoCamera:
    def __init__(self):
        # Initialize the video capture with backend that works on Windows
        self.video_capture = cv2.VideoCapture(0, cv2.CAP_ANY)
        
        # Set camera properties for better performance
        self.video_capture.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.video_capture.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        # Load the pre-trained face detector from OpenCV
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        
        if self.face_cascade.empty():
            print("Warning: Face cascade not loaded properly")
        
        if not self.video_capture.isOpened():
            raise ValueError("Unable to open video capture device")
        
        # Read a test frame
        ret, _ = self.video_capture.read()
        if not ret:
            print("Warning: Could not read initial frame")
    
    def __del__(self):
        if hasattr(self, 'video_capture') and self.video_capture is not None:
            if self.video_capture.isOpened():
                self.video_capture.release()
    
    def get_frame(self):
        """Capture a frame from the video stream"""
        if self.video_capture is None or not self.video_capture.isOpened():
            self.video_capture = cv2.VideoCapture(0, cv2.CAP_ANY)
        
        ret, frame = self.video_capture.read()
        
        if not ret:
            return None
        
        # Flip the frame horizontally
        frame = cv2.flip(frame, 1)
        
        return frame
    
    def detect_faces(self, frame):
        """Detect faces in the frame"""
        if frame is None:
            return []
        
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces with adjusted parameters
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.05,
            minNeighbors=4,
            minSize=(40, 40),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        return faces
    
    def get_face_roi(self, frame, face_coords):
        """Extract the region of interest (face) from the frame"""
        x, y, w, h = face_coords
        face_roi = frame[y:y+h, x:x+w]
        return face_roi
    
    def draw_face_box(self, frame, face_coords, label=""):
        """Draw a bounding box around the face with a label"""
        x, y, w, h = face_coords
        
        # Draw rectangle
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Add label if provided
        if label:
            cv2.putText(
                frame,
                label,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2
            )
        
        return frame
    
    def apply_emotion_overlay(self, frame, emotion, face_coords):
        """Apply emotion-based visual effect on the face"""
        x, y, w, h = face_coords
        
        # Define colors for each emotion
        emotion_colors = {
            'happy': (0, 255, 255),      # Yellow
            'sad': (255, 0, 0),          # Blue
            'surprise': (255, 255, 0),   # Cyan
            'angry': (0, 0, 255),        # Red
            'upset': (128, 0, 128),      # Purple
            'neutral': (255, 255, 255)   # White
        }
        
        color = emotion_colors.get(emotion, (0, 255, 0))
        
        # Draw a colored border around the face
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 3)
        
        return frame
