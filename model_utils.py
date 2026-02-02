import os
import json
import numpy as np
from pathlib import Path
from PIL import Image
import io
import warnings

# 1. TOTAL SILENCE
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3' 
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
warnings.filterwarnings('ignore')

import tensorflow as tf

# 2. CONFIG
# We use the weights file because the .keras metadata is corrupted
WEIGHTS_PATH = Path(__file__).parent / "medicinal_plant.weights.h5"
LABELS_PATH = Path(__file__).parent / "labels.json"

def load_labels():
    try:
        with open(LABELS_PATH, 'r') as f:
            labels = json.load(f)
        return {int(k): v for k, v in labels.items()}
    except Exception:
        return {}

def load_model():
    """Manual architecture build to bypass corrupted .keras metadata."""
    try:
        # Recreate the exact architecture from your Colab
        base_model = tf.keras.applications.MobileNetV2(
            input_shape=(224, 224, 3),
            include_top=False,
            weights=None
        )
        
        # Use Functional API - this is more stable for weight loading
        inputs = tf.keras.Input(shape=(224, 224, 3))
        x = base_model(inputs)
        x = tf.keras.layers.GlobalAveragePooling2D()(x)
        x = tf.keras.layers.Dropout(0.2)(x)
        outputs = tf.keras.layers.Dense(40, activation="softmax")(x)
        
        model = tf.keras.Model(inputs, outputs)

        # LOAD WEIGHTS ONLY
        # skip_mismatch=True and by_name=True handles the 'Conv1' errors
        print(f"Syncing weights from {WEIGHTS_PATH.name}...")
        model.load_weights(str(WEIGHTS_PATH), by_name=True, skip_mismatch=True)
        
        return model
    except Exception as e:
        print(f"Manual Load Failed: {e}")
        return None

def predict_plant(model, image_bytes, labels):
    try:
        # Preprocess
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        img = img.resize((224, 224), Image.Resampling.LANCZOS)
        img_array = np.expand_dims(np.array(img, dtype=np.float32) / 255.0, axis=0)
        
        # Predict
        preds = model.predict(img_array, verbose=0)
        idx = np.argmax(preds[0])
        conf = float(preds[0][idx]) * 100
        
        # If confidence is exactly 2.5% (1/40), the weights didn't load
        if conf < 3.0:
            return {"success": False, "error": "Weights failed to sync. Predictions are random."}

        plant_name = labels.get(idx, "Unknown")
        return {
            "plant_name": plant_name.replace('_', ' ').title(),
            "confidence": conf,
            "success": True,
            "top_predictions": [
                {"name": labels.get(i, "Unknown").replace('_', ' ').title(), 
                 "confidence": float(preds[0][i]) * 100}
                for i in np.argsort(preds[0])[-3:][::-1]
            ]
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

class PlantClassifier:
    def __init__(self):
        self._model = None
        self._labels = None
        self._loaded = False
    
    def _ensure_loaded(self):
        if not self._loaded:
            self._labels = load_labels()
            self._model = load_model()
            self._loaded = True
        return self._model is not None
    
    def predict(self, image_bytes):
        if not self._ensure_loaded():
            return {"success": False, "error": "Model initialization failed."}
        return predict_plant(self._model, image_bytes, self._labels)

    @property
    def is_ready(self): return self._ensure_loaded()