# 🌿 Medicinal Plant Identifier

An advanced AI-powered web application that identifies medicinal plants from images and provides detailed information about their traditional and modern medicinal uses.

## Features

- **🔍 AI Plant Identification**: Uses deep learning to identify 40+ medicinal plants
- **📊 Confidence Scoring**: Provides accuracy percentages for identification
- **🏥 Medicinal Information**: Detailed traditional and modern medicinal uses
- **📱 Responsive Design**: Professional, production-ready UI
- **📄 Report Generation**: Download identification reports
- **🔒 Secure API Integration**: Safe handling of API keys

## Supported Plants

The model can identify 40 different medicinal plants including:
- Aloe Vera, Amla, Ashwagandha, Brahmi
- Neem, Tulasi, Mint, Curry Leaf
- Hibiscus, Rose, Jasmine, and many more...

## Setup Instructions

### 1. Clone/Download the Project
```bash
git clone <repository-url>
cd medicinal-plant-identifier
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Key

#### Option A: Using Streamlit Secrets (Recommended)
1. Edit `.streamlit/secrets.toml`
2. Replace `YOUR_GEMINI_API_KEY_HERE` with your actual Gemini API key
3. Get your API key from: https://makersuite.google.com/app/apikey

#### Option B: Using Environment Variables
```bash
export GENAI_API_KEY="your_api_key_here"  # On Windows: set GENAI_API_KEY=your_api_key_here
```

### 5. Run the Application
```bash
streamlit run app.py
```

## Project Structure

```
medicinal-plant-identifier/
├── app.py                      # Main Streamlit application
├── medicinal_plant_model.keras # Trained deep learning model
├── labels.json                 # Plant class labels
├── requirements.txt            # Python dependencies
├── .streamlit/
│   └── secrets.toml           # API key configuration
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## Model Information

- **Architecture**: MobileNetV2-based CNN
- **Input Size**: 224x224 RGB images
- **Classes**: 40 medicinal plant species
- **Framework**: TensorFlow/Keras

## Usage Guide

1. **Upload Image**: Click "Choose an image..." and select a clear photo of a medicinal plant
2. **View Results**: The AI will identify the plant and show confidence level
3. **Read Information**: Get detailed medicinal uses and benefits
4. **Download Report**: Save the identification report as a text file

## API Integration

The application integrates with Google's Gemini AI for generating medicinal information. Make sure to:
- Obtain a valid API key from Google AI Studio
- Configure the key in secrets.toml or environment variables
- Keep your API key secure and never commit it to version control

## Security Notes

- API keys are stored securely in secrets.toml (not tracked by git)
- Sensitive information is protected by .gitignore
- Follow security best practices for production deployment

## Troubleshooting

### Common Issues:

1. **"API key not found" error**
   - Ensure your API key is correctly set in secrets.toml
   - Verify the key is valid and has proper permissions

2. **Model loading issues**
   - Ensure `medicinal_plant_model.keras` is in the project directory
   - Check that the model file is not corrupted

3. **Import errors**
   - Verify all dependencies are installed: `pip install -r requirements.txt`
   - Use the correct virtual environment

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License. See LICENSE file for details.

## Disclaimer

⚠️ **Medical Disclaimer**: This application is for educational and informational purposes only. The information provided about medicinal plants should not be used as a substitute for professional medical advice. Always consult with qualified healthcare professionals before using any medicinal plants for treatment.

## Support

For issues and questions, please open an issue on the GitHub repository or contact the development team.

---

**Powered by Deep Learning & AI** 🤖🌿