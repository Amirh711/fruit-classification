from pathlib import Path

import joblib
import numpy as np
from PIL import Image


BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "knn_model.joblib"


def predict_fruit(image_path):

    saved_data = joblib.load(MODEL_PATH)

    model = saved_data["model"]
    image_size = saved_data["image_size"]

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    image = Image.open(image_path).convert("RGB")
    image = image.resize(
        image_size,
        Image.Resampling.BILINEAR
    )

    image_array = np.array(image, dtype=np.float32)
    image_array /= 255.0

    features = image_array.flatten().reshape(1, -1)

    prediction = model.predict(features)[0]

    probabilities = model.predict_proba(features)[0]

    print("\nFruit Classification Result")
    print("===========================")
    print("Predicted class:", prediction)

    print("\nClass probabilities:")

    for class_name, probability in zip(
        model.classes_,
        probabilities
    ):
        print(f"{class_name}: {probability * 100:.2f}%")


if __name__ == "__main__":

    import sys

    if len(sys.argv) != 2:
        print(
            "Usage: python predict_knn.py path_to_image"
        )
    else:
        predict_fruit(sys.argv[1])