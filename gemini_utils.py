"""
Gemini API Integration
Handles plant identification and medicinal information retrieval using Gemini Vision.
"""

from google import genai
from google.genai import types
from PIL import Image
import io
import streamlit as st
import os
from dotenv import load_dotenv  # Ensure environment variables are loaded

load_dotenv(override=True)


def get_api_key():
    """
    Get API key from Streamlit secrets (for cloud deployment) or environment variables (for local development).
    
    Returns:
        str: API key or empty string if not found
    """
    try:
        # Try Streamlit secrets first (for Streamlit Cloud deployment)
        if hasattr(st, 'secrets') and 'GENAI_API_KEY' in st.secrets and st.secrets['GENAI_API_KEY'] != "":
            print('getting api key from streamlit secrets')
            return st.secrets['GENAI_API_KEY']
    except Exception:
        print('fuck you')
        pass
    
    # Fallback to environment variable (for local development)
    return os.getenv('GENAI_API_KEY', '')


# Gemini prompt for plant identification - JSON format
IDENTIFICATION_PROMPT = """You are a botanical expert specializing in medicinal plants. Analyze this image and identify the plant shown.

You MUST respond in valid JSON format only. No additional text before or after the JSON.

Response format:
{
  "plant_name": "Common name of the plant",
  "scientific_name": "Scientific/botanical name or null if unknown",
  "confidence": "High", "Medium", or "Low",
  "medicinal_uses": [
    "First medicinal use or health benefit",
    "Second medicinal use or health benefit",
    "Third medicinal use or health benefit"
  ],
  "additional_info": "One sentence about traditional use or interesting fact, or null"
}

Example response for Neem leaves:
{
  "plant_name": "Neem",
  "scientific_name": "Azadirachta indica",
  "confidence": "High",
  "medicinal_uses": [
    "Antibacterial and antifungal properties",
    "Skin condition treatment",
    "Oral health and dental care",
    "Natural pesticide and insect repellent"
  ],
  "additional_info": "Widely used in traditional Ayurvedic medicine for over 4000 years"
}

Example response if plant cannot be identified:
{
  "plant_name": "Unidentified Plant",
  "scientific_name": null,
  "confidence": "Low",
  "medicinal_uses": [],
  "additional_info": "Image quality insufficient for accurate identification"
}

Guidelines:
- Use clear, simple language suitable for general audiences
- Focus on well-documented traditional uses
- Do not make medical claims or prescriptions
- If you cannot identify the plant, use "Unidentified Plant" as plant_name
- Always return valid JSON format
"""


def configure_gemini(api_key):
    """Check if Gemini API key is valid."""
    return bool(api_key)


def parse_gemini_response(response_text):
    """Parse JSON response from Gemini."""
    import json
    
    result = {
        "plant_name": None,
        "scientific_name": None,
        "confidence": None,
        "medicinal_uses": [],
        "additional_info": None,
        "raw_response": response_text
    }
    
    try:
        # Clean the response text - remove any markdown formatting
        clean_text = response_text.strip()
        
        # Remove markdown code blocks if present
        if clean_text.startswith('```json'):
            clean_text = clean_text[7:]  # Remove ```json
        if clean_text.startswith('```'):
            clean_text = clean_text[3:]  # Remove ```
        if clean_text.endswith('```'):
            clean_text = clean_text[:-3]  # Remove ending ```
        
        clean_text = clean_text.strip()
        
        # Parse JSON
        data = json.loads(clean_text)
        
        # Extract data with validation
        result["plant_name"] = data.get("plant_name", "").strip() or None
        result["scientific_name"] = data.get("scientific_name") if data.get("scientific_name") != "null" else None
        result["confidence"] = data.get("confidence", "").strip() or None
        result["medicinal_uses"] = data.get("medicinal_uses", []) if isinstance(data.get("medicinal_uses"), list) else []
        result["additional_info"] = data.get("additional_info") if data.get("additional_info") != "null" else None
        
        return result
        
    except json.JSONDecodeError as e:
        print(f"❌ JSON parse error: {e}")
        print(f"📝 Full response text length: {len(response_text)} characters")
        print(f"📝 First 500 characters: {response_text[:500]}")
        print(f"📝 Last 200 characters: {response_text[-200:]}")
        print(f"🔍 Looking for JSON markers in response...")
        
        # Fallback: try to extract plant name from raw text
        lines = response_text.split('\n')
        for line in lines:
            line = line.strip().lower()
            if 'neem' in line or 'aloe' in line or 'mint' in line or 'tulsi' in line or 'ginger' in line:
                # Extract common plant names as fallback
                for plant in ['neem', 'aloe', 'mint', 'tulsi', 'ginger', 'turmeric', 'basil']:
                    if plant in line:
                        result["plant_name"] = plant.title()
                        break
                break
        
        return result
        
    except Exception as e:
        print(f"💥 Unexpected error parsing Gemini response: {type(e).__name__}: {e}")
        print(f"📝 Response text: {response_text[:300]}...")
        import traceback
        print(f"📊 Traceback: {traceback.format_exc()}")
        return result


def identify_plant_with_gemini(image_bytes, api_key):
    """Identify a plant using Gemini Vision - Clean working version"""
    try:
        # Create the client
        client = genai.Client(api_key=api_key)
        
        # Prepare image input
        image_part = types.Part.from_bytes(
            data=image_bytes,
            mime_type="image/jpeg"
        )
        
        # Call the model
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[image_part, IDENTIFICATION_PROMPT],
        )
        
        if not response or not response.text:
            print("❌ Empty or null response from Gemini API")
            print(f"🔍 Response object: {response}")
            return {
                "success": False,
                "error": "Empty response from Gemini"
            }
        
        # Parse the response
        parsed = parse_gemini_response(response.text)
        
        # Check if we got valid identification
        if not parsed["plant_name"]:
            print("❌ No valid plant name found in Gemini response")
            print(f"📝 Parsed data: {parsed}")
            print(f"📝 Raw response: {response.text[:300]}...")
            return {
                "success": False,
                "error": "Could not identify the plant from the image",
                "raw_response": response.text
            }
        
        print(f"✅ Successfully identified plant: {parsed['plant_name']}")
        print(f"🔬 Scientific name: {parsed['scientific_name']}")
        print(f"📊 Confidence: {parsed['confidence']}")
        print(f"💊 Found {len(parsed['medicinal_uses'])} medicinal uses")
        
        return {
            "success": True,
            "plant_name": parsed["plant_name"],
            "scientific_name": parsed["scientific_name"],
            "confidence": parsed["confidence"],
            "medicinal_uses": parsed["medicinal_uses"],
            "additional_info": parsed["additional_info"]
        }
        
    except Exception as e:
        print(f"💥 Gemini API Exception: {type(e).__name__}: {e}")
        import traceback
        print(f"📊 Full traceback: {traceback.format_exc()}")
        print(f"🔑 API Key present: {'Yes' if api_key else 'No'}")
        print(f"📏 Image size: {len(image_bytes)} bytes")
        return {
            "success": False,
            "error": f"API Error: {str(e)}"
        }


class GeminiPlantIdentifier:
    """Clean wrapper class for Gemini plant identification."""
    
    def __init__(self, api_key):
        self.api_key = api_key
    
    def identify(self, image_bytes):
        """Identify a plant from image bytes."""
        if not self.api_key:
            return {
                "success": False,
                "error": "Gemini API key not configured"
            }
        
        return identify_plant_with_gemini(image_bytes, self.api_key)
    
    @property
    def is_configured(self):
        """Check if API key is available."""
        return bool(self.api_key)