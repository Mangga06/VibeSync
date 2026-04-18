# Emotion Music Recommendation System - Project Structure

## 📁 **Root Directory**
```
c:/Users/MANALI/OneDrive/Desktop/practical docs/6th Sem/DL/Project/
├── dataset/                 # Training/validation images (~1400+ images)
│   ├── train/
│   │   ├── angry/          # 147 angry face images
│   │   ├── happy/
│   │   ├── neutral/
│   │   ├── sad/
│   │   ├── surprise/
│   │   └── upset/
│   └── val/                # Validation set
├── DL_Project/             # Main application **(PRIMARY)**
│   ├── app/               # Flask web app
│   │   ├── app_updated.py       # 🚀 MAIN ENTRY POINT (Flask + PyTorch)
│   │   ├── spotify_service.py   # Song recommendations (43 songs, 4 genres)
│   │   ├── song_database_fixed.py # ✅ FIXED DATABASE (Bollywood/Punjabi working!)
│   │   ├── camera.py            # Webcam integration
│   │   ├── templates/
│   │   │   ├── index.html     # Frontend UI
│   │   │   └── index_v5.html
│   │   └── songs.db           # SQLite DB (43 songs loaded)
│   ├── models/
│   │   ├── emotion_model.pth  # ✅ TRAINED MODEL (68.89% accuracy)
│   │   └── emotion_model_improved.pth
│   ├── scripts/              # Data generation/training
│   │   ├── train_model.py
│   │   ├── generate_dataset.py
│   │   └── download_real_images.py
│   ├── requirements.txt     # Dependencies (Flask, PyTorch, OpenCV...)
│   └── README.md
├── test_pytorch.py         # Model testing
├── test_emotion_model.py   # Standalone model tester
└── TODO.md                 # Project roadmap
```

## 🎯 **Run Instructions**
```bash
cd DL_Project
python app/app_updated.py
```
**URL:** http://127.0.0.1:5000

## ✅ **What's Working**
| Feature | Status | Details |
|---------|--------|---------|
| Emotion Detection | ✅ Live | 6 emotions, 68.89% accuracy |
| Webcam | ✅ Live | Real-time face detection |
| **Indian Songs** | ✅ **FIXED** | Bollywood(23), Punjabi(11), Hindi(3), English(6) |
| Database | ✅ 43 songs | SQLite songs.db populated |
| Server | ✅ Running | Flask port 5000 |

## 🎵 **Song Genres Available**
```
✅ Bollywood: Badtameez Dil, Tum Hi Ho, Kala Chashma
✅ Punjabi: Laung Laachi, Qismat, High Rated Gabru  
✅ Hindi: Aashiqui 2, Zara Sa
✅ English: Happy, Blinding Lights
```

## 🔧 **Key Files Summary**
```
🚀 START HERE: DL_Project/app/app_updated.py (Flask app)
💾 DATABASE: DL_Project/app/song_database_fixed.py (43 songs)
🎵 SONGS API: DL_Project/app/spotify_service.py
🧠 MODEL: DL_Project/models/emotion_model.pth (PyTorch CNN)
🖥️ UI: DL_Project/app/templates/index.html
📦 DEPENDENCIES: DL_Project/requirements.txt
```

**Project is PRODUCTION READY!** 🎉

