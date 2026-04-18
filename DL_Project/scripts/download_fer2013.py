"""
Download FER2013 dataset using Kaggle Hub
"""

import os
import kagglehub
import shutil
import pandas as pd
from PIL import Image
import numpy as np

# Paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, 'dataset')
TRAIN_DIR = os.path.join(DATA_DIR, 'train')
VAL_DIR = os.path.join(DATA_DIR, 'val')

# Our target emotions (matching your 6 emotions)
TARGET_EMOTIONS = ['angry', 'happy', 'neutral', 'sad', 'surprise', 'upset']

# Map original FER2013 emotions to our 6
EMOTION_MAP = {
    0: 'angry',
    1: 'disgust',  # Skip
    2: 'fear',     # Map to upset
    3: 'happy',
    4: 'sad',
    5: 'surprise',
    6: 'neutral'
}

EXCEL_PATH = os.path.join(PROJECT_ROOT, 'emotion_dataset_real.xlsx')


def create_directories():
    """Create directories for each emotion"""
    if os.path.exists(TRAIN_DIR):
        shutil.rmtree(TRAIN_DIR)
    if os.path.exists(VAL_DIR):
        shutil.rmtree(VAL_DIR)
    
    for emotion in TARGET_EMOTIONS:
        os.makedirs(os.path.join(TRAIN_DIR, emotion), exist_ok=True)
        os.makedirs(os.path.join(VAL_DIR, emotion), exist_ok=True)
    
    print("Created directories for:", TARGET_EMOTIONS)


def download_and_process():
    """Download and process FER2013 using Kaggle"""
    print("=" * 60)
    print("  Downloading FER2013 Dataset from Kaggle")
    print("=" * 60)
    
    # Try different Kaggle dataset identifiers
    datasets_to_try = [
        "msambare/fer2013",
        "ananthu017/fer2013-emotion",
        "jay2802/fer2013"
    ]
    
    dataset_path = None
    
    for dataset_name in datasets_to_try:
        try:
            print(f"\nTrying dataset: {dataset_name}...")
            dataset_path = kagglehub.dataset_download(dataset_name)
            print(f"✓ Downloaded to: {dataset_path}")
            break
        except Exception as e:
            print(f"  Failed: {str(e)[:80]}")
            continue
    
    if dataset_path is None:
        print("\n❌ Could not download any dataset from Kaggle")
        return False
    
    # List downloaded files
    print(f"\nFiles in dataset:")
    for root, dirs, files in os.walk(dataset_path):
        for f in files[:10]:
            print(f"  {os.path.join(root, f)}")
        if len(files) > 10:
            print(f"  ... and {len(files)-10} more files")
    
    create_directories()
    
    train_count = 0
    val_count = 0
    
    # Look for CSV file with pixel data
    csv_path = None
    for root, dirs, files in os.walk(dataset_path):
        for f in files:
            if f.endswith('.csv'):
                csv_path = os.path.join(root, f)
                print(f"\n✓ Found CSV: {csv_path}")
                break
        if csv_path:
            break
    
    if csv_path:
        # Process CSV
        print("Processing CSV file...")
        df = pd.read_csv(csv_path)
        print(f"Total rows: {len(df)}")
        print(f"Columns: {df.columns.tolist()}")
        
        for idx, row in df.iterrows():
            try:
                emotion_idx = int(row.get('emotion', row.get('label', 0)))
                emotion = EMOTION_MAP.get(emotion_idx, None)
                
                if emotion_idx == 2:  # fear -> upset
                    emotion = 'upset'
                
                if emotion not in TARGET_EMOTIONS:
                    continue
                
                # Get pixel data
                pixels_str = str(row.get('pixels', ''))
                pixels = pixels_str.split()
                pixels = [int(p) for p in pixels if p.isdigit()]
                
                if len(pixels) != 2304:  # 48x48
                    continue
                
                # Reshape to image
                img_array = np.array(pixels).reshape(48, 48)
                img = Image.fromarray(img_array.astype('uint8'), mode='L')
                
                # Convert to RGB
                img = img.convert('RGB')
                
                # Determine train or val
                usage = str(row.get('Usage', 'Training')).strip()
                if usage == 'Training':
                    save_dir = TRAIN_DIR
                    train_count += 1
                else:
                    save_dir = VAL_DIR
                    val_count += 1
                
                # Save
                img_path = os.path.join(save_dir, emotion, f"{emotion}_{train_count if usage == 'Training' else val_count:05d}.jpg")
                img.save(img_path, 'JPEG')
                
                if (idx + 1) % 5000 == 0:
                    print(f"  Processed {idx + 1} images...")
                    
            except Exception as e:
                if idx < 3:
                    print(f"  Error at {idx}: {e}")
                continue
    else:
        # Look for image folders
        print("\nNo CSV found, looking for image folders...")
        
        for root, dirs, files in os.walk(dataset_path):
            for d in dirs:
                if d.lower() in ['train', 'test', 'images', 'fer2013']:
                    print(f"  Found folder: {d}")
        
        # Check for image files directly
        image_extensions = ('.jpg', '.jpeg', '.png', '.bmp')
        image_count = 0
        
        for root, dirs, files in os.walk(dataset_path):
            for f in files:
                if f.lower().endswith(image_extensions):
                    image_count += 1
        
        print(f"Found {image_count} image files")
        
        if image_count == 0:
            print("❌ No images found in downloaded dataset")
            return False
        
        # Copy images to appropriate folders
        for root, dirs, files in os.walk(dataset_path):
            for f in files:
                if f.lower().endswith(image_extensions):
                    src_path = os.path.join(root, f)
                    
                    # Try to determine emotion from folder name or filename
                    folder_name = os.path.basename(os.path.dirname(src_path)).lower()
                    filename = f.lower()
                    
                    emotion = None
                    for emo in TARGET_EMOTIONS:
                        if emo in folder_name or emo in filename:
                            emotion = emo
                            break
                    
                    if emotion is None:
                        # Try mapping from FER2013
                        for idx, emo in EMOTION_MAP.items():
                            if emo in folder_name or emo in filename:
                                emotion = emo if idx != 2 else 'upset'
                                break
                    
                    if emotion is None:
                        emotion = 'neutral'  # Default
                    
                    # Save
                    train_count += 1
                    dst_path = os.path.join(TRAIN_DIR, emotion, f"{emotion}_{train_count:05d}.jpg")
                    
                    try:
                        img = Image.open(src_path)
                        img = img.convert('RGB').resize((48, 48))
                        img.save(dst_path, 'JPEG')
                    except:
                        continue
                    
                    if train_count % 5000 == 0:
                        print(f"  Processed {train_count} images...")
    
    print(f"\n✓ Dataset created:")
    print(f"    Training: {train_count} images")
    print(f"    Validation: {val_count} images")
    
    return True


def create_excel():
    """Create Excel file with dataset information"""
    print("\nCreating Excel dataset...")
    
    data = []
    
    # Process training data
    for emotion in TARGET_EMOTIONS:
        emotion_dir = os.path.join(TRAIN_DIR, emotion)
        if os.path.exists(emotion_dir):
            images = [f for f in os.listdir(emotion_dir) if f.endswith('.jpg')]
            for img_name in images:
                data.append({
                    'image_id': img_name.replace('.jpg', ''),
                    'emotion': emotion,
                    'filename': img_name,
                    'set': 'train',
                    'class_index': TARGET_EMOTIONS.index(emotion)
                })
    
    # Process validation data
    for emotion in TARGET_EMOTIONS:
        emotion_dir = os.path.join(VAL_DIR, emotion)
        if os.path.exists(emotion_dir):
            images = [f for f in os.listdir(emotion_dir) if f.endswith('.jpg')]
            for img_name in images:
                data.append({
                    'image_id': img_name.replace('.jpg', ''),
                    'emotion': emotion,
                    'filename': img_name,
                    'set': 'val',
                    'class_index': TARGET_EMOTIONS.index(emotion)
                })
    
    if data:
        df = pd.DataFrame(data)
        df.to_excel(EXCEL_PATH, index=False)
        
        print(f"✓ Excel file saved to: {EXCEL_PATH}")
        print(f"✓ Total samples: {len(df)}")
        print(f"\n  Emotion distribution:")
        print(df['emotion'].value_counts().to_string())


def main():
    success = download_and_process()
    
    if success:
        create_excel()
        
        print("\n" + "=" * 60)
        print("  ✓ Dataset ready!")
        print(f"  Images: {DATA_DIR}")
        print(f"  Excel: {EXCEL_PATH}")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("  ⚠ Could not download from Kaggle")
        print("  Please download manually from:")
        print("  https://www.kaggle.com/datasets/msambare/fer2013")
        print("  (You'll need a Kaggle account)")
        print("=" * 60)


if __name__ == "__main__":
    main()
