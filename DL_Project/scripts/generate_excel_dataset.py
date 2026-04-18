"""
Generate Excel dataset from synthetic face images
This script reads the emotion images and creates an Excel spreadsheet with the data
"""

import os
import pandas as pd
import numpy as np
from PIL import Image
import base64
from io import BytesIO

# Define paths - dataset is in the root folder at the same level as DL_Project
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# DL_Project folder is inside Project, so we need to go up to the Project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
# Dataset is in the root folder: c:\Users\MANALI\OneDrive\Desktop\practical docs\6th Sem\DL\Project\dataset\train
TRAIN_DIR = os.path.join(PROJECT_ROOT, 'dataset', 'train')
EXCEL_PATH = os.path.join(PROJECT_ROOT, 'emotion_dataset_simple.xlsx')


def get_image_as_array(image_path):
    """Convert image to numpy array (flattened)"""
    try:
        img = Image.open(image_path)
        img = img.convert('L').resize((48, 48))
        img_array = np.array(img).flatten()
        img.close()
        return img_array
    except Exception as e:
        print(f"Error loading {image_path}: {e}")
        return None


def create_simple_excel():
    """Create a simpler Excel with just emotion labels and metadata"""
    print("Creating simple Excel dataset...")
    print(f"Dataset path: {TRAIN_DIR}")
    print(f"Project root: {PROJECT_ROOT}")
    
    # Check if path exists
    if not os.path.exists(TRAIN_DIR):
        print(f"Error: {TRAIN_DIR} does not exist!")
        return
    
    data = []
    emotions = ['angry', 'happy', 'neutral', 'sad', 'surprise', 'upset']
    
    for emotion in emotions:
        emotion_dir = os.path.join(TRAIN_DIR, emotion)
        
        if not os.path.exists(emotion_dir):
            print(f"Warning: {emotion_dir} does not exist, skipping...")
            continue
            
        image_files = [f for f in os.listdir(emotion_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        print(f"Processing {emotion}: {len(image_files)} images")
        
        for i, img_file in enumerate(image_files):
            img_path = os.path.join(emotion_dir, img_file)
            
            row = {
                'image_id': f"{emotion}_{i:04d}",
                'emotion': emotion,
                'filename': img_file,
                'class_index': emotions.index(emotion)
            }
            data.append(row)
    
    if len(data) == 0:
        print("No images found!")
        return
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Save to Excel
    df.to_excel(EXCEL_PATH, index=False)
    
    print(f"\nSimple dataset saved to {EXCEL_PATH}")
    print(f"Total samples: {len(df)}")
    print(f"\nEmotion distribution:")
    print(df['emotion'].value_counts())


if __name__ == "__main__":
    create_simple_excel()
    print("\nDone!")
