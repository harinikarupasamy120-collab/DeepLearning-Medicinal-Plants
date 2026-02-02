"""
PlantMed - Medicinal Plant Identification Application
A professional, SaaS-quality web app for identifying medicinal plants.
"""

import streamlit as st
from PIL import Image
import io
import os
import base64
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
print(f"🔧 .env file loaded successfully")

def load_image_as_base64(image_path):
    """Load image and convert to base64 string."""
    try:
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    except Exception as e:
        print(f"Error loading image {image_path}: {e}")
        return ""

# Import custom modules
from styles import get_custom_css, render_header, render_result_card, render_disclaimer, render_error, render_empty_state
# from model_utils import PlantClassifier  # Commented out - using Gemini only
from gemini_utils import GeminiPlantIdentifier

# ===== Page Configuration =====
st.set_page_config(
    page_title="PlantMed - Professional Medicinal Plant Identifier",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ===== Inject Custom CSS =====
st.markdown(get_custom_css(), unsafe_allow_html=True)

# ===== Initialize Session State =====
# if 'classifier' not in st.session_state:
#     st.session_state.classifier = PlantClassifier()  # Commented out - using Gemini only

if 'gemini' not in st.session_state:
    # Get API key from Streamlit secrets or environment
    from gemini_utils import get_api_key
    api_key = get_api_key()
    if not api_key:
        print("⚠️  Gemini API key not found in Streamlit secrets or environment variables")
    st.session_state.gemini = GeminiPlantIdentifier(api_key.strip() if api_key else "")

if 'results' not in st.session_state:
    st.session_state.results = None

if 'image_bytes' not in st.session_state:
    st.session_state.image_bytes = None

if 'camera_active' not in st.session_state:
    st.session_state.camera_active = False


# ===== Header =====
# Load medical vector image
medical_vector_path = Path(__file__).parent / "medical_vector.png"
medical_vector_b64 = load_image_as_base64(medical_vector_path)

# Render header with image
header_html = render_header().replace("{base64_image}", medical_vector_b64)
st.markdown(header_html, unsafe_allow_html=True)


# ===== Image Input Section =====
st.markdown('<div class="custom-card">', unsafe_allow_html=True)
st.markdown('<div class="card-title">Capture or Upload Plant Image</div>', unsafe_allow_html=True)

# Tabs for different input methods
tab1, tab2 = st.tabs(["Upload Image", "Use Camera"])

uploaded_image = None

with tab1:
    uploaded_file = st.file_uploader(
        "Choose a plant image",
        type=["jpg", "jpeg", "png", "webp"],
        help="Upload a clear image of the plant you want to identify",
        label_visibility="collapsed"
    )
    if uploaded_file is not None:
        uploaded_image = uploaded_file.getvalue()

with tab2:
    if not st.session_state.camera_active:
        st.markdown(
            """
            <div style="text-align: center; padding: 2rem 1rem;">
                <p style="color: #6b7280; margin-bottom: 1rem;">Click the button below to activate your camera</p>
            </div>
            """, 
            unsafe_allow_html=True
        )
        if st.button("Use Camera", type="primary", help="Activate camera to take a photo"):
            st.session_state.camera_active = True
            st.rerun()
    else:
        camera_input = st.camera_input(
            "Take a photo",
            help="Use your device camera to capture a plant image",
            label_visibility="collapsed"
        )
        if camera_input is not None:
            uploaded_image = camera_input.getvalue()
            
        # Add option to stop camera
        if st.button("Stop Camera", help="Deactivate camera"):
            st.session_state.camera_active = False
            st.rerun()

st.markdown('</div>', unsafe_allow_html=True)


# ===== Image Preview =====
if uploaded_image:
    st.session_state.image_bytes = uploaded_image
    
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">Image Preview</div>', unsafe_allow_html=True)
    
    # Display the image
    image = Image.open(io.BytesIO(uploaded_image))
    st.image(image, width="stretch")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ===== Identify Button =====
    if st.button("Identify Plant", type="primary", use_container_width=True):
        st.session_state.results = None
        
        with st.spinner(""):
            # Show loading message
            loading_placeholder = st.empty()
            loading_placeholder.markdown(
                '<div class="loading-container"><div class="loading-text pulse">Analyzing plant image...</div></div>',
                unsafe_allow_html=True
            )
            
            results = {
                "gemini": None,
                "model": None
            }
            
            # Run Gemini identification (primary) - with error protection
            try:
                if st.session_state.gemini.is_configured:
                    loading_placeholder.markdown(
                        '<div class="loading-container"><div class="loading-text pulse">Getting AI analysis...</div></div>',
                        unsafe_allow_html=True
                    )
                    gemini_result = st.session_state.gemini.identify(uploaded_image)
                    if gemini_result.get("success"):
                        results["gemini"] = gemini_result
                        # Store partial results immediately so Gemini shows even if model fails
                        st.session_state.results = results.copy()
                        print("✅ Gemini identification successful")
                    else:
                        # Log detailed error information for developers
                        error_msg = gemini_result.get("error", "Unknown error")
                        print(f"❌ Gemini identification failed: {error_msg}")
                        if "raw_response" in gemini_result:
                            print(f"📝 Raw Gemini response: {gemini_result['raw_response'][:200]}...")
                        print(f"🔍 Full result: {gemini_result}")
                else:
                    print("⚠️  Gemini API key not configured")
            except Exception as e:
                print(f"💥 Exception in Gemini identification: {type(e).__name__}: {e}")
                import traceback
                print(f"📊 Full traceback: {traceback.format_exc()}")
            
            # # Run local model prediction (secondary) - with error protection
            # try:
            #     loading_placeholder.markdown(
            #         '<div class="loading-container"><div class="loading-text pulse">Running local analysis...</div></div>',
            #         unsafe_allow_html=True
            #     )
            #     if st.session_state.classifier.is_ready:
            #         model_result = st.session_state.classifier.predict(uploaded_image)
            #         if model_result and model_result.get("success"):
            #             results["model"] = model_result
            # except Exception as e:
            #     print(f"Local model prediction failed: {e}")
            
            # Clear loading message
            loading_placeholder.empty()
            
            # Store final results
            st.session_state.results = results


# ===== Results Section =====
if st.session_state.results:
    results = st.session_state.results
    
    st.markdown("---")
    st.markdown("### Identification Results")
    
    # Check if we have any results
    has_gemini = results.get("gemini") is not None
    has_model = results.get("model") is not None
    
    # Only show error if Gemini fails (local model failure is silent)
    if not has_gemini:
        st.markdown(render_error("Unable to identify the plant. Please try with a clearer image."), unsafe_allow_html=True)
    
    else:
        # Display Gemini results (primary) - always show if available
        if has_gemini:
            gemini = results["gemini"]
            
            # Use a clear, visible container
            st.success("Plant identified successfully! 🌱")
            
            # Plant name - make it prominent with colored background
            st.markdown(f"""
            <div style="background-color: #f0f9ff; padding: 20px; border-radius: 10px; border-left: 4px solid #10b981;">
                <h2 style="color: #065f46; margin: 0;">🌿 {gemini.get('plant_name', 'Unknown Plant')}</h2>
            </div>
            """, unsafe_allow_html=True)
            
            st.write("")  # spacing
            
            # Scientific name
            if gemini.get('scientific_name'):
                st.markdown(f"""
                <div style="background-color: #f8fafc; padding: 10px; border-radius: 5px;">
                    <p style="color: #374151; margin: 0;"><strong>Scientific name:</strong> <em style="color: #6b7280;">{gemini.get('scientific_name')}</em></p>
                </div>
                """, unsafe_allow_html=True)
                st.write("")
            
            # Confidence
            if gemini.get('confidence'):
                confidence = gemini.get('confidence')
                if confidence.lower() == 'high':
                    color = "#10b981"
                elif confidence.lower() == 'medium':
                    color = "#f59e0b"
                else:
                    color = "#ef4444"
                
                st.markdown(f"""
                <div style="background-color: #f8fafc; padding: 10px; border-radius: 5px;">
                    <p style="color: #374151; margin: 0;"><strong>Confidence level:</strong> <span style="color: {color}; font-weight: bold;">{confidence}</span></p>
                </div>
                """, unsafe_allow_html=True)
                st.write("")
            
            # Medicinal uses
            if gemini.get('medicinal_uses'):
                st.markdown(
                    '<span style="color: black; font-weight: 600;">💊 Medicinal Uses:</span>',
                    unsafe_allow_html=True
                )

                
                # Use simple bullet points with good contrast
                for usage in gemini.get('medicinal_uses', []):
                    st.markdown(f"""
                    <div style="background-color: #ffffff; padding: 8px; margin: 5px 0; border-left: 3px solid #10b981; border-radius: 3px;">
                        <span style="color: #1f2937; font-size: 16px;">• {usage}</span>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.write("")
            
            # Additional info
            if gemini.get('additional_info'):
                st.info(f"ℹ️ {gemini['additional_info']}")
            
            st.write("")  # Add some spacing
        
        # # Display model results (secondary)
        # if has_model:
        #     model = results["model"]
        #     
        #     # Create a simple usages list from model (it doesn't provide usages)
        #     model_usages = []
        #     
        #     st.markdown(
        #         render_result_card(
        #             plant_name=model.get("plant_name", "Unknown"),
        #             scientific_name=None,
        #             usages=model_usages,
        #             source="model",
        #             confidence=model.get("confidence")
        #         ),
        #         unsafe_allow_html=True
        #     )
        #     
        #     # Show top predictions if confidence is not high
        #     if model.get("confidence", 100) < 80 and model.get("top_predictions"):
        #         with st.expander("View other possible matches"):
        #             for pred in model["top_predictions"][1:]:  # Skip first (already shown)
        #                 st.markdown(f"- **{pred['name']}**: {pred['confidence']:.1f}%")
        
        # Disclaimer
        st.markdown(render_disclaimer(), unsafe_allow_html=True)

elif uploaded_image is None:
    # Show empty state
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown(render_empty_state(), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ===== Footer =====
st.markdown("""
<div style="text-align: center; padding: 2rem 0 1rem 0; color: #a3a3a3; font-size: 0.8125rem;">
    <p style="margin: 0;">Powered by AI • For educational purposes only</p>
</div>
""", unsafe_allow_html=True)

print(
"""
██████╗ ██╗      █████╗ ███╗   ██╗████████╗███╗   ███╗███████╗██████╗ 
██╔══██╗██║     ██╔══██╗████╗  ██║╚══██╔══╝████╗ ████║██╔════╝██╔══██╗
██████╔╝██║     ███████║██╔██╗ ██║   ██║   ██╔████╔██║█████╗  ██║  ██║
██╔═══╝ ██║     ██╔══██║██║╚██╗██║   ██║   ██║╚██╔╝██║██╔══╝  ██║  ██║
██║     ███████╗██║  ██║██║ ╚████║   ██║   ██║ ╚═╝ ██║███████╗██████╔╝
╚═╝     ╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝   ╚═╝   ╚═╝     ╚═╝╚══════╝╚═════╝
"""
)