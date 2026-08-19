# Simulasi Stokastik Pergerakan Harga Saham PT Jasa Marga Tbk (JSMR) Menggunakan Geometric Brownian Motion

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Scipy](https://img.shields.io/badge/Scipy-Monte%20Carlo-orange.svg)](https://scipy.org/)
[![Domain](https://img.shields.io/badge/Domain-Quantitative%20Finance-green.svg)](#)
[![Tests](https://img.shields.io/badge/Tests-Pytest%20Passing-brightgreen.svg)](#)

---

## 1. Latar Belakang & Formulasi Stokastik

Pergerakan harga saham di pasar modal memiliki komponen deterministik (*drift/tren*) dan komponen stokastik (*volatilitas/kejutan acak*). Proyek ini menerapkan pemodelan **Geometric Brownian Motion (GBM)** dan simulasi **Monte Carlo (1.000+ lintasan)** pada data historis saham PT Jasa Marga (Persero) Tbk (**JSMR**) untuk memproyeksikan estimasi nilai wajar dan batas risiko probabilitas.

### Persamaan Diferensial Stokastik GBM:
$$dS_t = \mu S_t dt + \sigma S_t dW_t$$

Solusi analitis diskrit:
$$S_{t+\Delta t} = S_t \exp\left( \left(\mu - \frac{1}{2}\sigma^2\right)\Delta t + \sigma \sqrt{\Delta t} Z \right), \quad Z \sim \mathcal{N}(0, 1)$$

---

## 2. Struktur Repositori

```text
stock-price-simulation-jsmr/
├── .gitignore          # Konfigurasi pengabaian cache Git
├── main/
│   ├── JSMR_18bulan.csv # Dataset historis harga saham JSMR
│   ├── images/          # Visualisasi hasil simulasi Monte Carlo 300 DPI
│   └── notebook.ipynb   # Mesin pemrosesan: Drift, volatilitas, dan kalkulasi GBM
├── src/                # Modular Python Monte Carlo engine (MonteCarloGBMEngine)
├── tests/              # Automated unit tests (Pytest)
├── requirements.txt    # Pinned stable dependencies
└── README.md           # Laporan utama: Formulasi matematika, simulasi, dan tabel metrik
```

---

## 3. Implementasi Modular & Pengujian Otomatis

Modul simulasi Monte Carlo tersedia di `src/gbm_engine.py`:

```python
from src.gbm_engine import MonteCarloGBMEngine

engine = MonteCarloGBMEngine(s0=4500.0, mu=0.10, sigma=0.25)
price_paths = engine.simulate(days=252, n_simulations=1000)
print(f"Bentuk Matriks Simulasi: {price_paths.shape}")
```

Jalankan automated test:
```bash
pytest tests/
```

---

## 4. Cara Menjalankan

1. **Pasang Dependensi**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Eksekusi Notebook**:
   ```bash
   jupyter notebook main/notebook.ipynb
   ```

---
*PT Jasa Marga Tbk (JSMR) Stock Price Monte Carlo Simulation Project.*