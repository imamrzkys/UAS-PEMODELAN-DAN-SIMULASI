# Simulasi Dinamika Kualitas Udara (AQI) Berbasis Model Diferensial & RK4

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Aplikasi web Streamlit modern untuk simulasi dinamika kualitas udara menggunakan **model diferensial** dan **metode Runge-Kutta Orde 4 (RK4)**.

## 📋 Deskripsi

Aplikasi ini merepresentasikan penelitian ilmiah:

> **Simulasi Dinamika Kualitas Udara di Kota X Menggunakan Model Diferensial dan Metode Runge–Kutta Orde Empat (RK4): Perbandingan Hasil Simulasi dengan Data AQI Riil**

### Fitur Utama

✅ **Model Matematis Presisi** - Implementasi model diferensial dengan RK4 & Euler  
✅ **Aurora Space Theme** - Dark aurora green-blue-purple dengan glassmorphism  
✅ **Interactive Dashboard** - KPI cards, time series plots, dan analisis mendalam  
✅ **Parameter Optimization** - Random search & coordinate descent  
✅ **Advanced Analysis** - Residuals, correlations, 3D surface plots  
✅ **Export Functionality** - CSV, JSON untuk reproducibility  

## 🚀 Quick Start

### Installation

```bash
# Clone atau download repository
cd UAS

# Install dependencies
pip install -r requirements.txt
```

### Generate Sample Data

```bash
python generate_sample_data.py
```

### Run Application

```bash
streamlit run app.py
```

Aplikasi akan terbuka di browser pada `http://localhost:8501`

## 📊 Model Matematis

### Model Diferensial

```
dP(t)/dt = α(t) - β(t)·P(t)
```

**Laju Emisi:**
```
α(t) = k₀ + s(kᵥV(t) + kᵢI(t) + kcC(t) - kₚₜPT(t))
```

**Laju Dispersi:**
```
β(t) = b₀ + bwW(t) + brR(t)
```

### Metode Numerik RK4

```
Pₙ₊₁ = Pₙ + (Δt/6)(k₁ + 2k₂ + 2k₃ + k₄)
```

## 📁 Struktur File

```
UAS/
├── app.py                      # Main application
├── requirements.txt            # Dependencies
├── generate_sample_data.py     # Sample data generator
├── sample_aqi_data.csv        # Generated sample data
└── README.md                  # This file
```

## 🎯 Cara Penggunaan

1. **Upload Dataset** - CSV dengan kolom: date, region, AQI/PM2.5, vehicle_count, industrial_activity, construction_activity, public_transport_usage, wind_speed, precipitation

2. **Pilih Region** - Select region dari dropdown

3. **Konfigurasi Solver** - Pilih RK4, Euler, atau Compare Both

4. **Adjust Parameters** - Gunakan preset atau manual tuning

5. **Run Simulation** - Klik tombol "▶️ Run Simulation"

6. **Analisis** - Explore tabs:
   - 🔬 Simulation - What-if analysis & stability
   - 🎯 Optimization - Parameter tuning
   - 📊 Analysis - Residuals & correlations
   - 📝 Model Notes - Documentation

7. **Export** - Download hasil simulasi dan parameter

## 🎨 Design Features

- **Aurora Space Theme** - Dark background dengan gradien aurora
- **Glassmorphism Cards** - Semi-transparent dengan blur effect
- **Modern Typography** - Inter font family
- **Responsive Layout** - Optimized untuk laptop standard
- **Smooth Animations** - Hover effects dan transitions

## 📦 Dependencies

- `streamlit >= 1.28.0` - Web framework
- `pandas >= 2.0.0` - Data manipulation
- `numpy >= 1.24.0` - Numerical computing
- `plotly >= 5.17.0` - Interactive visualizations
- `scipy >= 1.11.0` - Scientific computing

## 🔬 Preset Parameters

### Best Smooth Fit (Default)
```python
k0=9.66753, kv=68, ki=98, kc=72, kpt=66, s=0.0396741
b0=0.141867, bw=0, br=0.147397
```

### Dispersion-driven
Emphasizes atmospheric dispersion effects

### Emission-driven
Emphasizes emission sources

## 📊 Sample Dataset

Dataset sample berisi:
- **730 records** (2 regions × 365 days)
- **Regions**: Jakarta, Surabaya
- **Features**: Vehicle count, industrial activity, construction, public transport, wind, precipitation
- **Target**: AQI dan PM2.5

## 🎓 Research Alignment

Aplikasi ini sepenuhnya selaras dengan judul penelitian:
- ✅ Model diferensial eksplisit
- ✅ Implementasi RK4 yang benar
- ✅ Perbandingan simulasi vs data riil
- ✅ Visualisasi komprehensif
- ✅ Parameter optimization
- ✅ Analisis mendalam

## 📝 License

MIT License - Free to use for academic and research purposes

## 👨‍💻 Author

Created for Pemodelan & Simulasi - UAS Project

## 🙏 Acknowledgments

- Streamlit team for the amazing framework
- Plotly for interactive visualizations
- NumPy & SciPy for numerical computing
