# FP ML | Fiscycle

Forecasting pH, suhu air, dan kekeruhan kolam pada horizon 30, 60, dan 90 menit. Repo ini menyediakan paket acuan untuk mengembangkan subeksperimen E01–E05 pada pasangan data yang sama.

## Mulai

Gunakan Python 3.13 dan pasang dependensi dari [requirements.txt](requirements.txt). Rerun koreksi memakai Python 3.13.3, pandas 3.1.0, NumPy 2.5.4, dan scikit-learn 1.9.1. Buka folder eksperimen_fiscycle sebagai folder kerja kernel Jupyter atau VS Code. Jalankan notebook secara berurutan agar E04 mendapat fitur E02/E03 dan E05 mendapat prediksi semua eksperimen.

1. [00 Landasan data](eksperimen_fiscycle/00_Landasan_Data.ipynb) memeriksa snapshot bersama.
2. [E01 Baseline](eksperimen_fiscycle/E01_Baseline_Forecasting.ipynb) melatih Linear Regression dengan delapan fitur asli IoT dan cuaca serta acuan tiga fitur IoT pada pasangan yang sama.
3. [E02 Lag](eksperimen_fiscycle/E02_Lag_Based_Forecasting.ipynb) menambahkan lag sensor.
4. [E03 Feature engineering](eksperimen_fiscycle/E03_Advanced_Feature_Engineering.ipynb) menambahkan ringkasan sensor, selisih suhu, dan siklus jam.
5. [E04 Model individual](eksperimen_fiscycle/E04_Individual_Model_Optimization.ipynb) memilih model dari blok internal train dan melaporkan Linear Regression 20 fitur sebagai acuan.
6. [E05 Ensemble](eksperimen_fiscycle/E05_Hybrid_Ensemble_Modelling.ipynb) menggabungkan prediksi serta membandingkan seluruh eksperimen pada validation.

[EDA](eda.ipynb) bisa dijalankan dari root repo untuk melihat pola IoT dan cuaca pada train. Keputusan data dan progres eksperimen tercatat di [PROJECT_STATE.md](PROJECT_STATE.md).

## Data dan evaluasi

[data_final.csv](eksperimen_fiscycle/data_final.csv) memuat 20.316 origin dan 45 kolom. Kolom split dan eligible_* menyimpan pembagian serta pasangan per target dan horizon. [Split manifest](eksperimen_fiscycle/split_manifest.csv) menyimpan batas waktu dan jumlah baris train serta validation.

| Split | Periode WIB, 2026 | Origin | Pasangan |
|---|---|---:|---:|
| Train | 22 Agu 18:17:48 – 13 Okt 14:06:22 | 16.731 | 143.120 |
| Validation | 13 Okt 14:09:23 – 21 Okt 04:44:46 | 3.585 | 31.668 |

Locked test disimpan oleh pengelola data untuk evaluasi final. Fitur cuaca berasal dari Open-Meteo historis dan dipasangkan ke waktu IoT dengan backward as-of. Unit kekeruhan mengikuti logger. Detail protokol tercatat di [EXPERIMENTS.md](EXPERIMENTS.md).

## Kerja tim

Buat branch dan notebook tersendiri untuk setiap subeksperimen. Gunakan snapshot, split, dan pasangan yang sama agar skor bisa dibandingkan. Pilih konfigurasi dari train dan validation sesuai protokol. Cantumkan perbedaan fitur atau model serta MAE, RMSE, R², dan N di pull request.

Folder hasil/ menerima output dari notebook. Dua CSV acuan IoT saja di folder itu dibuat oleh E01 dan dipakai E05. E04 menulis prediksi dan metrik seluruh kandidat ke `E04_candidate_predictions.csv` dan `E04_candidate_metrics.csv`. Konfigurasi terbaik tersimpan di `E04_selection.csv`. Artefak turunan selain dua CSV acuan IoT dihasilkan ulang oleh notebook.
