# Simulasi Pergerakan Harga Saham JSMR dengan Model Binomial dan Geometric Brownian Motion

Proyek ini menganalisis dan mensimulasikan pergerakan harga saham **PT Jasa Marga (Persero) Tbk (JSMR)** menggunakan tiga pendekatan kuantitatif: **Model Binomial Cox-Ross-Rubinstein (CRR)**, **Model Binomial Pendekatan Empiris**, dan **Geometric Brownian Motion (GBM)**. Evaluasi dilakukan berbasis pengujian statistik dan metrik risiko keuangan stokastik.

---

## Struktur Direktori

* **`main/`**
  * `JSMR_18bulan.csv`: Dataset harga saham harian JSMR (periode 18 bulan).
  * `notebook.ipynb`: Jupyter Notebook berisi pemrosesan data, uji stasioneritas & normalitas, estimasi parameter, simulasi Monte Carlo (1.000 iterasi), dan kalkulasi risiko stokastik.
  * `images/`: Visualisasi grafik hasil komputasi.
* **`laporan/`**
  * `laporan-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.pdf`: Laporan proyek.
  * `ppt-simulasi-pergerakan-harga-saham-jsmr-dengan-model-binomial-dalam-bidang-infrastruktur-dan-teknologi.pptx`: Slide presentasi.

---

## Metodologi Analisis

### 1. Pembagian Data (Data Split)
- **Data Training**: 12 bulan pertama (260 hari bursa) untuk estimasi parameter volatilitas ($\sigma$), drift ($\mu$), dan faktor pergerakan harga.
- **Data Testing**: 6 bulan terakhir (130 hari bursa) sebagai pembanding linier data aktual untuk pengujian validasi model.

### 2. Pengujian Statistik Data (EDA)
- **Uji Normalitas (Jarque-Bera)**: Menguji sebaran log return harian ($H_0$: distribusi normal).
- **Uji Stasioneritas (Augmented Dickey-Fuller)**: Memastikan log return harian stasioner ($p < 0.05$).
- **Rolling Volatility**: Evaluasi dinamika volatilitas bergerak (window 20 hari) untuk mengidentifikasi fenomena *volatility clustering*.

### 3. Estimasi Parameter Model

#### A. Model Binomial Cox-Ross-Rubinstein (CRR)
Faktor pergerakan naik ($u$) dan turun ($d$) dihitung menggunakan volatilitas tahunan ($\sigma_{annual}$):
- **Time Step ($\Delta t$)**: $1/252$ (1 hari bursa dari 252 hari setahun).
- **Volatilitas Tahunan**: $\sigma_{annual} = \sigma_{daily} \cdot \sqrt{252}$.
- **Faktor Pergerakan**:
  $$u = e^{\sigma_{annual} \sqrt{\Delta t}} = e^{\sigma_{daily}}$$
  $$d = e^{-\sigma_{annual} \sqrt{\Delta t}} = \frac{1}{u}$$
- **Probabilitas Risk-Neutral ($p$)**:
  $$p = \frac{e^{r_{daily}} - d}{u - d}$$
  Di mana $r_{daily} = r_{annual} / 252$ (suku bunga acuan BI 2024 = 6%).

#### B. Model Binomial Pendekatan Empiris
Parameter diekstraksi dari frekuensi dan rata-rata return historis:
- **Faktor Kenaikan Empiris ($u_{emp}$)**: Rata-rata return ($S_t / S_{t-1}$) saat harga mengalami kenaikan ($\ge 1$).
- **Faktor Penurunan Empiris ($d_{emp}$)**: Rata-rata return ($S_t / S_{t-1}$) saat harga mengalami penurunan ($< 1$).
- **Probabilitas Naik ($p_{emp}$)**: Rasio frekuensi hari ber-return positif terhadap total observasi.

#### C. Geometric Brownian Motion (GBM)
Model kontinu stokastik standar pasar keuangan:
- **Drift Harian ($\mu$)**: $\mu = \text{mean}(log\_returns) + \frac{\sigma_{daily}^2}{2}$.
- **Volatilitas Harian ($\sigma$)**: Standar deviasi log return training.
- **Persamaan Proyeksi**:
  $$S_t = S_{t-1} \cdot e^{(\mu - 0.5 \cdot \sigma^2) + \sigma \cdot Z_t}, \quad Z_t \sim N(0, 1)$$

---

## Hasil & Pembahasan

### 1. Karakteristik Return & Distribusi Volatilitas
- **Volatilitas Harian**: Volatilitas harian JSMR pada data latih tercatat `2,058%` (`32,67%` *annualized*).
- **Stasioneritas (ADF Test)**: Nilai statistik ADF `-17,4325` ($p\text{-value} = 4,758 \times 10^{-30}$) menolak hipotesis nol. Log return bersifat stasioner.
- **Normalitas (Jarque-Bera Test)**: Nilai statistik JB `26,4078` ($p\text{-value} = 1,843 \times 10^{-6}$) menolak normalitas. *Skewness* positif `0,1162` dan *excess kurtosis* `1,6010` menunjukkan distribusi *leptokurtic* (*fat-tails*).
- **Volatility Clustering**: Rolling volatility 20-hari mengonfirmasi tingginya variasi volatilitas temporal di pasar bursa.

![Eksplorasi Data & Statistik Return](main/images/eda_plots.png)

---

### 2. Konstruksi Pohon Binomial
Visualisasi pohon binomial CRR menggambarkan rentang probabilitas harga dari hari ke-0 hingga ke-129. Seiring bertambahnya langkah waktu, cabang binomial meluas untuk mencerminkan akumulasi ketidakpastian.

![Pohon Binomial CRR vs Aktual](main/images/binomial_tree.png)

---

### 3. Proyeksi Monte Carlo
Simulasi 1.000 iterasi lintasan acak sepanjang 130 hari bursa menghasilkan perbandingan berikut:
- **Binomial CRR**: Rata-rata harga akhir lintasan berada pada **Rp 4.125,81** dengan faktor pergerakan ($u \approx 1,0208$, $d \approx 0,9796$).
- **Binomial Empiris**: Rata-rata harga akhir lintasan berada pada **Rp 3.688,95** ($u \approx 1,0139$, $d \approx 0,9844$).
- **Geometric Brownian Motion (GBM)**: Rata-rata harga akhir lintasan berada pada **Rp 3,664,94**, paling mendekati nilai penutupan aktual (**Rp 3.470,00**).

![Monte Carlo Proyeksi Lintasan](main/images/simulation_paths.png)

Interval kepercayaan 95%:

![Proyeksi Interval Kepercayaan 95%](main/images/projections_ci.png)

---

### 4. Evaluasi Distribusi Harga Akhir ($S_T$)
Harga aktual akhir **Rp 3.470,00** berada pada persentil **23,60%** (CRR), **36,20%** (Empiris), dan **44,60%** (GBM). Posisi persentil GBM yang mendekati **50%** menunjukkan keunggulan model GBM dalam menempatkan realisasi data di titik puncak distribusi simulasi.

![Distribusi Harga Akhir Simulasi](main/images/final_price_dist.png)

---

### 5. Pengukuran Risiko Stokastik

#### A. Interval Coverage Probability (ICP) 95%
- **Binomial CRR**: **99,23%**
- **Binomial Empiris**: **97,69%**
- **GBM**: **100,00%**

#### B. Maximum Drawdown (MDD)
- **Data Aktual**: **-18,11%**
- **Simulasi (Rata-rata MDD)**: CRR `-23,29%`, Empiris `-21,46%`, GBM `-27,04%`. Seluruh model mampu memproyeksikan estimasi kerugian maksimum yang konservatif.

![Distribusi Maximum Drawdown Simulasi vs Aktual](main/images/mdd_dist.png)

#### C. Value at Risk (VaR) & Expected Shortfall (ES) 95% Harian
- **Data Aktual**: VaR 95% harian = **2,25%**, Expected Shortfall = **3,59%**.
- **Perbandingan Model**:
  - Model Binomial diskrit menghasilkan nilai VaR dan ES yang identik (CRR: `2,04%`, Empiris: `1,57%`) karena keterbatasan struktur 2-cabang per langkah waktu.
  - Model GBM memodelkan risiko ekor secara dinamis dengan VaR 95% `3,43%` dan ES 95% `4,26%`.

---

## Kesimpulan

1. Model Binomial CRR dan Geometric Brownian Motion (GBM) terbukti efektif dalam membatasi risiko proyeksi (**ICP > 99%**) dan memberikan estimasi drawdown yang aman bagi saham JSMR.
2. Model **GBM** merupakan model proyeksi terbaik untuk jangka menengah karena menghasilkan distribusi harga akhir yang presisi (persentil **44,60%**) dan menangkap kerugian ekstrim (*tail-risk*) secara kontinu.
3. Keterbatasan utama model-model ini terletak pada asumsi volatilitas konstan yang tidak menangkap efek *volatility clustering*. Pengembangan selanjutnya dapat mengintegrasikan model volatilitas dinamis seperti **GARCH**.