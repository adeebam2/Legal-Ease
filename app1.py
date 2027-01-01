import streamlit as st
import base64

st.set_page_config(page_title="Legal Ease AI", layout="wide")

# Load local background image as base64
def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

background_base64 = get_base64_image("law.jpg")  # Make sure 'law.png' is in same folder

# CSS STYLING
st.markdown(f"""
    <style>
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
    .glass-box {{
        background: rgba(44, 26, 14, 0.88);
        padding: 3rem 2rem;
        border-radius: 18px;
        backdrop-filter: blur(16px);
        box-shadow: 0 0 40px rgba(255, 215, 150, 0.1);
        max-width: 90%;
        margin: 8vh auto;
        text-align: center;
    }}
    .title {{
        font-size: 56px;
        font-weight: 700;
        font-family: 'Georgia', serif;
        color: #fdfaf5;
        margin-bottom: 10px;
    }}
    .subtitle {{
        font-size: 20px;
        color: #d8c3a5;
        margin-bottom: 2rem;
    }}
    .stButton > button {{
        background-color: transparent;
        border: 2px solid #d8c3a5;
        color: #fdfaf5;
        font-size: 16px;
        padding: 12px 24px;
        border-radius: 10px;
        transition: 0.3s ease;
    }}
    .stButton > button:hover {{
        background-color: #d8c3a5;
        color: #2e1c10;
        transform: scale(1.05);
        box-shadow: 0 0 12px #d8c3a580;
    }}
    .footer {{
        color: #d8c3a5;
        text-align: center;
        margin-top: 4rem;
        font-size: 14px;
    }}
    </style>
""", unsafe_allow_html=True)

# ✅ ✅ Everything inside the glass box now
st.markdown("<div class='glass-box'>", unsafe_allow_html=True)

# 🟫 These were earlier outside — now placed **inside**
st.markdown("<div class='title'>⚖️ Legal Ease AI</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Redefining Legal Workflows with Intelligence & Intuition</div>", unsafe_allow_html=True)

# 🟤 Button row inside box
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

# ✅ Close box
st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("<div class='footer'>Designed by Rachana Bera • Legal Ease AI © 2025</div>", unsafe_allow_html=True)
