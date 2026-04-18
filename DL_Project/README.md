# Emotion-Based Song Suggester 🎵

A web application that detects your face using the camera, recognizes your emotion, and suggests songs based on your mood!

## Features

- 📹 Real-time face detection using OpenCV
- 🧠 Emotion recognition using PyTorch (Happy, Sad, Surprise, Angry, Neutral, Upset)
- 🎵 Song recommendations based on your detected emotion
- 🎨 Beautiful modern UI with 3D effects

## Quick Start

### 1. Run the Application

```
bash
# Activate virtual environment
.venv\Scripts\activate

# Start Flask app
.venv\Scripts\python.exe DL_Project/app/app.py
```

### 2. Open in Browser

Go to: http://127.0.0.1:5000

### 3. How to Use

1. Click **"Start Camera"** to begin emotion detection
2. Allow camera access when prompted
3. The app will detect your face and predict your emotion
4. Click **"Get Songs"** to get music recommendations
5. Click the **play button** to open and play the song directly on YouTube

---

## 🎵 How to Customize Songs

### Method 1: Edit the Fallback Playlist (Easiest)

Open `DL_Project/app/youtube_service.py` and find the `_get_fallback_songs` method. Edit the songs list:

```
python
fallback_playlists = {
    'happy': [
        {'name': 'Your Song Name', 'artist': 'Artist Name'},
        # Add more songs...
    ],
    'sad': [
        # Edit sad songs...
    ],
    # Edit other emotions...
}
```

**Playback links in this app:**
1. Add song title and artist in the fallback list
2. The app automatically builds YouTube search and autoplay URLs
3. No manual track URL copy is required

### Playback Source

The app does **not** require Spotify API credentials.
Songs are opened directly in YouTube using search-based playback links.

---

## Project Structure

```
DL_Project/
├── app/
│   ├── app.py              # Flask application
│   ├── camera.py           # Face detection
│   ├── youtube_service.py  # Song recommendations
│   └── templates/
│       └── index.html      # UI
├── scripts/
│   ├── train_model.py      # Train emotion model
│   └── generate_dataset.py # Generate synthetic data
├── models/
│   └── emotion_model.pth   # Trained model
└── dataset/
    ├── train/              # Training images
    └── val/                # Validation images
```

---

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Flask (Python)
- **Deep Learning:** PyTorch
- **Face Detection:** OpenCV (Haar Cascade)
- **Music:** YouTube web playback links (no external API key)

---

## Troubleshooting

### Camera not working?
- Make sure another app isn't using the camera
- Allow camera permissions in browser

### Songs not playing?
- Click the **play button** on each song card
- This opens YouTube and starts playback for the selected song query

### Model not loading?
- The model should be at: `models/emotion_model.pth`
- If missing, retrain: `.venv\Scripts\python.exe DL_Project/scripts/train_model.py`

---

Enjoy your emotion-based music experience! 🎶
