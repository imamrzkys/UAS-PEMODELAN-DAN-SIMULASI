import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import json
from scipy.stats import pearsonr

st.set_page_config(
    page_title="Simulasi Dinamika Kualitas Udara (AQI)",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Aurora Theme with Animated Background
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Animated Aurora Background */
    @keyframes aurora {
        0% {
            background-position: 0% 50%;
        }
        50% {
            background-position: 100% 50%;
        }
        100% {
            background-position: 0% 50%;
        }
    }
    
    .stApp {
        background: linear-gradient(-45deg, #0a0e27, #1a1f3a, #0d1b2a, #1e3a5f, #0f2027);
        background-size: 400% 400%;
        animation: aurora 15s ease infinite;
    }
    
    /* Floating particles effect */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(2px 2px at 20% 30%, rgba(16, 185, 129, 0.3), transparent),
            radial-gradient(2px 2px at 60% 70%, rgba(59, 130, 246, 0.3), transparent),
            radial-gradient(1px 1px at 50% 50%, rgba(139, 92, 246, 0.3), transparent),
            radial-gradient(1px 1px at 80% 10%, rgba(16, 185, 129, 0.2), transparent),
            radial-gradient(2px 2px at 90% 60%, rgba(59, 130, 246, 0.2), transparent);
        background-size: 200% 200%;
        animation: aurora 20s ease infinite;
        pointer-events: none;
        z-index: 0;
    }
    
    /* Main content wrapper */
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 1400px;
        position: relative;
        z-index: 1;
    }
    
    /* Prevent column overflow */
    .row-widget.stHorizontal {
        gap: 1rem;
    }
    
    .element-container {
        margin-bottom: 0.5rem;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(59, 130, 246, 0.15) 50%, rgba(139, 92, 246, 0.15) 100%);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 20px;
        padding: 3rem 2.5rem;
        margin: 0 auto 2.5rem auto;
        max-width: 1200px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.4);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(16, 185, 129, 0.1), transparent);
        animation: shine 3s infinite;
    }
    
    @keyframes shine {
        0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }
    
    .main-title {
        font-size: clamp(1.5rem, 4vw, 2.5rem);
        font-weight: 800;
        background: linear-gradient(135deg, #10b981 0%, #3b82f6 50%, #8b5cf6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.75rem;
        text-align: center;
        letter-spacing: -0.5px;
        line-height: 1.2;
        position: relative;
        z-index: 1;
    }
    
    /* Solid white title - much more visible */
    .main-title-solid {
        font-size: clamp(1.8rem, 5vw, 3rem);
        font-weight: 900;
        color: #ffffff;
        text-shadow: 0 0 30px rgba(16, 185, 129, 0.5), 0 0 60px rgba(59, 130, 246, 0.3);
        margin-bottom: 0.5rem;
        text-align: center;
        letter-spacing: -0.8px;
        line-height: 1.1;
        position: relative;
        z-index: 1;
    }
    
    .main-subtitle-solid {
        font-size: clamp(1.1rem, 2.5vw, 1.6rem);
        font-weight: 600;
        color: #10b981;
        text-shadow: 0 0 20px rgba(16, 185, 129, 0.4);
        margin-bottom: 0.75rem;
        text-align: center;
        letter-spacing: -0.3px;
        line-height: 1.3;
        position: relative;
        z-index: 1;
    }
    
    .subtitle-description {
        font-size: clamp(0.9rem, 2vw, 1.1rem);
        color: rgba(255, 255, 255, 0.85);
        text-align: center;
        margin-bottom: 0;
        font-weight: 400;
        position: relative;
        z-index: 1;
        letter-spacing: 0.5px;
    }
    
    /* Welcome Section */
    .welcome-section {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.12) 0%, rgba(59, 130, 246, 0.12) 100%);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 20px;
        padding: 3rem 2.5rem;
        margin: 2.5rem auto;
        max-width: 900px;
        text-align: center;
        box-shadow: 0 8px 32px rgba(16, 185, 129, 0.15);
    }
    
    .welcome-title {
        font-size: clamp(1.4rem, 3vw, 2rem);
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 1.25rem;
        text-shadow: 0 0 20px rgba(16, 185, 129, 0.3);
        letter-spacing: -0.3px;
    }
    
    .welcome-text {
        font-size: clamp(1rem, 2vw, 1.15rem);
        color: rgba(255, 255, 255, 0.9);
        line-height: 1.7;
        max-width: 750px;
        margin: 0 auto;
    }
    
    .welcome-text strong {
        color: #10b981;
        font-weight: 600;
    }
    
    /* Feature Cards */
    .feature-card {
        background: rgba(255, 255, 255, 0.06);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 16px;
        padding: 2.5rem 1.5rem;
        text-align: center;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        height: 100%;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
        min-height: 240px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }
    
    .feature-card:hover {
        transform: translateY(-8px);
        background: rgba(255, 255, 255, 0.08);
        border-color: rgba(16, 185, 129, 0.4);
        box-shadow: 0 12px 40px rgba(16, 185, 129, 0.2);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
        filter: drop-shadow(0 0 10px rgba(16, 185, 129, 0.3));
    }
    
    .feature-icon-text {
        font-size: 2rem;
        font-weight: 900;
        color: #10b981;
        background: linear-gradient(135deg, #10b981 0%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1.5rem;
        letter-spacing: 2px;
        text-shadow: 0 0 20px rgba(16, 185, 129, 0.3);
        padding: 0.5rem 1rem;
        border: 2px solid rgba(16, 185, 129, 0.3);
        border-radius: 12px;
        display: inline-block;
    }
    
    .feature-title {
        font-size: 1.25rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 1rem;
        text-shadow: 0 0 15px rgba(16, 185, 129, 0.2);
    }
    
    .feature-desc {
        font-size: 0.95rem;
        color: rgba(255, 255, 255, 0.75);
        line-height: 1.6;
    }
    
    .subtitle {
        font-size: clamp(0.9rem, 2vw, 1.1rem);
        color: rgba(255, 255, 255, 0.8);
        text-align: center;
        margin-bottom: 1.5rem;
        font-weight: 400;
        position: relative;
        z-index: 1;
    }
    
    .status-badge {
        display: inline-block;
        padding: 0.5rem 1.2rem;
        background: rgba(16, 185, 129, 0.15);
        border: 1px solid rgba(16, 185, 129, 0.4);
        border-radius: 25px;
        font-size: 0.85rem;
        color: #10b981;
        margin: 0.3rem;
        font-weight: 500;
        transition: all 0.3s ease;
        position: relative;
        z-index: 1;
    }
    
    .status-badge:hover {
        background: rgba(16, 185, 129, 0.25);
        transform: translateY(-2px);
    }
    
    /* Glass card styling */
    .glass-card {
        background: rgba(255, 255, 255, 0.06);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 16px;
        padding: 1.8rem 1.5rem;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.25);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .glass-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(16, 185, 129, 0.5), transparent);
        opacity: 0;
        transition: opacity 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.35);
        border-color: rgba(16, 185, 129, 0.3);
    }
    
    .glass-card:hover::before {
        opacity: 1;
    }
    
    .kpi-value {
        font-size: clamp(1.5rem, 3vw, 2.2rem);
        font-weight: 700;
        background: linear-gradient(135deg, #10b981 0%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0.5rem 0;
        letter-spacing: -0.5px;
    }
    
    .kpi-label {
        font-size: 0.85rem;
        color: rgba(255, 255, 255, 0.65);
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(255, 255, 255, 0.06);
        padding: 0.6rem;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 10px;
        color: rgba(255, 255, 255, 0.7);
        font-weight: 600;
        padding: 0.8rem 1.8rem;
        transition: all 0.3s ease;
        font-size: 0.95rem;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255, 255, 255, 0.05);
        color: rgba(255, 255, 255, 0.9);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.25) 0%, rgba(59, 130, 246, 0.25) 100%);
        color: #10b981;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }
    
    /* Sidebar styling */
    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(10, 14, 39, 0.98) 0%, rgba(13, 27, 42, 0.98) 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(10px);
    }
    
    div[data-testid="stSidebar"] > div:first-child {
        padding-top: 2rem;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #10b981 0%, #3b82f6 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        width: 100%;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.2);
        letter-spacing: 0.3px;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(16, 185, 129, 0.4);
        background: linear-gradient(135deg, #0ea472 0%, #2563eb 100%);
    }
    
    .stButton>button:active {
        transform: translateY(-1px);
    }
    
    /* Formula box */
    .formula-box {
        background: rgba(255, 255, 255, 0.04);
        border-left: 4px solid #10b981;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    
    /* Input fields - HIGH CONTRAST */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input,
    .stSelectbox>div>div>div {
        background: rgba(255, 255, 255, 0.95) !important;
        border: 1px solid rgba(0, 0, 0, 0.15) !important;
        border-radius: 8px;
        color: #000000 !important;
        transition: all 0.3s ease;
        font-weight: 500;
    }
    
    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus,
    .stSelectbox>div>div>div:focus {
        border-color: rgba(16, 185, 129, 0.8) !important;
        box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.2) !important;
    }
    
    /* Slider */
    .stSlider>div>div>div>div {
        background: linear-gradient(90deg, #10b981 0%, #3b82f6 100%);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(255, 255, 255, 0.08);
        border-color: rgba(16, 185, 129, 0.3);
    }
    
    /* Dataframe */
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
    }
    
    /* Mobile responsiveness */
    @media (max-width: 768px) {
        .main .block-container {
            padding: 1rem 0.75rem;
        }
        
        .main-header {
            padding: 1.5rem 1rem;
            border-radius: 15px;
            margin-bottom: 1.5rem;
        }
        
        .main-title {
            font-size: 1.5rem;
            line-height: 1.3;
        }
        
        .subtitle {
            font-size: 0.9rem;
        }
        
        .status-badge {
            font-size: 0.75rem;
            padding: 0.4rem 0.8rem;
            margin: 0.2rem;
            display: inline-block;
        }
        
        .glass-card {
            padding: 1.2rem 1rem;
            border-radius: 12px;
            margin-bottom: 1rem;
        }
        
        .kpi-value {
            font-size: 1.5rem;
        }
        
        .kpi-label {
            font-size: 0.75rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            padding: 0.6rem 1rem;
            font-size: 0.85rem;
            color: rgba(255, 255, 255, 0.95) !important;
            font-weight: 600;
        }
        
        .stTabs [data-baseweb="tab"][aria-selected="true"] {
            background: rgba(16, 185, 129, 0.3) !important;
            color: #ffffff !important;
        }
        
        .stTabs [data-baseweb="tab-list"] {
            background: rgba(0, 0, 0, 0.3);
            padding: 0.5rem;
            border-radius: 12px;
        }
        
        .stButton>button {
            padding: 0.6rem 1rem;
            font-size: 0.9rem;
        }
        
        /* Force columns to stack on mobile */
        .row-widget.stHorizontal > div {
            min-width: 100% !important;
        }
    }
    
    @media (max-width: 480px) {
        .main-title {
            font-size: 1.2rem;
        }
        
        .kpi-value {
            font-size: 1.3rem;
        }
        
        .status-badge {
            display: block;
            margin: 0.3rem 0;
        }
    }
    
    /* Scrollbar styling */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #10b981 0%, #3b82f6 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #0ea472 0%, #2563eb 100%);
    }
    
    /* Loading animation */
    .stSpinner > div {
        border-top-color: #10b981 !important;
    }
    
    /* Progress bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #10b981 0%, #3b82f6 100%);
    }
    
    /* Section headers */
    h3 {
        color: rgba(255, 255, 255, 0.95);
        font-weight: 700;
        font-size: 1.3rem;
        margin-top: 2.5rem;
        margin-bottom: 1.5rem;
        letter-spacing: -0.3px;
        border-bottom: 2px solid rgba(16, 185, 129, 0.2);
        padding-bottom: 0.5rem;
    }
    
    /* First h3 in container */
    .main .block-container > div > h3:first-of-type {
        margin-top: 1rem;
    }
    
    /* Markdown text */
    .stMarkdown {
        color: rgba(255, 255, 255, 0.85);
    }
    
    /* File uploader */
    .stFileUploader {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 10px;
        padding: 1rem;
        border: 1px dashed rgba(255, 255, 255, 0.2);
    }
    
    /* Radio buttons */
    .stRadio > label {
        color: rgba(255, 255, 255, 0.9);
        font-weight: 500;
    }
    
    /* Checkbox */
    .stCheckbox > label {
        color: rgba(255, 255, 255, 0.9);
        font-weight: 500;
    }

    /* Force Dark Sidebar - Mobile Friendly - ENHANCED */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a0e27 0%, #1a1f3a 100%) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    div[data-testid="stSidebarUserContent"] {
        background-color: transparent !important;
    }
    
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2, 
    section[data-testid="stSidebar"] h3, 
    section[data-testid="stSidebar"] label, 
    section[data-testid="stSidebar"] .stMarkdown,
    section[data-testid="stSidebar"] p {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    
    /* Ensure ALL input labels in sidebar are white and bold */
    section[data-testid="stSidebar"] .stNumberInput label,
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] .stSlider label,
    section[data-testid="stSidebar"] .stRadio label,
    section[data-testid="stSidebar"] .stCheckbox label,
    section[data-testid="stSidebar"] .stFileUploader label {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    
    /* Sidebar buttons */
    section[data-testid="stSidebar"] button {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
</style>
""", unsafe_allow_html=True)

# Mathematical Model Functions
def alpha_t(t, V, I, C, PT, k0, kv, ki, kc, kpt, s):
    """Laju emisi efektif"""
    return k0 + s * (kv * V + ki * I + kc * C - kpt * PT)

def beta_t(t, W, R, b0, bw, br):
    """Laju dispersi atmosfer"""
    return b0 + bw * W + br * R

def f_differential(t, P, V, I, C, PT, W, R, params):
    """Model diferensial: dP/dt = α(t) - β(t)P(t)"""
    alpha = alpha_t(t, V, I, C, PT, params['k0'], params['kv'], params['ki'], 
                    params['kc'], params['kpt'], params['s'])
    beta = beta_t(t, W, R, params['b0'], params['bw'], params['br'])
    return alpha - beta * P

def rk4_step(t, P, dt, V, I, C, PT, W, R, params):
    """Runge-Kutta Orde 4"""
    k1 = f_differential(t, P, V, I, C, PT, W, R, params)
    k2 = f_differential(t + dt/2, P + dt*k1/2, V, I, C, PT, W, R, params)
    k3 = f_differential(t + dt/2, P + dt*k2/2, V, I, C, PT, W, R, params)
    k4 = f_differential(t + dt, P + dt*k3, V, I, C, PT, W, R, params)
    return P + (dt/6) * (k1 + 2*k2 + 2*k3 + k4)

def euler_step(t, P, dt, V, I, C, PT, W, R, params):
    """Metode Euler"""
    return P + dt * f_differential(t, P, V, I, C, PT, W, R, params)

def simulate_aqi(df, params, dt=1.0, method='rk4', target_col='AQI'):
    """Simulasi AQI menggunakan metode numerik"""
    n = len(df)
    P_sim = np.zeros(n)
    P_sim[0] = df[target_col].iloc[0]
    
    for i in range(n-1):
        t = i * dt
        V = df['vehicle_count_norm'].iloc[i]
        I = df['industrial_activity_norm'].iloc[i]
        C = df['construction_activity_norm'].iloc[i]
        PT = df['public_transport_usage_norm'].iloc[i]
        W = df['wind_speed_norm'].iloc[i]
        R = df['precipitation_norm'].iloc[i]
        
        if method == 'rk4':
            P_sim[i+1] = rk4_step(t, P_sim[i], dt, V, I, C, PT, W, R, params)
        else:
            P_sim[i+1] = euler_step(t, P_sim[i], dt, V, I, C, PT, W, R, params)
    
    return P_sim

def calculate_metrics(y_true, y_pred):
    """Hitung metrik evaluasi"""
    rmse = np.sqrt(np.mean((y_true - y_pred)**2))
    mae = np.mean(np.abs(y_true - y_pred))
    mape = np.mean(np.abs((y_true - y_pred) / (y_true + 1e-8))) * 100
    return {'RMSE': rmse, 'MAE': mae, 'MAPE': mape}

@st.cache_data
def load_and_preprocess_data(uploaded_file, region, target_col, smooth_window=None):
    """Load dan preprocess data"""
    df = pd.read_csv(uploaded_file)
    
    required_cols = ['date', 'region', target_col, 'vehicle_count', 'industrial_activity',
                     'construction_activity', 'public_transport_usage', 'wind_speed', 'precipitation']
    
    missing = [col for col in required_cols if col not in df.columns]
    if missing:
        st.error(f"Kolom tidak ditemukan: {missing}")
        return None
    
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date').reset_index(drop=True)
    df = df[df['region'] == region].copy()
    
    if len(df) == 0:
        st.error(f"Tidak ada data untuk region: {region}")
        return None
    
    # Normalisasi fitur
    feature_cols = ['vehicle_count', 'industrial_activity', 'construction_activity',
                    'public_transport_usage', 'wind_speed', 'precipitation']
    
    for col in feature_cols:
        min_val = df[col].min()
        max_val = df[col].max()
        df[f'{col}_norm'] = (df[col] - min_val) / (max_val - min_val + 1e-8)
    
    df[f'{target_col}_original'] = df[target_col].copy()
    
    if smooth_window and smooth_window > 1:
        df[f'{target_col}_smooth'] = df[target_col].rolling(window=smooth_window, center=True).mean()
        df[f'{target_col}_smooth'] = df[f'{target_col}_smooth'].fillna(df[target_col])
    
    return df

def split_train_test(df, split_ratio=0.8):
    """Split data berdasarkan waktu"""
    n = len(df)
    split_idx = int(n * split_ratio)
    return df.iloc[:split_idx].copy(), df.iloc[split_idx:].copy()

# Initialize session state
if 'params' not in st.session_state:
    st.session_state.params = {
        'k0': 9.66753, 'kv': 68.0, 'ki': 98.0, 'kc': 72.0, 'kpt': 66.0, 's': 0.0396741,
        'b0': 0.141867, 'bw': 0.0, 'br': 0.147397
    }

if 'simulation_run' not in st.session_state:
    st.session_state.simulation_run = False

if 'optimization_results' not in st.session_state:
    st.session_state.optimization_results = None

# Dynamic Header with Enhanced Home Page
header_container = st.container()
with header_container:
    st.markdown("""
    <div class="main-header">
        <h1 class="main-title-solid">Simulasi Dinamika Kualitas Udara (AQI)</h1>
        <h2 class="main-subtitle-solid">Berbasis Model Diferensial & Metode Runge-Kutta Orde 4</h2>
        <p class="subtitle-description">Simulation vs Real AQI Data | Advanced Numerical Analysis</p>
    </div>
    """, unsafe_allow_html=True)

# Welcome Section (only show when no file uploaded)
if 'uploaded_file' not in locals() or uploaded_file is None:
    st.markdown("""
    <div class="welcome-section">
        <div class="welcome-title">Selamat Datang di Platform Simulasi AQI</div>
        <p class="welcome-text">
            Platform ini menggunakan <strong>model diferensial</strong> dan <strong>metode numerik RK4</strong> 
            untuk memodelkan dan memprediksi dinamika kualitas udara dengan presisi tinggi.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature Highlights
    col_f1, col_f2, col_f3 = st.columns(3, gap="large")
    
    with col_f1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon-text">RK4</div>
            <div class="feature-title">Model Matematis</div>
            <div class="feature-desc">Persamaan diferensial dengan RK4 & Euler solver</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_f2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon-text">PLOT</div>
            <div class="feature-title">Visualisasi Interaktif</div>
            <div class="feature-desc">Grafik real-time dengan Plotly dan analisis mendalam</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_f3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon-text">OPT</div>
            <div class="feature-title">Optimasi Parameter</div>
            <div class="feature-desc">Random search & coordinate descent untuk fitting optimal</div>
        </div>
        """, unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### Dataset & Konfigurasi")
    
    uploaded_file = st.file_uploader("Upload CSV Dataset", type=['csv'])
    
    if uploaded_file is None:
        st.info("Upload dataset CSV untuk memulai simulasi")
    
    if uploaded_file:
        df_temp = pd.read_csv(uploaded_file)
        regions = df_temp['region'].unique().tolist()
        
        region = st.selectbox("Pilih Region", regions)
        
        target_options = ['AQI', 'PM2.5'] if 'PM2.5' in df_temp.columns else ['AQI']
        target_col = st.selectbox("Target Variable", target_options)
        
        # Dynamic status badges
        st.markdown("---")
        st.markdown(f"""
        <div style="text-align: center; padding: 0.5rem 0;">
            <span class="status-badge">Region: {region}</span>
            <span class="status-badge">Target: {target_col}</span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("### Solver Configuration")
        
        solver_method = st.radio("Metode Numerik", ['RK4', 'Euler', 'Compare Both'])
        dt = st.slider("Time Step (dt)", 0.25, 2.0, 1.0, 0.25)
        
        st.markdown("---")
        st.markdown("### Parameter Model")
        
        with st.form("parameters_form"):
            st.markdown("**Emisi Parameters**")
            col1, col2 = st.columns(2)
            with col1:
                k0 = st.number_input("k₀", value=st.session_state.params['k0'], format="%.5f")
                kv = st.number_input("kᵥ", value=st.session_state.params['kv'], format="%.2f")
                ki = st.number_input("kᵢ", value=st.session_state.params['ki'], format="%.2f")
            with col2:
                kc = st.number_input("kc", value=st.session_state.params['kc'], format="%.2f")
                kpt = st.number_input("kₚₜ", value=st.session_state.params['kpt'], format="%.2f")
                s = st.number_input("s", value=st.session_state.params['s'], format="%.6f")
            
            st.markdown("**Dispersi Parameters**")
            col3, col4 = st.columns(2)
            with col3:
                b0 = st.number_input("b₀", value=st.session_state.params['b0'], format="%.6f")
                bw = st.number_input("bw", value=st.session_state.params['bw'], format="%.6f")
            with col4:
                br = st.number_input("br", value=st.session_state.params['br'], format="%.6f")
            
            submitted = st.form_submit_button("Apply Parameters")
            if submitted:
                st.session_state.params = {
                    'k0': k0, 'kv': kv, 'ki': ki, 'kc': kc, 'kpt': kpt, 's': s,
                    'b0': b0, 'bw': bw, 'br': br
                }
        
        st.markdown("---")
        st.markdown("### Preset Parameters")
        
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            if st.button("Best Smooth Fit"):
                st.session_state.params = {
                    'k0': 9.66753, 'kv': 68.0, 'ki': 98.0, 'kc': 72.0, 'kpt': 66.0, 's': 0.0396741,
                    'b0': 0.141867, 'bw': 0.0, 'br': 0.147397
                }
                st.rerun()
        
        with col_p2:
            if st.button("Dispersion-driven"):
                st.session_state.params = {
                    'k0': 10.0, 'kv': 50.0, 'ki': 80.0, 'kc': 60.0, 'kpt': 50.0, 's': 0.05,
                    'b0': 0.3, 'bw': 0.2, 'br': 0.3
                }
                st.rerun()
        
        if st.button("Emission-driven"):
            st.session_state.params = {
                'k0': 15.0, 'kv': 100.0, 'ki': 120.0, 'kc': 90.0, 'kpt': 80.0, 's': 0.08,
                'b0': 0.1, 'bw': 0.05, 'br': 0.1
            }
            st.rerun()
        
        st.markdown("---")
        st.markdown("### Data Processing")
        
        split_ratio = st.slider("Train/Test Split", 0.5, 0.95, 0.8, 0.05)
        
        smooth_enabled = st.checkbox("Enable Target Smoothing", value=True)
        smooth_window = 7
        if smooth_enabled:
            smooth_window = st.slider("Smoothing Window", 3, 14, 7)
        
        show_data_preview = st.checkbox("Show Data Preview", value=False)
        
        st.markdown("---")
        
        col_a1, col_a2 = st.columns(2)
        with col_a1:
            run_sim = st.button("Run Simulation", use_container_width=True)
        with col_a2:
            if st.button("Reset", use_container_width=True):
                st.session_state.simulation_run = False
                st.session_state.optimization_results = None
                st.rerun()

# Main Content
if uploaded_file:
    uploaded_file.seek(0)
    df = load_and_preprocess_data(uploaded_file, region, target_col, 
                                   smooth_window if smooth_enabled else None)
    
    if df is not None:
        df_train, df_test = split_train_test(df, split_ratio)
        
        if show_data_preview:
            with st.expander("📋 Data Preview & Statistics"):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**Dataset Info**")
                    st.write(f"Total Records: {len(df)}")
                    st.write(f"Train: {len(df_train)} | Test: {len(df_test)}")
                    st.write(f"Date Range: {df['date'].min()} to {df['date'].max()}")
                with col2:
                    st.markdown("**Target Statistics**")
                    st.write(df[target_col].describe())
                
                st.dataframe(df.head(10), use_container_width=True)
        
        if run_sim:
            st.session_state.simulation_run = True
        
        if st.session_state.simulation_run:
            # Run simulation
            target_actual = target_col + '_smooth' if smooth_enabled else target_col
            
            df_train['sim_rk4'] = simulate_aqi(df_train, st.session_state.params, dt, 'rk4', target_actual)
            df_test['sim_rk4'] = simulate_aqi(df_test, st.session_state.params, dt, 'rk4', target_actual)
            
            if solver_method == 'Compare Both':
                df_train['sim_euler'] = simulate_aqi(df_train, st.session_state.params, dt, 'euler', target_actual)
                df_test['sim_euler'] = simulate_aqi(df_test, st.session_state.params, dt, 'euler', target_actual)
            
            # Calculate metrics
            metrics_train_rk4 = calculate_metrics(df_train[target_actual].values, df_train['sim_rk4'].values)
            metrics_test_rk4 = calculate_metrics(df_test[target_actual].values, df_test['sim_rk4'].values)
            
            # Status info
            smooth_status = f"On (Window: {smooth_window})" if smooth_enabled else "Off"
            st.markdown(f"""
            <div style="text-align: center; margin-bottom: 1.5rem;">
                <span class="status-badge">Method: {solver_method}</span>
                <span class="status-badge">Smoothing: {smooth_status}</span>
                <span class="status-badge">dt: {dt}</span>
            </div>
            """, unsafe_allow_html=True)
            
            # KPI Cards
            st.markdown("### Model Performance Metrics")
            col1, col2, col3, col4, col5 = st.columns(5, gap="medium")
            
            with col1:
                st.markdown(f"""
                <div class="glass-card">
                    <div class="kpi-label">Train RMSE</div>
                    <div class="kpi-value">{metrics_train_rk4['RMSE']:.2f}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="glass-card">
                    <div class="kpi-label">Test RMSE</div>
                    <div class="kpi-value">{metrics_test_rk4['RMSE']:.2f}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="glass-card">
                    <div class="kpi-label">Train MAE</div>
                    <div class="kpi-value">{metrics_train_rk4['MAE']:.2f}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class="glass-card">
                    <div class="kpi-label">Test MAE</div>
                    <div class="kpi-value">{metrics_test_rk4['MAE']:.2f}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col5:
                st.markdown(f"""
                <div class="glass-card">
                    <div class="kpi-label">Test MAPE</div>
                    <div class="kpi-value">{metrics_test_rk4['MAPE']:.2f}%</div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Main Time Series Plot
            st.markdown("### Time Series Comparison")
            
            df_combined = pd.concat([df_train, df_test])
            
            fig = go.Figure()
            
            # Real data
            fig.add_trace(go.Scatter(
                x=df_combined['date'],
                y=df_combined[target_col],
                mode='lines',
                name='Data Riil',
                line=dict(color='rgba(255, 255, 255, 0.9)', width=2.5),
                hovertemplate='%{y:.2f}<extra></extra>'
            ))
            
            # Smoothed data
            if smooth_enabled:
                fig.add_trace(go.Scatter(
                    x=df_combined['date'],
                    y=df_combined[target_col + '_smooth'],
                    mode='lines',
                    name='Data Smooth',
                    line=dict(color='#3b82f6', width=3),
                    hovertemplate='%{y:.2f}<extra></extra>'
                ))
            
            # RK4 simulation
            fig.add_trace(go.Scatter(
                x=df_combined['date'],
                y=np.concatenate([df_train['sim_rk4'].values, df_test['sim_rk4'].values]),
                mode='lines',
                name='Simulasi RK4',
                line=dict(color='#10b981', width=3.5),
                hovertemplate='%{y:.2f}<extra></extra>'
            ))
            
            # Euler simulation
            if solver_method == 'Compare Both':
                fig.add_trace(go.Scatter(
                    x=df_combined['date'],
                    y=np.concatenate([df_train['sim_euler'].values, df_test['sim_euler'].values]),
                    mode='lines',
                    name='Simulasi Euler',
                    line=dict(color='#8b5cf6', width=3, dash='dash'),
                    hovertemplate='%{y:.2f}<extra></extra>'
                ))
            
            # Train/Test split line
            split_date = df_test['date'].iloc[0]
            fig.add_shape(
                type="line",
                x0=split_date, x1=split_date,
                y0=0, y1=1,
                yref="paper",
                line=dict(color="rgba(255, 255, 255, 0.5)", dash="dash", width=2)
            )
            
            # Shaded areas
            fig.add_vrect(x0=df_train['date'].iloc[0], x1=split_date,
                         fillcolor="rgba(16, 185, 129, 0.08)", layer="below", line_width=0)
            fig.add_vrect(x0=split_date, x1=df_test['date'].iloc[-1],
                         fillcolor="rgba(255, 99, 71, 0.08)", layer="below", line_width=0)
            
            fig.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(255, 255, 255, 0.02)',
                height=550,
                hovermode='x unified',
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="right",
                    x=1,
                    bgcolor='rgba(0, 0, 0, 0.5)',
                    bordercolor='rgba(255, 255, 255, 0.2)',
                    borderwidth=1,
                    font=dict(size=13, color='white')
                ),
                xaxis=dict(
                    title="Tanggal",
                    gridcolor='rgba(255, 255, 255, 0.1)',
                    showgrid=True,
                    color='rgba(255, 255, 255, 0.9)'
                ),
                yaxis=dict(
                    title=target_col,
                    gridcolor='rgba(255, 255, 255, 0.1)',
                    showgrid=True,
                    color='rgba(255, 255, 255, 0.9)'
                ),
                font=dict(family="Inter", size=13, color='rgba(255, 255, 255, 0.9)')
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Tabs for advanced features
            tab1, tab2, tab3, tab4 = st.tabs(["Simulation", "Optimization", "Analysis", "Model Notes"])
            
            with tab1:
                st.markdown("### Model Matematis")
                
                col_left, col_right = st.columns([1, 1])
                
                with col_left:
                    st.markdown('<div class="formula-box">', unsafe_allow_html=True)
                    st.markdown("**Model Diferensial Utama:**")
                    st.latex(r"\frac{dP(t)}{dt} = \alpha(t) - \beta(t) \cdot P(t)")
                    
                    st.markdown("**Laju Emisi Efektif:**")
                    st.latex(r"\alpha(t) = k_0 + s(k_v V(t) + k_i I(t) + k_c C(t) - k_{pt} PT(t))")
                    
                    st.markdown("**Laju Dispersi Atmosfer:**")
                    st.latex(r"\beta(t) = b_0 + b_w W(t) + b_r R(t)")
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    st.markdown('<div class="formula-box">', unsafe_allow_html=True)
                    st.markdown("**Metode Runge-Kutta Orde 4:**")
                    st.latex(r"P_{n+1} = P_n + \frac{\Delta t}{6}(k_1 + 2k_2 + 2k_3 + k_4)")
                    st.markdown("dengan:")
                    st.latex(r"f(t,P) = \alpha(t) - \beta(t) \cdot P")
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col_right:
                    st.markdown("### What-If Analysis")
                    
                    s_test = st.slider("Scaling Factor (s)", 0.01, 0.15, st.session_state.params['s'], 0.01)
                    br_test = st.slider("Rain Dispersion (br)", 0.0, 0.5, st.session_state.params['br'], 0.05)
                    
                    params_test = st.session_state.params.copy()
                    params_test['s'] = s_test
                    params_test['br'] = br_test
                    
                    df_test_whatif = df_test.copy()
                    df_test_whatif['sim_whatif'] = simulate_aqi(df_test_whatif, params_test, dt, 'rk4', target_actual)
                    
                    fig_whatif = go.Figure()
                    fig_whatif.add_trace(go.Scatter(x=df_test_whatif['date'], y=df_test_whatif[target_actual],
                                                    mode='lines', name='Actual', line=dict(color='rgba(255,255,255,0.6)')))
                    fig_whatif.add_trace(go.Scatter(x=df_test_whatif['date'], y=df_test_whatif['sim_rk4'],
                                                    mode='lines', name='Original RK4', line=dict(color='#10b981')))
                    fig_whatif.add_trace(go.Scatter(x=df_test_whatif['date'], y=df_test_whatif['sim_whatif'],
                                                    mode='lines', name='What-If RK4', line=dict(color='#8b5cf6', dash='dash')))
                    
                    fig_whatif.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                                            plot_bgcolor='rgba(0,0,0,0)', height=350)
                    st.plotly_chart(fig_whatif, use_container_width=True)
                    
                    st.markdown("### Stability Comparison")
                    df_stability = df_test.head(50).copy()
                    df_stability['sim_dt1'] = simulate_aqi(df_stability, st.session_state.params, 1.0, 'rk4', target_actual)
                    df_stability['sim_dt05'] = simulate_aqi(df_stability, st.session_state.params, 0.5, 'rk4', target_actual)
                    
                    fig_stab = go.Figure()
                    fig_stab.add_trace(go.Scatter(x=df_stability['date'], y=df_stability['sim_dt1'],
                                                  mode='lines', name='dt=1.0', line=dict(color='#10b981')))
                    fig_stab.add_trace(go.Scatter(x=df_stability['date'], y=df_stability['sim_dt05'],
                                                  mode='lines', name='dt=0.5', line=dict(color='#3b82f6', dash='dot')))
                    
                    fig_stab.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                                          plot_bgcolor='rgba(0,0,0,0)', height=250)
                    st.plotly_chart(fig_stab, use_container_width=True)
            
            with tab2:
                st.markdown("### Parameter Optimization")
                
                col_opt1, col_opt2 = st.columns([1, 2])
                
                with col_opt1:
                    objective = st.selectbox("Objective Function", ['RMSE', 'MAE'])
                    mode = st.selectbox("Optimization Mode", ['Fast (1500)', 'Medium (2500)', 'Accurate (4000)'])
                    
                    n_iterations = {'Fast (1500)': 1500, 'Medium (2500)': 2500, 'Accurate (4000)': 4000}[mode]
                    
                    if st.button("Start Random Search"):
                        progress_bar = st.progress(0)
                        status_text = st.empty()
                        
                        best_params = None
                        best_score = float('inf')
                        results = []
                        
                        for i in range(n_iterations):
                            test_params = {
                                'k0': np.random.uniform(5, 20),
                                'kv': np.random.uniform(30, 150),
                                'ki': np.random.uniform(50, 150),
                                'kc': np.random.uniform(40, 120),
                                'kpt': np.random.uniform(30, 100),
                                's': np.random.uniform(0.01, 0.15),
                                'b0': np.random.uniform(0.05, 0.5),
                                'bw': np.random.uniform(0, 0.3),
                                'br': np.random.uniform(0, 0.5)
                            }
                            
                            df_train_opt = df_train.copy()
                            df_train_opt['sim'] = simulate_aqi(df_train_opt, test_params, dt, 'rk4', target_actual)
                            
                            metrics = calculate_metrics(df_train_opt[target_actual].values, df_train_opt['sim'].values)
                            score = metrics[objective]
                            
                            results.append({'params': test_params.copy(), 'score': score})
                            
                            if score < best_score:
                                best_score = score
                                best_params = test_params.copy()
                            
                            progress_bar.progress((i + 1) / n_iterations)
                            if i % 100 == 0:
                                status_text.text(f"Iteration {i+1}/{n_iterations} | Best {objective}: {best_score:.2f}")
                        
                        results_sorted = sorted(results, key=lambda x: x['score'])[:10]
                        st.session_state.optimization_results = results_sorted
                        
                        status_text.text(f"✅ Optimization Complete! Best {objective}: {best_score:.2f}")
                        st.success("Top 10 parameter sets saved!")
                
                with col_opt2:
                    if st.session_state.optimization_results:
                        st.markdown("**Top 10 Parameter Candidates**")
                        
                        for idx, result in enumerate(st.session_state.optimization_results):
                            with st.expander(f"Rank {idx+1} | {objective}: {result['score']:.2f}"):
                                col_a, col_b = st.columns(2)
                                with col_a:
                                    for key in ['k0', 'kv', 'ki', 'kc', 'kpt']:
                                        st.write(f"{key}: {result['params'][key]:.4f}")
                                with col_b:
                                    for key in ['s', 'b0', 'bw', 'br']:
                                        st.write(f"{key}: {result['params'][key]:.6f}")
                                
                                if st.button(f"Apply Rank {idx+1}", key=f"apply_{idx}"):
                                    st.session_state.params = result['params'].copy()
                                    st.success("Parameters applied! Click 'Run Simulation' to see results.")
                        
                        st.markdown("---")
                        st.markdown("**Refine with Coordinate Descent**")
                        n_passes = st.slider("Number of Passes", 1, 5, 2)
                        
                        if st.button("Refine Best Parameters"):
                            current_params = st.session_state.optimization_results[0]['params'].copy()
                            
                            for pass_num in range(n_passes):
                                st.write(f"Pass {pass_num + 1}/{n_passes}")
                                
                                for key in current_params.keys():
                                    best_val = current_params[key]
                                    best_score = float('inf')
                                    
                                    if key in ['k0', 'kv', 'ki', 'kc', 'kpt']:
                                        search_range = np.linspace(best_val * 0.8, best_val * 1.2, 20)
                                    else:
                                        search_range = np.linspace(max(0, best_val * 0.5), best_val * 1.5, 20)
                                    
                                    for val in search_range:
                                        test_params = current_params.copy()
                                        test_params[key] = val
                                        
                                        df_train_ref = df_train.copy()
                                        df_train_ref['sim'] = simulate_aqi(df_train_ref, test_params, dt, 'rk4', target_actual)
                                        metrics = calculate_metrics(df_train_ref[target_actual].values, df_train_ref['sim'].values)
                                        
                                        if metrics[objective] < best_score:
                                            best_score = metrics[objective]
                                            best_val = val
                                    
                                    current_params[key] = best_val
                            
                            st.session_state.params = current_params
                            st.success(f"Refinement complete! Final {objective}: {best_score:.2f}")
            
            with tab3:
                st.markdown("### Residual Analysis")
                
                residuals_rk4 = df_test[target_actual].values - df_test['sim_rk4'].values
                
                col_a1, col_a2 = st.columns(2)
                
                with col_a1:
                    fig_res = go.Figure()
                    fig_res.add_trace(go.Scatter(x=df_test['date'], y=residuals_rk4,
                                                mode='markers', name='RK4 Residuals',
                                                marker=dict(color='#10b981', size=8, opacity=0.8)))
                    fig_res.add_hline(y=0, line_dash="dash", line_color="rgba(255,255,255,0.6)", line_width=2)
                    fig_res.update_layout(
                        template='plotly_dark',
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(255, 255, 255, 0.02)',
                        height=350,
                        title=dict(text="Residual Plot", font=dict(size=16, color='white')),
                        xaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', showgrid=True, color='white'),
                        yaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', showgrid=True, color='white'),
                        font=dict(color='white')
                    )
                    st.plotly_chart(fig_res, use_container_width=True)
                
                with col_a2:
                    fig_hist = go.Figure()
                    fig_hist.add_trace(go.Histogram(x=residuals_rk4, nbinsx=30,
                                                    marker=dict(color='#10b981', opacity=0.8, line=dict(color='white', width=1))))
                    fig_hist.update_layout(
                        template='plotly_dark',
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(255, 255, 255, 0.02)',
                        height=350,
                        title=dict(text="Residual Distribution", font=dict(size=16, color='white')),
                        xaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', showgrid=True, color='white'),
                        yaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', showgrid=True, color='white'),
                        font=dict(color='white')
                    )
                    st.plotly_chart(fig_hist, use_container_width=True)
                
                col_a3, col_a4 = st.columns(2)
                
                with col_a3:
                    fig_scatter = go.Figure()
                    fig_scatter.add_trace(go.Scatter(x=df_test[target_actual], y=df_test['sim_rk4'],
                                                    mode='markers', marker=dict(color='#10b981', size=8, opacity=0.7)))
                    fig_scatter.add_trace(go.Scatter(x=[df_test[target_actual].min(), df_test[target_actual].max()],
                                                    y=[df_test[target_actual].min(), df_test[target_actual].max()],
                                                    mode='lines', line=dict(color='rgba(255,255,255,0.8)', dash='dash', width=2),
                                                    name='y=x', showlegend=False))
                    fig_scatter.update_layout(
                        template='plotly_dark',
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(255, 255, 255, 0.02)',
                        height=350,
                        title=dict(text="Predicted vs Actual", font=dict(size=16, color='white')),
                        xaxis=dict(title="Actual", gridcolor='rgba(255, 255, 255, 0.1)', showgrid=True, color='white'),
                        yaxis=dict(title="Predicted", gridcolor='rgba(255, 255, 255, 0.1)', showgrid=True, color='white'),
                        font=dict(color='white')
                    )
                    st.plotly_chart(fig_scatter, use_container_width=True)
                
                with col_a4:
                    window_size = 10
                    rolling_rmse = []
                    for i in range(len(df_test) - window_size + 1):
                        window_actual = df_test[target_actual].iloc[i:i+window_size].values
                        window_pred = df_test['sim_rk4'].iloc[i:i+window_size].values
                        rmse = np.sqrt(np.mean((window_actual - window_pred)**2))
                        rolling_rmse.append(rmse)
                    
                    fig_rolling = go.Figure()
                    fig_rolling.add_trace(go.Scatter(x=df_test['date'].iloc[window_size-1:],
                                                    y=rolling_rmse, mode='lines',
                                                    line=dict(color='#3b82f6', width=3),
                                                    fill='tozeroy', fillcolor='rgba(59, 130, 246, 0.2)'))
                    fig_rolling.update_layout(
                        template='plotly_dark',
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(255, 255, 255, 0.02)',
                        height=350,
                        title=dict(text="Rolling RMSE", font=dict(size=16, color='white')),
                        xaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', showgrid=True, color='white'),
                        yaxis=dict(gridcolor='rgba(255, 255, 255, 0.1)', showgrid=True, color='white'),
                        font=dict(color='white')
                    )
                    st.plotly_chart(fig_rolling, use_container_width=True)
                
                st.markdown("### Feature Correlation Heatmap")
                
                feature_cols = ['vehicle_count', 'industrial_activity', 'construction_activity',
                               'public_transport_usage', 'wind_speed', 'precipitation', target_col]
                corr_matrix = df[feature_cols].corr()
                
                fig_corr = go.Figure(data=go.Heatmap(
                    z=corr_matrix.values,
                    x=corr_matrix.columns,
                    y=corr_matrix.columns,
                    colorscale='RdBu',
                    zmid=0,
                    text=corr_matrix.values,
                    texttemplate='%{text:.2f}',
                    textfont=dict(size=11, color='white'),
                    colorbar=dict(
                        title=dict(text='Correlation', font=dict(color='white')),
                        tickfont=dict(color='white')
                    )
                ))
                fig_corr.update_layout(
                    template='plotly_dark',
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(255, 255, 255, 0.02)',
                    height=500,
                    xaxis=dict(color='white'),
                    yaxis=dict(color='white'),
                    font=dict(color='white')
                )
                st.plotly_chart(fig_corr, use_container_width=True)
                
                st.markdown("### 3D RMSE Surface")
                
                col_3d1, col_3d2 = st.columns(2)
                with col_3d1:
                    param1 = st.selectbox("Parameter 1 (X-axis)", ['s', 'b0', 'br', 'kv'], index=0)
                with col_3d2:
                    param2 = st.selectbox("Parameter 2 (Y-axis)", ['s', 'b0', 'br', 'kv'], index=2)
                
                if param1 != param2:
                    param_ranges = {
                        's': np.linspace(0.01, 0.15, 15),
                        'b0': np.linspace(0.05, 0.5, 15),
                        'br': np.linspace(0, 0.5, 15),
                        'kv': np.linspace(30, 150, 15)
                    }
                    
                    x_vals = param_ranges[param1]
                    y_vals = param_ranges[param2]
                    z_vals = np.zeros((len(y_vals), len(x_vals)))
                    
                    for i, y_val in enumerate(y_vals):
                        for j, x_val in enumerate(x_vals):
                            test_params = st.session_state.params.copy()
                            test_params[param1] = x_val
                            test_params[param2] = y_val
                            
                            df_3d = df_train.head(100).copy()
                            df_3d['sim'] = simulate_aqi(df_3d, test_params, dt, 'rk4', target_actual)
                            metrics = calculate_metrics(df_3d[target_actual].values, df_3d['sim'].values)
                            z_vals[i, j] = metrics['RMSE']
                    
                    fig_3d = go.Figure(data=[go.Surface(
                        x=x_vals, y=y_vals, z=z_vals,
                        colorscale='Viridis',
                        colorbar=dict(
                            title=dict(text='RMSE', font=dict(color='white')),
                            tickfont=dict(color='white')
                        )
                    )])
                    fig_3d.update_layout(
                        template='plotly_dark',
                        paper_bgcolor='rgba(0,0,0,0)',
                        scene=dict(
                            xaxis=dict(title=param1, backgroundcolor='rgba(0,0,0,0)', gridcolor='rgba(255,255,255,0.2)', color='white'),
                            yaxis=dict(title=param2, backgroundcolor='rgba(0,0,0,0)', gridcolor='rgba(255,255,255,0.2)', color='white'),
                            zaxis=dict(title='RMSE', backgroundcolor='rgba(0,0,0,0)', gridcolor='rgba(255,255,255,0.2)', color='white')
                        ),
                        height=600,
                        font=dict(color='white')
                    )
                    st.plotly_chart(fig_3d, use_container_width=True)
            
            with tab4:
                st.markdown("### Problem Statement")
                st.markdown("""
                Penelitian ini bertujuan untuk **memodelkan dinamika kualitas udara** di suatu wilayah urban 
                menggunakan pendekatan **model diferensial** yang menggambarkan interaksi antara:
                - **Laju emisi polutan** (dari kendaraan, industri, konstruksi)
                - **Laju dispersi atmosfer** (dipengaruhi angin dan hujan)
                - **Efek mitigasi** (transportasi publik sebagai pengurang emisi)
                
                Model diselesaikan secara numerik menggunakan **metode Runge-Kutta Orde 4 (RK4)** 
                dan dibandingkan dengan data AQI riil untuk validasi.
                """)
                
                st.markdown("### Model Assumptions")
                st.markdown("""
                1. **Linearity in dispersion**: Laju dispersi diasumsikan linier terhadap kecepatan angin dan curah hujan
                2. **Emission scaling**: Kontribusi setiap sumber emisi dapat dijumlahkan secara linier dengan faktor skala `s`
                3. **Public transport mitigation**: Penggunaan transportasi publik mengurangi emisi kendaraan pribadi
                4. **Temporal continuity**: Perubahan AQI bersifat kontinu dan dapat didekati dengan persamaan diferensial
                5. **Homogeneous mixing**: Polutan terdistribusi merata dalam wilayah yang dimodelkan
                """)
                
                st.markdown("### Parameter Interpretation")
                st.markdown("""
                **Emission Parameters:**
                - `k₀`: Baseline emission rate (emisi dasar tanpa aktivitas eksternal)
                - `kᵥ`: Vehicle emission coefficient (kontribusi kendaraan per unit)
                - `kᵢ`: Industrial emission coefficient (kontribusi industri per unit)
                - `kc`: Construction emission coefficient (kontribusi konstruksi per unit)
                - `kₚₜ`: Public transport mitigation coefficient (efek pengurangan dari transportasi publik)
                - `s`: Scaling factor (faktor skala keseluruhan untuk emisi dinamis)
                
                **Dispersion Parameters:**
                - `b₀`: Baseline dispersion rate (dispersi alami)
                - `bw`: Wind dispersion coefficient (efek angin terhadap dispersi)
                - `br`: Rain dispersion coefficient (efek hujan terhadap dispersi/pencucian)
                """)
                
                st.markdown("### Model Limitations")
                st.markdown("""
                - **Spatial resolution**: Model tidak memperhitungkan variasi spasial dalam satu region
                - **Non-linear effects**: Interaksi kompleks antar polutan diabaikan
                - **Weather dynamics**: Model cuaca disederhanakan (hanya angin dan hujan)
                - **Parameter stability**: Parameter diasumsikan konstan sepanjang periode simulasi
                - **Data quality**: Akurasi model bergantung pada kualitas data input
                """)
            
            # Export functionality
            st.markdown("---")
            st.markdown("### Export Results")
            
            col_e1, col_e2, col_e3 = st.columns(3)
            
            with col_e1:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                csv_filename = f"{region}_simulation_{timestamp}.csv"
                
                export_df = df_combined.copy()
                export_df['sim_rk4'] = np.concatenate([df_train['sim_rk4'].values, df_test['sim_rk4'].values])
                
                csv_data = export_df.to_csv(index=False)
                st.download_button("Download CSV", csv_data, csv_filename, "text/csv")
            
            with col_e2:
                json_params = json.dumps({
                    'parameters': st.session_state.params,
                    'config': {
                        'region': region,
                        'target': target_col,
                        'dt': dt,
                        'method': solver_method,
                        'smooth_window': smooth_window if smooth_enabled else None,
                        'split_ratio': split_ratio
                    }
                }, indent=2)
                
                json_filename = f"{region}_parameters_{timestamp}.json"
                st.download_button("Download Parameters", json_params, json_filename, "application/json")
            
            with col_e3:
                json_metrics = json.dumps({
                    'train_metrics': metrics_train_rk4,
                    'test_metrics': metrics_test_rk4,
                    'timestamp': timestamp
                }, indent=2)
                
                metrics_filename = f"{region}_metrics_{timestamp}.json"
                st.download_button("Download Metrics", json_metrics, metrics_filename, "application/json")

else:
    st.info("📁 Upload dataset CSV untuk memulai simulasi")
    
    st.markdown("### 📋 Format Dataset yang Diperlukan")
    st.markdown("""
    Dataset harus memiliki kolom berikut:
    - `date`: Tanggal pengamatan (format: YYYY-MM-DD)
    - `region`: Nama wilayah/kota
    - `AQI` atau `PM2.5`: Target variable (indeks kualitas udara)
    - `vehicle_count`: Jumlah kendaraan
    - `industrial_activity`: Aktivitas industri
    - `construction_activity`: Aktivitas konstruksi
    - `public_transport_usage`: Penggunaan transportasi publik
    - `wind_speed`: Kecepatan angin
    - `precipitation`: Curah hujan
    """)
    
    st.markdown("### Model Matematis")
    st.markdown('<div class="formula-box">', unsafe_allow_html=True)
    st.latex(r"\frac{dP(t)}{dt} = \alpha(t) - \beta(t) \cdot P(t)")
    st.markdown("dengan:")
    st.latex(r"\alpha(t) = k_0 + s(k_v V(t) + k_i I(t) + k_c C(t) - k_{pt} PT(t))")
    st.latex(r"\beta(t) = b_0 + b_w W(t) + b_r R(t)")
    st.markdown('</div>', unsafe_allow_html=True)
