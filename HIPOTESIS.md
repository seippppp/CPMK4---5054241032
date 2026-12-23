# Hipotesis dan hasil eksperimen inpainting

**NRP 5054241032 · 16 Desember 2026**

## Hipotesis awal

Eksperimen belum dijalankan. Saya akan membandingkan Telea, Navier–Stokes, dan LaMa pretrained untuk memulihkan bagian foto yang ditutup mask persegi seluas 10%, 25%, dan 40% dari luas citra.

## Prediksi

| Kode | Hipotesis | Alasan |
|---|---|---|
| H1 | Pada mask 25% dan 40%, LaMa akan menghasilkan rata-rata LPIPS wilayah mask terendah di antara ketiga metode pada masing-masing ukuran. | LaMa dapat memanfaatkan konteks gambar yang lebih luas untuk membentuk pola yang tampak wajar ketika bagian tengah mask jauh dari tepinya. |
| H2 | Pada foto dengan garis lurus yang terpotong mask 10%, Navier–Stokes akan menghasilkan rata-rata SSIM wilayah mask lebih tinggi daripada Telea. | Navier–Stokes meneruskan arah garis dengan intensitas yang sama ke dalam area kosong. Hal ini dapat membantu menjaga kesinambungan tepi bangunan atau pagar. |
| H3 | Untuk setiap metode, rata-rata PSNR wilayah mask akan lebih rendah pada mask 40% dibandingkan 10%. | Semakin luas bagian yang hilang, semakin sedikit informasi asli yang tersedia untuk memperkirakan detail di tengah mask. |
| H4 | Pada mask 10%, Telea akan memiliki rata-rata waktu proses per foto paling singkat di antara ketiga metode. | Telea mengisi piksel dari batas mask menggunakan informasi lokal. Pada area kecil, proses ini diperkirakan lebih cepat daripada perhitungan Navier–Stokes dan inferensi LaMa. |

## Hasil eksperimen (22 Desember 2026)

Eksperimen dilakukan pada 10 foto dengan tiga ukuran mask dan tiga metode inpainting, sehingga menghasilkan 90 hasil evaluasi. Penilaian menggunakan PSNR, SSIM, LPIPS, dan waktu inferensi. PSNR dan SSIM yang lebih tinggi serta LPIPS yang lebih rendah menunjukkan hasil rekonstruksi yang lebih baik.

### Rata-rata hasil evaluasi

Nilai berikut dihitung pada wilayah mask dari seluruh 10 foto.

| Mask | Metode | PSNR (dB) | SSIM | LPIPS | Waktu (detik) |
|---|---|---:|---:|---:|---:|
| 10% | Telea | 20,65 | 0,6597 | 0,3782 | 0,0120 |
| 10% | Navier–Stokes | 20,58 | 0,6539 | 0,4217 | 0,0136 |
| 10% | LaMa | 25,74 | 0,7256 | 0,1888 | 0,3638 |
| 25% | Telea | 18,19 | 0,6477 | 0,4067 | 0,0287 |
| 25% | Navier–Stokes | 18,57 | 0,6420 | 0,4699 | 0,0309 |
| 25% | LaMa | 22,95 | 0,7210 | 0,2422 | 0,1511 |
| 40% | Telea | 17,37 | 0,6624 | 0,4057 | 0,0450 |
| 40% | Navier–Stokes | 17,73 | 0,6546 | 0,4761 | 0,0504 |
| 40% | LaMa | 21,25 | 0,7103 | 0,2826 | 0,1517 |

### Perbandingan hipotesis dengan hasil

| Kode | Hasil eksperimen | Kesimpulan |
|---|---|---|
| H1 | Pada mask 25% dan 40%, LaMa memperoleh LPIPS terendah, yaitu 0,2422 dan 0,2826. | Didukung. LaMa menghasilkan rekonstruksi yang lebih mendekati foto asli secara perseptual pada mask besar. |
| H2 | Pada mask 10%, rata-rata SSIM kedua foto dengan garis lurus yang jelas terpotong mask (lantai keramik dan laptop) adalah 0,7986 untuk Navier–Stokes dan 0,8068 untuk Telea. | Tidak didukung pada foto yang diuji. Telea sedikit lebih unggul dalam SSIM. |
| H3 | PSNR turun dari 20,65 ke 17,37 dB pada Telea, dari 20,58 ke 17,73 dB pada Navier–Stokes, dan dari 25,74 ke 21,25 dB pada LaMa ketika mask meningkat dari 10% ke 40%. | Didukung. Semakin besar mask, semakin sulit ketiga metode merekonstruksi piksel asli. |
| H4 | Pada mask 10%, waktu rata-rata Telea adalah 0,0120 detik, Navier–Stokes 0,0136 detik, dan LaMa 0,3638 detik. | Didukung. Telea memiliki waktu inferensi terendah pada kondisi pengujian ini. |

Untuk H2, lantai keramik dan laptop dipilih berdasarkan pemeriksaan visual terhadap garis nat keramik dan tepi layar yang tertutup mask 10%. Pemilihan foto dilakukan setelah eksperimen. Pada lantai keramik, SSIM Telea dan Navier–Stokes masing-masing mencapai 0,8271 dan 0,8155, sedangkan pada laptop mencapai 0,7865 dan 0,7817. Hasil ini menunjukkan bahwa kemampuan Navier–Stokes meneruskan garis tidak selalu menghasilkan SSIM lebih tinggi daripada Telea.

### Hasil pada kondisi sulit Track I

Dataset memenuhi syarat minimal dua foto dengan wilayah bertekstur melalui foto lemari, gorden, dan seprai, serta syarat minimal satu area hilang besar yang memotong struktur melalui foto lantai keramik, pintu, dan laptop. Perbandingan berikut menggunakan mask 40% pada setiap kategori.

| Kategori | Metode | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|
| Wilayah bertekstur | Telea | 20,45 | 0,6137 | 0,4599 |
| Wilayah bertekstur | Navier–Stokes | 20,70 | 0,6073 | 0,5141 |
| Wilayah bertekstur | LaMa | 25,80 | 0,6809 | 0,2603 |
| Struktur terpotong | Telea | 22,47 | 0,7911 | 0,3360 |
| Struktur terpotong | Navier–Stokes | 22,33 | 0,7747 | 0,4285 |
| Struktur terpotong | LaMa | 26,05 | 0,8248 | 0,1866 |

LaMa memperoleh rata-rata PSNR dan SSIM tertinggi serta LPIPS terendah pada kedua kategori. Hasil ini sejalan dengan kemampuan model memanfaatkan konteks di sekitar area hilang untuk membentuk kembali tekstur dan struktur pada mask besar.

### Kesimpulan

Berdasarkan hasil eksperimen, tiga dari empat hipotesis awal didukung. LaMa unggul dalam kualitas rekonstruksi rata-rata pada seluruh ukuran mask, termasuk wilayah bertekstur dan struktur yang terpotong. Telea unggul dalam waktu inferensi dan dapat dipilih ketika kecepatan pemrosesan menjadi prioritas. Selisih waktu ini berlaku pada pengujian yang menggunakan CPU untuk Telea dan Navier–Stokes serta GPU untuk LaMa.

### Hasil penilaian subjektif sementara (23 Desember 2026)

Sebanyak 13 responden telah menjawab sepuluh pertanyaan dengan urutan metode diacak. LaMa memperoleh 123 dari 130 suara (94,62%), sedangkan Telea memperoleh 2 suara (1,54%) dan Navier-Stokes 5 suara (3,85%). Pada mask 25% dan 40%, LaMa memperoleh 84 dari 91 suara (92,31%). Hasil subjektif ini konsisten dengan H1 dan keunggulan LPIPS LaMa pada mask besar. Hasil rekapitulasi dapat dilihat pada [ringkasan suara survei](hasil/survei/ringkasan_suara.csv).
