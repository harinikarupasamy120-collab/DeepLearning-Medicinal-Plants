# 🌿 PlantMed - AI Medicinal Plant Identifier

AI-powered web application that identifies medicinal plants from images using Google Gemini AI.

## ✨ Features

- **🔍 AI Plant Recognition**: Instant plant identification using Google Gemini AI
- **💊 Medicinal Information**: Traditional and modern medicinal uses
- **📱 Modern UI**: Clean, responsive design
- **📷 Easy Upload**: Drag & drop or camera capture
- **🔒 Secure**: Environment variable API key handling

## 🏗️ Project Structure

```
plantmed/
├── app.py               # Main Streamlit application
├── gemini_utils.py      # Google Gemini AI integration
├── styles.py            # UI styling and components
├── .env                 # Environment variables (create from .env.example)
├── .env.example         # Environment template
├── .gitignore          # Git ignore rules
├── requirements.txt     # Dependencies
└── README.md           # This file
```

## 🔄 How It Works

```
1. Upload Image → 2. Gemini AI Analysis → 3. Display Results
     📷              🤖 Plant Recognition        🌿 Plant Info
                                                💊 Medicinal Uses
```

## 🚀 Setup

### Quick Setup (Automated)

**For Windows:**
```cmd
git clone <repository-url>
cd plantmed
./setup.bat
```

**For Mac/Linux:**
```bash
git clone <repository-url>
cd plantmed
chmod +x setup.sh
./setup.sh
```

**OR**

### Manual Setup

#### 1. Install
```bash
git clone <repository-url>
cd plantmed
python -m venv venv
# Activate virtual environment:
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

#### 2. Configure API Key
```bash
cp .env.example .env
# Edit .env and add your API key
```

Get API key: https://aistudio.google.com/app/api-keys

#### 3. Run
```bash
streamlit run app.py
```

Open http://localhost:8501

## 📱 Usage

1. **Upload** plant image (drag & drop or camera)
2. **Wait** for AI analysis (~2-5 seconds)
3. **View** plant name, scientific name, and medicinal uses

## 🔧 Files Overview

- **`app.py`** - Main app with Streamlit UI
- **`gemini_utils.py`** - Gemini AI integration
- **`styles.py`** - CSS styling
- **`requirements.txt`** - Only essential dependencies

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| API Key Error | Check `.env` file or Streamlit secrets have correct `GENAI_API_KEY` |
| Import Error | Run `pip install -r requirements.txt` |
| Image Error | Use JPG/PNG format only |

## ⚠️ Disclaimer

For educational use only. Not medical advice - consult healthcare professionals.

---

**Powered by Google Gemini AI** 🤖\n\n## 🚀 Deployment\n\n### Streamlit Cloud\n1. Fork/Clone this repository to your GitHub\n2. Connect to Streamlit Cloud at share.streamlit.io\n3. Deploy your app and add secrets:\n   - Go to App settings → Secrets\n   - Add: GENAI_API_KEY = \"your_api_key_here\"\n4. Done! Your app is live\n\n### Local Development\n- Use .env file (created by setup scripts)\n- Or use .streamlit/secrets.toml for local testing