import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import io

# ---------------------------
# Page Configuration
# ---------------------------
st.set_page_config(
    page_title="Nitrite Sensor IoT Dashboard",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------
# Custom CSS for better styling
# ---------------------------
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #2E86C1;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2874A6;
        margin-top: 1rem;
    }
    .info-box {
        background-color: #EBF5FB;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #2E86C1;
    }
    .result-box {
        background-color: #D4EFDF;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #28B463;
        font-size: 1.2rem;
    }
    .stButton>button {
        background-color: #2E86C1;
        color: white;
        font-weight: bold;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Title and description
# ---------------------------
st.markdown('<p class="main-header">🌊 IoT-Enabled Nitrite Sensor Dashboard</p>', unsafe_allow_html=True)
st.markdown("""
<div class="info-box">
This dashboard processes raw SWV voltammograms from your IoT device.  
Upload an Excel file with columns: <b>Voltage (V)</b> and <b>Current (µA)</b>.  
The nitrite oxidation peak appears at <b>0.77 V</b>. Concentration is calculated using pre-calibrated equations.
</div>
""", unsafe_allow_html=True)

# ---------------------------
# Sidebar for inputs
# ---------------------------
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/experimental.png", width=80)  # optional icon
    st.markdown("## ⚙️ Settings")
    st.markdown("---")
    
    # Calibration range selection
    cal_range = st.radio(
        "Select expected concentration range:",
        options=["Low (0–500 µM)", "High (500–5000 µM)"],
        index=0,
        help="Choose based on expected nitrite level. The appropriate calibration equation will be used."
    )
    
    st.markdown("---")
    st.markdown("**Peak Detection Parameters**")
    peak_tolerance = st.slider(
        "Voltage tolerance around 0.77 V (V):",
        min_value=0.01,
        max_value=0.20,
        value=0.05,
        step=0.01,
        help="Search for the peak within ± this value around 0.77 V."
    )
    
    st.markdown("---")
    st.markdown("**📤 Upload Data**")
    uploaded_file = st.file_uploader(
        "Choose an Excel file",
        type=["xlsx", "xls", "csv"],
        help="File must contain 'Voltage (V)' and 'Current (µA)' columns."
    )

# ---------------------------
# Helper functions
# ---------------------------
def detect_peak(df, target_v=0.77, tol=0.05):
    """Find peak current near target voltage."""
    mask = (df['Voltage (V)'] >= target_v - tol) & (df['Voltage (V)'] <= target_v + tol)
    window = df[mask]
    if window.empty:
        return None, None
    peak_idx = window['Current (µA)'].idxmax()
    peak_v = df.loc[peak_idx, 'Voltage (V)']
    peak_i = df.loc[peak_idx, 'Current (µA)']
    return peak_v, peak_i

def calculate_concentration(current, cal_range):
    """Apply appropriate calibration equation."""
    if cal_range == "Low (0–500 µM)":
        # I = 0.0189*C + 1.5206
        conc = (current - 1.5206) / 0.0189
    else:
        # I = 0.01335*C + 2.64484
        conc = (current - 2.64484) / 0.01335
    return max(conc, 0)  # non-negative

def create_voltammogram_plot(df, peak_v, peak_i, target_v):
    """Create interactive voltammogram with peak marker."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df['Voltage (V)'], y=df['Current (µA)'],
        mode='lines',
        name='SWV',
        line=dict(color='#2E86C1', width=2)
    ))
    if peak_v is not None:
        fig.add_trace(go.Scatter(
            x=[peak_v], y=[peak_i],
            mode='markers',
            name='Detected Peak',
            marker=dict(color='red', size=12, symbol='x')
        ))
    fig.add_vline(x=target_v, line_dash="dash", line_color="gray", opacity=0.5)
    fig.update_layout(
        title="SWV Voltammogram",
        xaxis_title="Voltage (V)",
        yaxis_title="Current (µA)",
        template="plotly_white",
        hovermode='x'
    )
    return fig

def create_calibration_plot(cal_range, measured_i, measured_c):
    """Plot calibration line and measured point."""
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
        name='Calibration curve',
        line=dict(color='green', width=2)
    ))
    if measured_c is not None:
        fig.add_trace(go.Scatter(
            x=[measured_c], y=[measured_i],
            mode='markers',
            name='Your sample',
            marker=dict(color='red', size=12, symbol='circle')
        ))
    fig.update_layout(
        title=f"Calibration Curve ({cal_range})",
        xaxis_title="Concentration (µM)",
        yaxis_title="Current (µA)",
        template="plotly_white",
        annotations=[
            dict(
                x=0.05, y=0.95,
                xref="paper", yref="paper",
                text=eq_text,
                showarrow=False,
                font=dict(size=14, color="green")
            )
        ]
    )
    return fig

# ---------------------------
# Main processing
# ---------------------------
if uploaded_file is not None:
    # Read file
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()
    
    # Validate columns
    required_cols = ['Voltage (V)', 'Current (µA)']
    if not all(col in df.columns for col in required_cols):
        st.error(f"File must contain columns: {required_cols}")
        st.stop()
    
    # Remove any rows with missing values
    df = df.dropna(subset=required_cols)
    
    # Detect peak
    peak_v, peak_i = detect_peak(df, target_v=0.77, tol=peak_tolerance)
    
    if peak_v is None:
        st.warning("No peak detected near 0.77 V. Try adjusting the tolerance or check your data.")
        st.stop()
    
    # Calculate concentration
    conc = calculate_concentration(peak_i, cal_range)
    
    # Display results in columns
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Peak Voltage", f"{peak_v:.3f} V")
    with col2:
        st.metric("Peak Current", f"{peak_i:.2f} µA")
    with col3:
        st.metric("Calculated Concentration", f"{conc:.2f} µM")
    
    # Show additional info
    if cal_range == "Low (0–500 µM)" and conc > 500:
        st.warning("⚠️ Calculated concentration exceeds the selected low range. Consider using the high range for more accurate results.")
    elif cal_range == "High (500–5000 µM)" and conc < 500:
        st.info("ℹ️ Calculated concentration is below 500 µM. The low range calibration may be more accurate.")
    
    st.markdown("---")
    
    # Create plots
    fig1 = create_voltammogram_plot(df, peak_v, peak_i, 0.77)
    fig2 = create_calibration_plot(cal_range, peak_i, conc)
    
    # Display plots side by side
    left_col, right_col = st.columns(2)
    with left_col:
        st.plotly_chart(fig1, use_container_width=True)
    with right_col:
        st.plotly_chart(fig2, use_container_width=True)
    
    # Optional: show data table
    with st.expander("📋 View Raw Data"):
        st.dataframe(df, use_container_width=True)
    
    # Download results
    st.markdown("---")
    st.markdown("### 📥 Download Report")
    
    # Prepare report data
    report_df = pd.DataFrame({
        'Parameter': ['Peak Voltage (V)', 'Peak Current (µA)', 'Concentration (µM)', 'Calibration Range'],
        'Value': [f"{peak_v:.4f}", f"{peak_i:.4f}", f"{conc:.4f}", cal_range]
    })
    
    # Create CSV
    csv = report_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Results as CSV",
        data=csv,
        file_name="nitrite_results.csv",
        mime="text/csv"
    )
    
    # Option to export figure as PNG (via Plotly)
    # For simplicity, we provide a download link for the voltammogram as HTML
    with open("voltammogram.html", "w") as f:
        f.write(fig1.to_html())
    with open("voltammogram.html", "rb") as f:
        st.download_button(
            label="Download Voltammogram (HTML)",
            data=f,
            file_name="voltammogram.html",
            mime="text/html"
        )
else:
    st.info("👈 Please upload an Excel file to begin.")

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.markdown(
    "<center><small>IoT Nitrite Sensor Dashboard | Calibration equations from green-synthesized CuONPs | © 2026</small></center>",
    unsafe_allow_html=True
)