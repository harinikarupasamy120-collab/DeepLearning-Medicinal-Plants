"""
Custom CSS Styling Module
Professional, SaaS-quality styling that overrides Streamlit defaults.
"""

def get_custom_css():
    """Returns custom CSS for professional UI styling."""
    return """
    <style>
    /* ===== Google Fonts ===== */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* ===== Root Variables ===== */
    :root {
        --primary-green: #0f7b68;
        --primary-green-light: #10b981;
        --primary-green-dark: #065f46;
        --accent-blue: #3b82f6;
        --accent-blue-light: #60a5fa;
        --bg-primary: #ffffff;
        --bg-secondary: #f8fafc;
        --bg-tertiary: #f1f5f9;
        --bg-card: #ffffff;
        --text-primary: #0f172a;
        --text-secondary: #475569;
        --text-muted: #64748b;
        --border-light: #e2e8f0;
        --border-medium: #cbd5e1;
        --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
        --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
        --radius-sm: 6px;
        --radius-md: 8px;
        --radius-lg: 12px;
        --radius-xl: 16px;
        --transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
        --max-content-width: 1200px;
        --container-padding: 2rem;
    }
    
    /* ===== Global Resets ===== */
    .stApp {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 50%, #f1f5f9 100%);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        min-height: 100vh;
    }
    
    .main .block-container {
        max-width: var(--max-content-width);
        padding: var(--container-padding);
        margin: 0 auto;
    }
    
    /* Hide Streamlit defaults */
    #MainMenu, footer, header {
        visibility: hidden;
    }
    
    .stDeployButton {
        display: none !important;
    }
    
    .stApp > div:first-child {
        padding-top: 0;
    }
    
    /* ===== Header Styling ===== */
    .app-header {
        background: linear-gradient(135deg, var(--bg-card) 0%, var(--bg-secondary) 100%);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-xl);
        padding: 2rem 2.5rem;
        margin-bottom: 2rem;
        box-shadow: var(--shadow-lg);
        position: relative;
        overflow: hidden;
    }
    
    .app-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, var(--primary-green) 0%, var(--accent-blue) 50%, var(--primary-green-light) 100%);
    }
    
    .header-content {
        display: grid;
        grid-template-columns: 1fr 300px;
        align-items: center;
        gap: 2rem;
    }
    
    .header-text {
        text-align: left;
    }
    
    .header-image {
        display: flex;
        justify-content: center;
        align-items: center;
    }
    
    .medical-vector {
        max-width: 300px;
        width: 100%;
        height: auto;
        opacity: 0.9;
        transition: var(--transition);
        border-radius: var(--radius-md);
    }
    
    .medical-vector:hover {
        opacity: 1;
        transform: scale(1.02);
    }
    
    .app-header h1 {
        font-size: 2.25rem;
        font-weight: 800;
        color: var(--text-primary);
        margin: 0 0 0.5rem 0;
        letter-spacing: -0.025em;
    }
    
    .brand-text {
        background: linear-gradient(135deg, var(--primary-green) 0%, var(--accent-blue) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .brand-subtitle {
        font-weight: 400;
        color: var(--text-muted);
        font-size: 0.85em;
    }
    
    .app-header .subtitle {
        font-size: 1rem;
        color: var(--text-secondary);
        margin: 0;
        font-weight: 400;
        line-height: 1.5;
    }
    
    /* ===== Result Cards ===== */
    .result-card {
        background: var(--bg-card);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-xl);
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow: var(--shadow-lg);
        position: relative;
        overflow: hidden;
        transition: var(--transition);
    }
    
    .result-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, var(--primary-green) 0%, var(--accent-blue) 100%);
    }
    
    .result-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-xl);
    }
    
    .result-card.primary {
        background: linear-gradient(135deg, #ffffff 0%, #f0fdf4 100%);
        border-color: var(--primary-green-light);
    }
    
    .result-card.secondary {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        border-color: var(--border-medium);
    }
    
    .result-source {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        padding: 0.5rem 1rem;
        border-radius: 9999px;
        margin-bottom: 1.5rem;
        position: relative;
    }
    
    .result-source.gemini {
        background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%);
        color: var(--primary-green-dark);
        border: 1px solid var(--primary-green-light);
    }
    
    .result-source.model {
        background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
        color: #475569;
        border: 1px solid var(--border-medium);
    }
    
    .plant-name {
        font-size: 2rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.75rem;
        line-height: 1.2;
        letter-spacing: -0.025em;
    }
    
    .scientific-name {
        font-size: 1.125rem;
        color: var(--text-secondary);
        font-style: italic;
        margin-bottom: 1.5rem;
        font-weight: 400;
    }
    
    .confidence-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 0.875rem;
        font-weight: 600;
        padding: 0.625rem 1.25rem;
        border-radius: var(--radius-lg);
        margin-bottom: 1.5rem;
        border: 1px solid;
    }
    
    .confidence-high {
        background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%);
        color: #166534;
        border-color: #22c55e;
    }
    
    .confidence-medium {
        background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
        color: #92400e;
        border-color: #f59e0b;
    }
    
    .confidence-low {
        background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
        color: #991b1b;
        border-color: #ef4444;
    }
    
    /* ===== Usage Section ===== */
    .usage-section {
        margin-top: 1.5rem;
        padding: 1.25rem;
        background: rgba(240, 253, 244, 0.3);
        border-radius: var(--radius-lg);
        border: 1px solid rgba(16, 185, 129, 0.2);
    }
    
    .usage-title {
        font-size: 0.875rem;
        font-weight: 700;
        color: var(--primary-green-dark);
        margin-bottom: 1rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .usage-title::before {
        content: '';
        width: 4px;
        height: 4px;
        background: var(--primary-green);
        border-radius: 50%;
    }
    
    .usage-list {
        list-style: none;
        padding: 0;
        margin: 0;
        display: grid;
        gap: 0.75rem;
    }
    
    .usage-list li {
        position: relative;
        padding-left: 1.75rem;
        color: var(--text-secondary);
        font-size: 0.9375rem;
        line-height: 1.6;
        background: var(--bg-card);
        padding: 0.75rem 0.75rem 0.75rem 2rem;
        border-radius: var(--radius-md);
        border: 1px solid var(--border-light);
        transition: var(--transition);
    }
    
    .usage-list li:hover {
        background: #f0fdf4;
        border-color: var(--primary-green-light);
        transform: translateX(4px);
    }
    
    .usage-list li::before {
        content: '✓';
        position: absolute;
        left: 0.75rem;
        top: 0.75rem;
        width: 18px;
        height: 18px;
        background: var(--primary-green);
        color: white;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.75rem;
        font-weight: bold;
    }
    
    /* ===== Buttons ===== */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary-green) 0%, var(--primary-green-dark) 100%);
        color: white;
        border: none;
        border-radius: var(--radius-lg);
        padding: 1rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        cursor: pointer;
        transition: var(--transition);
        box-shadow: var(--shadow-md);
        width: 100%;
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
        transition: left 0.5s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-lg);
        background: linear-gradient(135deg, var(--primary-green-light) 0%, var(--primary-green) 100%);
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:active {
        transform: translateY(0);
        box-shadow: var(--shadow-md);
    }
    
    .stButton > button:focus {
        outline: 2px solid var(--accent-blue);
        outline-offset: 2px;
    }
    
    /* ===== File Uploader ===== */
    .stFileUploader {
        border: 2px dashed var(--border-medium);
        border-radius: var(--radius-md);
        padding: 1.5rem;
        background: var(--bg-secondary);
        transition: var(--transition);
    }
    
    .stFileUploader:hover {
        border-color: var(--primary-green);
        background: #f0fdf4;
    }
    
    .stFileUploader label {
        font-family: 'Inter', sans-serif !important;
        color: var(--text-secondary) !important;
    }
    
    /* ===== Camera Input ===== */
    .stCameraInput {
        border-radius: var(--radius-md);
        overflow: hidden;
    }
    
    .stCameraInput > div {
        border: 2px dashed var(--border-medium);
        border-radius: var(--radius-md);
        background: #fafafa;
    }
    
    /* ===== Tabs ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        background: var(--bg-secondary);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-lg);
        padding: 0.25rem;
        margin-bottom: 1rem;
        box-shadow: var(--shadow-sm);
    }
    
    .stTabs [data-baseweb="tab"] {
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        font-size: 0.875rem;
        color: var(--text-muted);
        padding: 0.75rem 1.5rem;
        background: transparent;
        border: none;
        border-radius: var(--radius-md);
        transition: var(--transition);
        position: relative;
        margin: 0;
        flex: 1;
        text-align: center;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        color: var(--text-primary);
        background: rgba(15, 123, 104, 0.1);
    }
    
    .stTabs [aria-selected="true"] {
        color: var(--primary-green) !important;
        background: var(--bg-card) !important;
        font-weight: 600;
        box-shadow: var(--shadow-sm);
        border: 1px solid var(--border-light) !important;
    }
    
    .stTabs [data-baseweb="tab-panel"] {
        padding-top: 1rem;
    }
    
    /* ===== Spinner ===== */
    .stSpinner > div {
        border-top-color: var(--primary-green) !important;
    }
    
    /* ===== Image Preview ===== */
    .image-preview {
        border-radius: var(--radius-md);
        overflow: hidden;
        border: 1px solid var(--border-light);
        box-shadow: var(--shadow-sm);
    }
    
    .image-preview img {
        width: 100%;
        height: auto;
        display: block;
    }
    
    /* ===== Disclaimer ===== */
    .disclaimer {
        background: #fffbeb;
        border: 1px solid #fcd34d;
        border-radius: var(--radius-sm);
        padding: 0.875rem 1rem;
        margin-top: 1.5rem;
        font-size: 0.8125rem;
        color: #92400e;
        display: flex;
        align-items: flex-start;
        gap: 0.5rem;
    }
    
    .disclaimer-icon {
        flex-shrink: 0;
        margin-top: 0.125rem;
    }
    
    /* ===== Loading State ===== */
    .loading-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 4rem 2rem;
        text-align: center;
        background: linear-gradient(135deg, var(--bg-secondary) 0%, var(--bg-tertiary) 100%);
        border-radius: var(--radius-xl);
        border: 1px solid var(--border-light);
        margin: 2rem 0;
    }
    
    .loading-text {
        color: var(--text-secondary);
        font-size: 1.125rem;
        font-weight: 500;
        margin-top: 1rem;
    }
    
    /* ===== Error State ===== */
    .error-card {
        background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
        border: 1px solid #fca5a5;
        border-radius: var(--radius-lg);
        padding: 1.5rem;
        color: #991b1b;
        display: flex;
        align-items: flex-start;
        gap: 1rem;
        box-shadow: var(--shadow-md);
    }
    
    .error-card .error-icon {
        flex-shrink: 0;
        width: 24px;
        height: 24px;
        background: #dc2626;
        color: white;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        font-size: 0.875rem;
    }
    
    .error-card .error-message {
        font-size: 0.9375rem;
        line-height: 1.6;
        font-weight: 500;
    }
    
    /* ===== Disclaimer ===== */
    .disclaimer {
        background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
        border: 1px solid #fbbf24;
        border-radius: var(--radius-lg);
        padding: 1.25rem 1.5rem;
        margin-top: 2rem;
        font-size: 0.875rem;
        color: #92400e;
        display: flex;
        align-items: flex-start;
        gap: 0.75rem;
        box-shadow: var(--shadow-sm);
    }
    
    .disclaimer-icon {
        flex-shrink: 0;
        width: 20px;
        height: 20px;
        background: #f59e0b;
        color: white;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        font-size: 0.75rem;
        margin-top: 0.125rem;
    }
    
    /* ===== Empty State ===== */
    .empty-state {
        text-align: center;
        padding: 4rem 2rem;
        color: var(--text-muted);
        background: linear-gradient(135deg, var(--bg-secondary) 0%, var(--bg-tertiary) 100%);
        border-radius: var(--radius-xl);
        border: 1px dashed var(--border-medium);
        margin: 2rem 0;
    }
    
    .empty-state-icon {
        font-size: 3.5rem;
        margin-bottom: 1.5rem;
        opacity: 0.6;
        color: var(--primary-green);
    }
    
    .empty-state-text {
        font-size: 1.25rem;
        margin-bottom: 0.75rem;
        font-weight: 600;
        color: var(--text-primary);
    }
    
    .empty-state-hint {
        font-size: 0.9375rem;
        opacity: 0.8;
        line-height: 1.6;
        max-width: 400px;
        margin: 0 auto;
    }
    
    /* ===== Responsive Design ===== */
    @media (max-width: 1200px) {
        .main .block-container {
            max-width: 900px;
            padding: 1.5rem;
        }
    }
    
    @media (max-width: 768px) {
        :root {
            --container-padding: 1rem;
        }
        
        .main .block-container {
            padding: var(--container-padding);
        }
        
        .app-header {
            padding: 1.5rem 1rem;
            margin-bottom: 1.5rem;
        }
        
        .header-content {
            grid-template-columns: 1fr;
            text-align: center;
            gap: 1.5rem;
        }
        
        .header-text {
            text-align: center;
        }
        
        .medical-vector {
            max-width: 250px;
        }
        
        .app-header h1 {
            font-size: 1.75rem;
        }
        
        .app-header .subtitle {
            font-size: 0.9rem;
        }
        
        .custom-card {
            padding: 1rem;
            margin-bottom: 1rem;
        }
        
        .result-card {
            padding: 1rem;
        }
        
        .plant-name {
            font-size: 1.5rem;
        }
        
        .stButton > button {
            padding: 0.875rem 1.5rem;
            font-size: 0.95rem;
        }
        
        .card-title {
            font-size: 1rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            padding: 0.75rem 1rem;
            font-size: 0.875rem;
        }
    }
    
    @media (max-width: 480px) {
        :root {
            --container-padding: 0.75rem;
        }
        
        .app-header {
            padding: 1rem 0.75rem;
        }
        
        .header-content {
            gap: 1rem;
        }
        
        .medical-vector {
            max-width: 200px;
        }
        
        .app-header h1 {
            font-size: 1.5rem;
        }
        
        .app-header .subtitle {
            font-size: 0.85rem;
        }
        
        .custom-card {
            padding: 0.875rem;
        }
        
        .result-card {
            padding: 0.875rem;
        }
        
        .plant-name {
            font-size: 1.25rem;
        }
        
        .stButton > button {
            padding: 0.75rem 1rem;
            font-size: 0.9rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            padding: 0.625rem 0.75rem;
            font-size: 0.8rem;
        }
    }
    
    /* ===== Large Screen Optimizations ===== */
    @media (min-width: 1400px) {
        .main .block-container {
            max-width: var(--max-content-width);
            padding: 3rem;
        }
        
        .app-header {
            padding: 3rem 4rem;
        }
        
        .app-header h1 {
            font-size: 2.5rem;
        }
        
        .header-content {
            grid-template-columns: 1fr 350px;
            gap: 3rem;
        }
        
        .medical-vector {
            max-width: 350px;
        }
        
        .custom-card {
            padding: 2rem;
        }
        
        .result-card {
            padding: 2rem;
        }
    }
    
    /* ===== Animations ===== */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.3s ease forwards;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    .pulse {
        animation: pulse 1.5s ease-in-out infinite;
    }
    
    /* ===== Footer ===== */
    .footer {
        background: linear-gradient(135deg, var(--bg-card) 0%, var(--bg-secondary) 100%);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-xl);
        margin-top: 3rem;
        overflow: hidden;
    }
    
    .footer-content {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 2rem;
        padding: 2rem;
    }
    
    .footer-section h4 {
        font-size: 1rem;
        font-weight: 600;
        color: var(--text-primary);
        margin: 0 0 0.75rem 0;
    }
    
    .footer-section p {
        font-size: 0.875rem;
        color: var(--text-secondary);
        line-height: 1.6;
        margin: 0;
    }
    
    .footer-bottom {
        background: var(--bg-tertiary);
        padding: 1rem 2rem;
        border-top: 1px solid var(--border-light);
        text-align: center;
    }
    
    .footer-bottom p {
        font-size: 0.8125rem;
        color: var(--text-muted);
        margin: 0;
    }
    
    @media (max-width: 768px) {
        .footer-content {
            grid-template-columns: 1fr;
            gap: 1.5rem;
            padding: 1.5rem;
        }
        
        .footer-bottom {
            padding: 1rem;
        }
    }
    </style>
    """


def render_header():
    """Returns HTML for the app header."""
    return """
    <div class="app-header">
        <div class="header-content">
            <div class="header-text">
                <h1><span class="brand-text">PlantMed</span> <span class="brand-subtitle">Professional</span></h1>
                <div class="subtitle">Advanced AI-powered medicinal plant identification and analysis platform</div>
            </div>
            <div class="header-image">
                <img src="data:image/png;base64,{base64_image}" alt="Medical Vector" class="medical-vector">
            </div>
        </div>
    </div>
    """


def render_result_card(plant_name, scientific_name, usages, source="gemini", confidence=None):
    """Renders a result card with plant information."""
    import html
    
    source_class = "gemini" if source == "gemini" else "model"
    source_label = "AI Identification" if source == "gemini" else "Local Model Analysis"
    card_class = "primary" if source == "gemini" else "secondary"
    
    confidence_html = ""
    if confidence is not None:
        if confidence >= 80:
            conf_class = "confidence-high"
        elif confidence >= 50:
            conf_class = "confidence-medium"
        else:
            conf_class = "confidence-low"
        confidence_html = f'<div class="confidence-badge {conf_class}">Confidence: {confidence:.1f}%</div>'
    
    usages_html = ""
    if usages:
        # Properly escape HTML in user content and construct safe HTML
        safe_items = []
        for usage in usages:
            # Escape any HTML in the usage text
            safe_usage = html.escape(str(usage))
            safe_items.append(f"<li>{safe_usage}</li>")
        
        items = "".join(safe_items)
        usages_html = f"""
        <div class="usage-section">
            <div class="usage-title">Medicinal Applications</div>
            <ul class="usage-list">{items}</ul>
        </div>
        """
    
    # Escape plant names and scientific names
    safe_plant_name = html.escape(str(plant_name))
    safe_scientific_name = html.escape(str(scientific_name)) if scientific_name else ""
    
    scientific_html = f'<div class="scientific-name">{safe_scientific_name}</div>' if scientific_name else ""
    
    return f"""
    <div class="result-card {card_class} fade-in">
        <span class="result-source {source_class}">{source_label}</span>
        <div class="plant-name">{safe_plant_name}</div>
        {scientific_html}
        {confidence_html}
        {usages_html}
    </div>
    """


def render_disclaimer():
    """Renders the educational disclaimer."""
    return """
    <div class="disclaimer">
        <span class="disclaimer-icon">!</span>
        <span><strong>Medical Disclaimer:</strong> This information is provided for educational purposes only. Always consult qualified healthcare professionals before using any plant-based treatments or remedies.</span>
    </div>
    """


def render_error(message):
    """Renders an error message card."""
    return f"""
    <div class="error-card fade-in">
        <span class="error-icon">!</span>
        <span class="error-message">{message}</span>
    </div>
    """


def render_empty_state():
    """Renders the empty state when no image is provided."""
    return """
    <div class="empty-state">
        <div class="empty-state-icon">⊕</div>
        <div class="empty-state-text">Ready to Identify Plants</div>
        <div class="empty-state-hint">Upload an image or use your camera to begin plant analysis</div>
    </div>
    """


def render_loading():
    """Renders a loading state."""
    return """
    <div class="loading-container">
        <div class="loading-text pulse">Analyzing plant image...</div>
    </div>
    """
