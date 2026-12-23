from pathlib import Path

MODEL_DIR = Path(__file__).resolve().parent / "models"

from PIL import Image
import numpy as np
import tensorflow as tf
from tensorflow import keras

model = tf.keras.models.load_model(MODEL_DIR / "Pneumonia2.h5")

def preprocess_image(image):
    resized_image = image.resize((150, 150))
    img_array = np.array(resized_image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

def get_prediction(image_path):
    image = Image.open(image_path).convert('RGB')
    processed_image = preprocess_image(image)
    prediction = model.predict(processed_image)

    class_names = {
        0: "normal",
        1: "Pneumonia"
    }

    pred_class = class_names[int(np.round(prediction[0, 0]))]
    probability_percentage = str(round(prediction[0, 0] * 100, 2)) + "%"
    return f"{pred_class}           {probability_percentage}"
