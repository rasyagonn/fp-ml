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

## E05 cross-family ensemble | 14 Desember 2026

- `notebooks/E05_Ensemble_Forecasting.ipynb` memakai run E04 di commit `b813616`. Hash data development dan 61 fitur cocok dengan manifest E04 (8 fitur asli, 22 lag E02, 31 fitur turunan E03). Komponennya CatBoost terpilih, Tree Bagging, Lasso, dan Huber. Keluaran E01–E04 yang dipakai sebagai referensi dicocokkan dengan indeks bersama.
- Batas inner-validation adalah 6 Oktober 2026 pukul 14:38:02 WIB. Fit ulang 36 pipeline memakai pasangan yang origin dan targetnya sebelum batas. Tiap model menghasilkan 29.913 prediksi inner-validation. Tiap strategi dievaluasi pada 31.668 pasangan validation utama yang sama. Pemilihan fitur dan konfigurasi E02/E04 sebelumnya memakai periode train asli, sehingga prediksi inner-validation bersifat conditional development. Test tetap terkunci.
- E05.4 menjadi kandidat ensemble terkuat. MAE makro turun 0,49% relatif terhadap CatBoost E04 (5 unggul, 2 kalah, 2 seri) dan 23,27% relatif terhadap E01. E04 turun 22,89% terhadap E01. Optimasi memberi bobot 100% ke CatBoost pada kekeruhan T+60 dan T+90. Tidak ada fallback solver.
- Semua cell berjalan dari kernel baru dan notebook menyimpan delapan visualisasi. Prediksi absolut, metrik, pasangan evaluasi, anggota, dan bobot diverifikasi dari CSV `results/E05_*.csv`. Pemilihan kandidat per tugas ada di `results/E05_selection.csv` dan memakai validation utama.

## Freeze E05.4 dan persiapan evaluasi final | 14 Desember 2026

- `notebooks/06_Final_Model_Evaluation.ipynb` memakai 36 entri bobot dari E05.4 untuk sembilan tugas serta pipeline E04 yang sudah fit. Urutan 61 fitur, konfigurasi, hash data development, seed yang digunakan, dan waktu train cocok dengan artefak E04. Freeze dan hasil validation tersimpan pada empat CSV `results/final_*.csv`.
- MAE, RMSE, dan R² dihitung ulang dari 31.668 pasangan validation per model untuk E01, E04, dan E05.4. Selisih prediksi terbesar terhadap E05.4 tersimpan sebesar 7,11 × 10⁻¹⁵. Penurunan MAE makro E05.4 sebesar 23,27% terhadap E01 dan 0,49% terhadap E04. CatBoost saja dipakai oleh E05.4 untuk kekeruhan T+60 dan T+90.
- Audit pembacaan file mengonfirmasi `RUN_FINAL_TEST = False` menjaga evaluasi test tetap terkunci. Lag dan fitur sensor diuji pada data development. Akumulasi cuaca diverifikasi pada jam development yang bisa direkonstruksi dari observasi cuaca yang tersedia.
- Audit lokasi menemukan 23.902 origin pada `data/processed/shared_dataset.csv` dan salinan paket riset `../eksperimen_fiscycle/data_final.csv`. Indeks resmi di `data/processed/evaluation_index.csv` memuat 206.837 pasangan untuk ketiga split, dengan 32.049 pasangan test menurut manifest. Kedua snapshot lengkap menerapkan koreksi 23 bacaan suhu 0 °C pada 23 Agustus di split train. Versi `data/data_final.csv` yang cocok dengan hash run E04/E05 masih menyimpan 23 bacaan itu sebagai 0 °C berstatus valid. Verifikasi perbedaan dibatasi pada baris development. Evaluasi test tetap diblokir karena versi preprocessing berbeda. Pencarian checkout, riwayat Git, dan folder terkait menemukan prediksi dan metrik E01, sementara sembilan pipeline E01 yang sudah fit belum ditemukan.

## Audit kompatibilitas dan kesiapan test | 14 Desember 2026

- Audit dilakukan pada sepuluh notebook, artefak CSV, pipeline tersimpan, dan riwayat Git. Versi development yang dipakai E04/E05 identik dengan blob Git `c8d6cfa:eksperimen_fiscycle/data_final.csv` dan menghasilkan hash gabungan E04 `c659f439fc8f978896a39d75e75c4b512e58006366a6d0a43db36372eb8c5dde`. Snapshot terkoreksi berbeda pada 23 nilai `water_temp` dan 23 flag `water_temp_quality` di train. Label, waktu target, segmen, split, eligibility, dan indeks sama. Jika fitur dihitung dari data terkoreksi, 49 nilai lag E02 dalam sembilan kolom dan 253 nilai E03 dalam tujuh kolom berbeda dari ekspor run lama. E01 yang tersimpan dapat direproduksi persis dari kedua versi development.
- Snapshot historis penuh direkonstruksi dari raw IoT dan Open-Meteo dengan cutoff, segmentasi, weather join, konstruksi target, serta pemeriksaan eligibility yang sama. Replay menggunakan perlakuan suhu nol historis yang tercatat di audit sebelum koreksi episode. Replay terkoreksi diuji secara terpisah dan mereproduksi `data/processed/shared_dataset.csv`. Replay historis cocok persis dengan arsip development. Kedua replay menghasilkan bagian test dan indeks evaluasi yang identik. Snapshot historis 45 kolom disimpan lokal di `data/locked_test/data_final.csv` dengan SHA-256 `a60b4614616392370f660af96f3f2d82870c4f1940b93e255ea9bb21e1b2e987`. Paket juga berisi indeks asli dan cuaca hourly asli. Folder ini dikecualikan dari Git.
- Sembilan pipeline E01 direkonstruksi dari pasangan train masing-masing tugas memakai median imputation dan Linear Regression asli. Setelah dimuat ulang, selisih maksimum prediksi validation E01 dari CSV tersimpan adalah 0. Bobot penuh E05.4 dan pipeline E04 tetap mengikuti freeze yang sudah tersimpan. Notebook 06 mereproduksi prediksi E05.4 dengan selisih absolut maksimum 7,11 × 10⁻¹⁵ pada 31.668 pasangan validation. MAE makro E02, E03, E04, dan E05.4 turun masing-masing 19,07%, 15,77%, 22,89%, dan 23,27% terhadap E01. E05.4 menurunkan MAE makro 0,49% terhadap E04, dengan 5 unggul, 2 seri, dan 2 kalah.
- Paket test lolos verifikasi 3.586 origin, 32.049 pasangan, dan 61 fitur dengan urutan E04. Ekspor fitur development direproduksi memakai konteks historis, dan matriks fitur test kedua replay cocok. `RUN_FINAL_TEST = False`. Kesiapan fitur dan cohort sudah diverifikasi. Inferensi, metrik, dan kesimpulan generalisasi test menunggu otorisasi eksplisit.

## Evaluasi locked test | 14 Desember 2026

- Setelah otorisasi pengguna, notebook `06_Final_Model_Evaluation.ipynb` dijalankan dari kernel baru dengan `RUN_FINAL_TEST = True`. E01, CatBoost E04, dan E05.4 memakai 32.049 pasangan resmi yang sama dari 3.586 origin. Audit independen dari CSV menemukan 96.147 prediksi unik dan mereproduksi 27 baris MAE, RMSE, dan R². Seluruh delapan artefak freeze, validation, dan input lokal yang sudah diverifikasi sebelum test cocok secara byte setelah evaluasi.
- Pada validation, penurunan MAE makro terhadap E01 sebesar 22,89% untuk E04 dan 23,27% untuk E05.4. Pada locked test, penurunannya sebesar 27,00% untuk E04 dan 20,61% untuk E05.4. E05.4 berubah dari penurunan MAE 0,49% relatif terhadap E04 di validation menjadi kenaikan MAE 8,55% di test, atau perubahan −9,03 poin persentase pada skor penurunan relatif. Keunggulan ensemble secara makro pada validation tidak berulang pada periode test.
- CatBoost E04 mengungguli E01 pada sembilan tugas. E05.4 mengungguli E04 pada pH T+30 dan T+90, seri pada kekeruhan T+60 dan T+90 karena bobot CatBoost 100%, dan kalah pada lima tugas lain. Kekeruhan T+30 mencatat kenaikan MAE relatif terbesar terhadap E04, sebesar 36,07%. E04 memperoleh MAE makro relatif terbaik pada locked test. Konfigurasi dan bobot dipertahankan sesuai freeze.
- Notebook menyimpan empat visualisasi. Prediksi, metrik, dan perbandingan locked test tersedia di `results/final_test_predictions.csv`, `results/final_test_metrics.csv`, dan `results/final_test_comparison.csv`. Hasil berlaku untuk satu periode test kronologis dan tidak menetapkan signifikansi statistik.

## Perbandingan semua skenario pada test | 15 Desember 2026

- Notebook 06 membandingkan E01–E04 dan E05.1–E05.4 dalam satu figur. Panel kiri menunjukkan penurunan MAE makro terhadap E01, dan panel kanan menunjukkan perubahan MAE per tugas terhadap E04. Seluruh delapan skenario memakai 32.049 pasangan test resmi yang sama. E02 dan E03 direkonstruksi dengan konfigurasi asli pada train dan diperiksa terhadap prediksi validation tersimpan. Varian E05 memakai bobot tersimpan sebelum test.
- Penurunan MAE makro terhadap E01 adalah 13,34% untuk E02, −13,05% untuk E03, 27,00% untuk E04, 5,61% untuk E05.1, 2,11% untuk E05.2, 6,08% untuk E05.3, dan 20,61% untuk E05.4. E04 unggul secara makro. E05.4 adalah varian ensemble terbaik dan memiliki MAE makro relatif 8,55% lebih tinggi daripada E04. Hasil evaluasi final E01/E04/E05.4 yang sudah tersimpan cocok secara byte setelah notebook dijalankan ulang.

## Open questions

- Sumber logger asli, arti kode sensor, satuan dan kalibrasi turbidity, dan batas ukur belum dikonfirmasi. Flag untuk bacaan 0/100, lonjakan, serta rentetan nilai tidak mengubah label sensor secara otomatis.
- Model spesifik dan waktu publikasi Open-Meteo belum tercatat. Timestamp dan unit ekspor GEE hanya diasumsikan saat perbandingan. Belum tersedia ground truth cuaca lokal untuk verifikasi akurasi absolut.
