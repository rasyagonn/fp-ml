# Project State

## Status repo tim

Repo ini berisi 20.316 origin train dan validation, notebook E01-E05, EDA, dan acuan IoT saja. Dataset lengkap dan label locked test dikelola di workspace riset. [EDA](eda.ipynb) memakai data train yang tersedia di repo. Path lokal dan hash di riwayat berikut merujuk pada workspace riset asal.

- Scope aktif per 5 Desember 2026: landasan bersama dan versi awal E01–E05 untuk pengembangan tim.
- Status: PASS. Landasan dan kelima eksperimen versi awal berhasil dijalankan dan diverifikasi pada validation.
- Locked test: dataset, split, dan pasangan waktu sudah disiapkan. Notebook modeling membaca train dan validation saja. Evaluasi test menunggu freeze konfigurasi.
- Berikutnya: pengembangan fitur, model, dan ensemble oleh tim sesuai [EXPERIMENTS.md](EXPERIMENTS.md).
- Tanggal setup: 1 Desember 2026

## Raw file paths / hashes

Path relatif terhadap folder proyek. Semua hash dihitung dengan SHA-256.

| File | Ukuran (byte) | SHA-256 |
|---|---:|---|
| `dataset/iot.csv` | 1001460 | `17924f76484c9a5efe6f127a37a667da113603f8873e32575a6686c5fc7e92b8` |
| `dataset/weather-meteo.csv` | 66469 | `b9f53bfc509d63095bde0e5f10897bd05c947c8ad9f4b07cb7f526be483a49a0` |
| `dataset/weather-gee.csv` | 159825 | `202eb9eeb7ab7ccbde223aaa9a484fedd674b1b844e31e97c5d9799d51b3f880` |

## Decisions and rationale

- Pengguna menyetujui kelanjutan setup B00. Path data mengikuti folder `dataset/` yang sudah ada.
- Versi dependency di `requirements.txt` mengikuti library yang berhasil diimpor pada Python 3.13.3.
- Pengguna mengonfirmasi zona waktu IoT adalah WIB dan meminta audit gap serta indikasi error pada CSV IoT.
- Pengguna menetapkan cutoff inklusif IoT pada 22 Agustus 2026 18:17:48 WIB. Tidak ada lagi token berpola ganda setelah cutoff, sehingga pemeriksaan nilai B02 dilanjutkan.

## Tests and evidence

- Header CSV IoT berisi `Waktu`, `pH`, `Suhu`, `Turbidity`, dan `Sisa Pakan`. Header kedua CSV cuaca memuat timestamp dan lima variabel cuaca. Open-Meteo memiliki metadata sebelum header data.
- `Get-FileHash` menghasilkan satu hash untuk setiap CSV. Baris data yang berubah pada B00 adalah 0.
- Uji impor lulus untuk NumPy, pandas, matplotlib, scikit-learn, LightGBM, dan `ipykernel`. Eksekusi dari antarmuka notebook belum diuji. JupyterLab dan Notebook tidak terdeteksi pada interpreter ini.
- Saat B00, `eda.ipynb` dan `baseline.ipynb` masing-masing berukuran 0 byte. Folder proyek belum terdeteksi sebagai repository Git.
- Output B00 adalah `PROJECT_STATE.md` dan `requirements.txt`.

## Progress B01

- Lima cell kode di `eda.ipynb` berhasil dijalankan dengan kernel Jupyter. Koma pemisah argumen pada cell pembacaan CSV diperbaiki setelah percobaan awal menghasilkan `SyntaxError`.
- Semua 23.905 timestamp berhasil diparsing sebagai WIB. Tidak ditemukan timestamp berulang, timestamp mundur, atau baris duplikat persis.
- Median jeda 180 detik. Terdapat 50 jeda lebih dari 5 menit, 20 lebih dari 10 menit, 9 lebih dari 1 jam, dan 2 lebih dari satu hari. Jeda terpanjang 10 hari 9 jam 44 menit 39 detik.
- Audit format menandai tiga token dalam dua baris, yaitu dua nilai pH dan satu nilai suhu. Nilai asli perlu ditelusuri pada B02.
- Hasil tersimpan di `eda.ipynb` dan `reports/data_audit.md`. Jumlah baris CSV yang diubah adalah 0. Hash SHA-256 cocok sebelum dan sesudah eksekusi.

## Rekaman audit awal B02

- Lima cell B02 ditambahkan dan kesepuluh cell notebook berhasil dijalankan. Hasil potong `data/interim/iot_cut.csv` berisi 23.902 baris mulai dari cutoff. `reports/cleaning_log.csv` mencatat tiga baris sebelum cutoff. Baris CSV mentah yang diubah adalah 0.
- Seluruh token pH, suhu, dan turbidity setelah cutoff berhasil dikonversi ke angka untuk audit. Ditemukan 414 suhu −127, 7 pH di atas 14, serta rentetan pembacaan identik. Rincian ada di `reports/data_audit.md`.
- Pada checkpoint awal, perlakuan nilai yang ditandai menunggu keputusan. Salinan interim hasil potong mempertahankan token asli. Aturan screening final untuk dataset kerja tercatat di bawah.

## Shared preparation dan E01 | 4 Desember 2026

- Cutoff inklusif mempertahankan 23.902 dari 23.905 rekaman. Screening per sensor menandai missing pada 7 sel pH di luar 0–14 dan 414 sel suhu −127. Suhu diasumsikan dalam °C. Nilai suhu 0 dan turbidity 0/100 dipertahankan dengan flag. Log menyimpan raw token, sensor, timestamp, dan alasan. Hash ketiga CSV asli cocok dengan hash setup.
- Median sampling 180 detik. Gap `>600` detik memulai segmen baru. Diperoleh 21 segmen, 30 gap kecil antara 300 detik eksklusif dan 600 detik inklusif, serta 20 gap besar. Waktu asli digunakan tanpa imputasi atau resampling.
- Open-Meteo dipilih karena adanya metadata zona, satuan, dan interval yang terdokumentasi serta kelengkapan development. Backward as-of tolerance 60 menit mencakup 23.902 origin tanpa cuaca dari timestamp sesudah origin. Penggunaan cuaca bersifat retrospective.
- `data/processed/` menyimpan IoT bersih, Open-Meteo hourly terpilih, hasil integrasi, shared dataset, split manifest, dan indeks evaluasi. Target memakai pencocokan terdekat dalam ±90 detik pada segmen dan split yang sama. Tidak ada label yang diimputasi.
- Split origin train/validation/test adalah 16.731 / 3.585 / 3.586. Jumlah pasangan dalam indeks adalah 143.120 / 31.668 / 32.049. Percobaan awal tujuh konfigurasi menghasilkan 221.676 prediksi dan 63 baris metrik validation.
- Pada baseline forecasting awal, MA 60 menit menang untuk pH dan turbidity pada semua horizon. Suhu T+30 dimenangkan persistence, suhu T+60/T+90 dimenangkan tren 60 menit. Rincian tersimpan di `results/E01/archive_forecasting/baseline_summary.md`.
- Keempat notebook berhasil dieksekusi dari kernel baru, total 32 code cell dan enam figure. Hash 14 CSV mentah/hasil identik pada rerun. Pemeriksaan independen memverifikasi segment dan split target, kesetaraan indeks kandidat, semua 63 baris metrik, dan 162 prakiraan contoh dari trailing data kausal.
- Revisi keterbacaan E01 menambah contoh satu prediksi pH dari validation di awal, memisahkan perhitungan serta evaluasi ke cell pendek, dan menyimpan lima grafik di `baseline.ipynb`. Seluruh cell dijalankan ulang. Kedua CSV E01 hasil rerun identik byte demi byte dengan hasil sebelumnya.
- Refactor baseline forecasting manual menghasilkan 95.004 prediksi dan 27 metrik. Notebook, CSV, ringkasan, serta 63 metrik percobaan window sebelumnya dipindahkan ke `results/E01/archive_forecasting/`.

## Baseline ML E01

- `baseline.ipynb` berisi sembilan Linear Regression dengan delapan fitur asli. Median dan koefisien dipelajari pada pasangan train per tugas. Dataset bersama, split 70/15/15, dan indeks evaluasi terverifikasi dengan hash yang sama.
- Sembilan cell dijalankan sampai akhir. CSV aktif berisi 31.668 prediksi dan sembilan metrik validation dengan kunci origin, waktu target, jumlah pasangan, dan aktual yang sama dengan arsip. Prediksi direproduksi dengan perhitungan terpisah menggunakan median train. MAE, RMSE, dan R² juga dihitung ulang dari CSV. Test tetap terkunci.
- Pada pasangan train terdapat 1.994 sel fitur kosong yang diisi median, dihitung per tugas. Pasangan validation tidak memiliki sel fitur kosong. Skema CSV tetap konsisten. Kolom skill persistence dikosongkan pada hasil Linear Regression.
- Notebook terpisah `E01_iot_only.ipynb` melatih sembilan Linear Regression dengan pH, suhu air, dan kekeruhan sebagai satu-satunya fitur. Seluruh sepuluh cell berjalan dan menghasilkan 31.668 prediksi validation dengan pasangan serta nilai aktual yang identik dengan baseline IoT + cuaca. Cuaca memberi MAE lebih rendah di delapan dari sembilan tugas. IoT saja unggul tipis untuk kekeruhan T+30. Hasil disimpan di `results/E01/iot_only/`. Hash baseline dan dataset bersama cocok, dan test tetap terkunci.
- `EDA_iot_vs_weather.ipynb` memakai 16.731 origin train dan 821 jam setelah agregasi IoT dengan minimal 10 bacaan valid per sensor. Notebook membaca skor validation E01 yang sudah tersimpan. Kelima cell berhasil dijalankan, tiga grafik tersimpan, dan 13 hash file input cocok.

## Paket E01–E05 | 5 Desember 2026

- Folder `eksperimen_fiscycle/` memuat satu notebook landasan, lima notebook eksperimen, dan `data_final.csv`. Landasan mereproduksi CSV identik secara byte. Seluruh 23.902 origin dan 206.837 pasangan cocok dengan sumber. Sembilan flag eligibility menyimpan indeks secara langsung di CSV.
- Typo `task_pairs2` pada `baseline.ipynb` diperbaiki. Run dari kernel baru mereproduksi CSV baseline sebelumnya.
- Kelima model atau konfigurasi dinilai pada 31.668 pasangan validation identik. Semua 45 baris MAE, RMSE, dan R² diverifikasi ulang dari prediksi. Hash input asli dan hasil E01 lama cocok. Hasil paket disimpan di `eksperimen_fiscycle/hasil/`.
- Rata-rata perubahan relatif MAE per tugas terhadap E01 adalah E02 +5,40% perbaikan, E03 +4,59%, E04 −1,83%, dan E05 +4,26%. E02 unggul pada empat tugas, E05 pada dua, dan E01 pada ketiga tugas suhu air.
- Notebook E05 juga membandingkan kelima eksperimen dengan Linear Regression IoT saja. Sebanyak 31.668 origin, waktu target, dan nilai aktual cocok. Rata-rata penurunan MAE terhadap IoT saja sebesar 6,63% (E01), 12,10% (E02), 11,27% (E03), 6,18% (E04), dan 11,25% (E05). Tabel enam konfigurasi dan sembilan tugas tersimpan di `eksperimen_fiscycle/hasil/comparison_vs_iot_only.csv`.
- Dua belas notebook aktif dirapikan dengan path CSV langsung dan alur train–predict yang lebih pendek. Semua dijalankan di salinan sementara. Data final, split, prediksi, dan metrik hasil rerun cocok byte demi byte dengan CSV yang tersimpan. Folder kerja masing-masing notebook dicatat di README.

## Integrasi E05 dengan notebook tim | 12 Desember 2026

- Integrasi berangkat dari `main` pada commit `f3d774b`. E05 membaca output E01–E04 tim pada pasangan validation resmi. Tiga ensemble bobot sama menggunakan prediksi langsung dari CSV tersebut.
- `eksperimen_fiscycle/prepare_e05_inner.py` membuat prediksi inner-validation dengan menjalankan ulang cell kode E01–E04 pada salinan train. Batasnya ada pada 80% origin train. Pasangan fit dengan label yang mencapai sisi evaluasi dikeluarkan. Seleksi fitur E02 dan optimasi E04 dilakukan ulang dalam blok train yang lebih awal.
- Untuk reproduksi, jalankan E01–E04 dari folder `eksperimen_fiscycle`, jalankan `python prepare_e05_inner.py` dari folder yang sama, lalu jalankan E05. Tahap inner menjalankan kembali benchmark dan tuning E04 sehingga lebih lama daripada penggabungan prediksi di E05.
- Rerun E01–E04 menghasilkan 31.668 pasangan validation yang identik. Inner-validation mulai 6 Oktober 2026 pukul 14:38:02 WIB dan menghasilkan 29.913 pasangan per model. CatBoost terpilih untuk E04 di kedua periode. E04 menggunakan 79 fitur di train penuh dan 81 fitur di train bagian awal setelah seleksi lag diulang.
- Lima skenario E05 menghasilkan 158.340 prediksi dan 45 baris metrik. Formula, anggota, bobot, dan metrik dihitung ulang dari CSV. Semua 16 code cell E05 berhasil dijalankan, dengan tiga grafik tersimpan di notebook. Rerun E05 mereproduksi seluruh CSV hasil secara identik. Test tetap terkunci.
- Seleksi di inner-validation memilih E05.4 untuk kesembilan tugas. Pada validation utama, E05.4 menurunkan MAE makro 22,08% terhadap E01, sementara E04 menurunkannya 22,70%. E05.4 mengungguli E04 pada tiga horizon pH. E04 unggul pada semua horizon suhu dan kekeruhan. E05.2 menjadi ensemble bobot sama terbaik dengan penurunan 21,88% terhadap E01.
- Eksekusi memakai Python 3.13.3, pandas 3.1.0, NumPy 2.5.4, scikit-learn 1.9.1, CatBoost 1.2.10, dan Optuna 5.0.0. `requirements.txt` mematok Optuna 5.1.0.

## Pemisahan fitur E03 | 13 Desember 2026

- E03 mengeluarkan sembilan selisih ke bacaan sensor 15, 30, dan 60 menit sebelumnya untuk mempertegas desain eksperimen. Ekspor terbaru berisi 31 fitur turunan. Nilai dari semua fitur yang dipertahankan cocok dengan ekspor sebelumnya. Linear Regression E03 memakai 39 fitur termasuk delapan fitur asli.
- Seluruh cell E03 dijalankan ulang dan menghasilkan 31.668 prediksi validation pada pasangan E01 yang identik. MAE, RMSE, dan R² dihitung ulang dari prediksi. Penurunan MAE makro terhadap E01 sebesar 15,77% dan MAE membaik pada sembilan tugas.
- Handoff E04 terverifikasi memiliki 61 fitur unik, gabungan 8 fitur asli, 22 lag E02, dan 31 fitur E03. Kedua ekspor cocok dengan 20.316 timestamp development.
- **Status hasil E04 dan E05 terdahulu: stale untuk konfigurasi E03 ini.** Run E04 yang dijeda dan hasil E04/E05 yang sudah tersimpan memakai representasi fitur E03 sebelumnya. Angka historis tersebut tetap berguna sebagai riwayat konfigurasi masing-masing. Test tetap terkunci.

## Open questions

- Sumber logger asli, arti kode sensor, satuan dan kalibrasi turbidity, dan batas ukur belum dikonfirmasi. Flag untuk bacaan 0/100, lonjakan, serta rentetan nilai tidak mengubah label sensor secara otomatis.
- Model spesifik dan waktu publikasi Open-Meteo belum tercatat. Timestamp dan unit ekspor GEE hanya diasumsikan saat perbandingan. Belum tersedia ground truth cuaca lokal untuk verifikasi akurasi absolut.
