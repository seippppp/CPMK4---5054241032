# Logbook Tugas CPMK 4 Visi Komputer

**NRP 5054241032 · Track I · Inpainting**

## 16 Desember 2026 — Persiapan sebelum eksperimen

**Kegiatan**

- Menelaah ketentuan tugas dan menghitung penugasan dari tiga digit terakhir NRP, yaitu `032`.
- Memeriksa kondisi awal repositori dan menyusun [hipotesis sebelum eksperimen](HIPOTESIS.md) serta logbook dengan bantuan Codex.

**Hasil**

- D1 = 2 (genap) menentukan Track I dengan metode Telea dan LaMa pretrained. D2 = 3 menghasilkan sisa pembagian 0 terhadap 3, sehingga metode ketiga adalah Navier–Stokes. D3 = 0 menentukan mask persegi seluas 10%, 25%, dan 40%.
- Empat hipotesis telah dirumuskan untuk menguji kualitas rekonstruksi dan waktu proses. Pada pemeriksaan awal, repositori hanya berisi PDF tugas. Belum ada data foto, kode eksperimen, atau hasil pengukuran di repositori.

**Keputusan berikutnya**

1. Pada 17 Desember, rencanakan pengambilan minimal 10 foto utama beserta satu foto pendamping per lokasi pengambilan untuk setiap foto utama. Tampilkan kertas berisi NRP dan tanggal pada foto pendamping.
2. Pilih minimal dua area bertekstur dan satu struktur yang dapat dipotong mask besar. Sertakan garis lurus yang dapat dipotong mask 10% untuk menguji H2.
3. Simpan berkas asli dengan EXIF utuh di `data/raw/`. Catat bantuan Codex dalam `AI_DECLARATION.md` saat menyusun deklarasi AI.
