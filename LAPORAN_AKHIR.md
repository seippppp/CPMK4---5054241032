# Laporan Akhir CPMK 4 Visi Komputer

**NRP 5054241032 | Track I - Image Inpainting | Desember 2026**

## 1. Tujuan dan penugasan

Eksperimen membandingkan kemampuan metode klasik Telea dan Navier-Stokes serta model deep learning LaMa pretrained dalam memulihkan area gambar yang hilang. Tiga digit terakhir NRP 032 menghasilkan D1 = 2 (Track I), D2 = 3 (Navier-Stokes), dan D3 = 0 (mask persegi 10%, 25%, 40% luas citra). Tujuannya adalah menganalisis kualitas rekonstruksi, kecepatan, pengaruh luas area hilang, serta pengaruh radius Telea.

## 2. Data dan rancangan eksperimen

Digunakan 10 foto pribadi dan 10 foto bukti NRP dengan tanggal 22 Desember 2026. Semua berkas asli memiliki EXIF dan tanggal. Foto utama adalah ground truth; proses inpainting menggunakan resolusi dengan sisi terpanjang maksimal 768 piksel tanpa mengubah file asli.

| Kategori | Foto | Jumlah |
|---|---|---:|
| Wilayah bertekstur | Lemari, gorden, seprai | 3 |
| Struktur terpotong mask besar | Lantai keramik, pintu, laptop | 3 |
| Foto pelengkap | Boneka, botol minum, galon air, tempat sampah | 4 |

Mask berbentuk kotak di tengah dengan sisi yang dihitung dari akar kuadrat persentase luas citra. Nilai piksel di dalamnya dihapus, sementara area di luar mask dipertahankan. Setiap metode menerima input dan mask yang sama. Totalnya 10 x 3 x 3 = 90 hasil.

## 3. Metode

- **Telea** mengisi piksel dari batas mask dengan pembobotan informasi lokal dan fast marching. Radius awal 3 piksel.
- **Navier-Stokes** melanjutkan informasi gradien dan arah garis dari area diketahui untuk mengisi wilayah yang hilang. Radius awal 3 piksel.
- **LaMa** menggunakan model pretrained dengan fast Fourier convolution untuk memperoleh konteks lebih luas. Citra dan mask dinormalisasi ke 0-1, kemudian ditambahkan padding agar dimensinya merupakan kelipatan 8 sebelum inferensi. Model dilatih menggunakan mask besar dan kombinasi loss perseptual serta adversarial, yang membantu membentuk struktur dan tekstur ketika bagian hilang luas. [Suvorov dkk., 2022](https://arxiv.org/abs/2109.07161).

Pipeline menggabungkan hasil rekonstruksi di dalam wilayah mask dengan piksel sumber di luar mask. Model LaMa tidak dilatih ulang.

## 4. Evaluasi kuantitatif

PSNR mengukur kesalahan piksel dalam dB, SSIM mengukur kemiripan struktur, dan LPIPS (SqueezeNet) mengukur kemiripan fitur perseptual. PSNR dan SSIM yang tinggi serta LPIPS yang rendah lebih baik. Metrik dihitung pada crop mask dan seluruh gambar. Waktu inferensi meliputi pemrosesan setelah pemanasan hingga hasil tersedia di CPU, di luar pemuatan model dan baca/tulis file.

### Wilayah mask

| Mask | Metode | PSNR (dB) | SSIM | LPIPS | Waktu (s) |
| --- | --- | --- | --- | --- | --- |
| 10% | Telea | 20.65 | 0.6597 | 0.3782 | 0.0120 |
| 10% | Navier-Stokes | 20.58 | 0.6539 | 0.4217 | 0.0136 |
| 10% | LaMa | 25.74 | 0.7256 | 0.1888 | 0.3638 |
| 25% | Telea | 18.19 | 0.6477 | 0.4067 | 0.0287 |
| 25% | Navier-Stokes | 18.57 | 0.6420 | 0.4699 | 0.0309 |
| 25% | LaMa | 22.95 | 0.7210 | 0.2422 | 0.1511 |
| 40% | Telea | 17.37 | 0.6624 | 0.4057 | 0.0450 |
| 40% | Navier-Stokes | 17.73 | 0.6546 | 0.4761 | 0.0504 |
| 40% | LaMa | 21.25 | 0.7103 | 0.2826 | 0.1517 |

### Seluruh citra

| Mask | Metode | PSNR (dB) | SSIM | LPIPS |
| --- | --- | --- | --- | --- |
| 10% | Telea | 30.66 | 0.9661 | 0.0429 |
| 10% | Navier-Stokes | 30.58 | 0.9656 | 0.0478 |
| 10% | LaMa | 35.75 | 0.9729 | 0.0211 |
| 25% | Telea | 24.21 | 0.9117 | 0.1094 |
| 25% | Navier-Stokes | 24.59 | 0.9104 | 0.1260 |
| 25% | LaMa | 28.97 | 0.9305 | 0.0648 |
| 40% | Telea | 21.36 | 0.8644 | 0.1713 |
| 40% | Navier-Stokes | 21.72 | 0.8614 | 0.2023 |
| 40% | LaMa | 25.24 | 0.8843 | 0.1181 |

### Rata-rata keseluruhan

| Metode | PSNR mask (dB) | SSIM mask | LPIPS mask | PSNR penuh (dB) | SSIM penuh | LPIPS penuh | Waktu (s) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Telea | 18.74 | 0.6566 | 0.3969 | 25.41 | 0.9140 | 0.1079 | 0.0286 |
| Navier-Stokes | 18.96 | 0.6502 | 0.4559 | 25.63 | 0.9125 | 0.1253 | 0.0316 |
| LaMa | 23.31 | 0.7190 | 0.2378 | 29.99 | 0.9292 | 0.0680 | 0.2222 |

LaMa memperoleh PSNR dan SSIM rata-rata tertinggi serta LPIPS terendah pada setiap ukuran mask. Telea mencatat waktu tercepat, tetapi waktu dibandingkan pada konfigurasi perangkat yang berbeda. Telea dan Navier-Stokes berjalan pada CPU AMD64 Family 26, sedangkan LaMa berjalan pada NVIDIA GeForce RTX 4060 Laptop GPU.

![Ringkasan metrik](hasil/00_ringkasan_metrik.png)

## 5. Evaluasi kualitatif dan kondisi sulit

Grid perbandingan memberikan input, tiga rekonstruksi, acuan, serta zoom wilayah kritis. Pada lemari, gorden, dan seprai, metode klasik cenderung mengaburkan pola dan lipatan ketika mask besar. Pada lantai keramik, pintu, dan laptop, LaMa lebih mampu membentuk kelanjutan struktur pada sejumlah contoh. Kemampuan model tetap terbatas ketika detail utama objek seluruhnya hilang.

Pada mask 40%, LaMa memperoleh rata-rata PSNR mask 25,80 dB, SSIM 0,6809 dan LPIPS 0,2603 pada kategori tekstur. Pada kategori struktur, hasilnya adalah 26,05 dB, 0,8248 dan 0,1866.

[Galeri perbandingan seluruh foto](hasil/seluruh_hasil.png).

### Contoh hasil terbaik dan terburuk

Contoh dipilih berdasarkan LPIPS wilayah mask dari 90 hasil evaluasi. Dua foto berbeda ditampilkan pada setiap kelompok agar variasi objek terlihat. Nilai LPIPS terendah menunjukkan kemiripan fitur visual tertinggi dengan foto asli.

| Kategori | Foto | Mask | Metode | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|
| Terbaik | Tempat sampah | 10% | LaMa | 29.06 | 0.9176 | 0.0416 |
| Terbaik | Lantai keramik | 25% | LaMa | 31.21 | 0.9116 | 0.0873 |
| Terburuk | Boneka | 10% | Navier-Stokes | 12.19 | 0.3588 | 0.7106 |
| Terburuk | Lemari | 40% | Navier-Stokes | 16.83 | 0.3673 | 0.5934 |

**Tempat sampah, LaMa, mask 10%.** LPIPS terendah dari seluruh eksperimen. LaMa berhasil meneruskan lengkungan tepi abu-abu tempat sampah dengan sedikit perubahan tekstur.

![Hasil terbaik tempat sampah](hasil/03_lainnya/tempat_sampah/10pct/tempat_sampah_10pct_perbandingan.png)

**Lantai keramik, LaMa, mask 25%.** Persilangan garis nat dapat direkonstruksi mendekati posisi dan arah garis pada foto asli.

![Hasil terbaik lantai keramik](hasil/02_struktur_terpotong_mask_besar/lantai_keramik/25pct/lantai_keramik_25pct_perbandingan.png)

**Boneka, Navier-Stokes, mask 10%.** LPIPS tertinggi pada eksperimen utama. Mata dan paruh tidak terbentuk kembali karena area mask menutupi fitur utama wajah, sehingga rekonstruksi menghasilkan perpanjangan warna yang terlihat tidak alami.

![Hasil terburuk boneka](hasil/03_lainnya/boneka/10pct/boneka_10pct_perbandingan.png)

**Lemari, Navier-Stokes, mask 40%.** Pola anyaman yang seharusnya berulang berubah menjadi bidang berwarna halus dengan garis vertikal dan diagonal. Struktur laci menjadi tidak konsisten dengan foto asli.

![Hasil terburuk lemari](hasil/01_wilayah_bertekstur/lemari/40pct/lemari_40pct_perbandingan.png)

### Penilaian subjektif

Sepuluh grid anonim A/B/C telah disiapkan di `hasil/survei/gambar_form` dengan urutan metode diacak dan seimbang. Data mencakup tiga kasus mask 10%, tiga kasus mask 25%, dan empat kasus mask 40%. Responden memilih hasil yang paling realistis. Berdasarkan respons sementara per 23 Desember 2026, terdapat 13 responden yang menjawab seluruh 10 pertanyaan, menghasilkan 130 suara. Jumlah ini telah memenuhi syarat minimal 5 responden. Pilihan A/B/C diterjemahkan menggunakan [kunci metode](hasil/survei/kunci_metode.csv).

| Metode | Jumlah suara | Persentase |
|---|---:|---:|
| Telea | 2 | 1,54% |
| Navier-Stokes | 5 | 3,85% |
| LaMa | 123 | 94,62% |
| Total | 130 | 100% |

Selisih penjumlahan persentase sebesar 0,01 poin persentase disebabkan pembulatan.

| Foto | Mask | Telea | Navier-Stokes | LaMa | Total |
|---|---:|---:|---:|---:|---:|
| Lemari | 25% | 1 | 0 | 12 | 13 |
| Laptop | 40% | 0 | 2 | 11 | 13 |
| Boneka | 10% | 0 | 0 | 13 | 13 |
| Gorden | 25% | 0 | 0 | 13 | 13 |
| Lantai keramik | 40% | 0 | 0 | 13 | 13 |
| Pintu | 40% | 0 | 0 | 13 | 13 |
| Galon air | 10% | 0 | 0 | 13 | 13 |
| Seprai | 25% | 0 | 0 | 13 | 13 |
| Botol minum | 10% | 0 | 0 | 13 | 13 |
| Tempat sampah | 40% | 1 | 3 | 9 | 13 |
| Total | | 2 | 5 | 123 | 130 |

![Grafik hasil penilaian subjektif sementara](hasil/survei/ringkasan_suara.png)

LaMa memperoleh suara terbanyak pada seluruh 10 foto dan dipilih oleh seluruh responden pada 7 foto. Telea mendapat satu suara pada foto lemari dan satu pada foto tempat sampah. Navier-Stokes mendapat dua suara pada foto laptop dan tiga pada foto tempat sampah. Pada mask 25% dan 40%, LaMa memperoleh 84 dari 91 suara (92,31%). Hasil ini konsisten dengan LPIPS rata-rata LaMa yang lebih rendah pada eksperimen kuantitatif, khususnya pada mask besar. Kesimpulan subjektif masih terbatas pada 13 responden dan sepuluh kasus yang disurvei.

Data penghitungan tersedia pada [suara per foto](hasil/survei/suara_per_foto.csv) dan [ringkasan suara](hasil/survei/ringkasan_suara.csv).

## 6. Perbandingan hipotesis

Hipotesis awal dicatat pada commit `bba0748` tanggal 16 Desember 2026, sebelum eksperimen. Rincian terdapat di [HIPOTESIS.md](HIPOTESIS.md).

| Hipotesis | Hasil utama | Kesimpulan |
|---|---|---|
| H1: LaMa unggul pada mask 25% dan 40% | LPIPS mask 0,2422 dan 0,2826, terendah pada masing-masing ukuran | Didukung |
| H2: Navier-Stokes unggul pada garis lurus dengan mask 10% | SSIM pada lantai keramik dan laptop: Navier-Stokes 0,7986 dan Telea 0,8068 | Tidak didukung pada dua foto yang dianalisis |
| H3: PSNR menurun dari mask 10% ke 40% | Ketiga metode mengalami penurunan PSNR mask | Didukung |
| H4: Telea tercepat pada mask 10% | Telea 0,0120 s, Navier-Stokes 0,0136 s, LaMa 0,3638 s | Didukung |

Untuk H2, pemilihan dua foto dilakukan setelah eksperimen, sehingga kesimpulan dibatasi pada foto tersebut. Tiga dari empat prediksi memperoleh dukungan data.

## 7. Ablation study

Radius Telea diubah menjadi 1, 3, 5, 7, dan 9 piksel. Foto, mask, dan metrik dipertahankan, sehingga terdapat 10 x 3 x 5 = 150 pengujian. Tabel berikut berisi rata-rata dari 10 foto pada setiap konfigurasi.

| Mask | Radius (px) | PSNR (dB) | SSIM | LPIPS |
| --- | --- | --- | --- | --- |
| 10% | 1 | 19.73 | 0.5506 | 0.3668 |
| 10% | 3 | 20.65 | 0.6597 | 0.3782 |
| 10% | 5 | 20.96 | 0.6647 | 0.4056 |
| 10% | 7 | 21.10 | 0.6668 | 0.4186 |
| 10% | 9 | 21.23 | 0.6685 | 0.4301 |
| 25% | 1 | 17.94 | 0.5204 | 0.4112 |
| 25% | 3 | 18.19 | 0.6477 | 0.4067 |
| 25% | 5 | 18.49 | 0.6517 | 0.4262 |
| 25% | 7 | 18.59 | 0.6533 | 0.4376 |
| 25% | 9 | 18.66 | 0.6548 | 0.4481 |
| 40% | 1 | 17.24 | 0.5103 | 0.4192 |
| 40% | 3 | 17.37 | 0.6624 | 0.4057 |
| 40% | 5 | 17.68 | 0.6650 | 0.4205 |
| 40% | 7 | 17.78 | 0.6658 | 0.4291 |
| 40% | 9 | 17.85 | 0.6666 | 0.4379 |

![Grafik metrik ablasi](hasil/ablasi/ablation.png)

### Perbandingan visual kelima radius

Setiap grid menampilkan input, hasil Telea pada radius 1, 3, 5, 7, dan 9 piksel, serta foto asli. Potongan perbesaran mencakup area mask dan batas di sekitarnya. Nilai PSNR, SSIM, dan LPIPS untuk masing-masing radius dicantumkan di atas gambar. Warna hijau menandai LPIPS terendah, sedangkan merah menandai LPIPS tertinggi pada foto dan ukuran mask yang sama.

#### Kasus ablasi terbaik — pintu, mask 10%

Radius 3 memperoleh LPIPS 0,2099 dan merupakan nilai terendah dari 150 pengujian ablasi. Radius 9 menghasilkan PSNR dan SSIM yang lebih tinggi, yaitu 30,46 dB dan 0,9269, tetapi LPIPS menjadi 0,2116. Permukaan pintu yang relatif seragam dapat diisi dengan warna yang mendekati acuan, meskipun pola diagonal masih terlihat.

![Perbandingan radius Telea pada pintu](hasil/ablasi/visual_terbaik.png)

#### Kasus ablasi terburuk — boneka, mask 10%

Radius 9 menghasilkan LPIPS tertinggi dari 150 pengujian, yaitu 0,7600. Ketika radius meningkat dari 1 ke 9, SSIM meningkat dari 0,2955 menjadi 0,3910, tetapi LPIPS juga meningkat dari 0,6239 menjadi 0,7600. Detail mata dan paruh tetap hilang, sementara warna kain dan wajah menyebar ke area mask.

![Perbandingan radius Telea pada boneka](hasil/ablasi/visual_terburuk.png)

#### Contoh wilayah bertekstur — lemari, mask 25%

Radius 1 menghasilkan pola garis yang tajam namun tidak sesuai dengan anyaman asli. Radius yang lebih besar menghasilkan area yang semakin halus. PSNR meningkat dari 18,53 dB pada radius 1 menjadi 19,80 dB pada radius 9, tetapi LPIPS memburuk dari 0,4390 menjadi 0,6080. Perbandingan ini menunjukkan bahwa skor piksel dapat meningkat meskipun detail tekstur asli tidak berhasil dipulihkan.

![Perbandingan radius Telea pada lemari](hasil/ablasi/visual_tekstur_lemari.png)

### Interpretasi

- Radius 9 menghasilkan PSNR dan SSIM rata-rata tertinggi pada ketiga ukuran mask. Peningkatan SSIM dari radius 1 ke 9 adalah 0,1180 (10%), 0,1344 (25%), dan 0,1563 (40%).
- LPIPS terendah diperoleh pada radius 1 untuk mask 10% (0,3668) dan radius 3 untuk mask 25% (0,4067) serta 40% (0,4057).
- Radius besar memperluas informasi piksel sekitar yang digunakan Telea. PSNR dan SSIM rata-rata membaik, tetapi LPIPS memburuk setelah radius 3. Contoh boneka dan lemari memperlihatkan penghalusan detail sekaligus hilangnya struktur asli, sehingga menunjukkan kompromi antara kemiripan piksel/struktur dan kemiripan perseptual.
- Radius 3 dipertahankan sebagai konfigurasi utama karena memperoleh LPIPS terbaik pada dua ukuran mask yang lebih besar, dengan SSIM yang jauh lebih tinggi daripada radius 1.

## 8. Analisis tiga kasus gagal

### Kasus 1 - Lemari, mask 25%, Navier-Stokes

Pola anyaman dan garis bingkai lemari berubah menjadi area halus dengan perpanjangan warna dari tepi. Nilai PSNR mask 19,15 dB, SSIM 0,3450 dan LPIPS 0,5871. Perambatan lokal memiliki keterbatasan dalam membentuk ulang pola periodik ketika banyak detail hilang. Pendekatan dengan konteks global atau pencocokan patch tekstur dapat membantu mempertahankan pola.

![Lemari](hasil/01_wilayah_bertekstur/lemari/25pct/lemari_25pct_perbandingan.png)

### Kasus 2 - Lantai keramik, mask 40%, Telea

Garis nat keramik terputus dan terbentuk pola diagonal serta perubahan intensitas pada area kosong. PSNR mask 23,41 dB, SSIM 0,8312, LPIPS 0,3562. Pengisian dari lingkungan lokal menghasilkan percampuran intensitas ketika banyak piksel di bagian tengah jauh dari batas mask; kesinambungan garis geometris sulit dipertahankan. Memanfaatkan panduan garis atau model dengan konteks global dapat memperbaiki struktur.

![Lantai keramik](hasil/02_struktur_terpotong_mask_besar/lantai_keramik/40pct/lantai_keramik_40pct_perbandingan.png)

### Kasus 3 - Boneka, mask 40%, LaMa

Pada mask besar, kepala, mata, dan paruh boneka tidak berhasil muncul kembali. Sebagian area direkonstruksi sebagai latar kabur dan bagian tubuh. PSNR mask 16,31 dB, SSIM 0,6541, LPIPS 0,4404. Informasi semantik yang dibutuhkan untuk menentukan bentuk kepala telah banyak hilang, sehingga prediksi berdasarkan konteks dapat berbeda dari objek asli. Perbaikan yang dapat diuji adalah memperkecil mask atau menggunakan model inpainting dengan panduan semantik/struktur objek.

![Boneka](hasil/03_lainnya/boneka/40pct/boneka_40pct_perbandingan.png)

## 9. Kesimpulan dan etika

LaMa memberikan kualitas rekonstruksi rata-rata terbaik, terutama pada area hilang besar. Telea menunjukkan waktu proses terendah dan cocok untuk pemrosesan cepat. Eksperimen radius menunjukkan adanya kompromi antara metrik piksel dan perseptual, radius 3 memberikan keseimbangan yang baik pada kondisi pengujian. Hasil tiga kasus gagal mengilustrasikan keterbatasan perambatan lokal dan inferensi semantik ketika informasi asli banyak hilang.

Hasil penilaian subjektif sementara juga mendukung keunggulan visual LaMa, dengan 123 dari 130 suara (94,62%) dari 13 responden. Hasil survei ini melengkapi evaluasi metrik dan inspeksi gambar.
