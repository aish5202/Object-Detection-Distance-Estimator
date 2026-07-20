"""
utils/style.py
---------------
Central CSS styling for the AI Object Detection & Distance Intelligence dashboard.
Import and call load_css() once, near the top of streamlit_app.py.
"""

import streamlit as st

PRIMARY = "#2563EB"
PRIMARY_DARK = "#1D4ED8"
SECONDARY = "#10B981"
SECONDARY_DARK = "#059669"
BG = "#F8FAFC"
CARD_BG = "#FFFFFF"
TEXT = "#111827"
MUTED_TEXT = "#6B7280"
BORDER = "#E5E7EB"


def load_css():
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@400;500;600;700;800&display=swap');

        :root {{
            --primary: {PRIMARY};
            --primary-dark: {PRIMARY_DARK};
            --secondary: {SECONDARY};
            --secondary-dark: {SECONDARY_DARK};
            --bg: {BG};
            --card-bg: {CARD_BG};
            --text: {TEXT};
            --muted-text: {MUTED_TEXT};
            --border: {BORDER};
        }}

        html, body, [class*="css"] {{
            font-family: 'Inter', 'Poppins', sans-serif;
            color: var(--text);
        }}

        .stApp {{
            background: var(--bg);
        }}

        /* ---------- Hide default Streamlit branding ---------- */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        header {{visibility: hidden;}}
        .stDeployButton {{display: none;}}
        div[data-testid="stDecoration"] {{display: none;}}
        div[data-testid="stStatusWidget"] {{display: none;}}

        /* ---------- Header / hero card ---------- */
        .header-card {{
            background: linear-gradient(135deg, var(--primary) 0%, #7C3AED 55%, var(--secondary) 100%);
            border-radius: 20px;
            padding: 42px 44px;
            margin-bottom: 28px;
            box-shadow: 0 20px 40px -12px rgba(37, 99, 235, 0.35);
            position: relative;
            overflow: hidden;
        }}
        .header-card::after {{
            content: "";
            position: absolute;
            top: -60px;
            right: -60px;
            width: 220px;
            height: 220px;
            background: rgba(255,255,255,0.10);
            border-radius: 50%;
        }}
        .header-card h1 {{
            color: #FFFFFF;
            font-family: 'Poppins', sans-serif;
            font-weight: 800;
            font-size: 2.3rem;
            margin: 0 0 10px 0;
            letter-spacing: -0.02em;
        }}
        .header-card p {{
            color: rgba(255,255,255,0.92);
            font-size: 1.02rem;
            font-weight: 500;
            margin: 0;
            letter-spacing: 0.01em;
        }}

        /* ---------- Generic cards ---------- */
        .metric-card, .image-card, .analytics-card, .sidebar-card {{
            background: var(--card-bg);
            border-radius: 16px;
            border: 1px solid var(--border);
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
            transition: transform 0.18s ease, box-shadow 0.18s ease;
        }}
        .metric-card:hover, .image-card:hover, .analytics-card:hover {{
            transform: translateY(-3px);
            box-shadow: 0 14px 28px rgba(15, 23, 42, 0.10);
        }}

        /* ---------- Metric cards ---------- */
        .metric-card {{
            padding: 22px 20px;
            text-align: center;
        }}
        .metric-card .metric-icon {{
            font-size: 1.7rem;
            margin-bottom: 6px;
        }}
        .metric-card .metric-value {{
            font-family: 'Poppins', sans-serif;
            font-size: 1.9rem;
            font-weight: 700;
            color: var(--text);
            margin: 2px 0;
        }}
        .metric-card .metric-label {{
            font-size: 0.82rem;
            color: var(--muted-text);
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}

        /* ---------- Image cards ---------- */
        .image-card {{
            padding: 16px;
            text-align: center;
        }}
        .image-card img {{
            border-radius: 12px;
            width: 100%;
        }}
        .image-card .image-caption {{
            margin-top: 10px;
            font-weight: 600;
            color: var(--text);
            font-size: 0.95rem;
        }}

        /* ---------- Analytics / table card ---------- */
        .analytics-card {{
            padding: 22px 24px;
            margin-bottom: 18px;
        }}
        .analytics-card h3 {{
            font-family: 'Poppins', sans-serif;
            font-weight: 700;
            font-size: 1.15rem;
            margin: 0 0 14px 0;
            color: var(--text);
        }}

        /* ---------- Sidebar ---------- */
        section[data-testid="stSidebar"] {{
            background: #FFFFFF;
            border-right: 1px solid var(--border);
        }}
        section[data-testid="stSidebar"] .block-container {{
            padding-top: 1.5rem;
        }}
        .sidebar-card {{
            padding: 16px 18px;
            margin-bottom: 16px;
        }}
        .sidebar-card h4 {{
            font-family: 'Poppins', sans-serif;
            font-size: 0.85rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--primary);
            margin: 0 0 10px 0;
        }}
        .sidebar-card p, .sidebar-card li {{
            font-size: 0.88rem;
            color: var(--muted-text);
            margin: 4px 0;
        }}
        .sidebar-dev {{
            font-weight: 700;
            color: var(--text) !important;
        }}

        /* ---------- Status badge ---------- */
        .status-badge {{
            display: inline-block;
            padding: 4px 14px;
            border-radius: 999px;
            font-size: 0.85rem;
            font-weight: 700;
        }}
        .status-active {{
            background: rgba(16, 185, 129, 0.12);
            color: var(--secondary-dark);
        }}
        .status-idle {{
            background: rgba(107, 114, 128, 0.12);
            color: var(--muted-text);
        }}

        /* ---------- Buttons ---------- */
        .stButton > button, .stDownloadButton > button {{
            background: linear-gradient(135deg, var(--secondary) 0%, var(--secondary-dark) 100%);
            color: #FFFFFF;
            border: none;
            border-radius: 12px;
            padding: 0.6rem 1.4rem;
            font-weight: 600;
            letter-spacing: 0.01em;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
            box-shadow: 0 6px 14px rgba(16, 185, 129, 0.25);
        }}
        .stButton > button:hover, .stDownloadButton > button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(16, 185, 129, 0.32);
            color: #FFFFFF;
        }}

        /* ---------- File uploader ---------- */
        [data-testid="stFileUploaderDropzone"] {{
            background: #F9FAFB;
            border: 2px dashed var(--primary);
            border-radius: 16px;
        }}

        /* ---------- Sliders / radio ---------- */
        .stSlider [data-baseweb="slider"] {{
            padding-top: 6px;
        }}

        /* ---------- Dataframe ---------- */
        [data-testid="stDataFrame"] {{
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid var(--border);
        }}

        /* ---------- Footer ---------- */
        .footer {{
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 24px;
            text-align: center;
            margin-top: 32px;
        }}
        .footer .footer-title {{
            font-weight: 700;
            color: var(--text);
            font-size: 1rem;
            margin-bottom: 6px;
        }}
        .footer .footer-stack {{
            color: var(--muted-text);
            font-size: 0.85rem;
            margin-bottom: 4px;
        }}
        .footer .footer-dev {{
            color: var(--primary);
            font-weight: 600;
            font-size: 0.85rem;
        }}

        /* ---------- Responsive ---------- */
        @media (max-width: 768px) {{
            .header-card {{ padding: 26px 22px; }}
            .header-card h1 {{ font-size: 1.5rem; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )