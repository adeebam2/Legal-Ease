import streamlit as st
import base64

st.set_page_config(page_title="Legal Ease AI", layout="wide")

# Use st.cache_data to load and cache the image, improving performance
@st.cache_data
def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

background_base64 = get_base64_image("law.jpg")

# Consolidated and responsive CSS styling
# The f-string is used to embed the base64 image data
st.markdown(f"""
    <style>
    /* General App Container Styling */
    [data-testid="stAppViewContainer"] {{
        background-image: url("data:image/png;base64,{background_base64}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }}
    [data-testid="stHeader"], [data-testid="stToolbar"] {{
        background: transparent;
        display: none;
    }}

    /* Main Title and Subtitle Styling */
    .legal-ease-title {{
        text-align: center;
        font-family: 'Times New Roman', serif;
        font-size: 7em;
        font-weight: bold;
        color: white;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(10px);
        background: rgba(139, 69, 19, 0.5);
        padding: 10px;
        border-radius: 10px;
        margin-bottom: 2rem; 
    }}

    .subtitle {{
        text-align: center;
        font-size: 22px;
        color: #d8c3a5;
        margin-bottom: 8rem; /* Increased margin for more space */
    }}

    /* Responsive Button Styling */
    .stButton > button {{
        width: 100%;
        height: auto;
        padding: 1rem;
        font-size: 1.2rem;
        background: rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(10px);
        border: 2px solid #d8c3a5;
        color: #fffaf0;
        font-weight: 500;
        border-radius: 12px;
        margin: 0.5rem;
        transition: 0.3s ease;
    }}
    .stButton > button:hover {{
        background-color: #d8c3a5;
        color: #2e1c10;
        transform: scale(1.05);
        box-shadow: 0 0 15px #d8c3a580;
    }}

    /* Footer Styling */
    .footer {{
        color: #d8c3a5;
        text-align: center;
        margin-top: 4rem;
        font-size: 14px;
    }}

    /* Media Queries for different screen sizes */
    @media (max-width: 1200px) {{
        .legal-ease-title {{
            font-size: 5em;
        }}
    }}
    @media (max-width: 768px) {{
        .legal-ease-title {{
            font-size: 3em;
            margin-bottom: 2rem;
        }}
        .subtitle {{
            font-size: 18px;
            margin-bottom: 2rem; /* Adjusted for smaller screens */
        }}
        .stButton > button {{
            font-size: 1rem;
            padding: 0.8rem;
        }}
    }}
    @media (max-width: 480px) {{
        .legal-ease-title {{
            font-size: 2em;
            padding: 5px;
            margin-bottom: 1rem;
        }}
        .subtitle {{
            font-size: 16px;
            margin-bottom: 1rem; /* Adjusted for mobile */
        }}
        .stButton > button {{
            margin: 0.2rem 0;
        }}
    }}
    </style>
""", unsafe_allow_html=True)

# Main content and UI elements
st.markdown("<div class='legal-ease-title'>⚖️ Legal Ease AI</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Redefining Legal Workflows with Intelligence & Intuition</div>", unsafe_allow_html=True)

# Button layout
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("📁 Upload Document"):
        st.switch_page("pages/document_upload.py")
with col2:
    if st.button("💬 Ask Legal Query"):
        st.switch_page("pages/legal_chat.py")
with col3:
    if st.button("📄 View Summary"):
        st.switch_page("pages/summary_view.py")
with col4:
    if st.button("📅 Court Reminders"):
        st.switch_page("pages/deadlines.py")

# Footer
st.markdown("<div class='footer'>Designed by Legal Ease AI © 2025</div>", unsafe_allow_html=True)