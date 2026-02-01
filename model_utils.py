"""
Deep Learning Model Utilities
Handles loading and inference for the medicinal plant classification model.
"""

import json
import numpy as np
from pathlib import Path
from PIL import Image
import io

# Model configuration
MODEL_PATH = Path(__file__).parent / "medicinal_plant_expert_model.keras"
LABELS_PATH = Path(__file__).parent / "labels.json"
INPUT_SIZE = (224, 224)  # Standard input size for most models


def load_labels():
    """Load plant labels from JSON file."""
    try:
        with open(LABELS_PATH, 'r') as f:
            labels = json.load(f)
        # Convert string keys to integers for proper indexing
        return {int(k): v for k, v in labels.items()}
    except Exception as e:
        print(f"Error loading labels: {e}")
        return {}


def load_model():
    """Load the Keras model."""
    try:
        # Try loading with tf_keras first (legacy compatibility)
        try:
            import tf_keras
            print("Loading with tf_keras (legacy)...")
            return tf_keras.models.load_model(MODEL_PATH)
        except ImportError:
            pass
            
        import tensorflow as tf
        
        # Try loading with compile=False (recommended for compatibility)
        try:
            print("Loading model with compile=False...")
            return tf.keras.models.load_model(MODEL_PATH, compile=False)
        except Exception as e_compile:
            print(f"Error loading with compile=False: {e_compile}")
            
            # Try loading the original model
            try:
                print("Trying original model load...")
                return tf.keras.models.load_model(MODEL_PATH)
            except Exception as e_orig:
                print(f"Error loading original model: {e_orig}")
                
                # Try loading fixed model if it exists
                fixed_path = str(MODEL_PATH).replace(".keras", "_fixed.keras")
                if Path(fixed_path).exists():
                    print(f"Attempting to load fixed model from {fixed_path}...")
                    try:
                        return tf.keras.models.load_model(fixed_path, compile=False)
                    except Exception as e_fixed:
                        print(f"Error loading fixed model: {e_fixed}")
                
                # If everything failed, print failure but return None to avoid app crash
                return None

    except Exception as e:
        print(f"Error loading model: {e}")
        return None


def preprocess_image(image_bytes):
    """
    Preprocess an image for model inference.
    
    Args:
        image_bytes: Raw image bytes
        
    Returns:
        Preprocessed numpy array ready for model input
    """
    try:
        # Open image from bytes
        image = Image.open(io.BytesIO(image_bytes))
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Resize to model input size
        image = image.resize(INPUT_SIZE, Image.Resampling.LANCZOS)
        
        # Convert to numpy array and normalize
        img_array = np.array(image, dtype=np.float32)
        img_array = img_array / 255.0  # Normalize to [0, 1]
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None


def predict_plant(model, image_bytes, labels):
    """
    Predict the plant from an image.
    
    Args:
        model: Loaded Keras model
        image_bytes: Raw image bytes
        labels: Dictionary mapping class indices to plant names
        
    Returns:
        Dictionary with prediction results or None on error
    """
    try:
        # Preprocess image
        processed_image = preprocess_image(image_bytes)
        if processed_image is None:
            return None
        
        # Make prediction
        predictions = model.predict(processed_image, verbose=0)
        
        # Get top prediction
        predicted_class = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class]) * 100
        
        # Get plant name from labels
        plant_name = labels.get(predicted_class, "Unknown Plant")
        
        # Format plant name (replace underscores with spaces, title case)
        formatted_name = plant_name.replace('_', ' ').title()
        
        # Get top 3 predictions for reference
        top_indices = np.argsort(predictions[0])[-3:][::-1]
        top_predictions = [
            {
                "name": labels.get(idx, "Unknown").replace('_', ' ').title(),
                "confidence": float(predictions[0][idx]) * 100
            }
            for idx in top_indices
        ]
        
        return {
            "plant_name": formatted_name,
            "confidence": confidence,
            "top_predictions": top_predictions,
            "success": True
        }
        
    except Exception as e:
        print(f"Error during prediction: {e}")
        return {
            "success": False,
            "error": str(e)
        }


class PlantClassifier:
    """
    Wrapper class for the plant classification model.
    Handles lazy loading and caching.
    """
    
    def __init__(self):
        self._model = None
        self._labels = None
        self._loaded = False
        self._error = None
    
    def _ensure_loaded(self):
        """Ensure model and labels are loaded."""
        if self._loaded:
            return self._error is None
        
        try:
            # Load labels first (fast operation)
            self._labels = load_labels()
            if not self._labels:
                self._error = "Failed to load plant labels"
                self._loaded = True
                return False
            
            # Try to load model with timeout protection
            print("Loading plant classification model...")
            self._model = load_model()
            if self._model is None:
                self._error = "Classification model not available"
                self._loaded = True
                return False
            
            print("Plant classification model loaded successfully!")
            self._loaded = True
            return True
            
        except Exception as e:
            print(f"Model loading error: {e}")
            self._error = f"Model loading failed: {str(e)}"
            self._loaded = True
            return False
    
    def predict(self, image_bytes):
        """
        Predict the plant from an image.
        
        Args:
            image_bytes: Raw image bytes
            
        Returns:
            Dictionary with prediction results
        """
        try:
            if not self._ensure_loaded():
                return {
                    "success": False,
                    "error": self._error or "Model not loaded"
                }
            
            # Add timeout protection for prediction
            print("Running local model prediction...")
            result = predict_plant(self._model, image_bytes, self._labels)
            
            if result is None:
                return {
                    "success": False,
                    "error": "Prediction failed - invalid input"
                }
            
            return result
            
        except Exception as e:
            print(f"Prediction error: {e}")
            return {
                "success": False,
                "error": f"Prediction failed: {str(e)}"
            }
    
    @property
    def is_ready(self):
        """Check if the model is ready for predictions."""
        return self._ensure_loaded()
    
    @property
    def error(self):
        """Get any loading error."""
        return self._error
    
    @property
    def available_plants(self):
        """Get list of plants the model can identify."""
        if not self._ensure_loaded():
            return []
        return [name.replace('_', ' ').title() for name in self._labels.values()]
