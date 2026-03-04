🌊 IoT-Enabled Nitrite Sensor Dashboard
This repository contains a production-ready web application for processing raw Square Wave Voltammetry (SWV) data from an IoT-enabled nitrite sensor. The app automatically detects the nitrite oxidation peak, calculates concentration using pre-calibrated equations, and displays interactive visualizations. It is built with Streamlit and designed for easy deployment on cloud platforms.

✨ Features
📤 Upload raw voltammogram files (Excel or CSV) from your IoT device.

🎯 Automatic peak detection near 0.77 V (nitrite oxidation potential).

📊 Two calibration ranges (low: 0–500 µM, high: 500–5000 µM) with user selection.

📈 Interactive Plotly graphs: voltammogram and calibration curve.

📋 Results displayed as metric cards with peak voltage, current, and calculated concentration.

⚠️ Warnings if concentration may be outside selected range.

📁 Expandable raw data table and download options (CSV results, HTML graph).

📱 Responsive design for mobile and desktop.

☁️ Deployable to Streamlit Cloud for public access.

🧪 Calibration Equations
The sensor uses two linear calibration equations derived from green-synthesized CuO nanoparticles:

Range (µM)	Equation (I in µA, C in µM)	Inverse for concentration
0 – 500	I = 0.0189·C + 1.5206	C = (I - 1.5206) / 0.0189
500 – 5000	I = 0.01335·C + 2.64484	C = (I - 2.64484) / 0.01335
The nitrite oxidation peak is expected at 0.77 V in SWV measurements.
