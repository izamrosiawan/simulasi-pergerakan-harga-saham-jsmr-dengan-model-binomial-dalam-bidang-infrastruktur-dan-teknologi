# Simulasi Pergerakan Harga Saham JSMR dengan Model Binomial

Proyek ini bertujuan untuk mensimulasikan pergerakan harga saham **PT Jasa Marga (Persero) Tbk (JSMR)** menggunakan **Model Binomial (Cox-Ross-Rubinstein & Pendekatan Empiris)** melalui simulasi **Monte Carlo**. Analisis dilakukan pada sektor infrastruktur dan teknologi untuk mengevaluasi akurasi prediksi model terhadap pergerakan harga saham riil.

---

## 📂 Struktur Proyek

Berikut adalah struktur direktori dari repositori ini:

*   📂 **`main/`**
    *   📄 [JSMR_18bulan.csv](file:///c:/Users/LENOVO/Documents/GitHub/simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi/main/JSMR_18bulan.csv) - Dataset harga saham harian JSMR selama periode 18 bulan.
    *   📓 [kode-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.ipynb](file:///c:/Users/LENOVO/Documents/GitHub/simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi/main/kode-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.ipynb) - Jupyter Notebook berisi implementasi kode Python untuk pemrosesan data, perhitungan parameter, simulasi Monte Carlo, dan evaluasi hasil.
*   📂 **`laporan/`**
    *   📕 [laporan-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.pdf](file:///c:/Users/LENOVO/Documents/GitHub/simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi/laporan/laporan-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.pdf) - Laporan lengkap analisis pergerakan saham JSMR.
    *   📊 [ppt-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.pptx](file:///c:/Users/LENOVO/Documents/GitHub/simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi/laporan/ppt-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.pptx) - Presentasi ringkas proyek simulasi.

---

## 📈 Metodologi Penelitian

### 1. Pembagian Data (Data Split)
Data saham harian JSMR dibagi menjadi dua bagian:
*   **Data Training**: 12 bulan pertama (260 hari perdagangan) digunakan untuk estimasi parameter volatilitas ($\sigma$) dan probabilitas pergerakan.
*   **Data Testing**: 6 bulan terakhir (130 hari perdagangan) digunakan sebagai data pembanding (aktual) untuk mengukur tingkat akurasi simulasi.

### 2. Estimasi Parameter Model

#### A. Metode Cox-Ross-Rubinstein (CRR)
Metode CRR mengasumsikan pergerakan harga saham di masa depan dipengaruhi oleh volatilitas historis saham ($\sigma$) dan tingkat suku bunga bebas risiko harian ($r_{daily}$).
*   **Time Step ($\Delta t$)**: $1/252$ (merepresentasikan 1 hari bursa dari 252 hari perdagangan setahun).
*   **Faktor Kenaikan Harga ($u$)**:
    $$u = e^{\sigma \sqrt{\Delta t}}$$
*   **Faktor Penurunan Harga ($d$)**:
    $$d = e^{-\sigma \sqrt{\Delta t}} = \frac{1}{u}$$
*   **Probabilitas Risk-Neutral Naik ($p$)**:
    $$p = \frac{e^{r_{daily} \cdot \Delta t} - d}{u - d}$$

Di mana $r_{annual} = 6\%$ (Suku bunga Bank Indonesia 2024) dan $r_{daily} = r_{annual} / 252$.

#### B. Pendekatan Empiris
Berbeda dengan CRR yang berbasis teori risk-neutral, pendekatan empiris mengekstrak parameter langsung dari data return historis aktual:
*   **Faktor Kenaikan Empiris ($u_{emp}$)**: Rata-rata faktor return ($S_t / S_{t-1}$) saat harga mengalami kenaikan ($\ge 1$).
*   **Faktor Penurunan Empiris ($d_{emp}$)**: Rata-rata faktor return ($S_t / S_{t-1}$) saat harga mengalami penurunan ($< 1$).
*   **Probabilitas Naik Empiris ($p_{emp}$)**: Proporsi frekuensi hari di mana return berharga positif ($\ge 1$) terhadap total hari observasi.

---

## 🧪 Simulasi Monte Carlo & Evaluasi

Proyek ini menjalankan **$1.000$ iterasi simulasi Monte Carlo** sepanjang **$130$ periode testing**:
1.  **Simulasi CRR**: Menggunakan parameter $u_{crr}$, $d_{crr}$, dan $p_{crr}$.
2.  **Simulasi Empiris**: Menggunakan parameter $u_{emp}$, $d_{emp}$, dan $p_{emp}$.

Evaluasi performa dilakukan dengan membandingkan nilai rata-rata lintasan simulasi (*average path*) terhadap harga aktual serta ekspektasi teoretis CRR menggunakan metrik:
*   **MAE** (Mean Absolute Error)
*   **MSE** (Mean Squared Error)
*   **MAPE** (Mean Absolute Percentage Error)

---

## 🛠️ Cara Menjalankan

### Persyaratan Sistem
Pastikan Anda telah menginstal pustaka Python berikut:
```bash
pip install numpy pandas matplotlib
```

### Langkah-Langkah Penggunaan
1. Kloning repositori ini ke komputer lokal Anda.
2. Navigasikan ke folder `main/` dan buka file [kode-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.ipynb](file:///c:/Users/LENOVO/Documents/GitHub/simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi/main/kode-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.ipynb) menggunakan Jupyter Notebook atau VS Code.
3. Jalankan seluruh sel kode secara berurutan untuk melihat visualisasi pohon binomial, simulasi lintasan harga Monte Carlo, interval kepercayaan 95%, dan metrik analisis kesalahan.
