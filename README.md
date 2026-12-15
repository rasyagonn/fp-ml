# FP ML | Fiscycle

**Fiscycle** adalah proyek tugas akhir mata kuliah Machine Learning untuk melakukan *multi-horizon time-series forecasting* kualitas air kolam budidaya lele berbasis data sensor IoT dan data meteorologi historis. Model memprediksi tiga parameter utama (**pH**, **suhu air**, dan **kekeruhan/turbidity**) pada tiga horizon waktu (**30**, **60**, dan **90 menit** ke depan) sebagai sembilan tugas regresi terarah (*supervised regression*).

---

## Permasalahan dan Penyelesaian

### Permasalahan
Sistem pemantauan kualitas air kolam lele berbasis IoT sebelumnya hanya bersifat **reaktif**—hanya menampilkan kondisi air saat ini tanpa kemampuan memperkirakan perubahan kualitas air dalam waktu dekat. Padahal, fluktuasi pH, suhu air, dan kekeruhan dapat memengaruhi kesehatan ikan secara cepat jika tidak diantisipasi lebih awal.

### Penyelesaian
Kami mengembangkan modul *predictive monitoring* berbasis *classical machine learning* pada data time-series multivariat dengan pendekatan eksperimental bertahap (**E01–E05**) pada dataset, pembagian waktu (*chronological split* 70% train / 15% validation / 15% locked test), dan pasangan evaluasi yang seragam:

1. **E01 — Baseline Machine Learning**: `LinearRegression` dengan 8 fitur asli (3 IoT + 5 cuaca) sebagai tolok ukur awal.
2. **E02 — Lag-Based Forecasting**: mengevaluasi kontribusi fitur lag historis eksplisit secara independen.
3. **E03 — Advanced Feature Engineering**: mengevaluasi fitur rekayasa lanjutan (*rolling statistics*, deviasi lokal, *rate of change*, interaksi cuaca–air, akumulasi cuaca, dan siklus waktu) secara independen dari E02.
4. **E04 — Individual Model Optimization**: menggabungkan fitur terpilih E02 + E03 + fitur asli, melakukan *benchmarking* 20 algoritma klasik (Linear, Bagging, Boosting, Others), dan memilih serta mengoptimasi model terbaik.
5. **E05 — Ensemble Forecasting Optimization**: menggabungkan prediksi model-model terbaik (E02, E03, E04, serta perwakilan keluarga algoritma) untuk menguji peningkatan akurasi prakiraan.

---

## Data dan Asal Usulnya

- **Data Sensor IoT Kolam Lele**: berasal dari sistem pemantauan kolam lele Fiscycle ([Kolam Ponorogo](https://kolamponorogo.netlify.app/) dan [Papan Pemuka Semua Kolam](https://papanpemukasemuakolam.netlify.app/#)) dengan interval pencatatan nominal 3 menit (periode Agustus–Oktober 2026) yang mencakup `ph`, `water_temp`, dan `turbidity`.
- **Data Cuaca Historis**: berasal dari [Open-Meteo](https://open-meteo.com/) dengan variabel per jam (`air_temperature`, `relative_humidity`, `precipitation`, `solar_radiation`, `wind_speed`) yang dipasangkan ke waktu origin IoT menggunakan *backward as-of merge*.
- **Dataset Kerja (`data/data_final.csv`)**: memuat **20.316 origin** dan **45 kolom** yang terbagi secara kronologis menjadi:
  - **Train**: 16.731 origin (143.120 pasangan evaluasi) — `22 Agu 2026 18:17:48` s.d. `13 Okt 2026 14:06:22` WIB.
  - **Validation**: 3.585 origin (31.668 pasangan evaluasi) — `13 Okt 2026 14:09:23` s.d. `21 Okt 2026 04:44:46` WIB.
  - **Locked Test**: disimpan terpisah untuk evaluasi akhir setelah konfigurasi model dibekukan.

---

## Struktur Repositori

```text
fp-ml/
├── data/
│   └── data_final.csv
├── notebooks/
│   ├── 00_Landasan_Data.ipynb
│   ├── 01_EDA.ipynb
│   ├── E01_Baseline_Forecasting.ipynb
│   ├── E02_Lag_Based_Forecasting.ipynb
│   ├── E03_Advanced_Feature_Engineering.ipynb
│   ├── E04_Individual_Model_Optimization.ipynb
│   └── E05_Hybrid_Ensemble_Modelling.ipynb
├── scripts/
│   └── prepare_e05_inner.py
├── results/
│   ├── benchmark_details.csv
│   ├── reference_iot_only_metrics.csv
│   └── reference_iot_only_predictions.csv
├── EXPERIMENTS.md
├── PROJECT_STATE.md
├── README.md
└── requirements.txt
```

---

## Identitas Tim

| No | Nama | NRP | Pembagian Skenario |
|---:|---|---|---|
| 1 | Vincent Valentino | `5054251016` | **E04** — Individual Model Optimization |
| 2 | Sandi Suryo Nugroho | `5054251020` | **E03** — Advanced Feature Engineering |
| 3 | Rasya Gonawi | `5054251021` | **E05** — Ensemble Forecasting Optimization |
| 4 | Muhammad Fardan Hafidz | `5054251032` | **E01** — Baseline Machine Learning |
| 5 | Maulana Ryhs Pradana | `5054251041` | **E02** — Lag-Based Forecasting |

---

## Referensi

- **Credit Paper**: https://arxiv.org/abs/2309.16951
- **Asal Dataset IoT**:
  - [Kolam Ponorogo](https://kolamponorogo.netlify.app)
  - [Papan Pemuka Semua Kolam](https://papanpemukasemuakolam.netlify.app)
- **Asal Dataset Cuaca**:
  - [Open-Meteo Historical Weather API](https://open-meteo.com/)
