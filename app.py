import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import io
import base64

# ---------------------------
# Page Configuration
# ---------------------------
st.set_page_config(
    page_title="NITRITE SENSOR • IoT",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------
# Custom CSS for Stunning Visuals
# ---------------------------
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

    /* Global styles */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Main container with gradient background */
    .main > div {
        background: linear-gradient(145deg, #f6f9fc 0%, #e6f0f5 100%);
        padding: 1rem;
    }

    /* Glass card effect */
    .glass-card {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }

    /* Header with wave animation */
    .wave-header {
        background: linear-gradient(90deg, #1e3c72, #2a5298);
        color: white;
        padding: 2rem 2rem 3rem;
        border-radius: 0 0 30px 30px;
        position: relative;
        overflow: hidden;
    }
    .wave-header::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        width: 100%;
        height: 30px;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 320"><path fill="%23f6f9fc" fill-opacity="1" d="M0,96L48,112C96,128,192,160,288,160C384,160,480,128,576,122.7C672,117,768,139,864,154.7C960,171,1056,181,1152,170.7C1248,160,1344,128,1392,112L1440,96L1440,320L1392,320C1344,320,1248,320,1152,320C1056,320,960,320,864,320C768,320,672,320,576,320C480,320,384,320,288,320C192,320,96,320,48,320L0,320Z"/></svg>') repeat-x bottom;
        background-size: cover;
    }
    .wave-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 0 2px 5px rgba(0,0,0,0.2);
    }
    .wave-header p {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-top: 0.5rem;
    }

    /* Metric cards */
    .metric-card {
        background: white;
        border-radius: 15px;
        padding: 1.2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        text-align: center;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }
    .metric-label {
        font-size: 0.9rem;
        color: #5f6b7a;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #1e3c72;
    }
    .metric-unit {
        font-size: 1rem;
        color: #7f8c8d;
        margin-left: 4px;
    }

    /* WHO Indicator */
    .who-safe {
        background: #d4edda;
        color: #155724;
        border-radius: 30px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        display: inline-block;
    }
    .who-unsafe {
        background: #f8d7da;
        color: #721c24;
        border-radius: 30px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        display: inline-block;
    }

    /* Smartphone frame for voltammogram */
    .phone-frame {
        background: #1c1c1e;
        border-radius: 40px;
        padding: 12px;
        box-shadow: 0 30px 50px rgba(0,0,0,0.3);
        margin: 0 auto;
        max-width: 400px;
        border: 1px solid #3a3a3c;
    }
    .phone-screen {
        background: white;
        border-radius: 30px;
        overflow: hidden;
        height: 450px;  /* Fixed height for consistency */
        display: flex;
        flex-direction: column;
    }
    .phone-screen > div {
        flex: 1;
        width: 100%;
    }
    .notch {
        background: #1c1c1e;
        width: 140px;
        height: 25px;
        border-radius: 0 0 20px 20px;
        margin: -5px auto 10px;
    }

    /* File uploader styling */
    .upload-area {
        border: 2px dashed #2a5298;
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        background: rgba(42, 82, 152, 0.05);
        transition: all 0.3s;
    }
    .upload-area:hover {
        background: rgba(42, 82, 152, 0.1);
        border-color: #1e3c72;
    }

    /* Buttons */
    .stButton button {
        background: linear-gradient(90deg, #1e3c72, #2a5298);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 0.6rem 2rem;
        font-weight: 600;
        transition: all 0.3s;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .stButton button:hover {
        transform: scale(1.02);
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    }

    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #ffffff 0%, #f0f4f8 100%);
    }

    /* Responsive adjustments */
    @media (max-width: 768px) {
        .wave-header h1 { font-size: 1.8rem; }
        .phone-frame { max-width: 95%; }
        .phone-screen { height: 400px; }
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Header Section
# ---------------------------
st.markdown("""
<div class="wave-header">
    <h1>💧 NitriSense • IoT Dashboard</h1>
    <p>Real-time nitrite monitoring from your smartphone-connected sensor</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------
# Sidebar Inputs (Collapsible by default)
# ---------------------------
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.markdown("---")
    
    cal_range = st.radio(
        "🎯 Expected Concentration Range",
        options=["Low (0–500 µM)", "High (500–5000 µM)"],
        index=0,
        help="Choose based on expected nitrite level. The appropriate calibration equation will be used."
    )
    
    st.markdown("---")
    st.markdown("**🔍 Peak Detection**")
    peak_tolerance = st.slider(
        "Tolerance around 0.77 V (V):",
        min_value=0.01,
        max_value=0.20,
        value=0.05,
        step=0.01,
        help="Search for the peak within ± this value."
    )
    
    st.markdown("---")
    st.markdown("**📤 Upload Data**")
    uploaded_file = st.file_uploader(
        "Choose Excel or CSV file",
        type=["xlsx", "xls", "csv"],
        help="File must contain 'Voltage (V)' and 'Current (µA)' columns."
    )

# ---------------------------
# WHO Guidelines
# ---------------------------
WHO_LIMIT_mgL = 1.0          # mg/L as nitrite
NO2_MOLAR_MASS = 46.0        # g/mol
WHO_LIMIT_uM = (WHO_LIMIT_mgL / NO2_MOLAR_MASS) * 1000  # ≈ 21.74 µM

# ---------------------------
# Helper Functions
# ---------------------------
def detect_peak(df, target_v=0.77, tol=0.05):
    mask = (df['Voltage (V)'] >= target_v - tol) & (df['Voltage (V)'] <= target_v + tol)
    window = df[mask]
    if window.empty:
        return None, None
    peak_idx = window['Current (µA)'].idxmax()
    return df.loc[peak_idx, 'Voltage (V)'], df.loc[peak_idx, 'Current (µA)']

def calculate_concentration(current, cal_range):
    if cal_range == "Low (0–500 µM)":
        conc = (current - 1.5206) / 0.0189
    else:
        conc = (current - 2.64484) / 0.01335
    return max(conc, 0)

def create_stylish_voltammogram(df, peak_v, peak_i, target_v):
    fig = go.Figure()
    # Gradient fill under curve
    fig.add_trace(go.Scatter(
        x=df['Voltage (V)'], y=df['Current (µA)'],
        fill='tozeroy',
        mode='lines',
        line=dict(color='#2a5298', width=3),
        fillcolor='rgba(42,82,152,0.2)',
        name='SWV'
    ))
    if peak_v is not None:
        fig.add_trace(go.Scatter(
            x=[peak_v], y=[peak_i],
            mode='markers+text',
            marker=dict(color='#e74c3c', size=14, line=dict(color='white', width=2)),
            text=['Peak'],
            textposition='top center',
            name=f'Peak @ {peak_i:.2f} µA'
        ))
    # Target line
    fig.add_vline(x=target_v, line_dash="dash", line_color="#95a5a6", opacity=0.7)
    
    fig.update_layout(
        title=dict(text="<b>SWV Voltammogram</b>", font=dict(size=18, color='#1e3c72')),
        xaxis=dict(title="Potential (V)", gridcolor='#e1e8ed'),
        yaxis=dict(title="Current (µA)", gridcolor='#e1e8ed'),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter', size=12),
        hovermode='x unified',
        margin=dict(l=50, r=20, t=60, b=40),
        height=400  # Fixed height for consistent phone frame
    )
    return fig

def create_calibration_plot(cal_range, measured_i, measured_c):
    if cal_range == "Low (0–500 µM)":
        x_vals = np.linspace(0, 500, 100)
        y_vals = 0.0189 * x_vals + 1.5206
        eq_text = "I = 0.0189·C + 1.5206"
    else:
        x_vals = np.linspace(500, 5000, 100)
        y_vals = 0.01335 * x_vals + 2.64484
        eq_text = "I = 0.01335·C + 2.64484"
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=x_vals, y=y_vals,
        mode='lines',
        line=dict(color='#27ae60', width=3),
        name='Calibration'
    ))
    if measured_c is not None:
        fig.add_trace(go.Scatter(
            x=[measured_c], y=[measured_i],
            mode='markers',
            marker=dict(color='#e74c3c', size=14, line=dict(color='white', width=2)),
            name='Your Sample'
        ))
    fig.update_layout(
        title=dict(text="<b>Calibration Curve</b>", font=dict(size=18, color='#1e3c72')),
        xaxis=dict(title="Concentration (µM)", gridcolor='#e1e8ed'),
        yaxis=dict(title="Current (µA)", gridcolor='#e1e8ed'),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter', size=12),
        annotations=[
            dict(
                x=0.05, y=0.95, xref='paper', yref='paper',
                text=eq_text, showarrow=False,
                font=dict(size=14, color='#27ae60', family='Inter')
            )
        ],
        margin=dict(l=50, r=20, t=60, b=40),
        height=400
    )
    return fig

# ---------------------------
# Main Content Area
# ---------------------------
if uploaded_file is not None:
    # Read file
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as e:
        st.error(f"❌ Error reading file: {e}")
        st.stop()
    
    # Validate columns
    required_cols = ['Voltage (V)', 'Current (µA)']
    if not all(col in df.columns for col in required_cols):
        st.error(f"File must contain columns: {required_cols}")
        st.stop()
    
    df = df.dropna(subset=required_cols)
    
    # Detect peak
    peak_v, peak_i = detect_peak(df, target_v=0.77, tol=peak_tolerance)
    
    if peak_v is None:
        st.warning("⚠️ No peak detected near 0.77 V. Adjust tolerance or check your data.")
        st.stop()
    
    # Calculate concentration
    conc_uM = calculate_concentration(peak_i, cal_range)
    conc_mgL = (conc_uM * NO2_MOLAR_MASS) / 1000
    
    # Determine safety
    is_safe = conc_mgL <= WHO_LIMIT_mgL
    
    # ---------------------------
    # Display Metric Cards
    # ---------------------------
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Peak Voltage</div>
            <div class="metric-value">{peak_v:.3f}<span class="metric-unit">V</span></div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Peak Current</div>
            <div class="metric-value">{peak_i:.2f}<span class="metric-unit">µA</span></div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Concentration</div>
            <div class="metric-value">{conc_uM:.2f}<span class="metric-unit">µM</span></div>
            <div style="font-size:0.9rem;">{conc_mgL:.3f} mg/L</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        safety_class = "who-safe" if is_safe else "who-unsafe"
        safety_text = "✅ SAFE" if is_safe else "❌ EXCEEDS WHO LIMIT"
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">WHO Guideline</div>
            <div class="{safety_class}" style="font-size:1.2rem; padding:0.5rem;">{safety_text}</div>
            <div style="font-size:0.8rem; margin-top:0.5rem;">Limit: {WHO_LIMIT_mgL} mg/L ({WHO_LIMIT_uM:.1f} µM)</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # ---------------------------
    # Voltammogram in Smartphone Frame
    # ---------------------------
    st.markdown("### 📱 Live Voltammogram (Mobile View)")
    fig1 = create_stylish_voltammogram(df, peak_v, peak_i, 0.77)
    
    # Wrap Plotly chart in phone frame
    with st.container():
        st.markdown('<div class="phone-frame"><div class="notch"></div><div class="phone-screen">', unsafe_allow_html=True)
        st.plotly_chart(fig1, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div></div>', unsafe_allow_html=True)
    
    # ---------------------------
    # Calibration Plot
    # ---------------------------
    st.markdown("### 📈 Calibration Reference")
    fig2 = create_calibration_plot(cal_range, peak_i, conc_uM)
    st.plotly_chart(fig2, use_container_width=True)
    
    # ---------------------------
    # Raw Data Expander & Download
    # ---------------------------
    with st.expander("📋 View Raw Data"):
        st.dataframe(df, use_container_width=True, height=200)
    
    st.markdown("---")
    col_down1, col_down2 = st.columns(2)
    with col_down1:
        # Download results as CSV
        report_df = pd.DataFrame({
            'Parameter': ['Peak Voltage (V)', 'Peak Current (µA)', 'Concentration (µM)', 'Concentration (mg/L)', 'WHO Status', 'Calibration Range'],
            'Value': [f"{peak_v:.4f}", f"{peak_i:.4f}", f"{conc_uM:.4f}", f"{conc_mgL:.4f}", 'Safe' if is_safe else 'Exceeds', cal_range]
        })
        csv = report_df.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Download Results (CSV)", data=csv, file_name="nitrite_results.csv", mime="text/csv")
    
    with col_down2:
        # Download voltammogram as HTML (interactive)
        html_str = fig1.to_html(include_plotlyjs='cdn', config={'displayModeBar': False})
        st.download_button("📱 Download Voltammogram (HTML)", data=html_str, file_name="voltammogram.html", mime="text/html")
    
    # ---------------------------
    # Additional Info
    # ---------------------------
    st.info(f"🧪 Using **{cal_range}** calibration. Peak detected at {peak_v:.3f} V.")

else:
    # No file uploaded: show upload prompt with style
    st.markdown("""
    <div class="glass-card" style="text-align:center; padding:3rem;">
        <h2 style="color:#1e3c72;">📤 Upload your first measurement</h2>
        <p style="color:#5f6b7a;">Connect your IoT device via Bluetooth, export the SWV file, and drop it here.</p>
        <div style="font-size:5rem; margin:2rem 0;">📱➡️☁️</div>
        <p style="color:#2a5298;"><strong>Supported formats:</strong> .xlsx, .xls, .csv</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#7f8c8d; font-size:0.9rem;">
    <strong>NitriSense • IoT Nitrite Sensor</strong> | Calibration from green-synthesized CuONPs<br>
    WHO limit: 1 mg/L (21.74 µM) | © 2026
</div>
""", unsafe_allow_html=True)
