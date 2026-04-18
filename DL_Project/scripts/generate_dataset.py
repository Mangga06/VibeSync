import cv2
import numpy as np
import os
import random

def create_base_face():
    """Create a simple base face image"""
    img = np.ones((128, 128, 3), dtype=np.uint8) * 200  # Light gray background

    # Draw face outline
    cv2.circle(img, (64, 64), 50, (255, 224, 189), -1)  # Face color

    # Draw eyes
    cv2.circle(img, (50, 55), 5, (0, 0, 0), -1)  # Left eye
    cv2.circle(img, (78, 55), 5, (0, 0, 0), -1)  # Right eye

    # Draw nose
    cv2.circle(img, (64, 70), 2, (255, 200, 150), -1)

    return img

def add_emotion_expression(img, emotion):
    """Add emotion-specific expression to the face"""
    img = img.copy()

    if emotion == 'happy':
        # Draw smile
        cv2.ellipse(img, (64, 85), (20, 10), 0, 0, 180, (0, 0, 0), 2)

    elif emotion == 'sad':
        # Draw frown
        cv2.ellipse(img, (64, 90), (20, 10), 0, 180, 360, (0, 0, 0), 2)

    elif emotion == 'surprise':
        # Draw open mouth
        cv2.circle(img, (64, 85), 8, (0, 0, 0), 2)

    elif emotion == 'angry':
        # Draw angry eyebrows and mouth
        cv2.line(img, (45, 45), (55, 42), (0, 0, 0), 2)  # Left eyebrow
        cv2.line(img, (73, 42), (83, 45), (0, 0, 0), 2)  # Right eyebrow
        cv2.ellipse(img, (64, 90), (15, 8), 0, 0, 180, (0, 0, 0), 2)  # Mouth

    elif emotion == 'upset':
        # Draw upset expression
        cv2.ellipse(img, (64, 92), (18, 12), 0, 180, 360, (0, 0, 0), 2)

    elif emotion == 'neutral':
        # Draw straight mouth
        cv2.line(img, (54, 85), (74, 85), (0, 0, 0), 2)

    return img

def augment_image(img):
    """Apply random augmentations to the image"""
    # Random horizontal flip
    if random.random() > 0.5:
        img = cv2.flip(img, 1)

    # Random rotation
    angle = random.uniform(-10, 10)
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
    img = cv2.warpAffine(img, M, (w, h))

    # Random brightness
    brightness = random.uniform(0.8, 1.2)
    img = np.clip(img * brightness, 0, 255).astype(np.uint8)

    # Random noise
    if random.random() > 0.5:
        noise = np.random.normal(0, 10, img.shape).astype(np.uint8)
        img = cv2.add(img, noise)

    # Random blur
    if random.random() > 0.7:
        img = cv2.GaussianBlur(img, (3, 3), 0)

    return img

def generate_dataset(base_dir, emotions, samples_per_emotion=500):
    """Generate synthetic dataset"""
    os.makedirs(base_dir, exist_ok=True)

    for emotion in emotions:
        emotion_dir = os.path.join(base_dir, emotion)
        os.makedirs(emotion_dir, exist_ok=True)

        print(f"Generating {samples_per_emotion} images for {emotion}...")

        for i in range(samples_per_emotion):
            # Create base face
            base_face = create_base_face()

            # Add emotion expression
            emotion_face = add_emotion_expression(base_face, emotion)

            # Apply augmentations
            augmented_face = augment_image(emotion_face)

            # Save image
            filename = f"{emotion}_{i:04d}.jpg"
            filepath = os.path.join(emotion_dir, filename)
            cv2.imwrite(filepath, augmented_face)

    print("Dataset generation completed!")

if __name__ == "__main__":
    emotions = ['happy', 'sad', 'surprise', 'angry', 'upset', 'neutral']
    base_dir = "../dataset/train"

    generate_dataset(base_dir, emotions, samples_per_emotion=500)
