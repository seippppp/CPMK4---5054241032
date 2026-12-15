# Hipotesis sebelum eksperimen inpainting

**NRP 5054241032 · Track I · 16 Desember 2026**

Eksperimen belum dijalankan. Saya akan membandingkan Telea, Navier–Stokes, dan LaMa pretrained untuk memulihkan bagian foto yang ditutup mask persegi seluas 10%, 25%, dan 40% dari luas citra.

## Prediksi

| Kode | Hipotesis | Alasan |
|---|---|---|
| H1 | Pada mask 25% dan 40%, LaMa akan menghasilkan rata-rata LPIPS wilayah mask terendah di antara ketiga metode pada masing-masing ukuran. | LaMa dapat memanfaatkan konteks gambar yang lebih luas untuk membentuk pola yang tampak wajar ketika bagian tengah mask jauh dari tepinya. |
| H2 | Pada foto dengan garis lurus yang terpotong mask 10%, Navier–Stokes akan menghasilkan rata-rata SSIM wilayah mask lebih tinggi daripada Telea. | Navier–Stokes meneruskan arah garis dengan intensitas yang sama ke dalam area kosong. Hal ini dapat membantu menjaga kesinambungan tepi bangunan atau pagar. |
| H3 | Untuk setiap metode, rata-rata PSNR wilayah mask akan lebih rendah pada mask 40% dibandingkan 10%. | Semakin luas bagian yang hilang, semakin sedikit informasi asli yang tersedia untuk memperkirakan detail di tengah mask. |
| H4 | Pada mask 10%, Telea akan memiliki rata-rata waktu proses per foto paling singkat di antara ketiga metode. | Telea mengisi piksel dari batas mask menggunakan informasi lokal. Pada area kecil, proses ini diperkirakan lebih cepat daripada perhitungan Navier–Stokes dan inferensi LaMa. |

## Rencana pengujian

- Gunakan minimal 10 foto pribadi. Sertakan minimal dua foto dengan mask pada area bertekstur dan satu kasus mask besar yang memotong struktur. Untuk H2, tandai foto yang garisnya terpotong mask 10% sebelum melihat hasil rekonstruksi.
- Gunakan pusat mask yang sama untuk ketiga ukuran pada setiap foto. Berikan foto dan mask yang identik kepada ketiga metode. Simpan foto utuh sebagai acuan.
- Hitung PSNR, SSIM, dan LPIPS pada wilayah mask serta seluruh citra. Hitung rata-rata per metode dan ukuran mask. Gunakan ukuran dan wilayah evaluasi yang disebutkan di setiap hipotesis untuk menarik kesimpulan.
- Ukur waktu pemrosesan per foto setelah model siap, tanpa waktu pemuatan model atau baca tulis berkas. Catat perangkat dan resolusi gambar.
- Untuk uji tambahan, ubah radius Telea menjadi 1, 3, 5, 7, dan 9 piksel dengan foto dan mask tetap. Saya memperkirakan radius besar akan mengaburkan detail halus pada area bertekstur. Periksa grafik SSIM dan potongan gambar yang diperbesar.

## Perbandingan dengan hasil

Setelah eksperimen, catat nilai pembanding, apakah data mendukung setiap hipotesis, dan kemungkinan penyebabnya. Pertahankan prediksi awal agar perubahan dapat ditelusuri.

| Hipotesis | Hasil pengukuran | Kesimpulan dan alasan |
|---|---|---|
| H1 | Belum diuji | — |
| H2 | Belum diuji | — |
| H3 | Belum diuji | — |
| H4 | Belum diuji | — |
