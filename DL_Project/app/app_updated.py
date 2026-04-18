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

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from youtube_service import YouTubeService

app = Flask(__name__)

# Load the trained model
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'emotion_model_improved.pth')
FALLBACK_MODEL_PATH = os.path.join(BASE_DIR, 'models', 'emotion_model.pth')
print(f"Looking for improved model at: {MODEL_PATH}")
print(f"Fallback model at: {FALLBACK_MODEL_PATH}")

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

class ImprovedEmotionCNN(nn.Module):
    def __init__(self, num_classes=6):
        super(ImprovedEmotionCNN, self).__init__()

        # Enhanced convolutional layers with residual connections
        self.conv1 = nn.Sequential(
            nn.Conv2d(3, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.Conv2d(64, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.3)
        )

        self.conv2 = nn.Sequential(
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.Conv2d(128, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.4)
        )

        self.conv3 = nn.Sequential(
            nn.Conv2d(128, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.Conv2d(256, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.4)
        )

        self.conv4 = nn.Sequential(
            nn.Conv2d(256, 512, kernel_size=3, padding=1),
            nn.BatchNorm2d(512),
            nn.ReLU(),
            nn.Conv2d(512, 512, kernel_size=3, padding=1),
            nn.BatchNorm2d(512),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((3, 3)),
            nn.Dropout(0.5)
        )

        # Enhanced fully connected layers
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
            nn.Linear(512, 256),
            nn.BatchNorm1d(256),
            nn.ReLU(),
            nn.Dropout(0.4),
            nn.Linear(256, num_classes)
        )

        # Initialize weights
        self._initialize_weights()

    def _initialize_weights(self):
        for m in self.modules():
            if isinstance(m, nn.Conv2d):
                nn.init.kaiming_normal_(m.weight, mode='fan_out', nonlinearity='relu')
                if m.bias is not None:
                    nn.init.constant_(m.bias, 0)
            elif isinstance(m, nn.BatchNorm2d):
                nn.init.constant_(m.weight, 1)
                nn.init.constant_(m.bias, 0)
            elif isinstance(m, nn.Linear):
                nn.init.normal_(m.weight, 0, 0.01)
                nn.init.constant_(m.bias, 0)

    def forward(self, x):
        x = self.conv1(x)
        x = self.conv2(x)
        x = self.conv3(x)
        x = self.conv4(x)
        x = self.fc(x)
        return x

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
        # Try improved model first
        model_paths = [MODEL_PATH, FALLBACK_MODEL_PATH]

        for model_path in model_paths:
            if os.path.exists(model_path):
                try:
                    checkpoint = torch.load(model_path, map_location='cpu')

                    # Check if it's the improved model
                    if 'img_size' in checkpoint:
                        # Improved model
                        model = ImprovedEmotionCNN(num_classes=6)
                        IMG_SIZE_GLOBAL = checkpoint.get('img_size', 96)
                        print(f"Loading improved model (image size: {IMG_SIZE_GLOBAL})")
                    else:
                        # Original model
                        model = EmotionCNN(num_classes=6)
                        print("Loading original model")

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
                    break

                except Exception as e:
                    print(f"Error loading model {model_path}: {e}")
                    continue
        else:
            print("No valid model found, using default architecture")
            model = ImprovedEmotionCNN(num_classes=6)
            model.eval()
            device = torch.device('cpu')
            model.to(device)
    return model

@app.route('/')
def index():
    template = request.args.get('template', 'clean')
    if template == 'original':
        return render_template('index.html')
    else:
        return render_template('index_clean.html')

def preprocess_frame(frame):
    if len(frame.shape) == 3 and frame.shape[2] == 3:
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    else:
        img = frame
    
    # Enhance image preprocessing for better accuracy
    # Apply histogram equalization for better contrast
    img = cv2.convertScaleAbs(img, alpha=1.2, beta=10)  # Increase contrast
    
    # Convert to PIL Image
    img = Image.fromarray(img)
    
    # Apply stronger preprocessing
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
        
        # Detect faces
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        if len(faces) > 0:
            x, y, w, h = faces[0]
            face_roi = frame[y:y+h, x:x+w]
            emotion, confidence = predict_emotion(face_roi)
        else:
            emotion = 'neutral'
            confidence = 0.0
        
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

@app.route('/add_song', methods=['POST'])
def add_song():
    """Add a new song to the database"""
    try:
        data = request.get_json()
        name = data.get('name')
        artist = data.get('artist')
        genre = data.get('genre', 'english')
        emotion = data.get('emotion', 'neutral')
        year = data.get('year')

        if not name or not artist:
            return jsonify({'error': 'Name and artist are required'}), 400

        song_id = youtube_service.add_song(name, artist, genre, emotion, year)
        if song_id:
            return jsonify({'success': True, 'song_id': song_id})
        else:
            return jsonify({'error': 'Failed to add song'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/update_popularity', methods=['POST'])
def update_popularity():
    """Update song popularity when played"""
    try:
        data = request.get_json()
        song_id = data.get('song_id')

        if not song_id:
            return jsonify({'error': 'Song ID is required'}), 400

        youtube_service.update_song_popularity(song_id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/popular_songs')
def get_popular_songs():
    """Get popular songs"""
    emotion = request.args.get('emotion')
    genre = request.args.get('genre')
    limit = int(request.args.get('limit', 10))

    songs = youtube_service.get_popular_songs(emotion, genre, limit)
    return jsonify({'songs': songs})

@app.route('/admin')
def admin():
    """Simple admin interface for managing songs"""
    stats = youtube_service.get_database_stats()
    return f"""
    <html>
    <head>
        <title>VibeSync Admin</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .stat {{ background: #f0f0f0; padding: 10px; margin: 10px 0; border-radius: 5px; }}
            form {{ margin: 20px 0; padding: 20px; border: 1px solid #ccc; border-radius: 5px; }}
            input, select {{ margin: 5px; padding: 8px; }}
            button {{ padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }}
        </style>
    </head>
    <body>
        <h1>VibeSync Admin Panel</h1>

        <h2>Database Statistics</h2>
        <div class="stat">Total Songs: {stats.get('total_songs', 0)}</div>
        <div class="stat">Songs by Emotion: {stats.get('songs_by_emotion', {})}</div>
        <div class="stat">Songs by Genre: {stats.get('songs_by_genre', {})}</div>
        <div class="stat">Total Sessions: {stats.get('total_sessions', 0)}</div>

        <h2>Add New Song</h2>
        <form action="/admin/add_song" method="post">
            <input type="text" name="name" placeholder="Song Name" required><br>
            <input type="text" name="artist" placeholder="Artist" required><br>
            <select name="genre" required>
                <option value="english">English</option>
                <option value="bollywood">Bollywood</option>
                <option value="hindi">Hindi</option>
                <option value="punjabi">Punjabi</option>
            </select><br>
            <select name="emotion" required>
                <option value="happy">Happy</option>
                <option value="sad">Sad</option>
                <option value="angry">Angry</option>
                <option value="surprise">Surprise</option>
                <option value="neutral">Neutral</option>
                <option value="upset">Upset</option>
            </select><br>
            <input type="number" name="year" placeholder="Year (optional)"><br>
            <button type="submit">Add Song</button>
        </form>

        <h2>Popular Songs</h2>
        <a href="/popular_songs?limit=20">View Popular Songs</a>

        <br><br>
        <a href="/">← Back to App</a>
    </body>
    </html>
    """

@app.route('/admin/add_song', methods=['POST'])
def admin_add_song():
    """Add song via admin interface"""
    name = request.form.get('name')
    artist = request.form.get('artist')
    genre = request.form.get('genre')
    emotion = request.form.get('emotion')
    year = request.form.get('year')

    if name and artist and genre and emotion:
        song_id = youtube_service.add_song(name, artist, genre, emotion, year=int(year) if year else None)
        if song_id:
            return f'Song added successfully! ID: {song_id} <a href="/admin">Back</a>'
        else:
            return f'Failed to add song <a href="/admin">Back</a>'
    else:
        return f'Missing required fields <a href="/admin">Back</a>'

if __name__ == '__main__':
    models_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models')
    os.makedirs(models_dir, exist_ok=True)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
