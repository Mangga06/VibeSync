import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
import cv2
import numpy as np
import os

# EmotionCNN model definition from app_updated.py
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

# Emotion labels
EMOTION_LABELS = ['angry', 'happy', 'neutral', 'sad', 'surprise', 'upset']

# Image preprocessing
IMG_SIZE = 48
transform = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

def load_model():
    model_path = 'DL_Project/models/emotion_model.pth'
    if not os.path.exists(model_path):
        print(f"Model not found at {model_path}")
        return None
    
    print(f"Loading model from {model_path}")
    checkpoint = torch.load(model_path, map_location='cpu')
    model = EmotionCNN(num_classes=6)
    
    if 'model_state_dict' in checkpoint:
        model.load_state_dict(checkpoint['model_state_dict'])
        print(f"Model loaded from checkpoint (epoch {checkpoint.get('epoch', '?')})")
        print(f"Validation accuracy: {checkpoint.get('val_acc', '?')}%")
    else:
        model.load_state_dict(checkpoint)
        print("Model loaded successfully")
    
    model.eval()
    device = torch.device('cpu')
    model.to(device)
    print("Model ready for inference!")
    return model

def predict_emotion_image(model, image_path):
    img = Image.open(image_path).convert('RGB')
    img_tensor = transform(img).unsqueeze(0)
    img_tensor = img_tensor.to('cpu')
    
    with torch.no_grad():
        outputs = model(img_tensor)
        probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
    
    max_idx = torch.argmax(probabilities).item()
    emotion = EMOTION_LABELS[max_idx]
    confidence = probabilities[max_idx].item()
    
    print(f"Image: {image_path}")
    print(f"Predicted emotion: {emotion} (confidence: {confidence:.2%})")
    print("Top 3 probabilities:")
    top3 = torch.topk(probabilities, 3)
    for i, (prob, idx) in enumerate(zip(top3.values, top3.indices)):
        print(f"  {i+1}. {EMOTION_LABELS[idx]}: {prob:.2%}")
    print()

if __name__ == '__main__':
    model = load_model()
    if model is None:
        print("Failed to load model. Exiting.")
        exit(1)
    
    # Test with sample images from dataset
    test_dir = 'dataset/train'
    emotions = ['angry', 'happy', 'neutral', 'sad', 'surprise', 'upset']
    
    for emotion in emotions:
        img_path = f"{test_dir}/{emotion}/{emotion}_0000.jpg"
        if os.path.exists(img_path):
            predict_emotion_image(model, img_path)
        else:
            print(f"Test image not found: {img_path}")
    
    print("Model inference test completed!")
