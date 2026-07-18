# Simulasi Pergerakan Harga Saham JSMR dengan Model Binomial dan Geometric Brownian Motion

Proyek ini bertujuan untuk mensimulasikan pergerakan harga saham **PT Jasa Marga (Persero) Tbk (JSMR)** menggunakan tiga pendekatan: **Model Binomial Cox-Ross-Rubinstein (CRR)**, **Model Binomial Pendekatan Empiris**, dan **Geometric Brownian Motion (GBM)**. Analisis ini diuji secara statistik dan dievaluasi menggunakan metrik risiko keuangan untuk memberikan analisis yang mendalam dan kredibel bagi kebutuhan *Data Analyst* / *Quantitative Analyst*.

---

## 📂 Struktur Proyek

Berikut adalah struktur direktori dari repositori ini:

*   📂 **`main/`**
    *   📄 `JSMR_18bulan.csv` - Dataset harga saham harian JSMR selama periode 18 bulan.
    *   📓 `notebook.ipynb` - Jupyter Notebook berisi implementasi lengkap Python untuk pemrosesan data, uji statistik stasioneritas & normalitas, estimasi parameter, simulasi Monte Carlo (1.000 iterasi), serta analisis risiko stokastik.
    *   📂 `images/` - Kumpulan grafik dan plot visual hasil komputasi.
*   📂 **`laporan/`**
    *   📕 `laporan-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.pdf` - Laporan lengkap analisis.
    *   📊 `ppt-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.pptx` - Presentasi ringkas proyek.

---

## 📈 Alur Analisis & Metodologi

### 1. Pembagian Data (Data Split)
Data saham harian JSMR dibagi menjadi:
*   **Data Training**: 12 bulan pertama (260 hari perdagangan) untuk estimasi parameter volatilitas ($\sigma$), drift ($\mu$), dan faktor pergerakan.
*   **Data Testing**: 6 bulan terakhir (130 hari perdagangan) sebagai data pembanding aktual untuk mengukur tingkat akurasi simulasi.

### 2. Eksplorasi Data & Pengujian Statistik (EDA Lanjutan)
Untuk memvalidasi kelayakan asumsi model terhadap data riil, dilakukan:
*   **Uji Normalitas (Jarque-Bera)**: Menguji apakah return harian berdistribusi normal. Hasil uji menunjukkan return JSMR memiliki karakteristik *fat-tails* (excess kurtosis > 0) dan menolak H0 (tidak berdistribusi normal sempurna).
*   **Uji Stasioneritas (Augmented Dickey-Fuller)**: Membuktikan bahwa log return harian bersifat stasioner ($p < 0.05$).
*   **Rolling Volatility**: Menganalisis pergerakan volatilitas historis (window 20 hari) untuk mengamati adanya fenomena *volatility clustering*.

### 3. Estimasi Parameter Model

#### A. Metode Cox-Ross-Rubinstein (CRR) - Terkoreksi
Faktor kenaikan ($u$) dan penurunan ($d$) didasarkan pada volatilitas tahunan ($\sigma_{annual}$):
*   **Time Step ($\Delta t$)**: $1/252$ (1 hari bursa dari 252 hari setahun).
*   **Volatilitas Tahunan**: $\sigma_{annual} = \sigma_{daily} \cdot \sqrt{252}$.
*   **Faktor Pergerakan**:
    $$u = e^{\sigma_{annual} \sqrt{\Delta t}} = e^{\sigma_{daily}}$$
    $$d = e^{-\sigma_{annual} \sqrt{\Delta t}} = \frac{1}{u}$$
*   **Probabilitas Risk-Neutral Naik ($p$)**:
    $$p = \frac{e^{r_{daily}} - d}{u - d}$$
    Di mana $r_{daily} = r_{annual} / 252$ (menggunakan suku bunga Bank Indonesia 2024 sebesar 6%).

#### B. Pendekatan Empiris
Parameter diekstraksi langsung dari pola return historis aktual:
*   **Faktor Kenaikan Empiris ($u_{emp}$)**: Rata-rata return ($S_t / S_{t-1}$) saat harga mengalami kenaikan ($\ge 1$).
*   **Faktor Penurunan Empiris ($d_{emp}$)**: Rata-rata return ($S_t / S_{t-1}$) saat harga mengalami penurunan ($< 1$).
*   **Probabilitas Naik Empiris ($p_{emp}$)**: Proporsi frekuensi hari di mana return berharga positif ($\ge 1$) terhadap total hari observasi.

#### C. Geometric Brownian Motion (GBM)
Model kontinu standar industri keuangan:
*   **Drift Harian ($\mu$)**: $\mu = \text{mean}(log\_returns) + \frac{\sigma_{daily}^2}{2}$.
*   **Volatilitas Harian ($\sigma$)**: Standar deviasi log return training.
*   **Persamaan Proyeksi**:
    $$S_t = S_{t-1} \cdot e^{(\mu - 0.5 \cdot \sigma^2) + \sigma \cdot Z_t}, \quad Z_t \sim N(0, 1)$$

---

## 📊 Hasil dan Pembahasan

### 1. Karakteristik Return & Distribusi Volatilitas
Uji statistik dan eksplorasi data log return saham JSMR menghasilkan kesimpulan penting:
*   **Volatilitas**: Volatilitas harian JSMR pada periode training tercatat sebesar `2.058%` atau sekitar `32.67%` jika ditahunkan (*annualized*).
*   **Stasioneritas (ADF Test)**: Nilai statistik ADF sebesar `-17.4325` dengan $p\text{-value} = 4.758 \times 10^{-30}$ (sangat di bawah alpha 5%). Hal ini membuktikan log return saham stasioner (bebas tren temporal) dan layak digunakan dalam model stokastik.
*   **Normalitas (Jarque-Bera Test)**: Statistik JB sebesar `26.4078` dengan $p\text{-value} = 1.843 \times 10^{-6}$ (menolak H0). Hasil ini didukung oleh nilai *skewness* positif `0.1162` dan *excess kurtosis* `1.6010` yang menegaskan adanya distribusi ekor gemuk (*leptokurtic* / *fat-tails*).
*   **Volatility Clustering**: Grafik *Rolling Volatility* 20 hari menunjukkan fluktuasi volatilitas yang dinamis (tidak konstan), mengindikasikan adanya kelompok-kelompok periode volatilitas tinggi dan rendah di pasar bursa nyata.

![Eksplorasi Data & Statistik Return](main/images/eda_plots.png)

---

### 2. Pohon Binomial (Binomial Tree)
Visualisasi pohon binomial CRR menggambarkan spektrum kemungkinan pergerakan harga saham JSMR dari hari ke-0 hingga ke-129. 
*   **Cabang Pohon**: Semakin bertambah hari bursa, lebar cabang binomial semakin meluas secara eksponensial untuk menggambarkan ketidakpastian masa depan yang kian besar.
*   **Ekspektasi Teoritis**: Nilai rata-rata teoritis pohon binomial (*risk-neutral expectation*) cenderung bergerak linier meningkat mengikuti tren positif bebas risiko ($r_{daily}$), sedangkan harga aktual mengalami fluktuasi riil pasar yang cenderung turun setelah hari ke-40.

![Pohon Binomial CRR vs Aktual](main/images/binomial_tree.png)

---

### 3. Simulasi Monte Carlo (Proyeksi Lintasan Harga)
Dengan melakukan 1.000 iterasi lintasan acak sepanjang 130 hari bursa:
*   **Metode Binomial CRR (Terkoreksi)**: Dengan rentang faktor pergerakan ($u \approx 1.0208$ dan $d \approx 0.9796$), simulasi menghasilkan penyebaran lintasan yang realistis dan lebar. Rata-rata lintasan akhir berada pada **Rp 4,125.81**.
*   **Metode Binomial Empiris**: Memiliki faktor kenaikan lebih kecil ($u \approx 1.0139$, $d \approx 0.9844$). Lintasan Monte Carlo yang dihasilkan cenderung lebih padat dan sempit, dengan rata-rata lintasan akhir berada pada **Rp 3,688.95**.
*   **Model Geometric Brownian Motion (GBM)**: Lintasan kontinu stokastik GBM menghasilkan penyebaran sebaran harga yang halus dan dinamis, dengan rata-rata lintasan akhir berada pada **Rp 3,664.94** (paling mendekati harga aktual akhir Rp 3,470.00).

![Monte Carlo Proyeksi Lintasan](main/images/simulation_paths.png)

Perbandingan visual di bawah ini menunjukkan proyeksi rata-rata beserta batas interval kepercayaan 95% dari masing-masing model terhadap pergerakan harga aktual.

![Proyeksi Interval Kepercayaan 95%](main/images/projections_ci.png)

---

### 4. Analisis Distribusi Harga Akhir ($S_T$)
Histogram di bawah ini menyajikan frekuensi persebaran harga penutupan simulasi pada hari ke-130:
*   **Posisi Harga Aktual**: Harga aktual akhir sebesar **Rp 3,470.00** berada pada persentil **23.60%** pada CRR, **36.20%** pada Empiris, dan **44.60%** pada GBM.
*   **Akurasi Distribusi**: Nilai persentil GBM yang paling mendekati **50%** menunjukkan bahwa model GBM adalah model proyeksi terbaik karena harga aktual berada tepat di tengah-tengah rentang probabilitas puncak simulasi.

![Distribusi Harga Akhir Simulasi](main/images/final_price_dist.png)

---

### 5. Pengukuran Risiko Stokastik

Sebagai Data Analyst, evaluasi model didasarkan pada metrik risiko stokastik berikut:

#### A. Interval Coverage Probability (ICP) 95%
ICP mengukur seberapa sering harga aktual berada di dalam selang kepercayaan 95% model.
*   **Binomial CRR**: **99.23%** (sangat aman).
*   **Binomial Empiris**: **97.69%** (sangat presisi mendekati target 95%).
*   **GBM Model**: **100.00%** (semua pergerakan aktual tertampung di dalam batas risiko).

#### B. Maximum Drawdown (MDD)
MDD mengukur risiko penurunan maksimum dari puncak ke palung sepanjang masa testing:
*   **Harga Aktual**: memiliki penarikan maksimum sebesar **-18.11%**.
*   **Hasil Simulasi**: Rata-rata MDD simulasi CRR sebesar `-23.29%`, Empiris `-21.46%`, dan GBM `-27.04%`. Semua model berhasil mengantisipasi risiko penurunan riil, dengan GBM bertindak paling konservatif/aman dalam mengestimasi potensi kerugian terburuk.

![Distribusi Maximum Drawdown Simulasi vs Aktual](main/images/mdd_dist.png)

#### C. Value at Risk (VaR) & Expected Shortfall (ES) 95% Harian
Mengukur potensi kerugian return harian ekstrem:
*   **Aktual**: VaR harian 95% sebesar **2.25%** dengan rata-rata kerugian di bawah batas tersebut (Expected Shortfall) sebesar **3.59%**.
*   **Analisis Kuantitatif**:
    *   Model **Binomial (CRR & Empiris)** memiliki nilai VaR dan ES yang identik (CRR: `2.04%`, Empiris: `1.57%`). Hal ini merupakan keterbatasan struktural dari model binomial diskrit yang hanya mengizinkan dua status pergerakan per langkah, sehingga tidak dapat memodelkan ekor distribusi return (*leptokurtic*) secara dinamis.
    *   Model **GBM** menghasilkan estimasi risiko ekor yang dinamis (VaR 95%: `3.43%` & ES 95%: `4.26%`) karena dibangun di atas distribusi normal kontinu yang mampu memproyeksikan kerugian lebih besar dengan lebih baik.

---

## 📝 Kesimpulan Analisis

1.  **Validitas Model**: Model Binomial CRR (setelah volatilitas dikoreksi) dan Geometric Brownian Motion (GBM) memiliki akurasi cakupan risiko (**ICP > 99%**) dan estimasi drawdown yang sangat realistis untuk saham sektor infrastruktur seperti JSMR.
2.  **Model Rekomendasi**: **GBM** merupakan model terbaik untuk proyeksi jangka menengah karena pergerakan kontinu stokastiknya menempatkan harga aktual di persentil tengah (**44.60%**) dan mampu memodelkan tail-risk harian secara dinamis (tidak membatasi nilai ES = VaR seperti pada model diskrit Binomial).
3.  **Keterbatasan**: Asumsi volatilitas konstan dalam model ini mengabaikan fenomena *volatility clustering* yang terdeteksi pada grafik return. Pemodelan masa depan dapat ditingkatkan menggunakan model volatilitas dinamis seperti **GARCH**.

---

## 🛠️ Cara Menjalankan

### Persyaratan Sistem
Pastikan Anda telah menginstal pustaka Python berikut:
```bash
pip install numpy pandas matplotlib scipy statsmodels
```

### Langkah-Langkah Penggunaan
1. Kloning repositori ini.
2. Navigasikan ke folder `main/` dan buka file `notebook.ipynb` menggunakan Jupyter Notebook atau VS Code.
3. Jalankan seluruh sel kode secara berurutan untuk melihat hasil analisis statistik lengkap, visualisasi pohon binomial, simulasi lintasan Monte Carlo, perbandingan interval kepercayaan, dan metrik risiko keuangan.