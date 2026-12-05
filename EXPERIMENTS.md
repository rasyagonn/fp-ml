# Protokol eksperimen Fiscycle

Revisi 4 Desember 2026. Fiscycle menguji kemampuan forecasting pH, suhu air, dan turbidity pada 30, 60, dan 90 menit. Semua eksperimen melaporkan sembilan tugas regresi dengan point forecast.

| Eksperimen | Pertanyaan | Status pekerjaan saat ini |
|---|---|---|
| E01 — Baseline Forecasting | Seberapa baik Linear Regression dengan fitur asli IoT dan cuaca? | Sembilan model direct forecast selesai diuji di validation |
| E02 — Lag-Based Forecasting | Apakah observasi masa lalu yang dijadikan fitur memberi nilai tambah? | Versi awal diuji di validation |
| E03 — Advanced Feature Engineering | Apakah fitur sensor, waktu, dan cuaca meningkatkan performa? | Versi awal diuji di validation |
| E04 — Individual Model & Hyperparameter Optimization | Apakah konfigurasi model individual meningkatkan skor validation pada fitur hasil E02/E03? | Versi awal diuji di validation |
| E05 — Hybrid & Ensemble Modelling | Apakah kombinasi prediksi memberi peningkatan pada pasangan yang sama? | Lima konfigurasi diuji di validation |

## Data dan split bersama

- Tiga split berurutan memakai 70%, 15%, dan 15% jumlah origin IoT setelah cutoff. Repo tim berisi train dan validation. README menyimpan batas aktual. Train digunakan untuk fit transformasi dan model. Validation digunakan untuk perbandingan. Konfigurasi E04 dipilih pada blok kronologis di dalam train. Test tetap dikunci sampai konfigurasi E01–E05 dibekukan.
- Target menggunakan observasi finite yang lolos cleaning, dicocokkan dengan waktu t+h terdekat dalam ±90 detik. Timestamp nominal dan aktual harus berada dalam rentang segmen dan split origin. Input historis dari partisi sebelumnya bisa dipakai sebagai konteks kausal dalam segmen yang sama.
- Flag `eligible_*` di `data_final.csv` mendefinisikan pasangan setiap target dan horizon yang tersedia untuk tim. Origin harus memiliki nilai sensor saat ini, cuaca yang cocok, riwayat segmen minimal 60 menit, dan tiga bacaan valid sensor pada 15 menit terakhir. Jika konfigurasi E02–E05 memiliki kebutuhan riwayat tambahan, tangani secara kausal dan laporkan cakupan. Perubahan protokol memerlukan versi indeks baru dan pembandingan ulang seluruh baseline sebelum test dibuka.
- Rolling-origin mengevaluasi satu prakiraan untuk setiap origin secara berurutan dengan konfigurasi tetap. Model terlatih tidak di-fit ulang di setiap origin. Origin, target terukur, dan jumlah sampel harus identik antarmetode untuk setiap tugas.
- Kebijakan data, sumber cuaca, batas gap, dan unit dirangkum di README.

## E01

E01 memakai `LinearRegression` bawaan Scikit-learn untuk satu model per kombinasi sensor dan horizon. Delapan fitur pada origin adalah `ph`, `water_temp`, `turbidity`, `air_temperature`, `relative_humidity`, `precipitation`, `solar_radiation`, dan `wind_speed`. `SimpleImputer(strategy="median")` dan model sama-sama di-fit pada pasangan train untuk tugas terkait. Validation memakai pipeline yang sudah terlatih. E01 memakai fitur asli dan konfigurasi default, tanpa lag, feature engineering, atau tuning.

Acuan IoT saja memakai `ph`, `water_temp`, dan `turbidity` dengan Linear Regression yang dilatih dan dievaluasi pada pasangan yang sama. E01 menghasilkan dua CSV acuan untuk E05.

Laporkan N, MAE, RMSE, dan R² per tugas pada validation. MAE adalah metrik utama. Bandingkan error bersatuan asli pada sensor yang sama. Arsip baseline forecasting manual disimpan bersama data riset.

## Versi awal E02–E05

E02 menguji satu konfigurasi tetap yang menambah enam lag IoT 15 dan 30 menit dengan toleransi ±90 detik dan satu segmen. E03 menguji enam fitur turunan secara independen dengan rolling mean IoT 30 menit, selisih suhu air–udara, dan fitur siklus jam. Keduanya memakai Linear Regression dengan delapan fitur asli sebagai input awal.

E04 memakai 20 fitur gabungan dan memilih antara dua konfigurasi Ridge dan satu HistGradientBoosting pada blok internal train dengan pemisahan waktu label. Linear Regression dengan 20 fitur menjadi acuan terpisah untuk mengisolasi dampak algoritma. Keempat kandidat di-fit ulang pada train penuh dan dilaporkan pada pasangan validation yang sama.

## Seleksi ensemble E05

E05.1 merata-ratakan E02 dan E03. E05.2 mempertahankan rata-rata awal E02, E03, dan E04. E05.3 merata-ratakan semua model E01–E04. E05.4 memilih dua model dengan MAE inner-validation terkecil, sementara E05.5 memakai bobot sebanding dengan invers MAE inner-validation. Jika ada MAE nol, bobot dibagi rata pada model yang mencapai nol.

Semua model inner memakai batas waktu yang sama pada 80% origin train. Kandidat E04 untuk prediksi inner dipilih pada blok yang lebih awal lagi di dalam inner-train. Pasangan fit yang labelnya mencapai blok berikutnya dikeluarkan. Konfigurasi E05 final per tugas dipilih dengan MAE inner-validation dan diterapkan ke prediksi full-train yang tersimpan. Tabel perbandingan membedakan konfigurasi yang dibekukan dari pemenang yang teramati pada main-validation. Ringkasan makro merata-ratakan persentase perbaikan MAE dari sembilan tugas dengan bobot sama.

## Handoff final

Prediksi menyertakan `experiment`, `model`, `split`, `forecast_origin`, `target_timestamp`, `target_variable`, `horizon_minutes`, `actual`, dan `predicted`. Tabel metrik memakai `experiment`, `model`, `split`, `target_variable`, `horizon_minutes`, `n_samples`, `mae`, `rmse`, dan `r2`. Kolom `persistence_skill_score` dipertahankan dalam CSV untuk kompatibilitas dan kosong pada baseline ML E01.

Semua konfigurasi final dievaluasi satu kali pada indeks test yang sama setelah freeze. Skor test tidak digunakan untuk seleksi. Prediction interval hanya dapat dipertimbangkan sebagai tambahan kemudian. Jika kalibrasi independen diperlukan, cadangkan bagian kronologis validation sebelum seleksi. Deep learning, early warning, anomaly detection, serta modul uncertainty terpisah berada di luar strategi ini.
