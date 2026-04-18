from flask import Flask, render_template, Response, jsonify, request
import cv2
import numpy as np
import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
import os
import sys
import base64
from io import BytesIO

# Ensure both the app directory and project root are on sys.path
APP_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(APP_DIR)
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)
if PROJECT_DIR not in sys.path:
    sys.path.append(PROJECT_DIR)

from youtube_service import YouTubeService

app = Flask(__name__)

# Load the trained model
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'emotion_model.pth')
print(f"Looking for model at: {MODEL_PATH}")

# Initialize services
youtube_service = YouTubeService()

# Emotion labels
EMOTION_LABELS = ['angry', 'happy', 'neutral', 'sad', 'surprise', 'upset']

# Image size must match training
IMG_SIZE = 48

# Load model (lazy loading)
model = None
device = None

# Image preprocessing
transform = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

class EmotionCNN(nn.Module):
    def __init__(self, num_classes=6):
        super(EmotionCNN, self).__init__()
        
        self.conv1 = nn.Sequential(
            nn.Conv2d(3, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.Conv2d(64, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.25)
        )
        
        self.conv2 = nn.Sequential(
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.Conv2d(128, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.25)
        )
        
        self.conv3 = nn.Sequential(
            nn.Conv2d(128, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.Conv2d(256, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.25)
        )
        
        self.conv4 = nn.Sequential(
            nn.Conv2d(256, 512, kernel_size=3, padding=1),
            nn.BatchNorm2d(512),
            nn.ReLU(),
            nn.Conv2d(512, 512, kernel_size=3, padding=1),
            nn.BatchNorm2d(512),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.25)
        )
        
        self.fc = nn.Sequential(
            nn.Flatten(),
            nn.Linear(512 * 3 * 3, 1024),
            nn.BatchNorm1d(1024),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(1024, 512),
            nn.BatchNorm1d(512),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(512, num_classes)
        )
    
    def forward(self, x):
        x = self.conv1(x)
        x = self.conv2(x)
        x = self.conv3(x)
        x = self.conv4(x)
        x = self.fc(x)
        return x

def load_emotion_model():
    global model, device
    if model is None:
        if os.path.exists(MODEL_PATH):
            try:
                checkpoint = torch.load(MODEL_PATH, map_location='cpu')
                model = EmotionCNN(num_classes=6)
                
                if 'model_state_dict' in checkpoint:
                    model.load_state_dict(checkpoint['model_state_dict'])
                    print(f"Model loaded from checkpoint (epoch {checkpoint.get('epoch', '?')})")
                    print(f"Validation accuracy: {checkpoint.get('val_acc', '?')}%")
                else:
                    model.load_state_dict(checkpoint)
                    print("Model loaded successfully")
                
                model.eval()
                device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
                model.to(device)
                print(f"Emotion model loaded on {device}!")
            except Exception as e:
                print(f"Error loading model: {e}")
                model = EmotionCNN(num_classes=6)
                model.eval()
                device = torch.device('cpu')
                model.to(device)
        else:
            print(f"Model not found at {MODEL_PATH}")
            model = EmotionCNN(num_classes=6)
            model.eval()
            device = torch.device('cpu')
            model.to(device)
    return model

@app.route('/')
def index():
    return render_template('index.html')

def preprocess_frame(frame):
    if len(frame.shape) == 3 and frame.shape[2] == 3:
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    else:
        img = frame
    
    img = Image.fromarray(img)
    img_tensor = transform(img)
    img_tensor = img_tensor.unsqueeze(0)
    
    return img_tensor

def predict_emotion(frame):
    model = load_emotion_model()
    
    img_tensor = preprocess_frame(frame)
    img_tensor = img_tensor.to(device)
    
    with torch.no_grad():
        outputs = model(img_tensor)
        probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
    
    max_idx = torch.argmax(probabilities).item()
    emotion = EMOTION_LABELS[max_idx]
    confidence = probabilities[max_idx].item()
    
    return emotion, confidence

@app.route('/detect_emotion', methods=['POST'])
def detect_emotion():
    """Detect emotion from base64 image sent by client"""
    try:
        data = request.get_json()
        
        if not data or 'image' not in data:
            return jsonify({'emotion': 'neutral', 'confidence': 0.0, 'error': 'No image provided'})
        
        # Decode base64 image
        image_data = data['image']
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        img_bytes = base64.b64decode(image_data)
        img = Image.open(BytesIO(img_bytes))
        frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        
        # Detect faces with more sensitive parameters
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Try multiple detection parameters
        faces = []
        # First try: standard detection
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.05,
            minNeighbors=3,
            minSize=(20, 20)
        )
        
        # Second try: more sensitive
        if len(faces) == 0:
            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.01,
                minNeighbors=2,
                minSize=(15, 15)
            )
        
        # Third try: even more sensitive
        if len(faces) == 0:
            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.0,
                minNeighbors=1,
                minSize=(10, 10)
            )
        
        if len(faces) > 0:
            # Use the largest face
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            
            # Add margin around face
            margin = int(0.1 * w)
            x1 = max(0, x - margin)
            y1 = max(0, y - margin)
            x2 = min(frame.shape[1], x + w + margin)
            y2 = min(frame.shape[0], y + h + margin)
            
            face_roi = frame[y1:y2, x1:x2]
            emotion, confidence = predict_emotion(face_roi)
            print(f"Face detected! Emotion: {emotion}, Confidence: {confidence:.3f}")
        else:
            # Try predicting on full frame if no face detected
            print("No face detected, trying full frame...")
            emotion, confidence = predict_emotion(frame)
            # Lower confidence since we didn't detect a face
            confidence = confidence * 0.5
            print(f"Full frame prediction: {emotion}, Confidence: {confidence:.3f}")
        
        return jsonify({'emotion': emotion, 'confidence': confidence})
    
    except Exception as e:
        print(f"Error in detect_emotion: {e}")
        return jsonify({'emotion': 'neutral', 'confidence': 0.0, 'error': str(e)})

@app.route('/get_songs')
def get_songs():
    emotion = request.args.get('emotion', 'neutral')
    genre = request.args.get('genre', 'english')
    
    songs = youtube_service.get_recommendations(emotion, genre)
    
    return jsonify({
        'emotion': emotion,
        'genre': genre,
        'songs': songs
    })

@app.route('/search_songs')
@app.route('/search_spotify')
def search_songs():
    query = request.args.get('query', '')
    results = youtube_service.search_songs(query)
    return jsonify({'results': results})

if __name__ == '__main__':
    models_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models')
    os.makedirs(models_dir, exist_ok=True)
    
    # Disable reloader to keep background process stable on Windows
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
