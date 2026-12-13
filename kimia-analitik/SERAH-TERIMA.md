# Serah terima: Kimia Analitik 1 (13 Des 2026)

Berkas ini untuk siapa pun (manusia atau AI) yang melanjutkan buku ini. Baca juga `RENCANA.md` (rencana bab dan status), `PEDOMAN.md` (gaya mengajar, kotak, aturan), `SUMBER.md` (sumber fakta, dan daftar fakta yang **belum** dicek ke sumber primer), serta `../CLAUDE.md` dan `../PANDUAN-BUKU.md`.

## Isi buku
18 bab di `babNN/` (berkas `a-*.md` … `e-*.md` = isi per subbab, `_akhir.md` = ringkasan/pertanyaan/pembahasan, `_soal.txt` = soal hasil `alat/soal.py`). Lampiran di `lampiran/`. Semua angka dihitung dengan skrip `alat/hitung_babNN.py` dan `alat/hitung_soalNN.py` (wajib dijalankan ulang bila angka diubah).

## Status
- **Isi**: semua bab sudah ditulis dan diperdalam (pendalaman 13 Des). Jumlah kata isi per bab kira-kira 10 000–14 000. Bab tertipis: 16 (±9 900), 13 (±10 300), 15 (±10 500), 14 (±10 600).
- **Gambar**: selesai untuk Bab 1–5, 7, 8, 9, 10, 13, 15, 16 (skrip `alat/gambar/babNN.py` → `babNN/fig/*.png`).
  Belum: Bab 6 (6 penanda), 11 (4), 12 (0 penanda tetapi tanpa gambar), 14 (0), 17 (5), 18 (7). Cari `<!-- GAMBAR NANTI: ... -->` di berkas md; penanda itu berisi deskripsi gambar yang diinginkan.
  `alat/gambar/bab11.py` **belum jadi** (draf; fungsi `frac` gagal saat menerima larutan larik — perbaiki broadcasting `beta[:, None]`).
- **PDF** di `pdf/` dan di folder ini dicetak **sebelum** pendalaman dan sebelum sebagian besar gambar: perlu dicetak ulang (`python3 kimia-analitik/edisi/cetak.py`, lalu `--cetak --lewati-bab`).

## Alur kerja per bab (wajib urut)
1. Ubah isi md; angka baru masuk ke `alat/hitung_babNN.py` / `hitung_soalNN.py` dulu.
2. Label sementara: contoh `**Contoh NN.nK · Judul**`, persamaan `\text{(NN.eK)}`, gambar `![Gambar NN.gK keterangan](fig/x.png)`.
3. `python3 alat/hitung_soalNN.py` (kecuali Bab 5: `_soal.txt` diedit tangan) → `python3 alat/nomor.py babNN N` → `python3 alat/soal.py babNN` → `python3 alat/periksa.py N`.
4. Cek sisa label: `grep -nE 'N\.n[0-9]|N\.e[0-9]|N\.g[0-9]|\?\?' babNN/*.md babNN/_soal.txt` harus kosong.

## Aturan penting
Bahasa Indonesia baku tetapi enak dibaca, menyapa pembaca "kamu"; koma desimal (`9{,}8` di LaTeX); tanpa `\cancel`/`\tag`; contoh soal: Perkiraan → Penyelesaian → Memahami hasil; jangan menyalin teks/soal dari buku acuan; data rekaan ditulis "Misalkan …", bukan seolah hasil ukur; gambar matplotlib, Liberation Sans, 220 dpi, palet `#0e2748 #1b75bc #7fc0f0 #f0a060 #b5541c #1a8a6a`, sumbu berkoma desimal.

## Saran pendalaman berikutnya
- Cek ke sumber primer semua fakta di `SUMBER.md` yang bertanda belum dicek (misalnya log β Al(OH)₄⁻/Fe(OH)₄⁻, tetapan Henry, kondisi purge EPA 524.2, Doerner–Hoskins 1925, resep Britton–Robinson, pK₃ sitrat, k(H⁺+OH⁻) 1,4 × 10¹¹, λ OAc⁻/NH₄⁺).
- Bab 16, 13, 15: tambah contoh terapan nyata dan soal tantangan.
- Selesaikan gambar Bab 6, 11, 17, 18, lalu cetak ulang PDF.
