[Tonton video demo di YouTube](https://youtu.be/JTBBD5zxclo)

# CPMK 4 Visi Komputer - Image Inpainting

**NRP 5054241032 | Track I | EA234503 Visi Komputer | Desember 2026**

Penelitian ini membandingkan tiga metode inpainting untuk merekonstruksi bagian gambar yang ditutup mask persegi.

## Penugasan NRP

| Digit | Perhitungan | Penugasan |
|---|---|---|
| D1 = 2 | Genap | Track I (inpainting), Telea dan LaMa pretrained |
| D2 = 3 | 3 mod 3 = 0 | Navier-Stokes |
| D3 = 0 | 0 mod 3 = 0 | Mask persegi 10%, 25%, dan 40% luas citra |

## Dataset dan izin foto

Dataset terdiri dari 10 foto utama dan 10 foto bukti dengan NRP 5054241032 serta tanggal 22 Desember 2026. Berkas asli HEIC disimpan di `data/raw/foto` dan `data/raw/bukti`. Pemeriksaan metadata menemukan EXIF dan tanggal pada seluruh 20 file.

Foto utama menampilkan objek dan lingkungan pribadi tanpa orang lain yang dapat dikenali. Foto bukti menampilkan kertas identitas pengambilan dataset.

Kondisi sulit yang digunakan meliputi lemari, gorden, dan seprai sebagai wilayah bertekstur serta lantai keramik, pintu, dan laptop sebagai struktur yang terpotong mask besar.

## Cara menjalankan

Gunakan Python 3.12. Jalankan terminal dari direktori proyek, kemudian instal dependensi.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

LaMa menggunakan GPU CUDA jika tersedia dan CPU jika tidak. Eksperimen awal menggunakan PyTorch dengan CUDA 12.6. Instalasi CPU juga dapat menjalankan pipeline, dengan waktu proses yang berbeda.

[Unduh bobot pralatih LaMa (big-lama.pt, sekitar 206 MB)](https://huggingface.co/okaris/simple-lama/resolve/d5706085cdbdd5eb72503fdcd9fa648e952cfa53/big-lama.pt) dan simpan sebagai `models/big-lama.pt`. Untuk mengunduh atau memverifikasi bobot secara otomatis, jalankan perintah berikut.

```powershell
python run_all.py --download-model
```

**Kredit LaMa**

- Model dikembangkan oleh [Roman Suvorov dkk. (WACV 2022)](https://github.com/advimman/lama).
- File bobot `big-lama.pt` yang digunakan dalam eksperimen tersedia di [okaris/simple-lama di Hugging Face](https://huggingface.co/okaris/simple-lama/commit/d5706085cdbdd5eb72503fdcd9fa648e952cfa53).

Skrip memeriksa SHA-256 bobot agar identik dengan bobot lokal eksperimen. Pada penggunaan pertama, LPIPS juga membutuhkan bobot SqueezeNet yang diunduh oleh PyTorch apabila belum ada di cache.

Untuk mereproduksi seluruh eksperimen, tabel, grafik, galeri, dan gambar survei:

```powershell
python run_all.py
```

Skrip menjalankan sel `inpainting.ipynb` secara berurutan dan mengunduh bobot LaMa jika diperlukan. Hasil akan disimpan ulang di folder `hasil`. Seed NumPy, OpenCV, PyTorch, serta pengacakan gambar survei ditetapkan ke 42. Hasil waktu inferensi dapat berubah berdasarkan perangkat dan beban komputasi. Notebook juga dapat dijalankan secara interaktif dari atas ke bawah setelah bobot LaMa tersedia.

### Live demo

Sediakan foto dan mask dengan dimensi identik. Gunakan warna putih pada area yang akan diisi dan hitam pada area yang dipertahankan.

```powershell
python run_all.py --image "foto_baru.jpg" --mask "mask_baru.png" --radius 3
python run_all.py --image "foto_baru.jpg" --mask "mask_baru.png" --radius 5 --output "hasil/demo_radius5"
```

Mode demo menghasilkan input, mask, rekonstruksi Telea/Navier-Stokes/LaMa, perbandingan visual dan CSV waktu inferensi. Parameter radius memengaruhi dua metode klasik. Folder default untuk demo adalah `hasil/demo`.

## Struktur hasil

- [hasil/00_ringkasan_metrik.png](hasil/00_ringkasan_metrik.png) - ringkasan keseluruhan metode.
- [hasil/data_eksperimen/evaluasi.csv](hasil/data_eksperimen/evaluasi.csv) - 90 evaluasi dengan PSNR, SSIM, LPIPS wilayah mask dan foto penuh, waktu dan perangkat.
- [hasil/data_eksperimen/ringkasan.csv](hasil/data_eksperimen/ringkasan.csv) - rata-rata per metode dan ukuran mask.
- `hasil/01_wilayah_bertekstur/`, `hasil/02_struktur_terpotong_mask_besar/`, dan `hasil/03_lainnya/` - galeri per foto.
- [hasil/ablasi/ablation.csv](hasil/ablasi/ablation.csv) dan [grafik](hasil/ablasi/ablation.png) - hasil ablation study.
- `hasil/survei/gambar_form/` - 10 grid anonim A/B/C untuk survei. Kunci pengacakan disimpan dalam [kunci_metode.csv](hasil/survei/kunci_metode.csv). Rekapitulasi tersedia pada [suara per foto](hasil/survei/suara_per_foto.csv), [ringkasan suara](hasil/survei/ringkasan_suara.csv), dan [grafik](hasil/survei/ringkasan_suara.png).
- [HIPOTESIS.md](HIPOTESIS.md), [LOGBOOK.md](LOGBOOK.md), dan [LAPORAN_AKHIR.md](LAPORAN_AKHIR.md) - dokumentasi eksperimen.

## Ringkasan hasil eksperimen

Rata-rata wilayah mask dari 30 pengujian per metode.

| Metode | PSNR (dB) | SSIM | LPIPS | Waktu (detik) |
| --- | --- | --- | --- | --- |
| Telea | 18.74 | 0.6566 | 0.3969 | 0.0286 |
| Navier-Stokes | 18.96 | 0.6502 | 0.4559 | 0.0316 |
| LaMa | 23.31 | 0.7190 | 0.2378 | 0.2222 |

LaMa memperoleh kualitas rekonstruksi rata-rata terbaik, sedangkan Telea memiliki waktu proses rata-rata terendah.

## Hasil survei subjektif sementara

Per 23 Desember 2026, 13 responden telah menjawab 10 pertanyaan A/B/C sehingga terdapat 130 suara dan syarat minimal lima responden telah terpenuhi.

| Metode | Suara | Persentase |
|---|---:|---:|
| Telea | 2 | 1,54% |
| Navier-Stokes | 5 | 3,85% |
| LaMa | 123 | 94,62% |

LaMa memperoleh suara terbanyak pada seluruh 10 foto dan hasil ini konsisten dengan LPIPS rata-rata terendah pada evaluasi kuantitatif.

![Ringkasan hasil survei](hasil/survei/ringkasan_suara.png)

Untuk memperbarui rekapitulasi ketika respons bertambah, ganti file XLSX respons di `hasil/survei` dengan ekspor terbaru dan jalankan bagian rekapitulasi survei pada notebook. Tabel CSV dan grafik akan dihitung ulang.

## Ablation study Telea

Radius diuji pada 1, 3, 5, 7, dan 9 piksel dengan foto serta mask yang sama, menghasilkan 150 pengujian. Setiap baris merupakan rata-rata 10 foto pada wilayah mask.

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

- Radius 9 menghasilkan PSNR dan SSIM rata-rata tertinggi pada ketiga ukuran mask. Peningkatan SSIM dari radius 1 ke 9 adalah 0,1180 (10%), 0,1344 (25%), dan 0,1563 (40%).
- LPIPS terendah diperoleh pada radius 1 untuk mask 10% (0,3668) dan radius 3 untuk mask 25% (0,4067) serta 40% (0,4057).
- Radius besar memperluas informasi piksel sekitar yang digunakan Telea. PSNR dan SSIM membaik, tetapi LPIPS memburuk setelah radius 3. Pola ini menunjukkan kompromi antara kemiripan piksel/struktur dan kemiripan perseptual. Penghalusan detail merupakan kemungkinan penyebab yang memerlukan pemeriksaan visual per radius.
- Radius 3 dipertahankan sebagai konfigurasi utama karena memperoleh LPIPS terbaik pada dua ukuran mask yang lebih besar, dengan SSIM yang jauh lebih tinggi daripada radius 1.

![Grafik ablation study](hasil/ablasi/ablation.png)
