"""
Cat vs Dog Classifier
=====================
Uses a pre-trained MobileNetV2 neural network (trained on ImageNet)
to classify whether an image contains a cat or a dog.

Requirements:
    pip install tensorflow pillow numpy

Usage:
    python cat_dog_classifier.py
    python cat_dog_classifier.py --image path/to/your/image.jpg
"""

import sys
import os
import argparse
import warnings

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
warnings.filterwarnings('ignore')

import numpy as np
from PIL import Image

# ---------------------------------------------------------------------------
# ImageNet class indices for cats and dogs
# Cats: 281-285 (tabby, tiger cat, Persian cat, Siamese cat, Egyptian cat)
# Dogs: 151-268 (various dog breeds - 118 breeds total in ImageNet)
# ---------------------------------------------------------------------------
CAT_INDICES = set(range(281, 286))
DOG_INDICES = set(range(151, 269))


def load_model():
    """Load pre-trained MobileNetV2 model (downloads ~14 MB weights on first run)."""
    import tensorflow as tf
    print("  Loading MobileNetV2 weights (downloads ~14 MB on first run)...", end='', flush=True)
    model = tf.keras.applications.MobileNetV2(weights='imagenet')
    print(" ready.\n")
    return model


def preprocess_image(image_path: str):
    """Load and preprocess image for MobileNetV2 (224x224 input)."""
    from tensorflow.keras.preprocessing import image as kimage
    from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

    img = kimage.load_img(image_path, target_size=(224, 224))
    arr = kimage.img_to_array(img)
    arr = np.expand_dims(arr, axis=0)
    arr = preprocess_input(arr)   # scales pixel values to [-1, 1]
    return arr


def classify_image(model, image_path: str) -> dict:
    """
    Run inference and return a structured result dict:
        label            : 'Cat' | 'Dog' | 'Unknown'
        confidence       : float (0-100), relative confidence within cat/dog space
        overall_score    : float (0-100), combined cat+dog probability mass
        cat_score        : float (0-100)
        dog_score        : float (0-100)
        top_predictions  : list of (name, pct) tuples - top-5 ImageNet labels
    """
    from tensorflow.keras.applications.mobilenet_v2 import decode_predictions

    arr       = preprocess_image(image_path)
    raw_preds = model.predict(arr, verbose=0)[0]   # shape (1000,)

    cat_score = float(sum(raw_preds[i] for i in CAT_INDICES))
    dog_score = float(sum(raw_preds[i] for i in DOG_INDICES))
    total     = cat_score + dog_score

    decoded   = decode_predictions(raw_preds[np.newaxis], top=5)[0]
    top_preds = [(name.replace('_', ' ').title(), float(score) * 100)
                 for (_, name, score) in decoded]

    base = {
        'cat_score':       round(cat_score * 100, 2),
        'dog_score':       round(dog_score * 100, 2),
        'overall_score':   round(total * 100, 2),
        'top_predictions': top_preds,
    }

    if total < 0.05:
        return {**base, 'label': 'Unknown', 'confidence': round((1 - total) * 100, 1)}

    if cat_score >= dog_score:
        return {**base, 'label': 'Cat', 'confidence': round(cat_score / total * 100, 1)}
    else:
        return {**base, 'label': 'Dog', 'confidence': round(dog_score / total * 100, 1)}


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def print_banner():
    print(r"""
  +---------------------------------------------+
  |       Cat vs Dog Neural Classifier           |
  |   MobileNetV2  .  ImageNet  .  TensorFlow   |
  +---------------------------------------------+
""")


def progress_bar(pct: float, width: int = 28) -> str:
    filled = int(round(pct / 100 * width))
    return '[' + '#' * filled + '-' * (width - filled) + ']'


def print_result(result: dict, image_path: str):
    label      = result['label']
    confidence = result['confidence']
    cat_pct    = result['cat_score']
    dog_pct    = result['dog_score']
    overall    = result['overall_score']

    print(f"\n  File   : {os.path.basename(image_path)}")
    print("  " + "-" * 45)

    if label == 'Cat':
        print(f"\n  [CAT]  This is a CAT  -  {confidence:.1f}% confident\n")
    elif label == 'Dog':
        print(f"\n  [DOG]  This is a DOG  -  {confidence:.1f}% confident\n")
    else:
        print(f"\n  [???]  Could not detect a cat or dog in this image.\n")
        print("  Tip: Use a clear photo where the animal fills most of the frame.\n")

    print(f"  Cat  {progress_bar(cat_pct)} {cat_pct:5.1f}%")
    print(f"  Dog  {progress_bar(dog_pct)} {dog_pct:5.1f}%")
    print(f"\n  Combined animal score : {overall:.1f}%")

    print(f"\n  Top ImageNet predictions:")
    for i, (name, score) in enumerate(result['top_predictions'], 1):
        print(f"    {i}. {name:<30} {score:5.2f}%")
    print()


def validate_image_path(path: str) -> bool:
    if not os.path.isfile(path):
        print(f"  File not found: '{path}'\n")
        return False
    _, ext = os.path.splitext(path.lower())
    supported = ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.tiff', '.tif')
    if ext not in supported:
        print(f"  Unsupported format '{ext}'. Supported: JPG, PNG, BMP, GIF, WEBP.\n")
        return False
    return True


def get_image_path_from_user() -> str:
    while True:
        try:
            raw = input("  Enter image path (or 'q' to quit): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  Exiting.")
            sys.exit(0)
        path = raw.strip('"').strip("'")
        if path.lower() in ('q', 'quit', 'exit'):
            print("\n  Goodbye!\n")
            sys.exit(0)
        if validate_image_path(path):
            return path


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description='Classify an image as a Cat or Dog using MobileNetV2.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Example:\n  python cat_dog_classifier.py --image my_pet.jpg"
    )
    parser.add_argument('--image', '-i', type=str, default=None,
                        help='Path to image file (will prompt interactively if omitted)')
    args = parser.parse_args()

    print_banner()
    model = load_model()

    first_image = args.image

    while True:
        if first_image is not None:
            if not validate_image_path(first_image):
                first_image = None
                continue
            image_path = first_image
            first_image = None
        else:
            image_path = get_image_path_from_user()

        print(f"\n  Analysing image...", end='', flush=True)
        try:
            result = classify_image(model, image_path)
            print(" done.")
            print_result(result, image_path)
        except Exception as exc:
            print(f"\n  Error processing image: {exc}\n")

        try:
            again = input("  Classify another image? [y/N]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if again not in ('y', 'yes'):
            print("\n  Goodbye!\n")
            break


if __name__ == '__main__':
    main()